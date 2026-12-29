# Hindi TTS and voice enhancement (local, free, CPU-only), checked 2026-12-29

Nothing was installed or listened to. Every quality statement below is a published metric or a vendor claim, not a listening result. "RT" = times faster than real time. CER/WER = recognition error rate (intelligibility, not naturalness).

## Which open Hindi TTS models exist now, and does anything beat Supertonic 3 M1?

### Takeaway
No source shows any CPU-friendly open model beating Supertonic 3 for Hindi, because no comparison found includes Supertonic in Hindi. Keep M1 as default, and run a blind listening test against Indic Tiny TTS (male), Kitten TTS 2 Mini (Arjun, Vikram) and Pokka (`hi-m`). The strongest reason to line up a fallback is that Supertonic is now archived and unsupported. The best-evidenced Hindi open model, Maya 2 Native, needs an NVIDIA GPU.

### Cited Findings

**A. Practical on this CPU, and licence usable for monetised video**

| Model | Licence | Hindi evidence | Size / CPU speed | Control | Watch out |
|---|---|---|---|---|---|
| Supertonic 3 (current) | Code MIT, weights OpenRAIL-M | No Hindi-specific figure found; vendor chart only | ~99M params, 44.1 kHz | speed, steps, tags; seed via NumPy | Archived |
| Indic Tiny TTS Hindi (Dec 2026) | Weights CC-BY-4.0, code MIT | CER 1.64% on FLORES (author's test) | 22.5M; 7× RT on one 2.2 GHz Xeon thread | speed; male and female | "Calm reading voice"; 24 kHz |
| Kitten TTS 2 Mini (Nov 2026) | Apache-2.0 (models, voices, G2P) | None found | 82M, 82.7 MB int8 ONNX, "runs on CPU" | speed; 2 male, 2 female Hindi voices | Provenance dispute, see below |
| Pokka 1.1 / Mini (Dec 2026) | Apache-2.0; presets keep own licences | Hindi CER 5.14% / 4.48% vs Kokoro 3.66% | 497 / 162 MB; 9.7× / 39.7× RT on M4 Pro CPU | cloning; no emotion directions | Weaker Hindi scores |
| Kokoro-82M | Apache-2.0 | FLORES CER 1.56% | 82M; 13.6× RT PyTorch CPU on M4 Pro | speed | Python <3.13; little Hindi training data |
| Libra-TTS (Nov 2026) | Apache-2.0 | None published for Hindi | 0.3B + 114M codec; 2.4× RT Mac CPU via ONNX | 12 styles, slow/fast pace, seed | Voice origin unanswered |
| ZONOS3-Mini (Nov 2026) | Weights Apache-2.0; **preset voices unclear, may become NC** | 6.5% Hindi error in one third-party test, among its weaker languages | 100M active / ~800M total; C++/ggml CPU build | seed, rate, emotion, pace, liveliness | Use only your own cloned voice |
| Laghu 7M (Dec 2026) | Weights CC-BY-4.0, code MIT | Author reports it is *less* accurate than Piper | 6.86M, 11.3× RT | seed, cloning | Sometimes gets the first word wrong |
| Pocket-TTS Hindi derivatives (Indus, Saryps, Thanushttk) | CC-BY-4.0 | Thanushttk: 10.5% WER | ~110M; Indus 6.3× RT int8 on one EPYC thread | cloning in Saryps/Thanushttk | Research-grade, see below |
| Piper hi_IN-rohan (current alternative) | Engine GPL-3.0; dataset licence per project notes | CER 3.80% vs 3.03% Indic Tiny (300 sentences) | 15.8M | speed | Flatter (user's finding) |

- Supertonic size, languages and sample rate — [Supertonic README](https://github.com/supertone-inc/supertonic)
- Indic Tiny: benchmark tables, speed, licence, front end, style. Commercial use is allowed with credit to the model and the Rasa dataset — [model card](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi)
- Same benchmark, FLORES CER: IndicF5 1.02, AI4Bharat Indic-TTS 1.33, Kokoro 1.56, Indic Tiny 1.64, Indic Parler 2.23, XTTS-v2 2.37, MMS 3.83, SYSPIN 5.58. It is the author's own benchmark and has no naturalness score — [model card](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi)
- Kitten 2 Mini: licence, voices, ONNX — [model card](https://huggingface.co/KittenML/kitten-tts-2-mini). The card says ONNX needs no PyTorch, but the PyPI package `kittenml` 0.9.9 lists torch as a dependency (Python >=3.10) — [PyPI](https://pypi.org/project/kittenml/)
- A user accused Kitten 2 Mini of being distilled from ElevenLabs. The maintainers denied it, saying "we have not used any unlicensed voices". Unproven either way — [discussion](https://huggingface.co/KittenML/kitten-tts-2-mini/discussions/1)
- Pokka: speeds, limits, "English and the major European/CJK languages have the highest naturalness" — [model card](https://huggingface.co/bgub/pokka); Hindi CER table — [benchmarks](https://github.com/bgub/pokka/blob/main/docs/benchmarks.md); Hindi presets are SYSPIN recordings under CC-BY-4.0 — [voice attribution](https://github.com/bgub/pokka/blob/main/docs/voice-attribution.md). Needs Python >=3.12 — [PyPI](https://pypi.org/project/pokka-tts/)
- Kokoro package requires Python >=3.10,<3.13 — [PyPI](https://pypi.org/project/kokoro/). It "had only a little Hindi training data" — [Paradee card](https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3)
- Libra: styles, speeds, licence — [model card](https://huggingface.co/Ekam/Libra-TTS). A question about voice origin for monetised YouTube had no reply when checked — [discussion](https://huggingface.co/Ekam/Libra-TTS/discussions/4)
- ZONOS3-Mini: Apache-2.0 weights, 43 languages including Hindi, rate/loudness conditions — [model card](https://huggingface.co/Zyphra/ZONOS3-Mini); CPU C++ server, pinned Python 3.12, seeds, steering — [GitHub](https://github.com/Zyphra/ZONOS3-Mini)
- **ZONOS3 preset voices:** asked about a monetised YouTube channel, a Zyphra employee replied "I think we are going to license these under NC" (24 Nov 2026); unresolved — [discussion](https://huggingface.co/Zyphra/ZONOS3-Mini/discussions/5)
- ZONOS3 CPU: one review cites 1.45 s of compute for a 7.2 s clip (secondary source, CPU not identified in what I read) — [review](https://aireiter.com/blog/zonos3-mini-review)
- ZONOS3 vs VoxCPM2: ZONOS3's Hindi error was 6.5% and VoxCPM2 won Hindi. ZONOS3 got the Hindi price wrong in all four takes, so spell numbers out — [Stork test](https://www.stork.ai/blog/voxcpm2-vs-zonos3-mini-open-tts-benchmark.md)
- Laghu — [model card](https://huggingface.co/Abhay2310/laghu-tts-7m-hindi)
- Indus: one female voice, call-centre speech; "not yet an audiobook narrator" — [card](https://huggingface.co/Indus-Labs/indus-pocket-tts). Saryps: "early research release", trained without meaningful punctuation coverage, which would weaken this project's punctuation-driven pauses — [card](https://huggingface.co/saryps-labs/pocket-tts-hindi). Thanushttk — [card](https://huggingface.co/Thanushttk/pocket-tts-multilingual)

**B. Licence acceptable or conditional, but impractical (or likely so) without a GPU**

- **Maya 2 Native** (Apache-2.0, Oct 2026): best independent-style Hindi evidence. Its card reports VoiceArena Hindi Elo 1047 ±11, #2 among real-time models and #7 overall on 3 Nov 2026. Requires an NVIDIA GPU, ~9.2 GB peak, Python 3.10-3.12 — [model card](https://huggingface.co/maya-research/maya2-native). The live leaderboard page returned no rows to my fetch, so this is the vendor's copy.
- **VoxCPM2** (Apache-2.0, "free for commercial use", 2B, 48 kHz): stated requirement CUDA >=12 — [card](https://huggingface.co/openbmb/VoxCPM2). Community GGUF files exist, CPU speed not found — [GGUF](https://huggingface.co/cstr/voxcpm2-GGUF)
- **Indic-Speak** (Bodhan AI, 3.78B, speaker + style labels, seed) — [card](https://huggingface.co/bodhan-ai/indic-speak). Custom licence: free commercial use with credit when shipping the model, conditions on hosting — [licence deed](https://github.com/Bodhan-AI/bodhan-model-info/blob/main/licenses/indic-open-model-license/v1/Indic_Open_Model_License_Deed.md)
- **Indic Parler-TTS** (Apache-2.0, 938M, gated): text prompts control pitch, rate and expressivity, but Hindi is not among the 10 languages with official emotion support — [card](https://huggingface.co/ai4bharat/indic-parler-tts)
- **IndicF5** (MIT, 351M, gated): best FLORES CER above; needs a reference clip, and terms allow cloning only with explicit permission — [card](https://huggingface.co/ai4bharat/IndicF5)
- **Chatterbox Multilingual Hindi** (MIT, 500M) — [Hindi card](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-hi). Exaggeration and cfg controls; every output carries an inaudible watermark; repo is now an unsupported archive. The advertised 3× RT CPU speed is for the English-only Nano, not this model — [GitHub](https://github.com/resemble-ai/chatterbox)
- **Svara-TTS v1** (Apache-2.0, 3.3B) — [card](https://huggingface.co/kenpath/svara-tts-v1); **Veena** (Apache-2.0, 3.8B) — [card](https://huggingface.co/maya-research/Veena); **Orpheus Hindi** (tagged Apache-2.0, gated, "research release") — [card](https://huggingface.co/canopylabs/3b-hi-ft-research_release)
- **MOSS-TTS v1.5** (Apache-2.0, Hindi added) — [card](https://huggingface.co/OpenMOSS-Team/MOSS-TTS-v1.5); **NVIDIA Magpie 357M** (NVIDIA Open Model License, "ready for commercial use"; its five voices are English speakers) — [card](https://huggingface.co/nvidia/magpie_tts_multilingual_357m)
- **Fish Audio Drama 3** (Community License): commercial use allowed only below USD 500,000 annual revenue — [licence](https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE). Published speeds are H200 GPU — [card](https://huggingface.co/fishaudio/drama-3)
- **Higgs TTS 3** (4B): non-commercial licence, *but* a Creator Use Grant allows monetised videos if you credit Boson AI's Higgs Audio — [card](https://huggingface.co/bosonai/higgs-tts-3-4b)

**C. Do not use: non-commercial, research-only or risky**

- **OmniVoice**: weights CC-BY-NC because of training data, although code is Apache-2.0 — [card](https://huggingface.co/k2-fsa/OmniVoice)
- **MMS-TTS Hindi**: CC-BY-NC-4.0 — [card](https://huggingface.co/facebook/mms-tts-hin)
- **Fish S2 Pro**: Fish Audio Research License — [card](https://huggingface.co/fishaudio/s2-pro); **OpenAudio S1-mini**: CC-BY-NC-SA — [card](https://huggingface.co/fishaudio/openaudio-s1-mini)
- **XTTS-v2**: Coqui Public Model License, a custom licence — [card](https://huggingface.co/coqui/XTTS-v2)
- **VoxTream3** — [card](https://huggingface.co/herimor/voxtream3) and **Phonon-40m-hi** — [card](https://huggingface.co/gradium/phonon-40m-hi): both CC-BY-NC-4.0
- **Goonj-1-82M** (Kokoro fine-tune, tagged Apache-2.0): trained on synthetic audio made from ElevenLabs reference voices with Fish S2 Pro, so upstream rights are questionable — [card](https://huggingface.co/BH-Builds/goonj-1-82M)
- **sanoTTS Hindi** (`hi-nano`): derived from Piper *pratham*, which this project already excludes as non-commercial — [card](https://huggingface.co/ampixa/sanoTTS)

**D. No official Hindi in the sources checked**
- Qwen3-TTS covers ten languages; Libra says it adds Hindi beyond them — [Libra card](https://huggingface.co/Ekam/Libra-TTS). Community Hindi fine-tunes exist, e.g. [this one](https://huggingface.co/viswamaicoe/Qwen3-TTS-12Hz-1.7B-Hindi); not evaluated.
- VibeVoice (MIT) is not tagged for Hindi — [card](https://huggingface.co/microsoft/VibeVoice-1.5B)

### Inferences
- Best fallback is Indic Tiny TTS male: clean licence, no eSpeak, ONNX path, and built from read and conversational speech. It may sound calmer than M1, and 24 kHz is duller than 44.1 kHz.
- Kitten 2 Mini is the easiest drop-in technically, but has no Hindi evidence and a disputed (denied) provenance.
- The multi-billion-parameter autoregressive models in B are marked impractical from parameter count and GPU-only documentation, not from a CPU test. IndicF5 and Chatterbox could run offline on CPU, but probably slower than real time, which multiplies across many takes.
- For more expression without a GPU, ZONOS3-Mini with the user's *own* recorded voice is the most interesting experiment. It avoids the preset-voice problem.
- CER differences of around 1 point do not predict which voice viewers prefer. A blind A/B on real script lines should decide.

### Gaps
- No Hindi listening-test or CER result for Supertonic 3 was found, so "beats the current voice" cannot be answered from literature.
- No CPU timing on an i7-14700 for any model. All speeds are from other machines.
- MeloTTS was not researched. Sooktam-2 (tagged Apache-2.0) was gated and not reviewed.
- Python 3.14 support was not confirmed for the alternatives; plan a separate Python 3.12 venv.

## What does the Supertonic 3 licence require, and what features does it have?

### Takeaway
Monetised videos are allowed, provided you say the audio is machine-generated and avoid the listed harmful uses. The project was archived in 2026, so keep local copies of the weights, package and licence. Tags exist but are untested here in Hindi, and there is no longer an official way to make a custom voice.

### Cited Findings
- Sample code is MIT; the model is OpenRAIL-M — [model card](https://huggingface.co/Supertone/supertonic-3)
- From the [LICENSE](https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE):
  - The copyright grant is royalty-free, and nothing in the text I read bars commercial use.
  - Section 6: the licensor "claims no rights in the Output"; you are accountable for it.
  - Attachment A(e): no publishing content "without expressly and intelligibly disclaiming that the information and/or content is machine generated".
  - Also barred: unlawful use, harmful false information, impersonation without consent, harassment, discrimination, and medical advice.
  - Section 4: passing on the *model* requires including the licence and its use restrictions.
  - Section 7: make "reasonable efforts to use the latest version".
- **Status:** "This repository is archived. Development and support have ended." Code and weights moved to `supertone-oss-archive`; the archive does not include Voice Builder — [GitHub](https://github.com/supertone-inc/supertonic), [archived weights](https://huggingface.co/supertone-oss-archive/supertonic-3)
- A third-party mirror says Voice Builder became unavailable after 31 Aug 2026 — [mirror](https://huggingface.co/lnkiai/supertonic-3-mirror)
- Latest package is 1.3.1 (18 May 2026), already installed here — [PyPI](https://pypi.org/project/supertonic/)
- **Tags:** 10 inline tags, but the docs I read name only `<laugh>`, `<breath>`, `<sigh>` — [GitHub](https://github.com/supertone-inc/supertonic)
- **Prosody:** speed 0.7-2.0, steps, and silence between chunks — [Python package](https://github.com/supertone-oss-archive/supertonic-py). I saw no pitch, emotion or emphasis setting.
- **Presets:** M1 is "lively, upbeat", for "upbeat explainers"; M3 is "polished, authoritative"; M4 is "soft, neutral-toned", for "educational content, friendly explainers" — [voices doc](https://github.com/supertone-oss-archive/supertonic-py/blob/main/docs/voices.md)
- YouTube requires disclosure for realistic AI content, such as making a real person appear to say something they did not. The page as summarised to me does not address generic AI voiceover — [YouTube Help](https://support.google.com/youtube/answer/14328491)

### Inferences
- Local code reading (`supertonic/core.py`, 1.3.1): the starting noise uses `np.random.randn`, so the project's `np.random.seed(take)` is a valid seed control. Duration is predicted, then divided by `speed`; it is not derived from that noise. So takes change delivery and clarity more than overall length.
- The project's Hindi description line is a sensible way to meet A(e). The licence does not say where the notice must go.
- Low-cost improvements to try: `<breath>` before a reveal line; M3 and M4 on the same script; rank takes by recognition score *and* pitch variation, since clearest alone may favour flat takes.
- Changing the speed per scene, within a narrow band around 5.4 syllables/s, may sound less mechanical than forcing one pace.

### Gaps
- The full list of 10 tags, and whether they work in Hindi, was not found.
- No legal advice or case law was sought; the licence reading is plain-language.
- Secondary search text said Supertone resolved to dissolve in July 2026; I could not confirm it in a page I opened.

## Which Hindi text-normalisation and G2P tools are free to use?

### Takeaway
Supertonic takes raw Devanagari, so a phoneme (G2P) tool will not plug into it. The useful addition is a number/unit expander: `zyphra-textnorm` for full sentences or `indic-numtowords` for plain numbers. The existing hand-written `say` line plus `SAY_AS` remains the right design for English loanwords.

### Cited Findings

| Tool | Licence | Does | Python |
|---|---|---|---|
| [zyphra-textnorm](https://pypi.org/project/zyphra-textnorm/) 0.4.3 | MIT AND Apache-2.0 AND Unicode-3.0 | Written to spoken text; Hindi listed; no dependencies | >=3.9, abi3 Linux wheels ([GitHub](https://github.com/Zyphra/zyphra-textnorm)) |
| [NeMo-text-processing](https://github.com/NVIDIA/NeMo-text-processing) 1.2.0 | Apache-2.0 | Hindi rules for dates, money, units, time, phone, fractions | Not pinned; not tested |
| [indic-numtowords](https://pypi.org/project/indic-numtowords/) 1.1.0 | MIT | Non-negative integers; variants such as "डेढ़ सौ" for 150 | >=3.6 |
| [Indic Tiny front end](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi) | MIT code, one optional CC BY-SA table | Numbers, units, English words to Devanagari (hello to हेलो), acronyms (4G to फ़ोर जी) | 3.9+ |
| [normox](https://huggingface.co/tarpetos/normox) | MIT | Neural normaliser; Hindi example reads 8:30 as आठ बजकर तीस मिनट | Not on PyPI |
| [num2words](https://pypi.org/project/num2words/) 0.5.14 | LGPL | Numbers; Hindi coverage not checked | any |
| [indic-nlp-library](https://pypi.org/project/indic-nlp-library/) 0.92 | MIT | General Indic text handling (last release 2023) | >=3.5 |
| [epitran](https://pypi.org/project/epitran/) 1.36.0 | MIT variant | Grapheme to phoneme; Hindi schwa quality not checked | >=3.10 |
| [phonemizer](https://pypi.org/project/phonemizer/) 3.6.0 | **GPL-3.0+** | eSpeak-based phonemes | >=3.10 |
| [misaki](https://pypi.org/project/misaki/) 0.9.4 | Apache-2.0 | Kokoro's G2P; Hindi goes through eSpeak ([Goonj card](https://huggingface.co/BH-Builds/goonj-1-82M)) | **<3.13** |
| [aksharamukha](https://pypi.org/project/aksharamukha/) 2.3 | **AGPL-3.0** | Script conversion | any |

### Inferences
- GPL/AGPL tools do not restrict the videos you make; the terms matter if this code is distributed.
- Best use: a `check` step that expands the digits in `show` and compares the result with `say`, catching mismatches without changing the voice path.
- The Indic Tiny lookup table could suggest Devanagari spellings for English words. A human should still confirm them, since the card itself warns spellings may differ from what you expect.
- Schwa deletion is handled inside the voice model, so errors are best fixed by respelling in `SAY_AS`, as now.

### Gaps
- No Hindi accuracy comparison between these normalisers was found.
- No dedicated, maintained Hindi schwa-deletion package was identified; I did not search exhaustively.

## Which speech post-processing tools are worth using on TTS audio?

### Takeaway
Use the bundled ffmpeg: a light high-pass, gentle EQ, mild compression, optional de-esser, and two-pass loudness. Skip denoisers and "enhancers": Supertonic output is synthetic 44.1 kHz speech with no recorded room noise to remove.

### Cited Findings
- The project already runs single-pass `loudnorm=I=-14:TP=-1.5:LRA=11`. ffmpeg supports single and double pass. Linear scaling needs all `measured_*` values, and falls back to dynamic mode if the target LRA is below the source LRA or true peak would exceed the target — [ffmpeg docs](https://ffmpeg.org/ffmpeg-filters.html)
- Local check: the bundled ffmpeg has `highpass`, `equalizer`, `acompressor`, `deesser`, `alimiter`, `loudnorm`, `speechnorm`, `rubberband`, `sidechaincompress`, `arnndn`, `afftdn`.

| Tool | Licence | CPU feasibility | Verdict for TTS |
|---|---|---|---|
| ffmpeg filters | Already in use | Trivial | **Use** |
| [Pedalboard](https://pypi.org/project/pedalboard/) 0.9.26 | **GPL-3.0** | Fine; cp314 wheels | Optional; adds little over ffmpeg unless you want [VST3 plugins](https://github.com/spotify/pedalboard) |
| [pyloudnorm](https://pypi.org/project/pyloudnorm/) 0.2.0 | MIT | Trivial | Useful to level each scene before joining |
| [Parselmouth](https://pypi.org/project/praat-parselmouth/) 0.4.7 | **GPL-3.0+** | Fine; cp314 wheels | Useful to *measure* pitch variation between takes |
| [DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | MIT or Apache-2.0, code and weights | Real-time; prebuilt binary without Python | Only for the user's own microphone recordings |
| [Resemble Enhance](https://github.com/resemble-ai/resemble-enhance) | MIT code | Pins torch 2.1.1, numpy 1.26 and [deepspeed](https://pypi.org/project/resemble-enhance/); CPU speed not found | Skip |
| [ClearerVoice](https://github.com/modelscope/ClearerVoice-Studio) | [Apache-2.0](https://pypi.org/project/clearvoice/) | CPU speed not found | Only if a 24 kHz fallback voice sounds dull (it offers 48 kHz super-resolution) |
| [noisereduce](https://pypi.org/project/noisereduce/) 3.0.3 | MIT | Fine | Skip for TTS |

- DeepFilterNet's Python package needs numpy <2 — [PyPI](https://pypi.org/project/deepfilternet/); this project has numpy 2.5.5, so prefer the binary.

### Inferences
- Suggested starting chain, to tune by ear (my values, not from a source): `highpass=f=80, equalizer=f=250:t=q:w=1:g=-2, equalizer=f=3500:t=q:w=1:g=2, acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120, deesser=i=0.3`, then two-pass `loudnorm`. Apply the voice filters to the voice track before mixing music and effects.
- Two-pass loudness should avoid level drift across a short clip, because the gain is constant when linear mode holds. If the mix breaks the conditions above, ffmpeg silently uses dynamic mode, so check the reported normalisation type.
- Ducking music under speech with `sidechaincompress` is likely more audible to viewers than any AI enhancer.
- Avoid stretching audio (`rubberband`) to hit the pace; Supertonic's own `speed` regenerates speech instead.

### Gaps
- No study was found measuring enhancers on clean neural TTS; "skip" is reasoning, not a test result.
- The licence of Resemble Enhance's *weights* was not separately confirmed.

## Recommended order of work

### Takeaway
Protect the current voice first, then polish it, then test replacements by ear.

### Cited Findings
- The archive notice says no further updates or support, which makes step 1 time-sensitive — [GitHub](https://github.com/supertone-inc/supertonic)

### Inferences
1. Back up `voices/supertonic-3` (its `LICENSE` is already there) and the `supertonic` 1.3.1 wheel.
2. Add the ffmpeg voice chain and two-pass loudness.
3. Compare M1, M3 and M4, and try `<breath>` in Hindi.
4. Blind-test Indic Tiny male, Kitten Arjun/Vikram and Pokka `hi-m` on two real scripts in a Python 3.12 venv, at matched loudness and pace.
5. If the user wants more expression or a unique voice, try ZONOS3-Mini on CPU with their own recording, never its presets.
6. If a CC-BY model is adopted (Indic Tiny, Pokka's Hindi preset), add its credit line to upload descriptions. Keep the AI-voice line regardless.

### Gaps
- Steps 2-5 need the user's ears; no published evidence settles them.
