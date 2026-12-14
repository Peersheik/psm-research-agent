---
name: psm-documentary
description: PSM Documentary conductor for FirstSelfie — runs the whole pipeline for any topic, step by step like one agent — /psm-ideation-agent (find the hidden angle) → team picks → /psm-research-agent (prove every claim into claims.csv) → /psm-script-agent (FS-9 Tamil script + verify gate), with a monitor agent on every stage, progress lines, and resume from where it stopped. Also shows the projects board ("status") and tells the team what to do next. Use whenever someone says "make a documentary on X", "full pipeline", "start a new video", "where are we on <topic>", "continue <topic>", "/psm-documentary", or "status", even if they don't name the stages.
---

# PSM Documentary — the conductor

One command for the whole chain. It doesn't redo the stages' work; it runs each stage skill in order, stops at every human decision, and keeps the board current.

```
/psm-documentary <topic>        start a new video (or continue it if the slug exists)
/psm-documentary continue <slug> resume where it stopped
/psm-documentary status          show every project, its stage and next step
```

## The chain
| Stage | Skill | Ends with | Human checkpoint |
|---|---|---|---|
| 1 | `psm-ideation-agent` | `IDEATION/ideas/<slug>/ANGLES.md` | **Team picks one angle** |
| 1b | (same) | `01_IDEA_BRIEF.md` + starter `claims.csv` | — |
| 2 | `psm-research-agent` | `RESEARCH/<slug>/02_RESEARCH_REPORT.md` + `claims.csv` | Angle verdict: if **dead**, back to stage 1 |
| 3 | `psm-script-agent` | `SCRIPTING/<slug>/03_BEATSHEET.md` + draft | **Team approves the story** |
| 3b | (same) | verified `03_SCRIPT_vN.md` + sources + Shorts | Ready to record |

The folders, ledger and run protocol are defined in `references/PIPELINE.md` (an identical copy ships with every stage skill).

## How to run
1. **Find `<root>`** — the folder holding `IDEATION`, `RESEARCH`, `SCRIPTING` (create `./FirstSelfie_Docs/...` if none, as `references/PIPELINE.md` §1 says). Read `<root>/PROJECTS.md` (create it with the header in `references/PIPELINE.md` §6 if missing).
2. **Status request:** print the board as a table, sorted by last update, with one "next step" line per project and anything blocked on a human. Stop.
3. **New topic:** make the slug, check `PROJECTS.md` and `RESEARCH/LIBRARY.md` for the same or a related topic (continue it instead of starting over, if so), add the row, and tell the user the plan in 3 lines: the stages, the two checkpoints, roughly how long research takes.
4. **Work out where the slug is** by checking files, not memory: no ANGLES.md → stage 1; ANGLES.md but no brief → waiting for the pick; brief but no report → stage 2; report but no beat sheet → stage 3; draft not verified → stage 3b. A stage's own `STATUS.md` says exactly which step is next.
5. **Run the stage** by invoking its skill (Skill tool: `psm-ideation-agent`, `psm-research-agent`, `psm-script-agent`). If installed as a plugin, the names are `psm-research-agent:psm-ideation-agent` etc. If a stage skill isn't available at all, read its `SKILL.md` (from `~/.claude/skills/<name>/` or the plugin's `skills/<name>/`) and follow it. Pass the slug so every stage writes to the same topic folders.
6. **At each checkpoint**, stop and ask — one clear question, with the options the stage produced. Never pick an angle or approve a story on the team's behalf. When the user answers, continue with the next stage in the same run.
7. **After each stage** print one line — `✔ Stage 2/3 research — angle holds; 24 ✅ 3 ⚠️ 4 ❌; monitor READY → next: script` — and update `PROJECTS.md`.
8. **At the end**, the 5-line summary: title, runtime, monitor verdicts of all three stages, top risk, and what to film or source.

## Rules
- Each stage's monitor pass is mandatory. If a stage ends with monitor verdict FIX FIRST, fix and re-check before moving on; don't carry a failed stage forward.
- If research says the angle is dead, that is not a failure: report what the record showed, return to stage 1 with that finding as input, and say so.
- Don't skip stages to save time. A script without a ledger produces `STRUCTURE DRAFT — NOT FOR RECORDING`, never a final script.
- Keep the user informed but brief: one progress line per step inside a stage, one summary line per stage.
