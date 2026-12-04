# kain-shorts

Short vertical videos promoting the song **"Me and My Death" by KAIN**, posted to **TikTok** and **YouTube Shorts** through the scheduling tool **Buffer**. The repo holds the finished shorts, a library of raw material for making new ones, and notes on what has worked so far.

This README is the main reference. It's written so a new Claude session, or anyone else, can continue the work without the earlier chat history. Start here, then read the files in `docs/`.

---

## 1. Goal

Get people to listen to "Me and My Death". Success is measured by:
- **TikTok:** average watch time per view (how long people stay), then comments and likes.
- **YouTube Shorts:** views, then likes and comments. Buffer has no YouTube watch time; that's only in YouTube Studio.

The aim now is to **make more shorts like the best performers** using real footage, photos and audio the artist sends, instead of more lyric-only clips. See section 5.

---

## 2. Repo layout

| Path | What it is |
|---|---|
| `MAMD_W*.mp4` (repo root) | 40 finished shorts, ready to post (section 3) |
| `source/` | Raw material for new shorts: `footage/`, `photos/`, `audio/` |
| `source/README.md` | Intake rules for new material |
| `source/CATALOG.md` | One row per source file: what's in it and what it's good for |
| `docs/PERFORMANCE.md` | Per-clip results from the Oct 13 to Nov 30 report, plus the full findings |
| `docs/LYRICS.md` | The song's lyrics as they appear on screen, grouped into sections, and which clip covers which section |
| `tools/` | Scripts used to make videos. **Save any script you write here** so the next session can reuse it |
| `CLAUDE.md` | Short standing instructions that Claude Code loads automatically |
| `.gitignore` | Ignores **everything** by default and lists only the allowed file types (section 7) |

---

## 3. The existing shorts

### Technical specs (all 40 files)
- 1080×1920 (9:16 vertical), 30 fps
- H.264 video at about 3.1 Mb/s; AAC audio, stereo, 44.1 kHz, about 197 kb/s
- 6–12 MB each
- Audio is a section of the song itself. There's no voiceover.

### Naming: `MAMD_W<slot>_<style>.mp4`
- **MAMD** = *Me And My Death*.
- **W1–W20** = posting slots. Each slot is one section of the song.
- **Style letter** = the visual treatment. Every slot was made in **two styles with identical audio** (I checked by comparing the audio), so each pair is a clean A/B test of visuals only.

| Slots | Styles | Length | Made |
|---|---|---|---|
| W1–W10 | A and B | 15.1s (W1, W3–W5, W9), 18.8s (W6), 22.5s (W2, W8), 29.7–29.9s (W7, W10) | Committed Oct 26 |
| W11–W15 | D and F | 11.1s (W11–W14), 14.8s (W15) | Committed Oct 27, for Nov 9–20 posting |
| W16–W20 | FL and FS | FL 14.8s, FS 7.4s | Committed Oct 27 |

Some slots repeat the same part of the song. W1 and W2 start identically, W3 and W10 start identically, and W1, W4, W9 and W15 all cover the "girl im fine alone… youll find out where im going when im dead" section. See `docs/LYRICS.md`.

### Shared look (every style)
- Palette: hot pink/magenta (about `#E71C60`), red, cream, near-black (about `#0C0409`).
- Retro pixel / 8-bit bitmap font in all caps, with a slight chromatic-aberration (RGB split) edge.
- Small header at the top: "ME AND MY DEATH" over "KAIN".
- The **cover art** appears in every style: a red curved shape sweeping over a piano keyboard on a beige background.
- An **audio visualizer** of pixel bars near the bottom.
- **Glitch transitions** (RGB split, horizontal slice offsets) between lyric lines.
- Film grain and vignette on top.
- Lyrics appear **line by line in sync with the song**, typed on as they're sung.

### Style by style

| Style | Layout |
|---|---|
| **A** | Cover art cropped **full-screen** as the background. Lyric line in pink pixel text, center screen. Tall pink/red bar visualizer across the bottom third. |
| **B** | **Cover art framed** in a square near the top, on a dark grid background. Lyric text below it. Bar visualizer with a mirrored reflection at the bottom. |
| **D** | **Video-game screen.** "P1 KAIN" top left, an **HP bar** top right that drains as the clip plays. Small cover art in the upper middle. Lyrics typed into an RPG-style **dialogue box** with a "KAIN" name tag. Dim waveform underneath, faint grid background. |
| **F** | **Kinetic typography.** Small cover art at the top. **One huge keyword** from the line fills the middle ("WITH", "STARVING", "DEAD"), with the full line in small text below and the current word highlighted. The **background color changes per line**, cycling through cream, black, hot pink and red. Pixel waveform at the bottom. |
| **FL / FS** | F style, **L**ong (14.8s) and **S**hort (7.4s, the first half of the same clip). |

---

## 4. What performs best (summary; details and numbers in `docs/PERFORMANCE.md`)

Source: "KAIN watch-time ranking: Oct 13 to Nov 30" (Buffer data, read Dec 1, 2026).

