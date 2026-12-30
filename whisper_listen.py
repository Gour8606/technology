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
                     compute_type="int8", cpu_threads=4)  # one file at a time, to keep the computer usable
suppress = [-1]
if language == "hi":  # write numbers and English words as they sound, like the script's `say`
    tokenizer = model.hf_tokenizer
    suppress += [i for i in range(tokenizer.token_to_id("<|endoftext|>"))
                 if re.search(r"[0-9०-९%A-Za-z]", tokenizer.decode([i]))]


def spoken(text):
    """English: write 0-999, % and ° as they sound, like the script's `say`."""
    ones = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
            "seventeen eighteen nineteen").split()
    tens = "twenty thirty forty fifty sixty seventy eighty ninety".split()

    def word(match):
        n = int(match[0])
        if n < 20:
            return ones[n]
        if n < 100:
            return tens[n // 10 - 2] + (f"-{ones[n % 10]}" if n % 10 else "")
        if n == 100:
            return "hundred"
        if n < 1000:
            rest = word(re.match(r"\d+", str(n % 100))) if n % 100 else ""
            return ("a" if n < 200 else ones[n // 100]) + " hundred" + (f" and {rest}" if rest else "")
        return match[0]
    text = text.replace("%", " percent").replace("°C", " degrees Celsius")
    return re.sub(r"(?<![\d.,])\d+(?![\d]|[.,]\d)", word, text)


def listen(file):
    # No prompt and no earlier text: hints from the script would hide the voice's mistakes.
    with wave.open(file) as f:
        audio = np.frombuffer(f.readframes(f.getnframes()), "<i2").astype(np.float32) / 32768
    segments, _ = model.transcribe(audio, language=language, beam_size=5, temperature=0.0,
                                   condition_on_previous_text=False, suppress_tokens=suppress)
    text = " ".join(s.text.strip() for s in segments)
    return spoken(text) if language == "en" else text


with ThreadPoolExecutor(1) as pool:
    print(json.dumps(list(pool.map(listen, files)), ensure_ascii=False))
