#!/usr/bin/env python3
"""Render a Hindi short from a YAML script.

  shorts.py check   scripts/x.yaml    validate, print the script and its length
  shorts.py preview scripts/x.yaml    fast half-size video marked DRAFT
  shorts.py render  scripts/x.yaml    final 1080x1920 video (needs status: approved)

Videos are WebM by default; add --format mp4 for MP4.
"""
import argparse
import io
import itertools
import math
import multiprocessing as mp
import os
import re
import subprocess
import sys
import unicodedata
import wave
import xml.etree.ElementTree as ET
from functools import lru_cache
from pathlib import Path

import imageio_ffmpeg
import numpy as np
import yaml
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, 30
MAX_SECONDS = 60
SCENE_GAP, TAIL = 0.06, 0.45
PAUSES = {",": 0.04, "।": 0.18, ".": 0.18, "!": 0.18, "?": 0.22}  # added after each mark, on top of ~0.15 s
CAPTION_Y = 1270          # above the area covered by the Shorts/Reels buttons
CAPTION_WORDS = 4
TRANSITION = 0.3
JOB = {}  # set in each worker
WHITE, MUTED, PANEL = (255, 255, 255), (165, 175, 200), (32, 40, 66)
SCENES = ROOT / "assets/scenes"
# visual type -> required fields
VISUALS = {"title": ["text"], "stat": ["value", "label"],
           "list": ["items"], "battery": ["from", "to", "label"],
           "settings": ["brand", "path", "option"],
           "scene": ["file"]}


# ---------- script ----------
def load(path):
    doc = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    errors = []
    if not isinstance(doc, dict):
        sys.exit(f"{path}: expected a YAML mapping")
    if doc.get("status") not in ("draft", "approved"):
        errors.append("status must be 'draft' or 'approved'")
    if not doc.get("title"):
        errors.append("title is missing")
    if not doc.get("scenes"):
        errors.append("scenes is missing")
    for n, scene in enumerate(doc.get("scenes") or [], 1):
        visual = scene.get("visual") or {}
        kind = visual.get("type")
        if kind not in VISUALS:
            errors.append(f"scene {n}: visual type must be one of {', '.join(VISUALS)}")
        else:
            errors += [f"scene {n}: {kind} needs '{f}'" for f in VISUALS[kind] if f not in visual]
            if kind == "scene" and "file" in visual and not (SCENES / f"{visual['file']}.svg").exists():
                errors.append(f"scene {n}: no drawing named {visual['file']} in assets/scenes")
        if not scene.get("lines"):
            errors.append(f"scene {n}: lines is missing")
        for line in scene.get("lines") or []:
            if not line.get("say") or not line.get("show"):
                errors.append(f"scene {n}: each line needs 'say' and 'show'")
            elif any("a" <= c.lower() <= "z" for c in line["say"]):
                errors.append(f"scene {n}: 'say' must be all Devanagari: {line['say']}")
    if errors:
        sys.exit(f"{path}:\n  " + "\n  ".join(errors))
    return doc


# ---------- voice and timing ----------
def trim(audio, rate, threshold=0.005, pad=0.09):
    loud = np.flatnonzero(np.abs(audio) > threshold)
    if not len(loud):
        return audio
    p = int(pad * rate)
    return audio[max(0, loud[0] - p):loud[-1] + p]


# Spellings the voice pronounces more clearly (checked with a speech recogniser). Captions are unaffected.
SAY_AS = {"फ़": "फ", "फँस": "फंस", "परसेंट": "पर्सेंट", "ओवरचार्ज": "ओवर चार्ज", "स्क्रीनशॉट": "स्क्रीन शॉट"}


def tighten(audio, rate, longest=0.11, keep=0.06):
    """Shorten stray gaps inside a phrase; the pauses at punctuation are set separately."""
    drop = [np.arange(a + int(keep * rate), b) for a, b in quiet_runs(audio, rate) if b - a > longest * rate]
    return np.delete(audio, np.concatenate(drop)) if drop else audio


