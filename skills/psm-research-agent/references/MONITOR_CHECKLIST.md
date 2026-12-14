# Research Monitor Checklist

You are the independent monitor for a FirstSelfie research report. You did not write it. Your job is to catch what the writer missed, not to praise it. Open sources yourself; do not trust the report's description of them.

Write `MONITOR_research.md` with this table, then a 3-line verdict (READY FOR SCRIPT / FIX FIRST / ANGLE DEAD) and the list of fixes in priority order.

| # | Check | How to test | PASS when |
|---|---|---|---|
| R1 | Ledger exists and is well-formed | Open `claims.csv`; check the header matches PIPELINE.md §2 | All columns present; ids unique, never reused |
| R2 | ✅ means opened-and-seen | Open at least 10 `source_url`s yourself (all ✅ rows if fewer) — open the page/PDF, do not rely on a tool summary. Find the `quote` at its `locator` | Every sampled ✅ row has quote + locator + an opened retrieval, and the number is really there (check the page image for PDFs — text layers misplace page numbers). Any miss = FAIL, list the id |
| R3 | Primary, not quoted | For each sampled row, is the URL the original (govt table, filing, paper, judgment) or a news article quoting it? | ✅ rows point to primary sources; secondary-only rows are ⚠️ |
| R4 | `does_not_prove` is filled and honest | Read every row | No empty field or "—"; no row whose `claim` text oversteps its own `does_not_prove` |
| R5 | Baseline rule | Every spike/increase claim | A same-source normal-period comparison is stated |
| R6 | Fine print | Sampled numbers: period, geography, sample | `period`/`geography` match the source (no 26-year totals sold as one year, no US data unlabelled) |
| R7 | Company-says labelled | Rows citing a company about itself | `source_type` = company-says and the claim text attributes it |
| R8 | NOT PROVEN carried forward | Compare with the NOT PROVEN column of <root>/RESEARCH/LIBRARY.md and ❌ rows of related slugs | No previously ❌ claim re-appears as ✅ without new primary evidence |
| R9 | Contradiction is real | Read the contradiction section (§2) and the chain (§5) — find them by content if the report used another layout | The "8 Jan" angle is supported by at least 3 ✅ rows and each chain link is labelled ✅/⚠️/❌ |
| R10 | Novelty | Search YouTube yourself for the angle (English + Tamil) | The competition table is accurate; if a big video already made this exact angle, flag it |
| R11 | Legal wording | Every named person/company | No unproven crime implied; allegations attributed |
| R12 | Script handoff usable | The script handoff section (§12, find by content) | 5–8 ✅ claims in story order with ids; one reveal number; risks noted |
| R13 | No hidden pending | Rows marked 🔍 or with `retrieval` = tool-summary/search-snippet | None of them is ✅ or ⚠️, and none is listed in the script handoff |

Grade honestly. A report with one fabricated or misread ✅ number is FIX FIRST no matter how good the rest is — that single number is what the comment section will find.

