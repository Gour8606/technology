# Pipelines, captions, automated QA, retention evidence and free helpers (as of 29 December 2026)

Labels: **[official]** = YouTube/Google or the project itself; **[study]** = academic; **[measured here]** = read-only test run on this machine on 2026-12-29 with the project's bundled ffmpeg 9.0.2; **[industry]** = vendor data or marketing, treat as weak. GitHub stars and push dates came from the GitHub API on 2026-12-29. Repo features are what READMEs claim; none of these tools was installed or run.

## 1. Open-source generators: what is worth copying?

### Takeaway
No generator found is a better base than the current one: most of the popular ones assemble stock footage or need cloud services. The 2026 wave of coding-agent video skills is the useful part. Borrow their process: a fact ledger, machine lint, safe-zone stills and post-render checks. **howznguyen/shorts-kit** (MIT) is the closest match to this workflow.

### Cited Findings

| Project | Licence | Stars / last push | Architecture | Copy | Not suitable |
|---|---|---|---|---|---|
| [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | MIT | 151k / 2026-12-28 | LLM script, stock clips, TTS, subtitles, music; web UI | Word-by-word subtitle option with spring pop; voice preview | Pexels/Pixabay/Coverr footage; default voice is Edge TTS (cloud) |
| [ShortGPT](https://github.com/RayVentura/ShortGPT) | MIT | 8.3k / 2025-02-10 (stale) | LLM-oriented JSON editing language | Little; the YAML already does this | OpenAI, ElevenLabs/EdgeTTS, Pexels |
| [short-video-maker](https://github.com/gyoridavid/short-video-maker) | MIT | 1.6k / **archived** | Kokoro, Whisper, Remotion, Pexels, MCP/REST | Nothing specific | English voice only; Pexels; archived |
| [RedditVideoMakerBot](https://github.com/elebumm/RedditVideoMakerBot) | **GPL-3.0** | 12.6k / 2026-12-28 | Reddit screenshots over background video | Nothing | Reposted content; GPL code |
| [MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2) | **AGPL-3.0** | not retrieved / 2026-12-25 | Not reviewed | Nothing | AGPL |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) (moved from calesthio/) | **AGPL-3.0** | 92k / 2026-12-28 | Agent-driven YAML pipelines; Remotion or FFmpeg | Ideas only: storyboard approval on a contact sheet before rendering; "slideshow risk" check; post-render ffprobe + frame + audio self-review | AGPL code; many paid providers |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | Apache-2.0 | 116k / 2026-12-29 | HTML/CSS to deterministic MP4 through headless Chrome + FFmpeg; needs Node 22.19+ | Block catalogue as motion reference; possible second renderer | Rewriting existing scenes; Chrome rendering speed on this CPU not tested |
| [Remotion](https://github.com/remotion-dev/remotion) | **Source-available Remotion License, not OSI** | 82k / 2026-12-28 | React to video | Reference only | Check its company terms before use |
| [shorts-kit](https://github.com/howznguyen/shorts-kit) | MIT (depends on Remotion) | 253 / 2026-11-26 | Coding agent + skills + Remotion; user uploads by hand | See list below | Default English voice is Edge (cloud); Remotion dependency |
| [purffle-shorts](https://github.com/Chamanrajragu/purffle-shorts) | MIT | 173 / 2026-12-08 | Python, LLM, TTS, libass | Script grading pass kept only if score improves; real YouTube search phrases fed to the writer; Hindi captions via libass | Stock/AI images |
| [explainer-video](https://github.com/doorlessai/explainer-video) | MIT | 7.6k / 2026-12-29 | Three.js/Canvas styles | `readcheck`: automated text-bounds and collision QA in 9:16 | Styles modelled on named channels |
| [stickman-video-director](https://github.com/doorlessai/stickman-video-director) | MIT | 15k / 2026-12-28 | Agent skill, images + code animation | Approve a 20 s sample first; title variants; pre-publish checklist | Samples use the gpt-image-2 cloud model |
| [ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | MIT | 19k / 2026-12-29 | One command per edit, then measures the output | Re-open and measure every output (size, length, fps, loudness) and report what could not be measured | Editing footage |
| [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | MIT | 12k / 2026-09-16 | Skills + small Python scripts | Title + thumbnail linter; script that reads a retention CSV export | Hook score: its README says it is "a heuristic, not a predictor" |
| [subtle](https://github.com/0xpratzyy/subtle) | MIT ([LICENSE](https://raw.githubusercontent.com/0xpratzyy/subtle/HEAD/LICENSE)) | 194 / 2026-12-02 | Local animated captions | Claims all Indian scripts, Indian digit grouping (₹15,00,000), never splitting a number across pages, safe-area/contrast checks plus contact sheet | Behind-speaker styles need macOS |
| [anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | **PolyForm Noncommercial** | 4.4k / 2026-12-23 | Topic to explainer | Nothing | **NC tool licence.** README says output videos are yours but commercial use of the toolkit needs permission; avoid |

- Shorts-kit's most useful parts ([README](https://github.com/howznguyen/shorts-kit), [SOUL.md](https://github.com/howznguyen/shorts-kit/blob/HEAD/SOUL.md), [thresholds.json](https://github.com/howznguyen/shorts-kit/blob/HEAD/docs/soul/thresholds.json)):
  - No sentence enters a script until its claim has a `verified` record in a fact ledger, and the linter enforces this.
  - Rules are tagged measured / default / craft / hard; every number sits in one JSON file that the linter reads.
  - On-screen text must not repeat the caption, and at most half the scenes should carry on-screen text ([captions rules](https://github.com/howznguyen/shorts-kit/blob/HEAD/docs/soul/05-captions.md)).
  - Stills are rendered with a safe-zone overlay. Its authors report a static scan passing 8/8 videos while stills showed four kinds of fault, so automated checks do not replace looking.
  - These rules come from one TikTok-led channel. They are experience, not evidence.
- A maintained index of about 180 Claude/Codex video repos exists: [awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills).

### Inferences
- Priority to copy: (1) `facts:` entries in each YAML (claim, source URL, date checked, verified/estimate), checked by `shorts.py check`; (2) a storyboard sheet before preview; (3) a post-render report; (4) a "number must not split across caption chunks" rule.
- MIT/Apache code can be reused with its notice. Do not paste GPL/AGPL code into the project if it may ever be distributed; ideas are free to reuse.
- Star counts in this niche are inflated by trend cycles and are not a quality signal.

### Gaps
- No tool was run, so README claims (including Hindi support in purffle and subtle) are unverified.

## 2. Captions: libraries, Devanagari, words and placement

### Takeaway
Keep the current Pillow captions: they already shape Devanagari and need no new dependency. Improve the chunking (break at phrases) and tighten the width and position. Two-to-four-word chunks are common practice, but no study found tests them on vertical video.

### Cited Findings
- **Rendering works today [measured here].** The project's Pillow has Raqm (complex text layout) enabled, and a contact sheet of `out/battery-experiment-hindi.webm` shows correctly formed conjuncts and matras.
- **libass** is ISC-licensed and active ([repo](https://github.com/libass/libass)). The bundled ffmpeg includes the `ass` and `subtitles` filters [measured here]. purffle-shorts says it renders Hindi through libass so it is shaped correctly ([README](https://github.com/Chamanrajragu/purffle-shorts)).
- **pycaps** (MIT, 239 stars, last push 2026-09-30): CSS-styled word captions with a `.word-being-narrated` state, accepts SRT/VTT/Whisper JSON, renders through Playwright/Chromium or a lighter browserless renderer. It calls itself "very alpha" and is not on PyPI ([README](https://github.com/francozanardi/pycaps)). Its sibling editor [tscaps](https://github.com/francozanardi/tscaps) is **AGPL-3.0**, with a paid-style hosted API.
- auto-subtitle and captacity (both MIT) have had no push since mid-2024 ([auto-subtitle](https://github.com/m1guelpf/auto-subtitle), [captacity](https://github.com/unconv/captacity)).
- **Phrase chunks beat word-by-word on eye movement [study].** An eye-tracking study of four live-subtitle styles found word-for-word gave the most gaze crossovers between text and picture and phrase chunks the fewest. There was no significant difference in comprehension or preference, and pairwise tests were uncorrected and only marginally significant ([Rajendran et al.](https://andrewd.ces.clemson.edu/research/vislab/docs/perspectives.pdf)).
- **Single-word captions were disliked [study].** 14 deaf or hard-of-hearing students preferred 6- and 12-word lines to one-word lines, with no difference between 6 and 12. This was TV viewing in English ([Glasser et al., W4A 2021](https://par.nsf.gov/servlets/purl/10253921)).
- Viewers prefer line breaks at syntactic boundaries [study] ([Gerber-Morón & Szarkowska 2018](https://www.mdpi.com/1995-8692/11/3/21)).
- **Official safe area, for video ads [official].** Google's 1080x1920 overlay leaves a clear box of about **x 48-887, y 288-1247** [measured here from the PNG] ([overlay](https://services.google.com/fh/files/misc/youtubesafezoneoverlay_vertical_final.png), [guide PDF](https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf)). It is built for ads, which carry a call-to-action button, so it is stricter than an ordinary Short needs.
- Unofficial figures: shorts-kit uses a combined TikTok/Reels box of top 212, bottom 1726, and right edge 927 from y=803, and says Shorts sits inside it ([source](https://github.com/howznguyen/shorts-kit/blob/HEAD/docs/soul/05-captions.md)). [AdaptlyPost](https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide) says 984x1500 [industry]. These disagree.

### Inferences
- `draw_caption` allows 960 px centred, so a full line can reach x=1020, past the project's own x=950 limit. Capping width near 800-840 px (x about 120-950) fixes this. The sampled frames did not reach the limit.
- Captions centred at y=1270 sit just below the ad-safe line (1247) but clear of the unofficial organic limits. Moving to about y=1200 would satisfy both but takes space from the art. Optional unless the Short will be promoted as an ad.
- `np.array_split` cuts sentences by word count, producing splits such as "1 साल बाद, इसकी". Prefer breaks after commas and postpositions (में, पर, से, को, का/के/की), and keep number + unit together. This is the best-supported caption change.
- Moving to libass, pycaps or Remotion would add dependencies for little visible gain.

### Gaps
- No study found on karaoke highlighting, Devanagari captions or words per caption in vertical video.
- No official pixel spec for organic Shorts UI was found. Best check: view an unlisted upload on the user's own phone.

## 3. Automated QA: which checks catch real defects here?

### Takeaway
A single ffmpeg pass is nearly free and has already found two real issues in the existing Hindi video: **colours encoded with the wrong matrix** and **loudness about 2 LU below target**. Add those checks, a contact sheet and SVG bounds checks. Skip VMAF, PySceneDetect and heavy OCR.

### Cited Findings
**Found in the current output [measured here]**
- **Colour defect.** The project's ffmpeg conversion turns pure red into Y/U/V 81/90/240, the BT.601 value; BT.709 would be 63/102/240. The output file carries no colour tag. YouTube says that for unspecified matrix and primaries it "assumes BT.709" ([YouTube encoding help](https://support.google.com/youtube/answer/1722171?hl=en)), so colours should shift after upload. Tested fix, giving the correct 63/102/240 and a bt709 tag:
  `-vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709"`
- **Loudness.** `ebur128` reads -16.1 LUFS, true peak -1.1 dB, against the script's -14 / -1.5 target. A second `loudnorm` pass over that file reached only -14.9 LUFS and stayed in dynamic mode, so peaks are the constraint. Light compression or a limiter before a two-pass `loudnorm` is the likely fix (not tested). The file may predate current uncommitted edits.
- **Speed.** blackdetect + freezedetect + scdet + silencedetect + ebur128 together took 1.6 s for the 48.6 s video. No black, freeze or long-silence faults were reported. On a synthetic clip, freezedetect and blackdetect both caught the planted faults.

| Check | Catches here | Verdict |
|---|---|---|
| ffprobe-style facts (size, fps, duration, tags) | wrong size, missing colour tags | **Add** |
| `ebur128` | loudness and peak misses | **Add** |
| `silencedetect` | dropped phrase, over-long pause | **Add** (about -40 dB, 0.5 s) |
| `freezedetect` | scene that stops animating | Add; the moving progress bar and slow zoom can mask a frozen drawing, so crop to the art area |
| `blackdetect` | missing or blank scene | Add; cheap, rarely triggers |
| Contact sheet (`fps=1/2,scale,tile`) | layout, wrong art, overlaps | **Add**; also sample each caption change and scene midpoint |
| SVG bounds/overlap | text off-screen, under captions or colliding | **Add**; best custom check |
| Whisper round trip | misread or skipped words | Already the project's rule; automate it |
| OCR | missing glyphs, wrong caption text | Low value; see below |
| `scdet` / PySceneDetect | cut timing | Skip: cut times are already known from the YAML |
| VMAF / SSIM | compression loss | Skip: needs a pristine reference; run once to choose a CRF |

- `resvg` has `--query-all`, which prints every SVG id with its bounding box ([source](https://github.com/linebender/resvg/blob/HEAD/crates/resvg/src/main.rs)). The project uses the Python binding, so the CLI would be an extra binary.
- PySceneDetect is BSD-3-Clause ([repo](https://github.com/Breakthrough/PySceneDetect)); VMAF is BSD-2-Clause-Patent ([repo](https://github.com/Netflix/vmaf)) and `libvmaf` is already in the bundled ffmpeg [measured here].

**Hindi OCR**

| Engine | Licence | Hindi evidence |
|---|---|---|
| Tesseract + `tessdata_best` | Apache-2.0 ([engine](https://github.com/tesseract-ocr/tesseract), [data](https://github.com/tesseract-ocr/tessdata_best)) | 0.20 word recognition on Hindi scene text |
| PaddleOCR | Apache-2.0 ([repo](https://github.com/PaddlePaddle/PaddleOCR)) | 0.31, best of the three |
| EasyOCR | Apache-2.0 ([repo](https://github.com/JaidedAI/EasyOCR)) | 0.18 on scene text, but **2.82% character error on clean rendered Devanagari** |
| Surya 2.5 | Code Apache-2.0; **weights modified OpenRAIL-M**: free for research, personal use and startups under $5M funding/revenue ([README](https://github.com/datalab-to/surya)) | Runs on CPU through llama.cpp with a 1.4 GB model; speed not tested |

- Scene-text figures: [Bharat Scene Text, Table 8](https://arxiv.org/pdf/2511.23071v2) [study] (photos, much harder than this project's frames). Clean-render figure: [Devanagari OCR stress test](https://arxiv.org/pdf/2606.29213) [study]; EasyOCR's errors there were mostly numerals and similar, and on real images its median character error rose to 16.7%.

### Inferences
- Rendered captions come from known text, so OCR mostly tests the OCR engine. If wanted, crop the caption band and alert only on large mismatches; a missing-glyph check on the font is simpler and exact.
- Suggested `shorts.py qa` order: file facts, loudness, silence, freeze/black, SVG bounds after animation and zoom, Whisper word match, contact sheet. Fail on hard limits; warn on the rest.
- Bounds must be tested at the final zoom: the renderer adds 4% plus 3% per extra line, which pushes edge items outward.

### Gaps
- OCR engines were not run here; Python 3.14 support for PaddleOCR/EasyOCR was not checked (3.12 is the fallback).
- Actual colour shift after a YouTube upload was not observed, only inferred from YouTube's documentation.

## 4. Retention: official and measured evidence versus marketing

### Takeaway
YouTube states it ranks Shorts on whether people choose to view, how long and what percentage they watch, and satisfaction signals. It gives no ideal length and says it favours no format. Evidence for an early hook is good; evidence for exact lengths, cut rates or loop tricks is weak.

### Cited Findings
**Official**
- Ranking uses "% of viewers who chose to view, avg. view duration and avg. % viewed", then likes and post-watch surveys. The system "doesn't favor any particular format", and there is no minimum posting cadence ([Shorts search & discovery](https://support.google.com/youtube/answer/11914225?hl=en&co=YOUTUBE._YTVideoType%3Dshorts)).
- Since 31 March 2025 a view counts each start or replay with no minimum watch time. **Engaged views** keep the older measure, and YPP eligibility and Shorts revenue use engaged views ([help](https://support.google.com/youtube/answer/10059070?hl=en)).
- Engaged views are viewers who "stayed to watch past the initial seconds, **not including any loops**" ([analytics help](https://support.google.com/youtube/answer/12220281?hl=en)). Loops therefore raise public views, not the engaged count.
- Second-by-second retention data is available from 25 November 2026. The "Intro" metric means still watching after 30 seconds, so it says little about a 30 s Short ([retention help](https://support.google.com/youtube/answer/9314415?hl=en)).
- The YouTube app has a "Get feedback" button that analyses a Short's hook and pacing before upload ([help](https://support.google.com/youtube/answer/10059070?hl=en)).
- Shorts can be up to 3 minutes. Over 1 minute, any active Content ID claim blocks the video globally ([help](https://support.google.com/youtube/answer/15424877?hl=en)).
- "One second to hook someone" is creator Jenny Hoyos's opinion on YouTube's blog, not YouTube data ([blog](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/)).

**Monetisation policy (highest risk for this project) [official]**
- Channels whose content "appears to be produced using a template" or feels interchangeable cannot monetise. Named examples include image slideshows with minimal narrative and AI-generated content from generic templates without the creator's original insight. Using AI to edit scripts or make a unique background visual is listed as acceptable ([policy](https://support.google.com/youtube/answer/1311392?hl=en)).
- AI personas presented as human experts on health, legal, finance or politics cannot monetise ([same page](https://support.google.com/youtube/answer/1311392?hl=en)).
- Disclosure is required for AI content that looks **realistic**. Clearly animated content and AI help with scripts, titles or thumbnails are exempt, and disclosure alone does not limit reach or earnings ([disclosure help](https://support.google.com/youtube/answer/14328491?hl=en)).

**Measured**
- SnapUGC (ECCV 2024; about 90,000 Snapchat videos, 10-60 s): average percentage watched falls as duration rises, so percentages should only be compared between videos of similar length. It treats passing 5 seconds as a separate, more duration-independent measure and says the first seconds largely decide whether people continue ([paper](https://arxiv.org/html/2410.00289v1)) [study]. Snapchat, not YouTube; correlational.

**Weak or conflicting [industry]**
- Metricool (799,718 videos): Shorts average view duration fell to about 16 s, from about 48 s in 2025 ([summary](https://www.netinfluencer.com/youtube-views-are-rising-but-watch-time-and-ad-revenue-are-falling-study-finds/), [Metricool](https://metricool.com/youtube-trends/)). The 2025 change to view counting may explain much of the drop (inference).
- Adobe: 46% of surveyed creators named under 30 s as ideal, while Adobe's 2024 sample of 1,000 Shorts found those over 41 s 31% more engaging ([Adobe](https://www.adobe.com/express/learn/blog/youtube-shorts-length-study)). The two conflict; one is opinion, the other correlation.
- vidIQ reports 73.6% average percentage viewed for its own Shorts ([vidIQ](https://vidiq.com/blog/post/increase-audience-retention-youtube/)). Not a benchmark for a new channel.

### Inferences
- The 25-40 s target is reasonable but unproven. Keep it, and judge by the channel's own numbers.
- The existing rules (surprising number first, new drawings for each video, sources on screen) fit both the ranking signals and the template policy. Reusing one hook-list-question structure every time is the remaining risk, so vary it.
- Log per video: % chose to view, average % viewed, engaged views, length, hook type. Change one thing at a time; with few videos, differences will mostly be noise.
- The project's AI-voice line in the description comes from the voice licence. It is separate from YouTube's "AI use" setting, which cartoon-style videos do not appear to require.

### Gaps
- No YouTube-published retention curves by length, and no controlled test of hooks, loops or cut frequency on Shorts, were found. No Hindi-specific retention data either.
- A forum thread mentions a 1 October 2026 originality update; no official page was found.

## 5. Free helpers: topics, facts, titles, thumbnails, languages, uploads

### Takeaway
**API uploads from unaudited projects are no longer forced to private (since 2 November 2026).** Automated upload is now possible for free, though manual upload is still the simplest at this volume. For topics, Wikimedia pageviews and YouTube search are free; the Google Trends API is still a limited alpha.

### Cited Findings
**YouTube Data API [official]**
- 2 November 2026: `videos.insert` uploads from unverified projects "are no longer restricted to private viewing mode", reversing the July 2020 rule ([revision history](https://developers.google.com/youtube/v3/revision_history)). The audit guide confirms no audit is needed within default quota ([guide](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits?hl=en)). Older blogs, and YouTube's own [locked-as-private page](https://support.google.com/youtube/answer/7300965?hl=en), still describe the old rule.
- **If `privacyStatus` is omitted, uploads now default to public** ([revision history](https://developers.google.com/youtube/v3/revision_history)). Any script should set `private` explicitly.
- Default quota: 100 uploads/day and 100 searches/day in separate buckets, plus 10,000 units/day for everything else. `thumbnails.set` and `videos.update` cost 50, `captions.insert` 400 ([quota table](https://developers.google.com/youtube/v3/determine_quota_cost)). Older "1,600 units per upload" advice is out of date.
- `thumbnails.set` supports custom Shorts thumbnails since 3 November 2026 ([revision history](https://developers.google.com/youtube/v3/revision_history)); `status.containsSyntheticMedia` sets the AI disclosure ([videos resource](https://developers.google.com/youtube/v3/docs/videos)).
- [youtubeuploader](https://github.com/porjo/youtubeuploader) (Apache-2.0, active December 2026) is a ready command-line uploader.

**Titles and thumbnails**
- Shorts titles allow up to 100 characters ([help](https://support.google.com/youtube/answer/10343433?hl=en)). Custom Shorts thumbnails can be uploaded in Studio on a computer at 9:16 by verified accounts ([help](https://support.google.com/youtube/answer/72431?hl=en)).
- Thumbnails matter little in the Shorts feed but help the channel page, according to Hoyos and Sherman ([YouTube blog](https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/)).

**Languages**
- Multi-language audio lets creators with Advanced features add their own audio tracks to one Short ([help](https://support.google.com/youtube/answer/13338784?hl=en)).
- Automatic dubbing is on by default for eligible creators, and lists Hindi among its languages. Dubs cannot be edited and may mispronounce names or jargon ([help](https://support.google.com/youtube/answer/15569972?hl=en)).

**Topics and facts**
- Wikimedia Analytics API: CC0 data, no key, a descriptive User-Agent is expected ([access policy](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/documentation/access-policy.html)).
- Google Trends API: still accepting alpha testers, five-year window ([Google](https://developers.google.com/search/apis/trends)). `pytrends` was archived in April 2025 and often returns 429 errors ([secondary source](https://dev.to/esteban_ortega/pytrends-is-dead-heres-how-to-get-google-trends-data-in-2026-1a18)). The Trends website remains usable by hand.
- Google Fact Check Claim Search API needs an API key and searches published fact-checks ([Google](https://developers.google.com/fact-check/tools/api)).

### Inferences
- Keep manual upload for now: it includes the "Get feedback" check and preserves the approval step. If automated, upload as private and let the user publish.
- `search.list` (100 calls/day) is enough to check whether a Hindi topic is saturated.
- Fact Check covers mostly viral and political claims, so it will rarely help with phone or battery facts. Manufacturer support pages and papers in a fact ledger are better.
- The project already has an English script draft, so its own English voice track on the same Short is an alternative to a second channel. On-screen text and captions would stay Hindi, which limits its value.

### Gaps
- Not verified: which source languages auto-dub into which targets for this channel, and whether the account has Advanced features.
- The Hindi Wikipedia top-pages endpoint was not called.
- No free Hindi title tool with evidence behind it was found; Claude drafting several options for the user to pick is the practical route.
