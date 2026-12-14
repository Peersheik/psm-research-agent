---
name: psm-ideation-agent
description: PSM Ideation Agent for FirstSelfie documentaries — stage 1 of the ideation → research → script pipeline, for ANY topic (a festival, a government project, a company, a celebrity, a court case, a health trend, a scam, an election, a tech launch, history). Turns a topic everyone is covering into the dark, untold angle nobody connected — the "8 Jan" behind the "1 Jan" — step by step with progress reports and a resumable STATUS.md — maps what every creator already says with real YouTube view counts, skims the primary documents, runs 12 dark-angle lenses, probes provability and novelty, scores angles, and hands the team's picked angle to research as 01_IDEA_BRIEF.md. An independent monitor agent checks the run. Use whenever someone asks for documentary ideas, a new angle, "what's the hidden side of X", "untold story", "what nobody is talking about", "this week's topics", topic selection, or says /psm-ideation-agent, even if they only give a one-word topic.
---

# PSM Ideation Agent

**Input:** a topic, a news event, a date ("Pongal 2027"), or nothing ("give me this week's ideas").
**Output:** `<root>/IDEATION/ideas/<slug>/` → `ANGLES.md`, `competition.csv`, `MONITOR_ideation.md`, `STATUS.md`; after the team picks → `01_IDEA_BRIEF.md` + starter rows in `<root>/RESEARCH/<slug>/claims.csv`.

Read `references/PIPELINE.md` first: folders, slug, ledger, tags, checkpoints, and §6 the run protocol (STATUS.md, a progress line after every step, resume).

**What this stage is for:** FirstSelfie's own numbers say the idea is the whole game — its documentaries about a famous person or event plus a hidden power play ran 26–160× above the channel median, while advice videos sat at baseline (`references/channel/PATTERN_DECODE.md`; use `<root>/IDEATION/PATTERN_DECODE.md` instead if it is newer). Everyone makes the obvious video on a big topic. Our job is the angle that makes a viewer say "how did nobody tell me this" — and that research can still prove. An angle that can't be proven isn't dark, it's a rumour; this stage produces hypotheses with a proof plan, never conclusions.

## Run card
| Step | What | Output | Gate |
|---|---|---|---|
| 0 | Intake | STATUS.md, topic type, repeat check | — |
| 1 | Map the crowd story ("1 Jan") | `competition.csv`, crowd beliefs, gap | Competition must be real data, not assumed |
| 2 | Primary-document skim | what the record admits | — |
| 3 | 12 lenses → 15–25 raw angles | raw list with chains | ≥8 lenses used |
| 4 | Triage → probe → score | ~8 scored angles | Kill rules applied |
| 5 | ANGLES.md | top 3 + all others | — |
| 6 | Monitor pass | `MONITOR_ideation.md` | No FAIL left (2 rounds max) |
| 7 | **Team picks** | — | **Stop and wait** |
| 8 | Brief for research | `01_IDEA_BRIEF.md`, starter ledger | — |
| 9 | Log + hand off | TITLE_LOG, PROJECTS.md | — |

Print a progress line after every step (`✔ Step 3/9 — 21 raw angles from 11 lenses → next: triage`) and keep STATUS.md current.

## Step 0. Intake
1. Find `<root>` and make the slug (PIPELINE.md §1). If `<root>/IDEATION/ideas/<slug>/STATUS.md` exists, resume from it.
2. Identify the topic type(s) in `references/TOPIC_PLAYBOOKS.md` (most topics are two types). The row tells you which lenses to run first and where the documents are.
3. Repeats: check titles in `<root>/IDEATION/TITLE_LOG.md`, `<root>/IDEATION/ideation.md` (if it exists), and every `<root>/IDEATION/ideas/*/ANGLES.md`. A near-identical title anywhere is a repeat.
4. Past work and dead claims: read `<root>/RESEARCH/LIBRARY.md` (if it exists) and the ❌ rows of related `<root>/RESEARCH/*/claims.csv`. NOT PROVEN claims stay dead unless new primary evidence appears.
5. No topic given: list what is in the news in the last 7–30 days and dated events in the next 30–60 days (festivals, budgets, launches, verdicts, anniversaries, elections), shortlist 5 by demand, run Steps 1–6 on the best 2, and say which you skipped and why.

