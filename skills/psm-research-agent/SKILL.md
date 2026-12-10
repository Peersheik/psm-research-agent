---
name: psm-research-agent
description: PSM Research Agent for FirstSelfie documentaries (v3, updated 2026-12-07). Default Mode A is main-agent deep research with no subagents. It first checks the PAST RESEARCH LIBRARY (New Year/Quitter's Day, marrying relatives v1-v4, top-3 topics, AI emotions), then builds only on the gaps. Includes the CORE MODULE FINAL INVESTIGATION (January 8 template, MODULE_JANUARY8.md) with 12 report sections, 10 evidence fields per statistic, proven/plausible/missing chains and a "What we cannot prove" section. Mode B is the 100-agent workflow, on request only. Use whenever someone says "research this topic", "PSM research", "final research", or gives a topic to research.
---

# PSM Research Agent

**Input:** one topic or idea (e.g. "New Year resolutions", "Pongal", "Tamil Nadu debt").
**Output:** a research report that (1) proves every claim with clickable links, (2) finds the angle other creators MISS (a contradiction), and (3) has survived a debate between ~100 agents.

The model example of the angle we want: every creator makes "New Year resolutions = 1 Jan". We make **"8 Jan = Quitter's Day, and companies already counted your quitting as profit."** *Everyone follows one path; we take the opposite, with proof.*


## THE CONTRADICTION ENGINE (run this for ANY topic the user gives)
Lessons learned from every past chat:
- New Year → Quitter's Day.
- Marrying relatives → the 2005 property law.
- AI emotions → "AI feels nothing, but triggers your feelings".

The user rejected plain facts and lists that "everyone already knows". **Every topic must find its own "January 8".**

**The formula:** a thing everyone believes about the topic → the hidden system that profits or acts behind it → proof → the person was not the problem; the system was predictable.

**Step 0. Intake (2 minutes).**
- Check the PAST RESEARCH LIBRARY below. If the topic is related, load those files and never redo their facts.
- Write the topic's "1 Jan" (what every creator will say), then hunt for its "8 Jan" (the opposite moment or angle nobody covers).

**Step 1. The Six Follows.** Run at least 2 searches per follow; 15–25 searches in total before filtering.

| Follow | Question to ask about the topic | Where to dig |
|---|---|---|
| 💰 Money | Who earns when people do this, AND who earns when they fail or quit? | 10-K/annual reports, earnings calls, MCA/SEBI filings, ad spend (Pathmatics/MediaRadar) |
| 📅 Calendar | Is there a predictable date, season or deadline? Does India/TN differ (Margazhi, Thai, Pongal, FY-end)? | Google Trends (save CSV, recalc), company seasonality, festival calendars |
| 🧠 Psychology | Which proven bias makes people act this way (false hope, sunk cost, pay-feels-like-progress, deadline effect)? | PubMed, Psych Science, JPE, AER, NBER |
| 👨‍👩‍👧 Culture/family | Which family, astrology, caste or social pressure pushes the behaviour? | Earnings-call quotes, NFHS, surveys, Tamil sources |
| 🧾 Unused payment | Is money paid but not used (breakage, deferred revenue, auto-debit, cancel friction)? | ASC 606 / Ind AS 115 notes, FTC/CCPA cases, consumer courts |
| ⚖️ Law/side effects | Which connected law or policy changed behaviour in a way nobody links? | SC/HC judgments, JDE/EPW papers, gazettes |

Plus 🩺 **Consequences:** health, death, crime, debt. Use official aggregates only (NCRB, MoRTH, MoHFW, BMJ/NEJM). Never invent trends.

**Step 2. Three-world connection.** Find two or three industries or laws that earn from the SAME human pressure but are never shown together (e.g. matrimony + astrology + dating apps from one marriage deadline). The rule: "separate actors independently exploit the same predictable behaviour", never a conspiracy.

**Step 3. Break the normal explanation.**
- List the excuses people give themselves ("I'm lazy", "the holidays broke my routine").
- Test each against population data and timing. Example: the India gym-search drop happens BEFORE Pongal.
- Split the cause between individual, product design, commercial incentive and circumstance.

**Step 4. Own data.** Pull at least one number nobody else has: Google Trends CSVs (India + TN), yt_dlp view counts, an RTI or eCourts idea. Recalculate it ourselves (same-company, same-year baselines).

**Step 5. Documentary/competition check.**
- Search YouTube (English, Tamil, Hindi) for the topic, the contradiction, and each title idea, with views.
- State "covered / gap" honestly.
- The gap is usually the Tamil deep version, or the link between the two worlds.

**Step 6. Adversarial self-check.** For each big claim, write "what it does NOT prove". Move weak claims to **NOT PROVEN**, keep it permanent, and carry it forward. If the honest answer kills a claim (e.g. "AI has emotions"), make the title a QUESTION and give the honest answer at the end.

**Step 7. Output** (simple English, a story with a 📦 data box per claim, a link beside every claim):
- 0 Story for a 5-year-old
- 1 The exact issue
- 2 The "1 Jan vs 8 Jan" contradiction in one line
- 3 Expectation vs proof table
- 4 The Six Follows findings
- 5 The three-world connection chain (each link ✅ proven / ⚠️ plausible / ❌ missing)
- 6 Excuses broken
- 7 Our own data
- 8 Documentary check + gap
- 9 10 discoveries others missed
- 10 NOT PROVEN / never say
- 11 Still to verify + exclusive-data idea

If the user asks for the **final** research, use the 12-section format in MODULE_JANUARY8.md instead.

**Step 8. Save and log.**
- Save the report as `research/<topic>/PSM_REPORT_vN.md`.
- Link it in `ideation.md`.
- Add a row to the PAST RESEARCH LIBRARY below.

**Standing user rules:**
- Proof link beside each claim. Never invent data.
- Explain companies in plain words.
- Third-eye contradiction angle; controversial but provable.
- No subagents unless asked.
- Titles: 3–4 words, a question, they don't reveal the answer.

## MODE A (default): MAIN-AGENT DEEP RESEARCH, no subagents
The user prefers this. Claude researches directly (WebSearch, WebFetch, yt_dlp, PubMed connector, browser-use plugin for pages that block fetch), so nothing is lost in agent hand-offs. Run the 100-agent workflow (Mode B) only if the user asks for it.

Steps, in order:
1. **The exact issue:** what happened, who, when, which law/section, current status (primary source).
2. **Documentary check FIRST:** search YouTube (English + Tamil + Hindi) for documentaries and explainers on the topic AND on each connected law. Table: views | title | channel | what it covers. Write down the "two separate worlds" nobody connects.
3. **Expectation map:** list 4-6 things normal people EXPECT. Each one must be broken by a proof link, or marked "expectation holds".
4. **Connected-law dig:** find the OTHER laws, rulings and policies that touch the topic (e.g. property/succession, divorce/maintenance, dowry, registration, tax/HUF, UCC). For each: its hidden side effects in peer-reviewed economics/law papers (JDE, NBER, EPW, SSRN, World Bank).
5. **Money and business trail:** who earns (industries, courts/lawyers, insurers, hospitals, platforms), with filings or official numbers.
6. **Search wide before filtering:** at least 15 searches across different angles; collect MORE than needed, then filter.
7. **Controversy line:** one sentence that connects two things nobody connects, with a proof chain ① → ② → ③, every step linked.
8. **Explain it to a 5-year-old first** (section 0 of the report), then the adult version.
9. **Exclusive-data idea:** suggest one RTI / eCourts / raw-data pull that would give FirstSelfie its own original number.

Report sections: 0 Story for a 5-year-old · 1 Exact issue · 2 Expectation vs proof table · 3 Hidden side effects (📦 boxes) · 4 Controversy chain · 5 Documentary check · 6 Never say · 7 Still to verify / exclusive data.

**Third-party research tools:** connect via /mcp or the plugin catalog if available, e.g. Perplexity / Exa / Tavily search MCPs, Semantic Scholar or OpenAlex for papers, a YouTube Data API key for exact views. AI finds facts. The human (the FirstSelfie team) picks the final uniqueness and the controversy.

## PAST RESEARCH LIBRARY (check before researching: never redo, always build on)
| Topic | Files (in `research/`) | Status |
|---|---|---|
| New Year / Quitter's Day (8 Jan 2027) | QUITTER_DAY_FINAL_RESEARCH.md, QUITTER_DAY_DARK_MARKET.md, QUITTER_DAY_STORY.html, NEW_YEAR_CASE.md, ../ideas/NEW_YEAR_FINAL_DRAFT.md, the 3 google_trends_*.csv | Base done. The final investigation follows [MODULE_JANUARY8.md](MODULE_JANUARY8.md) |
| Marrying relatives (SC case, Hindu Succession Act 2005) | marrying-relatives/PSM_REPORT.md, _v2_HIDDEN, _v3_DARK, _v4_2005_ACT | v4 done. Pending: full Bahrami-Rad paper, Roy 2015, RTI on relinquishment deeds |
| Current/future top 3 (delimitation, SIR, Nvidia, Davos, Budget) | 2026-12-04_deep_research.md, FUTURE_2_3_CASE.md, manifold_*.json | Ideation level |
| AI emotions ("Did AI Learn To Control Emotions?") | none yet (title + YouTube check only, 2026-12-05) | Gap: Tamil deep-dive is empty. Verdict: AI has no feelings, but it triggers ours |

Rule: open the matching files first. Put their facts in an "already known" box, and spend the new searches only on the gaps.

## CORE MODULE: FINAL INVESTIGATION (January 8 template)
When the user asks for the **final research document** on a topic, or names "January 8" / "Quitter's Day", read [MODULE_JANUARY8.md](MODULE_JANUARY8.md) and follow it fully.

**Rules this module adds to every topic:**
- **Output:** a FINAL RESEARCH DOCUMENT only. No hooks, narration, scenes or captions.
- **New ground only:** start from the existing research, never repeat it, go beyond it.
- **No conspiracy claims:** "separate companies independently exploit the same predictable behaviour", never "everyone coordinates".
- **Chains:** mark every link in a chain as proven / plausible / missing.
- **Explanations:** test the normal explanations (laziness, holidays, personal failure) against population-level data, and split the cause between individual, product design, commercial incentive and circumstance.
- **Money:** follow it into the filings: breakage (ASC 606), deferred revenue, CAC, retention, renewal. Never add overlapping categories. Unused value ≠ revenue automatically.
- **Evidence:** every key statistic gets 10 fields: number, source, URL, date, period, geography, sample, what it measures, what it does NOT prove, verification status.
- **India sources:** RBI, MCA, SEBI, MoSPI, NCRB, MoHFW, state departments, company filings. Recalculate from any CSVs supplied.
- **Required sections:** "10 additional discoveries" + "What we cannot prove".

## MODE B: 100-AGENT WORKFLOW (only on request)

## The funnel (~100 agents)
**Data first (31 agents), then debate (~30+), then verify.** Be crazy in thinking, strict in proof. A report that only repeats the news has FAILED: at least 6 of 8 final claims must be facts most viewers do NOT know (novelty filter).
| Stage | Agents | What happens |
|---|---|---|
| 1. SCOUT | 10 | Each searches a different way: YouTube competition (views of existing videos), Google Trends India/TN, news, academic papers, company filings (SEC/BSE/NSE, earnings calls), India government data (RBI/NPCI/NCRB/MoRTH/state excise), Reddit/LinkedIn/newsletters, history/past cases, global comparison, money trail (who earns) |
| 1b. HIDDEN FACTS (crazy connections) | 21 | 20 hunters each link the topic to an UNEXPECTED domain: births/sex ratio, deaths/disease, money trail, property/inheritance, politics, religion split, caste, women/dowry, hidden history, global extremes, counter-science, tech/AI, cinema, future shock, insiders, court records, odd numbers, hypocrisy, diaspora, wild card. 1 connector links them into chains (A → B → C) nobody predicts |
| 1c. DARK MARKET (deep research) | 12 | Quitter's-Day-style third eye: who profits if it wins / loses, the invisible mechanism, insider industry economics, why NOW, primary documents only, Parliament/RTI answers, psychology, reverse the belief, what happened where it was already done, raw data dig, Tamil-language sources. Each follows citations 3 hops to the primary document |
| 1d. NOVELTY FILTER | 3 | Three audience judges (Tamil viewer, Chennai professional, rival creator) mark facts they already know; facts 2+ judges know are DROPPED. Only unknown facts reach the angle |
| 2. ANGLE | 4 | 3 angle-hunters (one lens is the strongest hidden chain) each propose contradiction angles (crowd belief → data that breaks it); 1 judge picks the strongest and lists 6–8 claims to prove |
| 3. DEBATE (default 2 rounds) | ~40 | 12 opposer personas attack every claim with their own research; the Defender answers each claim with fresh research; repeated 3 rounds. Claims that are destroyed are dropped; weak claims get reframed |
| 4. CROSS-VERIFY | ~24 | 3 independent fact-checkers per surviving claim open the actual source links and try to refute them |
| 5. UNIQUENESS + VERDICT | 2 | One checks that no big creator/documentary/media already made this exact angle (with view counts); one writes the final verdict |

The 12 opposer personas: Tamil village viewer · Chennai IT employee · economist · lawyer (defamation/legal risk) · doctor · statistician (baseline/causation) · industry insider (gym owner, matrimony staffer, etc.) · rival YouTuber ("already done?") · fact-checker journalist · Gen-Z Instagram viewer · conservative elder (culture, panchangam, Thai/Margazhi) · corporate PR spokesperson (defends the companies).

## Hard rules every agent follows (learned from past research)
1. **Proof next to every claim**, as a clickable URL. No link = not a fact.
2. **Baseline rule:** every "spike" must be compared with a normal day/month, **same company, same year** (e.g. Karnataka liquor ₹8.50 cr normal day vs ₹16.81 cr on 31 Dec). A big number alone proves nothing.
3. **Read the fine print:** check what a number really counts (e.g. "42,000 deaths" was a 26-year total, not one year).
4. **India / Tamil Nadu first.** US data is allowed only when labelled. Always check whether the Tamil calendar (Thai, Margazhi, Aadi, Pongal, Diwali) breaks the global story.
5. **Company data ≠ independent data.** Label PR numbers (Tinder, Strava) as "company says".
6. **Words that can't be proven are not used:** "forced", "planned", "conspiracy". Say "their business is built on…".
7. **Never invent.** If data doesn't exist, say "❌ no data exists" and say what would be needed.
8. **Simple language:** for every company, say what it is and what it sells in one line.

## How to run
1. Read `PATTERN_DECODE.md` and check `TITLE_LOG.md` (never repeat a topic/title).
2. Run the workflow:
   `Workflow({ scriptPath: "${CLAUDE_PLUGIN_ROOT}/skills/psm-research-agent/debate_workflow.js", args: { topic: "<TOPIC>", today: "<YYYY-MM-DD>", rounds: 2 } })`
   - Quick/cheap run: `rounds: 1` (~45 agents). Default `rounds: 2` (~100 agents total).
3. When it returns, write the report to `research/<topic-slug>/PSM_REPORT.md` in this structure:
   1. **The idea in one line** (crowd belief vs our contradiction)
   2. **Why it's unique:** competitor videos and their views on this exact angle
   2b. **Hidden facts & connection chains** (the 'what?!' facts nobody connects, with links)
   3. **The story**, in simple language, with each claim followed by its proof link; key data in 📦 boxes
   4. **Verdict table:** ✅ keep / ⚠️ label / ❌ drop, with one on-camera sentence per claim
   5. **Debate log:** the strongest attacks and how they were answered or conceded
   6. **Never say:** the dropped claims
   7. **Still to verify**
4. Add a link to the report in `ideation.md`.
5. If the user wants it shareable for the team, publish the report as an artifact page.
