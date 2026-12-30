"""Rank several takes of each scene by how clearly two speech recognisers hear the script's words."""
import json
import multiprocessing as mp
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import wave
from pathlib import Path

import numpy as np

import shorts

ROOT = shorts.ROOT
FOLD = str.maketrans({"\u093c": None, "ँ": "ं", "\u200c": None, "\u200d": None})  # spelling differences that sound alike
VOICE = {}  # set in each worker


def plain(text):
    """Letters only, with spellings that sound alike made equal. Vowel signs are kept."""
    text = unicodedata.normalize("NFD", text.lower()).translate(FOLD)
    text = text.replace("िये", "िए").replace("िएे", "िए")  # दीजिये = दीजिए
    return "".join(c for c in text if unicodedata.category(c)[0] in "LM" or c.isspace())


def compare(said, heard):
    """Return (share of letters wrong, [share of each word's letters missed]). Spaces are ignored."""
    words = plain(said).split()
    a, owner = "".join(words), [i for i, w in enumerate(words) for _ in w]
    b = "".join(plain(heard).split())
    cost = np.zeros((len(a) + 1, len(b) + 1), int)
    cost[:, 0], cost[0] = range(len(a) + 1), range(len(b) + 1)
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost[i, j] = min(cost[i - 1, j] + 1, cost[i, j - 1] + 1, cost[i - 1, j - 1] + (a[i - 1] != b[j - 1]))
    missed, i, j = [0] * len(words), len(a), len(b)
    while i:
        if j and cost[i, j] == cost[i - 1, j - 1] + (a[i - 1] != b[j - 1]):
            missed[owner[i - 1]] += a[i - 1] != b[j - 1]
            i, j = i - 1, j - 1
        elif cost[i, j] == cost[i - 1, j] + 1:
            missed[owner[i - 1]] += 1
            i -= 1
        else:
            j -= 1
    return cost[-1, -1] / max(len(a), 1), [m / len(w) for m, w in zip(missed, words)]


def init_worker(doc):
    VOICE["speak"], VOICE["rate"] = shorts.load_voice(
        doc.get("voice", "supertonic-M1"), float(doc.get("speed", 1.0)), doc.get("language", "hi"))
    VOICE["doc"] = doc


def save(path, audio, rate):
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes((audio.clip(-1, 1) * 32767).astype("<i2").tobytes())


def read(path):
    with wave.open(path) as f:
        return np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768


def make_take(job):
    """Speak one take exactly as it will sound in the video, with its pauses already adjusted."""
    n, take, path = job
    doc, rate = VOICE["doc"], VOICE["rate"]
    scene = {**doc["scenes"][n], "take": take}
    flat = [x for line in scene["lines"] for x in shorts.phrases(line["say"])]
    raw = shorts.trim(shorts.cached_scene(VOICE["speak"], rate, doc, scene, take), rate)
    audio = shorts.synthesize({**doc, "scenes": [scene], "recordings": None}, (VOICE["speak"], rate), False)[0]
    audio = audio / max(np.abs(audio).max(), 1e-6) * 0.8
    save(path, audio, rate)
    save(path + ".16k", shorts.filtered(audio, rate, "anull", 16000)[0], 16000)  # what the recognisers hear
    return shorts.split_phrases(raw, rate, flat) is not None


def conformer(files):
    import onnx_asr
    model = onnx_asr.load_model("nemo-conformer-ctc", ROOT / "models/indicconformer-hi", quantization="int8")
    # Without a second of silence around the clip it can lose a whole sentence that was spoken clearly.
    return [model.recognize(np.pad(read(f), 16000), sample_rate=16000) for f in files]


