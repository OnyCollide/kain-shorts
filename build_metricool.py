"""Build a Metricool bulk-import CSV from schedule.csv.

One row per post per network (Metricool's "Text" is shared, and the YouTube
description and TikTok caption differ). Video links come from links.csv
(file,url) -- Metricool needs public direct links (Google Drive / Dropbox).
Rows already scheduled on a platform are skipped.

Usage: python build_metricool.py
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEDULE = os.path.join(HERE, "schedule.csv")
LINKS = os.path.join(HERE, "links.csv")
OUT = os.path.join(HERE, "metricool_import.csv")

HEADERS = [
    "Text", "Date", "Time", "Draft", "TikTok", "YouTube", "Picture Url 1",
    "YouTube Video Title", "YouTube Video Type", "YouTube Video Privacy",
    "YouTube video for kids", "YouTube Video Category",
    "TikTok Post Privacy (personal accounts only)",
]


def clean(text):
    # Drop the {LINK} placeholder line until a real link is added.
    lines = [l for l in text.splitlines() if l.strip() != "{LINK}"]
    out = "\n".join(lines)
    while "\n\n\n" in out:
        out = out.replace("\n\n\n", "\n\n")
    return out.strip()


def main():
    links = {}
    if os.path.exists(LINKS):
        with open(LINKS, newline="", encoding="utf-8") as f:
            links = {r["file"]: r["url"].strip() for r in csv.DictReader(f)}

    rows = []
    with open(SCHEDULE, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            base = {h: "" for h in HEADERS}
            base.update({
                "Date": r["date"],
                "Time": r["time_ct"] + ":00",
                "Draft": "FALSE",
                "Picture Url 1": links.get(r["file"], ""),
            })
            if r["yt_status"] == "pending":
                yt = dict(base, **{
                    "Text": clean(r["youtube_description"]),
                    "TikTok": "FALSE", "YouTube": "TRUE",
                    "YouTube Video Title": r["youtube_title"][:100],
                    "YouTube Video Type": "SHORT",
                    "YouTube Video Privacy": "PUBLIC",
                    "YouTube video for kids": "FALSE",
                    "YouTube Video Category": "MUSIC",
                })
                rows.append(yt)
            if r["tiktok_status"] == "pending":
                tt = dict(base, **{
                    "Text": clean(r["tiktok_caption"]),
                    "TikTok": "TRUE", "YouTube": "FALSE",
                    "TikTok Post Privacy (personal accounts only)": "PUBLIC_TO_EVERYONE",
                })
                rows.append(tt)

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADERS)
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} rows to {OUT}")
    if any(r["Picture Url 1"] == "" for r in rows):
        print("Video links missing -- fill links.csv, then rerun.")


if __name__ == "__main__":
    main()
