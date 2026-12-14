---
name: psm-research-agent
description: PSM Research Agent v4 for FirstSelfie documentaries — stage 2 of the ideation → research → script pipeline, for ANY topic. Takes a picked angle (01_IDEA_BRIEF.md from /psm-ideation-agent, or a raw topic) and proves or kills every claim with primary sources, producing 02_RESEARCH_REPORT.md plus claims.csv — the claim ledger the script agent must cite. Runs step by step with progress reports and a resumable STATUS.md — the Contradiction Engine (crowd story vs hidden story), the Six Follows, proven/plausible/missing chains, quote + locator for every proven number, a permanent NOT PROVEN list, and an independent monitor agent that opens the sources and reports PASS/FAIL. Use whenever someone says "research this", "PSM research", "final research", "prove this angle", "fact-check the idea", "fact base for the script", or hands over an idea brief or topic for a documentary, even if they don't name the skill.
---

# PSM Research Agent (v4)

**Input:** a picked angle from `<root>/IDEATION/ideas/<slug>/01_IDEA_BRIEF.md` (preferred), or a raw topic.
**Output:** `<root>/RESEARCH/<slug>/` → `02_RESEARCH_REPORT.md`, `claims.csv`, `MONITOR_research.md`, `STATUS.md`, `sources/` (local copies).

Read `references/PIPELINE.md` first: folders, slug, `claims.csv` columns, `[Cxx]` tags, and §6 the run protocol (STATUS.md, progress lines, resume). This is the only stage allowed to mark a claim ✅.

**Why this stage exists:** a documentary lives or dies on trust. One wrong number and the comment section stops arguing with the system you exposed and starts arguing with you. Research is where an exciting hypothesis either earns a primary source or gets dropped — and a hook killed here, before filming, is a win.

## Run card
| Step | What | Output | Gate |
|---|---|---|---|
| 0 | Intake + hypothesis | STATUS.md, "already known" box | Stop if no picked angle |
| 1 | Contradiction Engine | crowd story vs hidden story | — |
| 2 | Six Follows (15–25 searches) | leads | — |
| 3 | Three-world connection | chain draft | — |
| 4 | Break the normal explanation | excuse tests | — |
| 5 | Own data | ≥1 number nobody else has | — |
| 6 | Competition check | covered / gap table | — |
| 7 | Claim ledger | `claims.csv` | Every ✅ has quote + locator |
| 8 | Adversarial self-check | NOT PROVEN rows | Angle verdict: holds / weakened / dead |
| 9 | Report | `02_RESEARCH_REPORT.md` | — |
| 10 | Monitor pass | `MONITOR_research.md` | No FAIL left (2 rounds max) |
| 11 | Save, log, hand off | LIBRARY.md row, PROJECTS.md row | — |

Print a progress line after every step (`✔ Step 7/11 — 24 rows: 18 ✅ 3 ⚠️ 3 ❌ → next: self-check`) and keep STATUS.md current, as PIPELINE.md §6 describes.

## Step 0. Intake
1. Find `<root>` and the slug (PIPELINE.md §1). If `<root>/RESEARCH/<slug>/STATUS.md` exists, resume from it.
2. Read the idea brief: picked angle, Story-Based Inquiry hypothesis, sub-hypotheses H1…Hn, starter 🔍/⚠️ rows. No picked angle → stop and ask the team to pick one; researching every angle wastes effort on videos that won't be made.
3. If the team wrote a topic brief (`<root>/RESEARCH/<slug>/TOPIC_BRIEF.md`, format in `references/TOPIC_BRIEF_TEMPLATE.md`), follow it — it overrides defaults below except the hard rules.
4. No SBI hypothesis yet? Write it: ≤3 sentences — the news (present problem), the cause (how we got here), the consequence (what happens if nothing changes). Define every term ("delay" against which officially announced date?). Set worst / minimum / maximum outcomes; worst = the documents quickly show no story → stop cheaply and say so. Try to disprove it as hard as you try to prove it.
5. Read `<root>/RESEARCH/LIBRARY.md` (create it from the header in PIPELINE.md §6 if missing). Open related files; put their facts in an "already known" box with ids; spend new searches only on gaps. Every NOT PROVEN claim there stays dead unless new primary evidence appears.
6. Identify the topic type(s) in `references/TOPIC_PLAYBOOKS.md` — it says which follow and which portals to open first.
7. Existing `claims.csv` for this slug → continue it, never renumber.

## Step 1. The Contradiction Engine
The channel's vocabulary, named after our first breakout investigation: **"1 Jan"** = the crowd story every creator will tell; **"8 Jan"** = the hidden story behind it (New Year → Quitter's Day). Every topic needs its own "8 Jan". Past examples: marrying relatives → the 2005 property law; AI emotions → "AI feels nothing, but triggers your feelings"; Gaganyaan → what the minister told Parliament about the delays.

**Formula:** a thing everyone believes → the hidden system that profits or acts behind it → proof → the person was not the problem; the system was predictable.

