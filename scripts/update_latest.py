"""Write latest/ from the public daily CSV of w2tch.com (top 100 per type, top 25 as markdown)."""
import csv, io, pathlib, urllib.request

URL = "https://w2tch.com/data/w2tch-pulse-daily.csv"
OUT = pathlib.Path(__file__).resolve().parent.parent / "latest"
req = urllib.request.Request(URL, headers={"User-Agent": "w2tch-movie-tv-data (github snapshot)"})
rows = list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))))
assert len(rows) >= 1000, f"CSV looks wrong: {len(rows)} rows"  # fail loudly, never commit a broken snapshot

date = rows[0]["date"]
md = [f"# W2TCH top movies and TV shows by Pulse, {date}", "",
      "Pulse measures attention, not quality. Source: https://w2tch.com/data/w2tch-pulse-daily.csv (CC BY 4.0, credit W2TCH).", ""]
for kind, name, fname in (("movie", "Movies", "top-movies.csv"), ("tv", "TV shows", "top-shows.csv")):
    part = sorted((r for r in rows if r["media_type"] == kind), key=lambda r: int(r["pulse_rank"]))[:100]
    with open(OUT / fname, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(part)
    md += [f"## {name}", "", "| # | Title | Year | Pulse |", "|---|---|---|---|"]
    md += [f"| {r['pulse_rank']} | [{r['title']}]({r['url']}) | {r['year']} | {r['pulse_score']} |" for r in part[:25]]
    md.append("")
(OUT / "top.md").write_text("\n".join(md), encoding="utf-8", newline="\n")
print("ok", date)
