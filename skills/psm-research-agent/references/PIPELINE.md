# FirstSelfie Documentary Pipeline — the handoff contract

Three skills, one chain, plus a conductor (`/psm-documentary`) that runs them in order. Each skill reads the previous stage's files and writes its own. This file is identical in all four skills (ideation, research, script, documentary); if you change it, change all copies.

```
/psm-ideation-agent  →  /psm-research-agent  →  /psm-script-agent
   (find the angle)        (prove every claim)      (write + verify the script)
   01_IDEA_BRIEF.md        02_RESEARCH_REPORT.md    03_SCRIPT_vN.md
   ANGLES.md               claims.csv  ◄────────────  every fact tagged [Cxx]
   MONITOR_ideation.md     MONITOR_research.md      03_VERIFY_REPORT.md
                                                    MONITOR_script.md
```

## 1. Where files live

Find the project root first:
1. Walk up from the current folder looking for a folder that contains `IDEATION`, `RESEARCH` and `SCRIPTING` (FirstSelfie's root is `D:\Firstselfie\DOCUMENTARY`).
2. If none exists (a team member on another machine), create `./FirstSelfie_Docs/IDEATION`, `RESEARCH`, `SCRIPTING` in the current folder and use that as the root. Tell the user where.

Every topic gets one slug (lowercase-hyphens, e.g. `quitters-day-2027`, `gaganyaan-money`). The same slug is used in all three stages:

| Stage | Folder | Files |
|---|---|---|
| Ideation | `<root>/IDEATION/ideas/<slug>/` | `01_IDEA_BRIEF.md`, `ANGLES.md`, `MONITOR_ideation.md` |
| Research | `<root>/RESEARCH/<slug>/` | `02_RESEARCH_REPORT.md`, `claims.csv`, `MONITOR_research.md` |
| Script | `<root>/SCRIPTING/<slug>/` | `03_SCRIPT_v1.md` (v2, v3…), `03_VERIFY_REPORT.md`, `MONITOR_script.md` |

Past research from before this pipeline lives in `<root>/IDEATION/research/` (Quitter's Day, marrying relatives, etc.). Every stage checks it before starting.

## 2. The Claim Ledger — `claims.csv`

This is the spine of the pipeline. The 80%-style mistake ("80% quit by Quitter's Day", which our own research had already marked NOT PROVEN) happens when a number travels from memory into a script without its source. The ledger makes that impossible: a fact either has a row, or it cannot be in the script.

Columns (UTF-8 CSV, header row exactly as below):

```
id,claim,number,unit,source_title,source_url,archive_url,quote,locator,source_type,ladder_level,retrieval,published,period,geography,sample,measures,does_not_prove,inputs,right_of_reply,status,checked_on,notes
```

| Column | Meaning |
|---|---|
| `id` | `C01`, `C02`… never reused, never renumbered |
| `claim` | One sentence, the exact thing we may say |
| `number` / `unit` | The figure and its unit (`26.9`, `% more December births`). Empty for non-numeric claims |
| `source_title` / `source_url` | The document that actually contains the number — the primary source, not an article quoting it |
| `archive_url` | Wayback Machine (web.archive.org) copy of the source, saved when checked. Government links die; this keeps the proof alive |
| `quote` | The exact words or table cell from the source that contain the number (≤ 2 lines). Required for ✅ — it is the proof that you saw it |
| `locator` | Where in the source: page number of the PDF (as printed AND as PDF page), table number, paragraph, timestamp |
| `source_type` | `primary` (govt data, filing, court order, peer-reviewed paper, company's own report) · `secondary` (news, blog quoting a primary) · `company-says` (a firm's PR about itself) · `computed` (our own calculation from other rows — formula and input ids in `notes`; ✅ only if every input is ✅) |
| `ladder_level` | 1–5 on the evidence ladder (research skill `references/INDIA_SOURCES.md`) |
| `retrieval` | How you saw it: `opened-page`, `opened-pdf`, `browser`, `local-copy` — or `tool-summary` / `search-snippet`, which are ladder level 1 and can never be ✅ |
| `published` / `period` / `geography` / `sample` | When published; what time span it covers; where; how many people/units |
| `measures` | What the number really counts (read the fine print) |
| `does_not_prove` | The tempting conclusion this number does NOT support |
| `inputs` | For `computed` rows: the ids used and the formula (e.g. `C03/C04 = 20193/9023`) |
| `right_of_reply` | For allegations against a named person/company: who was asked, when, and the answer or "no reply by <date>" |
| `status` | `✅` proven (primary source opened and the number found in it; evidence ladder level 4–5) · `⚠️` plausible (secondary only, or company-says, or indirect; ladder level 2–3) · `🔍` pending (a primary source exists but has not been opened yet — treated as NOT proven, cannot be used in a script) · `❌` not proven / wrong |
| `checked_on` | Date the URL was last opened and the number seen |
| `notes` | Baseline used, recalculations, caveats |

Rules:
- Ideation may add rows only as `🔍` (source named, not opened) or `⚠️` (opened, secondary). Only research may mark `✅`.
- `❌` rows are never deleted — they are the "never say" list and they stop the same false number returning next year.
- `status` must be exactly ✅, ⚠️, 🔍 or ❌. ✅ needs `quote` + `locator` + `retrieval` of opened-page/opened-pdf/browser/local-copy. ⚠️ also needs the source opened — a ⚠️ is a weak source you have seen, not a strong source you haven't.
- Search snippets and WebSearch/WebFetch summaries are leads (ladder level 1), not sightings. Open the page or PDF itself (curl, browser, or download) before marking anything.
- Blank or unknown statuses ("unverified", "pending" written as a word…) block the checker. 🔍 rows may sit in the ledger, but block if a script tags them.
- A `company-says` row can be ✅ only as "<company> says…" — the claim text must carry the attribution.

## 3. Script tags

Every factual sentence in a script carries its ledger id: `In 1999, December births in the US jumped 26.9%. [C07]`
- `[C07]` must exist in `claims.csv` with status ✅, or ⚠️ with the hedge wording from its `claim` column.
- A fact with no row is written as `[NEW]`. The verify step must either research it into the ledger or cut it.
- A `❌` id in a script is a hard stop: the script cannot be marked final.
- Opinions, questions and narration carry no tag. If a sentence would make a viewer believe a fact, it needs a tag.

## 4. Human checkpoints (the team decides, not the AI)

1. **After ideation:** the human picks one angle from ANGLES.md (or rejects all). Research does not start without a picked angle.
2. **After the first script draft:** the human approves the story before the line-by-line verify pass is finalised.

The AI can rank angles and flag risk. Judging what is fresh for a Tamil audience, what is too controversial, and what the channel wants to stand for is the team's call.

## 5. Monitor agents

Each stage ends with an independent monitor: a separate subagent that did not write the output, reads it against that skill's `references/MONITOR_CHECKLIST.md`, opens a sample of the source links itself, and writes `MONITOR_<stage>.md` with PASS / FAIL per item and evidence. The writing agent fixes every FAIL and the monitor re-checks (at most 2 rounds), then the stage reports the monitor's verdict to the user. If subagents are unavailable, run the checklist yourself and label the report `SELF-CHECK (not independent)` so nobody mistakes it for an independent review.

## 6. Run protocol — how every stage runs, step by step

Each skill runs like an agent: a fixed sequence of steps, a visible progress report after each one, and a state file so work can stop and resume.

**`STATUS.md` in the stage folder** (e.g. `<root>/RESEARCH/<slug>/STATUS.md`):
```markdown
# STATUS — <slug> — <stage>
Started: <date> · Last update: <date time> · Run by: <name if known>
- [x] Step 0 Intake — <one-line result> — <file(s) written>
- [x] Step 1 ... — ...
- [ ] Step 2 ...            ← next
Blocked on: <human decision / missing file / nothing>
```
1. **Start:** if `STATUS.md` exists, read it and resume at the first unchecked step (say so: "Resuming <slug> at Step 3"). Otherwise create it with all of the skill's steps unchecked.
2. **After every step:** tick it, write a one-line result and the files written, and print one progress line to the user: `✔ Step 3/9 — 8 angles probed → next: scoring`. Long silent runs lose the user's trust; a progress line costs nothing.
3. **At a human checkpoint:** write `Blocked on: <the decision>` and stop with a clear question. Never guess the team's decision to keep going.
4. **At the end:** the final summary (each skill defines its 5 lines) and the next command.

**`<root>/PROJECTS.md` — the board.** One row per slug: `| slug | working title | stage | status | next step | owner | updated |`. Each stage updates its own row when it starts and ends. `/psm-documentary status` reads it.

**`<root>/RESEARCH/LIBRARY.md` — the memory.** One row per researched topic, with the header `| slug / topic | files | verdict | open items | NOT PROVEN (never say) |`. Every stage reads it at intake so nobody repeats old work or revives a dead claim; the research stage appends to it at the end.

## 7. Works on any topic
Nothing in these skills is specific to one subject. Examples (Quitter's Day, Gaganyaan, marrying relatives) show what good output looks like; `references/TOPIC_PLAYBOOKS.md` tells each stage where to start for 12 topic types (government project, company, celebrity, festival, health, law, scam, politics, tech, history, crime, sports).
