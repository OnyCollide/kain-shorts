# Instructions for Claude

This repo makes short vertical videos promoting "Me and My Death" by KAIN, for TikTok and YouTube Shorts. **Read `README.md` first**, then `docs/LYRICS.md`, `docs/CATALOG.md` and `docs/PERFORMANCE.md`.

Standing rules:
- **Render with the existing scripts in `render/`.** Add a job to the right script's `JOBS` dict instead of writing a new script. Render a `--sheet` preview and look at it before the full video. If you do need a new script, put it in `render/` and import the shared helpers from `mamd.py`.
- The scripts need the song at `audio/me_and_my_death.mp3`. If it's missing, ask the artist to upload it; don't try to work around it.
- **The repo is public** (Buffer needs that). Never commit the WAV master or any lossless audio; `.gitignore` blocks `.wav`, `.flac` and `.aif(f)`.
- When the artist sends clips, photos or audio: look at each one, give it a clear name, put it in `footage/`, `photos/` or `audio/`, re-encode videos over about 50 MB, add a row to `docs/CATALOG.md`, then **commit and push straight away**.
- New shorts: 1080×1920, 30 fps, H.264 + AAC, **7–15 seconds**, a confessional hook in the first second, real footage where possible, the brand look. Keep text out of the bottom ~20% and right ~15%.
- **Never show the ⚠ lyric lines** (violence, self-harm, drugs; see `docs/LYRICS.md`) on screen or use them as hooks. Avoid the overused "girl im fine alone" chorus and "where im going when im dead" as hooks.
- `.gitignore` ignores everything not on its list. Add new paths or file types there before committing.
- Don't delete `host-…` branches; Buffer posts link to videos on them.
- When there's new performance data, add it to `docs/PERFORMANCE.md` (keep the old numbers) and update section 6 of `README.md`.
- Don't post or schedule anything in Buffer without the artist's go-ahead.
