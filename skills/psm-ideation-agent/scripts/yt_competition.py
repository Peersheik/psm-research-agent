r"""YouTube competition check for FirstSelfie ideation.

Usage:
  python yt_competition.py "new year resolution" "quitters day" --n 15 --out competition.csv
  python yt_competition.py "gaganyaan" --n 20 --outliers   # also fetch each channel's median views (slower)

For each query it lists the top YouTube search results with views, duration and channel.
--outliers adds channel_median and outlier = views / channel_median (how far a video beat its own channel),
which is the best simple signal of a topic the audience wanted more than the channel's usual.

Needs yt-dlp in the SAME Python you run this with (pip install yt-dlp). If you keep a venv with yt-dlp, run
the script with that venv's python. The script stops with an error if yt-dlp is missing — an empty
result never silently means "no competition".
Run with:  python -I yt_competition.py ...
"""
import argparse
import csv
import importlib.util
import json
import os
import statistics
import subprocess
import sys


def run_ytdlp(args):
    cmd = [sys.executable, "-m", "yt_dlp", "--quiet", "--no-warnings", "--ignore-errors"] + args
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    except subprocess.TimeoutExpired:
        print(f"WARNING: yt-dlp timed out for {args[-1]} - results for it are missing, re-run it", file=sys.stderr)
        return []
    rows = []
    for line in out.stdout.splitlines():
        line = line.strip()
        if line.startswith("{"):
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return rows


def search(query, n):
    return run_ytdlp(["--flat-playlist", "-j", f"ytsearch{n}:{query}"])


_median_cache = {}


def channel_median(channel_url, sample=30):
    if not channel_url:
        return None
    if channel_url in _median_cache:
        return _median_cache[channel_url]
    vids = run_ytdlp(["--flat-playlist", "-j", "--playlist-end", str(sample), channel_url.rstrip("/") + "/videos"])
    views = [v.get("view_count") for v in vids if v.get("view_count")]
    med = statistics.median(views) if len(views) >= 5 else None
    if med is not None and med < 500:
        med = None  # tiny channels make outlier ratios meaningless (115 views can look like 16x)
    _median_cache[channel_url] = med
    return med


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # Tamil/Hindi titles on Windows consoles
    except Exception:
        pass
    p = argparse.ArgumentParser()
    p.add_argument("queries", nargs="+")
    p.add_argument("--n", type=int, default=15)
    p.add_argument("--outliers", action="store_true")
    p.add_argument("--out", default="competition.csv")
    a = p.parse_args()
    if importlib.util.find_spec("yt_dlp") is None:
        sys.exit(f"ERROR: yt-dlp is not installed for {sys.executable}. Install it (pip install yt-dlp) "
                 "or run with a Python environment that has it.")
    out_dir = os.path.dirname(os.path.abspath(a.out))
    os.makedirs(out_dir, exist_ok=True)
    seen = set()

    fields = ["query", "rank", "title", "channel", "views", "duration_min", "url", "channel_median", "outlier"]
    rows = []
    for q in a.queries:
        results = search(q, a.n)
        if not results:
            print(f"WARNING: no results returned for '{q}' (network block or yt-dlp problem?) - do not read this as 'no competition'", file=sys.stderr)
        for i, v in enumerate(results, 1):
            if v.get("id") in seen:
                continue
            seen.add(v.get("id"))
            views = v.get("view_count")
            dur = v.get("duration")
            row = {
                "query": q,
                "rank": i,
                "title": v.get("title"),
                "channel": v.get("channel") or v.get("uploader"),
                "views": views,
                "duration_min": round(dur / 60, 1) if dur else None,
                "url": v.get("url") if str(v.get("url", "")).startswith("http") else f"https://www.youtube.com/watch?v={v.get('id')}",
                "channel_median": None,
                "outlier": None,
            }
            if a.outliers and (views or 0) >= 1000:
                med = channel_median(v.get("channel_url"))
                row["channel_median"] = med
                if med and views:
                    row["outlier"] = round(views / med, 1)
            rows.append(row)

    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:  # BOM so Excel shows Tamil correctly
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    for r in sorted(rows, key=lambda r: r["views"] or 0, reverse=True)[:25]:
        extra = f" | {r['outlier']}x channel" if r["outlier"] else ""
        print(f"{(r['views'] or 0):>12,} | {r['duration_min']} min | {r['channel']} | {r['title']}{extra}")
    print(f"\nSaved {len(rows)} rows to {a.out}")
    if not rows:
        sys.exit("ERROR: 0 rows saved - treat competition as UNKNOWN, not empty.")


if __name__ == "__main__":
    main()
