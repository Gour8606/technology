# Audio in short vertical explainers: voice, pace, loudness, music, effects (checked 29 December 2026)

Extends `../Free tools for Hindi shorts/tts_and_voice.md` and `assets_music_sound.md`. Nobody listened to the audio for this review.

Evidence tags: **[study]** peer-reviewed or conference research; **[official]** platform or standards body; **[measured]** measured on our files; **[opinion]** vendor, blog or trade advice; **(abstract)** only the abstract was read; **(search extract)** only text shown by a search tool was seen, so re-check before quoting.

## Verdict: is our audio right?

### Takeaway
Mostly yes: pace, instrumental-only quiet music and few effects are consistent with the evidence. Two things stand out: the files are mono but measured as one channel, so on two speakers they are equivalent to about -11 LUFS rather than -14; and the English voice's accent is the choice with the clearest contrary evidence for Indian listeners.

### Cited Findings
| Element | Now | Verdict | Strength of evidence |
|---|---|---|---|
| Hindi pace | 5.4 syll/s, ~145 wpm | Keep | No Hindi study found; user's ear decides |
| English pace | 4.4 syll/s, ~145 wpm | Keep | General studies suggest it is comfortably followable |
| Voice, Hindi | Supertonic M1 | Acceptable; test liveliness | Large Indian study: expressiveness matters most |
| Voice, English | Same M1 | Test an Indian accent | One small, old, direct study |
| Synthetic vs human | Synthetic | Not proven harmful; own voice worth a trial | Mixed |
| Loudness | -14 as mono | Fix measurement and export stereo | Tool documentation plus our measurement |
| Loudness range | 1.5-1.7 LU | Not a fault in itself | No standard found for short speech clips |
| Music level | ~22 dB below voice | Keep | W3C and a TV ducking study |
| Effects | Few, small | Keep few, tie to events | Limited |

(Sources are in the sections below.)

### Inferences
Concrete changes, ranked by likely value (my judgement):
1. **Trial the channel owner's own voice, or an Indian-accented English voice, on the English version.** Same script, same pace, matched loudness. The project already supports `recordings:`.
2. **Choose Hindi takes and voices for liveliness, after a clarity pass.** Use recognition score as a pass/fail gate, then pick by ear. Compare M1 with M3/M4 and the candidates in the earlier notes, blind.
3. **Export stereo and measure as stereo** (or `dualmono=true`), target -14 LUFS, true peak -1 or lower. This needs about 3 dB less gain, so the limiter works less hard. Low effort; the audible benefit is uncertain.
4. **Check the published videos in "Stats for nerds"** for content loudness before assuming how YouTube treats them. Free, takes minutes.
5. **Vary delivery inside a video**: slightly slower on the key number, a short pause before the reveal, rather than a different global pace.
6. **Leave alone**: global pace, music level, instrumental-only music, no whooshes. Do not add library songs in the hope of reach.

Only a human listener can judge: whether M1 sounds robotic, bored or trustworthy; whether its English accent sounds foreign or odd to Indian viewers; Hindi pronunciation and stress; whether compression sounds harsh; whether music and effects feel cheap or tiring; and audibility on a real phone speaker in a noisy room.

### Gaps
- No study tested our exact case (Hindi or Indian viewers, 40 s animated Shorts, retention as the outcome). Two videos are too few to learn this from channel analytics.

## Speech rate: what do studies say?

### Takeaway
Comprehension survives rates well above ours, so ~145 wpm is safe, not risky. Nothing found shows that speeding up a voice causes more engagement, and no usable Hindi-listener figure was found.

