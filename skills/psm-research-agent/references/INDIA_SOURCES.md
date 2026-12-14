# India Primary-Source Toolkit, Evidence Ladder & Legal Wording

Extracted from IDEATION/research/IDEATION_AND_VERIFICATION_METHODS.md (research run 2026-12-14). Status column: VERIFIED = page opened and content confirmed; RESOLVES = URL loads, description from general knowledge; PARTIAL / UNVERIFIED as stated. Government links die (an old PLFS link already 404s) — archive every source on the Wayback Machine and put the archive link in claims.csv.

## How to actually fetch them (field notes from the 2026-12-14 Gaganyaan test run)
| Portal | What happened | What to do |
|---|---|---|
| PIB (pib.gov.in) | Returns 403 to WebFetch | Fetch with curl and a normal browser user-agent, or open it in the browser tool. PIB also republishes many Lok Sabha/Rajya Sabha answers — often the easiest route to a minister's reply |
| sansad.in, rsdebate, eparlib | Dead or blocked for agents | Use the browser tool; otherwise find the same answer via PIB or ISRO/ministry "Parliament Questions" pages. Record the question number and date as the locator |
| ISRO compiled Parliament answers | List stops at 2024 | Use PIB / sansad for 2025 onward |
| GeM contract search | Behind a captcha | Agents must not solve captchas. Ask a human teammate to search and save the result page as a local copy, or use company filings (BSE/NSE announcements) for contract wins |
| indiabudget.gov.in | No single line for many programmes; PDFs are overwritten every year at the same URL | Use the department's Demand for Grants + Outcome Budget; download the PDF into `<root>/RESEARCH/<slug>/sources/` and save a Wayback copy the same day — next year the URL will show different numbers |
| Wayback save (web.archive.org/save/) | Works for normal pages; failed for big PDFs, CAG and some company sites | Check for an existing snapshot first; if none and saving fails, keep a local copy in `sources/` and write `local-copy:<filename>` in `archive_url` |
| Any PDF | Text layers mis-order numbers (a printed page number read as a count) | Check the number against the page image before marking ✅; record printed page AND PDF page in `locator` |

## Mapping to claims.csv status
- ✅ = ladder level 4–5 (and for any allegation against a named person/company: level 4–5 PLUS a documented right-of-reply attempt)
- ⚠️ = level 2–3 (must be spoken with attribution: "According to…", "As reported by…")
- ❌ = level 1, or contradicted by a higher-level source

## (b) INDIAN SOURCE TOOLKIT TABLE

