# kain-shorts

Short vertical videos promoting the song **"Me and My Death" by KAIN**, posted to **TikTok** and **YouTube Shorts**. The repo holds the finished shorts, the Python scripts that render them, the footage and art they're built from, the posting schedule, and notes on what has worked.

This README is the main reference, written so a new Claude session (or anyone) can carry on without the earlier chat history. **Read it, then `CLAUDE.md` and the files in `docs/`.**

Two Claude sessions have worked on this. One ran on the artist's PC (folder `E:\Shorts`) and wrote the render scripts and posting plan. One ran in the cloud and wrote the docs and analysis. Their work was combined on Dec 4, 2026. **The repo is now the only source of truth.** The PC folder is retired: everything needed to render and post is in here, and work happens in cloud sessions.

---

## 1. Goal

Get people to listen to "Me and My Death". Success is measured by:
- **TikTok:** average watch time / % viewed (how long people stay), then comments, likes and shares.
- **YouTube Shorts:** views, then likes and comments. YouTube watch time is only in YouTube Studio.

Direction from the data so far: **real footage and a confessional hook beat lyric-only clips.** See section 6.

---

## 2. Repo layout

| Path | What it is |
|---|---|
| `MAMD_*.mp4` (root) | **Finished shorts**, ready to post (section 3) |
| `render/` | **Python scripts that make the shorts**, plus `sheet_*.png` preview contact sheets (section 4) |
| `footage/` | Raw video: `dance1.mp4` (lip-sync performance), `mv1/` (B-roll of KAIN), `winter/` (Mixkit stock scenery) |
| `src/cover.webp` | The single's cover art. Every script uses it |
| `audio/` | The song as an MP3 (`me_and_my_death.mp3`). 320 kbps; every script needs it (section 4). Never commit the WAV master: the repo is public |
| `photos/` | New photos from the artist (empty so far) |
| `posting/` | The posting schedule and the Metricool import builder (section 5) |
| `docs/CATALOG.md` | Every source file: what's in it, what it's good for, which shorts use it |
| `docs/LYRICS.md` | Full lyrics, song structure, timing grid, lines to avoid, which clip uses which part |
| `docs/PERFORMANCE.md` | Per-clip results from the Oct 13 to Nov 30 report and the full findings |
| `docs/ab_tests.md` | The original A/B test plan (weeks 2–5), the hook list and how a winner is picked |
| `docs/buffer_week1.md` | Week 1 captions and titles as queued in Buffer |
| `docs/matching_week_todo.md` | Nov 28 to Dec 6 plan to post the same video on both apps, and which `host-` branch each video is on |
| `CLAUDE.md` | Standing rules that Claude Code loads automatically |
| `.gitignore` | Ignores **everything** by default and lists only allowed paths (section 8) |

---

## 3. The finished shorts

All are **1080×1920, 30 fps, H.264 + AAC 192k**, with the song's own audio (no voiceover). Lengths follow the song's grid: 7.4s = 2 lyric lines, 11.1s = 3, 14.8s = 4 (one section). See `docs/LYRICS.md`.

### Shared brand look
- Palette (from `mamd.py`): PINK `#FF1F6B`, RED `#E3122D`, BEIGE `#E9D3A8`, INK `#0E0409`, WHITE `#FFF0F0`, DARK `#18040C`.
- A custom **5×7 pixel font** drawn in code (`_G` in `mamd.py`), all caps, usually with a hard drop shadow.
- "ME AND MY DEATH - KAIN" header. Cover art somewhere in the frame.
- Everything reacts to the music: the scripts analyse the song (`Features`: spectrum bands and kick hits) to drive the visualizer bars, punch-ins, glitches and flashes on each kick.
- Lyrics are synced to the song's 130 BPM grid. The word being sung is highlighted.
- Grain, vignette, glitch (RGB split, slice offsets) and stutter loops at line ends.

### Lyric-only series: `MAMD_W<slot>_<style>.mp4`
W1–W20 are posting slots. Each slot was rendered in **two styles with identical audio**, so the two are a clean A/B test of the visuals.

