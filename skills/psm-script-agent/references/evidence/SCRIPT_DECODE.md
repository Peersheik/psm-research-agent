# SCRIPT DECODE: measured signature moves of the benchmark channels

Built 14 Dec 2026 from real transcripts only. Every number below comes from `SCRIPT_DECODE_DATA.csv` (one row per video, 54 rows). The script that produced it is `scripts/decode_transcripts.py` in this skill, run with `python -I`.

## 1. What was measured, and how

**Sources (all timestamped; no word positions had to be estimated):**
| Channel | Videos | Transcript used | Views source |
|---|---|---|---|
| FirstSelfie (fs_) | 5 (1 excluded) | YouTube Tamil auto-captions (word-timed VTT in research/subs) + English translation of the hit (user_viral_video) | lists/firstselfietamil.txt |
| Think School (ts_ + thinkschool_) | 7 + 5 (2 excluded) | English auto-captions + full_scripts JSON | lists/THINKSCHOOL.txt, lists/fullscript_views.txt |
| Professor of How (ph_) | 5 | Hindi auto-captions | lists/ProfessorOfHow.txt |
| pa_ = **Professor of AI** (professorofai.official) | 1 | Hindi auto-captions | lists/professorofai.official.txt |
| KK Create (new) | 5 | Hindi auto-captions (hi-orig) + creator's English subtitles as a cross-check | lists/kkcreate.txt |
| Aevy TV, Dhruv Rathee, "keerthika" (channel is **Keerthi**), WillPowerStar | 5 each (3 excluded) | full_scripts JSON | lists/fullscript_views.txt (fetched 14 Dec) |

**pa_ is Professor of AI.** The video ID appears in `lists/professorofai.official.txt`. The content is an AI-incidents explainer in Hindi, and it uses the same rewind line and the same "click and do watch" next-video sign-off as Professor of How, so it is very likely made by the same team.