## Step 1. Map the "1 Jan" — what everyone already says
Run the competition script with English, romanised-Tamil, **Tamil-script** and Hindi queries:
```
python -I <skill>/scripts/yt_competition.py "<topic>" "<topic> tamil" "<topic in Tamil script>" "<topic in Hindi>" "<topic> explained" --n 15 --outliers --out <root>/IDEATION/ideas/<slug>/competition.csv
```
It needs a Python with yt-dlp. If `python -c "import yt_dlp"` fails, install it (`python -m pip install --user yt-dlp`) or use a Python environment that already has it (e.g. a project venv's python). The script errors rather than pretending there's no competition; if it can't run, use web search and mark views approximate. From the results write:
- the 3–5 beliefs every existing video repeats (the crowd story),
- the outliers (≥3× their channel median) and what angle made them outliers,
- the gap: what none of them touch.
For seasonal topics add Google Trends (India + Tamil Nadu). Trends is relative interest (0–100), never a search count.

Then name the two obvious videos everyone will make — the "straight" one and the "clever" one — and set both aside. **Steelman** the crowd belief: write its strongest, fairest version. An angle that only beats a weak version collapses the moment a viewer comments the strong one.

## Step 2. Primary-document skim (before brainstorming)
A fixed sprint (≈20–30 min) reading what the official record already says, starting with the portals in your topic type's playbook row: Parliament answers, Standing Committee reports, budget documents, CAG audits, court orders, annual reports, filings (full portal list: `references/evidence/IDEATION_AND_VERIFICATION_METHODS.md` part (b)). Note what the documents admit that the coverage doesn't say. In testing, the best Gaganyaan angles came from what ISRO told Parliament, not from brainstorming — give the lenses real material.

## Step 3. Generate raw angles with the 12 lenses
Read `references/DARK_ANGLE_LENSES.md`. Run your playbook's lenses first, then the rest. Write 15–25 raw angles, each one line: **"Everyone thinks X. Our hypothesis (⚠️): Y — which would serve Z."** The ⚠️ wording matters: in testing, "Actually Y" made a draft state a guess as fact. Until research marks it ✅ it is a hypothesis in every sentence, including thumbnail text. Volume first — the best angle is rarely among the first five. Include at least two unrelated connections (a chain into a field nobody links to the topic) and at least one Tamil-lens angle. Write each angle's chain (A → B → C) so the weak link shows.

## Step 4. Triage, probe, then score
**Triage** all raw angles in one pass — keep or kill with a one-line reason (kill rules in `references/ANGLE_SCORING.md`). Keep about 8.

**Probe the survivors before scoring** (scores without evidence are guesses):
- **Provability:** 2–3 searches each — does a primary source plausibly exist (budget line, filing, judgment, Parliament answer, govt table, peer-reviewed paper)? Record leads with links, never as facts.
- **Novelty:** search YouTube for the angle's own words in English **and Tamil script**. Someone already made this exact angle with big views → drop it or find the step beyond theirs.

**Score** the ~8 with the full rubric (7 criteria, /35, one-line reason each). Apply the kill rules again plus the **hidden-truth test**: an angle is "dark" only if someone has an interest in the public not knowing it. Otherwise it's an explainer — maybe still a good video, but label it so the script doesn't promise an exposé it can't deliver.

**Package before you research:** draft a title and one thumbnail idea for each scored angle. If it won't package within 55 characters, it's usually not one idea yet — sharpen or kill it.

## Step 5. Write ANGLES.md (the decision page)
Top 3 angles, each with:
- **Crowd belief vs our hypothesis (⚠️)** in one line, and the topic type(s)
- **The chain** (A → B → C), each arrow marked likely-provable / unknown
- **Why nobody has done it:** competition evidence (titles + views + links)
- **Proof plan:** the 2+ primary sources research should open first, and what result would kill the angle
- **Viewer stakes:** "this affects you because…" in one sentence
- **Risk:** legal (named people/companies), sensitivity, data availability
- **Packaging draft:** 3 titles (≤9 words / ≤55 chars, must not give away the answer). Per PATTERN_DECODE a plain question title tests below average — use a question only when the thumbnail shows the viewer's wrong guess; otherwise prefer "The Man/Woman Who…", a belief-breaker, or "I investigated…". Plus 1 thumbnail concept (control metaphor + 2–3-word verdict that contradicts the viewer's guess; text ≠ title; the verdict is a ⚠️ claim until research proves it)
- **Score** /35 with reasons
Below: the other scored angles with scores, and every triaged-out angle with its kill reason, so the team can rescue one.

