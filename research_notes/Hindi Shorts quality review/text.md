# Text in short vertical explainers: captions, on-screen text, wording, titles (as of 29 December 2026)

Labels: **[official]** platform or standards body; **[study]** research; **[industry]** vendor or marketing, weak; **[own calc]** arithmetic or font measurement done for these notes; **[judgement]** language or design opinion, no data. "Search extract" means only the search tool's extract was seen, not the page. Extends `../Free tools for Hindi shorts/pipelines_captions_qa.md`.

## 1. Overall verdict and ranked changes

### Takeaway
The captions are sound: size, speed, phrase grouping and outline all pass the norms found. The weak text is elsewhere: "stored for a year" is stated outright only in the smallest type, the settings cards go by too fast, and the source line is too small. No evidence was found that any of these changes will raise watch time; they are clarity and accuracy fixes.

### Cited Findings
- The source table is headed "Estimated recoverable capacity when **storing** Li-ion for one year"; 25°C: 96% at 40% charge, 80% at 100%; 40°C: 85% and 65%. It adds "Not all Li-ion systems behave the same" — [Battery University BU-808](https://batteryuniversity.com/article/bu-808-how-to-prolong-lithium-based-batteries)
- Evidence for each change is in sections 2-7.

### Inferences
| # | Change | Why | Basis |
|---|---|---|---|
| 1 | Say "stored" / "रखी रही" in the narration, and tie the 40°C figure to a full battery | The narration only hints at it ("रखी थी", "kept"); storage is stated only in the 27 px line. A viewer may take 20% as normal phone use | Source wording, strong |
| 2 | Hold the settings cards longer (about 5 s with all three visible), or shorten them. Do not start the closing iris over the iPhone card while asking for a screenshot | About 159 characters, or 7-8 s at Netflix speeds, shown for 2-3 s | Norm + own calc |
| 3 | Source line 27 px -> 36 px minimum, 40-44 better; shorten or use two lines | At the bottom of the sizes people use on phones | Study + own calc |
| 4 | Settings path text 38/42 -> 46-48 px; darken green #0A8F75 to at least 4.5:1 | Below typical phone text; contrast misses WCAG AA at this size | Study/standard + own calc |
| 5 | Fix the unclear Hindi lines in section 6, mainly "सीधा 35%!" and "दूसरी की?" | A percentage without "lost" can be read as "left" | Judgement |
| 6 | Avoid a wrong number mid count-up: the Hindi sheet shows "-25%" beside the caption "सीधा 35%!" | A screenshot or glance shows a false figure | Seen in the frame |
| 7 | Raise the 0.46-0.57 s caption minimum towards 0.83 s by merging short groups | Netflix minimum is 5/6 s | Norm for subtitles, not Shorts |
| 8 | Drop #Shorts from titles | Not needed for classification; no view gain seen | Official + weak correlational |
| 9 | Centre captions near y=1190 only if a video will run as an ad | Now crosses Google's ad safe box | Official, ads only |

Keep: 76 px captions, phrase groups of about 3 words, white with black outline, verbatim captions, English tech words in Hindi script, digits for key figures.

### Gaps
- No controlled test of caption style, text size or wording on YouTube Shorts was found. Only the channel's own data can show an effect on retention.

## 2. Word-by-word or highlighted captions versus phrase captions; speed norms

### Takeaway
No evidence supports a watch-time gain from active-word highlighting. The nearest studies show viewers like standard full captions at least as much, and that highlights can both help and distract. The current hybrid (whole phrase visible, active word coloured) is defensible, not proven.

### Cited Findings
**Highlighting [study]**
- 49 Spanish and German speakers watched English film clips with four caption types. Standard captions had the highest median liking (7, versus 6 for keyword highlights and 6 for timed keyword highlights) and ranked first for comprehension. Timed keywords alone scored 3. Some called highlights distracting; one "started to think about which word will turn yellow next". No vocabulary difference, with ceiling effects — [Draxler et al. 2023](https://ar5iv.labs.arxiv.org/html/2307.05870). Highlights were on selected keywords, not every word.
- 30 deaf or hard-of-hearing viewers found lecture captions with important words marked easier to follow, with lower perceived task load. In earlier formative work users preferred underlining only 5-15% of words — [Kafle et al., ASSETS 2019](https://par.nsf.gov/servlets/purl/10170034)
- TikTok captioning research is descriptive: 300 captioned videos and nine interviews, no watch-time test — [McDonnell et al., CHI 2024](https://par.nsf.gov/servlets/purl/10558887)

**Do captions hold viewers? [study]**
- A Facebook field test of 12 versions of one vaccine video made for a project in India (3.34 million impressions) found the short portrait version **without** subtitles did best. Subtitles held viewers longer after 25% of the long version. Subtitle effects were "extremely small" (V=.02 for that result), and the authors say YouTube or TikTok may differ — [JMIR 2024](https://www.jmir.org/2024/1/e50871) (search extract)

**Speed norms**
- Netflix Hindi: up to **22 characters/s** for adults, 18 for children, 42 characters per line, two lines maximum — [Netflix Hindi guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707) [official]
- Netflix minimum duration 5/6 s (0.83 s), maximum 7 s; break after punctuation and before conjunctions or prepositions — [Netflix general requirements](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617) [official]
- BBC guidance as reproduced by a vendor: 160-180 words/min, about 0.3 s per word minimum (four words = 1.2 s), break at punctuation; written for TV — [Clevercast](https://clevercast.com/bbc-subtitling-guidelines) (secondary; the BBC page could not be fetched)
- BBC R&D work found about 175 words/min "about right" and 230 "too fast" in controlled clips, but concluded "the best speed for subtitles is the speed of the speech" — [mirror of a 2015 BBC R&D post](https://bbcbreakingnews.pages.dev/rd/blog/2015-09-how-fast-should-subtitles-be) (unofficial mirror; participant count not given)
- 74 viewers (English, Polish, Spanish) coped with subtitles at 12, 16 and 20 characters/s; slow ones caused more re-reading in English clips — [Szarkowska & Gerber-Morón 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6007935) (search extract)

**Claims to ignore [industry]**
- "Word highlighting raises watch time 18-23%" and "85% watch on mute" appear on caption-tool blogs without a source, e.g. [clamper_ai](https://dev.to/clamper_ai/how-ai-caption-styles-affect-watch-time-and-engagement-409i) (search extract)

### Inferences
- [own calc] Hindi captions total 455 characters for 96 words (4.7 per word with spaces); English 509 for 98 (5.2). Three words in 1.15 s is roughly 12-14 characters/s, inside every limit above. Whole-video speech is about 145 words/min.
- Average time passes the 0.3 s/word rule (3 words = 0.9 s). Only the shortest groups miss Netflix's 0.83 s. These groups follow the speech, so this is a small issue: merge a short group with its neighbour rather than delaying it.
- Colouring every word gives emphasis to none. A cheap alternative to test is colouring only the key word or number, close to the 5-15% preference. This is a hypothesis.
- Yellow active word plus yellow pills and "-20%" make several yellow items compete in scenes 1-2 [judgement].

### Gaps
- No study of karaoke highlighting on vertical video or in Devanagari was found.

## 3. Minimum legible size, Devanagari and contrast

### Takeaway
Captions are comfortably large. The 27 px source line is at the very bottom of observed phone text sizes and should be treated as unreadable for many viewers. No Devanagari-specific phone threshold was found.

### Cited Findings
- 217 smartphone users: viewing distance 33.4 cm under age 40 and 39.7 cm over 40; median lowercase height 1.59 mm and 1.72 mm; mean visual size 17.06 arcminutes, range 9.62-29.13 — [PMC10096186](https://pmc.ncbi.nlm.nih.gov/articles/PMC10096186/) [study]. These are habitual sizes, not a legibility limit.
- Sighted readers on phones, tablets and computers averaged x-height 0.21° (12.6 arcminutes), described as close to the critical print size for reading — [PMC6123827](https://pmc.ncbi.nlm.nih.gov/articles/PMC6123827) (search extract; page blocked)
- India's UX4G government design system: 16 px body minimum, 12 px absolute floor, line height 1.8 for Devanagari — [UX4G](https://www.ux4g.gov.in/foundations/typography) (search extract) [official convention, not a measurement]
- WCAG AA contrast: 4.5:1, or 3:1 for large text (about 24 CSS px, or 18.5 CSS px bold) — [W3C](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) [official]

### Inferences
[own calc] Assumes a 6.5-inch 20:9 phone (screen about 68 mm wide), video filling the width, viewed at 33.4 cm. Heights measured from the project's Poppins ExtraBold.

| Text | Latin x-height | On the phone | Visual size | Devanagari "क" |
|---|---|---|---|---|
| Source, 27 px | 15 px | 0.94 mm | 9.7 arcmin | 20 px |
| Card path, 38 px | 22 px | 1.4 mm | 14 arcmin | 28 px |
| Card option, 42 px | 24 px | 1.5 mm | 16 arcmin | 31 px |
| Caption, 76 px | 42 px | 2.6 mm | 27 arcmin | 56 px |

- Matching the typical 17 arcminutes needs about 47 px; the 0.21° level needs about 35 px. Working rule: **36 px floor for anything meant to be read, 46+ px for instructions**. Extra distance (over-40s) or a smaller phone raises both. (Card paths use SemiBold; the ExtraBold figure is a close stand-in.)
- Devanagari base letters are taller than Latin lowercase at the same size, but matras, nukta and conjuncts carry finer detail (फ़ु needs 32 px of height at 27 px). Do not use the taller letters as a reason to go smaller. Check फ़, ड़, क्ष and र्क on a real phone after YouTube compression.
- 27 px is about 10 CSS px on a 412 px-wide phone, under UX4G's 12 px floor.
- 42 px bold is about 16 CSS px, below WCAG's large-bold size, so 4.5:1 applies and green on white at 4.0:1 misses AA. The other listed pairs (6.1-8.7:1) pass. WCAG covers web content; it is a yardstick here.
- The source line also uses 85% opacity, extra-bold weight and crosses the teal/red divider. Use SemiBold at full opacity and shorten it: "स्रोत: Battery University (अनुमान)" with "25°C पर 1 साल रखी बैटरी" on a second line.

### Gaps
- No peer-reviewed minimum for Devanagari on phones was found, and none for burned-in video text.

## 4. On-screen text that repeats the narration

### Takeaway
Short labels help; full duplicate text can slightly hurt learning when there is also animation, although viewers prefer it. Captions stay justified for sound-off, accessibility and weaker listeners. Keep the pills as short labels that add something rather than echoing the caption.

### Cited Findings
- US college students watched a narrated animation. Abridged on-screen text beat identical full text on recall (d=0.95) and identical text was marginally worse than none (p=.06, d=0.48). Participants still tended to prefer identical text — [Yue, Bjork & Bjork 2013](https://sites.lifesci.ucla.edu/psych-bjorklab/wp-content/uploads/sites/13/2016/07/YueBjorkBjork2013_redundancy.pdf) [study]
- A meta-analysis (48 effects) found spoken plus written text beat spoken only, but the result depended on prior knowledge, pacing and whether animation or diagrams were present — [Adesope & Nesbit 2012](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/Verbal-Redundancy-in-Multimedia-Learning-Environments/99900601157101842), [dissertation](https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/9947/etd5852.pdf) (search extracts) [study]
- Second-language evidence is mixed: a meta-analysis of 56 experiments (n=1,954) notes captions may help some areas of learning and harm others — [Cambridge](https://www.cambridge.org/core/product/9B61BAEF14F110F01148E398D171634A) (search extract) [study]
- 136 weak readers in a Rajasthan village watched Hindi film clips; 70% read same-language subtitles without being asked — [Arjun, Kothari et al. 2022](https://www.mdpi.com/1995-8692/15/5/33) (search extract) [study]. This supports Hindi-script captions for Hindi speech; it did not test Shorts or highlighting.

### Inferences
- "1 साल बाद", "फ़र्क क्या था?" and "कवर हटाइए" are good short labels.
- In the end scene the bubble "आपके फ़ोन में 80% लिमिट है?" nearly repeats the caption at the same time. Let the bubble carry the question and show only the comment prompt as the caption, or cut the bubble to "80% लिमिट?".
- "Capacity after 1 year" above "-20%" mixes "remaining" with "lost". Use "Capacity lost in 1 year" / "1 साल में कितनी घटी?".

### Gaps
- No reliable share of sound-off viewing on Shorts was found.

## 5. YouTube interface areas

### Takeaway
Google publishes a safe box only for vertical video ads, not for organic Shorts. Our captions fall partly outside that box, and the source line fully outside; unofficial figures for organic Shorts would clear both.

### Cited Findings
- Google tells advertisers to keep important elements in the safe area, supplies a 1080x1920 template, and warns that overlays move by format and screen. The page does not name Shorts — [Google Ads Help](https://support.google.com/google-ads/answer/13547298?hl=en) [official]
- A third-party tool reading Google's image gives margins of 288 px top, 672 bottom, 48 left, 192 right — [Socialync](https://www.socialync.io/tools/safe-zones/youtube-shorts) (search extract) [industry]. This matches the box measured in the earlier notes (x 48-887, y 288-1247).
- Other third-party figures disagree, e.g. 250 px top and 510 px bottom — [Syllaby](https://syllaby.io/?p=10544) (search extract) [industry]

### Inferences
[own calc]
- Caption at y=1270 with about 88 px glyph height plus outline spans roughly 1217-1323, about 75 px below the ad line. At full 800 px width it reaches x=940, 53 px past the ad box's right edge. Centring at about y=1190 would clear the line.
- Syllaby's figure implies a clear area down to 1410; the source line at 1390 only just fits. If enlarged to two lines, move it up or place it above the captions.
- The title pills at y=190-310 sit partly in Google's top 288 px ad margin. This matters for ads; organic effect unknown.
- Longest card text ends near x=943, inside the project's 950 rule but tight.

### Gaps
- No official organic Shorts overlay was found. The decisive check is a screenshot of the published Shorts on a real phone, including one with a long title and one in the Hindi interface.

## 6. Hindi and English wording

### Takeaway
Everyday Hindi with common English tech words in Devanagari is the best-supported choice, though no study tested it for explainer videos. Both scripts sound natural overall; a few Hindi lines are too clipped to be clear.

### Cited Findings
- Netflix's Hindi guide says English words in a mostly Hindi line "should be transliterated (with correct spelling)". It also writes 1-10 as words and uses digits from 11 — [Netflix Hindi guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707) [official, subtitles]
- 54% of Indian online video viewers preferred Hindi and 16% English, from a Google report based on over 6,500 interviews (2020, old) — [Deccan Herald](https://www.deccanherald.com/india/1-out-of-3-indians-watches-online-video-google-845744.html) (search extract)
- 57% of **urban** internet users prefer Indic-language content; 98% of users accessed some (Kantar-IAMAI 2024 edition) — [Business Standard](https://www.business-standard.com/india-news/india-to-exceed-900mn-internet-users-by-2025-125011600669_1.html) (search extract). [Business Today](https://www.businesstoday.in/amp/technology/news/story/indias-internet-revolution-key-insights-from-kantar-and-iamai-report-461043-2025-01-16) repeats the 57%.
- A 2008 study of Indian bilinguals found Hindi signals closeness and English sophistication, and mixed-language slogans were received well — [Krishna & Ahluwalia, via Phys.org](https://phys.org/news140710381.html) [study]. Advertising slogans, not video; old.

### Inferences
Line review [judgement; confirm with a native speaker before recording]:

| Line | Issue | Suggestion |
|---|---|---|
| इस बैटरी की 20% क्षमता, 1 साल में गायब! | Strong hook, but omits storage | 1 साल रखी रही, और इस बैटरी की 20% क्षमता गायब! |
| बिल्कुल ऐसी ही दूसरी की? सिर्फ़ 4%। | "की" hangs on a noun from the previous line; 4% lost or left? | और बिल्कुल ऐसी ही दूसरी बैटरी? सिर्फ़ 4% घटी। |
| वजह? बस चार्ज। | Too clipped; "charge" could mean charging | फ़र्क बस इतना, कि कितनी चार्ज रखी थी। |
| और 40°C की गर्मी में? सीधा 35%! | 35% of what; full charge not stated | और फ़ुल चार्ज बैटरी, 40°C की गर्मी में? सीधा 35% गायब! |
| मॉडल कमेंट में बताइए। | Slightly abrupt | अपने फ़ोन का मॉडल कमेंट में बताइए। |

- Natural as written: "ये वाली 40% पर रखी थी...", "ओवरचार्ज नहीं होगा", "गर्मी भी वहीं फँस जाती है", "कवर हटा दीजिए". Everyday loanwords (चार्ज, लिमिट, कवर, सेटिंग्स) are right. "क्षमता" is formal but clear; "बैटरी की ताकत" would be less exact.
- Keep digits for 1, 2, 4%, 20% despite Netflix's rule: that rule is for dialogue subtitles, and here the numbers are the message.
- English: "This one stayed at 40%. This one, at 100%." is better as "...The other, at 100%." Hook: "Stored for a year, this battery lost 20%!" Heat line: "Store a full one at 40°C, and the loss jumps to 35%!" The rest is natural.
- Both scripts say overnight charging means hours at 100% but never say why that matters. "...और फ़ुल चार्ज पर बैटरी जल्दी घिसती है" would close the loop if time allows (needs its own fact entry).

### Gaps
- No data on Hinglish versus pure Hindi for tech explainers, or on Devanagari versus Roman-script captions, was found.
- The Kantar-IAMAI PDF returned 404, so its method was not checked.

## 7. Titles, #Shorts, hashtags and emoji

### Takeaway
#Shorts is not needed for classification and shows no consistent view gain. Remove it from the title. Both titles are already a good length.

### Cited Findings
- Square or vertical uploads up to three minutes are categorised as Shorts; hashtags are not mentioned — [YouTube Help](https://support.google.com/youtube/answer/15424877?hl=en) [official]
- Up to three description hashtags judged most engaging can appear by the title; over 60 and all are ignored — [YouTube Help](https://support.google.com/youtube/answer/6390658?hl=en) [official]
- 17,280 Shorts, 51 channels with both title types: median within-channel ratio 1.01x for #Shorts versus no hashtags. Pooled medians favoured no hashtags (29,743 versus 14,247 views), but that mixes different channels — [OverseerOS](https://www.overseeros.com/blog/should-you-put-shorts-in-youtube-title) [industry, correlational]
- Title limit is 100 characters — [YouTube Help](https://support.google.com/youtube/answer/10059070?hl=en) [official]
- Over 63% of 10,000+ trending Shorts had titles of 20-60 characters — [TunePocket](https://www.tunepocket.com/youtube-shorts-video-titles/) (search extract) [industry]. Describes what is common, not what works.

### Inferences
- Without #Shorts, the Hindi title is 40 characters and the English 45 [own calc]. Keep the key words in the first 40 or so.
- Hindi: the current title hides the number. Option: "एक जैसी 2 बैटरी: एक की 4% घटी, दूसरी की 20%! 🔋". "2 बैटरी" is normal in speech; "बैटरियाँ" is the formal plural.
- English: "4% lost or 20%?" is slightly hard to parse. Option: "Same battery, 1 year stored: one lost 4%, one lost 20% 🔋".
- Keep three relevant hashtags in the description. The emoji is harmless and unproven.

### Gaps
- An older YouTube Help page reportedly recommended adding #Shorts; the current pages read here do not mention it, and no official statement calling it unnecessary was found.
- No official visible title length for the Shorts feed, and no reliable emoji evidence, was found.