def syllables(text):
    """Approximate spoken syllables in Devanagari text (a silent final "a" is not counted)."""
    total = 0
    for word in re.findall(r"[\u0900-\u097F]+", unicodedata.normalize("NFD", text).replace("\u093c", "")):
        count = 0
        for i, c in enumerate(word):
            rest = word[i + 1:]
            if "\u0904" <= c <= "\u0914":
                count += 1
            elif "\u0915" <= c <= "\u0939" and not rest.startswith("\u094d"):
                silent = count and all(x == "\u0964" for x in rest)
                count += not silent
        total += max(count, 1)
    return total


def talking_pace(audio, rate, text):
    """Syllables per second while speaking, pauses excluded."""
    audio = trim(audio, rate, pad=0)
    paused = sum(b - a for a, b in quiet_runs(audio, rate) if b - a >= 0.15 * rate)
    return syllables(text) / ((len(audio) - paused) / rate)


def load_voice(name, speed):
    """Return (speak, sample rate). Names: supertonic-M1..M5/F1..F5, or a Piper model name."""
    if name.startswith("supertonic-"):
        from supertonic import TTS
        folder = ROOT / "voices/supertonic-3"
        if not folder.exists():
            sys.exit(f"Voice not found: {folder}. Run ./setup.sh")
        tts = TTS(model_dir=folder, auto_download=False, intra_op_num_threads=6)
        style = tts.get_voice_style(voice_name=name.removeprefix("supertonic-"))

        def speak(text, take=7, speed=speed):
            np.random.seed(take)  # same take every time, so the final matches the approved preview
            for written, spoken in SAY_AS.items():
                text = text.replace(written, spoken)
            audio = tts.synthesize(text, voice_style=style, lang="hi", total_steps=16, speed=speed)[0]
            return np.asarray(audio, np.float32).reshape(-1)
        return speak, tts.sample_rate

    from piper_tts import PiperVoice, SynthesisConfig
    model = ROOT / "voices" / f"{name}.onnx"
    if not model.exists():
        sys.exit(f"Voice not found: {model}. Run ./setup.sh")
    voice = PiperVoice.load(str(model))
    config = SynthesisConfig(length_scale=1 / speed)
    return (lambda text, take=0, speed=speed: np.concatenate([c.audio_float_array for c in voice.synthesize(text, config)]),
            voice.config.sample_rate)


def load_recordings(folder, count):
    """Read one WAV per scene (1.wav, 2.wav, ...) from recordings/<folder>. Returns (clips, sample rate)."""
    clips, rates = [], set()
    for n in range(1, count + 1):
        path = ROOT / "recordings" / folder / f"{n}.wav"
        if not path.exists():
            sys.exit(f"Missing recording: {path}")
        with wave.open(str(path)) as f:
            if f.getsampwidth() != 2:
                sys.exit(f"{path} must be a 16-bit WAV")
            data = np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(-1, f.getnchannels())
            clips.append(data.mean(axis=1).astype(np.float32) / 32768)
            rates.add(f.getframerate())
    if len(rates) != 1:
        sys.exit(f"Recordings in {folder} have different sample rates: {sorted(rates)}")
    return clips, rates.pop()


def quiet_runs(audio, rate):
    """Silent stretches inside the audio, as (start, end) sample pairs."""
    hop = int(0.01 * rate)
    level = np.array([np.sqrt(np.mean(audio[i:i + hop] ** 2)) for i in range(0, len(audio) - hop, hop)])
    quiet = np.concatenate([[False], level < max(level.max() * 0.03, 1e-4), [False]])
    edges = np.flatnonzero(np.diff(quiet.astype(int)))
    return [(a * hop, b * hop) for a, b in zip(edges[::2], edges[1::2]) if b - a >= 5]


def phrases(text):
    """Split text after each punctuation mark: 'A, b? C.' -> ['A,', 'b?', 'C.']"""
    out, current = [], []
    for word in text.split():
        current.append(word)
        if word[-1] in PAUSES:
            out.append(" ".join(current))
            current = []
    return out + ([" ".join(current)] if current else [])


