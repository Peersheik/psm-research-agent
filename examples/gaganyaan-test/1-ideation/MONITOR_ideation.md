# MONITOR_ideation — `_test-gaganyaan` — SELF-CHECK (not independent)

The agent that wrote ANGLES.md also ran this checklist (allowed for this test run; the skill's Step 5 normally requires a separate subagent). Checklist: `psm-ideation-agent/references/MONITOR_CHECKLIST.md`. Date: 2026-12-14.

Re-runs done: (a) yt-dlp re-fetch of 3 competitor URLs from `competition.csv`; (b) 11 angle-word YouTube searches (English + Tamil, incl. Tamil script "ககன்யான்") → `novelty_probe.csv`. Because the same agent ran them, they are not an independent re-check.

| # | Check | Round 1 | Evidence | Round 2 (after fixes) |
|---|---|---|---|---|
| I1 | "1 Jan" map is real | PASS | Re-fetched: Ski32e57gwI = 942,700 views (2023-11-15, GetsetflySCIENCE); p7qXcKxKXbE = 123,810 (2026-01-14, The Wire); liIenIuspt4 = 11,081 (2026-11-25, India Today). All match the CSVs. Crowd beliefs are inferred from titles only — videos were not watched (stated in ANGLES.md). | PASS |
| I2 | ≥15 raw angles from ≥8 lenses | PASS | 24 raw angles, all 12 lenses | PASS |
| I3 | Top 3 fit "Everyone thinks X. Actually Y — it serves Z" | **FAIL** | Top 1 and Top 3 named no beneficiary/system | PASS — "serves" clauses added (both flagged as weak beneficiaries / system-level) |
| I4 | Hypotheses labelled; nothing stated as fact without a link | **FAIL** | Top 1 said "a life-support system nobody abroad would sell" — the opened source (P4) says only that "procurement through external route couldn't materialise"; "nobody would sell" came from an unopened search snippet. Top 1 stakes line said "Parliament was told six" (count depends on how bullets are grouped). Top 3 stakes line implied Tamil engineers are "queuing" — only job-video views were seen. | PASS — all three reworded to what the opened sources say |
| I5 | Novelty search per top-3 (English + Tamil), reported honestly | PASS | Reported covered/gap per angle; Top 2 marked "partly covered" (The Wire 123,810). Judged by titles, not by watching. | PASS |
| I6 | ≥2 specific primary sources + kill condition per top-3 | PASS (weak for Top 2) | Top 1: P4, P6 opened + sansad PDFs; Top 3: P7 opened + Demands for Grants; Top 2 currently rests on secondary pages (S4–S6) — its primary route (ISRO FAC pages, RTI reply, Parliament answer) is named but not yet opened | PASS |
| I7 | Kill rules applied | PASS | No conspiracy needed; no NOT PROVEN repeat; no ≥1M exact-angle video; R20 killed for targeting individuals | PASS |
| I8 | Every score has a reason | PASS (partial) | Top 3 have a reason per criterion; the 21 other angles have one combined reason line, not seven — the checklist wording ("every score") is not met literally | PARTIAL — left as is; see audit (rubric/checklist conflict on effort) |
| I9 | Packaging follows our data | **FAIL** | Thumbnail text "SEALED." was 1 word (rule: 2–3) | PASS — changed to "STILL SEALED". All titles ≤7 words / ≤37 chars. Note: few titles are 3–4-word questions (the "preferred" form) |
| I10 | Not a repeat (TITLE_LOG) | PASS with flag | TITLE_LOG.md is empty, so trivially PASS; but ideation.md §8 already holds "Why Does Gaganyaan Keep Getting Delayed?" — Top-1 title "Why Is Gaganyaan Really Late?" is near-identical | PASS with flag for the team |
| I11 | Safety | PASS | No private individual targeted; institutions framed as systems; Top 2 carries a right-of-reply note | PASS |

**Verdict: READY FOR HUMAN PICK** (after one fix round; 3 FAILs fixed, I8 partial).

Remaining cautions for the team:
1. Top 2 is the only angle that passes the hidden-truth test strongly, but its evidence is secondary today. Its proof plan begins with an RTI, which takes weeks — check the release date.
2. Top 3's central arrow (vacancies → slow spend → delay) is unproven. Without it, it is a good explainer, not an exposé.
3. Outlier numbers in `competition.csv` are noisy (small channels, and channel medians taken from the most recent 30 uploads). Do not quote any "N× channel" figure from it without re-checking.
