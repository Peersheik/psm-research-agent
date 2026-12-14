---
name: psm-script-agent
description: PSM Script Agent for FirstSelfie documentaries — stage 3 of the ideation → research → script pipeline, for ANY topic, run step by step with progress reports and a resumable STATUS.md. Writes a cinematic, question-driven Tamil-first documentary script with the FS-9 framework (KK Create's in-the-place opening, Professor of How's flash-forward-then-rewind, Think School's number ladder, Aevy's promise-and-callback, Veritasium's misconception-first, FirstSelfie's own number-shock hook, black-screen reveal beats), where every fact carries a [Cxx] tag from the research claim ledger. Then runs a verify gate (tag checker, meaning audit, legal read) and an independent monitor agent before the script is final. Use whenever someone asks to write, rewrite, tighten or verify a documentary script, voiceover, hook or narration for FirstSelfie, says /psm-script-agent, or hands over a research report or claims.csv, even if they only say "make the script".
---

# PSM Script Agent

**Input:** a slug with research done: `<root>/RESEARCH/<slug>/02_RESEARCH_REPORT.md` + `claims.csv` (and the idea brief).
**Output:** `<root>/SCRIPTING/<slug>/` → `03_BEATSHEET.md`, `03_SCRIPT_vN.md`, `03_VERIFY_REPORT.md`, `03_SOURCES_PUBLIC.md`, `03_SHORTS.md`, `MONITOR_script.md`, `STATUS.md`.

Read first: `references/PIPELINE.md` (folders, ledger, tags, §6 run protocol) and `references/FIRSTSELFIE_FRAMEWORK.md` (the FS-9 beats — the core of this skill). Works for any topic type; `references/TOPIC_PLAYBOOKS.md` suggests the B1 hook that usually fits each type.

## Run card
| Step | What | Output | Gate |
|---|---|---|---|
| 0 | Intake + brief settings | STATUS.md | No ledger → convert old research or stop |
| 1 | Beat sheet | `03_BEATSHEET.md` | Every reveal carried by a ✅ row |
| 2 | Draft | `03_SCRIPT_v1.md` | — |
| 3 | Self-pass | checker (draft mode) clean of BLOCKs | — |
| 4 | **Team approves the story** | — | **Stop and wait** |
| 5 | Verify gate | `03_VERIFY_REPORT.md` | `check_tags.py --final` exits 0 |
| 6 | Monitor pass | `MONITOR_script.md` | No FAIL left (2 rounds max) |
| 7 | Deliverables | final script, sources, Shorts, packaging check | — |

Print a progress line after every step (`✔ Step 2/7 — draft v1, 2,310 words ≈ 16.5 min → next: self-pass`) and keep STATUS.md current; resume from it if it exists.

## Why the script works this way
The benchmark channels each win with one move: KK Create puts you in a place, Professor of How opens on the climax and rewinds into a story, Think School stacks numbers, Aevy keeps a promise to the last second. FS-9 uses all of them in one structure, in Tamil, and adds what none of them shows on screen: a source id for every fact. A cinematic script that gets one number wrong loses the audience's trust, and trust is what turns a viral video into a channel. So the craft and the ledger are not two jobs; every beat is built from ✅ rows.

## Step 0. Intake
1. Find `<root>` and the slug; resume from `<root>/SCRIPTING/<slug>/STATUS.md` if it exists. Read the research report (especially §12 Script handoff and the angle verdict), `claims.csv`, `01_IDEA_BRIEF.md`, and the channel's patterns (`<root>/IDEATION/PATTERN_DECODE.md` if present, else `references/channel/PATTERN_DECODE.md`). If the research verdict is "dead", don't write — send the team back to ideation.
2. **No research, no facts.** If `claims.csv` doesn't exist but older research exists (files listed in `<root>/RESEARCH/LIBRARY.md` or `<root>/IDEATION/research/` from before the pipeline), build the ledger from it first: one row per fact, statuses copied honestly (✅ only where the file gives a primary link that you open; everything on its NOT PROVEN list becomes ❌; anything you can't open yet becomes 🔍), and tell the user the ledger was converted, not freshly researched. If no research exists at all, say so and offer `/psm-research-agent <slug>` first. If the user still wants a draft, write it with every fact as `[NEW]` and title it `STRUCTURE DRAFT — NOT FOR RECORDING`.
3. Settle the brief (ask once if not given; otherwise use the defaults and say so): language (default: Tamil spoken, natural English words allowed), length (default 15–18 min), presenter on camera or voiceover, footage available (location shots? archive? only graphics?), sponsor yes/no, the named next video for B9.

