# /psm-research-agent — prove it or kill it

**Stage 2 of 3.** Takes the picked angle (or any topic) and tests it against primary sources. Every number that could reach a video goes into `claims.csv` with its source, the exact quote, the page it's on, and what it does NOT prove. If the record contradicts the idea, it says so — a hook killed before filming is a win.

```
/psm-research-agent pongal-2027        (after ideation)
/psm-research-agent "TN debt"          (raw topic)
/psm-research-agent final quitters-day-2027   (deepest version)
```

## What it does, step by step
| # | Step | You get |
|---|---|---|
| 0 | Intake + Story-Based Inquiry hypothesis | `STATUS.md`, "already known" box |
| 1 | Contradiction Engine: crowd story vs hidden story | — |
| 2 | Six Follows: money, calendar, psychology, culture/power, unused money, law | leads |
| 3–6 | Three-world chain, excuses tested, own data, competition | — |
| 7 | Claim ledger (✅ needs quote + page) | `claims.csv` |
| 8 | Adversarial self-check → angle holds / weakened / dead | NOT PROVEN rows |
| 9 | Report (fixed 0–12 sections) | `02_RESEARCH_REPORT.md` |
| 10 | Independent monitor opens the sources | `MONITOR_research.md` |
| 11 | Library + board updated, next command | `/psm-script-agent <slug>` |

Output folder: `<root>/RESEARCH/<slug>/` (local source copies in `sources/`).

**Ledger statuses:** ✅ proven (primary source opened, quote + page) · ⚠️ plausible (weaker source, opened, spoken with "according to…") · 🔍 pending (source exists, not opened — can't be used) · ❌ not proven (never said on camera).

## What's in this folder
| File | Purpose |
|---|---|
| `SKILL.md` | The instructions Claude follows |
| `references/PIPELINE.md` | Shared contract: folders, ledger columns, tags, run protocol |
| `references/INDIA_SOURCES.md` | 37 Indian primary sources, how to fetch them, evidence ladder, 8-question stat card, legal wording |
| `references/TOPIC_PLAYBOOKS.md` | Where to dig first for 12 topic types |
| `references/FINAL_INVESTIGATION_TEMPLATE.md` | The deepest research format, for any topic |
| `references/TOPIC_BRIEF_TEMPLATE.md` | How the team writes a brief for a big investigation |
| `references/topic-briefs/quitters-day-2027.md` | A finished example brief |
| `references/MONITOR_CHECKLIST.md` | What the monitor agent checks (R1–R13) |
| `references/IDEATION_AND_VERIFICATION_METHODS.md` | Sourced methods: Story-Based Inquiry, fact-checker standards, law |
| `references/debate_workflow.js` | Mode B: ~100-agent debate, only on request |
