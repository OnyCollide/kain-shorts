"""Winter edits: free Mixkit scenery clips (no people), cut on the beat, cinematic grade.

Grade: softened saturation, S-curve, teal shadows / warm highlights, lifted (matte) blacks,
highlight bloom, vignette, grain and letterbox bars. A snow layer is screened over every shot.
Lyrics in the Big-word style: the sung word large, the whole line small under it.

Usage: python render/winter.py [WIN1 WIN2 ...] [--sheet]
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamd import FF, SONG, SONG_DELAY, ROOT, LINE, BEAT, SEC, PRE, PINK, INK, WHITE, Features, BigWord, line_at, wrap, load_audio, at
from dance import text

W, H, FPS = 1080, 1920, 30
CLIPS = os.path.join(ROOT, "footage", "winter")
BAR = 170          # letterbox bar height
HOOK_SECS = 3.6
DIM = (120, 125, 140)

NIGHT = ["w27776", "w10180", "w19239", "w35494", "w34873", "w41949", "w30904", "w4281", "w17164", "w42782"]
DAY = ["w25106", "w30416", "w3317", "w3352", "w35040", "w9759", "w2612", "w3350"]

# shot = (clip, clip start s, beats, pan from, pan to)  pan: 0 = left edge, 1 = right edge of the 16:9 frame
JOBS = {
    # Tue 12/1 TikTok: "december already and i still feel like it's march" -> "looking at the sky ... that time of year"
    "WIN1": dict(start=at(5), lines=4, warm=0.6, snow="w8471", seed=11,
                 hook="DECEMBER ALREADY AND I STILL FEEL LIKE IT'S MARCH",
                 shots=[("w35494", 2, 8, .7, .55), ("w19239", 1, 4, .3, .45), ("w27776", 4, 4, .5, .35),
                        ("w10180", 1, 4, .4, .6), ("w41949", 0, 4, .5, .6), ("w34873", 2, 4, .7, .55),
                        ("w30904", 0, 4, .45, .6)]),
    # Thu 12/3 TikTok: "4:30 sunsets hit different when you're already tired" -> "so i been locked in making these beats"
    "WIN2": dict(start=at(3), lines=4, warm=1.0, snow="w8471", seed=22,
                 hook="4:30 SUNSETS HIT DIFFERENT WHEN YOU'RE ALREADY TIRED",
                 shots=[("w3350", 1, 8, .75, .6), ("w4281", 0, 4, .5, .55), ("w30904", 0, 4, .35, .5),
                        ("w3317", 2, 4, .6, .45), ("w19239", 2, 4, .3, .4), ("w42782", 1, 4, .5, .6),
                        ("w27776", 10, 4, .6, .45)]),
    # Sat 12/5 TikTok: "i don't text back i just write songs about it" -> 2nd chorus
    "WIN3": dict(start=at(4), lines=4, warm=0.4, snow="w27439", seed=33,
                 hook="I DON'T TEXT BACK I JUST WRITE SONGS ABOUT IT",
                 shots=[("w27776", 12, 4, .4, .55), ("w9759", 2, 4, .5, .4), ("w17164", 10, 4, .3, .45),
                        ("w10180", 5, 4, .6, .45), ("w41949", 1, 4, .4, .3), ("w42782", 3, 4, .5, .4),
                        ("w35494", 12, 4, .4, .5), ("w34873", 4, 4, .5, .6)]),
    # Sun 12/6 TikTok: "for everyone with sunday scaries" -> verse 2, first 3 lines (stops before the violent line)
    "WIN4": dict(start=at(6), lines=3, warm=0.7, snow="w8451", seed=44,
                 hook="FOR EVERYONE WITH SUNDAY SCARIES",
                 shots=[("w30416", 1, 8, .5, .5), ("w35040", 4, 4, .3, .45), ("w25106", 3, 4, .55, .4),
                        ("w42782", 2, 4, .45, .55), ("w3352", 2, 4, .5, .35)]),
    # Fri 12/4 TikTok: "it's friday do one nice thing for a small artist" -> final chorus
    "WIN5": dict(start=at(8), lines=4, warm=0.8, snow="w8471", seed=55,
                 hook="IT'S FRIDAY. DO ONE NICE THING FOR A SMALL ARTIST",
                 shots=[("w4281", 0, 4, .45, .55), ("w2612", 1, 4, .6, .45), ("w3350", 5, 4, .7, .6),
                        ("w9759", 8, 4, .4, .55), ("w35040", 14, 4, .5, .4), ("w19239", 4, 4, .35, .5),
                        ("w41949", 0, 4, .55, .45), ("w35494", 20, 4, .5, .6)]),
}
for k, j in JOBS.items():
    assert sum(s[2] for s in j["shots"]) == 8 * j["lines"], k


def clip_frames(name, t0, n, p0, p1, push=0.06):
    """n frames (H, W, 3 uint8) of a 16:9 clip, cropped to 9:16 with a slow pan and push-in."""
    path = os.path.join(CLIPS, name + ".mp4")
    d = n / FPS
    # scale to a little over full height, growing over the shot (push-in), then crop a panning 9:16 window
    vf = (f"fps={FPS},scale=w=-2:h='{H}*(1.02+{push}*t/{d:.3f})':eval=frame,"
          f"crop={W}:{H}:x='(in_w-{W})*({p0}+({p1}-{p0})*t/{d:.3f})':y='(in_h-{H})/2'")
    p = subprocess.run([FF, "-v", "error", "-ss", f"{t0:.3f}", "-i", path, "-t", f"{d + 0.2:.3f}",
                        "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3)
    if len(fr) < n:  # clip ran out: hold the last frame
        fr = np.concatenate([fr, np.repeat(fr[-1:], n - len(fr), 0)])
    return fr[:n]


def snow_frames(name, n, t0=3.0):
    path = os.path.join(CLIPS, name + ".mp4")
    vf = f"fps={FPS},scale=-2:{H // 2},crop={W // 2}:{H // 2}"  # half res to save memory
    p = subprocess.run([FF, "-v", "error", "-ss", f"{t0}", "-stream_loop", "-1", "-i", path, "-frames:v", str(n),
                        "-vf", vf, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H // 2, W // 2)
    return fr


class Grade:
    def __init__(self, warm, rng):
        yy = np.linspace(-1, 1, H)[:, None]
        xx = np.linspace(-1, 1, W)[None, :]
        self.vig = np.clip(1.18 - 0.42 * (xx ** 2 + (yy * 0.85) ** 2), 0.5, 1)[..., None].astype(np.float32)
        # soft dark band behind the lyrics so the small line stays readable
        band = np.exp(-((np.arange(H) - 1290) / 260.0) ** 2)
        self.vig = self.vig * (1 - 0.45 * band)[:, None, None].astype(np.float32)
        self.warm = warm
        self.rng = rng
        self.shadow = np.array([-0.03, 0.025, 0.06], np.float32)          # teal-blue shadows
        self.high = np.array([0.045, 0.02, -0.03], np.float32) * warm      # warm highlights

    def __call__(self, img, snow, k):
        x = img.astype(np.float32) / 255
        lum = (x @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
        x = lum + (x - lum) * 0.72                                         # soften saturation
        s = x * x * (3 - 2 * x)
        x = 0.55 * x + 0.45 * s                                            # S-curve contrast
        lum = (x @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
        x = x + self.shadow * (1 - lum) ** 2 + self.high * lum ** 2       # split tone
        # snow layer (screen blend), a touch brighter on the kick
        a = (snow.repeat(2, 0).repeat(2, 1).astype(np.float32) / 255)[..., None] * (0.85 + 0.25 * k)
        x = 1 - (1 - x) * (1 - np.clip(a, 0, 1) * np.array([0.92, 0.95, 1.0], np.float32))
        # bloom from highlights
        hi = np.clip(x - 0.68, 0, 1)
        small = Image.fromarray((hi * 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR)
        small = small.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
        x = x + np.asarray(small, np.float32) / 255 * (0.55 + 0.2 * k)
        x = 0.045 + 0.93 * x                                               # matte blacks
        x *= self.vig
        x += self.rng.normal(0, 0.022, (H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1)
        out = np.clip(x * 255, 0, 255).astype(np.uint8)
        out[:BAR] = 0
        out[H - BAR:] = 0
        return out


def draw_lyrics(img, t):
    ln = line_at(t)
    if not ln:
        return
    t0, t1, txt = ln
    words = txt.split()
    ts = BigWord.word_times(t0, t1, words)
    wi = int(np.searchsorted(ts, t, side="right")) - 1
    if wi < 0:
        return
    cur = words[wi]
    since = t - ts[wi]
    s = max(8, min(17, 980 // (6 * len(cur))))
    if since < 2 / FPS:
        s += 1
    text(img, cur, W // 2, 1180 - 7 * s // 2, s, WHITE, INK, off=max(3, s // 3))
    rows = wrap(" ".join(words), 26)
    y, n, sz = 1330, 0, 5
    for row in rows:
        x = W // 2 - (len(row) * 6 * sz - sz) // 2
        for w in row.split():
            col = PINK if n == wi else (WHITE if n < wi else DIM)  # sung / current / upcoming
            wpx = len(w) * 6 * sz - sz
            text(img, w, x + wpx // 2, y, sz, col, INK, off=3)
            x += (len(w) + 1) * 6 * sz
            n += 1
        y += 12 * sz


def render(job, sheet=False):
    J = JOBS[job]
    start = J["start"]
    dur = 8 * J["lines"] * BEAT
    n = int(round(dur * FPS))
    f = Features(load_audio(start, dur + 0.2), n)
    rng = np.random.default_rng(J["seed"])
    grade = Grade(J["warm"], rng)
    snow = snow_frames(J["snow"], n)
    out = os.path.join(ROOT, f"MAMD_{job}.mp4")
    picks = set(np.linspace(0, n - 1, 8).astype(int)) if sheet else None
    frames, p = [], None
    if not sheet:
        p = subprocess.Popen([
            FF, "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-ss", f"{start + SONG_DELAY:.3f}", "-t", f"{dur:.3f}", "-i", SONG,
            "-af", f"afade=t=in:d=0.03,afade=t=out:st={dur - 0.3:.3f}:d=0.3",
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "22",
            "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out],
            stdin=subprocess.PIPE)
    hook = wrap(J["hook"], 18)
    i = 0
    beat_pos = 0
    for clip, c0, beats, p0, p1 in J["shots"]:
        end = int(round((beat_pos + beats) * BEAT * FPS)) if beat_pos + beats < 8 * J["lines"] else n
        beat_pos += beats
        m = end - i
        if sheet and not any(i <= q < end for q in picks):
            i = end
            continue
        shot = clip_frames(clip, c0, m, p0, p1)
        for j in range(m):
            t = start + i / FPS
            k = f.kick[i]
            img = grade(shot[j], snow[i % len(snow)], k)
            if i / FPS < HOOK_SECS:
                y = 300
                for r in hook:
                    text(img, r, W // 2, y, 6, WHITE, INK, off=4)
                    y += 12 * 6
            draw_lyrics(img, t)
            text(img, "ME AND MY DEATH - KAIN", W // 2, H - BAR + 62, 4, (200, 205, 215), None)
            if sheet:
                if i in picks:
                    frames.append(np.asarray(Image.fromarray(img).resize((216, 384))))
            else:
                p.stdin.write(img.tobytes())
            i += 1
    if sheet:
        path = os.path.join(ROOT, "render", f"sheet_{job}.png")
        Image.fromarray(np.concatenate(frames, 1)).save(path)
        print(path)
    else:
        p.stdin.close()
        if p.wait():
            raise SystemExit("ffmpeg failed")
        print(out, os.path.getsize(out))


if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or list(JOBS)
    for j in ids:
        render(j, sheet="--sheet" in sys.argv)
