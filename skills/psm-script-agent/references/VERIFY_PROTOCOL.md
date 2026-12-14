# Verify Protocol — the claim gate before a script is final

Purpose: every fact a viewer hears must be traceable to `claims.csv`, and every ledger number must still say what the script says. The writer runs this; the monitor re-checks a sample independently.

## Pass 1 — tag audit (mechanical)
Run `python -I <skill>/scripts/check_tags.py <script.md> <claims.csv> --final` (in `--final` mode every warning blocks). It reports:
- every `[Cxx]` tag and its ledger status,
- `[NEW]` tags,
- ids that do not exist in the ledger,
- ❌ ids (hard stop),
- ledger rows with a blank or unknown status (they block; 🔍 rows may sit in the ledger but block if tagged),
- ⚠️ / company-says lines spoken without an attribution word,
- any ❌ row's number appearing anywhere in the script, including visuals,
- tagged sentences whose number differs from the ledger,
- untagged sentences with digits, %, ₹, Tamil digits, or number words in English, romanised Tamil and Tamil script.

The checker cannot judge meaning or catch every number word — Pass 2 is still required.

Fix everything it reports before Pass 2.

## Pass 2 — meaning audit (judgment)
For each tagged sentence compare the script wording with the ledger row:
| Check | Fail example |
|---|---|
| Same number, same unit | Ledger "26.9% more December births"; script "27% more babies" (rounding is fine only if stated as "about") |
| Same scope | Ledger period "2019, US"; script says "every year" or implies India |
| Respects `does_not_prove` | Ledger: "shows search interest falls"; script: "people quit" |
| ⚠️ rows keep their hedge | Ledger claim "reports say…"; script drops "reports say" |
| company-says keeps attribution | Ledger "Strava says…"; script states it as neutral fact |

## Pass 3 — [NEW] resolution
Each `[NEW]` fact: research it now (primary source, add a ledger row with the next free id, re-tag) or cut the sentence. A script with any `[NEW]` left is not final.

## Pass 4 — legal and fairness read
For every named person, company or institution: is each statement a sourced fact or an attributed allegation? Is anything implying a crime without a court finding? Is the "system, not conspiracy" framing kept? Would the named party, reading it, find a factual error? Note any right-of-reply need.

## Output: `03_VERIFY_REPORT.md`
1. Verdict: FINAL / FIX FIRST
2. Counts: tags ✅ n, ⚠️ n, [NEW] n (resolved/cut), ❌ n, untagged-number warnings n
3. Table: line # · sentence (≤15 words) · tag · ledger status · issue · fix applied
4. Legal notes
5. Sources the presenter must show on screen (the 5–8 biggest numbers with their on-screen citation text)
