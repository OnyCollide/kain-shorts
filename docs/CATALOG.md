# Source material catalog

One row per source file: what's in it and what it's good for. **Add a row whenever new material comes in.**

## Footage of KAIN (`footage/`)

| File | Size | What's in it | Used in |
|---|---|---|---|
| `footage/dance1.mp4` | 10 MB | Phone video of KAIN lip-syncing / performing to the song. It's synced to the master by its own audio: song time = clip time + 11.168s (`OFFSET` in `dance.py`) | DANCE1–6 |
| `footage/mv1/VID_20261103_193722282.mp4` ("wall") | 6 MB | Red room, head tips back, looking up. 33 fps, 3.8s | MV1–5, SC1–2, DRIVE |
| `footage/mv1/VID_20261103_193722282_1.mp4` ("palm") | 6 MB | Red room, hand over face. 33 fps, 3.7s | same |
| `footage/mv1/VID_20261103_194626234.mp4` ("write") | 12 MB | Writing in a notebook at night. 33 fps, 10s | same |
| `footage/mv1/VID_20261103_195021840.mp4` ("fridge") | 5 MB | Leaning on the fridge, facepalm. **49 fps**, good for slow motion. 4.9s | same |
| `footage/mv1/VID_20261103_195214135.mp4` ("couch") | 13 MB | On the couch flipping channels with the remote, hand over mouth. 33 fps, 13s | same |
| `footage/mv1/VID_20261103_195634761.mp4` ("cat") | 3 MB | Lying down with the cat, goes in and out of focus. 33 fps, 8.3s | same |

The short names in quotes are the keys in `CLIPS` in `render/mv.py`.

## Dec 4 shoot (`footage/dec4/`)

17 phone clips recorded Dec 4, 2026. Shot vertically (stored landscape with a rotation flag; ffmpeg rotates them automatically). Same outfit throughout: black Reebok tee, glasses.

**Song and sync (confirmed by the artist):** every performance clip is KAIN rapping **the chorus**. The song was playing out loud only in `perf_chair_01` and `perf_chair_02`, and in `perf_chair_01` it only comes in during the last second or so. Everything else is a cappella.

**Sync map** (worked out Dec 5, 2026; see below for method). "Line starts" are clip times where each chorus line begins, in order: 1 "girl im fine alone…", 2 "you dont know bout me…", 3 "all these hoes…", 4 "youll find out where im going…", then the chorus repeats. "Tempo" is how fast KAIN raps relative to the song (1.00 = exactly 130 BPM).

| Clip | Confidence | Line starts (clip time) | Tempo |
|---|---|---|---|
| `perf_chair_02` | **Exact** (song audible) | song time = clip time **+ 15.00s**, so lines at 3.46, 7.15, 10.84s, then verse 1a at 14.54s | 1.00 |
| `perf_car_01` | Good | 0.54, 4.32, 8.11, 11.89 (chorus again at 15.68) | 1.025 |
| `perf_lights_01` | Good | 4.94, 8.56, 12.18, 15.79 (19.41 = chorus again; silent before 4.9s) | 0.98 |
| `perf_lights_02` | Good | 0.54, 4.16, 7.78, 11.40 | 0.98 |
| `perf_outside_dusk` | Fair | 1.64, 5.07, 8.51, 11.94, 15.38 | 0.93 (raps fast) |
| `perf_night_hoodie` | Weak (very quiet delivery) | ~0.26, 4.03, 7.79 | ~1.02 |
| `perf_chair_01`, `perf_car_02` | None | too short or no clear rapping; use as B-roll | n/a |

**Used in:** DANCE7–12 (`perf_chair_02`, `perf_car_01`, `perf_lights_01`, `perf_lights_02`, `perf_outside_dusk`; the `DEC4` source set in `dance.py`). The B-roll and the non-synced performance clips (`perf_chair_01`, `perf_car_02`, `perf_night_hoodie`) are in MV6–9 (`CLIPS` in `mv.py`). `broll_street_night_03` is unused because of its readable storefronts, and `broll_streetlight_01` is cropped above the business sign. The artist approved its lip-sync on Dec 5, 2026, so these line starts are good enough as they are.

How it was found: the song is too quiet on the phone mic to match directly (only `perf_chair_02` matched, at 15.00s in every window). For the a cappella clips, a line grid (one line = 3.69s at 130 BPM, tempo allowed ±8%) was fitted to the pauses in KAIN's voice. Tested on `perf_chair_02`, it put the lines within 0.1s of the true sync. That's fine for cuts of 1–2 beats, but **each shot should be re-anchored to its own line start** rather than letting a whole clip run, because a cappella timing drifts. It's assumed that the first rapped line is chorus line 1. Check the first render by eye.

