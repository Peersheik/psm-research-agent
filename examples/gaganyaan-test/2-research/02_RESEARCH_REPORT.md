# 02_RESEARCH_REPORT — _test-gaganyaan (SCOPED TEST RUN)

> **Scoped dry run of psm-research-agent v4 (Mode A).** The monitor ran this as a test. It covers only sections 1, 2, 5, 10 and 12, and only the 💰 Money and 📅 Calendar follows. It is not a full report.
> Angle under test: *"Gaganyaan was announced in 2018 for a 2022 crewed flight. How many times has the date slipped, how has the budget changed, and who are the main contractors/suppliers?"*
> Ledger: `claims.csv` (26 rows: 21 ✅, 2 ⚠️, 3 ❌). Checked on 2026-12-14.

**Already known (Step 0.4):** `IDEATION/ideation.md` row 2 lists "Why Does Gaganyaan Keep Getting Delayed?" with a "NO MONEY? stamped wrong" thumbnail idea and one secondary link (BusinessToday, 23 Nov 2026). There is no earlier research file for this topic in `IDEATION/research/`. No idea brief exists (`IDEATION/ideas/_test-gaganyaan/` is missing). The angle was supplied directly by the caller, so it is treated as the picked angle.

**SBI hypothesis (Step 0.3):** *News:* India's first crewed flight, promised for 2022, is now targeted for 2027. *Cause:* the government says COVID supply disruption, a shortage of components, a redesign to save mass, and a failed foreign purchase of the life-support system. *Consequence:* the budget has more than doubled with a wider scope, and the first uncrewed test is slipping again. "Delay" here means the gap between the officially announced crewed-flight target and the latest official target.
*Worst case:* the record shows ordinary scope changes and no real story. *Minimum:* a clean, sourced slip timeline. *Maximum:* proof of a gap between money given and money spent.

---

## 1. The exact issue

- **What:** Gaganyaan, India's programme to fly humans to low Earth orbit.
- **Who:** Department of Space / ISRO. The minister answering in Parliament is Dr Jitendra Singh (MoS, PMO and Space).
- **When it was promised:** On 15 Aug 2018 the PM announced a crewed mission "by 2022" [C01]. On 28 Dec 2018 the Cabinet approved ₹9,023 crore for Phase-I: 2 uncrewed flights and 1 crewed flight [C02], with the crewed flight due "within 40 months from the date of sanction" [C03]. In 2025 the government itself said the target was **May 2022** [C04].
- **How the target moved** (official records only):

| Date of statement | Crewed-flight target | Source |
|---|---|---|
| 15 Aug 2018 | "by 2022" | PMO [C01] |
| 28 Dec 2018 | within 40 months of sanction (≈ May 2022) | Cabinet/PIB [C03][C04] |
| 15 Dec 2021 | "was" 2022; G1 now at the start of H2 2022; no new crewed date given | Lok Sabha USQ 2979 [C05] |
| 21 Dec 2022 | Q4 2024 | PIB / Lok Sabha [C06] |
| 6 Dec 2023 | end of 2025 | Lok Sabha USQ 616 [C07] |
| 5 Dec 2024 | Q4 2026 | Rajya Sabha USQ 1247 [C08] |
| 17 Dec 2025 | 2027-28 | PIB Parliament question [C11] |
| 5 Aug 2026 | 2027 | PIB / Lok Sabha [C12] |

  **Count:** the official crewed-flight year changed **4 times** (2022 → 2024 → 2025 → 2026 → 2027) [C21]. Between the May 2022 target and the earliest possible "2027" date there are **at least 56 months** [C22].
- **Money:** In Sep 2024 the Cabinet added ₹11,170 crore, taking the total to **₹20,193 crore** for **8 missions** instead of 3 [C09]. That is ×2.24 the money and ×2.67 the missions [C23]. The increase pays for a wider scope (the first space-station module BAS-1, plus an extra uncrewed flight), so it is **not** a pure cost overrun [C24 ❌].
- **Status today:** G1, the first uncrewed flight, was officially targeted for Q4 2026 [C12]. A secondary report citing unnamed ISRO officials says it now cannot fly before Feb 2027 [C13 ⚠️].
- **Who supplies it:** the record shows three documented relationships:
  - **L&T** says it delivered the first launch hardware, a booster segment, on 17 Nov 2020 [C17, company-says].
  - **Russia's Glavkosmos** was under contract for the space suit, crew seat and view port, and deliveries had begun by Dec 2021 [C18].
  - **Roscosmos** remains a partner in 2026 for "procurement of critical human spaceflight systems", alongside **CNES** (France), **ESA** and the **Australian Space Agency** [C19].

  HAL's hardware handover (Apr 2022) is in news reports only [C20 ⚠️]. No contract values are public in what we opened [C25 ❌].

## 2. The "1 Jan vs 8 Jan" contradiction

