# Keep the generator, automate its ears

The best first addition is an automatic take checker that uses two speech recognisers. **AI4Bharat's IndicConformer-hi should listen first and Whisper large-v3 second**, because stock Whisper makes about 1.6 to 2 times as many errors on Hindi in the two benchmarks that tested both families. Next come phrase-based caption breaks, two small renderer fixes, a `qa` command and richer motion attributes, none of which needs a new library. Keep the current renderer, caption code and Supertonic voice: no source found shows a CPU-friendly replacement that is better for Hindi. Everything recommended here is free, runs locally and has terms that allow monetised videos; a few items need a credit line. The larger threat to monetisation is not licensing but YouTube's rule against templated content. No candidate library was installed or run, so its speed and Hindi quality on this i7-14700 remain untested.

**How to read the evidence.** "Local" means measured on this machine on 29 December 2026, with other jobs running. "Publisher" means the maker's own claim. "Inference" means judgement. Linked facts without a label come from the linked page. Effort is also judgement: small is a few lines, medium is a new function or command, large is an open-ended trial.

## Nine additions, ranked by value for effort

Before adding anything, back up `voices/supertonic-3` and the `supertonic` 1.3.1 package. Supertonic's repository says it is [archived, with development and support ended](https://github.com/supertone-inc/supertonic). `setup.sh` still downloads from the original address, and `voices/` is git-ignored. The two files checked there still responded today, but a new machine depends on that continuing.

