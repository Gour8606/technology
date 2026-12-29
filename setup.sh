#!/usr/bin/env bash
# Create the virtual environments and download the voices (~450 MB) and speech recognisers (~3.2 GB).
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
mkdir -p voices
base=https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/rohan/medium
for f in hi_IN-rohan-medium.onnx hi_IN-rohan-medium.onnx.json; do
  [ -s "voices/$f" ] || { curl -fsSL -o "voices/$f.part" "$base/$f" && mv "voices/$f.part" "voices/$f"; }
done
base=https://huggingface.co/Supertone/supertonic-3/resolve/main
files="LICENSE config.json onnx/tts.json onnx/unicode_indexer.json onnx/text_encoder.onnx onnx/duration_predictor.onnx onnx/vector_estimator.onnx onnx/vocoder.onnx"
for v in M1 M2 M3 M4 M5 F1 F2 F3 F4 F5; do files="$files voice_styles/$v.json"; done
for f in $files; do
  t="voices/supertonic-3/$f"
  [ -s "$t" ] || { curl -fsSL --create-dirs -o "$t.part" "$base/$f" && mv "$t.part" "$t"; }
done
# Speech recognisers for `shorts.py takes`. Whisper needs its own environment (different dependencies).
[ -d .venv-asr ] || .venv/bin/python -m venv .venv-asr
.venv-asr/bin/pip install -q -r requirements-asr.txt
fetch() {  # fetch FOLDER URL FILE...
  local folder=$1 url=$2 f; shift 2
  for f in "$@"; do
    [ -s "$folder/$f" ] || { curl -fsSL --create-dirs -o "$folder/$f.part" "$url/$f" && mv "$folder/$f.part" "$folder/$f"; }
  done
}
fetch models/indicconformer-hi https://huggingface.co/OpenVoiceOS-Model-Exports/ai4bharat-indicconformer-hi-onnx/resolve/main \
  config.json vocab.txt model.int8.onnx
fetch models/whisper-large-v3 https://huggingface.co/Systran/faster-whisper-large-v3/resolve/main \
  config.json preprocessor_config.json tokenizer.json vocabulary.json model.bin
# Finds when each word is spoken, for the captions.
fetch models/aligner https://huggingface.co/SajayR/omniasr-ctc-300m-forced-aligner/resolve/main vocab.json LICENSE onnx/model_quantized.onnx
# Background music: instruments and their player. Without them the built-in chords are used.
fetch models/soundfont https://raw.githubusercontent.com/mrbumpy409/GeneralUser-GS/main GeneralUser-GS.sf2
.venv/bin/python -c "import tinysoundfont" 2>/dev/null || .venv/bin/pip install -q --no-deps "tinysoundfont==0.3.7" \
  || echo "note: tinysoundfont could not be built (it needs a C++ compiler); using the built-in music"
echo "Ready."
