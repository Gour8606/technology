"""Checks before and after rendering: sourced facts, drawing layout, spoken words, and the video file."""
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import imageio_ffmpeg
import numpy as np
from PIL import Image

import shorts

RIGHT, ART_BOTTOM, TEXT_BOTTOM = 950, 1180, 1480  # see "Layout" in CLAUDE.md
SHAPES = {"path", "rect", "circle", "ellipse", "line", "polyline", "polygon", "text", "image", "use"}


def check_facts(doc):
    facts, problems = doc.get("facts") or [], []
    if not facts:
        return ["no `facts:` list: add each claim with `claim`, `source`, `checked` (a date), and `estimate: true` if it is one"]
    for n, fact in enumerate(facts, 1):
        missing = [k for k in ("claim", "source", "checked") if not fact.get(k)]
        if missing:
            problems.append(f"fact {n} has no {', '.join(missing)}")
        elif not str(fact["source"]).startswith("https://"):
            problems.append(f"fact {n}: `source` must be a web address")
    claims = " ".join(str(f.get("claim", "")) for f in facts)
    known = set(re.findall(r"\d+(?:\.\d+)?", claims))
    for n, scene in enumerate(doc["scenes"], 1):
        for line in scene["lines"]:
            for number in re.findall(r"\d+(?:\.\d+)?(?=%|°| साल| year)", line["show"]):
                if number not in known:
                    problems.append(f"scene {n}: {number} in \"{line['show']}\" is not in any fact")
    return problems


def text_boxes(name, starts, duration):
    """Yield (text, box) for each text in a drawing, as it sits at the end of the scene, fully zoomed in."""
    source = shorts.scene_source(name)
    count = sum(e.tag.endswith("}text") for e in ET.fromstring(source).iter())
    original = shorts.scene_source
    for k in range(count):
        root, seen, label = ET.fromstring(source), -1, ""
        for e in root.iter():
            for key in ("data-out", "data-shake", "data-bob", "data-pulse"):
                e.attrib.pop(key, None)
            tag = e.tag.split("}")[-1]
            seen += tag == "text"
            if tag == "text" and seen == k:
                target, label = e, "".join(e.itertext())
            elif tag in SHAPES:
                e.set("display", "none")
        label = label or target.get("data-format", "").format((target.get("data-count") or ",").split(",")[1])
        shorts.scene_source = lambda _, s=ET.tostring(root, encoding="unicode"): s
        try:
            box = shorts.render_scene(name, duration, starts, duration).getchannel("A").getbbox()
        finally:
            shorts.scene_source = original
        if box:
            yield label, box


def check_drawings(scenes):
    problems = []
    for n, scene in enumerate(scenes, 1):
        visual = scene["visual"]
        if visual["type"] != "scene" or not shorts.is_full(visual["file"]):
            continue
        for label, (x0, y0, x1, y1) in text_boxes(visual["file"], scene["line_starts"], scene["end"] - scene["start"]):
            where = f"scene {n} ({visual['file']}): \"{label}\""
            if x0 < 20:
                problems.append(f"{where} starts at x={x0}, too close to the left edge")
            if x1 > RIGHT and y1 > 700:  # the buttons sit beside the lower part of the picture
                problems.append(f"{where} ends at x={x1}, under YouTube's buttons (limit {RIGHT})")
            if y1 > TEXT_BOTTOM:
                problems.append(f"{where} reaches y={y1}, under YouTube's title (limit {TEXT_BOTTOM})")
            elif y0 < shorts.CAPTION_Y + 60 and y1 > ART_BOTTOM + 20:
                problems.append(f"{where} reaches y={y1} and may touch the captions (limit {ART_BOTTOM})")
    return problems


def check_speech(doc, audio, rate, scenes):
    """Listen to the finished voice, with pauses already adjusted, for skipped or misread words."""
    if doc.get("language", "hi") != "hi":
        return []
    import onnx_asr
    import takes
    problems = []
    model = onnx_asr.load_model("nemo-conformer-ctc", shorts.ROOT / "models/indicconformer-hi", quantization="int8")
    for n, (scene, timing) in enumerate(zip(doc["scenes"], scenes), 1):
        clip = audio[int(timing["start"] * rate):int(timing["end"] * rate)]
        clip = shorts.filtered(clip / max(np.abs(clip).max(), 1e-6) * 0.8, rate, "anull", 16000)[0]
        heard = model.recognize(np.pad(clip, 16000), sample_rate=16000)
        said = " ".join(line["say"] for line in scene["lines"])
        error, missed = takes.compare(said, heard)
        lost = [w for w, m in zip([w for w in said.split() if takes.plain(w)], missed) if m >= 0.25]
        if lost:
            problems.append(f"scene {n}: misheard {' '.join(lost)} (heard: {heard}). Listen, or run `takes`")
    return problems