| Style | Slots | Look | Script |
|---|---|---|---|
| **A** | W1–W10 | Cover art full screen behind the lyric, tall pink bar visualizer along the bottom | Not in the repo (older script) |
| **B** | W1–W10 | Cover art framed on a dark grid, lyric below, mirrored bar visualizer | Not in the repo (older script) |
| **D** "Boss fight" | W11–W15 | RPG screen: "P1 KAIN", **HP bar draining**, cover card, lyrics typed into a dialogue box, 8-bit bars | `mamd.py` |
| **F** "Big word" | W11–W20 | One **huge word** at a time with the full line small underneath; the background flashes through the palette on every word. Drawn at 270×480 and scaled 4× for real pixels | `mamd.py` |
| **FS / FL** | W16–W20 | F style, short (7.4s, 2 lines) and long (14.8s, 4 lines) from the same start | `mamd.py` |

### Footage series

| Files | What | Script |
|---|---|---|
| `MAMD_DANCE1`–`6` | **KAIN lip-syncing the chorus** (`footage/dance1.mp4`), cut on every beat, big-word lyrics, a hook caption for the first 5s. Each variant has its own look and hook: 1 "approved edit" ("i almost didn't post this one"), 2 **Arcade** HUD + combo counter ("send this to whoever's living in your head"), 3 **Bloodline** all red + VHS ("wrote this after a 50 hour work week"), 4 **Strobe** double-time cuts ("does this sound like a hit or should i quit?"), 5 **Film** letterbox + pink light leaks ("i almost didn't post this one"), 6 **Mirror** splits + tilts ("pov: you made a song about your own death") | `dance.py` |
| `MAMD_DANCE7` | Approved by the artist on Dec 5, 2026. Multi-location lip-sync of chorus 1 from the Dec 4 shoot: cuts every 2 beats between the string-lights room, car, bedroom chair and outside at dusk. Each shot is re-anchored to the chorus line it falls in, using the sync map in `docs/CATALOG.md`. Hook "wrote this after a 50 hour work week" | `dance.py` (`clips="DEC4"`) |
| `MAMD_DANCE8`–`12` | Made Dec 5, 2026 for the Dec 6–12 week. Same Dec 4 multi-location lip-sync as DANCE7, with the DANCE1–6 looks: 8 **Film** on chorus 2 ("i almost didn't post this one"), 9 **Arcade** HUD on the final chorus ("send this to whoever's living in your head"), 10 **Mirror** on chorus 1 ("pov: you made a song about your own death"), 11 **Strobe** 7.4s on chorus 2 ("does this sound like a hit or should i quit?"), 12 **Bloodline** red VHS 7.4s on chorus 1 ("posting this before i talk myself out of it") | `dance.py` (`clips="DEC4"`) |
| `MAMD_MV6`–`9` | Made Dec 5, 2026. Music-video cuts using the Dec 4 night B-roll (streets, lamp, wet lot, tower, walking feet) and the non-synced performance shots: MV6 hook ("starting to feel depressed guess its that time of year"), MV7 verse 1b noir ("i don't text back i just write songs about it"), MV8 verse 2 lines 1–3 ("this one's for the lonely ones"), MV9 verse 3 lines 3–4 into the chorus, strobe ("prolly shouldnt post this") | `mv.py` |
| `MAMD_MV1`–`5` | **Music video**: B-roll of KAIN (`footage/mv1/`, the red room, notebook, fridge, couch, cat) cut to the beat, one shot group per lyric line, chosen to match the meaning. Speed ramps, stutters, cover-art flashes. MV1 hook section, MV2 verse 1b (noir), MV3 verse 2 (rose, slow), MV4 chorus (fast, strobes), MV5 underwater intro | `mv.py` |
| `MAMD_SC1`, `SC2` | Alternate cuts of MV1/MV2 shots on the 2nd and final chorus, no hook caption | `mv.py` |
| `MAMD_DRIVE` | MV5 re-cut with hook "for the drive home" | `mv.py` |
| `MAMD_WIN1`–`5` | **Winter edits**: Mixkit snow scenery, cinematic grade (teal shadows, warm highlights, matte blacks, bloom, letterbox), snow overlay, big-word lyrics, seasonal hooks ("december already and i still feel like it's march", "4:30 sunsets hit different…", "i don't text back i just write songs about it", "for everyone with sunday scaries", "it's friday. do one nice thing for a small artist") | `winter.py` |
| `MAMD_LYR1`, `LYR2` | Quiet lyric clips: two lines over a dark, blurred, slowly drifting cover; words light up as they're sung | `lyric.py` |

---

## 4. Rendering

### Setup
```
pip install numpy pillow imageio-ffmpeg
```
`imageio-ffmpeg` brings its own ffmpeg. Scripts run from the repo root with Python 3.

