# FirstSelfie PSM Documentary Pipeline (v4)

Four Claude Code skills that take **any topic** from "everyone is talking about X" to a verified, cinematic Tamil documentary script, step by step, like an AI production team:

```
/psm-ideation-agent  →  team picks  →  /psm-research-agent  →  /psm-script-agent  →  team approves  →  ready to record
   find the hidden angle               prove or kill every claim     FS-9 script + verify gate
                         /psm-documentary runs all of it in order
```

Every stage:
- runs as a numbered sequence, printing a progress line after each step;
- saves a `STATUS.md`, so a run can stop and continue later, on any teammate's machine;
- ends with an **independent monitor agent** that re-checks the work (opens the sources itself) and reports PASS / FAIL;
- stops at the human decisions — the team picks the angle and approves the story; the AI never does.

## Install (one time, then re-run to update)

**Team members: start with [TEAM_GUIDE.md](TEAM_GUIDE.md)** — setup in Tamil, the shared-folder setup, and daily use. No git needed.

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/Peersheik/psm-research-agent/main/install.ps1 | iex
```
**Mac / Linux:**
```bash
curl -fsSL https://raw.githubusercontent.com/Peersheik/psm-research-agent/main/install.sh | bash
```
Works with or without git (falls back to the GitHub zip). Restart Claude Code. Older versions are moved to `~/.claude/skills/_archive`, never deleted.

**Not comfortable with terminals?** Open Claude Code and paste:
> Please install the FirstSelfie PSM skills from https://github.com/Peersheik/psm-research-agent using its install script, then tell me when it's done.

Optional: `python -m pip install --user yt-dlp` lets the ideation stage pull real YouTube view counts.

## Use
| You type | What happens |
|---|---|
| `/psm-documentary Pongal 2027` | Full pipeline, stopping at the two team decisions |
| `/psm-documentary status` | Every project, its stage and the next step |
| `/psm-documentary continue pongal-2027` | Resume where it stopped |
| `/psm-ideation-agent <topic>` | Stage 1 only |
| `/psm-research-agent <slug or topic>` | Stage 2 only (`final <slug>` for the deepest version) |
| `/psm-script-agent <slug>` | Stage 3 only |

## The three ideas that make it powerful
1. **The angle nobody connected ("1 Jan" vs "8 Jan").** Every creator tells the crowd story; we find the hidden one behind it. New Year → Quitter's Day. 12 dark-angle lenses, a primary-document skim before brainstorming, and real competition data keep it new.
2. **The claim ledger (`claims.csv`).** Every fact gets an id, the primary source, the exact quote, the page, and what it does NOT prove. ✅ proven · ⚠️ plausible (said with attribution) · 🔍 pending (can't be used) · ❌ not proven (never said). The script cites `[C07]`; a checker blocks any unproven, unknown or unhedged number.
3. **FS-9, the script framework.** One measured strength from each benchmark channel (KK Create's in-the-place opening, Professor of How's rewind into story, Think School's number ladder, Aevy's promise-and-callback, Veritasium's misconception-first, FirstSelfie's own 894K hook) in a 9-beat Tamil structure. Built from 54 measured transcripts (42 usable) — evidence and limits in `skills/psm-script-agent/references/FIRSTSELFIE_FRAMEWORK.md`.

## Where your work goes
The skills look for a folder containing `IDEATION`, `RESEARCH` and `SCRIPTING` (FirstSelfie's is `D:\Firstselfie\DOCUMENTARY`); if there isn't one, they create `FirstSelfie_Docs/` in the current folder.

```
<root>/
├─ PROJECTS.md                    the board (every topic, stage, next step)
├─ IDEATION/ideas/<slug>/         ANGLES.md, competition.csv, 01_IDEA_BRIEF.md, MONITOR_ideation.md, STATUS.md
├─ RESEARCH/LIBRARY.md            memory: what's researched, what's NOT PROVEN
├─ RESEARCH/<slug>/               02_RESEARCH_REPORT.md, claims.csv, sources/, MONITOR_research.md, STATUS.md
└─ SCRIPTING/<slug>/              03_BEATSHEET.md, 03_SCRIPT_vN.md, 03_VERIFY_REPORT.md, 03_SOURCES_PUBLIC.md, 03_SHORTS.md, MONITOR_script.md
```

## This repo
```
skills/
├─ psm-ideation-agent/   stage 1 — README.md explains every file
├─ psm-research-agent/   stage 2
├─ psm-script-agent/     stage 3
└─ psm-documentary/      the conductor
examples/                real test-run outputs (Gaganyaan, Quitter's Day)
install.ps1, install.sh  installers for all four skills
```
`references/PIPELINE.md` is the shared contract between stages; it is identical in every skill.

## Honest limits
- The framework describes what the benchmark channels' most-viewed videos do; it does not guarantee views. Log each published video's retention against its beat sheet (`FIRSTSELFIE_FRAMEWORK.md`, "FirstSelfie's own data") so the framework keeps learning from your own audience.
- Some Indian portals block automated tools (PIB needs a browser user-agent, GeM has a captcha). `INDIA_SOURCES.md` says how to handle each; captchas are for humans.
- Legal notes are guidance, not legal advice. Check named-party allegations with a lawyer.