**Works:**
1. **A reason to watch beyond the song.** The Dandadan AMV (551 views, 58.7 total minutes watched, 17% of all TikTok watch time), the "doom scrolled" slideshows, the backrooms video (YouTube 899 views and 25 likes, the most likes anywhere), and the dance clips (YouTube's best category at 265 average views, against 106 for lyric clips and 62 for MV clips).
2. **One-off posts made by hand** beat the queued Buffer lyric series (TikTok 4.5s against 2.9s average watch).
3. **Personal, confessional opening lines** in the caption or on screen ("starting to feel depressed guess its that time of year" held 6.0s with 5 comments; "prolly shouldnt post some of the stuff that i said").
4. **Short clips.** 11s clips held 3.6s on average and 15s clips 2.9s. On YouTube, 18–23s clips had the best median views.
5. **Comments follow watch time.** Posts holding 4s or more drew 27 comments; posts under 3s drew 3.

**Doesn't work:**
1. **Long lyric clips.** 29–30s clips were watched for about 9% of their length.
2. **Reposting the same lyric line.** "girl im fine alone" went out four times and fell to 1.4–2.0s.
3. **"i hope you find out where im going when im dead"** was the weakest line on both apps (17 views twice on TikTok, 2 views twice on YouTube).
4. **YouTube at midday.** Median 41 views against 66 in the evening. On TikTok, time of day made no difference.

**A/B style tests (my comparison; see `docs/PERFORMANCE.md`):**
- **A vs B:** B won 5 of 8 slots on YouTube views (W8_B 930, W4_B 310). TikTok was split 4–4. The two versions of a slot went out a week apart, so the result is mixed up with the timing.
- **D vs F:** D won 4 of 5 on YouTube views. F held slightly longer on TikTok (about 3.7s against 2.9s), including W11_F, the best lyric clip (6.03s).
- **FL vs FS:** too few views to tell yet. The short cut held a larger share of its length.

---

## 5. How to make new shorts

### Priorities, in order
1. **Real footage over lyric-only graphics.** Use clips from `source/footage/` (dancing, performing, studio, everyday life, anime or AMV-style edits) with the song underneath.
2. **Open with a confessional hook** in the first second: on-screen text and/or the caption. Good hooks are lines already in the song (see `docs/LYRICS.md`) or plain first-person admissions ("i almost didn't post this one", "wrote this after a 50 hour work week", "i don't text back i just write songs about it").
3. **Keep it to 7–15 seconds.** Never go past about 20s unless the footage itself carries it (the AMV worked at 31.9s).
4. **Rotate song sections.** Avoid the "girl im fine alone" section, which is overused, and the "where im going when im dead" line.
5. **Keep the brand look** when adding graphics: pink/red/cream/black palette, pixel font, cover-art thumbnail, glitch transitions, grain. Real footage can sit inside the frame with these as overlays.

### Output format
- 1080×1920, 30 fps, H.264 (`-c:v libx264 -pix_fmt yuv420p -preset slow -crf 20`), AAC 192k.
- Keep anything important out of the **bottom ~20% and the right ~15%**, where TikTok and YouTube put their buttons and captions.
- Name new shorts by what they are, continuing the pattern, for example `MAMD_DANCE7.mp4`, `MAMD_W21_G.mp4`, `MAMD_FOOTAGE1_A.mp4`. Explain any new style letter in this README.

### Tools available in the cloud session
- `ffmpeg` and `ffprobe` are installed and handle cutting, scaling, overlays, text and audio.
- Python 3 is available. Playwright with Chromium is preinstalled, which can be used to render HTML/CSS frames for typography-heavy styles.
- The scripts that made the original 40 shorts **were not saved**. Recreate the look from the description above and the files themselves, and **commit new scripts to `tools/`**.

### Checking your work
- Pull a few frames with `ffmpeg -ss <t> -i file.mp4 -frames:v 1 out.png` and look at them before committing.
- Check the length and specs with `ffprobe`.

---

## 6. Taking in new material from the artist

When the artist sends clips, photos or audio:
1. Look at every file (frames from videos, the photos themselves) and note what's in it.
2. Give it a short descriptive name and put it in `source/footage/`, `source/photos/` or `source/audio/`.
3. Re-encode videos over about 50 MB to H.264 (GitHub rejects any file over 100 MB; keep the repo under about 2 GB).
4. Add a row to `source/CATALOG.md` with the file, type, length/size, what's in it and what it's good for.
5. **Commit and push each batch right away.** The cloud machine is temporary.

---

## 7. Git notes

- `.gitignore` starts with `*` (ignore everything), then lists exceptions: root `.mp4`, `README.md`, `CLAUDE.md`, `docs/*.md`, everything under `tools/`, and media and `.md` files under `source/`. **A new file type won't be committed until it's added there.** Check `git status` after `git add`.
- Cloud sessions work on a branch named by the session (for example `ccr-…`) and push there. Merging to `main` happens when the artist asks.
- Commits so far: Oct 26 (W1–W10 and .gitignore), Oct 27 (W11–W20), Dec 4 (source library, README, docs).

---

## 8. Data sources and gaps

- **Buffer** (via its connector) has posts and metrics for TikTok and YouTube. It refreshes about once a day.
- YouTube posts are in Buffer only from **Oct 26**, when it was connected.
- **YouTube watch time** and average view duration are only in YouTube Studio.
- Treat results on posts with **under 50 views** as noise.
- Clips mentioned in the analytics that are **not in this repo**: `MAMD_DANCE2`–`6`, `MAMD_MV1`–`5`, `MAMD_WIN3`, plus the AMV, slideshows and backrooms video posted outside Buffer. Add them to `source/` if the artist sends them.