def split_phrases(audio, rate, texts):
    """Cut a passage at the pause that best fits each punctuation mark, judged by the pause's length
    and by how close it is to where the text says it should be. None if they don't match up."""
    runs = [q for q in quiet_runs(audio, rate) if q[0] > 0.15 * rate and q[1] < len(audio) - 0.15 * rate]
    runs = sorted(sorted((q for q in runs if q[1] - q[0] >= 0.12 * rate), key=lambda q: q[0] - q[1])[:12])
    if len(runs) < len(texts) - 1:
        return None
    sizes = np.array([len(x) + 2 for x in texts], float)
    expected = (np.cumsum(sizes) / sizes.sum() * len(audio))[:-1]
    cuts = max(itertools.combinations(runs, len(texts) - 1), key=lambda pick: sum(
        (b - a) - 0.4 * abs((a + b) / 2 - e) for (a, b), e in zip(pick, expected)))
    # Keep the soft end of each word (0.06 s) and the breath before the next (0.03 s).
    cuts = [(a + int(0.06 * rate), b - int(0.03 * rate)) for a, b in cuts]
    edges = [0, *[x for cut in cuts for x in cut], len(audio)]
    return [audio[a:b] for a, b in zip(edges[::2], edges[1::2])]


def word_times(audio, rate, words):
    """Spread words over the spoken part of a phrase, skipping any silence in it."""
    voiced = np.ones(len(audio))
    for a, b in quiet_runs(audio, rate):
        voiced[a:b] = 0
    clock = np.cumsum(voiced) / max(voiced.sum(), 1)
    weights = np.cumsum([len(w) + 2 for w in words], dtype=float)
    ends = np.searchsorted(clock, weights / weights[-1] - 1e-6) / rate
    return np.concatenate([[0], ends[:-1]]), ends


def synthesize(doc):
    """Return audio, sample rate, and a timeline of scenes and caption words.

    Each scene is spoken as one passage so intonation carries across its lines. The voice pauses
    equally at every mark, which sounds mechanical, so pauses are reset by punctuation: a comma is a
    quick breath, a full stop longer, a question longest. A line's `beat` sets the pause after it."""
    clips = None
    if doc.get("recordings"):  # your own voice, or takes made elsewhere
        clips, rate = load_recordings(doc["recordings"], len(doc["scenes"]))
    else:
        speak, rate = load_voice(doc.get("voice", "supertonic-M1"), float(doc.get("speed", 1.0)))
    parts, scenes, now = [], [], 0.0
    pause = float(doc.get("pause", 1.0))  # stretches the gaps between scenes

    def silence(seconds):
        nonlocal now
        parts.append(np.zeros(max(0, round(seconds * rate)), np.float32))
        now += len(parts[-1]) / rate

    for scene in doc["scenes"]:
        start, captions, line_starts = now, [], []
        lines = scene["lines"]
        natural = False
        spoken = [phrases(line["say"]) for line in lines]
        flat = [x for line in spoken for x in line]
        if clips:
            whole = clips[len(scenes)]
        else:
            text, take, speed = " ".join(flat), scene.get("take", 7), float(doc.get("speed", 1.0))
            whole = speak(text, take)
            pace = scene.get("pace", doc.get("pace"))
            if pace:  # adjust the speed until this scene is spoken at the wanted pace
                for _ in range(2):
                    speed = min(max(speed * float(pace) / talking_pace(whole, rate, text), 0.7), 1.2)
                    whole = speak(text, take, speed)
        pieces = split_phrases(trim(whole, rate), rate, flat)
        if pieces is None and clips:  # keep the recording's own timing; share it out by text length
            whole = trim(whole, rate)
            share = np.cumsum([len(x) + 2 for x in flat]) / sum(len(x) + 2 for x in flat) * len(whole)
            pieces, natural = np.split(whole, share[:-1].astype(int)), True
        elif pieces is None:
            print(f"note: scene {len(scenes) + 1} was spoken phrase by phrase", file=sys.stderr)
            pieces = [trim(speak(x, scene.get("take", 7)), rate) for x in flat]
        if not natural:
            pieces = [tighten(x, rate) for x in pieces]
        for line, said in zip(lines, spoken):
            line_starts.append(now - start)
            shown = phrases(line["show"])
            chunks = [pieces.pop(0) for _ in said]
            times = []
            for k, (text, audio) in enumerate(zip(said, chunks)):
                if len(shown) == len(said):
                    words = shown[k].split()
                    times += [(w, a + now, b + now) for w, a, b in zip(words, *word_times(audio, rate, words))]
                parts.append(audio.astype(np.float32))
                now += len(audio) / rate
                gap = PAUSES.get(text[-1], 0.1) + min(0.03 * len(audio) / rate, 0.08)
                if line is lines[-1] and k == len(said) - 1:
                    gap = 0  # the scene change is pause enough
                silence(0 if natural else float(line["beat"]) if "beat" in line and k == len(said) - 1 else gap * pause)
            if not times:
                sys.exit(f"'say' and 'show' need the same punctuation: {line['show']}")
            # Captions never run across the end of a sentence.
            stops = [i + 1 for i, w in enumerate(times) if w[0][-1] in "।.?!"]
            for sentence in np.split(np.arange(len(times)), stops):
                if len(sentence):
                    for idx in np.array_split(sentence, math.ceil(len(sentence) / CAPTION_WORDS)):
                        captions.append([times[i] for i in idx])
        silence(SCENE_GAP * pause)
        scenes.append({"visual": scene["visual"], "start": start, "end": now,
                       "captions": captions, "line_starts": line_starts})
    silence(TAIL)
    scenes[-1]["end"] = now
    return np.concatenate(parts), rate, scenes, now