def check_video(path, seconds, newest):
    problems = []
    if path.stat().st_mtime < newest:
        problems.append("the video is older than its script, drawings or shorts.py: render it again")
    # The moving progress bar would hide a frozen picture, so freezes are looked for below it.
    log = subprocess.run(
        [imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-nostats", "-i", str(path), "-filter_complex",
         "[0:v]scale=270:480,split[a][b];[a]blackdetect=d=0.1[v1];[b]crop=iw:ih*0.55:0:ih*0.04,freezedetect=n=0.0005:d=2.5[v2];"
         "[0:a]silencedetect=n=-45dB:d=1,ebur128=peak=true:framelog=quiet[a1]",
         "-map", "[v1]", "-map", "[v2]", "-map", "[a1]", "-f", "null", "-"], capture_output=True, text=True).stderr
    video = re.search(r"Stream #0.*Video: .*", log)[0]
    size = tuple(map(int, re.search(r"(\d{3,4})x(\d{3,4})", video).groups()))
    if size not in ((1080, 1920), (540, 960)):
        problems.append(f"the size is {size[0]}x{size[1]}")
    if "bt709" not in video:
        problems.append("the colours are not labelled BT.709")
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).groups()
    length = int(h) * 3600 + int(m) * 60 + float(s)
    if abs(length - seconds) > 0.3:
        problems.append(f"the video lasts {length:.1f}s but the script makes {seconds:.1f}s")
    loud = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])
    peak = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    if abs(loud - shorts.LOUDNESS) > 0.7:
        problems.append(f"loudness is {loud} LUFS (target {shorts.LOUDNESS})")
    if peak > -0.5:
        problems.append(f"sound peaks at {peak} dB, close to distorting")
    problems += [f"black picture from {a}s to {b}s" for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)]
    problems += [f"the picture stops moving at {t}s" for t in re.findall(r"freeze_start: ([\d.]+)", log)]
    problems += [f"silence from {t}s" for t in re.findall(r"silence_start: ([\d.]+)", log)]
    return problems


def contact_sheet(path, scenes, target):
    """Two frames per scene: just after its last line starts, and near its end."""
    times = [t for s in scenes for t in (s["start"] + s["line_starts"][-1] + 0.6, s["end"] - 0.15)]
    frames = []
    for t in times:
        raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(path),
                              "-frames:v", "1", "-vf", "scale=360:640", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        if len(raw) == 360 * 640 * 3:
            frames.append(Image.frombytes("RGB", (360, 640), raw))
    columns = 8
    sheet = Image.new("RGB", (columns * 368, -(-len(frames) // columns) * 648), "white")
    for i, frame in enumerate(frames):
        sheet.paste(frame, (i % columns * 368 + 4, i // columns * 648 + 4))
    sheet.save(target)


def run(doc, script):
    """Print each check's result. Returns True if nothing needs attention."""
    name = Path(script).stem
    audio, rate, scenes, total = shorts.synthesize(doc)
    results = {"Facts": check_facts(doc), "Drawings": check_drawings(scenes), "Speech": check_speech(doc, audio, rate, scenes),
               "Length": [] if 25 <= round(total) <= 40 else [f"{total:.1f}s; aim for 25-40s"]}
    files = [Path(script), Path(shorts.__file__), *(shorts.SCENES / f"{s['visual']['file']}.svg" for s in scenes
                                                    if s["visual"]["type"] == "scene")]
    videos = [p for p in (shorts.ROOT / "out").glob(f"{name}*") if re.fullmatch(re.escape(name) + r"(-preview)?\.(webm|mp4)", p.name)]
    if videos:
        video = max(videos, key=lambda p: p.stat().st_mtime)
        results[f"Video ({video.name})"] = check_video(video, total, max(f.stat().st_mtime for f in files))
        sheet = shorts.ROOT / "out" / f"{name}-sheet.png"
        contact_sheet(video, scenes, sheet)
    for title, problems in results.items():
        print(f"{'!!' if problems else 'ok'}  {title}" + "".join(f"\n      - {p}" for p in problems))
    print(f"\nLook through the frames: {sheet}" if videos else "\nNo video yet: run `preview`, then `qa` again.")
    return not any(results.values())
