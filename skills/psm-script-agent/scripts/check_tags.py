"""Claim-tag checker for FirstSelfie scripts (v2, hardened after monitor audit 2026-12-14).

Usage:
  python -I check_tags.py SCRIPT.md claims.csv            # draft mode: blocks hard errors, warns on the rest
  python -I check_tags.py SCRIPT.md claims.csv --final    # final gate: every warning also blocks

Checks, per sentence (not per line):
  BLOCK  unknown ledger id, [NEW] tag, a NOT-PROVEN (red cross) id, a ledger row whose status is not one of
         proven / plausible / not-proven (blank or "unverified" counts as NOT proven), a plausible (warning) row
         spoken without an attribution word, and any NOT-PROVEN row's number appearing anywhere in the script.
  WARN   factual-looking sentence with no tag (digits, %, rupee, number words in English / romanised Tamil /
         Tamil script, Tamil digits), a tagged sentence whose number differs from its ledger row, and facts
         sitting in direction lines ([VISUAL], [SFX]...) or tables.
Tags are normalised: [c2], [C2], [ C02 ] all mean C02.
Exit code 1 if anything blocks.
"""
import csv
import re
import sys

CROSS, WARN, CHECK = "❌", "⚠", "✅"

TAG = re.compile(r"\[\s*(?:([Cc])\s*0*(\d{1,4})|([Nn][Ee][Ww]))\s*\]")
DIRECTION = re.compile(r"^\s*\[(VISUAL|SFX|MUSIC|B-ROLL|BLACK|SILENCE)", re.I)
HEADING = re.compile(r"^\s*(#|<!--|```)")
TABLE = re.compile(r"^\s*\|")

NUMBER_WORDS = [
    # English
    r"\bpercent\b", r"\bper ?cent\b", r"\bhalf\b", r"\btwice\b", r"\bdouble[ds]?\b", r"\btriple[ds]?\b",
    r"\bmajority\b", r"\bmost (?:people|indians|families|of)\b", r"\bmillions?\b", r"\bbillions?\b",
    r"\bthousands?\b", r"\bhundreds?\b", r"\bdozens?\b", r"\bcrores?\b", r"\blakhs?\b",
    r"\b(?:one|two|three|four|five|six|seven|eight|nine|ten|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\b",
    # romanised Tamil
    r"\bla[kc]?[sh]?[ck]?h?am\b", r"\blatcham\b", r"\bkodi\b", r"\baayiram\b", r"\bayiram\b", r"\bnooru\b",
    r"\bpaadhi\b", r"\bpadhi\b", r"\bmadangu\b", r"\bsathaveedham\b", r"\bsadhaveedham\b",
    r"\b(?:onnu|rendu|moonu|naalu|anju|aaru|ezhu|ettu|ombodhu|pathu|irubathu|muppadhu|naarpadhu|aimbadhu)\b",
]
TAMIL_SCRIPT_NUMBERS = [
    "நூறு",                  # nooru (100)
    "ஆயிர",                  # aayiram (1000)
    "லட்ச",                  # latcham
    "கோடி",                  # kodi
    "பாதி",                  # paadhi (half)
    "சதவீத",            # sathaveedham (percent)
    "மடங்கு",      # madangu (times)
]
FACTY = re.compile(
    r"(\d|%|₹|\$|[௦-௯]|" + "|".join(NUMBER_WORDS) + "|" + "|".join(TAMIL_SCRIPT_NUMBERS) + ")",
    re.I,
)
HEDGE = re.compile(
    r"(according|says?|said|claims?|reports?|reported|estimates?|survey|study|data shows|allege|"
    r"sollr?adh?u|sonnadh?u|solraanga|sollugir|kooru|kurip|padi\b|thagaval|arikkai|"
    "சொல்|கூறு|படி|அறிக்கை)",
    re.I,
)
NUM_TOKEN = re.compile(r"\d[\d,]*(?:\.\d+)?")


def status_of(raw):
    s = (raw or "").strip().lower()
    if "\U0001f50d" in s or s in ("pending", "to verify"):
        return "invalid"  # magnifier = primary source exists but not opened yet: not usable
    if CROSS in s or s in ("x", "not proven", "not-proven", "false", "wrong"):
        return "dead"
    if WARN in s or s in ("plausible", "warn", "hedge"):
        return "hedge"
    if CHECK in s or s in ("proven", "ok", "verified"):
        return "ok"
    return "invalid"


def norm_num(s):
    s = s.replace(",", "")
    try:
        f = float(s)
        return f"{f:g}"
    except ValueError:
        return None


def nums_in(text):
    out = set()
    for tok in NUM_TOKEN.findall(TAG.sub(" ", text)):
        n = norm_num(tok)
        if n:
            out.add(n)
    return out


def load_ledger(path):
    rows = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            m = re.match(r"\s*[Cc]\s*0*(\d+)", row.get("id") or "")
            if m:
                rows[int(m.group(1))] = row
    return rows


