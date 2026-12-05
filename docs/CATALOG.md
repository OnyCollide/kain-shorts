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

17 phone clips recorded Dec 4, 2026. Shot vertically (stored landscape with a rotation flag; ffmpeg rotates them automatically). Same outfit throughout: black Reebok tee, glasses. **Whether the song is audible in the performance clips hasn't been confirmed.** Automatic syncing against the song found no reliable match except possibly `perf_chair_02` (at about the first chorus, song time 15.0s). Ask the artist which song part each performance was rapped to before syncing lyrics.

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
