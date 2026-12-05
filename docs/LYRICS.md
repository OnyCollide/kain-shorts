# Lyrics, song structure and timing

Source of truth: the `TIMELINE` in `render/mamd.py`, which every render script uses to sync lyrics. Lyrics are written as KAIN writes them (lowercase, no apostrophes).

## Timing grid

- **130 BPM.** One beat = 0.4615s.
- **One lyric line = 2 bars = 8 beats = 3.69s** (`LINE`).
- **One section = 4 lines = 8 bars = 32 beats = 14.77s** (`SEC`).
- Text appears 0.15s before the downbeat (`PRE`).
- `at(section, line)` in `mamd.py` gives the song time where a section/line starts. For example `at(5, 1)` is the 2nd line of section 5.
- The song ends at 9 × SEC ≈ 132.9s.

That's why the shorts are 7.4s (2 lines), 11.1s (3 lines) or 14.8s (4 lines, one section).

## Song structure

| # | Section | Starts | Lines |
|---|---|---|---|
| 0 | **Intro** (EQ'd "underwater") | 0.0s | baby wont you slide with me / wont you die with me / wont you love with me / wont you lie with me, then the same again (timed by hand, not on the grid) |
| 1 | **Chorus** | 14.6s | girl im fine alone so just get out of my head / you dont know bout me and my death / all these hoes are all praying on my death / youll find out where im going when im dead |
| 2 | **Verse 1a** | 29.4s | i dont want to die yet i just want your love / hard to get it from you i gon have it rough / ⚠ i cant get you love i gon have some drugs / no its not the same but its close enough |
| 3 | **Verse 1b** | 44.2s | so i been locked in making these beats / i just wanna get famous maybe get some food to eat / i been damn near starving working 50 hour weeks / you know how it is tho thats enough from me |
| 4 | **Chorus** | 58.9s | (same as 1) |
| 5 | **Hook** | 73.7s | looking at the sky baby wishin you were near / starting to feel depressed guess its that time of year / i still feel alone even when your here / middle of the night called your name you dont care |
| 6 | **Verse 2** | 88.5s | so i guess i really am just back by my lonely / sorry baby guess you really dont get to know me / i cant get you out my head why you all up on me / ⚠ shot you in the head now you walkin like a zombie |
| 7 | **Verse 3** | 103.2s | ⚠ wish i would have shot myself instead / ⚠ i would kill to feel how it feels to be dead / prolly shouldnt post some of the stuff that i said / gotta get it out my head get it out my head |
| 8 | **Chorus** | 118.0s | (same as 1) |

⚠ = **don't show on screen or use as a hook.** TikTok often limits reach on self-harm, violence and drug references. Clips that would include these lines stop before them (for example WIN4 and MV3 use only the first 3 lines of verse 2).

Chorus line 3 is "**all** these hoes are all praying on my death". Older renders said "I know all these…". W15 and W18 were re-rendered with the fix on Nov 3.

## Which clip uses which part

| Clip(s) | Section and lines | Length |
|---|---|---|
| W1, W4, W9 | Chorus | 15.1s |
| W2 | Chorus into verse 1a | 22.5s |
| W3 | Verse 1b | 15.1s |
| W5 | Hook | 15.1s |
| W6 | End of hook into verse 2 | 18.8s |
| W7 | Intro into chorus | 29.7s |
| W8 | Verse 3 (lines 3–4) into chorus | 22.5s |
| W10 | Verse 1b into chorus | 29.9s |
| W11 | Hook, lines 2–4 (`at(5,1)`) | 11.1s |
| W12 | Verse 3, lines 3–4, then chorus line 1 (`at(7,2)`) | 11.1s |
| W13 | Verse 1b, lines 2–4 (`at(3,1)`) | 11.1s |
| W14 | Verse 2, lines 1–3 (`at(6,0)`) | 11.1s |
| W15 | Chorus 2 (`at(4,0)`) | 14.8s |
| W16 FS/FL | Intro | 7.4 / 14.8s |
| W17 FS/FL | Verse 1b from line 3 (`at(3,2)`) | 7.4 / 14.8s |
| W18 FS/FL | Chorus from line 2 (`at(1,1)`) | 7.4 / 14.8s |
| W19 FS/FL | Verse 1b (`at(3)`) | 7.4 / 14.8s |
| W20 FS/FL | Hook (`at(5)`) | 7.4 / 14.8s |
| DANCE1–7, DANCE10 | Chorus 1 (lip-sync) | 14.8s |
| DANCE8 | Chorus 2 (`at(4)`, lip-sync) | 14.8s |
| DANCE9 | Final chorus (`at(8)`, lip-sync) | 14.8s |
| DANCE11 | Chorus 2, lines 1–2 | 7.4s |
| DANCE12 | Chorus 1, lines 1–2 | 7.4s |
| MV6 | Hook (`at(5)`) | 14.8s |
| MV7 | Verse 1b (`at(3)`) | 14.8s |
| MV8 | Verse 2, lines 1–3 (`at(6)`) | 11.1s |
| MV9 | Verse 3 lines 3–4, then chorus line 1 (`at(7,2)`) | 11.1s |
| MV1, WIN1 | Hook | 14.8s |
| MV2, WIN2 | Verse 1b | 14.8s |
| MV3, WIN4 | Verse 2, lines 1–3 | 11.1s |
| MV4 | Chorus 1 | 14.8s |
| MV5, DRIVE | Intro | 14.6s |
| SC1, WIN3 | Chorus 2 | 14.8s |
| SC2, WIN5 | Final chorus | 14.8s |
| LYR1 | Hook, lines 3–4 | 7.4s |
| LYR2 | Chorus, lines 1–2 | 7.4s |

The chorus is by far the most used section. Verse 2, verse 3 lines 3–4, and the hook are the least worn out.

## Hook lines ranked by performance

Captions and on-screen openers, by TikTok average watch time (details in `PERFORMANCE.md`):

**Strong**
- "starting to feel depressed guess its that time of year": 6.03s, the best lyric clip
- "prolly shouldnt post some of the stuff that i said": 4.05s; 336 YouTube views
- "this one's for the lonely ones" (MV3): 3.93s
- "wrote this after a 50 hour work week" (DANCE3, MV2): 4.75s
- "pov: you made a song about your own death" (DANCE6): 730 YouTube views

**Weak**
- "i hope you find out where im going when im dead": 1.27–1.81s, 2 YouTube views
- "girl im fine alone so just get out of my head": overused, down to 1.4–2.0s
- "you dont know bout me and my death" as an opener: 1.46s