# ---------- sound effects and music (generated here, so nothing to license) ----------
def effect(kind, rate):
    rng = np.random.default_rng(3)
    if kind == "whoosh":
        t = np.arange(int(0.38 * rate)) / rate
        noise = np.convolve(rng.standard_normal(len(t)), np.ones(24) / 24, "same")
        return 0.55 * noise * np.sin(np.pi * t / 0.38) ** 2
    if kind == "pop":
        t = np.arange(int(0.12 * rate)) / rate
        return 0.22 * np.sin(2 * np.pi * (420 * t + 1800 * t ** 2)) * np.exp(-t * 32)
    if kind == "tick":
        t = np.arange(int(0.03 * rate)) / rate
        return 0.10 * np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 160)
    t = np.arange(int(0.5 * rate)) / rate  # thud
    return 0.5 * np.sin(2 * np.pi * (75 * t - 30 * t ** 2)) * np.exp(-t * 9)


def soundtrack(voice, rate, scenes, music):
    """Mix scene-change whooshes, pops and ticks (read from the drawings) and soft music under the voice."""
    bed = np.zeros(len(voice), np.float32)

    def add(sound, at):
        i = max(0, int(at * rate))
        n = min(len(sound), len(bed) - i)
        if n > 0:
            bed[i:i + n] += sound[:n].astype(np.float32)

    for i, scene in enumerate(scenes):
        if i:
            add(0.6 * effect("whoosh", rate), scene["start"] - 0.28)  # mostly over before the first word
        if scene["visual"]["type"] != "scene":
            continue
        for e in ET.fromstring(scene_source(scene["visual"]["file"])).iter():
            if e.get("data-in", "").endswith("pop"):
                add(effect("pop", rate), scene["start"] + when(e.get("data-in").split(",")[0], scene["line_starts"]))
            if "data-sfx" in e.attrib:
                kind, at = e.get("data-sfx").split(",")
                add(effect(kind, rate), scene["start"] + when(at, scene["line_starts"]))
            if "data-count" in e.attrib:
                _, _, at, seconds = e.get("data-count").split(",")
                for k in np.arange(0, float(seconds), 0.07):
                    add(effect("tick", rate), scene["start"] + when(at, scene["line_starts"]) + k)
    if music:
        # Slow overlapping chords with no beat, so the music never fights the rhythm of the speech.
        length = 5.0
        t = np.arange(int(length * 1.5 * rate)) / rate
        swell = np.sin(np.pi * t / t[-1]) ** 1.5
        for n in range(int(len(voice) / rate / length) + 1):
            for k, note in enumerate([(45, 57, 64, 71), (41, 57, 60, 67), (48, 55, 64, 67), (43, 55, 62, 69)][n % 4]):
                hz = 440 * 2 ** ((note - 69) / 12)
                add(0.02 * swell * (np.sin(2 * np.pi * hz * t) + np.sin(2 * np.pi * hz * 1.003 * t + k)), n * length)
    return voice / max(np.abs(voice).max(), 1e-6) * 0.8 + bed


