# Hindi tech shorts

Faceless vertical explainers (1080x1920, under 60 s). Everything runs free and locally: Supertonic voice, Pillow and SVG frames, ffmpeg.

## Workflow
1. Claude drafts `scripts/<slug>.yaml` with `status: draft`, following `scripts/battery-experiment-hindi.yaml`.
2. `.venv/bin/python shorts.py check scripts/<slug>.yaml`, then `takes`, `preview` (writes `out/<slug>-preview.webm`) and `qa`. Fix what `qa` reports before showing the user.
3. The user reviews it. Only the user approves: never set `status: approved` unless they say so.
4. `.venv/bin/python shorts.py render scripts/<slug>.yaml` writes `out/<slug>.webm`. The user uploads it.

WebM (VP9/Opus) is the default at the user's request; pass `--format mp4` for MP4.

On a new machine, run `./setup.sh` first.

Run heavy steps (`takes`, `preview`, `qa`, `render`) one after another, never at the same time, and keep `WORKERS = 1` in shorts.py: the user asked for this after eight parallel workers filled the memory and froze the computer.

## Writing scripts
- Aim for 25-40 s: hook in the first line, one idea, a question at the end.
- Each line has `say` (what the voice reads) and `show` (the caption in Hindi script).
- `say` must be all Devanagari, with English words and numbers spelled as they sound: "स्मार्टफ़ोन", "अस्सी परसेंट". `show` must match it word for word, but uses digits ("80%") and keeps menu and brand names in English.
- The language is Hindi, chosen by the user over Hinglish and English. Use natural spoken Hindi with common tech words (फ़ोन, बैटरी, चार्जिंग).
- Keep the pace unhurried: with `supertonic-M1` use `pace: 5.4` (syllables per second while talking; the user found 5.0 slightly slow and 5.9 rushed) and `pause: 1.0` (the user found 1.05 rushed).
- Pronunciation: before a preview, run `.venv/bin/python shorts.py takes scripts/<slug>.yaml` (`--scene N` for one scene, `--takes N` for more). Two speech recognisers (IndicConformer, then Whisper) rank the takes and the top two are saved in `out/takes/` to listen to. Set `take:` on the scene to the best one, reword phrases that both mishear, and add general respellings to `SAY_AS` in shorts.py.
- Pace target, measured from 63 real Hindi speakers (FLEURS): 4.2-5.3 syllables/s while talking, pauses around 0.33 s. `pace:` sets it for every scene. Check the words again after changing it: forcing a long passage slow can make the voice skip or repeat words.
- Rhythm: write as people talk, with commas and questions. Each scene is read as one passage and pauses follow the punctuation; `beat:` on a line holds a pause after it. The user can also supply their own voice with `recordings: <folder>` (one 16-bit WAV per scene in `recordings/<folder>/`).
- Check facts before drafting, and tell the user about any claim you could not verify. List every claim under `facts:` with `claim`, `source` (web address), `checked` (date) and `estimate: true` where it applies; `qa` compares the numbers in the captions with it.
- Never tell an estimate or a table value as if we tested it ("this battery lost 20%"). Say "अनुमान" and the condition (stored, temperature, charge) aloud, not only in small text. See `reports/Hindi Shorts quality review.md`.
- One picture, one meaning: a battery's fill shows charge only; show lost capacity another way. Never draw a smaller number bigger than a larger one, and don't let a count-up show a wrong number beside the caption.
- Text to read is at least 36 px, instructions at least 46 px. Show one phone's real settings controls at a time and leave about 5 s before asking for a screenshot.
- Vary the story shape between videos, not only the drawings. Leave #Shorts out of titles.
- Visuals: `title` (text), `stat` (value, label), `list` (items), `battery` (from, to, label), `settings` (brand, path, option: a phone menu; verify paths on official support pages), `scene` (file, text: an original animated drawing).
- Build each video from about 8 full-screen `scene` drawings (one per 4-6 s), new for every video so uploads don't look templated. Save them as `assets/scenes/<name>.svg` with viewBox 0 0 1080 1920 and animate them with the attributes described in `render_scene`, so something changes every 2-3 s. Vary the movement (`data-ease`, `data-draw`, `data-squash`, `data-land`, `data-blink`, `data-stagger`) and use `data-icon` for small symbols. `scripts/battery-experiment-hindi.yaml` is the quality bar.
- Layout: captions sit at y=1270, so keep art above 1180. Keep key numbers left of x=950 (YouTube's buttons) and nothing important below 1480.
- Open with the most surprising verified number, not a definition. Show its source on screen, and say when it is an estimate.
- Scenes must flow into each other, not look stitched (the user asked for this). Plan the story so one object carries over, and set `enter:` on the scene: `{type: iris, at: [x, y]}` opens around the shared object, `{type: grow, at: [x, y, w, h]}` flies into a rectangle such as a phone screen, `{type: pan}` slides across, and the default is a dissolve (best when both drawings share a layout). In the new drawing, start the shared object where the old one left it with `data-move`, `data-size` and `data-turn`. Link the narration too ("तो क्या करें?", "और...").
- Look at the contact sheet `qa` makes (`out/<slug>-sheet.png`) before showing the user a preview.
- Sound: `data-sfx="KIND,WHEN"` plays thud, chime, pop or tick. Do not use whooshes: the user disliked the transition sounds. Music is generated from the title (so each video differs) and dips under the voice; `music: false` turns it off. `caption_font: Baloo 2` is a rounder alternative to Poppins.

## English versions
Set `language: en` in `scripts/<slug>-english.yaml` and make its own drawings with English text. Write it as natural spoken English, not a translation. The user wants the best version of each language, not a translation or a comparison: share only the checked facts, and give each its own hook, story order, examples, closing question and drawings that fit it. Use `pace: 4.4` and `pause: 1.12` (the user found 4.9 with 1.0 too fast), and move the timed movements to the English words. Quote a title that contains a colon.

## Voices
Default is `supertonic-M1` (set `voice:` in a script to change it; M1-M5 and F1-F5 are installed). Its OpenRAIL licence allows monetised videos but requires saying the content is machine-generated, so every upload description must include: "इस वीडियो की आवाज़ AI से बनाई गई है।"

`hi_IN-rohan-medium` (Piper) is the older, flatter voice; its dataset licence (IIT Madras) is royalty-free. Do not use Piper's `pratham` or `priyamvada`: they are CC BY-NC-SA (non-commercial).
