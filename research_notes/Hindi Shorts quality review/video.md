# The video as a whole: facts, story, retention, format, policy and channel strategy (as of 29 December 2026)

Labels: **[official]** = YouTube/Google/Apple/Samsung page; **[study]** = academic; **[measured, informal]** = real test, not peer-reviewed; **[industry]** = vendor data, correlational; **[opinion]**. "Our files" = scripts, upload text and contact sheets read locally. Studio data was not available. Some pages were read as text extracts; numbers quoted from help pages were checked against the page text unless marked "(summary)". This extends `pipelines_captions_qa.md`; ranking signals, view counting, loops, safe zones and API uploads are covered there.

**Verdict.** Production, format and disclosure are sound. Three things are not: (1) the opening tells a table of storage estimates as if two real batteries had been tested; (2) publishing each video twice, in two languages, on one channel is the weakest option for this format; (3) Shorts ad income is about to get much harder to reach (1 February 2027), so ad revenue should not drive decisions. 710 early views says almost nothing yet.

### Changes ranked by likely value (judgement, based on the evidence below)
1. **Stop implying an experiment that nobody ran.** Say "stored for a year" and "estimate" in the voice, and never use "this battery lost..." for a table value. Applies to every future script.
2. **Make this channel Hindi only.** No more separate English copies on it. Try English as an extra audio track on the same Short, if Advanced features are available.
3. **Use Studio's "Stayed to watch" and average % viewed to decide the next hook**, not views.
4. **Vary the story shape, not only the drawings**, across the next 5-10 videos.
5. **Prefer facts tested on phones, and say how big the benefit is.** The measured gain from staying in 30-80% was about 2.5-4 points after 500 cycles.
6. **Cover the phones Indians own** (vivo, OPPO, realme, Xiaomi) with checked paths; three brand paths on screen omit the brands our own last scene names.
7. **Fix the pinned comment/description for the two live videos** (see suggested text). Do not delete and re-upload.
8. Small: Samsung path needs "then choose 80%"; upload stereo and a higher-bitrate master; answer "paid promotion" as No if nobody paid.

## 1. Fact check: are 4%, 20% and 35% right, and is the video misleading?

### Takeaway
The numbers match the cited table, but the table is an unsourced general estimate for **stored** batteries. Measured studies at 25°C mostly find far smaller losses at 100% (about 6-7% over roughly 16 months in two studies). The video tells it as an actual experiment and then moves to daily phone use, which overstates the case. The direction of the advice (heat and long periods at full charge are bad) is right.