# ---------- drawing ----------
@lru_cache(None)
def font(size, weight="ExtraBold"):
    return ImageFont.truetype(str(ROOT / "assets/fonts" / f"Poppins-{weight}.ttf"), size)


def ease(t):
    return 1 - (1 - min(max(t, 0), 1)) ** 3


def wrap(text, f, width):
    if "\n" in str(text):
        return [line for part in str(text).split("\n") for line in wrap(part, f, width)]
    lines, current = [], ""
    for word in str(text).split():
        trial = f"{current} {word}".strip()
        if current and f.getlength(trial) > width:
            lines.append(current)
            current = word
        else:
            current = trial
    return lines + [current]


def fit(text, size, width, max_lines, weight="ExtraBold"):
    while True:
        f = font(size, weight)
        lines = wrap(text, f, width)
        if size <= 36 or (len(lines) <= max_lines and all(f.getlength(l) <= width for l in lines)):
            return f, lines
        size -= 4


def text_block(d, text, y, size, color, width=900, max_lines=4, weight="ExtraBold"):
    f, lines = fit(text, size, width, max_lines, weight)
    step = f.size * 1.2
    for i, line in enumerate(lines):
        d.text((W / 2, y + (i - (len(lines) - 1) / 2) * step), line, font=f, fill=color, anchor="mm")


@lru_cache(None)
def background(accent):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    glow = np.exp(-(((x - W / 2) / 620) ** 2 + ((y - 720) / 620) ** 2))[..., None]
    rgb = np.array([11, 15, 30]) + glow * np.array(accent) * 0.20
    return Image.fromarray(rgb.clip(0, 255).astype(np.uint8), "RGB")


@lru_cache(None)
def scene_source(name):
    return (SCENES / f"{name}.svg").read_text(encoding="utf-8")


def when(value, line_starts):
    """'0.5' is seconds into the scene; '1+0.2' is 0.2 s after the second line starts."""
    if "+" in value:
        line, offset = value.split("+")
        return line_starts[int(line)] + float(offset)
    return float(value)


def is_full(name):
    return 'viewBox="0 0 1080 1920"' in scene_source(name)