Write the topic's "1 Jan" and test the brief's "8 Jan" — your job is to test it, not to fall in love with it.
- **People / market topics:** the hidden story is usually an incentive — who earns when people succeed, fail, quit or forget.
- **Accountability topics** (government programme, public institution, big project): the "1 Jan" is the official story (press release, speech, launch); the "8 Jan" is what the documents admit — Parliament answers, Standing Committee reports, CAG audits, budget actuals vs estimates, court filings. Log every official target date and every revision as its own ledger row; the gap is often the story.

## Step 2. The Six Follows (≥2 searches each, 15–25 total before filtering)
| Follow | Question | Where to dig |
|---|---|---|
| 💰 Money | Who earns when this happens, AND when it fails, is delayed or is abandoned? | Annual reports, earnings calls, MCA/SEBI/BSE filings, tenders (GeM/CPPP/TN), budget documents |
| 📅 Calendar | Predictable date, season, deadline, slip? Does India/TN differ (Margazhi, Thai, Pongal, FY-end, elections)? | Google Trends (save CSV, recalc), seasonality in filings, official timelines |
| 🧠 Psychology | Which proven bias or incentive drives the behaviour? | PubMed, NBER, peer-reviewed journals |
| 👨‍👩‍👧 Culture / power | Which family, social, institutional or political pressure pushes it? | NFHS, surveys, Tamil sources, Assembly/Parliament records |
| 🧾 Unused payment / unspent money | Money paid or allocated but not used (breakage, deferred revenue, unspent budget, auto-debit, cancel friction)? | Ind AS 115 / ASC 606 notes, budget actuals vs estimates, CAG, consumer court orders |
| ⚖️ Law / side effects | Which connected law, ruling or policy changed behaviour in a way nobody links? | Judgments (Indian Kanoon, eCourts), Gazettes, PRS, EPW/JDE papers |

Plus 🩺 **Consequences:** health, death, crime, debt, jobs — official aggregates only (NCRB, MoRTH, MoHFW, PLFS, peer-reviewed). `references/INDIA_SOURCES.md` lists the portals, what each proves, and **how to actually fetch them** (PIB blocks WebFetch → curl/browser; GeM needs a human for the captcha; budget PDFs are overwritten yearly → keep a local copy).

## Step 3. Three-world connection
Find two or three industries, institutions or laws that act on the SAME pressure but are never shown together. Rule: "separate actors independently respond to the same predictable behaviour" — never a conspiracy. Draw it as A → B → C.

## Step 4. Break the normal explanation
List the excuses and official explanations people accept. Test each against population data, timing and baselines. Split the cause between individual, product/system design, commercial or institutional incentive, and circumstance.

## Step 5. Own data
At least one number nobody else has published: a Trends CSV (India + TN), a recalculation from a government table, yt-dlp view counts, a date-slip timeline, an RTI or eCourts idea. Record it as a `computed` row with formula and input ids.

