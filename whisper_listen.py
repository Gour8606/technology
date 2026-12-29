"""Transcribe 16 kHz mono WAV files with Whisper, for takes.py. Runs in .venv-asr:  whisper_listen.py LANGUAGE a.wav b.wav ...
Prints a JSON list of texts."""
import json
import re
import sys
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

language, files = sys.argv[1], sys.argv[2:]
model = WhisperModel(str(Path(__file__).resolve().parent / "models/whisper-large-v3"), device="cpu",
                     compute_type="int8", cpu_threads=4, num_workers=2)  # the fastest setup measured
suppress = [-1]
if language == "hi":  # write numbers and English words as they sound, like the script's `say`
    tokenizer = model.hf_tokenizer
    suppress += [i for i in range(tokenizer.token_to_id("<|endoftext|>"))
                 if re.search(r"[0-9०-९%A-Za-z]", tokenizer.decode([i]))]


def listen(file):
    # No prompt and no earlier text: hints from the script would hide the voice's mistakes.
    with wave.open(file) as f:
        audio = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    segments, _ = model.transcribe(audio, language=language, beam_size=5, temperature=0.0,
                                   condition_on_previous_text=False, suppress_tokens=suppress)
    return " ".join(s.text.strip() for s in segments)


with ThreadPoolExecutor(2) as pool:
    print(json.dumps(list(pool.map(listen, files)), ensure_ascii=False))