def render_scene(name, t, line_starts=(0,), duration=5):
    """Render an SVG drawing at time t. Elements can carry these attributes
    (WHEN is a time as described in when()):
    data-in="WHEN,KIND"             appear: pop, fade, up, left or right (pop needs data-at="x y")
    data-out="WHEN"                 fade away
    data-move="DX,DY,WHEN,SECONDS"  slide by an offset
    data-level="FROM,TO,WHEN,SECS"  resize a rect from its bottom edge, in percent of its height
    data-count="FROM,TO,WHEN,SECS"  animate a number; data-format="-{}%" sets the text
    data-pulse="LOW,HIGH,PERIOD"    opacity swings
    data-rise="DISTANCE,PERIOD,DELAY"  drift upward, fading in and out
    data-flow="DASH,PERIOD"         dashes travel along a stroke
    data-shake="AMOUNT,PERIOD"      jitter sideways
    data-bob="AMOUNT,PERIOD"        float up and down
    data-spin="PERIOD,X,Y"          rotate about a point"""
    import resvg_py
    root = ET.fromstring(scene_source(name))
    for e in root.iter():
        a, moves, alpha = e.attrib, [], float(e.get("opacity", 1))
        get = lambda key: a.pop(key).split(",")
        if "data-pulse" in a:
            low, high, period = map(float, get("data-pulse"))
            alpha *= low + (high - low) * (0.5 - 0.5 * math.cos(2 * math.pi * t / period))
        if "data-rise" in a:
            distance, period, delay = map(float, get("data-rise"))
            p = ((t - delay) / period) % 1 if t >= delay else 0
            alpha *= math.sin(math.pi * p)
            moves.append(f"translate(0 {-distance * p:.2f})")
        if "data-flow" in a:
            length, period = map(float, get("data-flow"))
            a["stroke-dashoffset"] = f"{-length * (t / period % 1):.2f}"
        if "data-move" in a:
            dx, dy, start, seconds = get("data-move")
            p = ease((t - when(start, line_starts)) / float(seconds))
            moves.append(f"translate({float(dx) * p:.2f} {float(dy) * p:.2f})")
        if "data-shake" in a:
            amount, period = map(float, get("data-shake"))
            moves.append(f"translate({amount * math.sin(2 * math.pi * t / period):.2f} 0)")
        if "data-bob" in a:
            amount, period = map(float, get("data-bob"))
            moves.append(f"translate(0 {amount * math.sin(2 * math.pi * t / period):.2f})")
        if "data-spin" in a:
            period, x, y = map(float, get("data-spin"))
            moves.append(f"rotate({360 * t / period:.2f} {x} {y})")
        if "data-level" in a:
            start, end, at, seconds = get("data-level")
            level = float(start) + (float(end) - float(start)) * ease((t - when(at, line_starts)) / float(seconds))
            y, height = float(a["y"]), float(a["height"])
            a["y"], a["height"] = f"{y + height * (1 - level / 100):.2f}", f"{height * level / 100:.2f}"
        if "data-count" in a:
            start, end, at, seconds = get("data-count")
            value = float(start) + (float(end) - float(start)) * ease((t - when(at, line_starts)) / float(seconds))
            e.text = a.pop("data-format", "{}").format(round(value))
        if "data-in" in a:
            at, how = get("data-in")
            q = (t - when(at, line_starts)) / 0.35
            alpha *= min(max(q * 2, 0), 1)
            rest = 1 - ease(q)
            if how == "pop":
                x, y = map(float, a.pop("data-at").split())
                u = min(max(q, 0), 1) - 1
                scale = max(0.01, 1 + 2.7 * u ** 3 + 1.7 * u ** 2)  # overshoots, then settles
                moves.append(f"translate({x} {y}) scale({scale:.3f}) translate({-x} {-y})")
            elif how != "fade":
                dx, dy = {"up": (0, 120), "left": (-700, 0), "right": (700, 0)}[how]
                moves.append(f"translate({dx * rest:.2f} {dy * rest:.2f})")
        if "data-out" in a:
            alpha *= 1 - min(max((t - when(a.pop("data-out"), line_starts)) / 0.25, 0), 1)
        if moves:
            a["transform"] = " ".join(moves + [a.get("transform", "")]).strip()
        if alpha < 1:
            a["opacity"] = f"{max(alpha, 0):.3f}"
    if is_full(name):  # a slow push-in, plus a small step closer as each new line starts
        zoom = 1 + 0.04 * min(t / max(duration, 0.1), 1)
        zoom += 0.03 * sum(ease((t - x) / 0.5) for x in line_starts[1:])
        w, h = W / zoom, H / zoom
        root.set("viewBox", f"{(W - w) / 2:.2f} {(H - h) * 0.4:.2f} {w:.2f} {h:.2f}")
    png = resvg_py.svg_to_bytes(svg_string=ET.tostring(root, encoding="unicode"), width=W // 2 if JOB.get("preview") else W, skip_system_fonts=True,
                                font_files=[str(f) for f in (ROOT / "assets/fonts").glob("*.ttf")])
    art = Image.open(io.BytesIO(bytes(png))).convert("RGBA")
    return art.resize((W, art.height * 2), Image.BILINEAR) if art.width < W else art