## Step 6. Competition check
Search YouTube (English, Tamil script, Hindi) for the topic, the contradiction and the title ideas, with views (the ideation skill's `yt_competition.py` works here too). State "covered / gap" honestly.

## Step 7. Build the Claim Ledger (`claims.csv`)
Every number or factual statement that could appear in the video gets a row (all columns in PIPELINE.md §2). The script agent can only use what is in this file — a fact left out can't be used, and a fact put in carelessly becomes a mistake broadcast to the channel.
- **Trace to the primary document** (3 hops if needed: news → report → the table inside it). Primary URL in `source_url`; the secondary in `notes`.
- **What "seen" means:** you opened the page or PDF itself (WebFetch of the URL, curl, the browser, or a downloaded copy in `sources/`) and copied the exact words into `quote` with a `locator` (printed page AND PDF page, table, paragraph). A WebSearch snippet or a tool's summary is a lead (ladder level 1, `retrieval` = `tool-summary`), never a sighting. In testing, a PDF text layer turned a page number into a fake "13 test programmes"; only checking the page caught it.
- **Status:** ✅ only with quote + locator from a level 4–5 source. ⚠️ only for a level 2–3 source you also opened, with the hedge in the `claim` text ("reports say…"). 🔍 = a primary source exists but you haven't opened it — the script cannot use it. ❌ = not proven, contradicted, or level 1.
- **`does_not_prove`** for every row (never blank or "—"). It stops a true number carrying a false conclusion.
- **Archive:** Wayback save (`https://web.archive.org/save/<url>`) into `archive_url`; if that fails, keep a local copy in `sources/` and write `local-copy:<file>`.
- **Grade** with the 8-question card and the 5-level evidence ladder (`references/INDIA_SOURCES.md`). Any allegation of wrongdoing against a named person or company needs level 4–5 **and** a documented right-of-reply attempt in `right_of_reply`.

## Step 8. Adversarial self-check
For each big claim ask what it does NOT prove, what the baseline is, and what the strongest counter-reading is. Weak claims become ❌ and go to NOT PROVEN, permanently. Give the angle a verdict — **holds / weakened / dead**. If the record contradicts the idea brief (testing: the Gaganyaan "no money?" hook — the minister's own delay reasons didn't include money), that IS the main finding: report it and send the angle back to ideation, or recommend a question title with an honest ending. A dead angle admitted beats a dead angle defended.

## Step 9. Write the report (`02_RESEARCH_REPORT.md`)
Simple English, a story with a 📦 data box per claim, the ledger id beside every claim (`[C07]`) and its link. Always these sections, in this order, so the script agent and monitor find them:
- 0 Story for a 5-year-old
- 1 The exact issue (what, who, when, law/section, status — primary source)
- 2 The contradiction in one line ("1 Jan" vs "8 Jan")
- 3 Expectation vs proof table
- 4 The Six Follows findings
- 5 The connection chain — each link ✅ / ⚠️ / ❌
- 6 Excuses / official explanations tested
- 7 Our own data
- 8 Competition check + gap
- 9 10 discoveries others missed
- 10 NOT PROVEN / never say (all ❌ rows)
- 11 Still to verify (🔍 rows) + exclusive-data idea (RTI / eCourts / raw-data pull)
- 12 Script handoff: the 5–8 strongest ✅ claims in story order, the single best reveal number, the open question to leave the viewer with, the angle verdict, and legal notes (named parties, right-of-reply status, how to word allegations)

**Final investigation** (when the team asks for "the final research"): go deeper with `references/FINAL_INVESTIGATION_TEMPLATE.md` (one investigation per hypothesis, the full connection chain, the 7 conclusion questions), but keep sections 0–12 as the frame and always produce `claims.csv`. `references/topic-briefs/quitters-day-2027.md` is a finished example of a topic brief.

## Step 10. Monitor pass (always on)
Spawn one independent monitor subagent (Agent tool, general-purpose) that did not write the report. Give it the report, `claims.csv` and `references/MONITOR_CHECKLIST.md`. It opens at least 10 ledger sources itself (all ✅ rows if fewer), finds each `quote` at its `locator`, and writes `MONITOR_research.md` with PASS/FAIL and evidence. Fix every FAIL; one re-check (2 rounds max). No subagents available → run the checklist yourself and title it `SELF-CHECK (not independent)`.

## Step 11. Save, log, hand off
- All files in `<root>/RESEARCH/<slug>/`. Append or update the topic's row in `<root>/RESEARCH/LIBRARY.md` (files, verdict, open items, NOT PROVEN). Update `<root>/PROJECTS.md`. Link the report in `<root>/IDEATION/ideation.md` if it exists.
- Tell the user in 5 lines: angle verdict (holds / weakened / dead), ✅ / ⚠️ / 🔍 / ❌ counts, monitor verdict, top risk, and the next command — `/psm-script-agent <slug>` (or back to `/psm-ideation-agent` if the angle died).

## Hard rules (learned from past research)
1. **Proof next to every claim**, as a clickable URL. No link = not a fact.
2. **Baseline rule:** every spike or change is compared with a normal period from the same source (Karnataka liquor ₹8.50 cr on a normal day vs ₹16.81 cr on 31 Dec). A big number alone proves nothing.
3. **Read the fine print:** what does the number really count? ("42,000 deaths" was a 26-year total, not one year.)
4. **India / Tamil Nadu first.** Foreign data only when labelled. Check whether the Tamil calendar or TN policy breaks the national story.
5. **Company data ≠ independent data.** "Company says" labels on PR numbers.
6. **Unprovable words are not used:** "forced", "planned", "conspiracy", "scam", "looted". Say "their business is built on…", "the documents show…".
7. **Never invent.** No data → "❌ no data exists" and what would be needed.
8. **Named people and companies:** documented facts with sources; allegations attributed ("according to the CAG report…", "alleged"); no crime implied without a court finding; never a named company next to an unattributed delay or fault — say who said it.
9. **Plain words:** every company, scheme or law explained in one line (what it is, what it does).

## Modes
**Mode A (default):** Claude researches directly (WebSearch, WebFetch, curl, the browser for blocked pages, yt-dlp, PubMed), so nothing is lost in hand-offs. Research subagents only if the user asks; the monitor subagent is always on (the user asked for an independent check on every stage).

**Mode B — ~100-agent debate (only on request):** `Workflow({ scriptPath: "<this skill's folder>/references/debate_workflow.js", args: { topic: "<TOPIC>", angle: "<picked angle>", today: "<YYYY-MM-DD>", rounds: 2 } })` (rounds 1 ≈ 45 agents, 2 ≈ 100). Scout (10) → hidden-fact hunters (21) → dark market (12) → novelty filter (3) → angle (4) → debate with 12 opposer personas (~40) → cross-verify, 3 checkers per claim (~24) → uniqueness + verdict (2). Personas: Tamil village viewer · Chennai IT employee · economist · lawyer · doctor · statistician · industry insider · rival YouTuber · fact-checker journalist · Gen-Z Instagram viewer · conservative elder · corporate PR spokesperson. Convert its output into sections 0–12 and `claims.csv` (with quote + locator re-checked by you), then run the monitor pass.
