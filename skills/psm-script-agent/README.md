# /psm-script-agent — the FS-9 script, verified line by line

**Stage 3 of 3.** Writes a cinematic, question-driven Tamil documentary script using FS-9 — one measured strength from each benchmark channel in a 9-beat structure — where every fact carries its ledger id `[Cxx]`. A checker blocks any unproven number before the script can be final.

```
/psm-script-agent pongal-2027
```

## FS-9 in one line per beat
| Beat | Borrowed from | What happens |
|---|---|---|
| B1 Scene | KK Create / Professor of How / our 894K hit | Concrete opening: a place, a dramatic moment, or a number shock. No greeting |
| B2 Shock & contrast | our hit + Think School | 3–6 context numbers, one made personal, one contrast |
| B3 Belief → crack | Veritasium + Kallaway | State the crowd belief fairly, then "aanaa…" and the one question the film answers |
| B4 Rewind | Professor of How | "Let's start from the beginning" — a human story |
| B5 Ladder | Think School + Dhruv Rathee | The mechanism; numbers get denser; the narrator opens the documents |
| B6 Turn 1 | (our design) | Black screen, then who benefits / how it really works, with the strongest proven number |
| B7 Ripple | — | Second-order effects; who wins, who pays |
| B8 Turn 2 + honesty | — | Back to the viewer's own life; one thing we couldn't prove |
| B9 Verdict + next | Think School + Aevy + Professor of How | One-line verdict, the promise paid, a named next video |

Full evidence and limits: `references/FIRSTSELFIE_FRAMEWORK.md`.

## What it does, step by step
| # | Step | You get |
|---|---|---|
| 0 | Intake (language, length, footage) | `STATUS.md` |
| 1 | Beat sheet | `03_BEATSHEET.md` |
| 2 | Draft | `03_SCRIPT_v1.md` |
| 3 | Self-pass + tag checker | — |
| 4 | **Your team approves the story** | — |
| 5 | Verify gate (`check_tags.py --final`, meaning audit, legal read) | `03_VERIFY_REPORT.md` |
| 6 | Independent monitor agent | `MONITOR_script.md` |
| 7 | Final script, public source list, 3 Shorts, packaging check | `03_SOURCES_PUBLIC.md`, `03_SHORTS.md` |

## What's in this folder
| File | Purpose |
|---|---|
| `SKILL.md` | The instructions Claude follows |
| `references/FIRSTSELFIE_FRAMEWORK.md` | FS-9: sources, beats, engines, language rules, format |
| `references/VERIFY_PROTOCOL.md` | The 4-pass claim gate |
| `references/MONITOR_CHECKLIST.md` | Truth (S1–S5), FS-9 (F1–F10), language (L1–L5) |
| `references/PIPELINE.md` | Shared contract with the other stages |
| `references/TOPIC_PLAYBOOKS.md` | Best-fit hook per topic type |
| `references/channel/PATTERN_DECODE.md` | FirstSelfie's measured title/thumbnail patterns |
| `references/evidence/SCRIPT_DECODE.md` | 54 benchmark transcripts measured (42 usable) |
| `references/evidence/WEB_CRAFT_RESEARCH.md` | Sourced craft research (Harris, Veritasium, Galloway…) |
| `scripts/check_tags.py` | Blocks unproven, unknown or unhedged facts |
| `scripts/decode_transcripts.py` | Re-measure transcripts to update the framework |