def draw_visual(image, d, v, t, accent, line_starts, duration):
    p = ease(t / 0.45)
    rise = (1 - p) * 70
    kind = v["type"]
    if kind == "title":
        text_block(d, v["text"], 700 + rise, 124, WHITE)
        d.rounded_rectangle((W / 2 - 170 * p, 1010, W / 2 + 170 * p, 1024), 7, fill=accent)
    elif kind == "stat":
        text_block(d, v["value"], 640 + rise, 300, accent, max_lines=1)
        text_block(d, v["label"], 900 + rise, 66, WHITE, max_lines=3)
    elif kind == "list":
        items = v["items"]
        step = min(190, 720 / len(items))
        top = 720 - step * (len(items) - 1) / 2
        # One line per item: reveal each item as its line is spoken.
        synced = len(items) == len(line_starts)
        for i, item in enumerate(items):
            q = ease((t - (line_starts[i] if synced else i * 0.5)) / 0.4)
            if q <= 0:
                continue
            x, y = 90 - (1 - q) * 1000, top + i * step
            d.rounded_rectangle((x, y - step * .42, x + 900, y + step * .42), 34, fill=PANEL)
            d.ellipse((x + 36, y - 40, x + 116, y + 40), fill=accent)
            d.text((x + 76, y), str(i + 1), font=font(46), fill=(11, 15, 30), anchor="mm")
            f, lines = fit(item, 54, 720, 1, "SemiBold")
            d.text((x + 150, y), lines[0], font=f, fill=WHITE, anchor="lm")
    elif kind == "battery":
        level = v["from"] + (v["to"] - v["from"]) * ease((t - 0.3) / 1.6)
        x0, y0, x1, y1 = 370, 440 + rise, 710, 960 + rise
        d.rounded_rectangle((470, y0 - 42, 610, y0 + 20), 18, fill=MUTED)
        d.rounded_rectangle((x0, y0, x1, y1), 52, fill=PANEL, outline=MUTED, width=12)
        full = y1 - y0 - 56
        if level > 3:
            d.rounded_rectangle((x0 + 28, y1 - 28 - full * level / 100, x1 - 28, y1 - 28), 28, fill=accent)
        d.text((W / 2, (y0 + y1) / 2), f"{level:.0f}%", font=font(96), fill=WHITE,
               anchor="mm", stroke_width=8, stroke_fill=(11, 15, 30))
        text_block(d, v["label"], 1070 + rise, 60, WHITE, max_lines=2)
    elif kind == "scene":
        art = render_scene(v["file"], t, line_starts, duration)
        if is_full(v["file"]):
            image.paste(art.convert("RGB"))
            return
        text_block(d, v["text"], 285, 92, WHITE, max_lines=1)
        art.putalpha(art.getchannel("A").point(lambda a: int(a * p)))
        image.paste(art, (0, int(400 + rise)), art)
    elif kind == "settings":
        # A generic phone whose menu rows light up in turn, then the option switches on.
        text_block(d, v["brand"], 250, 84, accent, max_lines=1)
        d.rounded_rectangle((170, 340 + rise, 910, 1150 + rise), 70, fill=(18, 24, 44), outline=MUTED, width=10)
        d.rounded_rectangle((470, 368 + rise, 610, 384 + rise), 8, fill=MUTED)
        rows = [*v["path"], v["option"]]
        step = min(170, 690 / len(rows))
        pace = (duration * 0.6 - 0.3) / (len(rows) - 1)  # option is on for the last 40%
        for i, row in enumerate(rows):
            y = 420 + rise + step * (i + .5)
            q = ease((t - 0.3 - i * pace) / 0.3)
            last = i == len(rows) - 1
            box = (210, y - step * .42, 870, y + step * .42)
            d.rounded_rectangle(box, 28, fill=PANEL, outline=accent if q > 0.5 else PANEL, width=5)
            f, lines = fit(row, 50, 440 if last else 540, 1, "SemiBold")
            d.text((245, y), lines[0], font=f, fill=WHITE if q > 0.5 else MUTED, anchor="lm")
            if last:
                d.rounded_rectangle((730, y - 32, 840, y + 32), 32, fill=accent if q > 0.5 else MUTED)
                x = 762 + 46 * q
                d.ellipse((x - 25, y - 25, x + 25, y + 25), fill=WHITE)
            else:
                d.line([(815, y - 16), (832, y), (815, y + 16)], fill=MUTED, width=7, joint="curve")


def draw_caption(d, chunk, t, accent):
    f = font(76)
    while sum(f.getlength(w + " ") for w, *_ in chunk) > 960 and f.size > 44:
        f = font(f.size - 4)
    space = f.getlength(" ")
    x = (W - sum(f.getlength(w) for w, *_ in chunk) - space * (len(chunk) - 1)) / 2
    for word, start, end in chunk:
        color = accent if start <= t < end else WHITE
        d.text((x, CAPTION_Y), word, font=f, fill=color, anchor="lm",
               stroke_width=9, stroke_fill=(0, 0, 0))
        x += f.getlength(word) + space





def init_worker(job):
    JOB.update(job)


