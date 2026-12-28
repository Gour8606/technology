#!/usr/bin/env bash
# Create the virtual environment and download the voices (~450 MB).
set -euo pipefail
cd "$(dirname "$0")"
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
mkdir -p voices
base=https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/rohan/medium
for f in hi_IN-rohan-medium.onnx hi_IN-rohan-medium.onnx.json; do
  [ -s "voices/$f" ] || { curl -fL -o "voices/$f.part" "$base/$f" && mv "voices/$f.part" "voices/$f"; }
done
base=https://huggingface.co/Supertone/supertonic-3/resolve/main
files="LICENSE config.json onnx/tts.json onnx/unicode_indexer.json onnx/text_encoder.onnx onnx/duration_predictor.onnx onnx/vector_estimator.onnx onnx/vocoder.onnx"
for v in M1 M2 M3 M4 M5 F1 F2 F3 F4 F5; do files="$files voice_styles/$v.json"; done
for f in $files; do
  t="voices/supertonic-3/$f"
  [ -s "$t" ] || { curl -fL --create-dirs -o "$t.part" "$base/$f" && mv "$t.part" "$t"; }
done
echo "Ready."