| Source | URL | What it proves | Free / Paid | Status |
|---|---|---|---|---|
| PIB | https://pib.gov.in | The government's official claim, date and target (the "promise") | Free | RESOLVES |
| Lok Sabha Q&A | https://sansad.in/ls/questions/questions-and-answers | Ministers' on-record answers: admitted delays, costs, numbers | Free | VERIFIED |
| Rajya Sabha Q&A | https://sansad.in/rs/questions/questions-and-answers | Same, for the Upper House | Free | RESOLVES |
| Parliament digital library | https://eparlib.nic.in | Archived debates and answer PDFs | Free | UNVERIFIED (unreachable from here) |
| Union Budget | https://www.indiabudget.gov.in | Allocation vs revised vs actual; scheme targets (Output Outcome Framework); past budgets | Free | VERIFIED |
| ISRO / DoS | https://www.isro.gov.in/AnnualReports.html · https://www.isro.gov.in/ParliamentQuestions.html | The department's own reported progress; its compiled parliamentary answers | Free | VERIFIED |
| CAG | https://cag.gov.in/en/audit-report | Independent audit findings: overruns, delays, irregularities; filterable by Tamil Nadu | Free | VERIFIED |
| GeM | https://gem.gov.in/view_contracts | Who won a government purchase contract, for what, at what price | Free | VERIFIED |
| CPPP | https://eprocure.gov.in/cppp/ | Central tenders, corrigenda, award results | Free (bidding needs login) | PARTIAL |
| TN Tenders | https://tntenders.gov.in | Tamil Nadu tenders | Free | RESOLVES |
| MCA21 | https://www.mca.gov.in | Company and LLP existence, directors, filings, charges | Master data needs login; documents ~₹100 per company (reported) | PARTIAL |
| SEBI | https://www.sebi.gov.in | Offer documents, takeovers, investigation and prosecution / enforcement | Free | VERIFIED (menus) |
| BSE announcements | https://www.bseindia.com/corporates/ann.html | Listed-company disclosures (orders, results, related-party deals) | Free | RESOLVES |
| NSE announcements | https://www.nseindia.com/companies-listing/corporate-filings-announcements | Same | Free | RESOLVES |
| RTI Online | https://rtionline.gov.in | Unpublished information from **central** public authorities (not for state bodies) | Fee per application (amount not confirmed on the page) | VERIFIED |
| Indian Kanoon | https://indiankanoon.org | Full-text judgments: what a court actually found | Free | VERIFIED |
| eCourts / judgments | https://services.ecourts.gov.in/ecourtindia_v6/ · https://judgments.ecourts.gov.in | Case status, orders (whether a case exists and its stage) | Free | RESOLVES |
| Supreme Court / Madras HC | https://www.sci.gov.in · https://www.mhc.tn.gov.in | Primary orders and judgments | Free | RESOLVES |
| ECI affidavits | https://affidavit.eci.gov.in | Candidates' sworn declarations (portal labels its data tentative) | Free | VERIFIED |
| MyNeta (ADR) | https://www.myneta.info | Secondary digest of affidavits; verify against ECI | Free | RESOLVES |
| NFHS | https://rchiips.org/nfhs/ (mirror: https://dhsprogram.com/pubs/pdf/FR374/FR374_TamilNadu.pdf) | Health, nutrition and family indicators by state and district | Free | UNVERIFIED / RESOLVES (mirror) |
| MoSPI (PLFS, HCES, NSS) | https://www.mospi.gov.in · https://microdata.gov.in | Jobs, wages, consumption; unit-level data to recompute | Free | RESOLVES |
| RBI DBIE | https://data.rbi.org.in | Macro, banking, price and state-finance time series | Free | RESOLVES |
| Census | https://censusindia.gov.in | Population, households, amenities baseline | Free | RESOLVES |
| NCRB | https://www.ncrb.gov.in | Recorded crime, suicides, prisons (recorded ≠ actual; check how it is recorded) | Free | RESOLVES |
| data.gov.in | https://www.data.gov.in | Machine-readable government datasets | Free | RESOLVES |
| TN Government Gazette | https://www.stationeryprinting.tn.gov.in | Official state notifications and orders as published | Free | VERIFIED |
| TN Budget | https://www.tnbudget.tn.gov.in | State allocations and budget speeches | Free | RESOLVES |
| TN Assembly | https://www.assembly.tn.gov.in | State legislature proceedings | Free | RESOLVES |
| TN portal | https://www.tn.gov.in | Department pages, G.O.s and schemes | Free | RESOLVES |
| CMIE | https://www.cmie.com | Private household and company panels (e.g. jobs, firm financials) | Paid (UNVERIFIED pricing) | RESOLVES |
| OECD | https://data-explorer.oecd.org | International comparison | Free | RESOLVES |
| World Bank | https://data.worldbank.org | International comparison | Free | RESOLVES |
| Our World in Data | https://ourworldindata.org | Long-run charts with source notes (trace to the original) | Free | RESOLVES |
| Google Scholar | https://scholar.google.com | Peer-reviewed evidence and the original studies | Free (some papers paywalled) | RESOLVES |
| Wayback Machine | https://web.archive.org | What a page said on a date; rescues dead government links | Free | RESOLVES |
| Google Trends | https://trends.google.com | Relative search interest (0–100), never a count | Free | VERIFIED |

---

## (c) FIVE-LEVEL EVIDENCE LADDER (synthesised from Full Fact, IFCN, PCI, SBI and Rajagopal)

| Level | Evidence type | Examples | Allowed on screen as |
|---|---|---|---|
| **5 — Proven primary** | An original document from the body with the authority or obligation to record it, **plus** independent corroboration | Court judgment; CAG report; sworn affidavit; Gazette notification; budget "Actuals"; minister's written answer in Parliament, cross-checked against a second record | Plain statement of fact, attributed: "The CAG found…" |
| **4 — Official primary, single source** | An original government or company document, not independently corroborated | PIB release; ISRO annual report; company filing; NCRB table; survey report (PLFS, NFHS, HCES) | "According to [body]…"; label it as the body's own claim or estimate, with year and method |
| **3 — Expert or analytical secondary** | Peer-reviewed study, recognised research body, or an IFCN-signatory fact-check that links primary sources | Journal article; PRS summary; BOOM or Alt News check | "Researchers at X estimate…"; trace to level 4/5 where possible |
| **2 — Reported** | Mainstream news report, named on-record interview, MyNeta-type digest | Newspaper story; interview clip | "As reported by X…" or "X told us…"; never the sole basis for an allegation against a person |
| **1 — Unverified** | Social posts, anonymous claims, viral media that has failed or not been through Bellingcat's 5 checks, search snippets, unsourced analyses (including our own local files) | WhatsApp forward; a "48–72 h" claim with no source | **Not on screen.** Use only as a lead for a new hypothesis |

**Rules attached to the ladder:**
1. Any allegation of wrongdoing against a named person or company needs level 4–5 evidence **plus** a documented right-of-reply attempt (PCI Norm 34; Rajagopal "reasonable verification").
2. Every statistic shown must pass the 8-question card in 4.7.
3. Archive every URL on the Wayback Machine at the time of research.