In the cloud, the **"kain-shorts" environment** runs this install automatically when a session starts, so sessions on that environment can render straight away. Sessions on another environment run the `pip install` line once by hand.

### The song file (required)
Every script reads the song through `SONG` in `render/mamd.py`, which looks in this order:
1. the `MAMD_SONG` environment variable
2. `audio/me_and_my_death.mp3` (the repo copy, a high-bitrate MP3)
3. `D:\FL Studio DATA\FL Studio\Projects\Templates\Beats\remember my death\me and my death FINAL BOUNCE.wav` (the WAV master on the artist's PC)

**The repo is public** (Buffer pulls videos through jsDelivr, which only works for public repos), so only the MP3 is committed. `.gitignore` blocks `.wav`, `.flac` and `.aif(f)` everywhere. The MP3 starts 29 ms later than the WAV (encoder padding). `SONG_DELAY` in `mamd.py` corrects for it on every read; with it, a re-render of W11_D lines up with the original to within 0.1 ms.

**Render times in a cloud session:** a `mamd.py` short takes about 20s; `--sheet` previews take 2s (`mamd`), 25s (`lyric`), 2–3 min (`dance`, `mv`, `winter`). Tested Dec 4, 2026.

### Commands
```
python render/mamd.py                 # all W11–W20 jobs
python render/mamd.py W11_D W12_F     # specific jobs
python render/mamd.py --sheet W11_D   # preview contact sheet only (fast)
python render/dance.py 2 3            # DANCE variants (no args = 2–6)
python render/mv.py MV1 SC1 DRIVE     # music-video cuts (no args = MV2–MV5)
python render/winter.py WIN1          # winter edits
python render/lyric.py LYR1 LYR2      # quiet lyric clips
```
Shorts are written to the repo root as `MAMD_<id>.mp4`; sheets go to `render/sheet_<id>.png`.

### How to make a new one
Each script has a `JOBS` (or `VARIANTS`) dictionary at the top. **Add an entry instead of writing a new script.**
- Pick the song part with `at(section, line)` and a length of 2, 3 or 4 lines (`docs/LYRICS.md`).
- Set a `hook`: the caption shown for the first few seconds.
- For `mv.py`, list shots as `(beats, clip, in point, speed, punch-in, look, ramp)`; the beats per line must add up to 8.
- For `winter.py`, list shots as `(clip, start, beats, pan from, pan to)`; there's an assert that checks the beat total.
- **Multi-clip lip-sync** (`dance.py`): add the clips to `SOURCES` with a face anchor and a sync (`("song", d)` if the song is audible, or `("lines", starts, tempo)` for a cappella takes), then give a variant `clips=` and an `order` of 16 clip keys (one per 2 beats). See variant 7.
- For new footage, add the file to `footage/`, give it a key in the script's `CLIPS`, and note the fps and a punch-in anchor (where the face is).
- Render a `--sheet` first, look at it, then render the video.

### Export settings the scripts use
`libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p`, AAC 192k, `+faststart`, with short audio fades in and out.

---

## 5. Posting

- **Buffer** (free plan) posts to TikTok and YouTube. Limits: **10 scheduled posts per channel**, and **2 YouTube posts per 24h**.
- Buffer needs a public link to each video. **jsDelivr will not serve from `main`** (the repo is over its size limit), so keep each host branch to about 2–3 videos (under ~40 MB). The PC session pushed batches of finished shorts to throwaway **`host-…` branches** on GitHub and gave Buffer **jsDelivr** links:
  `https://cdn.jsdelivr.net/gh/OnyCollide/kain-shorts@<commit>/<file>`
  `docs/matching_week_todo.md` says which commit holds which file. Don't delete those branches while posts that use them are still queued.
- **KAIN normally doesn't post on Saturday or Sunday.** Schedule new posts Monday–Friday.
- `posting/schedule.csv` lists all planned posts: file, date, time (Central), YouTube title and description, TikTok caption, and the status on each platform.
- `posting/build_metricool.py` turns that schedule into `posting/metricool_import.csv` for bulk import into **Metricool** (an alternative scheduler). It needs public video links in `posting/links.csv`. Run it with `python posting/build_metricool.py`.
- Captions follow `<hook or lyric> | Me and My Death - KAIN` plus hashtags `#newmusic #originalsong #indieartist #flstudio #musicproducer #lyrics #8bit #fyp`. YouTube titles end in `#Shorts`.
- **How the A/B tests ran** (`docs/ab_tests.md`): post both variants of a slot on the same day, swap which one gets the midday slot each day, check results 48h after posting, and pick the variant that wins on average % viewed on 4 of 5 days.

---

## 6. What performs best (details in `docs/PERFORMANCE.md`)

From "KAIN watch-time ranking: Oct 13 to Nov 30" (Buffer data, Dec 1, 2026).

**Works**
1. **A reason to watch beyond the song.** The Dandadan AMV (551 views, 58.7 total minutes, 17% of all TikTok watch time), the "doom scrolled" slideshows, the backrooms video (899 YouTube views and 25 likes, the most likes anywhere), and the **dance clips** (YouTube's best category: 265 average views, against 106 for lyric clips and 62 for MV clips; DANCE6 reached 730).
2. **One-off posts made by hand** beat the queued lyric series (TikTok 4.5s against 2.9s average watch).
3. **Confessional opening lines.** "starting to feel depressed guess its that time of year" held 6.0s with 5 comments.
4. **Short clips.** On TikTok, 11s clips held 3.6s and 15s clips 2.9s.
5. **Comments follow watch time.** Posts holding 4s or more drew 27 comments; posts under 3s drew 3.

**Doesn't work**
1. Long lyric clips (29–30s were watched for about 9% of their length).
2. Reposting the same lyric line ("girl im fine alone" fell to 1.4–2.0s).
3. "i hope you find out where im going when im dead" was the weakest everywhere.
4. YouTube at midday (median 41 views against 66 in the evening). On TikTok, time of day made no difference.

**A/B results** (sample sizes small): B beat A on YouTube in 5 of 8 slots; TikTok split 4–4. D beat F on YouTube in 4 of 5; F held slightly longer on TikTok (about 3.7s against 2.9s). FS vs FL is too early to call.

**Not yet measured:** WIN1–5, LYR1–2, SC1–2, DRIVE, and most W16–W20 posted from Nov 28 onwards.

---

## 7. Making the next batch

1. **Footage first.** Lip-sync or performance (like `dance.py`) and real-life B-roll (like `mv.py`) over lyric-only graphics. Ask the artist for new footage; anything they send goes in `footage/` and `docs/CATALOG.md`.
2. **Hook in the first second.** Confessional, first person. Proven: "starting to feel depressed…", "wrote this after a 50 hour work week", "pov: you made a song about your own death", "this one's for the lonely ones".
3. **7–15 seconds.** Rarely longer.
4. **Rotate song parts.** The chorus is overused; verse 2 (lines 1–3), the hook, and verse 3 lines 3–4 are fresher.
5. **Never put the ⚠ lines on screen or in a hook** (violence, self-harm, drugs; listed in `docs/LYRICS.md`). TikTok limits reach on them.
6. Keep text out of the **bottom ~20% and right ~15%**, where the app buttons and captions sit.
7. Name new shorts `MAMD_<TYPE><n>.mp4` (for example `MAMD_DANCE7`, `MAMD_MV6`) and describe any new type in section 3.

---

## 8. Git notes

- `.gitignore` starts with `*` (ignore everything) and then allows specific paths: root `.mp4` files and docs, `docs/*.md`, `posting/*.py|csv`, `render/*.py|png`, `src/*`, and media under `footage/` and `photos/`, and MP3s in `audio/`. Lossless audio (`.wav`, `.flac`, `.aif`) is blocked everywhere because the repo is public. **Anything else is silently skipped.** Add a rule before committing a new kind of file, then check `git status`.
- **The repo is public** and has to stay that way for Buffer's jsDelivr links. Everything in it can be downloaded by anyone with the link.
- GitHub rejects files over 100 MB. Keep the whole repo under about 2 GB (it's about 1 GB now).
- Cloud sessions work on a session branch (`ccr-…`) and push there. Merging to `main` happens when the artist asks.
- `host-…` branches are video hosting for Buffer (section 5), not work branches.
- `local-folder` is the branch the retired PC folder was pushed to. Its contents are already merged; it can be ignored.

---

## 9. Data sources and gaps

- **Buffer** (via its connector) has posts and metrics for TikTok and YouTube from Oct 26. It refreshes about daily.
- **YouTube watch time** is only in YouTube Studio.
- Treat results on posts with **under 50 views** as noise.
- Missing from the repo: the old A/B render script, the source footage for the AMV, slideshows and backrooms video, and the artist's other photos.
