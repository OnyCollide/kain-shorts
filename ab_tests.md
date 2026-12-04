# Me and My Death: A/B test plan

Each day posts the **same audio clip twice**, once per variant. Only one thing changes between the two. Which variant gets the morning slot flips every day, so posting time evens out across the week. Both platforms get the same two videos, which also gives a YouTube vs TikTok comparison for free.

| Week | Dates | What's tested | Variant 1 | Variant 2 |
|---|---|---|---|---|
| 2 | Nov 2–6 | Look (already queued in the plan) | **A** full-screen cover + bars | **B** dark grid + cover card |
| 3 | Nov 9–13 | New look | **D** "Boss fight": RPG dialogue box, draining HP bar | **F** "Big word": one huge word at a time, palette flashes |
| 4 | Nov 16–20 | Footage + hook | Dance edit every evening at 18:30 (lip-sync, chorus) | Music video every midday (B-roll cut to a different song section each day) |
| 5 | Nov 23–27 | Length | **FS** "Big word", 7.4 s loop (2 lines) | **FL** "Big word", 14.8 s (4 lines, same start) |

## Week 4: dance edits (your own footage)

Same footage and edit in all five; each has its own look and opening hook. All go up at 18:30 so time of day doesn't skew the comparison. A winner here could be the hook or the look; re-render the winning look with each hook to tell which.

| Day | File | Look | Hook (research rank, 7 = best) |
|---|---|---|---|
| Mon | MAMD_DANCE5 | Film: letterbox, pink light leaks | I almost didn't post this one (7) |
| Tue | MAMD_DANCE2 | Arcade: HP bar, combo counter | Send this to whoever's living in your head (6) |
| Wed | MAMD_DANCE3 | Bloodline: red grade, heavy glitch, VHS | Wrote this after a 50 hour work week (5) |
| Wed 12:30 | MAMD_MV1 | Music video: B-roll cut to "looking at the sky" (render/mv.py) | Send this to whoever's living in your head (6) |
| Thu | MAMD_DANCE6 | Mirror: split face, tilts | POV: you made a song about your own death (3) |
| Fri | MAMD_DANCE4 | Strobe: double-time cuts | Does this sound like a hit or should I quit? (4) |
| Mon 11:30 | MAMD_MV3 | Music video: verse 2 "back by my lonely", rose, slow (11 s) | This one's for the lonely ones (new) |
| Tue 11:00 | MAMD_MV2 | Music video: verse 1 "locked in making these beats", noir B&W | Wrote this after a 50 hour work week (5) |
| Thu 12:00 | MAMD_MV4 | Music video: chorus, fast cuts, red room, strobes | I almost didn't post this one (7) |
| Fri 11:30 | MAMD_MV5 | Music video: underwater intro, dreamy, slow-mo | Play this at 2am with the lights off (new) |

Midday vs evening compares B-roll music video against lip-sync performance, every day. Render with `python render/mv.py MV2` etc.

## Daily clips

| Day | Week 3 (D vs F) | Week 5 (FS vs FL) |
|---|---|---|
| Mon | starting to feel depressed guess its that time of year | baby wont you slide with me (underwater intro) |
| Tue | prolly shouldnt post some of the stuff that i said | i been damn near starving working 50 hour weeks |
| Wed | i just wanna get famous maybe get some food to eat | you dont know bout me and my death |
| Thu | so i guess i really am just back by my lonely | so i been locked in making these beats |
| Fri | girl im fine alone so just get out of my head | looking at the sky baby wishin you were near |

## How to pick a winner

Check each post **48 h after it goes up** and log:
- **Views** (TikTok: views, YouTube: Shorts views)
- **Avg % viewed / viewed vs swiped away**: the most important metric for shorts
- **Likes + shares + saves per 1,000 views**

A variant wins when it beats the other on avg % viewed on at least 4 of 5 days. For week 5, also look at whether the short loop gets rewatches (avg % viewed above 100%).

The week 3 winner becomes the default look. The week 5 result sets the default length.

## Left out on purpose

These lines aren't used as hooks because TikTok often limits reach on self-harm, violence or drug references:
- "shot you in the head"
- "wish i would have shot myself"
- "i would kill to feel..."
- "...have some drugs"

## Re-rendering

```
python render/mamd.py              # all jobs
python render/mamd.py W11_D        # one video
python render/mamd.py --sheet W11_D  # 6-frame preview PNG only
```

Clips and styles are set in `JOBS` at the top of `render/mamd.py`.
