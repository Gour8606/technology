"""Find when each word is spoken, for the captions (omniASR CTC aligner, Apache-2.0)."""
import difflib
import json
import unicodedata
from functools import lru_cache

import numpy as np

import shorts

FOLDER = shorts.ROOT / "models/aligner"
FRAME = 0.02  # seconds per model frame
LATE = 0.025  # word starts came out this much late on average when tested on Hindi words


def available():
    return (FOLDER / "onnx/model_quantized.onnx").exists()


@lru_cache(None)
def model():
    import onnxruntime
    options = onnxruntime.SessionOptions()
    options.intra_op_num_threads = 8
    vocabulary = json.loads((FOLDER / "vocab.json").read_text(encoding="utf-8"))
    return onnxruntime.InferenceSession(str(FOLDER / "onnx/model_quantized.onnx"), options), vocabulary


def spoken_times(audio, rate, words):
    """Return [(start, end)] in seconds for each spoken word, or None if the text can't be aligned."""
    session, vocabulary = model()
    tokens, owner = [], []
    for n, word in enumerate(words):
        letters = [vocabulary[c] for c in unicodedata.normalize("NFC", word.lower()) if c.isalnum() or unicodedata.category(c)[0] == "M"
                   if c in vocabulary]
        if not letters:
            return None
        if tokens:
            tokens.append(vocabulary["|"])
            owner.append(-1)
        tokens += letters
        owner += [n] * len(letters)
    pad = 0.3
    sound = shorts.filtered(np.pad(audio, int(pad * rate)), rate, "anull", 16000)[0]
    logits = session.run(None, {"input_values": sound[None].astype(np.float32)})[0][0]
    peak = logits.max(axis=1, keepdims=True)
    score = logits - peak - np.log(np.exp(logits - peak).sum(axis=1, keepdims=True))
    # Viterbi over: blank, token, blank, token, ... blank
    states = np.zeros(2 * len(tokens) + 1, int)
    states[1::2] = tokens
    frames, count = len(score), len(states)
    if frames < len(tokens):
        return None
    skippable = np.zeros(count, bool)  # may jump over the blank between two different tokens
    skippable[3::2] = states[3::2] != states[1:-2:2]
    best = np.full(count, -np.inf)
    best[:2] = score[0, states[:2]]
    back = np.zeros((frames, count), np.int8)
    for t in range(1, frames):
        options = np.stack([best, np.r_[-np.inf, best[:-1]], np.where(skippable, np.r_[-np.inf, -np.inf, best[:-2]], -np.inf)])
        back[t] = options.argmax(axis=0)
        best = options.max(axis=0) + score[t, states]
    state = count - 1 if best[-1] >= best[-2] else count - 2
    if not np.isfinite(best[state]):
        return None
    first, last = {}, {}
    for t in range(frames - 1, -1, -1):
        if state % 2 and owner[state // 2] >= 0:
            n = owner[state // 2]
            first[n] = t
            last.setdefault(n, t)
        state -= back[t, state]
    length = len(audio) / rate
    limit = lambda x: float(min(max(x - pad, 0), length))
    return [(limit(first[n] * FRAME - LATE), limit((last[n] + 1) * FRAME)) for n in range(len(words))]


def shown_times(said, shown, times):
    """Give each caption word the time of the spoken words it stands for ("80%" is said as two words)."""
    plain = lambda w: "".join(c for c in w if c.isalnum() or unicodedata.category(c)[0] == "M")
    out = [None] * len(shown)
    for kind, a, b, c, d in difflib.SequenceMatcher(None, [plain(w) for w in said], [plain(w) for w in shown], False).get_opcodes():
        if c == d:
            continue
        if a == b:
            return None  # a caption word with nothing spoken for it
        if b - a == d - c:
            for k in range(b - a):
                out[c + k] = times[a + k]
            continue
        start, end = times[a][0], times[b - 1][1]
        edges = np.cumsum([0] + [len(w) + 2 for w in shown[c:d]], dtype=float)
        edges = start + edges / edges[-1] * (end - start)
        for k in range(d - c):
            out[c + k] = (float(edges[k]), float(edges[k + 1]))
    return out
