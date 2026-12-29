# Animation, rendering and encoding tools for programmatic vertical explainers

Checked 2026-12-29. "Local test" = measured on this i7-14700 with the project's own `shorts.py`, SVG scenes and bundled ffmpeg, without installing anything or changing project files. No alternative renderer was installed, so none of them was benchmarked here. Other jobs were running (load average ~10-15), so treat timings as approximate.

## Should the current renderer be extended or replaced, and how do the alternatives compare?

### Takeaway
Extend it. It is already deterministic, shapes Hindi correctly, is free of licence limits and is fast enough. HyperFrames (Apache-2.0, HTML/GSAP, built for agents) is the only alternative worth a trial, for occasional scenes needing effects that SVG cannot do well.

### Cited Findings

| Tool | Version / activity | Licence for a solo monetised creator | Headless Linux, determinism, audio, Devanagari | Verdict |
|---|---|---|---|---|
| Current (resvg-py + Pillow) | resvg_py 0.6.0, embedding resvg 0.51.0 (local test) | resvg [Apache-2.0](https://github.com/linebender/resvg), binding [MIT](https://github.com/baseplate-admin/resvg-py) | Same frame rendered 5 times was identical; Devanagari correct (local tests) | Keep |
| HyperFrames | [v0.10.81, 2026-12-29](https://github.com/heygen-com/hyperframes/releases); very fast-moving, pre-1.0 | [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE), no size limit in the licence. Hosted Studio has [paid plans](https://github.com/heygen-com/hyperframes/blob/main/README.md), not needed for the CLI | [Seeks each frame; BeginFrame capture on Linux; mixes `<audio>`](https://hyperframes.heygen.com/concepts/determinism). Chrome text | Trial only |
| Remotion | [v4.0.552, 2026-12-28](https://github.com/remotion-dev/remotion/releases) | Source-available. [Free for individuals and for-profits up to 3 employees, commercial use included](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md). Otherwise [$25/person/month, or $0.01/render with $100/month minimum](https://www.remotion.dev/docs/license/faq) | [Chrome Headless Shell; glibc 2.35+](https://www.remotion.dev/docs/miscellaneous/linux-dependencies) | Capable, but React and a size limit |
| Motion Canvas | [Last release v3.17.2, Dec 2024](https://github.com/motion-canvas/motion-canvas/releases) | [MIT](https://github.com/motion-canvas/motion-canvas/blob/main/LICENSE) | [Docs describe an editor RENDER button producing an image sequence](https://motioncanvas.io/docs/rendering); no headless route documented there | Skip |
| Revideo | [npm 0.11.0, 2026-07-10](https://www.npmjs.com/package/@revideo/core); repo now [midrender/revideo](https://github.com/midrender/revideo) | [MIT](https://github.com/midrender/revideo) | [Headless `renderVideo()`, audio components; PostHog telemetry, opt out with `DISABLE_TELEMETRY=true`](https://github.com/midrender/revideo/blob/main/README.md) | Skip: smaller, quieter project |
| Manim Community | [v0.22.1, 2026-10-27](https://github.com/ManimCommunity/manim/releases) | [MIT](https://github.com/ManimCommunity/manim) | [Text uses Pango, documented for non-English scripts](https://docs.manim.community/en/stable/guides/using_text.html); Devanagari not named | Only for maths/graph videos |
| Rive | Runtimes active | [MIT runtimes](https://github.com/rive-app/rive-runtime), but [free-plan runtime exports carry a Rive splash screen; Cadet is $17/seat/month or $108/year](https://rive.app/docs/account-admin/pricing.md) | GUI-first authoring | Reject: fails the free test |
| Lottie: ThorVG | [v1.1.4, 2026-11-19](https://github.com/thorvg/thorvg/releases) | [MIT](https://github.com/thorvg/thorvg); [`thorvg-python` is LGPL](https://pypi.org/project/thorvg-python/) | [Lottie by default, optional expressions, frame seeking](https://github.com/thorvg/thorvg/blob/main/README.md); complex shaping not documented | Best option if importing Lottie assets |
| Lottie: rlottie | [Last tagged release v0.2, 2020](https://github.com/Samsung/rlottie/releases) | [Mostly MIT, with other-licensed parts](https://github.com/Samsung/rlottie/blob/master/COPYING); [`rlottie-python` LGPL](https://pypi.org/project/rlottie-python/) | - | Prefer ThorVG |
| GSAP | [npm 3.15.1, 2026-11-04](https://www.npmjs.com/package/gsap) | Not open source, but [free commercially, including MorphSVG and SplitText; bars no-code animation builders competing with Webflow](https://gsap.com/community/standard-license/). Page does not mention rendered video | Needs a browser | Only inside HyperFrames |
| anime.js | [v5.1.0, 2026-12-16](https://github.com/juliangarnier/anime/releases) | [MIT](https://github.com/juliangarnier/anime) | Needs a browser | Cleaner licence than GSAP |
| Theatre.js | [Last push Aug 2024](https://github.com/theatre-js/theatre) | [Apache-2.0](https://github.com/theatre-js/theatre/blob/main/LICENSE) | Browser | Skip: dormant |
| Three.js | [r188, 2026-12-21](https://github.com/mrdoob/three.js/releases) | [MIT](https://github.com/mrdoob/three.js) | Needs WebGL in a browser | Only for real 3D |
| skia-python | [144.1, 2026-10-20](https://pypi.org/project/skia-python/) | [BSD-3-Clause](https://github.com/kyamagu/skia-python/blob/main/LICENSE) | [Wheels for CPython 3.9-3.15; Linux needs OpenGL, libEGL and fontconfig](https://github.com/kyamagu/skia-python/blob/main/README.md); shaping support not stated | Later option |
| pycairo | [1.29.2, 2026-10-04](https://github.com/pygobject/pycairo/releases) | [LGPL-2.1 or MPL-1.1](https://github.com/pygobject/pycairo/blob/main/COPYING) | No Linux wheel [on PyPI](https://pypi.org/project/pycairo/) | No gain over resvg |
| Blender (`bpy`) | [5.3.1, 2026-12-08](https://pypi.org/project/bpy/) | GPL-3.0 for the software | [Wheel needs Python 3.13 exactly](https://pypi.org/project/bpy/), which is not one of the versions listed for this machine; [Devanagari shaping was reported broken](https://projects.blender.org/blender/blender/issues/105875) | Skip |
| Raw Chromium screenshots (Playwright) | [1.66.1, 2026-12-18](https://pypi.org/project/playwright/) | Apache-2.0 | You must build the seeking and capture layer | HyperFrames already does this |

- HyperFrames forbids wall-clock time, unseeded randomness and mid-render fetching, and its linter flags them — [determinism docs](https://hyperframes.heygen.com/concepts/determinism).
- HyperFrames telemetry is on by default outside the EU/EEA/UK/Switzerland, though the first run only shows a notice. Opt out with `HYPERFRAMES_NO_TELEMETRY` or `DO_NOT_TRACK`. Workers default to auto (1-24), about 256 MB each — [CLI docs](https://hyperframes.heygen.com/packages/cli).
- HyperFrames needs Node 22.19+, plus FFmpeg and FFprobe — [CLI docs](https://hyperframes.heygen.com/packages/cli). Local check: Node v25 is present, but there is no system `ffmpeg`, only the copy bundled with imageio-ffmpeg.
- HyperFrames' own example: 300 frames at 1920x1080 took 9.8 s or 25.0 s depending on one CSS declaration, on the author's machine — [performance guide](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/performance.mdx).
- ThorVG claims 2.23x Skia's CPU performance, on an Apple M2 Max; this is a vendor benchmark — [ThorVG README](https://github.com/thorvg/thorvg/blob/main/README.md).
- Another 2026 entrant, html-video, uses HyperFrames as its default engine — [nexu-io/html-video](https://github.com/nexu-io/html-video).

### Inferences
- HyperFrames' example works out at 12-31 fps against 38 fps (8 workers) to 62-82 fps (20-28 workers) locally for the current renderer. Machines and content differ, so this shows only that a switch offers no evident speed gain.
- Replacing the renderer would mean porting captions, line-based timing (`1+0.2`), sound cues and every scene, for effects mostly achievable in SVG.
- `render_scene` already exposes line start times to the drawings, so audio sync is a strength of the current design.
- Chrome-based tools should shape Devanagari properly, since Chrome uses HarfBuzz; not tested here.
- A sensible bridge: let one scene be a pre-rendered PNG sequence, so HyperFrames, ThorVG or Manim can supply a single shot without replacing anything.

### Gaps
- No like-for-like speed test of alternatives on this CPU (installs were out of scope).
- Remotion's determinism was not covered on the pages read.
- Blender 5.x shaping status is unconfirmed: its tracker refused automated access, and the evidence is from older reports.
- Whether HyperFrames local rendering ever needs an account is not stated outright; the docs describe sign-in as optional for telemetry linking.

## Which additions give the most visual improvement at the lowest cost?

### Takeaway
Add a small set of attributes in Python: selectable easings, path drawing, squash and stretch, staggering, jointed character parts and seeded particles. None needs a new renderer, and most need no new library.

### Cited Findings
- resvg supports only static SVG and has no plans for animation, so evaluating attributes per frame in Python is the right approach — [resvg README](https://github.com/linebender/resvg/blob/main/README.md).
- resvg 0.51.0 made `pathLength` scale dash arrays and offsets — [changelog](https://github.com/linebender/resvg/blob/main/CHANGELOG.md). Local test: with `pathLength="1" stroke-dasharray="1" stroke-dashoffset=".5"`, exactly half a line was drawn. Line drawing therefore needs no path-length library.
- Local test: Gaussian blur, masks and `mix-blend-mode: multiply` all render in the installed version.
- resvg 0.51.0 describes its new filter code as "multiple times faster" — [changelog](https://github.com/linebender/resvg/blob/main/CHANGELOG.md). Local test: a blurred 500 px circle added about 53 ms to a frame (83 ms against 30 ms for a plain rectangle).
- svgpathtools 1.8.0 (2026-09-05), MIT — [PyPI](https://pypi.org/project/svgpathtools/).
- svgelements 1.9.6, MIT, last released 2023 — [PyPI](https://pypi.org/project/svgelements/).
- pytweening 1.2.0, MIT on PyPI and BSD-3-Clause according to GitHub's detection, last released 2024 — [PyPI](https://pypi.org/project/pytweening/), [GitHub](https://github.com/asweigart/pytweening).
- `easing-functions` is GPL 3.0 and dates from 2021 — [PyPI](https://pypi.org/project/easing-functions/).
- skia-pathops 0.9.2, BSD-3-Clause, for boolean path operations — [PyPI](https://pypi.org/project/skia-pathops/).

### Inferences
Suggested order. Effort is a judgement, not a measurement.

| Priority | Addition | How | Render cost |
|---|---|---|---|
| 1 | Named easings, including spring, anticipation, in-out | ~20 lines of Python; no library needed | None |
| 1 | `data-draw="WHEN,SECS"` | `pathLength=1` plus dash offset | Negligible |
| 1 | `data-squash` | Non-uniform scale about a base point, preserving area | Negligible |
| 1 | Keyframes and stagger | Generic `data-keys` for x, y, scale, rotation, opacity; delay per child | Negligible |
| 2 | Character rigs | Nested groups with pivots, plus blink and mouth shapes; the voice's loudness could drive the mouth | Small |
| 2 | Particles | Python emits seeded circles or paths, so frames stay repeatable | Small if capped |
| 2 | Animated masks and wipes | Move shapes inside `clipPath` or `mask` | Small to moderate |
| 3 | Morphing | Interpolate paths sharing the same commands; svgpathtools can resample mismatched shapes | Small |
| 3 | Motion blur | Average 4 sub-frames only during fast moves and transitions | About 4x on those frames |
| 4 | 60 fps | Change `FPS`, after checking timing constants | About 2x render time |

- Existing motion uses one ease-out cubic (plus the pop overshoot), so easing variety is likely to be the most visible change for the least work.
- 60 fps suits smooth pans but does little for poor timing; 30 fps is a reasonable default for flat explainers.

### Gaps
- No evidence was found measuring which effects improve Shorts retention; the ranking is design judgement.
- skia-python's motion-blur, shader and text-shaping capabilities were not tested.

## Do Pillow and resvg shape Devanagari correctly?

### Takeaway
Yes, both do in the installed versions. The one risk is Pillow falling back to basic layout, which breaks Hindi badly.

### Cited Findings
- Local test: Pillow 13.0.0 reports Raqm 0.11.0, HarfBuzz 14.5.0 and FriBiDi 1.0.13 available.
- Local test: "स्मार्टफ़ोन क्षेत्र हिन्दी कार्ड विद्युत शक्ति चार्जिंग ट्रिक श्री" in Poppins ExtraBold rendered with correct conjuncts, reph and vowel order in both Pillow (Raqm) and resvg. With Pillow's BASIC layout, the same text showed visible halants and misplaced vowel signs.
- Pillow wheels since 8.2.0 include a modified libraqm that loads FriBiDi at runtime — [Pillow docs](https://pillow.readthedocs.io/en/stable/installation/building-from-source.html).
- resvg moved from rustybuzz to harfrust for shaping in 0.48.0 — [changelog](https://github.com/linebender/resvg/blob/main/CHANGELOG.md).

### Inferences
- Add a start-up check, `PIL.features.check("raqm")`, that stops the run if false. This guards a new machine where FriBiDi is missing.
- Draw captions word by word, as now. Splitting inside a word for letter-by-letter effects would break conjuncts; split on grapheme clusters at minimum, and preferably animate whole words.

### Gaps
- Only one font and one test phrase set were checked, by eye.

## How can rendering or encoding be faster, and what does YouTube recommend?

### Takeaway
Drawing frames, not encoding, is the bottleneck, and more workers is the easy gain. For upload, YouTube recommends MP4/H.264. Fix the colour conversion before tuning anything else.

### Cited Findings

**Two defects found in the current output (local tests)**
- Colour matrix: `shorts.py` sets no matrix, and ffmpeg's default conversion used BT.601. RGB (142,32,54) gave Y=74, identical to forced BT.601; BT.709 gives 65. The existing `out/battery-experiment-hindi.webm` carries no colour tags. YouTube specifies BT.709 for SDR — [YouTube Help](https://support.google.com/youtube/answer/1722171?hl=en).
- Frame height: with the slow zoom, `render_scene` returned 1920 rows on only 252 of 600 test frames; others were 1919 (54), 1921 (258) or 1922 (36). Pasting hides the extra rows, but a 1919-row frame leaves one row of background showing at the bottom.

**Frame drawing (local tests)**
- One scene frame takes about 84-167 ms in one process. Parsing plus fonts is only about 1-2 ms. A plain full-screen rectangle still costs about 30 ms, and decoding the PNG afterwards costs 5-13 ms. Captions cost about 2 ms.
- `resvg_py` 0.6.0 exposes only `svg_to_bytes` (PNG output), so the PNG round trip cannot be skipped with this binding.

| Workers | Frames per second (two runs) |
|---|---|
| 8 (current) | 38, 39 |
| 14 | 53, 54 |
| 20 | 62, 65 |
| 28 | 67, 82 |

**Encoding (local test: 600 frames of project scenes with captions, 1080x1920; VMAF against a lossless reference)**

| Encoder | Seconds | kbps | VMAF |
|---|---|---|---|
| VP9 crf 24, cpu-used 3 (current final) | 10.8 | 2936 | 98.4 |
| VP9 crf 24, cpu-used 5 | 16.5 | 3100 | 98.3 |
| x264 medium crf 19 (current MP4) | 1.9 | 1642 | 98.0 |
| x264 slow crf 16 | 2.3 | 2188 | 98.3 |
| x264 veryfast crf 16 | 1.2 | 2362 | 97.8 |
| SVT-AV1 preset 6, crf 24 | 4.5 | 1886 | 98.3 |

- `cpu-used 5` was slower than 3 in both runs. The cause was not investigated.

**Intel UHD 770**
- Raptor Lake-S can encode H.264, HEVC and VP9 in hardware, but only decode AV1 — [Intel media-driver](https://github.com/intel/media-driver/blob/master/README.md).
- Local check: not usable today. ffmpeg stops because `libva-drm.so.2` is missing, and no Intel media driver is installed. The user account does have access to `/dev/dri/renderD128`, and Ubuntu offers `intel-media-va-driver`.

**YouTube upload**
- Recommended: MP4 with Fast Start, H.264 High Profile, progressive, 2 B-frames, closed GOP of half the frame rate, 4:2:0, BT.709, 48 kHz AAC-LC or Opus. 1080p SDR is listed at 8 Mbps for 24-30 fps and 12 Mbps for 48-60 fps, with "no bitrate limit required" — [YouTube Help](https://support.google.com/youtube/answer/1722171?hl=en).
- WebM and HEVC are on the supported list; AV1 is not mentioned — [YouTube Help](https://support.google.com/youtube/troubleshooter/2888402?hl=en).

### Inferences
- Colour fix: add `-vf scale=out_color_matrix=bt709:out_range=tv` and `-colorspace bt709 -color_primaries bt709 -color_trc bt709`. Colours will change slightly from existing videos.
- Height fix: pass `height` as well as `width` to resvg, or crop and pad to 1920; confirm it does not distort.
- Raise the worker cap from 8 to about 20. That is roughly 1.6x faster drawing; 28 gained little more and leaves nothing for the encoder. RAM use at 20 workers was not measured.
- A 49 s video is about 1,460 frames: around 38 s of drawing at 8 workers, around 23 s at 20, before encoder contention.
- Keep WebM as the user's chosen default. For upload, x264 slow at crf 16 matches the current VP9 quality at about a fifth of the encoding time and fits YouTube's recommendation. YouTube's 8 Mbps is not a target flat artwork needs to reach at constant quality.
- Quick Sync is not worth setting up: x264 already encodes at over 250 fps, far faster than frames are drawn.
- SVT-AV1 gives smaller files, which has little value for an upload, and AV1 is absent from YouTube's list.
- Caching static layers could help, but the slow zoom changes every full-screen frame, so a cached layer would need resampling. Leave it until 60 fps or motion blur makes drawing time painful.

### Gaps
- No Shorts-specific encoding page from YouTube was found; the recommendations are the general ones.
- Hardware encoding speed and quality were not measured, because drivers are missing.
- VMAF is trained mostly on natural video, so small differences on flat artwork mean little.
