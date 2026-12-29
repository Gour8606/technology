# Free visual assets, fonts, music, sound effects and mixing for monetised Hindi Shorts

Checked 29 December 2026. "Verified" means the official page, licence file or repo was read directly. Weaker sourcing is marked. Nothing was installed or downloaded into the project. This is not legal advice.

**Ranked recommendations (judgement, based on the findings below)**
1. Fix the mix first: compress the voice, duck the music, then set gain and limit. The existing render measures -16.1 LUFS, not the -14 it asks for.
2. Take SFX from Kenney (CC0), and keep the synthesised sounds as a fallback.
3. For music, use YouTube Audio Library "attribution not required" tracks (lowest claim risk), or Stable Audio 3 Small on CPU (needs a trial).
4. For icon parts inside original scenes, use Lucide, Tabler, Phosphor or Material Symbols, plus Fluent Emoji for colour.
5. For captions, trial Baloo 2 ExtraBold and Anek Devanagari ExtraBold against Poppins.
6. Avoid OpenMoji, MusicGen, LottieFiles (unclear terms) and brand logos.

## 1. SVG icon and illustration sets: licences, attribution, limits, trademarks

### Takeaway
Lucide, Tabler, Phosphor, Material Symbols, Fluent Emoji and Pablo Stanley's CC0 people sets suit monetised video. OpenMoji is share-alike and LottieFiles has share-alike-style wording. An icon's copyright licence never covers the brand's trademark.