| # | Add | Benefit | Effort | Licence |
|---|---|---|---|---|
| 1 | **Take checker**: IndicConformer-hi through `onnx-asr`, plus Whisper large-v3 through `faster-whisper` | Finds skipped and misread words; ranks takes so you listen to two, not all | Medium | [Model MIT](https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx), [onnx-asr MIT](https://github.com/istupakov/onnx-asr); [Whisper weights Apache-2.0](https://huggingface.co/openai/whisper-large-v3), [faster-whisper MIT](https://pypi.org/project/faster-whisper/) |
| 2 | **Phrase-based caption breaks** | Ends splits such as "1 साल बाद, इसकी"; keeps numbers with their units | Small | Own code |
| 3 | **Renderer fixes**: exact 1920-row frames, more workers | Removes a one-row gap during zooms; faster renders | Small | Own code |
| 4 | **`shorts.py qa`** plus a `facts:` list in each script | Catches technical faults and unsourced claims before review | Medium | Uses the bundled ffmpeg |
| 5 | **Motion attributes**: easings, line drawing, squash, stagger | Most visible gain in the picture | Small to medium | Own code |
| 6 | **Forced aligner**: omniASR-CTC-300M | Word highlights follow the real speech instead of an estimate | Medium | [Apache-2.0](https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner) |
| 7 | **Ducking and real sounds**: ffmpeg `sidechaincompress`, Kenney effects, FluidSynth with GeneralUser GS | Clearer voice, less synthetic sound | Small to medium | [Kenney CC0](https://kenney.nl/support); [FluidSynth LGPL-2.1](https://github.com/FluidSynth/fluidsynth/blob/master/LICENSE); [GeneralUser GS allows commercial music](https://github.com/mrbumpy409/GeneralUser-GS/blob/main/documentation/LICENSE.txt) |
| 8 | **Voice audition**: Supertonic M3 and M4, then Indic Tiny TTS (male) | A possible improvement and a fallback for an archived voice | Large | [Supertonic OpenRAIL-M](https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE); [Indic Tiny CC-BY-4.0, credit required](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi) |
| 9 | **Icons and caption fonts**: Lucide or Tabler parts; Baloo 2 or Anek Devanagari | Faster scene drawing, more character | Small | [Lucide ISC](https://raw.githubusercontent.com/lucide-icons/lucide/main/LICENSE), [Tabler MIT](https://raw.githubusercontent.com/tabler/tabler-icons/main/LICENSE); [fonts OFL, video titling allowed](https://openfontlicense.org/ofl-faq/) |

### Three fixes are already done

These are in `shorts.py`, uncommitted. Colour is now converted to BT.709 and tagged, which was verified on rendered test files. This matters because YouTube [assumes BT.709 when a file does not say](https://support.google.com/youtube/answer/1722171?hl=en). Loudness now uses voice compression, then gain and a limiter: test previews measured **-14.1 to -14.2 LUFS**, with encoded peaks of -1.1 to -1.3 dBFS. Nobody has yet judged that sound by ear. Captions are capped at 800 px, and the widest one tested ended at x=942, inside the x=950 limit.

**The existing `out/battery-experiment-hindi.webm` predates all three fixes.** It measured -16.1 LUFS and carries no colour tag (local). Render it again before uploading.

## Whisper belongs here, as the second listener

Whisper is OpenAI's open speech recogniser. It runs offline on a CPU, its licence is permissive, and `faster-whisper` is the practical way to run it. It does not improve the voice; it tells you whether a machine heard the intended words. The project rules already ask for that check, but `faster-whisper` is not installed in the project's `.venv`, and `shorts.py` does not automate it.

### Indian-trained models hear Hindi better

| Test (word error rate, lower is better) | Whisper large-v3 | IndicConformer-600M |
|---|---|---|
| [Vaani, spontaneous Hindi](https://arxiv.org/pdf/2606.21408), strictest scoring | 32.8% | **20.0%** |
| [IndicVoices Hindi](https://aclanthology.org/2026.aacl-srw.38.pdf) | 39.6% | **19.7%** |

Two cautions apply. The IndicVoices authors treat IndicConformer as an in-domain reference, which favours it. Both tests also used the 600M multilingual model, not the smaller Hindi-only one recommended here. The smaller one is a third-party conversion with no published error rate of its own. It is still the better practical choice: the int8 file is [138 MB and ungated](https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx), and its [vocabulary has no digits or Latin letters](https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx/raw/main/vocab.txt), so its output compares directly with the `say` text. Its runner, `onnx-asr`, [supports Python 3.11-3.14](https://pypi.org/project/onnx-asr/) and needs no PyTorch.

### Why keep Whisper as well

A single recogniser can blame the voice for its own mistakes. One study found recognisers [missed 33-67% of very rare words even in human speech](https://arxiv.org/pdf/2610.31470), and that checking with two more model families cut the apparent voice error two- to three-fold. Phone-related loanwords carry a similar risk (inference).

Choose large-v3 over turbo. In one test, [4.7% of turbo clips fell into repetition loops, against 0.9% for large-v3](https://arxiv.org/pdf/2609.32560). The download is [3.09 GB](https://huggingface.co/Systran/faster-whisper-large-v3). It should fit in 15 GB RAM with int8, but no speed figure was found for this CPU. Install it in a separate environment, because its tokenizer dependency [requires an older `huggingface-hub`](https://pypi.org/project/tokenizers/0.22.2/) than the project has.

### How the checker should decide

This recipe is inference from the studies above. Force Hindi, use temperature 0, turn off conditioning on previous text, and never give Whisper the script as a prompt, since that biases it towards the expected words. Normalise nukta forms, punctuation and digits, but do not use [Whisper's basic normaliser](https://github.com/openai/whisper/blob/main/whisper/normalizers/basic.py), which strips Hindi vowel signs. Rank takes by character error rate across both recognisers, and reject a take when both miss the same word. If every take fails on one loanword, suspect the spelling or the recogniser first. Then listen to the top two, because the clearest take can also be the flattest.

### Whisper is the wrong tool for caption timing

`word_times()` currently shares out each phrase's time by word length. Whisper's stock timestamps are not the fix: on English speech, an attention-based Whisper method scored [63.2 F1 at 50 ms, against 91.0 for a dedicated aligner](https://arxiv.org/pdf/2509.09987). An aligner is given the known text and only has to find when each word was spoken.

The omniASR aligner has a [publisher-reported median error of 24 ms](https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner) across 25 languages, under one frame at 30 fps. **Its Hindi evidence is only a four-clip check.** Compare about 20 words by eye and ear before relying on it. Align `say` rather than `show`, because "80%" is spoken as two words. Pick the take first, since an aligner returns times even for a word the voice skipped. The int8 model is 367 MB and can use the installed onnxruntime, with a small amount of custom code.

## Better motion needs new attributes, not a new renderer

The current resvg and Pillow renderer gives identical frames on repeat runs and shapes Hindi conjuncts correctly in the one font and phrase set tested (local). resvg [deliberately supports only static SVG](https://github.com/linebender/resvg/blob/main/README.md), so animating attributes in Python is the right design. Most existing movement uses one easing curve, so **varied easing is the cheapest visible upgrade** (inference). Add spring and anticipation curves, then `data-draw` for lines that draw themselves, squash and stretch, and staggered entrances. Line drawing needs no library: a `pathLength` and dash-offset test drew exactly half a line (local). Jointed characters, seeded particles and wipes can follow.

HyperFrames is the only alternative renderer worth a trial, for a single shot that SVG cannot do. It is [Apache-2.0](https://github.com/heygen-com/hyperframes/blob/main/LICENSE) and [seeks every frame deterministically](https://hyperframes.heygen.com/concepts/determinism). It is also pre-1.0, needs Node and a separate FFmpeg, and [has telemetry on by default in most regions](https://hyperframes.heygen.com/packages/cli).

### Two renderer fixes

During the slow zoom, only 252 of 600 test frames were exactly 1920 rows high. **54 frames were one row short, which exposes a line of background at the bottom** (local). Fix the height or pad the frame.

The renderer is capped at 8 workers. Raising that to 20 lifted frame drawing from 38-39 to 62-65 frames per second (local). The whole render will gain less than that, because the VP9 encoder managed only about 55 frames per second in its own test (600 frames in 10.8 s). Measure memory use at 20 workers first.

WebM can stay the default, as you chose. YouTube's own recommendation is [MP4 with H.264](https://support.google.com/youtube/answer/1722171?hl=en), though [WebM is supported](https://support.google.com/youtube/troubleshooter/2888402?hl=en). In the local test, x264 at slow/crf 16 matched VP9's measured quality in 2.3 s rather than 10.8 s.

### Captions should break where a speaker would

`shorts.py` splits each sentence into equal word counts. Break instead after commas and postpositions such as में, से and को, and never separate a number from its unit. Viewers [prefer breaks at grammatical boundaries](https://www.mdpi.com/1995-8692/11/3/21), and an eye-tracking study found [phrase chunks caused the fewest gaze jumps](https://andrewd.ces.clemson.edu/research/vislab/docs/perspectives.pdf), though comprehension did not differ. Neither study tested Hindi or vertical video. Switching to libass or pycaps would add a dependency for little visible gain.

## Sound and voice need your ears more than new models

### Duck the music, then replace the beeps

Ducking is not done yet. Voice, music and effects are currently mixed without it, and music and effects share one track. Split them, then duck only the music, so pops and whooshes stay crisp. A local test with a steady tone gave roughly 9 dB of ducking using threshold 0.03, ratio 4, attack 20 ms and release 350 ms; treat those as starting values.

Replace the synthesised effects with 10-15 CC0 sounds from Kenney. For music, the notes point two ways: one ranking prefers YouTube's library or Stable Audio 3, while its analysis calls FluidSynth the most predictable upgrade. My recommendation is **FluidSynth with GeneralUser GS first**, because it is local, light and avoids AI-music disclosure questions. Its author does say the origin of every sample cannot be guaranteed. If claim risk matters more than running locally, use YouTube's Audio Library, whose tracks YouTube says [won't be claimed through Content ID](https://support.google.com/youtube/answer/3376882?hl=en); filter for "Attribution not required".

Stable Audio 3 Small is a later experiment. Its maker [lists CPU as the target hardware](https://github.com/Stability-AI/stable-audio-3), but no x86 timing was found. The [licence](https://stability.ai/community-license-agreement) is free below US$1M annual revenue and requires commercial users to register.

### No evidence says another free voice beats M1

No published Hindi score or listening test for Supertonic 3 was found, so the literature cannot settle this. Start with voices already installed: the publisher describes [M1 as lively, M3 as authoritative and M4 as suited to educational content](https://github.com/supertone-oss-archive/supertonic-py/blob/main/docs/voices.md). The best fallback on paper is Indic Tiny TTS, with a [1.64% character error rate and 7x real-time speed on one older CPU thread](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi). Those are the author's figures, its style is calm, and its 24 kHz output is duller than Supertonic's 44.1 kHz.

Compare voices blind, at equal loudness and pace. Published error rates are a poor guide: Kokoro's Hindi score is 1.56% in [one author's benchmark](https://huggingface.co/sulabhkatiyar/indic-tiny-tts-hindi) and 3.66% in [another's](https://github.com/bgub/pokka/blob/main/docs/benchmarks.md).

Supertonic's licence [claims no rights in the output but requires disclosing that it is machine-generated](https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE). Keep the Hindi AI-voice line in every description.

## Automated checks protect quality and monetisation

One ffmpeg pass covering black frames, freezes, scene changes, silence and loudness took **1.6 s on the 48.6 s video** (local). Put those checks in `shorts.py qa`, apart from scene changes, whose times the script already knows. Add file facts and colour tags, a bounds check for text at final zoom, the take checker's result and a contact sheet. Crop freeze detection to the art area, because the moving progress bar can hide a frozen drawing. The contact sheet still needs a person: another project reported [8 of 8 videos passing its scan while stills showed four kinds of fault](https://github.com/howznguyen/shorts-kit/blob/HEAD/docs/soul/05-captions.md).

The `facts:` list should hold each claim, its source URL, the date checked and whether it is an estimate. The idea comes from [shorts-kit](https://github.com/howznguyen/shorts-kit) (MIT), the closest existing project to this workflow. No generator reviewed is a better base than yours; most assemble stock footage or depend on cloud services.

YouTube will not monetise [templated storylines or AI content made from generic templates that looks mass-produced](https://support.google.com/youtube/answer/1311392?hl=en). New drawings for every video are therefore a real asset. Vary the hook, structure and music too.

Uploading by hand remains the best fit. Since 2 November 2026, [API uploads from unverified projects are no longer forced to private](https://developers.google.com/youtube/v3/revision_history), but they now default to public if no privacy status is set. Any future script must set `private` explicitly.

## What to avoid, and why

| Avoid | Reason |
|---|---|
| [MMS_FA aligner](https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner), the default in `ctc-forced-aligner` | Non-commercial weights |
| [NISQA](https://github.com/gabrielmittag/NISQA) voice scoring | Non-commercial weights; no Hindi validation found |
| [MMS-TTS Hindi](https://huggingface.co/facebook/mms-tts-hin), [OmniVoice](https://huggingface.co/k2-fsa/OmniVoice), [Phonon Hindi](https://huggingface.co/gradium/phonon-40m-hi) | Non-commercial voices |
| [sanoTTS Hindi](https://huggingface.co/ampixa/sanoTTS) | Derived from Piper `pratham`, which the project already bans |
| [ZONOS3-Mini preset voices](https://huggingface.co/Zyphra/ZONOS3-Mini/discussions/5) | An employee said they will probably become non-commercial; your own recorded voice avoids this |
| [Goonj-1](https://huggingface.co/BH-Builds/goonj-1-82M) | Trained on audio made from ElevenLabs reference voices, so rights are doubtful |
| [Maya 2 Native](https://huggingface.co/maya-research/maya2-native) | Strong publisher-reported Hindi results, but needs an NVIDIA GPU |
| [MusicGen](https://huggingface.co/facebook/musicgen-small) | Non-commercial weights |
| [OpenMoji](https://github.com/hfg-gmuend/openmoji/blob/master/README.md), [LottieFiles](https://lottiefiles.com/page/license) | Share-alike terms could arguably reach the video |
| Phone-brand logos | An icon's licence does not cover the trademark; [Apple bars use of its logo without a written licence](https://www.apple.com/legal/intellectual-property/guidelinesfor3rdparties.html). Use plain text names and a generic phone |
| [Rive](https://rive.app/docs/account-admin/pricing.md) | Free exports carry a splash screen |
| [Remotion](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) | Free for you today, but means rewriting scenes in React under a company-size limit |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage), [MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2) code | AGPL; borrow ideas, not code |
| Denoisers, Hindi OCR, VMAF in every run | Little to gain: the voice has no room noise, the caption text is already known, and compression quality needs checking only once |

## Open questions

**Only your ears or phone can settle some of these.** Does the new compression sound natural or harsh? Do M3, M4 or Indic Tiny beat M1 in a blind test? Do the captions clear the buttons on your phone? Google's [ad safe-zone overlay](https://services.google.com/fh/files/misc/youtubesafezoneoverlay_vertical_final.png) ends at about y=1247 (local reading), just above the project's 1270, while unofficial guides allow more room. No official figure for ordinary Shorts was found; view an unlisted upload to check.

**Others need a trial on this machine.** Unknowns are Whisper large-v3's speed, the accuracy of the small IndicConformer file on synthetic Hindi, the aligner's Hindi accuracy, and memory use with 20 workers.

**Some have no firm public answer.** The -14 LUFS target is a [widely reported observation](https://www.meterplugs.com/blog/2019/09/18/youtube-changes-loudness-reference-to-14-lufs.html), not a YouTube specification. No controlled evidence was found for the best Shorts length, cut rate or caption size in Hindi. On AI disclosure, YouTube [exempts clearly animated content but also lists AI-generated music as an example needing disclosure](https://support.google.com/youtube/answer/14328491?hl=en). It does not clearly address ordinary synthetic narration, so ticking the AI box for the voice is your decision. YouTube says disclosure does not limit audience or earnings.

## Conclusion

The generator's weak point is feedback, not missing features. The colour and loudness faults were invisible until someone measured them, and mispronounced words have the same character. That is why the checker and `qa` command rank above new voices and effects: they make every later experiment safer to judge.

Start with the take checker on one existing script. If the two recognisers agree with your own ear on which takes are bad, build the rest around it. If they do not, you will have learned that cheaply, before trusting them with caption timing or a new voice.