**Performance (KAIN rapping or lip-syncing to camera)**

| File | Length | fps | What's in it |
|---|---|---|---|
| `perf_chair_01.mp4` | 8.1s | 30 | Bedroom, gaming chair, white door behind. Looks off, then down, then leans into a close-up |
| `perf_chair_02.mp4` | 18.1s | **49** (smooth slow-mo) | Same room. Animated rapping with hand gestures, leans in and tilts head |
| `perf_car_01.mp4` | 17.2s | 30 | In the car at dusk, phone on the dash. Rapping, hand to face |
| `perf_car_02.mp4` | 3.3s | 30 | Car, seatbelt on, head tipped back against the seat, low angle |
| `perf_outside_dusk.mp4` | 19.5s | ~26, variable | Handheld, moving, outside at dusk then indoors. Restless and energetic |
| `perf_lights_01.mp4` | 20.4s | 30 | Room with **coloured string lights** and a drop ceiling. Hand on chin, tapping temple, very expressive |
| `perf_lights_02.mp4` | 18.3s | 30 | Same room, close and moving, pointing at himself and the camera, ends in a wide shot |
| `perf_night_hoodie.mp4` | 10.7s | ~25, variable | Outside at night in a dark graphic hoodie, lit by a porch light. Moody |

**B-roll**

| File | Length | fps | What's in it |
|---|---|---|---|
| `broll_wet_lot.mp4` | 4.8s | 30 | Wet gravel lot, puddles, overcast; a car passes in the background |
| `broll_lot_tower.mp4` | 3.7s | 30 | Empty lot, radio tower and a low building under a grey sky |
| `broll_streetlight_01.mp4` | 1.7s | 25 | Streetlight switching on at dusk; a business sign is readable |
| `broll_streetlight_02.mp4` | 3.0s | 25 | Lamp post, railroad crossing sign, bare trees; ends on a car blurring past |
| `broll_lamp.mp4` | 3.0s | 30 | Warm floor lamp indoors, static. Good for "middle of the night" |
| `broll_walking_feet.mp4` | 4.1s | ~26, variable | POV walking on gravel at night, white sneakers |
| `broll_street_night_01.mp4` | 7.7s | 30 | Blue hour, a lit building across a wet road |
| `broll_street_night_02.mp4` | 4.7s | 25 | Main street at night, wet sidewalk, pink lamp, old brick building |
| `broll_street_night_03.mp4` | 4.5s | 25 | Storefronts and a stop sign at night, wet road |

Good lyric matches: night street and lamp shots for the hook ("looking at the sky", "middle of the night"); car shots for verse 1b ("50 hour weeks") or the hook "for the drive home"; string-lights room performances for the chorus.

## Winter scenery (`footage/winter/`)

28 free **Mixkit** stock clips (no people), 16:9, cropped to vertical by `render/winter.py`. File names are Mixkit IDs.

| Group | Clips | Notes |
|---|---|---|
| Night | w27776, w10180, w19239, w35494, w34873, w41949, w30904, w4281, w17164, w42782 | Starry skies, night forest, distant town lights, car in snow |
| Day | w25106, w30416, w3317, w3352, w35040, w9759, w2612, w3350 | Snowy forest, mountains, sun over valley, fireplace |
| Snow overlays | w8471, w8451, w27439 | Falling snow, screened over every shot |
| Unassigned | w27377, w8353, w8424 | In the folder but not in either list in `winter.py` |

## Stills (`src/`, `photos/`)

| File | What it is |
|---|---|
| `src/cover.webp` | The single's cover art: a red curved shape sweeping over a piano keyboard on beige. Used by every script |
| `photos/` | Empty. Put new photos from the artist here |

## Audio (`audio/`)

| File | What it is |
|---|---|
| `audio/me_and_my_death.mp3` | The full song, 2:28, MP3 320 kbps, 44.1 kHz stereo, 5.9 MB. Starts 29 ms later than the WAV (corrected by `SONG_DELAY` in `mamd.py`). Every render script needs it (see `SONG` in `render/mamd.py`). The WAV master stays on the artist's PC (`D:\FL Studio DATA\FL Studio\Projects\Templates\Beats\remember my death\`) and is never committed, because the repo is public |

## Render previews (`render/sheet_*.png`)

Contact sheets (preview frames) that the scripts made with `--sheet`, one per finished clip. Use them to see a style without opening the video.
