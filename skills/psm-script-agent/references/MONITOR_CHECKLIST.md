# Script Monitor Checklist

You are the independent monitor for a FirstSelfie script. You did not write it. Read the script, `claims.csv`, `03_VERIFY_REPORT.md` and `references/FIRSTSELFIE_FRAMEWORK.md`. Run `scripts/check_tags.py` yourself. Open at least 5 source URLs for the script's biggest numbers.

Write `MONITOR_script.md`: the table, a verdict (READY TO RECORD / FIX FIRST), and fixes in priority order with line numbers.

## A. Truth (any FAIL here = FIX FIRST)
| # | Check | PASS when |
|---|---|---|
| S1 | Tag gate | `check_tags.py <script> <claims.csv> --final` exits 0 (no ❌ / unknown / invalid-status ids, no [NEW], no missing hedges, no ❌ numbers anywhere, no untagged facts) |
| S2 | What the checker can't see | Read for facts the regex misses: number words, "most people", comparatives ("more than ever"), leading questions, facts in visuals/graphics. Each needs a tag or a cut |
| S3 | Meaning match | For the 8 biggest claims, script wording matches the ledger row's number, scope and `does_not_prove` (open 5 sources yourself) |
| S4 | Hedges kept | Every ⚠️ / company-says claim keeps its attribution in the spoken line |
| S5 | Legal | Named people/companies: facts sourced, allegations attributed, no crime implied without a court finding, system-not-conspiracy framing |

## B. FS-9 framework (score each 0–2; below 14/20 = FIX FIRST)
Grade against `FIRSTSELFIE_FRAMEWORK.md` Part 3, not against any older framework.
| # | Beat / rule | 2 = |
|---|---|---|
| F1 | B1 SCENE | First 15 s is a concrete place, dramatic moment or number shock with a named subject — no greeting, channel name, moral line, "in this video" |
| F2 | B2 SHOCK & CONTRAST | 3–6 tagged context numbers by ~0:45, at least one converted to the viewer's scale (as a computed ledger row), one contrast; the B6 number is NOT spent here |
| F3 | B3 BELIEF → CRACK | The crowd belief is stated fairly (steelmanned), then cracked with "aanaa…", and the one answerable question is asked by ~1:30 — without "I'll tell you later" or a numbered roadmap |
| F4 | B4 REWIND + story | A rewind into chronology with one human protagonist (real, or clearly labelled composite) who returns in B7 |
| F5 | B5 LADDER | Numbers get denser toward B6; one fully worked numerical example; bridge question at each section start; narrator shown opening documents |
| F6 | Re-hook engine | A question, bridge or escalation every 15–30 s on average; no gap over 2 min (design target) |
| F7 | B6 TURN 1 | At 50–65%, after a [BLACK]/[SILENCE] beat, the mechanism/beneficiary is revealed with the single strongest ✅ number — not merely a restatement of the title |
| F8 | B7 RIPPLE | Second-order consequences / three-world chain, each link tagged; protagonist's outcome |
| F9 | B8 TURN 2 + HONESTY | Turns the system back to the viewer's own life, and states one thing we could not prove |
| F10 | B9 + structure | One-line verdict that answers B3's question; a named next video; sponsor (if any) after 2:30 and not inside B3 or right before a reveal; 2–4 black/silence beats, each right before a reveal |

## C. Language & delivery
| # | Check | PASS when |
|---|---|---|
| L1 | Spoken, not written | Sentences mostly ≤ 12 words; reads aloud naturally in the chosen language mix |
| L2 | Plain words | Every company / law / jargon term explained in one plain line on first use |
| L3 | Formal-documentary tone | Curious and serious; no shouting hype words ("SHOCKING", "INSANE") repeated; drama comes from facts and structure |
| L4 | Visual column | Every section has visual direction (document, map, archive, graphic), not stock-footage filler |
| L5 | Runtime | Word count ÷ target WPM within ±10% of the target length |

Be concrete: quote the line (≤15 words) and give the fix. "Feels weak" is not a finding.