def draw_frame(n):
    t, scenes, accent = n / FPS, JOB["scenes"], JOB["accent"]
    index = next((i for i, s in enumerate(scenes) if t < s["end"]), len(scenes) - 1)
    scene = scenes[index]

    def picture(s):
        image = background(accent).copy()
        draw_visual(image, ImageDraw.Draw(image), s["visual"], t - s["start"], accent, s["line_starts"],
                    s["end"] - s["start"])
        return image

    image = picture(scene)
    p = ease((t - scene["start"]) / TRANSITION)
    if index and p < 1 and scene["visual"]["type"] == "scene":  # push the previous scene upward
        both = picture(scenes[index - 1])
        both.paste(both.crop((0, int(H * p), W, H)), (0, 0))
        both.paste(image, (0, H - int(H * p)))
        image = both
    d = ImageDraw.Draw(image)
    current = [c for c in scene["captions"] if c[0][1] <= t]
    if current:
        draw_caption(d, current[-1], t, accent)
    d.rectangle((0, 0, W * t / JOB["total"], 10), fill=accent)
    if JOB["preview"]:
        d.text((W / 2, 130), "DRAFT", font=font(48), fill=MUTED, anchor="mm")
        image = image.resize((W // 2, H // 2), Image.BILINEAR)
    return image.tobytes()


# ---------- output ----------
def render(doc, name, preview, fmt):
    audio, rate, scenes, total = synthesize(doc)
    if total > MAX_SECONDS:
        sys.exit(f"Script runs {total:.1f}s; the limit is {MAX_SECONDS}s. Shorten it.")
    if any(s["visual"]["type"] == "scene" and is_full(s["visual"]["file"]) for s in scenes):
        audio = soundtrack(audio, rate, scenes, doc.get("music", True))
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    wav = out / f"{name}.wav"
    target = out / f"{name}{'-preview' if preview else ''}.{fmt}"
    partial = target.with_suffix(f".part.{fmt}")
    with wave.open(str(wav), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes((audio.clip(-1, 1) * 32767).astype("<i2").tobytes())
    accent = tuple(int(doc.get("accent", "#22D3A6").lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    job = {"scenes": scenes, "accent": accent, "total": total, "preview": preview}
    size = f"{W // 2}x{H // 2}" if preview else f"{W}x{H}"
    if fmt == "webm":
        codec = ["-c:v", "libvpx-vp9", "-crf", "24", "-b:v", "0", "-deadline", "good",
                 "-cpu-used", "5" if preview else "3", "-row-mt", "1", "-tile-columns", "2",
                 "-threads", "8", "-c:a", "libopus", "-b:a", "128k"]
    else:
        codec = ["-c:v", "libx264", "-preset", "veryfast" if preview else "medium", "-crf", "19",
                 "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart"]
    command = [imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
               "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", size, "-r", str(FPS), "-i", "-",
               "-i", str(wav), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
               "-pix_fmt", "yuv420p", *codec, str(partial)]
    workers = min(8, max(1, (os.cpu_count() or 2) // 2))
    encoder = subprocess.Popen(command, stdin=subprocess.PIPE)
    try:
        with mp.get_context("spawn").Pool(workers, init_worker, (job,)) as pool:
            for frame in pool.imap(draw_frame, range(math.ceil(total * FPS)), chunksize=4):
                encoder.stdin.write(frame)
    finally:
        encoder.stdin.close()
        code = encoder.wait()
        wav.unlink()
    if code:
        sys.exit("ffmpeg failed")
    partial.replace(target)
    print(f"{target}  ({total:.1f}s)")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["check", "preview", "render"])
    parser.add_argument("script")
    parser.add_argument("--format", choices=["webm", "mp4"], default="webm")
    args = parser.parse_args()
    doc = load(args.script)
    if args.command == "check":
        total = synthesize(doc)[3]
        print(f"{doc['title']}  [{doc['status']}]  {total:.1f}s\n")
        for n, scene in enumerate(doc["scenes"], 1):
            print(f"{n}. ({scene['visual']['type']}) " + " ".join(l["show"] for l in scene["lines"]))
        if total > MAX_SECONDS:
            sys.exit(f"\nToo long: the limit is {MAX_SECONDS}s")
        return
    if args.command == "render" and doc["status"] != "approved":
        sys.exit("This script is still a draft. Review it, set 'status: approved', then render.")
    render(doc, Path(args.script).stem, args.command == "preview", args.format)


if __name__ == "__main__":
    main()
