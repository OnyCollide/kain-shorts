# kain-shorts

Short vertical videos (1080×1920, 30fps) promoting **"Me and My Death" by KAIN**, posted to TikTok and YouTube Shorts through Buffer. This file is here so any new Claude session, or anyone else, can pick up the work without the earlier chat history.

## What's in the repo

| Path | What it is |
|---|---|
| `MAMD_W*.mp4` (repo root) | Finished shorts, ready to post |
| `source/` | Raw material for making new shorts: footage, photos, audio. See `source/README.md` |
| `source/CATALOG.md` | One line per source file: what's in it and what it's good for |

### How the finished shorts are named
`MAMD_W<slot>_<style>.mp4`. MAMD stands for *Me And My Death*. W1 to W20 are posting slots, and each slot was made in two styles so the two could be compared (A/B testing).

| Style | Slots | Look |
|---|---|---|
| A | W1–W10 | Cover art full screen behind the lyric text, audio visualizer at the bottom |
| B | W1–W10 | Cover art framed on a dark grid, lyrics below it, visualizer |
| D | W11–W15 | Video game screen: "P1 KAIN" label, HP bar, lyrics in a dialogue box |
| F | W11–W15 | One big glitchy keyword ("YEAR.", "DIE"), full lyric line in small text below |
| FL / FS | W16–W20 | F style on a hot-pink background. FL ≈ 14.8s, FS ≈ 7.4s (a short cut) |

All of them share a red, pink and black retro pixel look with the cover art, lyric captions and a bar visualizer.

Clips mentioned in the analytics but **not** in this repo: `MAMD_DANCE2–6`, `MAMD_MV1–5`, `MAMD_WIN3`.

## What performs best (watch-time report, Oct 13 to Nov 30, 2026)
- **TikTok:** one-off uploads beat the queued lyric series (4.5s average watch against 2.9s). Best were the Dandadan AMV, the "doom scrolled" slideshows and the backrooms video.
- **YouTube:** dance clips averaged 265 views, lyric clips 106, MV clips 62. The backrooms upload had 899 views and 25 likes.
- Confessional opening lines work ("starting to feel depressed guess its that time of year", "prolly shouldnt post some of the stuff that i said").
- Short beats long: 11s clips held better than 15s, and 29–30s lyric clips were watched for only about 9% of their length.
- Don't repost the same lyric line again and again. "where im going when im dead" was the weakest line on both apps.
- On YouTube, evening beats midday (median 66 views against 41).
- A vs B and D vs F gave mixed results. B and D won more often on YouTube views, and F held people slightly longer on TikTok, but the samples are small.

## How to keep working on this (notes for Claude)
1. Read this file, `source/README.md` and `source/CATALOG.md` first.
2. When the user sends new clips, photos or audio: look at each file, give it a descriptive name, put it in the right `source/` subfolder, re-encode videos over about 50 MB to H.264 (GitHub rejects files over 100 MB), add a row to `CATALOG.md`, then commit and push. The cloud session's machine is temporary, so push every batch.
3. New shorts go in the repo root as `.mp4`. Aim for 7–15s, a confessional opening line, and something to watch beyond the lyrics.
4. `.gitignore` ignores everything by default and lists only the allowed file types. Add a new type there before committing it.
5. Fresh performance numbers come from the Buffer connector, if it's connected. YouTube watch time is only in YouTube Studio.