### Cited Findings
- **[study, correlational]** edX, 6.9 million sessions: speaking rates ran 48-254 wpm (mean 156). Within a length band, engagement usually rose with rate, up to 2x. For 6-12 minute videos it dipped at 145-165 wpm, where instructors were "the least energetic" — [Guo, Kim & Rubin 2014](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)
- The same authors say rate is "merely a surface feature that correlates with enthusiasm", and advise against forcing people to speak faster — [same paper](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)
- **[study]** (search extract) Meta-analysis of sped-up lectures: 1.4-1.5x cost a small, significant amount of learning (g = -0.212); 1.8-2.0x was g = -0.362, not significant — [SAGE 2021](https://journals.sagepub.com/doi/10.1177/07356331211043535)
- **[study]** (abstract) Four experiments: up to 2.5x did not impair test scores, though the authors advise staying at or below 2x. Visuals help, especially at faster speeds — [Educational Psychology Review 2024](https://link.springer.com/article/10.1007/s10648-024-09917-7)
- **[study]** (search extract) Griffiths (1990, 1992): faster speech lowered comprehension for Japanese learners of English — [review of L2 listening](https://www.culi.chula.ac.th/Images/asset/pasaa_journal/file-77-1039-v58rsp170388.pdf)
- A thesis compares time-compressed Japanese, Chinese, Hindi and English; full text is restricted, so its result is unknown — [Illinois](https://www.ideals.illinois.edu/items/65309)

### Inferences
- The user's bounds (5.0 slow, 5.9 rushed) are the best Hindi evidence available. 5.4 is just above the project's own FLEURS range (4.2-5.3) and is reasonable for an energetic explainer.
- Keep English slower than Hindi: many viewers will be second-language listeners, for whom fast speech costs more.
- The "185-254 wpm" advice in teaching guides is a misuse of correlational data; do not chase it.
- Lecture studies used students and minutes-long videos. They do not predict swipe-away behaviour in a feed.

### Gaps
- No Hindi or Indian-English comprehension threshold in syllables/s or wpm.
- No good evidence on ideal pause length for this format. 0.33 s rests on the project's own FLEURS measurement, not on an engagement study.

## Synthetic or human voice, accent and gender

### Takeaway
Modern synthetic voices roughly match humans on learning, while evidence on engagement conflicts. For Indian listeners to English, a familiar Indian accent has direct support. Speaker gender does not matter reliably.

### Cited Findings
**Indian listeners' preferences**
- **[study]** 1,915 native raters, 10 Indian languages including Hindi, over 120,000 comparisons. Contributions to preference: expressiveness 1.01, intelligibility 0.62, liveliness 0.60, voice quality 0.43, skipped/wrong words 0.17, noise 0.10. The authors note the last two are low partly because most systems already do well there — [AI4Bharat et al. 2026](https://arxiv.org/abs/2604.21481)
- **Corrects the earlier notes' emphasis on CER:** IndicF5, which had the best Hindi CER there, came last of seven here (score 806 against 943-1129 for the commercial services). Supertonic was not tested — [same paper](https://arxiv.org/abs/2604.21481)

**Synthetic versus human**
- **[study, observational]** 21,541 TikTok videos by 3,647 creators: AI voice was associated with 5.4% fewer likes, 5.2% fewer comments and 7.4% fewer shares (preliminary results) — [Luo et al., ICIS 2023](https://aisel.aisnet.org/icis2023/user_behav/user_behav/24)
- **[study]** (abstract) Four studies of short video ads: human voice-over lowered cognitive load and raised purchase intention. The gap **narrowed when subtitles were present** — [Wang et al. 2024](https://ideas.repec.org/a/eee/joreco/v81y2024ics0969698924003011.html)
- **[study]** (abstract) Contrary result: in short language-learning videos, engagement rose significantly only when both voice and avatar were AI — [2025 study](https://link.springer.com/article/10.1007/s10639-025-13654-x)
- **[study]** (search extract) Craig & Schroeder 2017: a modern synthetic voice matched a human on credibility and facilitating learning, but the human was rated more human-like and engaging — [original paper](https://doi.org/10.1016/j.compedu.2017.07.003); I saw the findings only in search extracts, not in the paper
- **[vendor test, weak]** TechSmith, 768 workers in US, UK, Canada and Australia, reports quality mattered more than human versus AI. No group sizes or significance tests given — [TechSmith](https://techsmith.com/blog/ai-voices-avatars-in-training-videos)

**Accent**
- **[study]** 34 blind or low-vision second-language English speakers in Bangalore, 2008. Word identification: real North Indian 95%, real Kannada 93%, Indian TTS 89%, US TTS 89%, real US 83%. In the 21-person comprehension test the order was similar, with 13 points between best and worst (p = 0.012) — [Weber & Bali 2009](https://www.isca-archive.org/interspeech_2009/weber09_interspeech.pdf)
- In that study accent made **no measurable difference between the two TTS voices**, but all except one listener named a real Indian voice as easiest to understand. Asked instead which they "liked best", the first two chose the US voice — [same paper](https://www.isca-archive.org/interspeech_2009/weber09_interspeech.pdf)

**Gender**
- **[study]** 95 students: speaker gender had no effect on learning, interest or cognitive load — [2021 experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8194702/)

### Inferences
- The owner's own recording has plausible advantages: human delivery, Indian accent, distinctiveness, and no Supertonic disclosure duty. A measurable gain is **not proven** and bad microphone sound could cancel it.
- Our on-screen captions probably reduce the synthetic-voice penalty, going by the ad study.
- The accent result is from 2008 voices, a small group and one city. Treat it as a reason to test, not a promised gain.
- Do not switch to a female voice expecting better results.

### Gaps
- No experiment found on Indian versus American accents in videos for Indian audiences, or on Hindi synthetic versus human narration and retention.
- I cannot say what accent M1's English has; a listener must judge.

## Loudness, mono and phone speakers

### Takeaway
YouTube publishes no loudness target, and none was found for Shorts. -14 LUFS is a sensible working figure, but our mono files are measured in a way that understates them by 3 dB for two-speaker playback. That will not make them too quiet.

### Cited Findings
- **[measured]** Bundled ffmpeg, both published files:

| File | As one channel (our method) | As dual mono | Range | True peak |
|---|---|---|---|---|
| English | -14.1 LUFS | **-11.1 LUFS** | 1.5 LU | -1.1 dBFS |
| Hindi | -14.2 LUFS | **-11.1 LUFS** | 1.7 LU | -1.0 dBFS |

- **[tool documentation]** If a mono file is meant for a stereo system, "its EBU R128 measurement will be perceptually incorrect"; the `dualmono` / `dual_mono` options compensate and are off by default — [ffmpeg](https://ffmpeg.org/ffmpeg-filters.html). `/data/Projects/technology/shorts.py` measures with `ebur128=framelog=quiet`, without it.
- Mono on two speakers is about 3 dB louder, and most consumer devices do not compensate — [Auphonic, an audio-tool vendor](https://us.auphonic.com/blog/2020/06/09/loudness-normalization-mono-productions/)
- **[official]** YouTube's upload page gives bitrates of 128 kbps mono and 384 kbps stereo, 48 kHz, AAC-LC or Opus. Its channel recommendation lists stereo forms, not mono, and it gives no loudness figure — [YouTube Help](https://support.google.com/youtube/answer/1722171?hl=en)
- **[official]** "Stable volume" is on by default and evens out loud and quiet parts continuously, though not on all videos. The page does not mention Shorts — [YouTube Help](https://support.google.com/youtube/answer/14106294?hl=en)
- **[expert observation, 2017]** Louder videos are turned down, quieter ones are not raised; the article itself warns behaviour changes — [Production Advice](https://productionadvice.co.uk/stats-for-nerds/). Current blogs repeat -14 for Shorts without measurements, e.g. [DeckReady](https://deckready.club/en/blog/youtube-loudness-standard-en) **[opinion]**.
- **[industry guidance, secondary]** AES TD1008 for audio-only streaming recommends -18 LUFS for speech and -16 for music — [summary](https://productionadvice.co.uk/td1008/). YouTube does not claim to follow it.
- **[official]** EBU's 5 LU limit is a ceiling on the gap between overall and dialogue loudness for films and drama, not a minimum loudness range — [EBU R 128 s4](https://tech.ebu.ch/docs/r/r128s4.pdf)

### Inferences
- Two possible outcomes on YouTube: it treats the file as about -11 and turns it down ~3 dB, or it reads -14 and the Short plays ~3 dB loud on two speakers. Neither loses audibility; the first means extra limiting bought nothing.
- For stereo output, duplicate the voice to both channels and measure the stereo file. Widening only the music is optional; keep it safe when summed to mono, since some phones have one speaker. Use 384 kbps to follow YouTube's stereo figure.
- 1.5-1.7 LU is expected for 40 s of compressed continuous speech. LRA describes slow level changes, not expressive intonation, so it cannot show that a voice is flat. If a listener finds it harsh or tiring, ease the 3:1 compression; do not chase a LRA number.
- Small speakers reproduce little bass: thuds and low music notes may vanish. Put audible content in the mid-range and test on a cheap phone.

### Gaps
- No official or measured source on Shorts normalisation in the mobile app, or on how YouTube measures mono uploads.
- No study linking a Short's loudness or mono/stereo to retention.

## Background music

### Takeaway
Music is optional for understanding. Research on learning conflicts, but quiet, instrumental and well below speech is the low-risk form, and ours already is. No official statement found says library music improves reach.

### Cited Findings
**Does it help?**
- **[study]** (abstract) For: 47 studies, 71 effects, small positive average (d = 0.314) — [2023 meta-analysis](https://journals.sagepub.com/doi/full/10.1177/03057356231153070)
- **[study]** (abstract) Against: 95 articles, "a general detrimental effect" on memory and language tasks, lyrics tending to be worse, and usually no effect at all — [2022 review](https://journals.sagepub.com/doi/10.1177/20592043221134392)
- **[study]** (search extract) Fast **and** loud music was the combination most likely to disrupt reading comprehension — [Thompson et al. 2012](https://sites.utm.utoronto.ca/sites/sites.utm.utoronto.ca.glenn_website/files/download/ThompsonEtAl2012.pdf)

**What level?**
- **[official]** W3C: background at least 20 dB below speech, apart from sounds of one or two seconds. This is level AAA and written for audio-only content — [WCAG 1.4.7](https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html)
- **[study]** TV ducking, 22 listeners: at least 10 LU below commentary for music and 15 LU for ambience. Non-experts wanted about 4 LU more separation than experts — [Torcoli et al. 2019](https://cris.fau.de/publications/234640600)
- **[study]** (search extract) A related study including older non-experts suggested a minimum near 20 LU — [Salford](https://salford-repository.worktribe.com/output/1360952)

**Reach**
- **[official]** YouTube's Shorts tips suggest the audio library to "inspire" and "set the tone"; they make no reach promise — [YouTube Help](https://support.google.com/youtube/answer/12948448?hl=en)
- **[official]** YouTube says its system "has no opinion about what type of video you make" — [YouTube Help](https://support.google.com/youtube/answer/11914225?hl=en)
- **[opinion]** Marketing blogs say popular sounds help discovery or views, without evidence I could trace to YouTube — [Hootsuite](https://blog.hootsuite.com/youtube-shorts-algorithm/), [SocialPilot](https://www.socialpilot.co/?p=718530)

### Inferences
- About 22 dB meets W3C's figure and exceeds the TV recommendation. Raising music to "add energy" trades away clarity; do not go above roughly -20 dB under speech.
- 22 dB below may be nearly inaudible on a phone, so music mostly matters in gaps. An A/B without music is reasonable; dropping it would not contradict the evidence.
- A library track is a creative choice, with the revenue and claim rules in the earlier notes.

### Gaps
- No study of quiet instrumental music under Hindi narration, or of music and Shorts retention.
- Absence of a found YouTube statement on sounds is not proof that sounds have no influence.

## Sound effects

### Takeaway
Evidence is thin. Classic work warns that decorative sound reduces learning; none was found on short, synchronised pops and ticks in Shorts.

### Cited Findings
- **[study]** (search extract) Moreno & Mayer 2000 tested narrated animations with added music and environmental sounds. Groups given added sounds did worse, which the authors explain as overloaded auditory working memory — [paper](https://tecfa.unige.ch/tecfa/teaching/methodo/Moreno_Mayer00.pdf)
- **[study]** (search extract) Visual or verbal cues that highlight structure help learning: 26 of 28 tests positive, median effect 0.70 in Mayer's summary. This was not a test of sound cues — [Mayer summary](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- **[official]** W3C tolerates occasional background sounds of one or two seconds — [WCAG 1.4.7](https://www.w3.org/WAI/WCAG22/Understanding/low-or-no-background-audio.html)

### Inferences
- Keep an effect only when it marks a visible event that matters, such as the key number landing. Place it in a gap between words.
- Avoiding whooshes is consistent with the evidence as well as the user's taste.

### Gaps
- The number and loudness of effects that viewers find pleasant can only be judged by listening.

## Best free, local, commercially usable voices for this CPU

### Takeaway
Nothing found is shown to beat Supertonic 3 in Hindi. For Indian-accented English there are now small CPU models worth a listening test, all with caveats. The Hindi shortlist in the earlier notes stands: Indic Tiny (male), Kitten 2 Mini, Pokka.

### Cited Findings
| Model | Licence | Relevance | Caveats |
|---|---|---|---|
| [Vachik Bhava Indic 82M](https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M) | CC-BY-SA-4.0, several credits | Three male and three female Indian-English voices; author's WER 3.3-4.7%; ~3x real time on 8 ARM threads | 24 kHz; no emotion control; its Hindi voices are stock Kokoro; share-alike effect on audio not settled |
| [SVARANVA-1](https://github.com/Abhitodan/svaranva-tts) | Apache-2.0, commercial use allowed | Indian male (Arjun) and female (Kavya); 2.59 MB | English only; origin of Indian voices not stated; Python 3.10-3.12; self-measured scores |
| [Vachik Spanda 5M](https://huggingface.co/viswamaicoe/vachik-spanda-english-5M) | Apache-2.0 | Tested on Indian-English sentences | **Not shown to have an Indian accent**: built from a Kokoro English voice; 16 kHz. Skip |

- The strongest systems in the Indian preference study were commercial services, not free local models — [AI4Bharat et al. 2026](https://arxiv.org/abs/2604.21481)

### Inferences
- Order for English trials: owner's recording, Bhava `en_te_m` or `en_omega_m`, SVARANVA Arjun, then M1 as the control. File sizes suggest all fit in 15 GB RAM, but none was run here.
- Prefer SVARANVA over Bhava if share-alike wording worries the user; prefer Bhava if stated data origins matter more.
- Run one at a time, at matched loudness and pace, with at least 5-10 Indian listeners who do not know which is which. That finds clear winners only: the preference study needed 100-200 raters for stable rankings.

### Gaps
- No independent listening test covers Supertonic 3, Bhava or SVARANVA.
- Speed on this machine and rights in the underlying recordings were not verified.
- The live Hindi arena rankings were not re-checked; see the earlier notes for the Maya 2 figure.