**KK Create fetch: succeeded.** The handle is @kk.create.original. The five most-viewed long-form uploads were picked by view count from a `--flat-playlist` listing: rfc38bcR74E (38M), I9r97uKBjuA (21M), rU4V46zXrQM (18M), RPassbDKT4s (11M) and -ugSZT7LfUQ (9.9M). Only subtitles were downloaded, into `research\kkcreate\`. The first attempt at hi-orig hit HTTP 429 and was retried successfully.

**Excluded from channel medians** (they stay in the CSV): one non-documentary format each in Think School (50-minute masterclass, VC interview), Dhruv Rathee (podcast interview), Keerthi (celebrity interview) and Aevy (company vlog). Also excluded is fs_YM0XJH2zA0A, whose English ASR on Tamil speech kept only 27 words a minute, so the text cannot be used. Translation rows (KK English subtitles, the hit's English translation) are reported but not included in medians.

**Metric definitions (all automatic unless marked "manual"):**
- **WPM** = words ÷ (last word time − first word time). Tamil words are agglutinative (one Tamil word often equals 2-3 English words), so WPM can only be compared **within a language**.
- **Sentences** are split on `. ? ! ।`. They are reported only when punctuation exists (two Professor of How and three KK videos have unpunctuated ASR, so their sentence metrics are blank).
- **Questions** are `?` tokens plus interrogative words for Hindi and Tamil (for example क्यों/कैसे/क्या, ஏன்/எப்படி/என்ன/எவ்வளவு), with hits merged when they fall within 4 s of each other. **Rhetorical bridges** are phrases such as "but why", "the question is", "here's the catch", आखिर क्यों, என்னன்னா.
- **Numbers** are tokens containing a digit, plus a magnitude word (crore, lakh, billion, %) when it is not next to a digit.
- **Open loops** are promise phrases ("in this video", "by the end", "twist", "I'll tell you", "in this documentary", इस वीडियो में, आगे बताऊंगा, பின்னாடி சொல்றேன், பாப்போம் and others).
- **Re-hook event** = a question, open loop, rhetorical bridge or twist/escalation marker. "Gap" is the time between consecutive events.
- **Twist/escalation markers** are "suddenly", "this is where", "turns out", "but then", अचानक, पता चला, திடீர்னு and similar. This is a weak proxy for where the turn lands.
- **Story share** = 15-second windows dominated by person/kin/action words ÷ (those windows + windows dominated by economy/system words and numbers). It is rough.
- **Hook type** and **ending type** are **manual**: I coded them after reading the first 60 s and last 90 s of every transcript.
- **Sponsor position** is **manually verified**. Every keyword hit was read in context, and false hits were removed (for example "partner" in a sex-worker interview, "Patna" misheard as "partner", "discount" used in a sentence).

## 2. Per-channel metrics (medians, documentary-format videos only)

*WPM is not comparable across Tamil, Hindi and English; see section 8. Dhruv Rathee's full_scripts are an English dub or translation of Hindi originals.

| metric | Think School | Professor of How | Professor of AI | KK Create | Dhruv Rathee | Aevy TV | Keerthi (keerthika) | WillPowerStar | FirstSelfie |
|---|---|---|---|---|---|---|---|---|---|
| n videos | 10 | 5 | 1 | 5 | 4 | 4 | 4 | 5 | 4 |
| median views | 2,500,000 | 7,100,000 | 514,000 | 18,000,000 | 16,415,931 | 1,122,866 | 935,581 | 392,795 | 166,000 |
| runtime s | 1058 | 1428 | 1100 | 1086 | 1282 | 1449 | 1285 | 2166 | 843.5 |
| WPM* | 176.5 | 232 | 223 | 142 | 171 | 159 | 166 | 198 | 137.5 |
| avg sentence (words) | 15.05 | 16.3 | 18.5 | 11.4 | 13.45 | 13.05 | 14.5 | 17.8 | 10.8 |
| % sentences <=12 w | 46.55 | 38.8 | 25.2 | 71.1 | 55.2 | 55.65 | 57.4 | 35.7 | 68.8 |
| questions/min | 1.08 | 0.74 | 1.96 | 1.49 | 0.49 | 0.73 | 0.28 | 0.91 | 1.47 |
| questions/min, first 2 min | 0.75 | 1 | 3 | 0.5 | 0.25 | 1.25 | 0 | 1 | 1.5 |
| rhetorical bridges/min | 0.61 | 0.1 | 0.22 | 0 | 0.15 | 0.25 | 0 | 0.06 | 0.28 |
| numbers/min | 5.53 | 3.28 | 0.73 | 1.62 | 3.88 | 2.45 | 1.66 | 4.66 | 3.35 |
| numbers in first 60 s | 2.5 | 3 | 1 | 1 | 1 | 0.5 | 3.5 | 3 | 4.5 |
| open loops/min | 0.06 | 0.21 | 0.34 | 0 | 0.08 | 0.1 | 0 | 0.15 | 0.35 |
| first open loop (s) | 580 | 62 | 121 | - | 221.5 | 159 | - | 101 | 33.5 |
| median gap between re-hooks (s) | 21.15 | 32.5 | 14.1 | 21.3 | 43.6 | 34.55 | 186.7 | 29.2 | 17.6 |
| longest gap without re-hook (s) | 156 | 186 | 123 | 172 | 221 | 237 | 367.5 | 255 | 132 |
| % minutes with >=1 re-hook | 76 | 63 | 88 | 67 | 56.5 | 56.5 | 23 | 59 | 88.5 |
| twist/escalation markers, median position % | 52 | 70 | 49 | 62 | 30 | 52 | 54 | 55 | 59 |
| story share | 0.06 | 0.53 | 0.71 | 0.33 | 0.2 | 0.21 | 0.09 | 0.13 | 0.15 |
| 1st-person words/min | 1.7 | 0.71 | 1.07 | 3.86 | 4.99 | 3.71 | 2.62 | 2.7 | 1.83 |
| 2nd-person words/min | 2.92 | 1.09 | 4.55 | 1.11 | 2.05 | 2.57 | 2.97 | 2.53 | 0.83 |
| clip/speaker switches in first 60 s | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| first sponsor read, % of runtime | 22 | 25 | - | 22 | 20 | 70.5 | 13.5 | - | - |
| first 3-question stack (s) | 324 | 225 | 95 | 186 | 678 | 132 | 400 | 460 | 105.5 |

KK cross-check from its own English subtitles (median of 5): 2.21 numbers/min and 1.49 questions/min. That matches the Hindi questions figure. The numbers figure is higher than the Hindi one because Hindi ASR sometimes writes numbers as words.

## 3. Each channel's ONE signature move (with measured evidence)

### Think School: the "number ladder"
*Formula:* authority/news clip → "Ladies and gentlemen" + superlative claim → a relatable conversion of the big number → a worked numerical toy example in the mechanism → repeated "and this is where..." escalations.
- **Numbers per minute:** 5.53 median, the highest of any channel. 6 of 10 videos are at or above 5/min (max 7.56).
- **Density over time:** numbers get denser mid-video. For example, BlackRock runs 4.5/min in the first decile and 14.1/min at 60-70%, during the home-loan tranche example.
- **Opening:** 9 of 10 open with an authority or news clip (median 5 speaker/clip switches in the first 60 s; no other channel goes above 1). "Ladies and gentlemen" lands at 9-25 s in 7 of 10.
- **Bridges:** 0.61 rhetorical bridges/min, also the highest. "this is where" appears a median 3 times per video.
- **Open loops:** explicit loop phrases are almost absent (0.06/min; median first one at 580 s). Think School re-hooks with numbers and bridges, not promises.
- **Sponsor:** first read at 2:21-4:35 (median 3:45, 13-27% of runtime), usually tied to the topic, such as an investing app inside the BlackRock story.

### Professor of How: "flash-forward, then rewind"
*Formula:* open on the most dramatic moment (a death, a torture scene, the crime), then reset with the fixed line "but as always, let's start from the beginning" and tell the story in time order.
- **Rewind timing:** the rewind phrase appears at 32 s, 48 s, 81 s and 158 s in 4 of 5 videos (median 81 s). In the fifth (Osama, 28M), a date+victim hook runs straight into chronology.
- **Story share:** 0.53, the highest of the large channels (Think School 0.06). Numbers stay moderate at 3.28/min.
- **Endings:** all 5 name a specific next video in the last seconds ("click and do watch").
- **Hooks:** 2 date+victim, 3 cold-open story. Zero greetings.
- **Pace:** 232 Hindi words/min, the fastest delivery in the set.
- **Professor of AI** uses the same template (rewind at 137 s, story share 0.71, specific next-video close) and adds the most questions of any channel (1.96/min; 3.0/min in the first 2 minutes). n=1.

### KK Create: "first line puts you in the place"
*Formula:* line 1 is an on-location, present-tense description ("this room...", "all these houses..."), then one survival number, then residents' answers do the re-hooking.
- **Opening:** 5 of 5 open with a deictic on-location line. All 5 have at least one number in the first 60 s (automatic count), such as life expectancy or rainfall.
- **No loop machinery:** zero open-loop phrases, zero rhetorical bridges and zero "twist" words across all 5.
- **What re-hooks instead:** questions asked on camera (1.49/min; the English subtitles give the same 1.49). Median re-hook gap is still 21.3 s.
- **Sentence length:** the shortest of the benchmarks (11.4 words; 71% at 12 words or fewer).
- **Narrator presence:** 1st-person 3.86/min.
- **Numbers:** low, at 1.62/min (2.21 in the English subtitles).
- **Views:** highest of the set (median 18M). Proof that number density is not what drives views.

### Dhruv Rathee: "narrator as witness or stakeholder"
- **1st-person rate:** 4.99/min, the highest of any channel. The hooks are a personal confession (2 of 4: his startup, "the craziest two weeks of my life") or date+victim (a 28-year-old constable on a dated day).
- **Questions:** few (0.49/min).
- **Endings:** a specific next video in 3 of 4, plus his own product or course promo.
- **Caveat:** the transcripts are English renditions of Hindi videos, so WPM and sentence data are not his real delivery.

### Aevy TV: "promise-and-callback bookend"
*Formula:* a personal quest set up in the first minutes and explicitly paid off in the final 3%.
- **Bookends:** Germany sets up a promise in the first 3.5 min and pays it off at 97% with "the thing we promised at the very start". Keralam sets up a question at 2:04 "for the very end" and pays it at about 99%.
- **Sponsor:** the latest of any channel (66-75% of runtime in all 4).
- **Narrator presence:** 1st-person 3.71/min.
- **Re-hooks:** weaker than the leaders (56.5% of minutes).

### Keerthi (labelled "keerthika"): low-confidence "first-person ordeal"
- **Not Tamil:** the speech is mostly English, auto-captioned in Devanagari, so keyword metrics are unreliable.
- **Top documentary:** the general-coach ordeal (3.76M) has 1st-person 5.66/min and 2.04 questions/min, against channel medians of 2.62 and 0.28.
- **Rest of the channel:** number-shock hooks, with 11 numbers in the first 60 s in the cheap-internet video.
- **Re-hooks:** sparse (23% of minutes). Treat this channel as weak evidence.

### WillPowerStar: "documentary roadmap"
- **Roadmap lines:** explicit "in this documentary..." and "just keep watching" lines, 4-7 per video in 3 of 5.
- **Long and dense:** the longest runtime (median 36 min), dense numbers (4.66/min) and long sentences (17.8 words).
- **Views:** median 393K, the lowest benchmark. Copy its numbers discipline, not its length.

### FirstSelfie hit: "number shock and class contrast"
See section 5.

## 4. What all the winners share (measured)
Compared across Think School, Professor of How, KK Create and Professor of AI (21 documentary videos, median views 2.5M-18M), plus Dhruv Rathee where noted:
1. **The first line is concrete.** 0 of 20 Think School, Professor of How and KK videos open with a greeting or a moral line. Dhruv Rathee does it in 1 of 4. Each opens on a clip, a number, a date or a place, and a named subject (a person, company or place) appears in the first 30 s in all 20 (manual coding).
2. **At least one hard number in the first 60 s:** Think School 10/10, Professor of How 5/5, KK 5/5, Professor of AI 1/1, Dhruv 3/4.
3. **Dense re-hooks:** the channel-median gap between re-hook events is 14-33 s, the channel-median longest silence is 123-186 s, and at least 60% of minutes contain a re-hook in 17 of 20 Think School, Professor of How and KK videos.
4. **No sponsor before 2:21.** Across 21 sponsored documentary-format benchmark videos the earliest read is at 141 s. Typical reads are at 3:45-5:30 (13-37% of runtime), and Aevy places them at 66-75%.

What is **not** shared, so not a rule:
- numbers/min (1.6 to 5.5)
- story share (0.06 to 0.53)
- sentence length (11.4 to 16.3 words)
- explicit open loops (Think School almost none, KK none)
- the ending formula (generic sign-off versus a named next video)

## 5. FirstSelfie: what the hit did differently (measured)
Views from `lists/firstselfietamil.txt`. The hit shows 930K there; the brief says about 894K.

| metric | **HIT** lA_ctAX_REg (married) | OSRNg6Bshhg (9 boring jobs) | wFbqtMR8pFc (A2D) | v4HZRw1xsL4 (drug problem) |
|---|---|---|---|---|
| views | **930,000** | 183,000 | 149,000 | 5,600 |
| runtime s | **713** | 1224 | 576 | 974 |
| Tamil words/min | 133 | 190 | 131 | 142 |
| avg sentence words / % ≤12 | 11.5 / 66.7 | 8.0 / 84.6 | 14.0 / 51.1 | 10.1 / 70.9 |
| numbers/min | **4.88** | 3.24 | 2.19 | 3.45 |
| numbers in first 30 s / 60 s | **6 / 9** | 2 / 3 | 1 / 5 | 3 / 4 |
| questions/min | **1.01 (lowest)** | 3.14 | 1.15 | 1.79 |
| open loops in first 90 s | **0** | 2 | 2 | 1 |
| first open loop (s) | **346** | 11 | 12 | 55 |
| first 3-question "promise" stack (s) | **none** | 73 | none | 138 |
| % minutes with re-hook | 73 (lowest) | 100 | 89 | 88 |
| story share | 0.15 | 0.15 | 0.09 | 0.18 |
| 1st / 2nd person per min | 1.18 / 0.42 | 4.41 / 3.97 | 1.04 / 1.25 | 2.47 / 0.37 |
| hook (manual) | number shock → rich-vs-middle-class contrast | listicle money promise | how-did-he-rise question + greeting | **moral line** → date+victim |
| ending (manual) | thesis line + generic next | none | one lesson | moral + generic next |

**The hit's beats** (from the English translation; timestamps are approximate to ±10 s):
- **0:00-1:00:** hook of 3 numbers, then the contrast (rich families spend about 0.5% of assets; middle-class families spend 20-80% of savings).
- **1:00-2:00:** the "you" link: social media makes the middle class copy celebrity weddings.
- **About 2:00:** one central question, "what changes in business, film and cricket when these two merge?"
- **3:00:** dated news facts.
- **3:36:** the rewind, "first, who are they" (30%).
- **4:00-5:45:** a number-dense profile. The densest decile is 40-50%, at 14-18 numbers/min (Sun Pictures box office).
- **About 6:00:** a self-promo mid-roll (50%).
- **6:15-8:30:** comparable celebrity marriages as evidence.
- **9:00-11:00:** consequences in cricket, the Telugu industry and politics.
- **Last 20 s:** a thesis (for celebrities, marriage is an investment; for the middle class, it is debt), then a generic "see you next video".

**Measured difference:** compared with the other FirstSelfie videos, the hit had the most numbers (and 2-6x more of them in the first 30 s), the fewest questions, no promises or open loops in the first 90 s, a shorter runtime than the flop (713 s vs 974 s), and a hook built on a number contrast instead of a moral line.

The 5.6K flop followed the old framework more literally:
- a date+victim hook, preceded by a moral line
- a numbered four-question roadmap at 2:18
- an "I'll tell you the reason later" loop at 55 s
- a moral close

**Caution:** this is n=1 against n=3, confounded by topic, title, thumbnail and timing. The hit was about two famous names (a music director and a cricket-team owner) during their wedding news. The flop was a social issue with no famous name. Topic choice is probably the biggest factor, and this data cannot separate it from script craft.

## 6. SCRIPT_FRAMEWORK.md claims tested against the data
| Claim | Verdict | Evidence |
|---|---|---|
| 0:00-0:10 hook = shocking number / date+victim / authority quote; no greeting or moral line | **Mostly supported, incomplete** | 0/20 Think School, Professor of How and KK videos open with a greeting or moral. Think School: authority clip 9/10. Professor of How: date+victim 2/5, cold-open story 3/5. **Missing type:** on-location immersion (KK 5/5, the highest-viewed channel). Dhruv's 18.8M video opens with a greeting, so it is not an absolute rule. |
| 0:10-0:40 contrast + relatable conversion + 2-3 clips | **Supported for Think School only** | Median 5 clip switches in the first 60 s; relatable conversions (for example $15T compared with three countries' GDP). Professor of How and KK use 0 clips. |
| 0:40-1:00 promise of 3 questions | **Contradicted on timing** | The first 3-question stack comes at a median of 324 s for Think School, 225 s for Professor of How and 186 s for KK. FirstSelfie's flop had a numbered question roadmap (2:18); the hit had none. |
| 1:00-1:30 sponsor | **Contradicted** | The earliest sponsor read in 21 sponsored documentary-format videos is 2:21. Think School median 3:45; Professor of How 4:45-8:53; KK 4:48-5:33. |
| 1:30-4:00 origin | **Partly** | Professor of How rewinds earlier (median 81 s). Think School's "to understand this..." comes at 3:00-4:20, and the founding story can sit at about 40% (BlackRock at 8:00). The hit rewinds at 3:36. |
| 4:00-8:00 mechanism with 5+ numbers/min and one analogy | **Think School only** | Think School median 5.53/min (6/10 at 5 or more). Professor of How 3.28, KK 1.62, Dhruv 3.88. |
| Twist at about 40% | **Not supported as a fixed point** | Escalation markers' median position: Think School 52%, Professor of How 70%, KK 62%. Think School escalates repeatedly ("this is where" about 3 times per video) rather than with one twist. Weak proxy. |
| Consequence pays off the open loop | **Rarely observed** | Explicit loops are rare (Think School 0.06/min). Only Aevy pays off a stated promise at the end (2/4). |
| Last 90 s: 3 numbered lessons | **Not supported** | No numbered 3-lesson closes found. Lesson words appear in the last 90 s in 4/10 Think School and 0/5 Professor of How videos. Think School closes with a thesis line and an opinion question. Professor of How closes on the story's resolution. KK closes on emotion. |
| Last 10 s: name a specific next video, never a generic bye | **Contradicted as a rule** | Professor of How 5/5, Professor of AI 1/1 and Dhruv 3/4 name a specific video. Think School uses a generic "see you in the next one" in 10/10 and still has a median of 2.5M views. |
| 5+ verified numbers a minute | **Think School-specific** | The highest-viewed channel (KK) runs 1.6-2.2/min. |
| Bridge question at every section start | **Think School-specific** | Bridges/min: Think School 0.61, every other channel 0.25 or less. |
| Re-hook every 2-3 min | **Supported but too loose** | Winners re-hook every 14-33 s (channel-median gap). The longest silence is 2-3 min. |
| One clear thesis in the climax | **Supported (Think School, FirstSelfie hit)** | Manual reading of the endings. |
| About 170 wpm | **Language-bound** | Think School 176.5 (English). Professor of How 232 (Hindi). FirstSelfie Tamil 131-142 (190 in the listicle). Do not transfer English WPM to Tamil. |
| Sentences of 12 words or fewer | **Contradicted as a winner trait** | Think School averages 15.05 words (46.6% at 12 or fewer); Professor of How 16.3 (38.8%). Only KK (11.4) and FirstSelfie (10.8) are short. Tamil word counts are not comparable anyway. |
| "Structure with questions (Think School)" | **Partly wrong** | Think School's distinctive measured trait is numbers and bridges. Its raw question rate (1.08/min) is lower than KK's (1.49) and FirstSelfie's (1.47). |
| Topic filter: famous name / money / "how it affects YOU" | **Consistent with the hit** (n=1) | The hit has 2 famous names, money, and a middle-class "you". The flop had none of the three. |

## 7. Combination for the script agent (inference from sections 3-5, not a measurement)
1. **Hook (0-30 s):** FirstSelfie's own winning move: 3 or more hard numbers, then a rich-vs-us contrast. Or KK's on-location first line if there is footage. Never a greeting or a moral line.
2. **Within 30-60 s:** the Professor of How flash-forward of the most dramatic moment. Then a rewind line (a Tamil equivalent of "let's start from the beginning") by about 1:30.
3. **Mechanism:** the Think School number ladder, with one worked numerical example and "this is where..." escalations, at roughly 4-6 numbers/min in this section only.
4. **Sponsor or self-promo:** not before 2:20. The hit's own mid-roll sat at about 50% with no measurable harm.
5. **Re-hooks:** a question, bridge or escalation every 15-30 s, and never more than 2 minutes of silence.
6. **Ending:** a one-line thesis (Think School and the FirstSelfie hit), then one specific next video (Professor of How). Use the Aevy callback only if a promise was made at the start.

## 8. Limits of this data
- **Sample size:**
  - 4 usable FirstSelfie videos, so the hit-vs-others comparison is n=1 against 3, with no control for topic, title, thumbnail, upload timing or trend.
  - Professor of AI has n=1.
  - Channel medians come from 4-10 videos, which are their most-viewed or picked videos (survivorship bias). No low-performing benchmark videos were measured, so these traits describe winners but do not prove they cause winning.
- **Auto-caption errors:**
  - All research VTTs are YouTube ASR.
  - Two Professor of How and three KK Hindi transcripts have no punctuation, so their sentence metrics are blank.
  - ASR sometimes writes Hindi numbers as words, which undercounts numbers (KK: 1.62 Hindi vs 2.21 English subtitles).
  - The ">>" speaker-change marks (used for "clip switches") appear only in Think School-style English captions, so the 0 for Professor of How and KK may partly reflect ASR rather than editing.
  - Two videos' captions start late (Think School delimitation at 24 s, Professor of AI at 31 s) because the opening clip is music or non-speech.
- **Tamil transliteration issues:**
  - FirstSelfie Tamil ASR mixes English loan words written in Tamil script, with glued tokens (for example "மிடில் கிளாஸ்ஃேமிலி"). One file is tagged Korean, and the English-ASR file (YM0XJH2zA0A) was unusable.
  - Tamil ASR rarely emits "?" (0 in the hit), so Tamil questions rely on interrogative-word lists. These can over-count (என்ன as a filler) or under-count (questions marked only by the "-ஆ" suffix).
  - Tamil words/min cannot be compared with English or Hindi WPM.
- **Translations and scripts:**
  - Dhruv Rathee's transcripts are English renditions of Hindi videos.
  - "keerthika" is mostly English speech written in Devanagari, so English keyword lists miss it.
  - The hit's English translation loses most questions (0.17/min vs 1.01 in Tamil). Translated rows are kept out of medians for this reason.
- **Proxy metrics:** twist position, story share and re-hook counts are keyword heuristics. They are directionally useful and good for comparing channels, but not precise. Hook and ending types are one coder's manual judgement.
- **Views** are point-in-time snapshots: the lists dated 10 Dec, and the KK and full_scripts views fetched 14 Dec 2026.