## Step 1. Beat sheet (`03_BEATSHEET.md`)
Before any prose, map the story:
- **The one answerable question** the film answers (not yes/no) and the **promise** made in B3.
- **Hook choice for B1:** place line (needs location footage), flash-forward (needs a dramatic moment the research proves), or number shock (needs 3+ strong ✅ numbers). Write all three in one line each, check the topic type's suggestion in TOPIC_PLAYBOOKS, pick one, say why.
- **Protagonist:** the human through-line for B4 and B7.
- For each of the 9 beats: time range, word budget (minutes × 135–150 for Tamil), the ledger ids it uses, and its exit question (what pulls the viewer into the next beat).
- **Reveal map:** which ✅ number carries B6 (the strongest single number in the ledger), what B8's turn is, where the 2–4 `[BLACK]` / `[SILENCE]` beats go (only before reveals).
- Check: is every ✅ claim from the research handoff used or consciously dropped? Is any ⚠️ claim carrying a reveal? (It shouldn't — reveals need ✅.)

## Step 2. Draft `03_SCRIPT_v1.md`
Write in the Part 6 format of the framework. Craft rules that matter most (the framework has the full set):
- B1 opens on something concrete — no greeting, no channel name, no moral line, no "in this video". The flop video opened with a moral line; the winners never did.
- Misconception first in B3: say the crowd belief in its strongest form before breaking it. Viewers change their mind only after they feel their own belief was taken seriously.
- A new question, bridge or escalation every 15–30 seconds; never 2 minutes without one.
- Numbers rise through B5 toward B6, each tagged and converted to the viewer's scale at least once.
- Narrator as witness: show documents being opened, not facts being recited.
- Sentences short (~65% ≤ 12 words), written to be spoken. Read each beat aloud in your head; if a line needs a breath in the middle, split it.
- Tags: every factual sentence ends with `[Cxx]` from the ledger. A fact not in the ledger is `[NEW]`. Never upgrade a ⚠️ claim by dropping its attribution.
- B8 includes one honest sentence of what we could not prove (from the report's NOT PROVEN / §11).
- B9: one-line verdict, the callback that pays the B3 promise, and the named next video.

## Step 3. Self-pass
Run the framework section of `references/MONITOR_CHECKLIST.md` (F1–F10, L1–L5) on your own draft and fix what fails. Run `python -I <skill>/scripts/check_tags.py <script> <claims.csv>` (draft mode) and fix every BLOCK. Then read for what a regex can't catch: number words, "most people", comparatives, leading questions, facts inside visuals. Check runtime: words ÷ WPM within ±10% of the target.

## Step 4. Human checkpoint — the story
Write `Blocked on: team story approval` in STATUS.md. Show the team: the one question, the hook line, the B6 reveal line, the B9 verdict, runtime estimate, and any [NEW] facts still open. Ask them to approve the story or redirect. Story judgment (tone, how hard to hit a named party, what fits the channel) belongs to the team; do the line-level verification after they approve the shape, so verify work isn't thrown away on a story they'd change.

## Step 5. Verify gate
Follow `references/VERIFY_PROTOCOL.md`: tag audit (`check_tags.py … --final`, where every warning blocks), meaning audit (each tagged sentence vs its ledger row and `does_not_prove`), resolve every `[NEW]` (research into the ledger with the next free id, or cut), legal and fairness read. Write `03_VERIFY_REPORT.md`. Any ❌ id, unknown id or unresolved `[NEW]` means the script is not final — no exceptions, because the one unchecked number is the one that ends up in a reaction video.

## Step 6. Monitor pass
Spawn an independent monitor subagent (Agent tool, general-purpose) with `references/MONITOR_CHECKLIST.md`, the script, `claims.csv` and the verify report. It runs the tag checker itself, opens at least 5 sources for the biggest numbers, scores the framework, and writes `MONITOR_script.md`. Fix every FAIL; re-check once (2 rounds max). If subagents are unavailable, self-check and label it `SELF-CHECK (not independent)`.

## Step 7. Deliverables
- `03_SCRIPT_vN.md` (final), marked `FINAL — verified <date>` only when the verify gate and monitor pass.
- `03_SOURCES_PUBLIC.md`: the ledger rows used, in script order, with source title + link + archive link — ready to paste into the video description (Dhruv Rathee publishes a source document per video; this is ours).
- **On-screen citations:** the 5–8 biggest numbers with their short on-screen source text.
- **3 Shorts cuts** (`03_SHORTS.md`): each a 30–45 s self-contained hook from the script (setup → "aanaa" → turn), each pointing to the long video, and the long video's first 10 s must deliver what the Short promised (YouTube's own guidance).
- **Packaging check:** title and thumbnail from the brief still match what the first minute delivers; if the script's reveal changed, update them.
- Update the slug's row in `<root>/PROJECTS.md` (stage: ready to record / fix first).
- Tell the user in 5 lines: runtime, ✅/⚠️ counts, monitor verdict, the biggest remaining risk, and what to film/source (documents, locations, archive).

## Revisions
When the team sends notes, save as `03_SCRIPT_v(N+1).md`, keep the old file, and re-run Steps 3, 5 and 6 on the changed beats only. Note what changed at the top of the new version.

## Learning loop
After the video is published, if the user shares the retention graph or numbers, compare the drop points with the beat sheet and add a dated line to `references/FIRSTSELFIE_FRAMEWORK.md` Part 1 under "FirstSelfie's own data". The framework should become more FirstSelfie's and less the benchmarks' with every video.