def wait_for_memory(gigabytes, minutes=10):
    """Whisper needs about 4 GB. Loading it on a full computer made the system close the user's browser."""
    for waited in range(minutes * 6 + 1):
        free = int(re.search(r"MemAvailable:\s+(\d+)", Path("/proc/meminfo").read_text())[1]) / 1024 ** 2
        if free >= gigabytes:
            return
        if not waited:
            print(f"Waiting for memory: {free:.1f} GB free, {gigabytes} GB needed", file=sys.stderr)
        time.sleep(10)
    sys.exit(f"Not enough free memory for Whisper ({free:.1f} GB, needs {gigabytes} GB). Close some programs and run again.")


def whisper(files, language):
    wait_for_memory(8)
    result = subprocess.run([str(ROOT / ".venv-asr/bin/python"), str(ROOT / "whisper_listen.py"), language, *files],
                            stdout=subprocess.PIPE, text=True)
    if result.returncode < 0:
        sys.exit(f"Whisper was stopped by signal {-result.returncode}, probably because memory ran low. Close some programs and run again.")
    if result.returncode:
        sys.exit("Whisper failed. Run ./setup.sh")
    return json.loads(result.stdout)


def check(doc, takes, only=None):
    """Hindi: IndicConformer hears every take, then Whisper (slower) hears the best four of each scene."""
    hindi = doc.get("language", "hi") == "hi"
    scenes = [n for n in range(len(doc["scenes"])) if not only or n + 1 in only]
    said = {n: " ".join(line["say"] for line in doc["scenes"][n]["lines"]) for n in scenes}
    out = ROOT / "out/takes"
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as folder:
        jobs = [(n, take, f"{folder}/{n + 1}-{take}.wav") for n in scenes for take in takes]
        with mp.get_context("spawn").Pool(shorts.WORKERS, init_worker, (doc,)) as pool:
            fits = pool.map(make_take, jobs, chunksize=1)
        rows = [{"scene": n, "take": take, "path": path, "fits": fit, "heard": {}}
                for (n, take, path), fit in zip(jobs, fits)]

        def listen(name, chosen, recognise):
            for row, text in zip(chosen, recognise([r["path"] + ".16k" for r in chosen])):
                row["heard"][name] = (text, *compare(said[row["scene"]], text))

        def ranked(n):
            for row in (mine := [r for r in rows if r["scene"] == n]):
                results = row["heard"].values()
                missed = np.min([m for *_, m in results], axis=0)  # misheard by every recogniser
                row["lost"] = [w for w, m in zip([w for w in said[n].split() if plain(w)], missed) if m >= 0.25]
                row["error"] = float(np.mean([e for _, e, _ in results]))
            return sorted(mine, key=lambda r: (-len(r["heard"]), bool(r["lost"]), not r["fits"], r["error"], r["take"]))

        if hindi:
            with mp.get_context("spawn").Pool(1) as pool:  # its own process, so its memory is free before Whisper starts
                listen("IndicConformer", rows, lambda files: pool.apply(conformer, (files,)))
        finalists = [r for n in scenes for r in ranked(n)[:4]] if hindi else rows
        listen("Whisper", finalists, lambda files: whisper(files, "hi" if hindi else "en"))
        for n in scenes:
            print(f"\nScene {n + 1}: {said[n]}")
            for old in out.glob(f"scene{n + 1}-*.wav"):
                old.unlink()
            for rank, r in enumerate(ranked(n), 1):
                notes = [f"misheard{' by both' if len(r['heard']) > 1 else ''}: {' '.join(r['lost'])}"] if r["lost"] else []
                notes += [] if r["fits"] else ["pauses don't match the punctuation"]
                notes += ["not sent to Whisper"] if "Whisper" not in r["heard"] else []
                print(f"  {rank}. take {r['take']:<3} {r['error']:5.1%} of letters misheard   {'; '.join(notes)}".rstrip())
                if rank <= 2:
                    Path(r["path"]).rename(out / f"scene{n + 1}-{rank}-take{r['take']}.wav")
                    for name, (text, error, _) in r["heard"].items():
                        print(f"       {name} {error:.1%}: {text}")
    print(f"\nListen to the top two of each scene in {out}, then set `take:` in the script.")