def sentences(line):
    parts = [p for p in re.split(r"(?<=[.!?।])\s+", line) if p.strip()]
    merged = []
    for p in parts:
        # a piece that is only tags (e.g. "[C01]" after "...27%.") belongs to the previous sentence
        if merged and not TAG.sub("", p).strip():
            merged[-1] = merged[-1] + " " + p
        else:
            merged.append(p)
    return merged


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    final = "--final" in sys.argv
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    script_path, ledger_path = args
    ledger = load_ledger(ledger_path)
    blocks, warns = [], []
    used_ok = used_hedge = 0

    for i, row in ledger.items():
        if status_of(row.get("status")) == "invalid" and "\U0001f50d" not in (row.get("status") or ""):
            blocks.append((0, f"C{i:02d} ledger status '{row.get('status', '')}' is not proven/plausible/not-proven (pending and blank count as not proven)", row.get("claim", "")))

    dead_numbers = {}
    for i, row in ledger.items():
        if status_of(row.get("status")) == "dead":
            n = norm_num((row.get("number") or "").strip()) if (row.get("number") or "").strip() else None
            if n and n not in ("0", "1", "2", "3", "4", "5", "10"):
                dead_numbers[n] = i

    with open(script_path, encoding="utf-8-sig") as f:
        lines = f.readlines()

    for ln, line in enumerate(lines, 1):
        text = line.strip()
        if not text or HEADING.match(text):
            continue
        for n in nums_in(text):
            if n in dead_numbers:
                blocks.append((ln, f"number {n} matches NOT-PROVEN row C{dead_numbers[n]:02d}", text))
        is_direction = bool(DIRECTION.match(text)) or bool(TABLE.match(text))
        for sent in sentences(text):
            tags = TAG.findall(sent)
            if is_direction:
                if FACTY.search(sent) and not tags:
                    warns.append((ln, "fact-like content in a direction/table line - tag it or move it to VO", sent))
                continue
            if not tags:
                if FACTY.search(TAG.sub(" ", sent)):
                    warns.append((ln, "looks factual but has no tag", sent))
                continue
            for c, num, new in tags:
                if new:
                    blocks.append((ln, "[NEW] needs research or cut", sent))
                    continue
                i = int(num)
                row = ledger.get(i)
                if row is None:
                    blocks.append((ln, f"C{i:02d} not in ledger", sent))
                    continue
                st = status_of(row.get("status"))
                if st == "dead":
                    blocks.append((ln, f"C{i:02d} is NOT PROVEN - remove", sent))
                elif st == "invalid":
                    blocks.append((ln, f"C{i:02d} has an invalid status - treat as not proven", sent))
                elif st == "hedge":
                    used_hedge += 1
                    if not HEDGE.search(sent) and "company-says" not in (row.get("source_type") or ""):
                        blocks.append((ln, f"C{i:02d} is plausible only - attribution missing (say who says it): {row.get('claim', '')[:80]}", sent))
                    elif not HEDGE.search(sent):
                        blocks.append((ln, f"C{i:02d} is company-says - name the company as the speaker", sent))
                else:
                    used_ok += 1
                ledger_num = norm_num((row.get("number") or "").strip()) if (row.get("number") or "").strip() else None
                if ledger_num and st in ("ok", "hedge"):
                    sent_nums = nums_in(sent)
                    approx = re.search(r"(about|around|nearly|almost|roughly|sumaar|sumar|kittathatta|kitta ?thatta|\u0b9a\u0bc1\u0bae\u0bbe\u0bb0\u0bcd|\u0b95\u0bbf\u0b9f\u0bcd\u0b9f\u0ba4\u0bcd\u0ba4\u0b9f\u0bcd\u0b9f)", sent, re.I)
                    close = approx and any(abs(float(n) - float(ledger_num)) <= 0.05 * abs(float(ledger_num)) for n in sent_nums)
                    if sent_nums and ledger_num not in sent_nums and not close:
                        warns.append((ln, f"C{i:02d} ledger number is {ledger_num}; sentence says {', '.join(sorted(sent_nums))} (rounding needs 'about'/'sumaar')", sent))

    print(f"Ledger rows: {len(ledger)}   mode: {'FINAL' if final else 'draft'}")
    print(f"{CHECK} proven tags used: {used_ok}   {WARN} hedged tags used: {used_hedge}   "
          f"blocking: {len(blocks)}   warnings: {len(warns)}")
    for ln, why, text in blocks:
        print(f"BLOCK L{ln}: {why}\n      {text[:160]}")
    for ln, why, text in warns:
        print(f"{'BLOCK' if final else 'WARN '} L{ln}: {why}\n      {text[:160]}")
    failed = bool(blocks) or (final and bool(warns))
    print("\nVERDICT:", "NOT FINAL - fix the items above" if failed else
          ("PASS (draft) - review warnings, then run with --final" if not final else "PASS (final gate)"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