### Cited Findings
**Safe defaults (permissive, verified)**
- Lucide: ISC, with some icons derived from Feather. The copyright notice must stay in copies of the software — [Lucide LICENSE](https://raw.githubusercontent.com/lucide-icons/lucide/main/LICENSE)
- Tabler: MIT — [LICENSE](https://raw.githubusercontent.com/tabler/tabler-icons/main/LICENSE)
- Phosphor: MIT — [LICENSE](https://raw.githubusercontent.com/phosphor-icons/core/main/LICENSE)
- Material icons and Symbols: Apache 2.0 — [LICENSE](https://raw.githubusercontent.com/google/material-design-icons/master/LICENSE)
- Microsoft Fluent Emoji: MIT — [LICENSE](https://raw.githubusercontent.com/microsoft/fluentui-emoji/main/LICENSE)
- Noto Emoji: fonts are OFL 1.1; "tools and most image resources" are Apache 2.0 — [README](https://github.com/googlefonts/noto-emoji/blob/main/README.md)
- Iconify's collections file lists 296 sets with a licence for each. Icon counts: Lucide 2,212; Tabler 7,056; Phosphor 9,072; Material Symbols 15,828; Fluent Emoji Flat 3,145; Flat Color Icons 329 (MIT) — [collections.json](https://raw.githubusercontent.com/iconify/icon-sets/master/collections.json)

**People and scene illustrations**
- Open Peeps: CC0, commercial use without permission — [openpeeps.com](https://www.openpeeps.com/)
- Humaaans: CC0, free for commercial use — [humaaans.com](https://www.humaaans.com/)
- Open Doodles: free for commercial and personal use, "No need to credit, license, or anything" — [opendoodles.com](https://www.opendoodles.com/)
- unDraw: free commercial use, modification allowed, no credit. Not allowed: redistributing in packs, building a competing service, AI/ML training, or automated ways to "link, embed, scrape, search or download" assets without consent — [unDraw licence](https://undraw.co/license)

**Use with care**
- OpenMoji: **CC BY-SA 4.0** (attribution and share-alike) — [README](https://github.com/hfg-gmuend/openmoji/blob/master/README.md)
- Twemoji (maintained fork): graphics are **CC BY 4.0**, attribution needed — [README](https://github.com/jdecked/twemoji/blob/main/README.md)
- Solar and Streamline Ultimate Color: **CC BY 4.0** — [collections.json](https://raw.githubusercontent.com/iconify/icon-sets/master/collections.json)
- SVG Repo: an index built by bots. The default licence needs no attribution, but individual icon pages can override it — [SVG Repo licensing](https://www.svgrepo.com/page/licensing/)
- LottieFiles public files: commercial use is allowed and credit is optional. However, "any display, publication, performance, or distribution of Files must contain (and be subject to) the same terms", and modifications must carry the same licence — [Lottie Simple License](https://lottiefiles.com/page/license)

**Phone-brand logos**
- Simple Icons: the project is CC0, but that does not mean every icon is. Users are asked to get the correct permissions and follow brand guidelines — [Disclaimer](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md)
- Apple: no use of the Apple Logo or other Apple-owned graphic symbols "for any other purpose except pursuant to an express written trademark license". Its compatibility rules for developers ask for a real photograph, not "an artist's rendering". Word marks are allowed in referential phrases under conditions — [Apple guidelines](https://www.apple.com/legal/intellectual-property/guidelinesfor3rdparties.html)
- Android: the robot may be reproduced or modified with the stated CC BY 3.0 attribution line. The Android name and logo are Google trademarks with their own attribution line — [Android brand guidelines](https://developer.android.com/distribute/marketing-tools/brand-guidelines)

### Inferences
- MIT, ISC and Apache notices attach to copies of the files. Drawing an icon in a rendered video probably needs no on-screen credit; keeping the licence file in the repo covers the project copy.
- OpenMoji's share-alike could arguably reach a scene adapted from it, and the Lottie wording could arguably reach a video. Neither is worth the doubt when permissive sets exist.
- Name brands in plain text ("Samsung", "iPhone") and draw a generic phone. Naming a brand to discuss it is commonly treated as referential use, but this was not legally verified for India.
- Icons work best as props inside original scenes. Icon-only slides would drift towards the templated look YouTube describes (section 5).

### Gaps
- Samsung, Xiaomi, Vivo, Oppo and Realme guidelines were not verified. The Samsung page fetched gave only a general trademark notice.

## 2. Devanagari display fonts for bold captions

### Takeaway
All 24 families confirmed below are OFL in the Google Fonts repo, and OFL explicitly permits "video titling" with no credit. Baloo 2 and Anek Devanagari are the best first trials; Poppins already has the widest static weight range.

### Cited Findings
- OFL fonts may be used for any design work, including video titling. The artwork stays yours and acknowledgement is not required — [OFL FAQ 1.1-1.1.2](https://openfontlicense.org/ofl-faq/)
- Licence, Devanagari subset and weights below were read from each family's METADATA.pb — [google/fonts/ofl](https://github.com/google/fonts/tree/main/ofl)

| Font | Weights | Role (judgement from general knowledge, not a render test) |
|---|---|---|
| Baloo 2 | variable 400-800 | Rounded, friendly; first trial for captions |
| Anek Devanagari | variable 100-800, width 75-125 | Modern; the width axis helps long Hindi lines fit |
| Mukta | 200-800 | Neutral, readable |
| Noto Sans Devanagari | variable 100-900, width 62.5-100 | Safest fallback |
| Poppins (current) | 100-900 | Geometric, consistent Latin |
| Hind | 300-700 | Interface-like; no ExtraBold |
| Martel Sans, Biryani | 200-900 | Heavy alternatives |
| Palanquin Dark | 400-700 | Sturdy headings |
| Khand, Teko, Rajdhani | 300-700 | Condensed; big numbers and short labels |
| Sarpanch | 400-900 | Squarish, techy; titles only |
| Modak | 400 only | Very fat; one or two words |
| Tiro Devanagari Hindi | 400 only | Literary serif; not for bold captions |
| Yatra One, Rozha One, Jaini, Gotu, Kalam, Laila, Amita, Ranga, Halant | varies | Decorative or text faces; occasional use |

### Inferences
- A two-font system (one caption face, one condensed face for numbers) would add character at no licence cost.
- Check conjuncts, matras above the line, and mixed text such as "80%" and "Settings" in a contact sheet before switching.

### Gaps
- No rendering or legibility test was done.

## 3. Music and sound effects: sources, claim risk, local generation

### Takeaway
YouTube Audio Library is the only source YouTube itself says is safe from Content ID claims. Kenney is the simplest CC0 source for SFX. For local generation, Stable Audio 3 Small is the only model found whose developer lists CPU as its target hardware and whose terms allow monetised use.

### Cited Findings
**Libraries**

| Source | Licence and duty | Claim risk |
|---|---|---|
| [YouTube Audio Library](https://support.google.com/youtube/answer/3376882?hl=en) | Monetisable. CC tracks need credit in the description; filter by "Attribution not required" | Officially "won't be claimed" through Content ID |
| [Kenney](https://kenney.nl/support) | CC0, commercial, no credit | No statement found |
| [Freesound](https://freesound.org/help/faq/) | Per sound: CC0, CC BY, or **CC BY-NC (avoid)**; old Sampling+ sounds (avoid) | Real: its FAQ says raw sounds reused in registered songs can trigger claims |
| [Mixkit SFX](https://mixkit.co/license/modal/sfxFree/) | Free commercial use, including YouTube; no redistribution on its own | Not addressed |
| [Mixkit music](https://mixkit.co/license/modal/musicFree/) | YouTube and online ads allowed; not TV, radio, games or CDs | Acknowledged: forward claims to team@mixkit.co |
| [incompetech](https://incompetech.com/music/royalty-free/faq.html) | **CC BY 4.0**; monetising allowed; credit in the description | Not verified |
| Pixabay | Official page blocked automated reading | Secondary: some tracks are registered in Content ID and show a shield icon; a certificate helps disputes — [Mubert, a competitor](https://mubert.com/blog/pixabay-music-licence-content-id-claims) |
| Sonniss GDC | Official page blocked automated reading | Secondary: commercial, [no attribution (2020 bundle)](https://bedroomproducersblog.com/2020/09/22/sonniss-gdc-2020-bundle/); [no AI training (2024 bundle)](https://gamefromscratch.com/sonniss-27-5gb-sound-effect-giveaway-at-gdc-2024/) |

- YouTube says only Audio Library items are known to it to be copyright-safe, and it is not responsible for "royalty-free" music from elsewhere — [YouTube Help](https://support.google.com/youtube/answer/3376882?hl=en)

**Local generation**
- Stable Audio 3 (May 2026) `small-music` and `small-sfx`: 433M parameters, up to 120 s, hardware listed as CPU. `medium` needs CUDA and `large` is API only — [repo README](https://github.com/Stability-AI/stable-audio-3)
- Published "Mac CPU" times for small: 1.72 s for 30 s of audio, 5.92 s for 120 s. These use CoreML and TFLite, so they **do not predict i7-14700 speed** — [repo README](https://github.com/Stability-AI/stable-audio-3)
- Code is MIT — [LICENSE](https://raw.githubusercontent.com/Stability-AI/stable-audio-3/main/LICENSE). Stability says outputs are yours and can be commercialised under the Community License, and that training data was fully licensed — [announcement](https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models)
- Community License: free commercial use below US $1M annual revenue, but commercial users **must register**. Outputs are yours as far as law permits, with no warranty of non-infringement — [licence text](https://stability.ai/community-license-agreement). This contradicts a [ChatForest review](https://chatforest.com/reviews/stability-ai-stable-audio-3-open-weight-music-sfx-generation/) that says all commercial use needs a separate licence; the official text wins.
- The weights are gated on Hugging Face (login and acceptance), and the bundled T5Gemma encoder has its own Gemma licence file — [model listing](https://huggingface.co/stabilityai/stable-audio-3-small-music)
- ACE-Step 1.5: MIT; README lists CPU as supported but recommends a CUDA GPU, and warns of unintentional infringement through stylistic similarity — [README](https://github.com/ace-step/ACE-Step-1.5)
- acestep.cpp: MIT, has a CPU-only build. The example model set totals about 7.7 GB (4.2 + 0.75 + 2.4 + 0.32) — [repo](https://github.com/ServeurpersoCom/acestep.cpp)
- MusicGen: weights are **CC BY-NC 4.0**. Avoid — [model card](https://huggingface.co/facebook/musicgen-small)
- YuE2: weights are CC BY-NC with an added permission letting individual creators monetise outputs — [MODEL_LICENSE](https://github.com/multimodal-art-projection/YuE/blob/main/MODEL_LICENSE). It needs an NVIDIA GPU with 24 GB VRAM, so it is **impractical here** — [README](https://github.com/multimodal-art-projection/YuE)
- DiffRhythm 1.2: the model repo carries Apache 2.0 — [LICENSE](https://huggingface.co/ASLP-lab/DiffRhythm-1_2/blob/main/LICENSE)

**Rule-based synthesis (light on CPU)**
- FluidSynth: LGPL 2.1 — [LICENSE](https://github.com/FluidSynth/fluidsynth/blob/master/LICENSE)
- GeneralUser GS soundfont: unrestricted private or commercial music creation, though the author cannot be fully sure where every sample came from — [licence](https://github.com/mrbumpy409/GeneralUser-GS/blob/main/documentation/LICENSE.txt)
- Surge XT: GPL3, with optional Python bindings that must be built — [README](https://github.com/surge-synthesizer/surge)
- Strudel: AGPL 3 — [LICENSE](https://codeberg.org/uzu/strudel/src/branch/main/LICENSE)

### Inferences
- Choose a small fixed kit (about 10-15 Kenney or CC0 sounds: whoosh, pop, tick, thud, chime). Layering or pitch-shifting raw Freesound clips lowers the chance of a match, in line with Freesound's own FAQ.
- FluidSynth plus GeneralUser GS is the most predictable upgrade from sine chords: real instrument tones, tiny CPU cost, and every track is yours.
- GPL, LGPL and AGPL here govern the software. They should not affect rendered audio, and running the tools locally distributes nothing.
- 433M parameters should fit in 15 GB RAM. ACE-Step on CPU is possible but tight, probably slow, and oversized for a quiet bed.
- Generated music lowers but does not remove claim risk. Keep the prompt, seed and date as evidence.

### Gaps
- No Linux x86 CPU timing was found for Stable Audio 3 Small or acestep.cpp; both need a local trial.
- Official Sonniss and Pixabay terms must be read in a browser before use.
- FluidR3 soundfont terms and incompetech's current Content ID position were not confirmed.

## 4. Mixing and loudness

### Takeaway
Use the ffmpeg already bundled with the project; no new library is required. The quiet render comes from voice peaks hitting the true-peak ceiling, so two-pass loudnorm alone will not fix it: compress the voice first.

### Cited Findings
**What YouTube does**
- YouTube's Help page describes "stable volume", on by default, which continuously evens out quiet and loud passages. It states no LUFS target — [YouTube Help](https://support.google.com/youtube/answer/14106294?hl=en)
- -14 LUFS is a widely reported observation, not a published YouTube specification — [MeterPlugs](https://www.meterplugs.com/blog/2019/09/18/youtube-changes-loudness-reference-to-14-lufs.html)
- Louder videos are turned down and quieter ones are not turned up; "Stats for nerds" shows the difference as content loudness — [Production Advice](https://productionadvice.co.uk/stats-for-nerds/)

**Tools**
- `loudnorm` linear mode needs all four measured values from a first pass. It reverts to dynamic mode if the gain would push true peak past the target, or if target LRA is below source LRA — [ffmpeg docs](https://ffmpeg.org/ffmpeg-filters.html#loudnorm)
- `sidechaincompress` compresses the first input according to the second. Defaults: ratio 2, attack 20 ms, release 250 ms — [ffmpeg docs](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress)
- pyloudnorm: MIT — [LICENSE](https://github.com/csteinmetz1/pyloudnorm/blob/master/LICENSE)
- Pedalboard: GPLv3, Linux x86_64 wheels, hosts VST3 plugins — [README](https://github.com/spotify/pedalboard)

**Local measurements (this machine, bundled ffmpeg 9.0.2; not web sources)**
- The bundled build includes `sidechaincompress`, `acompressor`, `alimiter`, `loudnorm` and `ebur128`.
- `/data/Projects/technology/out/battery-experiment-hindi.webm` measures **-16.1 LUFS**, LRA 1.8, peak -1.1 dBFS, mono Opus. The code in `/data/Projects/technology/shorts.py` requests I=-14, TP=-1.5 in one pass.
- Methods compared on a temporary copy of that audio, lowered by 8 dB. It had already been normalised once, so treat this as indicative:

| Method | Result |
|---|---|
| One-pass loudnorm (current settings) | -15.3 LUFS |
| Two-pass loudnorm | -14.9 LUFS (fell back to dynamic) |
| Plain gain + limiter | -14.9 LUFS |
| Compressor, then gain + limiter | -14.3 LUFS |
| Same, with +0.5 dB trim | **-14.0 LUFS**, peak -1.5 dBFS |

- Ducking test: a steady tone keyed by the voice moved between about -43 dB (5% loudest moments) and -53 dB (5% quietest), so roughly 9 dB of ducking.

### Inferences
Settings used in the tests, as starting points to tune by ear:
```
voice:  highpass=f=80,acompressor=threshold=-28dB:ratio=3:attack=8:release=120
duck:   [bed][voice]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=350
finish: measure with ebur128, then volume=<gain>dB,aresample=192000,alimiter=limit=0.8414:level=false,aresample=48000
```
- The compressor threshold depends on input level; that test input was about -24 LUFS.
- Duck only the music. Keep SFX on a separate bus so whooshes and pops stay crisp. `soundtrack()` currently adds both to one `bed`, so they would need splitting.
- Since quiet videos are not turned up, a -16.1 LUFS Short plays about 2 dB below one at -14.
- A stereo music bed under a centred mono voice would add width; the output is mono today.
- Pedalboard and pyloudnorm are optional. Pedalboard is worthwhile mainly for reverb or hosting Surge XT.

### Gaps
- No official YouTube LUFS figure, and nothing official specific to Shorts.
- Compression was measured, not listened to. Too much can make a synthetic voice sound harsh.

## 5. YouTube policies affecting asset choices

### Takeaway
The main monetisation risk is content that looks templated, not the use of AI or stock assets. AI-generated music has its own disclosure wording, which is a reason to prefer library or rule-based music.

### Cited Findings
**Originality**
- The July 2025 update renamed "repetitious content" to "inauthentic content". The live page now has a section called "Generic or Repetitive Content" — [monetisation policies](https://support.google.com/youtube/answer/1311392?hl=en)
- Not monetisable: "Image slideshows, templated storylines, or scrolling text with minimal or no narrative", and AI content "made with generic or unoriginal templates giving the impression of mass production" — [same page](https://support.google.com/youtube/answer/1311392?hl=en)
- Allowed: the same intro and outro if the bulk differs, and AI used to edit scripts or generate unique backgrounds. With templates or automated tools, the result must still show your creative vision and give educational or entertainment value — [same page](https://support.google.com/youtube/answer/1311392?hl=en)
- AI personas posing as human experts on health, legal, finance or politics cannot monetise — [same page](https://support.google.com/youtube/answer/1311392?hl=en)

**AI disclosure**
- Disclosure is required for realistic AI content, and the list includes AI content that "creates music that's the main focus of the video". The examples list also names "AI generated music" **without** that qualifier — [GenAI disclosure](https://support.google.com/youtube/answer/14328491?hl=en)
- Not required: non-realistic or animated content, and AI help with scripts, thumbnails, infographics or captions — [same page](https://support.google.com/youtube/answer/14328491?hl=en)
- Labels for non-music AI audio, or for animated AI content, may appear in the expanded description. Disclosing does not limit audience or earnings; repeatedly failing to disclose can lead to removal or suspension from the Partner Program — [same page](https://support.google.com/youtube/answer/14328491?hl=en)

**Shorts and music**
- For a Short with one track, half the revenue tied to its views goes to music licensing; with two tracks, two thirds. Only music from YouTube's music industry partners or Dream Track counts — [Shorts monetisation](https://support.google.com/youtube/answer/12504220?hl=en)
- A creator's own allocation and 45% share do not change when music is used — [same page](https://support.google.com/youtube/answer/12504220?hl=en)
- A Short **over one minute** with any active claim is blocked worldwide. YouTube says limits for Shorts under one minute are unchanged — [three-minute Shorts](https://support.google.com/youtube/answer/15424877?hl=en)

### Inferences
- New drawings for each video, sourced facts and varied structure fit the policy well. Repeating one scene set, music bed and script shape across uploads is the pattern to avoid.
- Keeping videos under 60 s, as the project already does, avoids the claim-triggered block.
- A quiet AI-made bed is arguably not "the main focus", but the unqualified example makes this ambiguous. The cautious choice is to select "Yes" under "AI use".
- The page does not list a stock synthetic narrator among its examples. The Supertonic voice notice in the description is still needed under the project's own rule. Whether to also select "Yes" for the voice is the user's decision.

### Gaps
- No official statement was found on ordinary text-to-speech narration over original animation.
