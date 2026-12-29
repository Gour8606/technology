"""Recorded sound effects, background music played on sampled instruments, and ducking under the voice."""
import hashlib
from functools import lru_cache

import numpy as np

import shorts

SOUNDS = shorts.ROOT / "assets/sounds"  # CC0, by Kenney
SOUNDFONT = shorts.ROOT / "models/soundfont/GeneralUser-GS.sf2"  # licence allows commercial music
LEVELS = {"pop": 0.16, "tick": 0.07, "thud": 0.42, "chime": 0.16}
MUSIC_DB, DUCK_DB = -14, -8  # music against the voice's level, and how much further it drops while someone speaks

# (lead, pad, beats per minute); programs are General MIDI numbers
STYLES = [(12, 89, 92), (4, 89, 84), (11, 88, 88), (108, 89, 96), (24, 91, 86), (8, 88, 90)]
PROGRESSIONS = [(0, 5, 9, 7), (9, 5, 0, 7), (0, 9, 5, 7), (5, 7, 9, 0), (2, 7, 0, 9)]
PATTERNS = [(0, 1, 2, 3, 2, 1, 2, 1), (0, 2, 1, 2, 3, 2, 1, 2), (0, None, 1, 2, None, 3, 2, None), (3, 2, 1, 0, None, 1, 2, None)]


@lru_cache(None)
def effect(kind, rate):
    """A recorded effect, or None if there isn't one (the caller then makes its own)."""
    path = SOUNDS / f"{kind}.ogg"
    if not path.exists():
        return None
    import soundfile
    audio, source = soundfile.read(path, dtype="float32", always_2d=True)
    audio = shorts.filtered(audio.mean(axis=1), source, "anull", rate)[0]
    return audio / np.abs(audio).max() * LEVELS[kind]


def music(seconds, rate, seed):
    """Quiet looping chords and a plucked pattern. The seed (the title) picks key, chords and instruments,
    so each video sounds different but always renders the same. None if the instruments aren't installed."""
    try:
        import tinysoundfont
    except ImportError:
        return None
    if not SOUNDFONT.exists():
        return None
    pick = np.random.default_rng(int(hashlib.sha256(seed.encode()).hexdigest()[:8], 16))
    lead, pad, bpm = STYLES[pick.integers(len(STYLES))]
    chords, pattern = PROGRESSIONS[pick.integers(len(PROGRESSIONS))], PATTERNS[pick.integers(len(PATTERNS))]
    key = 55 + int(pick.integers(-3, 4))
    synth = tinysoundfont.Synth(samplerate=rate, gain=-6)
    font = synth.sfload(str(SOUNDFONT))
    for channel, program in enumerate((lead, pad, 32)):
        synth.program_select(channel, font, 0, program)
    step = 30 / bpm  # an eighth note
    events = []
    for bar in range(int(seconds / (8 * step)) + 1):
        root = chords[bar % 4]
        minor = root in (2, 4, 9)
        notes = [key + (root + x) % 12 for x in (0, 3 if minor else 4, 7)]
        start = bar * 8 * step
        for note in notes:
            events += [(start, 1, note, 46), (start + 7.8 * step, 1, note, 0)]
        for beat, length in ((0, 3.5), (4, 3.5)):
            events += [(start + beat * step, 2, key - 24 + root % 12, 60), (start + (beat + length) * step, 2, key - 24 + root % 12, 0)]
        voicing = sorted(n + 12 for n in notes) + [min(notes) + 24]
        for k, which in enumerate(pattern):
            if which is not None:
                at = start + k * step
                events += [(at, 0, voicing[which], 72 if k % 4 == 0 else 54), (at + 0.9 * step, 0, voicing[which], 0)]
    events.sort(key=lambda e: (e[0], e[3]))
    out, done, total = [], 0, int(seconds * rate)
    for at, channel, note, velocity in [*events, (seconds, 0, 0, None)]:
        until = min(int(at * rate), total)
        if until > done:
            out.append(np.frombuffer(bytes(synth.generate(until - done)), np.float32).reshape(-1, 2).mean(axis=1))
            done = until
        if velocity:
            synth.noteon(channel, note, velocity)
        elif velocity == 0:
            synth.noteoff(channel, note)
    audio = np.concatenate(out)
    fade = np.minimum(1, np.arange(total) / (0.4 * rate)) * np.minimum(1, np.arange(total)[::-1] / (0.8 * rate))
    return audio * fade


def rms(audio):
    return float(np.sqrt(np.mean(audio ** 2))) or 1e-9


def under_voice(track, voice, rate):
    """Set the music's level against the voice, and duck it while the voice speaks."""
    hop = int(0.01 * rate)
    level = np.array([rms(voice[i:i + hop]) for i in range(0, len(voice), hop)])
    speaking = level > level.max() * 0.05
    talk = rms(np.concatenate([voice[i * hop:(i + 1) * hop] for i in np.flatnonzero(speaking)]))
    gain, now = np.zeros(len(level)), 0.0
    for i in range(len(level)):
        target = 1.0 if speaking[max(0, i - 25):i + 6].any() else 0.0  # start just before a word, hold over short gaps
        now += (target - now) * (0.18 if target > now else 0.04)
        gain[i] = 10 ** (DUCK_DB * now / 20)
    curve = np.interp(np.arange(len(voice)), np.arange(len(gain)) * hop, gain)
    return track[:len(voice)] / rms(track) * talk * 10 ** (MUSIC_DB / 20) * curve
