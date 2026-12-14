# ANGLES — Gaganyaan (TEST RUN, slug `_test-gaganyaan`)

Run date: 2026-12-14 · Skill: psm-ideation-agent (dry run by the independent monitor) · Stage: Steps 0–5 done; **Step 6 (human pick) pending, no angle picked.**
Everything below is a ⚠️ hypothesis unless a line says it was read in an opened primary document. "Opened" = I loaded the page this session and saw the quoted text.

Files in this folder: `competition.csv` (45 rows, `--outliers`), `novelty_probe.csv` (110 rows, angle-word searches, no outliers), `run_log.txt`, `novelty_log.txt`, `MONITOR_ideation.md` (SELF-CHECK), `SKILL_AUDIT.md`.

---

## Step 0 — Intake

- Root: `D:\Firstselfie\DOCUMENTARY`. Slug: `_test-gaganyaan`.
- `PATTERN_DECODE.md` read: winning formula = famous person/event + hidden power play + control metaphor + 2–3-word verdict.
- `TITLE_LOG.md`: header only, no titles logged.
- `ideation.md` §8 row 2 already lists Gaganyaan: title **"Why Does Gaganyaan Keep Getting Delayed?"**, thumbnail "NO MONEY?" stamped wrong, dark angle "real safety trade-offs; the human cost of rushing (Challenger lessons)". Any title below must not repeat it.
- Past research (`IDEATION/research/`, `RESEARCH/`): nothing on Gaganyaan except the method file's worked example (`IDEATION_AND_VERIFICATION_METHODS.md` §1.1, §3 "Gaganyaan worked route"), which states no facts.
- NOT PROVEN items touching this topic: none found (the only NOT PROVEN lists are in the Quitter's Day files).

## Step 1 — The "1 Jan" map (what everyone already says)

Script run: `yt_competition.py "gaganyaan" "gaganyaan tamil" "gaganyaan explained" --n 15 --outliers` → 45 rows, 38 unique videos. (No Hindi query: the skill text says "English, Tamil and Hindi wording" but its command has none.)

Biggest videos found (views from yt-dlp, 2026-12-14):

| Views | Channel | Title | Link | Outlier |
|---|---|---|---|---|
| 942,700 | GetsetflySCIENCE | What Went Wrong with ISRO'S GAGANYAAN Mission? \| Mission Abort Error (2023-11-15) | https://www.youtube.com/watch?v=Ski32e57gwI | 0.5× |
| 569,777 | ISRO Official | Gaganyaan TV-D1 Mission - Test flight | https://www.youtube.com/watch?v=BMig6ZpqrIs | 21.5× |
| 190,861 | VECTAVERSE | Gaganyaan launch in Spaceflight Simulator | https://www.youtube.com/watch?v=1Dkt0P2S7go | 2.1× |
| 181,566 | Mr. GK (Tamil) | 5 வினாடியில் தப்பித்த Gaganyaan - நடந்தது என்ன? | https://www.youtube.com/watch?v=2jXqIfic1U8 | 0.4× |
| 95,389 | Tamil Pokkisham | Axiom 4 Mission … Gaganyaan | https://www.youtube.com/watch?v=f0yIR6rpr6U | 0.3× |
| 66,156 | Un Signed (Tamil) | Rs.12000 கோடி செலவில் ISROவின் விண்கலம் | https://www.youtube.com/watch?v=IKBPxTO16SE | 0.8× |
| 11,081 | India Today | Gaganyaan Mission Delayed? … May Slip To February 2027 (2026-11-25) | https://www.youtube.com/watch?v=liIenIuspt4 | 11.1× (unreliable, see audit) |

Wider demand context from our own `data/proven_titles.csv` (collected 2026-12-04): Dhruv Rathee "ISRO vs NASA" 8,359,748 (https://www.youtube.com/watch?v=1fuau2Idip8); Abhi and Niyu "Nambi Narayanan - ISRO spy scandal explained" 3,217,381 (https://www.youtube.com/watch?v=XlQS5yw8aOs); Aevy TV "The Untold Story Of Indian Space Research Organization" 836,859.

**Crowd beliefs every existing video repeats** (from titles; I did not watch the videos):
1. Gaganyaan = national pride / "India will be the 4th nation".
2. It is "explained" as a mission profile (crew module, Vyommitra, parachutes) — most of the "explained" results are UPSC/TNPSC coaching channels.
3. Delays are about safety ("protecting human life is paramount").
4. The TV-D1 hold/abort (Oct 2023) is the "what went wrong" story.

**Outliers:** none of real size on Gaganyaan itself. ISRO Official's TV-D1 video (21.5×) is a launch livestream; the small-channel "outliers" (e.g. 115 views at 16.4×) are noise. The proven demand is one level up: ISRO + hidden power/scandal (Nambi Narayanan 3.2M) and India-vs-rival framing (ISRO vs NASA 8.4M).

**The gap:** no video (English or Tamil, by title) uses the government's own written answers to Parliament on *why* it slipped, the withheld failure reports, the bundled budget, or the staff vacancies.

**Google Trends:** NOT run — no Trends tool in this environment (no pytrends, no Trends CSV for this topic). Demand rests on the YouTube data above plus the news peg (G1 now "no earlier than February 2027", BusinessToday 23 Nov 2026, opened).

**The two obvious videos (set aside):** straight = "Gaganyaan explained / India's first astronauts"; clever = "Why does Gaganyaan keep getting delayed?" (already in our own ideation.md and in several small channels).

**Crowd belief, one line:** "Gaganyaan is late because human spaceflight is hard and ISRO refuses to risk lives."
**Steelman:** Human-rating is genuinely the hardest thing ISRO has attempted; every crewed programme in history slipped (Starliner, Shenzhou's long preparation); COVID hit avionics; a slow, safe first flight is the responsible choice, and ISRO's track record (Chandrayaan-3) earns it the benefit of the doubt. Any angle has to beat THIS, not "ISRO is incompetent".

## Primary documents opened this session (the probe base)

| # | Document | What it says (quoted/paraphrased from the page) | Link |
|---|---|---|---|
| P1 | PIB, Cabinet, 28 Dec 2018 | Phase-I estimate Rs 9,023 crore; "within Rs.10,000 crore"; 2 uncrewed + 1 crewed; "First human space flight demonstration is targeted to be completed within 40 months from the date of sanction"; "flight system realization will be through Industry" | https://pib.gov.in/PressReleasePage.aspx?PRID=1557587 |
| P2 | PM India, 72nd Independence Day summary, 15 Aug 2018 | PM "announced 'Gagan-Yaan' a manned space mission, to be undertaken by India by 2022, using its own capabilities" | https://www.pmindia.gov.in/en/news_updates/pm-addresses-nation-from-ramparts-of-red-fort-on-72nd-independence-day/ |
| P3 | PIB, Cabinet, 18 Sep 2024 | Scope revised to 8 missions incl. BAS-1 by Dec 2028; "four missions under ongoing Gaganyaan Programme by 2026"; "net additional funding of ₹11170 Crore … total … enhanced to ₹20193 Crore"; revision covers BAS **and** "additional requirements to meet the ongoing Gaganyaan Programme" | https://pib.gov.in/PressReleasePage.aspx?PRID=2055978 |
| P4 | PIB, Lok Sabha written reply, 12 Mar 2025 | "Major reasons for the delay": COVID hit avionics; supply-chain disruption; global shortage of space-grade EEE components; **"Major design revision in orbital module to contain overall mass within HLVM3 capability"**; **"Longer cycle time for the indigenous development of life support system … since procurement through external route couldn't materialise"** | https://pib.gov.in/PressReleasePage.aspx?PRID=2110835 |
| P5 | PIB, Lok Sabha written reply, 3 Dec 2025 | BAS-01 by 2028, five modules by 2035; funding inside the ₹20,193 cr Gaganyaan envelope | https://pib.gov.in/PressReleasePage.aspx?PRID=2198267 |
| P6 | PIB, Lok Sabha written reply, 17 Dec 2025 | Sanctioned "January 2019" with "target schedule of crewed mission launch in May 2022"; revised "October 2024" to 8 missions; "first Crewed mission in year 2027-28"; Chandrayaan-3 and Aditya-L1 time overruns 28 and 46 months; new launch pad at Kulasekarapattinam, Tamil Nadu | https://pib.gov.in/PressReleasePage.aspx?PRID=2205291 |
| P7 | PIB (Lok Sabha Secretariat), 410th Standing Committee report on DoS Demands for Grants 2026-27, 25 Mar 2026 | Committee "notes the reasons advanced by the Department for slow utilization of funds for the Gaganyaan mission"; DoS has "significant shortage of human resources" from 2020-21; Department's "commitment to fill 2,383 vacant posts by December 2026" | https://pib.gov.in/PressReleasePage.aspx?PRID=2245313 |
| P8 | ISRO, SMPS hot test, 19 Jul 2023 | Gaganyaan Service Module Propulsion System tested at ISRO Propulsion Complex, Mahendragiri (Tamil Nadu) | https://www.isro.gov.in/SMPS_Test.html |
| P9 | PIB, Lok Sabha written reply, 15 Mar 2023 | "budget of Rs. 9023 Crore is allocated" | https://pib.gov.in/PressReleasePage.aspx?PRID=1907196 |

Secondary pages opened (level 2–3 leads, not facts):
- S1 BusinessToday, 23 Nov 2026 — G1 "no earlier than February 2027", previously Dec 2026; sources: officials to Aaj Tak. https://www.businesstoday.in/science/story/when-will-indians-fly-to-space-isros-gaganyaan-mission-may-face-another-launch-delay-568958-2026-11-23
- S2 Indian Defence News (credits TOI), 27 Feb 2026 — anonymous Gaganyaan vendors report slowdown after PSLV-C61/C62 failures; a crew-module vendor's module due Dec 2025 "still awaits pressure testing". https://www.indiandefensenews.in/2026/02/pslv-setbacks-stall-gaganyaan-vendors.html
- S3 Indian Defence News, 10 Nov 2026 — L&T Coimbatore delivered 4th Crew Escape Ogive Shroud for Gaganyaan-2; facility also makes crew module structures. https://www.indiandefensenews.in/2026/11/l-delivers-fourth-crew-escape-shroud.html
- S4 Carnegie India (T. Bharadwaj), 30 Jan 2026 — "criticisms remain for withholding the C-61 mission FAC report"; recommends releasing C62 FAC report or summary. https://carnegieendowment.org/india/posts/2026/01/the-pslv-setback-restoring-indias-workhorse
- S5 The News Minute, 3 Nov 2020 — RTI for Chandrayaan-2 lander FAC report refused under RTI s.8(1); "ISRO has traditionally made public the FAC reports for all of its failed missions". https://www.thenewsminute.com/news/isro-should-be-transparent-ex-chief-isro-denies-info-vikram-lander-failure-136827
- S6 Indian Defence News, 24 Jul 2026 — C61 and C62 FAC reports still unreleased. https://www.indiandefensenews.in/2026/07/what-is-wrong-with-pslv-launch-vehicle.html
- S7 Deccan Herald, 18 Aug 2025 — Minister told Lok Sabha India spent Rs 548 crore on Axiom-4. https://www.deccanherald.com/india/rs-548-crore-was-spent-on-axiom-4-mission-having-group-captain-shukla-jitendra-singh-3686089

Seen in search results only, NOT opened (do not cite): Somanath Dec 2023 "nobody is willing to give it to us" on ECLSS; Rajya Sabha answer 13 Mar 2025 "₹5,174 crore spent till Feb 2025"; ThePrint/Deccan Herald on Gaganyaan RE cuts; The Wire "space technology transfer at disproportionately low prices" (headline only loaded).

## Step 2 — Raw angles (24) through the 12 lenses

Format: **Everyone thinks X. Actually Y — and it serves Z.** Chain arrows: (P) likely provable, (?) unknown.

| # | Lens | Raw angle | Chain |
|---|---|---|---|
| R1 | L1 time-shift | Everyone watches launch day. Actually the story is the day after each slip, when milestone-based payments to suppliers stop — it serves the budget's year-end books. | slip (P: P4,S1) → milestone payments deferred (?) → supplier cash stress (? S2 anonymous) |
| R2 | L1 time-shift | Everyone counts down to Feb 2027. Actually the date to mark is May/Aug 2022 — the deadline India already passed — serves nobody to remember it. | promise 2022 (P: P1,P2,P6) → now 2027-28 (P: P6) |
| R3 | L2 profit from failure | Everyone thinks the delay only costs India. Actually it created a paying customer: India spent Rs 548 cr on a US private company's flight — it serves Axiom/SpaceX's seat business. | slip (P) → need flight experience (?) → Axiom seat Rs 548 cr (P: LS answer via S7) |
| R4 | L2 / L6 | Everyone thinks Gaganyaan is short of money ("NO MONEY?"). Actually Parliament's committee says ISRO is slow to *spend* the money it has — serves the Finance Ministry's deficit maths when funds lapse. | allocation (P: P7) → slow utilisation (P: P7) → RE cuts (? search only) |
| R5 | L3 hidden controller | Everyone thinks scientists set the date. Actually the 2022 deadline was announced in an Independence Day speech four months before the Cabinet sanctioned the programme — the political calendar set the engineering calendar. | speech 15 Aug 2018 (P: P2) → Cabinet 28 Dec 2018, 40 months (P: P1) → 2027-28 (P: P6) |
| R6 | L3 / L4 | Everyone thinks ISRO tells us when rockets fail. Actually recent failure-analysis reports (PSLV-C61, C62) have not been released — and the human-rated rocket is next. Serves the institution's image. | ISRO used to publish FAC reports (S5) → C61/C62 withheld (S4,S6) → same disclosure regime for Gaganyaan (?) |
| R7 | L4 connected law | Everyone thinks RTI gives you the right to know if a rocket is safe. Actually s.8(1) was used to refuse the Chandrayaan-2 failure report — the same clause can cover a crewed capsule. | RTI s.8(1) refusal 2020 (S5) → applies to HSFC data (?) |
| R8 | L4 | Everyone thinks the 2024 FDI/space-policy changes are about startups. Actually they let private firms take ISRO-built tech while Gaganyaan waits — serves the firms. | FDI amendment Feb 2024 (P: P4 page) → 75 ToT agreements (P: P4 page) → Gaganyaan tech transferred (?) |
| R9 | L5 three worlds | The same delay feeds UPSC coaching (most "explained" videos), private space startups, and foreign seat sellers. | coaching dominance (P: competition.csv) → startups (?) → Axiom (P) |
| R10 | L6 numbers | Everyone says the cost "doubled" (₹9,023 → ₹20,193 cr). Actually the 2024 revision bundles the space station with "additional requirements" for the original programme, so the true overrun on the first three flights is not shown separately — serves the programme's headline. | 9,023 (P: P1) → 20,193 incl. BAS + extra (P: P3,P4) → breakdown of the ₹11,170 cr (? not public?) |
| R11 | L6 numbers | Official answers disagree with themselves: sanctioned "Dec 2018" vs "January 2019"; revised "18 Sep 2024" vs "October 2024". | P1 vs P6; P3 vs P6 (P) |
| R12 | L6 numbers | Four missions "by 2026" (Sept 2024 promise) → zero flown by Dec 2026, yet BAS-1 "by 2028" is still repeated. | P3 → S1 → P5 (P) |
| R13 | L6 / L10 | Everyone blames COVID. Actually ISRO told Parliament the capsule had to be redesigned to fit within its own rocket's lifting capacity. | mass redesign (P: P4) → schedule impact (? size not given) |
| R14 | L7 second-order | A *different* rocket's crash grounded Gaganyaan: PSLV-C61/C62 failures → ISRO in failure-review mode → Gaganyaan vendor inspections stalled. | PSLV failures (S4) → vendor slowdown (S2 anonymous) → G1 slip (S1, reason given = safety checks) |
| R15 | L7 second-order | Everyone blames money. Actually it may be people: 2,383 vacant posts at DoS alongside slow Gaganyaan spending. | vacancies (P: P7) → slow utilisation (P: P7) → **causal link vacancies → Gaganyaan delay (?)** |
| R16 | L7 / L8 | Everyone calls the life-support system "Make in India pride". Actually India built it because buying it abroad "couldn't materialise" — the pride is a fallback. | foreign procurement failed (P: P4) → indigenous ECLSS (P: P6) → longest pole (?) |
| R17 | L8 ego/status | The BAS-2028 / Moon-2040 targets are announced faster than G1 flies — is it a race with China's Tiangong? Must be proven from timing/statements. | targets (P: P5,P6) → rival framing in official statements (?) |
| R18 | L8 | The original 2022 date matched the 75th year of Independence — symbolic, not engineering. | P2 (P) → engineering basis for 2022 (?) |
| R19 | L9 reverse the hero | Everyone celebrates Shubhanshu Shukla. Who paid for that win, and what did the taxpayer get vs a Gaganyaan flight? | Rs 548 cr (S7) → deliverables (?) |
| R20 | L9 | The astronaut-designates have trained for years while the date moves — the human cost of the delay. (Sensitivity: named individuals' careers; only with their own on-record words.) | training since 2020 (?) |
| R21 | L10 insider language | What ISRO writes to Parliament (mass redesign, failed foreign procurement, component shortage) vs what it says on camera ("Gaganyaan not delayed…", ANI clip in competition.csv). | P4,P6 (P) → public statements (P: ANI title seen; need full quote) |
| R22 | L11 Tamil lens | Everyone thinks Gaganyaan is a Sriharikota/Bengaluru story. Actually its service-module engines are tested at Mahendragiri (Tirunelveli) and its escape-system and crew-module structures come from Coimbatore. | P8 (P) → S3 (secondary) → TN suppliers' exposure to slips (?) |
| R23 | L11 + L12 | Tamil youth search for ISRO jobs (job videos 48K–101K views, incl. "Tirunelveli posting" 70K) while 2,383 posts sit vacant. It serves a convenient story: "more money" is an easier ask than fixing recruitment (beneficiary is a system, not a person — hypothesis). "Your" job is the missing part. | P7 (P) → TN recruitment numbers (?) |
| R24 | L12 you-are-the-product | It's your tax and your right to know: a crewed rocket's failure data could be classified away from the people who paid for it. | P3 (P) → S4,S5 → Gaganyaan data policy (?) |

Lens coverage: all 12 used. Unrelated connections: R14 (PSLV failure → human mission), R15/R23 (staff vacancies / job seekers → delay), R3 (US private seat market). Tamil lens: R22, R23.

## Step 3 — Scores (/35) and kills

Criteria: U = Unknown-ness, P = Provability, S = Viewer stakes, H = Hidden controller, D = Demand, T = Tamil edge, V = Visual. Hidden-truth test (PCI Norm 21): does someone have an interest in the public not knowing?

| # | U | P | S | H | D | T | V | Total | Hidden-truth | Verdict / reason |
|---|---|---|---|---|---|---|---|---|---|---|
| **R21+R13** | 4 | 5 | 3 | 3 | 3 | 2 | 4 | **24** | Partial — public but buried | **TOP 1** (merged: the Parliament-vs-camera gap, led by the capsule-mass redesign) |
| **R6+R7+R24** | 4 | 3 | 4 | 4 | 3 | 1 | 4 | **23** | PASS — reports withheld | **TOP 2** (merged: missing failure reports + RTI + your right to know) |
| **R15+R4+R23** | 4 | 4 | 3 | 3 | 3 | 3 | 3 | **23** | Weak — committee report is public; explainer | **TOP 3** (merged: not money, people) — label as explainer unless the causal arrow is proven |
| R22 | 4 | 4 | 2 | 1 | 2 | 5 | 4 | 22 | FAIL | Explainer, no beneficiary; fold into Top 1–3 as the Tamil layer |
| R10 | 4 | 2 | 3 | 3 | 3 | 1 | 4 | 20 | PASS if breakdown is withheld | Rescue candidate; dies if the ₹11,170 cr split is public |
| R5+R18 | 2 | 5 | 2 | 4 | 3 | 1 | 4 | 21 | Weak | Known (announcement widely covered); high political-sensitivity risk |
| R3+R19 | 2 | 4 | 3 | 3 | 4 | 1 | 4 | 21 | Weak | Cost widely reported (Tamil Pokkisham 95K covers Axiom) |
| R14 | 4 | 2 | 2 | 2 | 3 | 2 | 3 | 18 | Partial | Rests on anonymous vendors (S2); keep as a chapter inside Top 2 |
| R16 | 3 | 4 | 2 | 3 | 2 | 1 | 3 | 18 | Weak | Widely reported Dec 2023 (search snippets); chapter inside Top 1 |
| R12 | 3 | 5 | 2 | 2 | 3 | 1 | 3 | 19 | No | Chapter inside Top 1 |
| R2 | 2 | 5 | 2 | 1 | 3 | 1 | 3 | 17 | No | Timeline explainer |
| R1 | 4 | 1 | 2 | 2 | 2 | 2 | 2 | 15 | ? | Milestone-payment mechanics unproven |
| R8 | 3 | 2 | 2 | 3 | 2 | 1 | 2 | 15 | ? | Chain from FDI to Gaganyaan tech is unsourced |
| R17 | 2 | 2 | 2 | 3 | 3 | 1 | 3 | 16 | — | Needs proof of rivalry intent; L8 rule says never assert |
| R11 | 3 | 5 | 1 | 1 | 1 | 1 | 2 | 14 | No | Footnote, not a video |
| R9 | 3 | 2 | 1 | 2 | 2 | 1 | 2 | 13 | No | Observation, not a story |
| R20 | 3 | 1 | 2 | 1 | 3 | 1 | 3 | 14 | — | **KILL** — risks targeting individuals; only with their consent/on-record words |

Kill rules checked: no top angle needs a coordinated plan; none repeats a NOT PROVEN claim; no ≥1M video makes the exact angle (largest overlap: The Wire 123,810 on PSLV failure + chairman, below the 1M bar but see novelty below); none targets a private individual.

### Novelty probe (YouTube, English + Tamil, angle words) — `novelty_probe.csv`
- **Top 1** ("gaganyaan delay", "why gaganyaan delayed", "gaganyaan life support system"): only news clips and small channels — India Today 11,081 (Feb 2027 slip), TheCuriousIndianHQ 300 "Why Is India's Astronaut Mission So Late?", "why india" 0 views "Why Gaganyaan Keeps Getting Delayed". The 942,700 GetsetflySCIENCE video is about the Oct 2023 TV-D1 hold. Tamil: Thanthi TV 840 on the TV-D1 hold. **Gap** for the Parliament-reasons angle (judged by titles; not watched).
- **Top 2** ("isro failure report hidden", "pslv failure report not released", "isro transparency"): The Wire 123,810 "ISRO's Rocket Failure a Major Setback & Its Chairman is Adding to the Problem" (26.9 min, 2026-01-14) — **partly covered in English**; no title links it to Gaganyaan/crew safety; no Tamil video. Step beyond: the human-rated rocket + RTI precedent.
- **Top 3** ("isro vacancies", "gaganyaan budget cost"): only recruitment/job videos (Engineers Wallah 101,381; Indian Jobs Tamil 70,172 "Tirunelveli Posting") and cost comparisons (India Today 3,724). **Gap.**

## Step 4 — Top 3 angles

### 1. "What ISRO told Parliament — and didn't tell you" (24/35) — explainer+ (buried, not hidden)
- **1 Jan vs 8 Jan:** Everyone hears "Gaganyaan is late because safety comes first." Actually ISRO's own written answers to Parliament list a capsule that had to be redesigned to fit its rocket's lifting capacity and a life-support system whose purchase from abroad "couldn't materialise" — reasons rarely said on camera. It serves the programme's public image, which rests on the simpler "safety first" story.
- **Chain:** Promise of crewed flight by 2022 (P1, P2: likely-provable ✔ opened) → written LS answer lists at least five causes incl. orbital-module mass redesign and failed foreign life-support procurement (P4: ✔ opened) → crewed flight now "2027-28" (P6: ✔ opened) → public line "safety / not delayed" (ANI title seen; full quote: unknown) → **how much of the 5-year slip each cause explains (unknown — nobody has published a breakdown).**
- **Why nobody has done it:** see novelty probe; biggest "what went wrong" video (942,700, https://www.youtube.com/watch?v=Ski32e57gwI) is about the 2023 TV-D1 hold, not the programme's admitted causes.
- **Proof plan:** open first (1) the full LS/RS question PDFs behind P4 and P6 on sansad.in / eparlib; (2) ISRO's own Parliament Questions compilations (https://www.isro.gov.in/ParliamentQuestions.html — listed in the method file, not opened here) to build a date-by-date table of every stated reason; (3) the full ANI/press statements of ISRO chiefs for the same dates. **Kills it:** if ISRO's public statements at the time already named the mass redesign and ECLSS procurement failure prominently, there is no gap — downgrade to a plain explainer.
- **Viewer stakes:** "The public story is 'safety first'; Parliament was given a longer list — and the programme you fund is now budgeted at ₹20,193 crore."
- **Risk:** low legal risk (quoting government records); must steelman safety honestly; do not imply lying — "different audiences, different detail".
- **Packaging:** "Why Is Gaganyaan Really Late?" (29 chars — close to ideation.md's existing title; team to decide) · "The Capsule Too Heavy for Its Rocket?" (37) · "What ISRO Told Parliament" (25). Thumbnail: capsule on a weighing scale tipping a rocket; text **"NOT COVID"**.
- **Score:** U4 (Parliament text unread by viewers; no video by title) · P5 (two LS answers opened) · S3 (tax + pride, not daily life) · H3 (system: two audiences) · D3 (news peg Feb 2027; no topic outlier) · T2 (Mahendragiri tests, P8) · V4 (scale/capsule, document close-ups, timeline) = **24**.

### 2. "The failure reports nobody can read" (23/35) — dark (passes hidden-truth test)
- **1 Jan vs 8 Jan:** Everyone thinks ISRO is open when things go wrong. Actually ISRO used to publish its failure-analysis reports, but the last two PSLV failure reports have not been released and an RTI for Chandrayaan-2's report was refused — just as India prepares to put humans on a rocket.
- **Chain:** ISRO historically published FAC reports (S5, secondary: likely-provable from ISRO's own archive pages) → Chandrayaan-2 FAC RTI refused under s.8(1) (S5: likely-provable via the RTI reply) → C61/C62 reports withheld (S4, S6: likely-provable via RTI/Parliament answers) → same rules will govern crewed-flight anomaly data (**unknown** — no policy found).
- **Why nobody has done it:** The Wire 123,810 (https://www.youtube.com/watch?v=p7qXcKxKXbE) covers PSLV failure + leadership; no video ties disclosure to Gaganyaan; nothing in Tamil.
- **Proof plan:** (1) ISRO website pages for past published FAC findings (e.g. GSLV-F10 update page seen in search) — establishes the old norm; (2) Parliament answers on C61/C62 FAC status (sansad.in); (3) file a fresh RTI to DoS (rtionline.gov.in) for the C61 report — the reply itself becomes a primary document. **Kills it:** if the C61/C62 reports or detailed summaries were released before release date, or DoS has published a crewed-flight safety-disclosure policy.
- **Viewer stakes:** "If a rocket carrying Indians has a problem, will you be allowed to know why?"
- **Risk:** medium — names an institution (ISRO/DoS/PMO); frame as disclosure policy, never as cover-up; give DoS right of reply (PCI Norm 34). National-pride backlash risk in comments.
- **Packaging:** "Would You Fly On This Rocket?" (29) · "Where Are ISRO's Failure Reports?" (33) · "Who Decides What You Know?" (26). Thumbnail: sealed file with a rocket silhouette behind tape; text **"STILL SEALED"**
- **Score:** U4 (only partly covered, not linked to crew) · P3 (secondary now; RTI/Parliament can lift to primary) · S4 (lives + right to know) · H4 (an institution controls disclosure, no crime alleged) · D3 · T1 (no Tamil-specific edge yet) · V4 (sealed documents, failure footage, RTI letter) = **23**.

### 3. "It isn't money — it's people" (23/35) — explainer unless the causal arrow is proven
- **1 Jan vs 8 Jan:** Everyone thinks Gaganyaan is late because ISRO is starved of money. Actually Parliament's committee says ISRO spends its Gaganyaan money slowly — while 2,383 posts sit vacant. It serves a convenient story: "more money" is an easier ask than fixing recruitment (beneficiary is a system, not a person — hypothesis).
- **Chain:** Gaganyaan funded at ₹20,193 cr (P3: ✔) → "slow utilization of funds for the Gaganyaan mission" (P7: ✔) → 2,383 vacancies since 2020-21 (P7: ✔) → **vacancies are in the centres building Gaganyaan and cause the slow spend (unknown — the committee does not link them).**
- **Why nobody has done it:** "isro vacancies" returns only job-notification videos (e.g. 101,381, https://www.youtube.com/watch?v=Szwsc7SBeuI); no video connects staffing to the delay.
- **Proof plan:** (1) full 410th report text (sansad.in) for the Department's stated reasons for slow utilisation; (2) Demands for Grants, Dept of Space, 2023-24 to 2026-27 (indiabudget.gov.in): Gaganyaan/HSF BE → RE → Actuals; (3) Parliament answers on vacancies by centre (HSFC, VSSC, LPSC, IPRC). **Kills it:** if Actuals show Gaganyaan funds were fully spent, or vacancies sit in non-technical cadres unrelated to human spaceflight.
- **Viewer stakes:** "ISRO job notices draw big audiences on Tamil job channels (e.g. 70,172 views, https://www.youtube.com/watch?v=uzF3ysPv_Do); the mission those posts serve is waiting." (Demand signal only — not a count of applicants.)
- **Risk:** low legal risk; danger of overclaiming causation — script must say "alongside", not "because", unless research proves it.
- **Packaging:** "Is ISRO Really Short of Money?" (30) · "Who Is Holding Gaganyaan Back?" (30) · "Money Isn't Gaganyaan's Problem?" (32). Thumbnail: stacked rupee bundles next to rows of empty lab chairs; text **"NOT MONEY"**.
- **Score:** U4 (contradicts our own earlier "NO MONEY?" framing and the crowd) · P4 (committee summary opened; budget tables exist) · S3 (jobs, tax) · H3 (system: recruitment, Finance Ministry releases) · D3 · T3 (Mahendragiri/IPRC jobs, Tamil job-video demand) · V3 (budget charts, empty-chair visual) = **23**.

### Every other raw angle
See the Step 3 table above (scores and kill reasons for all 24). Rescue candidates: **R10** (bundled overrun) if research finds the ₹11,170 cr split is not public; **R22** as the Tamil layer for any of the top 3.

## Step 5 — Monitor
See `MONITOR_ideation.md` (labelled SELF-CHECK — not independent; the run author is also the monitor in this test).

## Step 6 — Human pick: PENDING
No angle has been picked. `01_IDEA_BRIEF.md` and `RESEARCH/_test-gaganyaan/claims.csv` were deliberately not created.
