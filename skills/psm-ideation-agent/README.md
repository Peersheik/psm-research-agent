# /psm-ideation-agent — find the angle nobody connected

**Stage 1 of 3.** Give it any topic (or nothing, for this week's ideas). It finds what every creator already says (the "1 Jan"), digs into the official record, and proposes the hidden angle (the "8 Jan") — as a hypothesis with a proof plan, never as a fact.

```
/psm-ideation-agent Pongal 2027
/psm-ideation-agent Gaganyaan
/psm-ideation-agent            (this week's topics)
```

## What it does, step by step
| # | Step | You get |
|---|---|---|
| 0 | Intake: topic type, repeat check, dead claims | `STATUS.md` |
| 1 | Map the crowd story with real YouTube views (English, Tamil, Hindi) | `competition.csv` |
| 2 | Read the primary documents first (Parliament, CAG, budget, filings…) | notes |
| 3 | 12 dark-angle lenses → 15–25 raw angles | raw list |
| 4 | Triage → provability + novelty probes → score /35 | ~8 scored angles |
| 5 | Decision page | `ANGLES.md` (top 3 + everything else) |
| 6 | Independent monitor agent | `MONITOR_ideation.md` |
| 7 | **Your team picks one angle** | — |
| 8 | Brief for research | `01_IDEA_BRIEF.md` + starter `claims.csv` |
| 9 | Log + next command | `/psm-research-agent <slug>` |

Output folder: `<root>/IDEATION/ideas/<slug>/`

## What's in this folder
| File | Purpose |
|---|---|
| `SKILL.md` | The instructions Claude follows |
| `references/PIPELINE.md` | Shared contract for all stages: folders, claim ledger, tags, run protocol |
| `references/DARK_ANGLE_LENSES.md` | The 12 lenses (time-shift, profit from failure, hidden controller…) |
| `references/ANGLE_SCORING.md` | 7-criterion rubric, kill rules, three-judge novelty test |
| `references/TOPIC_PLAYBOOKS.md` | Where to start for 12 topic types |
| `references/MONITOR_CHECKLIST.md` | What the monitor agent checks |
| `references/channel/PATTERN_DECODE.md` | FirstSelfie's measured title/thumbnail patterns |
| `references/evidence/` | The sourced research behind the method |
| `scripts/yt_competition.py` | YouTube competition + outlier finder (needs yt-dlp) |
