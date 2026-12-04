# Instructions for Claude

This repo holds short vertical videos promoting "Me and My Death" by KAIN, for TikTok and YouTube Shorts. **Read `README.md` first**, then `docs/PERFORMANCE.md`, `docs/LYRICS.md` and `source/CATALOG.md`.

Standing rules:
- When the artist sends clips, photos or audio: look at each one, name it, file it under `source/`, re-encode videos over about 50 MB, add a row to `source/CATALOG.md`, then **commit and push straight away**.
- New shorts: 1080×1920, 30 fps, H.264 + AAC, **7–15 seconds**, confessional hook in the first second, real footage where possible, brand look (pink/red/cream/black, pixel font, cover-art thumbnail, glitch, grain). Keep text out of the bottom ~20% and right ~15%.
- Don't reuse the overused "girl im fine alone" section or the line "where im going when im dead" as a hook.
- Save every script you write to `tools/` so the next session can reuse it.
- `.gitignore` ignores everything not on its list. Add new file types there before committing.
- When there's new performance data, update `docs/PERFORMANCE.md` and section 4 of `README.md`.
