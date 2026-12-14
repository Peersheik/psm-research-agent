# MONITOR_research.md — SELF-CHECK (not independent)

**Self-check.** The monitor also wrote the report, because this was a scoped skill test. It still re-opened the sources instead of trusting the report's description of them. Date: 2026-12-14.

## How sources were re-checked
- **12 ✅ rows re-fetched live**, then the exact string was grepped in the stripped HTML: C01, C02, C03, C04, C06, C09, C10, C11, C12, C15, C17, C19. All found (1–8 hits each).
- **4 archive copies re-fetched**, and each contains the number: C01, C02, C10, C12.
- **8 ✅ rows re-grepped from PDFs downloaded earlier in this same session**: C05, C07, C08, C16, C18, C26, plus C21–C23, which are recomputed from their inputs. This is weaker than a fresh open, because it was the same download.

| # | Check | Result | Evidence |
|---|---|---|---|
| R1 | Ledger well-formed | PASS | Header matches PIPELINE.md §2 exactly. 26 unique ids, C01–C26. |
| R2 | ✅ = opened-and-seen | **FAIL → fixed** | **C07** said "13 additional test programmes". In the PDF text layer, "13" sits on its own line at page-number position between "recommended" and "additional". It may be a page number, not a count, and the page image could not be rendered (no poppler). The claim was rewritten without "13". All other sampled ✅ numbers were found. |
| R3 | Primary, not quoted | PASS (with note) | ✅ rows point to PIB, PMO, ISRO's compiled PQ PDFs, CAG and indiabudget. The ISRO compilations are DoS's own republication of Parliament answers, not the sansad.in originals: the rsdebate/eparlib links redirect or time out. C20 (HAL) is ⚠️ and was **not opened** at all. |
| R4 | `does_not_prove` filled | **FAIL → fixed** | C08 and C11 had "—". Both now carry a real limit. |
| R5 | Baseline rule | **FAIL → fixed** | C16 (CAG 18.30% unspent) had no comparison. Added the same-table baseline (DAE 4.32%, DST 48.15%), which shows DoS is not an outlier. C23 compares the budget ratio with the mission ratio. |
| R6 | Fine print | PASS | C16 is labelled department-wide. C09 flags the conflicting revision date (Sep vs Oct 2024). C04 flags Dec 2018 Cabinet approval vs "sanctioned January 2019". C26 warns that the sbe95.pdf URL is overwritten every year. |
| R7 | Company-says labelled | PASS | C17 is `company-says` and the claim reads "L&T says". |
| R8 | NOT PROVEN carried forward | PASS (n/a) | No earlier Gaganyaan ledger exists. The library has no Gaganyaan ❌ items. |
| R9 | Contradiction is real | PASS | The "not money, but parts and life support" angle rests on C10, C15, C16 and C26 (all ✅). Every chain link is labelled. |
| R10 | Novelty | NOT RUN | Out of scope for this test. Competition was not searched. |
| R11 | Legal wording | PASS | Suppliers are named only as suppliers. No supplier appears beside delay causes. Delay reasons are attributed to the minister. No wrongdoing is alleged, so no right of reply was needed. |
| R12 | Script handoff usable | PASS | 7 ✅ items in story order, a reveal number (4 slips), an open question, and legal notes. |

## Verdict
**FIX FIRST, then READY FOR SCRIPT for the timeline/budget segment.** Three FAILs were found and fixed in this round (C07 misread, two empty `does_not_prove`, a missing baseline).
Remaining before a full run:
1. Re-verify C14 (₹5,174 cr spent) from the original Rajya Sabha answer.
2. Open a primary source for HAL (C20).
3. Archive C16 (CAG) and C17 (L&T); both Wayback saves failed.
4. Run R10 novelty.
5. Check C07 against the page image.