### Cited Findings
**The source**
- Battery University Table 3, "**Estimated** recoverable capacity when storing Li-ion for one year": 25°C gives 96% at 40% charge and 80% at 100%; 40°C gives 85% and 65%. Note: "Not all Li-ion systems behave the same." No study is cited for the table — [BU-808](https://batteryuniversity.com/article/bu-808-how-to-prolong-lithium-based-batteries). So 4 / 20 / 35 are copied correctly. The video leaves out that a 40%-charged battery also loses 15% at 40°C.

**Measured storage studies (none uses a phone cell)**

| Study | Cell | 25°C result | What it says about charge level |
|---|---|---|---|
| [Batteries 2026, 12(11) 496](https://www.mdpi.com/2313-0105/12/11/496) | Sony VTC6 18650, two cells per level | Kept 93.3% at 100%, 92.1% at 75%, 93.9% at 50%, after up to 470 days | **75% was worse than 100%**; not a steady rise |
| [LGM50 study, J. Electrochem. Soc.](https://iopscience.iop.org/article/10.1149/1945-7111/adfe98) | NMC811 / graphite-SiOx 21700, 224 cells, up to 70 weeks | About 3% loss at low charge, 6-7% at higher charge | **100% lost less than 80%** |
| [Keil et al. 2016](https://iopscience.iop.org/article/10.1149/2.0411609jes) | NCA, NMC, LFP 18650, 16 charge levels, 9-10 months | Values are in charts, not extracted | Loss comes in plateaus with a step near 60% (NCA, NMC); hotter is always worse |
| [Keil conference abstract](https://ecs.confex.com/ecs/imlb2016/webprogram/Paper76672.html) | NCA | — | High fade from 65% to 95%; to escape it, store below 55-70% |
| [KIT 2021](https://publikationen.bibliothek.kit.edu/1000133836/117458694) | Graphite/NCA pouch, 40-60°C | Not tested at 25°C | "A large impact" at 100%, small below 80%; strong temperature effect |

- The studies therefore **disagree on whether 80% beats 100% in storage**: KIT supports it; the LGM50 and VTC6 studies do not.

**Measured on phones in use**
- HTX Studio cycled iPhone 12 and iQOO 7 phones for 500 cycles [measured, informal]. Fast-charged phones lost 12.3% (iPhone) and 8.5% (Android); phones kept at 30-80% lost 8.3% and 6.0%. It called the benefit limited — [Gigazine](https://gigazine.net/gsc_news/en/20251112-testing-fast-charging-smartphone-batteries). Only about three phones per group, and [Notebookcheck](https://www.notebookcheck.net/Long-term-battery-test-Does-fast-charging-actually-harm-smartphone-battery-life.1158534.0.html) misreports the 4 and 2.5 point gaps as capacity *increases* (summary).
- One MacRumors writer used an 80% limit for a year: 94% (iPhone 15 Pro Max), 94% (16 Pro Max), 97% (17 Pro Max). No control phone; the writer felt the 80% limit was mostly not worth it — [MacRumors, Oct 2026](https://www.macrumors.com/2026/10/06/iphone-17-pro-charge-limit/) (summary).

**Heat, case, pillow, overcharge**
- Apple: ambient temperatures above 35°C "can permanently damage battery capacity"; if the device gets hot while charging, "take it out of its case first"; store long-term half-charged — [Apple](https://www.apple.com/batteries/maximizing-performance/). This supports the heat and case tips better than the 35% figure does.
- Apple says to keep the phone and charger well ventilated while charging — [Apple safety](https://support.apple.com/guide/iphone/important-safety-information-iph301fc905/ios).
- "Won't overcharge" is **right for a working phone and charger**: Li-ion "cannot absorb overcharge. When fully charged, the charge current must be cut off" — [BU-409](https://batteryuniversity.com/article/bu-409-charging-lithium-ion). Apple still warns that damaged cables or chargers can cause fire ([same safety page](https://support.apple.com/guide/iphone/important-safety-information-iph301fc905/ios)).
- "Can sit at 100% for hours" is a fair "can", but phones now avoid it by default: iPhone's Optimised Battery Charging is on by default and delays charging past 80% ([Apple](https://support.apple.com/en-in/108055)); Pixel's Adaptive Charging aims to reach 100% one hour before unplugging ([Google](https://support.google.com/pixelphone/answer/6090612?hl=en)).

**Menu paths, December 2026**

| Phone | Our path | Status |
|---|---|---|
| Samsung | Battery › Battery protection › Maximum | **Correct, incomplete.** From One UI 7.0, Maximum offers 80/85/90/95%, so the viewer must also pick 80% — [Samsung India](https://www.samsung.com/in/support/galaxy-battery/battery-protection-tips/). Older phones may only offer 85% (search summary of Samsung pages) |
| Pixel 6a+ | Battery › Battery health › Charging optimization › Limit to 80% | **Correct.** It still charges fully every 10th cycle — [Google](https://support.google.com/pixelphone/answer/6090612?hl=en) |
| iPhone 15+ | Battery › Charging › Charge Limit | **Correct**; 80-100% in 5-point steps, with occasional full charges — [Apple India](https://support.apple.com/en-in/108055) |

### Inferences
- **Misleading in emphasis, not in arithmetic.** "This battery lost 20% in just one year! Its identical twin? Only 4%!" reads as a test result. The word "stored" appears only in tiny source text (font size 27 of a 1920-high frame) and at the end of the description; the voice says "stayed at" / "रखी थी". The next scenes apply it to overnight charging, which is hours at 100%, not a year.
- The channel's own rule already requires saying when a number is an estimate. Put it in the voice.
- Safer Hindi hook, same surprise: "एक साल रखी रहे, तो फ़ुल चार्ज बैटरी करीब बीस परसेंट क्षमता खो सकती है। चालीस परसेंट वाली? करीब चार।" Bridge: "फ़ोन में असर इससे कम होता है, लेकिन दिशा वही है।"
- Suggested pinned comment for both videos: "ये आँकड़े 1 साल स्टोर की गई बैटरी के अनुमान हैं, किसी एक टेस्ट के नहीं। रोज़ इस्तेमाल में फ़र्क कम होता है: एक टेस्ट में 500 साइकिल बाद 30-80% रखने से करीब 2.5-4 पॉइंट बचे।" English: "These are estimates for batteries stored for a year, not one experiment. In daily use the gap is smaller: in one phone test, staying at 30-80% saved about 2.5-4 points after 500 cycles." Source to add: Gigazine/HTX.
- A stronger future video is the phone test itself: "500 charges later: 12% lost or 8%?"

### Gaps
- No study found of a phone-type (lithium cobalt oxide, high-voltage) cell stored for 12 months at 25°C and 100%. Phone cells could do worse than the cells above, so 20% is **unverified, not disproved**.
- vivo, OPPO, realme and Xiaomi paths were not confirmed on official India pages. Third-party guides say realme and Xiaomi have an 80% option under Battery; do not publish these until checked.
- The Samsung steps were not tested on a phone.

## 2. Hook, length, retention, loops and frequency; what do 710 views mean?

### Takeaway
Official guidance is thin: YouTube ranks on whether people choose to watch, how long they stay and whether they enjoyed it, and names no ideal length. 710 views in a few hours is ordinary, neither a hit nor a warning.

### Cited Findings
**Official**
- YouTube asks: do viewers "choose to watch it, ignore it, or click 'not interested'", do they "stick around", and did they enjoy it (likes, surveys)? No format is favoured and there is "no minimum posting cadence". Good metrics can still get fewer impressions if other Shorts do better — [YouTube](https://support.google.com/youtube/answer/11914225?hl=en&co=YOUTUBE._YTVideoType%3Dshorts).
- YouTube's Shorts product lead (2023): the system may find "a seed audience", after which a video "may get a lot more traffic or it may taper off". Also, paraphrased: posting more does not help reach, length should fit the story, and deleting and reposting risks looking like spam — [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/). Old, but the most direct source; the 60 s limit and view definition it describes have since changed.

**Benchmarks [industry, correlational]**
- vidIQ, 367,243 channels created January-June 2025 with at least ten Shorts in 90 days: median views **after 30 days** were 1,362 for the first Short, 1,275 for the fifth and 1,344 for the tenth. The best of the first ten had a median of 8,832. 56.6% of single Shorts reached 1,000 views and 20.9% reached 10,000. Channels that gave up are excluded, so real averages are probably lower — [vidIQ](https://vidiq.com/research/youtube-first-10-videos-study/).
- 1of10, 916,086 English Shorts: 2-3 minute Shorts were "big successes" 59% more often than the same channels' 21-30 s Shorts. Weak performers are excluded and it does not show cause — [1of10](https://1of10.com/research) (summary).

**Other platform [study]**
- About 90,000 Snapchat videos, 10-60 s: average % watched falls as length rises; the chance of passing 5 seconds is stable across lengths and correlates 0.926 with length-adjusted watch percentage — [SnapUGC](https://arxiv.org/html/2410.00289v1) (summary). Correlational; not YouTube.

### Inferences
- 710 early views against a 30-day median near 1,362 is on track, but the periods differ, so it is not a percentile. Public views also count every start and replay (earlier notes), so the useful question is how many **stayed**.
- About 40 s is a reasonable length. Nothing here supports cutting to 20 s or padding to 2 minutes; test length later.
- Loops raise public views but not engaged views (earlier notes), so do not design around them.
- Structure review from the contact sheets: number first, contrast on frame one, and new information each scene are all consistent with the ranking signals. Weak points: two endings compete ("take a screenshot", then "comment your model"), and the benefit to the viewer (how much battery they save) is never stated.
- Posting pace: whatever keeps quality up. More uploads mainly buy more chances at a breakout, not better typical views.

### Gaps
- No YouTube-published retention curves by length, and no controlled test of Shorts hooks, loops or posting frequency, was found.
- We do not know this channel's "Stayed to watch" or average % viewed; those would settle more than any source here.

## 3. The same video in two languages on one channel

### Takeaway
**Recommendation: keep this channel Hindi only, and offer English as a second audio track on the same Short where possible.** If English matters in its own right, give it its own channel later. YouTube allows all of these; no rule bans a translated copy.

### Cited Findings
- YouTube lists three strategies: one mixed channel, separate channels, or a global channel plus local ones. For one mixed channel it warns that many languages "may be confusing for your audience". Separate channels are "helpful for languages with varied alphabets or search terms" and viewers "may be less likely to get confused or disengaged" — [YouTube](https://support.google.com/youtube/answer/6070467?hl=en). Hindi and English fit that case.
- Multi-language audio works on "a single video or Short". The track defaults to the viewer's preferred language, judged by watch history. It needs Advanced features, and the audio must be "roughly the same length as your video" — [YouTube](https://support.google.com/youtube/answer/13338784?hl=en).
- Advanced features come from channel history, or sooner through ID or video verification — [YouTube](https://support.google.com/youtube/answer/9890437?hl=en).
- Channels "where content feels interchangeable from video to video" cannot monetise — [policy](https://support.google.com/youtube/answer/1311392?hl=en).

### Inferences
- One translated pair is very unlikely to be a policy problem: translation is not named as a violation, and it is our own work. Doubling **every** video makes a channel page where half the items look identical, which moves towards "interchangeable".
- The practical cost is audience mismatch: a Hindi subscriber shown the English copy may swipe, and swipes are a ranking signal. No measurement of this was found.
- The English narration (40.9 s) already fits the Hindi video (39.7 s) closely enough to try as a track. The catch is burnt-in Hindi captions and labels, so new drawings should favour digits, icons and brand names over words.
- Leave the English Short up and treat it as a one-off comparison. Deleting it gains nothing.

### Gaps
- No data found comparing mixed-language and single-language Shorts channels.
- Unknown whether this channel has Advanced features.

## 4. Monetisation thresholds, originality policy and AI disclosure

### Takeaway
The channel looks compliant today. "Yes" on AI use was **not required** for a cartoon with a generic AI voice, but it is harmless and can stay. The bigger news is that the YouTube Partner Program (YPP) entry bar doubles on 1 February 2027.

### Cited Findings
**Thresholds [official]**

| Tier | Until 31 Jan 2027 | From 1 Feb 2027 |
|---|---|---|
| Fan funding, Shopping | 500 subscribers + 3 public uploads in 90 days + 3,000 watch hours (12 months) or 3M qualified Shorts views (90 days) | Unchanged |
| Ad revenue, new applicants | 1,000 subscribers + 4,000 hours or 10M Shorts views (90 days) | 1,000 subscribers + **8,000 hours or 20M Shorts views** |
| Monthly Shorts ad share | Any engaged views once in and accepted | Only while the channel has **10M qualified Shorts views in the last 90 days** |

- Sources: [YPP changes](https://support.google.com/youtube/answer/12843009?hl=en-IN), [YouTube blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/), [500-subscriber tier](https://support.google.com/youtube/answer/13429240?hl=en) (lists India as eligible), [current thresholds](https://support.google.com/youtube/answer/72851?hl=en), [Shorts revenue](https://support.google.com/youtube/answer/12504220?hl=en).
- Watch hours from the Shorts feed do not count towards the watch-hours route ([same page](https://support.google.com/youtube/answer/72851?hl=en)).

**Originality [official]**
- "Generic or repetitive content" includes content that "may feel repetitive to viewers after watching several videos in a row". Not allowed: "templated storylines", and "AI-generated content made with generic or unoriginal templates... without adding the creator's original, authentic insights". Allowed: a series where "each video has a distinct storyline, focus, or concept", and "using AI to edit your video scripts or generate a unique background visual" — [policy](https://support.google.com/youtube/answer/1311392?hl=en).
- The July 2026 rewording split this into three categories and was described as clarification, not a new rule — [Tubefilter](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/) (summary). This is probably the "originality update" the earlier notes could not trace; no separate October 2026 change was found.

**AI disclosure [official]**
- Disclosure is required when AI content "appears realistic". Exempt examples include an AI animation "in a fully animated video" and AI help with scripts. AI-generated **music** does need disclosure. "Disclosing AI content alone won't limit a video's audience or impact its eligibility to earn money." Labels for non-music AI audio or animated content may appear in the expanded description — [YouTube](https://support.google.com/youtube/answer/14328491?hl=en).

### Inferences
- A generic synthetic voice over a cartoon is not named in either list, so this is a reading, not a ruling. Pick one answer and keep it for every video. Our music is played by code from a sampled instrument set (`sound.py`), not made by an AI model, so the music rule does not apply.
- Keep the AI-voice line in the description: the voice licence needs it, whatever the Studio setting says.
- "Paid promotion": answer No if nobody paid or supplied products. Not checked against YouTube's page.
- 20M views in 90 days is about 220,000 a day. A Shorts-only channel should plan for reach and learning first; long-form explainers are the other route to ads, through watch hours.
- Strongest protection: vary story shape, cite sources, and add something of our own (a real test on the user's phone, a comparison, an opinion). Keep scripts, drawings and project files as proof of authorship.

### Gaps
- Whether a reviewer would call this channel templated cannot be known from two videos.

## 5. Upload specification

### Takeaway
What we upload is acceptable and not a likely cause of weak performance. It is below YouTube's recommended settings, and the fix is cheap.

### Cited Findings
- YouTube recommends MP4, H.264, AAC-LC **or Opus**, 48 kHz, stereo, BT.709, the original frame rate, and **8 Mbps** for 1080p at 24-30 fps. Its audio table lists mono at 128 kbps, so mono is accepted. WebM is not mentioned on that page (summary) — [YouTube](https://support.google.com/youtube/answer/1722171?hl=en).
- Shorts are uploaded at up to 1080p — [YouTube](https://support.google.com/youtube/answer/10059070?hl=en).

### Inferences
- The 8 Mbps figure is for H.264. VP9 needs less, and flat cartoon art compresses very well, so 2.5 Mbps is probably fine to the eye. YouTube re-encodes everything, though, so a cleaner master is cheap insurance: lower the VP9 CRF, or upload the existing `--format mp4` output at 8 Mbps or more.
- 30 fps is right for this animation. Mono is fine on a phone speaker; stereo would only help the music.

### Gaps
- The bitrate difference was not tested after upload. Compare one unlisted upload of each version on a phone before changing the default.

## 6. What to measure, and a plan for the next 5-10 videos

### Takeaway
Use "Stayed to watch" for the hook and average % viewed for the body. Compare at fixed ages (day 7 and day 28). With 5-10 videos, only large, repeated differences mean anything.

### Cited Findings
- "Stayed to watch" is the percentage of times viewers "stayed to watch past the initial seconds of a Short". "Engaged views" excludes loops. Average duration and average % viewed cover only those who stayed — [YouTube](https://support.google.com/youtube/answer/12220281?hl=en).
- Retention data takes 1-2 days to process, and typical retention compares your 10 latest videos of similar length — [YouTube](https://support.google.com/youtube/answer/9314415?hl=en).
- Studio's title and thumbnail A/B test does **not** work on Shorts — [YouTube](https://support.google.com/youtube/answer/13861714?hl=en).

### Inferences
**Sample sizes (own calculation, assuming about 70% stay):**

| Times shown in feed | 95% margin on "Stayed to watch" |
|---|---|
| 100 | ±9 points |
| 700 | ±3.4 points |
| 1,500 | ±2.3 points |

To detect a 10-point difference between two videos needs about 330 showings each; a 5-point difference about 1,300 each. This covers chance only: topic, day and audience differ as well, so treat gaps under 10 points as noise.

**Log for each video at day 7 and day 28:** Stayed to watch %, average % viewed, engaged views, retention at the end of scene 1 and at the biggest drop, likes and comments per 1,000 engaged views, subscribers gained, top countries, length, hook type, topic.

**Reading the results**

| Stayed to watch | Average % viewed | Fix |
|---|---|---|
| Low | Any | First second: frame one, first words |
| Good | Low | Body: find the drop, cut or reorder that scene |
| Good | Good, few views | Topic interest or luck; repeat the approach on another topic |

"Low" and "good" mean against our own median. No trustworthy public benchmark was found.

**Plan** (Hindi only, 30-45 s, same voice, similar posting time):
- Videos 1-4: alternate two hooks, A = number first, B = question or common mistake first. Each topic differs, so call it only if both of one type beat both of the other by about 10 points.
- Videos 5-6: keep the better hook; change the story shape (a myth test, a two-phone comparison).
- Videos 7-8: change length, one near 25 s and one near 60 s. Compare seconds watched as well as percentage.
- Videos 9-10: repeat the best topic type to see if it holds.
- Decide after day 28 of video 10. Do not judge on the first day.

### Gaps
- These thresholds are statistical reasoning, not YouTube guidance.

## 7. What successful Hindi tech-explainer Shorts do differently

### Takeaway
**No reliable evidence was found.** Anything claiming to know the formula is opinion. The nearest data suggests that Indian tech viewers reward explainers longer than Shorts.

### Cited Findings
- AIM Network, one Indian tech-news publisher, 2,891 videos in 2026: Shorts were 9% of uploads but 3.5% of views, with a median of 1,386. Videos of 3-10 minutes had a median of 3,582. One channel, partly AI-drafted article, correlational, language not stated, and it promotes the publisher's own video service — [AIM](https://analyticsindiamag.com/ai-highlights/short-vs-long-video-what-tech-audiences-watched-2026) (summary).
- Google's older survey figure of 54% of Indian viewers preferring Hindi dates from 2020 — [Business Insider India](https://businessinsider.in/tech/news/youtube-reveals-54-of-videos-watched-in-india-are-in-hindi/articleshow/76155316.cms) (search summary). It supports Hindi first but is dated.

### Inferences
- After several Shorts, one 3-8 minute Hindi explainer built from the same drawings is worth testing. It is also the only format here that earns watch hours.
- Do our own small study: list 20 Hindi phone-tip Shorts from comparable small channels, noting first line, length, topic and views relative to that channel's median. That beats any blog.

### Gaps
- No per-video data for leading Hindi tech creators was found, and no analysis of their hooks.