**What everyone will say:** "Gaganyaan is late because ISRO has no money" (the ideation thumbnail literally says "NO MONEY?").
**What the record shows:** money was not the binding limit.
- The government's own list of delay reasons is about **supply chain, components, mass and the life-support system**, not funding [C10].
- Parliament's science committee "notes the reasons advanced by the Department for **slow utilization of funds** for the Gaganyaan mission" [C15].
- CAG found the Department of Space left **18.30% (₹2,403.48 crore) of its 2023-24 grant unspent** [C16]. This is department-wide, not Gaganyaan-specific. Baseline from the same table: Atomic Energy left 4.32% unspent and Science & Technology left 48.15%, so DoS is mid-range and not an outlier. Use it only as context.

The most filmable single reveal is that India planned to **buy** the life-support system abroad, that purchase "couldn't materialise", and building it at home took longer [C10].

*What this does NOT prove:* that anyone was negligent, or that the unspent money caused the delay. It also does not prove that faster spending would have helped, since a safety-driven slowdown is a legitimate choice [C07]. The angle holds as **"not money, but missing parts and a missing life-support system"**. It does **not** hold as "corruption" or "contractors profit from delay".

## 5. The connection chain

| # | Link | Status | Ids |
|---|---|---|---|
| 1 | PM and Cabinet promise a crewed flight by 2022 (≈ May 2022) | ✅ | C01–C04 |
| 2 | COVID waves disrupt raw-material supply and industry hardware delivery | ✅ (government's own account) | C05, C10 |
| 3 | Global shortage of space-grade EEE components | ✅ (government says) | C10 |
| 4 | Orbital module redesigned to fit HLVM3's lift capability (a mass problem) | ✅ (government says) | C10 |
| 5 | Foreign purchase of the life-support system fails, so it is built at home and takes longer | ✅ (government says) | C10 |
| 6 | A special committee adds extra test programmes for reliability (count "13" unconfirmed: PDF extraction artefact) | ✅ (count ❌) | C07 |
| 7 | Scope widened to 8 missions + BAS-1; budget ×2.24 | ✅ | C09, C23 |
| 8 | Funds under-utilised (committee), DoS-wide 18.3% unspent (CAG 2023-24) | ✅ committee / ✅ CAG (DoS-wide only) | C15, C16 |
| 9 | Exact Gaganyaan spending to date (₹5,174 cr till Feb 2025, per search snippet) | ❌ not opened | C14 |
| 10 | Union Budget shows no separate Gaganyaan line, so the public cannot track it year by year | ✅ | C26 |
| 11 | Crewed target now 2027; G1 slipping to ≥ Feb 2027 | ✅ / ⚠️ | C12, C13 |
| 12 | Which supplier was late for which part | ❌ missing (government names only "industries") | — |

## 10. NOT PROVEN / never say

- ❌ **"Gaganyaan's cost overran by ₹11,170 crore."** The increase is tied to a wider scope (BAS-1 + extra mission) [C24].
- ❌ **"₹5,174 crore spent till Feb 2025."** This figure was seen only in a search-engine summary. The Rajya Sabha PDF redirects to the sansad.in home page and is not archived on Wayback [C14]. Re-verify before use.
- ❌ **Contract values for L&T, HAL, Glavkosmos or others.** Not found. GeM `view_contracts` is behind a captcha, and DoS strategic procurement may not be on GeM at all [C25].
- ❌ **"Supplier X caused the delay."** No source names a supplier as late. The Dec 2021 answer says only "industries".
- ❌ **"Gaganyaan is fully indigenous."** The Glavkosmos suit/seat/view-port contract [C18] and the Roscosmos procurement [C19] contradict an unqualified claim.
- ❌ **"Astronauts will fly in Russian suits."** The 2021 contract does not prove what will fly in 2027.

## 12. Script handoff

**Strongest ✅ claims in story order:**
1. C01 PM: crewed mission "by 2022"
2. C02 ₹9,023 cr, 3 flights
3. C04 target was May 2022
4. C06 → C07 → C08 → C12 each year's new date (2024 → 2025 → 2026 → 2027)
5. C10 the government's own four reasons (life-support purchase failed)
6. C09 / C23 budget ₹20,193 cr, ×2.24, now 8 missions
7. C15 committee: funds used slowly

**Reveal number:** **4**, the official crewed-flight year has moved four times since the 2022 promise (C21). Back it with **May 2022 → 2027** (C04, C12).

**Open question to leave the viewer with:** if money wasn't the bottleneck, should India have rushed? What does safety-first cost in years?

**Legal-risk notes:**
- Name L&T, HAL, Glavkosmos and Roscosmos **only as suppliers/partners** and never in the same sentence as delay causes. The government's delay statements name no company.
- Attribute every reason: "According to the minister's written reply in Lok Sabha on 12 March 2025…".
- The CAG 18.3% figure is **department-wide**. Never say "Gaganyaan money was wasted".
- L&T's delivery is **company-says**.
- No wrongdoing allegation is made against anyone, so no right-of-reply was triggered. Before any "delay blame" framing, email DoS/ISRO with specific questions (PCI Norm 34).

---
*Sections 0, 3, 4, 6–9 and 11 were skipped by design (scoped run). Monitor: see `MONITOR_research.md` (SELF-CHECK, not independent).*