##  How to grade a single statistic: an 8-question card
This is a synthesis of the sources above; the source of each question is noted.
1. **Primary or secondary?** Find the original table or document (Full Fact; SIFT "trace").
2. **Who produced it, and who funded it?** (IFCN commitment 3; lateral reading.)
3. **What exactly does it measure, and how is the category recorded?** (GIJN femicide example; SBI "define each term".)
4. **When?** Note the reference period, and whether a newer edition supersedes it (the dead PLFS URL in Section 3).
5. **Sample and uncertainty:** survey or census? Does any "change" fall within the margin of error? (Bradshaw.)
6. **Seasonality:** compare like-for-like periods (Bradshaw).
7. **Relative or absolute?** Google Trends 0–100 is relative interest, never a count (Google help).
8. **Has the claimant been asked?** Right of reply (Full Fact; PCI Norm 34).

---


## Legal and safety basics for Indian documentary creators

*This is a working summary, not legal advice. Have a lawyer review any video that names a person or company in a wrongdoing allegation.*

### 5.1 The law: BNS s.356 (criminal defamation)
- **What it says:**
  - **BNS s.356(1)** defines defamation as making or publishing an imputation about a person (including a company or association) intending to harm, or knowing or having reason to believe it will harm, their reputation.
  - It has **ten exceptions.** Most relevant: Exception 1, the truth of an imputation is a defence only if publication is "for the public good"; Exception 2, good-faith opinion on a public servant's public conduct; Exception 3, conduct on a public question; Exception 4, substantially true reports of court proceedings.
  - **Punishment (s.356(2)):** simple imprisonment up to 2 years, fine, both, or community service.
- **Sources:**
  - https://devgan.in/bns/section/356/ — **VERIFIED** (secondary bare-act site).
  - BNS came into force on **1 July 2024**: https://pib.gov.in/PressReleasePage.aspx?PRID=2039055 — **VERIFIED.**
  - That s.356 replaces IPC ss.499/500 — **PARTIAL.** The structure matches and commentary says so, but no opened official text states the mapping.

### 5.2 Criminal defamation is constitutional
- **What it says.** *Subramanian Swamy v. Union of India* (SC, 13 May 2016) upheld IPC ss.499/500 and CrPC s.199. Truth is a defence only where the statement serves the public good. A true statement made solely to malign someone is not protected.
- **Source:** https://globalfreedomofexpression.columbia.edu/cases/subramanian-swamy-v-union-india/ — **VERIFIED.**

### 5.3 Public officials and reasonable verification
- **What it says.** *R. Rajagopal v. State of Tamil Nadu* (SC, judgment dated 7 Oct 1994, para 26(3)):
  - A public official suing over a publication about their official conduct must show it was made "with reckless disregard for truth".
  - The publisher can rely on having "acted after a reasonable verification of the facts", without proving the statement true.
  - The case also allowed publication of material **from public records**.
- **How to apply.** Your strongest protection is a documented verification trail (the master file). Keep it for every claim about a public servant.
- **Sources:**
  - https://indiankanoon.org/doc/501107/ — **VERIFIED.**
  - https://globalfreedomofexpression.columbia.edu/cases/r-rajagopal-v-state-of-t-n — **VERIFIED.** This page gives the decision date as 10 July 1994, which conflicts with the judgment text; use 7 Oct 1994.

### 5.4 Press Council of India norms (2022 edn.)
These bind the print press. For a YouTube channel they are a best-practice benchmark; whether they formally apply to you is **UNVERIFIED**.
- **What they say:**
  - **Norm 34, pre-publication verification:** for imputations against a citizen, check "with the person or the organisation concerned to elicit his/her or its version". If there is no response, append a footnote saying so.
  - **FIR-based reports** must state that the report is based only on the FIR and that its veracity is for the court to decide. They should also publish the affected party's version.
  - **Norm 21, investigative journalism:**
    - Do not act as a prosecutor.
    - Use sober language, not "barbed, derisive or castigatory" language.
    - State facts for and against.
    - The person is presumed innocent until proven otherwise.
    - Avoid "quickies" built on half-checked facts.
    - Forensically authenticate audio or video evidence before relying on it.
  - **Norm 41, right of reply:** publish the affected party's rejoinder promptly and with due prominence.
  - **Public bodies:** corruption claims should rest on "irrefutable evidence" after obtaining the version of the person or authority commented on.
- **Source:** https://static.pib.gov.in/WriteReadData/specificdocs/documents/2022/nov/doc20221117126801.pdf — **VERIFIED** (pp. 31–34, 55–57 and the public-bodies clause).
- **Not checked:** whether the IT Rules 2021 code of ethics for digital news publishers applies to FirstSelfie — **UNVERIFIED**; ask a lawyer.

### 5.5 Wording rules
Synthesised from 5.1–5.4; this is not a statute.
- **Attribute every allegation:** "According to the CAG's 2025 report…", "In a written reply to Lok Sabha question no. ___, the minister stated…".
- **Use "alleged" or "accused of" until a court has ruled.** If you rely on an FIR, say so and say that the court will decide.
- **Separate fact from opinion on screen:** "The document shows X" (fact) versus "In our view, this raises the question…" (good-faith opinion on public conduct, Exceptions 2–3).
- **Avoid adjectives that imply guilt:** scam, looted, fraudster.
- **Right of reply:** email the person or organisation with specific questions and a deadline. Quote their answer, or state "did not respond by [date]". Archive the email.

---

