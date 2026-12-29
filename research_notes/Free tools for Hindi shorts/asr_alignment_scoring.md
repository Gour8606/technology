# Speech recognition, forced alignment and take scoring for Hindi (CPU only, December 2026)

Research only: nothing was installed or run on this machine, so there are no local speed or accuracy measurements. "Card" means the publisher's own model card (self-reported). WERs from different test sets are not comparable.

**Recommendation in brief**
- (a) Take picker: AI4Bharat **IndicConformer-hi**, int8 ONNX, via `onnx-asr`. Use **Whisper large-v3 through faster-whisper** as a second opinion. Rank on CER, then listen to the finalists.
- (b) Caption times: the **omniASR-CTC-300M forced aligner** (Apache-2.0, native Devanagari), int8 ONNX. FuseAlign v2 is the accuracy challenger, but its Hindi support is unconfirmed.
- Avoid for a monetised channel: MMS_FA weights and NISQA weights (both non-commercial).

## 1. Whisper family: how good is it for Hindi, and does it fit this machine?

### Takeaway
Whisper runs on this CPU and is permissively licensed, but stock Whisper is clearly weaker on Hindi than Indian-trained models. It is a useful second listener, not the best first one. Prefer large-v3 to turbo for judging takes, because turbo loops more.

### Cited Findings
**Hindi accuracy**
- Whisper paper, FLEURS Hindi WER: tiny 102.3, small 38.4, medium 26.8, large-v2 21.5 (Hindi is the last column of that table block) — [Whisper paper](https://arxiv.org/pdf/2212.04356)
- Vaani benchmark (spontaneous Hindi), WER under three increasingly tolerant scoring methods: whisper-large-v3 32.8 / 30.0 / 26.4; IndicConformer-600M 20.0 / 16.8 / 13.1, the best open model listed — [Vaani Benchmark](https://arxiv.org/pdf/2606.21408)
- IndicVoices Hindi, zero-shot WER / CER: Whisper-large-v3 39.6% / 21.7%; IndicConformer-600M 19.7% / 8.9%. The authors call IndicConformer an in-domain reference — [AACL SRW 2026](https://aclanthology.org/2026.aacl-srw.38.pdf)
- FLEURS Hindi zero-shot CER for large-v3 is 9.28% — [BuzzASR card](https://huggingface.co/BuzzASR/hindi)

**Hindi fine-tunes**

| Model | Hindi WER (card or paper) | Licence |
|---|---|---|
| [vasista22/whisper-hindi-large-v2](https://huggingface.co/vasista22/whisper-hindi-large-v2) | FLEURS 6.8, Common Voice 11 10.98 | Apache-2.0 |
| [vasista22/whisper-hindi-small](https://huggingface.co/vasista22/whisper-hindi-small) | FLEURS 9.02, Common Voice 11 14.12 | Apache-2.0 |
| [ARTPARK-IISc/whisper-large-v3-vaani-hindi](https://huggingface.co/ARTPARK-IISc/whisper-large-v3-vaani-hindi) | FLEURS 11.20, Common Voice 13.84, Vaani 24.66 | Apache-2.0 |
| AI4Bharat IndicWhisper (medium) | FLEURS 11.4, IndicTTS 7.6, average 13.6 ([Vistaar](https://arxiv.org/pdf/2305.15386)) | not checked |

- vasista22 models were trained on FLEURS train+dev among other corpora — [card](https://huggingface.co/vasista22/whisper-hindi-large-v2)
- Oriserve's Whisper-Hindi2Hinglish models write romanised Hinglish ("Mehnat to poora karte hain"), and their WER is computed against transliterated references — [Apex card](https://huggingface.co/Oriserve/Whisper-Hindi2Hinglish-Apex)

**CPU speed and RAM**
- faster-whisper README, *small* model, beam 5, 8 threads on an i7-12700K: int8 1m42s and 1,477 MB; fp32 2m37s and 2,257 MB; openai-whisper fp32 6m58s and 2,335 MB; whisper.cpp fp32 2m05s and 1,049 MB — [faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- whisper.cpp memory: small ~852 MB, large ~3.9 GB — [whisper.cpp](https://github.com/ggml-org/whisper.cpp)
- CTranslate2 downloads: large-v3 3.09 GB, turbo 1.62 GB — [large-v3](https://huggingface.co/Systran/faster-whisper-large-v3), [turbo](https://huggingface.co/deepdml/faster-whisper-large-v3-turbo-ct2)

**Word timestamps**
- F1 at 50 ms tolerance on English TIMIT: MFA 91.0, WhisperX 79.9, a prior attention-based Whisper method 63.2, and the paper's new character-based method 80.7. The authors say Whisper's stock timestamps trail their method by about 39.5 points — [Whisper Has an Internal Word Aligner](https://arxiv.org/pdf/2509.09987)

**Hallucination**
- On 42 clips of pure room tone, large-v3 wrote words on 61.9% and turbo on 59.5%. In the repetition test, the 95th percentile of emitted/true repeats was 1.00 for large-v3 and 18.3 for turbo. On FLEURS, 4.7% of turbo clips looped versus 0.9% for large-v3 — [How to Reduce Whisper Hallucination](https://arxiv.org/pdf/2609.32560)
- Hallucinations rise for very short and very long excerpts (read from a search excerpt, not the full paper) — [Investigation of Whisper ASR Hallucinations](https://arxiv.org/html/2501.11378v1)

**Licences and Python 3.14**
- openai-whisper, faster-whisper, CTranslate2 and pywhispercpp are MIT — [openai-whisper](https://pypi.org/project/openai-whisper/), [faster-whisper](https://pypi.org/project/faster-whisper/), [ctranslate2](https://pypi.org/project/ctranslate2/), [pywhispercpp](https://pypi.org/project/pywhispercpp/). Weights: large-v3 Apache-2.0, turbo MIT — [large-v3](https://huggingface.co/openai/whisper-large-v3), [turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- CTranslate2 4.9.5 and pywhispercpp 1.5.3 publish cp314 Linux wheels — [ctranslate2](https://pypi.org/project/ctranslate2/), [pywhispercpp](https://pypi.org/project/pywhispercpp/)
- faster-whisper 1.2.1 requires `tokenizers<1` — [PyPI](https://pypi.org/project/faster-whisper/). tokenizers 0.22.2 has a compatible abi3 wheel but requires `huggingface-hub<2.0` — [PyPI](https://pypi.org/project/tokenizers/0.22.2/)

### Inferences
- faster-whisper should install on 3.14, but in the project's `.venv` pip would probably downgrade `huggingface_hub` (now 2.8.0). supertonic only asks for >=0.10, so this may be harmless; a separate venv is safer.
- large-v3 int8 should fit in 15 GB RAM. Speed for 4-6 s clips is unmeasured here.
- For take checking: force `language="hi"`, temperature 0, `condition_on_previous_text=False`, trim silence. Do **not** pass the script as a prompt or hotwords, since that biases Whisper towards the expected words.
- Hindi fine-tunes trained on read speech suit clean TTS better than their spontaneous-speech scores suggest. The vasista22 models need converting to CTranslate2 format.

### Gaps
- No CPU benchmark found for large-v3 or turbo int8 on an i7-14700, and no Hindi word-timestamp accuracy for any Whisper variant.
- No Hindi WER found for turbo specifically.

## 2. Alternatives: what beats Whisper on Hindi and runs on CPU?

### Takeaway
IndicConformer is the strongest open choice, and an ungated 138 MB int8 Hindi ONNX build exists. NVIDIA's Nemotron 3.5 ASR is the best newer alternative.

### Cited Findings

| Model | Hindi evidence | Licence / access | CPU fit |
|---|---|---|---|
| **IndicConformer-hi (large), ONNX export** | Family leads the two benchmarks above (those tested the 600M multilingual model, not this one) | MIT, ungated; int8 138 MB, fp32 481 MB — [card](https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx) | Very good (inferred from size) |
| IndicConformer-600M multilingual | WER 14.8, or 10.2 when valid spelling variants count — [OIWER paper](https://arxiv.org/html/2603.00941v1) | MIT, **gated** (login and accept) — [card](https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual) | Good, ships ONNX |
| Nemotron 3.5 ASR 0.6B | FLEURS Hindi WER 6.81-8.13 with language set, depending on look-ahead — [card](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) | OpenMDW-1.1, ungated | Plausible: q8 GGUF supplied |
| Zencastr Hindi fine-tune of Nemotron | Vaani 18.6 vs 20.2 base; Voice Arena 7.42 vs 12.44 — [card](https://huggingface.co/zencastr/nemotron-3.5-asr-streaming-0.6b-hindi) | Indic Open Model License 1.0: commercial self-hosting allowed, third-party API hosting restricted — [licence](https://huggingface.co/zencastr/nemotron-3.5-asr-streaming-0.6b-hindi/blob/main/licenses/Indic-Open-Model-License-1.0.md) | Plausible: q8 GGUF, C++ runtime |
| Qwen3-ASR 1.7B / 0.6B | FLEURS Hindi 17.15 / 19.12 — [report](https://arxiv.org/pdf/2601.21337) | Apache-2.0 | Usable, slower; no accuracy gain |
| omniASR LLM 1B | Vaani 32.2, about level with Whisper large-v3 — [Vaani](https://arxiv.org/pdf/2606.21408) | Apache-2.0 | Weak as recogniser; useful for alignment |
| MMS-1B-all | WER 43.2 — [OIWER paper](https://arxiv.org/html/2603.00941v1) | not checked | Not worth it |
| Shrutam-HindiASR-1.0 | Vaani 24.5 — [Vaani](https://arxiv.org/pdf/2606.21408) | Apache-2.0 — [card](https://huggingface.co/bharatgenai/Shrutam-HindiASR-1.0) | not checked |
| Vosk hi-0.22 | 14.85 on Common Voice — [Vosk models](https://alphacephei.com/vosk/models) | Apache-2.0; 42 MB or 1.5 GB | Light, but PyPI package dates from [2022](https://pypi.org/project/vosk/) |

- The IndicConformer-hi vocabulary (257 tokens) has nukta and chandrabindu but no Latin letters or digits — [vocab.txt](https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx/raw/main/vocab.txt)
- `onnx-asr` 0.13.0 is MIT, needs only numpy and onnxruntime (plus huggingface-hub for downloads), supports Python 3.11-3.14, runs NeMo Conformer CTC models and returns token timestamps and log probabilities — [onnx-asr](https://github.com/istupakov/onnx-asr), [PyPI](https://pypi.org/project/onnx-asr/)
- onnx-asr's CPU figure for the larger Parakeet 0.6B is 36x real time on a Ryzen 9800X3D — [onnx-asr](https://github.com/istupakov/onnx-asr)
- sherpa-onnx 2.0.4 has cp314 wheels — [PyPI](https://pypi.org/project/sherpa-onnx/)

### Inferences
- IndicConformer's all-Devanagari output matches the script's `say` field directly, so "80%" versus "अस्सी परसेंट" never arises.
- `onnx-asr` fits the existing Python 3.14 `.venv` (numpy, onnxruntime and huggingface_hub are already there), with no PyTorch. Checking a take should take well under a second.

### Gaps
- No published WER for this exact ONNX/int8 export; it is a third-party conversion.
- Hindi support in Parakeet v3 and Canary was not checked.

## 3. Forced alignment: accurate word times when the transcript is known

### Takeaway
Use the Apache-2.0 omniASR-CTC-300M aligner on native Devanagari text. No aligner has a proper published Hindi accuracy benchmark, so check about 20 words by eye and ear first.

### Cited Findings

| Aligner | Hindi | Accuracy evidence | Licence | Ease on this machine |
|---|---|---|---|---|
| **omniASR-CTC-300M aligner** — [card](https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner) | Listed; native script | Median 24 ms (MMS-FA 21, FuseAlign 16) on 25 languages; Hindi only a 4-clip check, within about 10-30 ms of MMS-FA | Apache-2.0 | int8 ONNX 367 MB |
| FuseAlign v2 (Zyphra) — [card](https://huggingface.co/Zyphra/zyphra-fusealign-v2) | 73 training languages, **list not found** | 7.45% of TIMIT words off by >50 ms vs 20.17% for Qwen3-FA | Apache-2.0 | C++ build, or Python 3.12 with torch; 0.55 s per TIMIT clip on 16 CPU threads — [repo](https://github.com/Zyphra/fusealign-multilingual) |
| MMS_FA / default `ctc-forced-aligner` model — [card](https://huggingface.co/MahmoudAshraf/mms-300m-1130-forced-aligner) | Yes, romanised | Median 21 ms (table above) | **CC-BY-NC-4.0: avoid** | torch |
| WhisperX 3.8.6 — [PyPI](https://pypi.org/project/whisperx/) | Can load the omniASR model | 36 ms with that model (same card) | BSD-2 code | Python <3.14, pins torch 2.8 and pyannote: heavy |
| Montreal Forced Aligner — [Hindi dictionary](https://mfa-models.readthedocs.io/en/latest/dictionary/Hindi/Hindi%20CV%20dictionary%20v2_0_0.html) | 11,113-word dictionary with a matching acoustic model | Best in English tests: 91.0 F1 at 50 ms — [paper](https://arxiv.org/pdf/2509.09987) | Tool MIT; dictionary CC-0 | Loanwords missing from the dictionary need pronunciations |
| Qwen3-ForcedAligner-0.6B — [card](https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B) | **Not among its 11 languages** | n/a | Apache-2.0 | Rule out |
| stable-ts — [PyPI](https://pypi.org/project/stable-ts/) | Through Whisper | No Hindi figure found | MIT | Needs torch and openai-whisper |
| Bournemouth Forced Aligner — [PyPI](https://pypi.org/project/bournemouth-forced-aligner/) | `hi` preset (seen in a search excerpt) | not checked | GPLv3 (same excerpt) | CPU-friendly |

- omniASR aligner details: int8 matches 98% of fp32 word boundaries and stays within one 20 ms frame. Use native script, because romanising non-Latin text drifts by hundreds of ms or more. Use `edges` mode; `segment` mode puts word starts about 55 ms late — [card](https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner)
- Its vocabulary covers every character in a test string I checked (स्मार्टफ़ोन बैटरी अस्सी परसेंट चाँद ज़्यादा) — [vocab.json](https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner/raw/main/vocab.json)
- The publisher's standalone `aligner.py` falls back to a NumPy Viterbi when torchaudio is missing, though the script still imports torch — [aligner.py](https://github.com/Cis-Labs-Hub/forced-aligner/blob/main/scripts/aligner.py)
- torchaudio 2.11 is in maintenance but its README still lists `forced_align` — [torchaudio](https://github.com/pytorch/audio). Its 2.11.1 wheel is `py3-none`, and torch 2.16.0 has cp314 wheels — [torchaudio](https://pypi.org/project/torchaudio/), [torch](https://pypi.org/project/torch/)

### Inferences
- Lightest route: run the int8 ONNX file with the onnxruntime already installed and write a small NumPy Viterbi. It could replace `word_times()` in `shorts.py` (which weights words by `len(w) + 2`) without adding torch.
- Align the `say` text, not `show`: "80%" is spoken as two words, so each `show` word needs a mapping to its `say` words.
- Captions change on video frames (33 ms at 30 fps), so errors near 24 ms would be about one frame.
- IndicConformer could align too, but its frames are coarser (4x subsampling, about 40 ms) and its tokens span several characters.
- Alignment always returns times, even if the voice skipped a word. Pick the take first, then align it.

### Gaps
- No hand-labelled Hindi alignment benchmark found.
- Whether FuseAlign was trained on Hindi; MFA Hindi acoustic model's licence.
- CPU time for the omniASR aligner is unpublished; a few seconds or less per scene is my expectation, not a measurement.

## 4. Scoring TTS takes automatically

### Takeaway
Rank takes by CER from two unrelated recognisers after careful Hindi normalisation. Treat naturalness predictors as a weak tie-breaker at most: none found was validated on Hindi.

### Cited Findings
**Two recognisers**
- Best-of-N TTS selection depends strongly on the recogniser family used for evaluation. Combining ranks across families gave a 12% relative WER reduction at N=10 (English, F5-TTS) — [Yu & Kang](https://arxiv.org/pdf/2607.08256)
- A recogniser missed 33-67% of very rare words even in human speech; checking with two more families cut the apparent TTS error two- to three-fold — [Measuring the Verifier's Floor](https://arxiv.org/pdf/2610.31470)

**Normalisation**
- Whisper's own basic normaliser replaces all Unicode mark characters (category M) with spaces, or drops non-spacing marks, which destroys Hindi matras — [source](https://github.com/openai/whisper/blob/main/whisper/normalizers/basic.py)
- Accepting valid spelling variants lowers Hindi WER by 5.8 points on average, partly because of loanwords — [OIWER](https://arxiv.org/html/2603.00941v1). An MIT package exists: [voi-oiwer](https://pypi.org/project/voi-oiwer/)
- jiwer 4.0.0 (Apache-2.0) is pure Python; rapidfuzz has cp314 wheels; indic-nlp-library is MIT — [jiwer](https://pypi.org/project/jiwer/), [rapidfuzz](https://pypi.org/project/rapidfuzz/), [indic-nlp-library](https://pypi.org/project/indic-nlp-library/)

**Naturalness predictors**

| Tool | Licence | Notes |
|---|---|---|
| UTMOSv2 | MIT — [card](https://huggingface.co/sarulab-speech/UTMOSv2) | Five 819 MB fold files; not on PyPI under that name; heavy on CPU |
| NISQA / NISQA-TTS | Code MIT, **weights CC BY-NC-SA 4.0: avoid** — [repo](https://github.com/gabrielmittag/NISQA) | PyPI package pins 2024-era torch 2.2.1 |
| DNSMOS (`speechmos`) | Not stated on PyPI — [PyPI](https://pypi.org/project/speechmos/) | Built to judge noise suppression, not TTS |

- A 860-utterance TTS study found MOS predictors respond to acoustic signal properties and do not reliably catch the range of errors people hear — [Beyond Naturalness](https://arxiv.org/pdf/2608.09930)
- Raising predicted MOS by optimisation brought no consistent gain in listening tests — [MOSmaxxing](https://arxiv.org/pdf/2612.16096)

**Pitch**
- praat-parselmouth 0.4.7 has cp314 wheels, GPLv3 — [PyPI](https://pypi.org/project/praat-parselmouth/). librosa 1.1.0 is ISC — [PyPI](https://pypi.org/project/librosa/)

### Inferences
Suggested pipeline:
1. Normalise both sides: NFC, then one nukta form; strip punctuation, danda and zero-width characters; optionally fold chandrabindu to anusvara; map known loanword variants (reuse the `SAY_AS` idea). Keep matras.
2. Compare against `say`. For Whisper, convert any digits or Latin words back to the spoken form first.
3. Score CER with spaces removed, because Hindi compounds may be joined or split. Use WER only to show which word failed.
4. Average each take's rank from IndicConformer and Whisper. Reject takes where both miss the same word.
5. Break ties with the aligner's per-word confidence, the project's 4.2-5.3 syllables/s target, and pitch range (to catch flat takes). Then listen to the top two.

- If every take fails on the same loanword, suspect the recogniser or the spelling before rejecting the voice.
- GPL tools used privately to make a video do not affect the video's licence; it would matter only if the code were distributed.

### Gaps
- No Hindi validation found for UTMOSv2, NISQA or DNSMOS.
- No study found that tests ASR-based take picking on Hindi TTS.