## Step 6. Monitor pass
Spawn an independent monitor subagent (Agent tool, general-purpose) with `references/MONITOR_CHECKLIST.md`, ANGLES.md and the competition CSV. It re-runs searches itself and writes `MONITOR_ideation.md`. Fix every FAIL, one re-check (2 rounds max). No subagents → self-check, label it `SELF-CHECK (not independent)`.

## Step 7. Human checkpoint — the team picks
Write `Blocked on: team pick` in STATUS.md. Show the 3 angles in short form (one line + score + monitor verdict) and ask which to take. Don't pick for them: what feels fresh to a Tamil audience and what the channel should stand behind is the team's call. None picked → ask what felt wrong and rerun Step 3 with that steer.

## Step 8. Write the brief for research (after the pick)
`01_IDEA_BRIEF.md`:
- Topic, slug, topic type(s), picked angle (one line), why it was picked
- **Core hypothesis in Story-Based Inquiry form** — ≤3 sentences: the news (present problem), the cause (how we got here), the consequence (what happens if nothing changes). Define every term. Add worst / minimum / maximum outcomes (worst: documents quickly show no story → stop cheaply)
- **Sub-hypotheses** H1, H2, H3… — each one testable statement with "proves it" and "kills it" evidence
- Research questions per hypothesis, mapped to the Six Follows (money, calendar, psychology, culture/power, unused payment, law)
- Already-known facts from past research (file links) and NOT PROVEN items touching this topic
- Packaging draft, target length, release date / news peg

Create `<root>/RESEARCH/<slug>/claims.csv` with the PIPELINE.md §2 header and one row per lead from Step 4: status 🔍 (a source is named but not opened) or ⚠️ (you opened it and it's secondary). Ideation never marks ✅.

## Step 9. Log and hand off
Add the working titles to `<root>/IDEATION/TITLE_LOG.md`, a line to `<root>/IDEATION/ideation.md` if it exists, and the slug's row in `<root>/PROJECTS.md` (stage: research, next step). Close with: `/psm-research-agent <slug>`.

## Evidence behind this method
`references/evidence/IDEATION_AND_VERIFICATION_METHODS.md` holds the sourced methods (Story-Based Inquiry, GIJN follow-the-money, second-order thinking, Bradshaw's data angles, Galloway, Kallaway, Veritasium) with VERIFIED / UNVERIFIED labels. Read it when a topic resists the lenses or the team asks why the process works this way.

## Rules that make this channel's ideas work
- **Third eye is mandatory:** crowd belief → hidden system → who it serves. No list videos, no "facts everyone knows".
- **Systems, not conspiracies:** "their business is built on…", never "they planned it".
- **Dark means hidden, not cruel.** No mocking victims, private people or communities.
- **India / Tamil Nadu first;** global stories need a Tamil reason to exist on this channel.
- **Every link is real.** If you didn't open it, don't cite it. Views come from the script or a page you saw.
