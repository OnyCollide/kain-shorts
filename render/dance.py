"""Footage edit: KAIN lip-syncing the chorus, chopped on the beat, big-word lyrics.

The phone clip is synced to the song by its audio (clip time = song time - OFFSET),
then the clean master replaces the phone audio. Every beat gets a new framing,
every two beats a new grade, kicks punch/shake/glitch, bar ends stutter.

Usage: python render/dance.py [VARIANT ...] [--sheet]   (no variants = 2-6)
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamd import (FF, SONG, SONG_DELAY, ROOT, BEAT, LINE, SEC, PRE, FPS, PINK, RED, BEIGE, INK, WHITE, at,
                  Features, BigWord, line_at, glyph, wrap, load_audio)

CLIP = os.path.join(ROOT, "footage", "dance1.mp4")
OFFSET = 11.168          # song time at clip time 0 (found by audio sync)
START = SEC - PRE        # first chorus downbeat (a variant can set start=at(4) or at(8) for the other choruses)
DUR = 4 * LINE           # whole chorus (a variant can set lines=2 for a 7.4s loop)
START0, DUR0 = START, DUR
W, H = 1080, 1920
FACE = (0.52, 0.36)      # zoom anchor, roughly where the face sits
FACE0 = FACE
HOOK_SECS = 5.0

# ---------------------------------------------------------------- helpers
def paint(img, mask, x, y, col):
    h, w = mask.shape
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 > x0 and y1 > y0:
        img[y0:y1, x0:x1][mask[y0 - y:y1 - y, x0 - x:x1 - x]] = col


def text(img, txt, cx, y, s, col, shadow=INK, off=None):
    off = s if off is None else off
    x = cx - (len(txt) * 6 * s - s) // 2
    for i, ch in enumerate(txt):
        m = glyph(ch, s)
        if shadow is not None:
            paint(img, m, x + i * 6 * s + off, y + off, shadow)
        paint(img, m, x + i * 6 * s, y, col)


def frame_reader():
    """Yields 1080x1920 RGB frames of the clip at 30 fps starting at the chorus."""
    t0 = START - OFFSET
    cmd = [FF, "-v", "error", "-ss", f"{t0:.3f}", "-i", CLIP,
           "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},hflip",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    size = W * H * 3
    last = None
    while True:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        last = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        yield last
    while True:  # pad if the clip runs out a frame early
        yield last


# ---------------------------------------------------------------- grades
LUM = np.array([0.299, 0.587, 0.114], np.float32)
GRAD = np.array([INK, (90, 6, 30), RED, PINK, BEIGE, WHITE], np.float32)
COVER = np.asarray(Image.open(os.path.join(ROOT, "src", "cover.webp")).convert("RGB")
                   .resize((W, W), Image.BILINEAR).crop((0, 0, W, W)))


def gradient_map(img):
    l = (img.astype(np.float32) @ LUM) / 255 * (len(GRAD) - 1)
    i = np.clip(l.astype(int), 0, len(GRAD) - 2)
    f = (l - i)[..., None]
    return GRAD[i] * (1 - f) + GRAD[i + 1] * f


def grade(img, look):
    f = img.astype(np.float32)
    if look == "warm":
        f = (f - 128) * 1.15 + 128
        f *= np.array([1.10, 0.92, 0.98], np.float32)
        f += np.array([12, 0, 6], np.float32)
    elif look == "duo":
        f = gradient_map(img)
    elif look == "pix":
        small = Image.fromarray(img).resize((W // 12, H // 12), Image.BILINEAR)
        f = gradient_map(np.asarray(small.resize((W, H), Image.NEAREST)))
    elif look == "hard":
        l = f @ LUM
        f = np.where((l > 150)[..., None], np.array(BEIGE, np.float32),
                     np.where((l > 80)[..., None], np.array(RED, np.float32), np.array(INK, np.float32)))
    return f


def reframe(img, scale, flip, dx=0, dy=0):
    if flip:
        img = img[:, ::-1]
    if scale <= 1.001 and not dx and not dy:
        return img
    cw, ch = int(W / scale), int(H / scale)
    cx = int(np.clip(FACE[0] * W + dx - cw / 2, 0, W - cw))
    cy = int(np.clip(FACE[1] * H + dy - ch / 2, 0, H - ch))
    crop = Image.fromarray(np.ascontiguousarray(img[cy:cy + ch, cx:cx + cw]))
    return np.asarray(crop.resize((W, H), Image.BILINEAR))


# ---------------------------------------------------------------- variants
LOOKS = ["warm", "duo", "warm", "pix", "warm", "hard", "duo", "warm",
         "pix", "warm", "duo", "warm", "hard", "warm", "duo", "pix"]  # one per 2 beats
FRAMINGS = [(1.0, False), (1.35, False), (1.12, True), (1.7, False),
            (1.0, True), (1.25, False), (1.5, True), (1.12, False)]

BASE = dict(
    seed=7, hook=["I ALMOST DIDN'T", "POST THIS ONE"], looks=LOOKS, framings=FRAMINGS,
    cuts_per_beat=1, ramp_skip=0.3, line_stutter=(3, 6), mid_stutter=(3, 3),
    glitch=1.0, pop=PINK, word_colors=[WHITE, PINK, BEIGE], glow=PINK, grain=5, flair=(),
)
VARIANTS = {
    # 1: the approved edit
    "1": {},
    # 2: arcade HUD, HP drains, combo counter climbs on every stutter loop
    "2": dict(seed=21, hook=["SEND THIS TO WHOEVER'S", "LIVING IN YOUR HEAD"], flair=("hud",),
              looks=["pix", "warm", "pix", "duo", "warm", "pix", "hard", "pix"],
              word_colors=[WHITE, BEIGE, PINK]),
    # 3: all red, heavy glitch, rolling VHS band
    "3": dict(seed=33, hook=["WROTE THIS AFTER A", "50 HOUR WORK WEEK"], flair=("vhs",),
              looks=["duo", "hard", "duo", "duo", "hard", "duo"], glitch=1.9, pop=WHITE,
              word_colors=[BEIGE, WHITE], glow=RED),
    # 4: double-time cuts and offbeat strobes, longer loops
    "4": dict(seed=44, hook=["DOES THIS SOUND LIKE A HIT", "OR SHOULD I QUIT?"], flair=("strobe",),
              cuts_per_beat=2, ramp_skip=0.6, mid_stutter=(3, 6), grain=7),
    # 5: cinematic - letterbox, pink light leaks, every cut ramped
    "5": dict(seed=55, hook=["I ALMOST DIDN'T", "POST THIS ONE"], flair=("letterbox", "leak"),
              looks=["warm", "warm", "duo", "warm", "warm", "pix"], ramp_skip=0.0, glitch=0.6,
              grain=9, framings=[(1.0, False), (1.2, False), (1.4, False), (1.1, True), (1.6, False)]),
    # 6: mirror splits, tilted frames, zoom blur on the kick
    "6": dict(seed=66, hook=["POV: YOU MADE A SONG", "ABOUT YOUR OWN DEATH"], flair=("mirror", "zoomblur"),
              word_colors=[PINK, WHITE, BEIGE], glitch=1.2),
    # 7: Dec 4 shoot - cuts between locations every 2 beats, each shot lip-synced to its own chorus line
    "7": dict(seed=77, hook=["WROTE THIS AFTER A", "50 HOUR WORK WEEK"], clips="DEC4",
              order=["lights_01", "car_01", "lights_02", "chair_02",    # line 1: girl im fine alone
                     "car_01", "lights_01", "dusk", "chair_02",          # line 2: you dont know bout me
                     "lights_02", "chair_02", "lights_01", "car_01",     # line 3: all these hoes
                     "dusk", "lights_02", "chair_02", "lights_01"]),     # line 4: youll find out
    # 8: chorus 2, cinematic - letterbox + pink light leaks over the Dec 4 lip-sync
    "8": dict(seed=88, start=at(4), hook=["I ALMOST DIDN'T", "POST THIS ONE"], clips="DEC4",
              flair=("letterbox", "leak"), looks=["warm", "warm", "duo", "warm", "warm", "pix"],
              ramp_skip=0.0, glitch=0.6, grain=9,
              order=["car_01", "lights_02", "chair_02", "lights_01",
                     "dusk", "chair_02", "lights_02", "car_01",
                     "lights_01", "dusk", "car_01", "chair_02",
                     "lights_02", "lights_01", "car_01", "chair_02"]),
    # 9: final chorus, arcade HUD + combo counter
    "9": dict(seed=99, start=at(8), hook=["SEND THIS TO WHOEVER'S", "LIVING IN YOUR HEAD"], clips="DEC4",
              flair=("hud",), looks=["pix", "warm", "pix", "duo", "warm", "pix", "hard", "pix"],
              word_colors=[WHITE, BEIGE, PINK],
              order=["lights_02", "lights_01", "car_01", "chair_02",
                     "lights_01", "car_01", "chair_02", "dusk",
                     "car_01", "lights_02", "chair_02", "lights_01",
                     "chair_02", "car_01", "lights_01", "lights_02"]),
    # 10: chorus 1, mirror splits + tilts + zoom blur
    "10": dict(seed=110, hook=["POV: YOU MADE A SONG", "ABOUT YOUR OWN DEATH"], clips="DEC4",
               flair=("mirror", "zoomblur"), word_colors=[PINK, WHITE, BEIGE], glitch=1.2,
               order=["car_01", "lights_01", "chair_02", "lights_02",
                      "lights_02", "chair_02", "car_01", "lights_01",
                      "chair_02", "lights_01", "dusk", "lights_02",
                      "car_01", "chair_02", "lights_02", "car_01"]),
    # 11: 7.4s loop - chorus 2, lines 1-2, double-time cuts and offbeat strobes
    "11": dict(seed=111, start=at(4), lines=2, hook=["DOES THIS SOUND LIKE A HIT", "OR SHOULD I QUIT?"],
               clips="DEC4", flair=("strobe",), cuts_per_beat=2, ramp_skip=0.6, mid_stutter=(3, 6), grain=7,
               order=["lights_01", "car_01", "lights_02", "chair_02",
                      "car_01", "lights_01", "chair_02", "lights_02"]),
    # 12: 7.4s loop - chorus 1, lines 1-2, all red, heavy glitch, rolling VHS band
    "12": dict(seed=112, lines=2, hook=["POSTING THIS BEFORE I", "TALK MYSELF OUT OF IT"], clips="DEC4",
               flair=("vhs",), looks=["duo", "hard", "duo", "duo", "hard", "duo"], glitch=1.9, pop=WHITE,
               word_colors=[BEIGE, WHITE], glow=RED,
               order=["car_01", "lights_02", "chair_02", "lights_01",
                      "lights_02", "car_01", "lights_01", "chair_02"]),
}

# ---------------------------------------------------------------- multi-clip sources
# Each clip: file, face anchor, and how song time maps to clip time.
#   sync=("song", d):          clip time = song time - d (song audible in the clip)
#   sync=("lines", starts, s): a cappella chorus; clip time = starts[L] + s * (time since chorus line L began)
# Line starts were fitted to the pauses between rapped lines (see docs/CATALOG.md, "Dec 4 shoot").
DEC4_DIR = os.path.join(ROOT, "footage", "dec4")
SOURCES = {
    "DEC4": {
        # chair_02 had the song audible: clip time = song time - 15.00 on chorus 1, written as line starts so it
        # works on every chorus (the first 0.38s of line 1 is before the clip starts, so never open on it).
        "chair_02":  ("perf_chair_02.mp4",     (0.50, 0.42), ("lines", [-0.381, 3.312, 7.004, 10.696], 1.0)),
        "car_01":    ("perf_car_01.mp4",       (0.50, 0.30), ("lines", [0.54, 4.32, 8.11, 11.89], 1.025)),
        "lights_01": ("perf_lights_01.mp4",    (0.48, 0.30), ("lines", [4.94, 8.56, 12.18, 15.79], 0.98)),
        "lights_02": ("perf_lights_02.mp4",    (0.50, 0.32), ("lines", [0.54, 4.16, 7.78, 11.40], 0.98)),
        "dusk":      ("perf_outside_dusk.mp4", (0.50, 0.35), ("lines", [1.64, 5.07, 8.51, 11.94], 0.93)),
    },
}
SEG_BEATS = 2   # beats per clip in a multi-clip edit
V = dict(BASE)


# ---------------------------------------------------------------- edit plan
RAMP = 6        # frames either side of a ramped cut
RAMP_LAG = 3.5  # max frames the footage lags behind before catching up


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def plan(n, rng):
    """Per output frame: source frame (float), framing scale, flip, blur flag; plus cover/pop frames."""
    beat_frames = [int(round(b * BEAT * FPS)) for b in range(int(DUR / BEAT) + 2)]
    unit = BEAT * FPS / V["cuts_per_beat"]
    cuts = [int(round(c * unit)) for c in range(int(n / unit) + 2)]
    fr = V["framings"]
    shots = [fr[(c * 5 + int(rng.integers(0, 3))) % len(fr)] for c in range(len(cuts))]
    shot_of = lambda i: shots[min(int(i / unit + 1e-6), len(shots) - 1)]
    src = np.arange(n, dtype=float)
    scale = np.array([shot_of(i)[0] for i in range(n)])
    flip = [shot_of(i)[1] for i in range(n)]
    blur = np.zeros(n, bool)
    busy = np.zeros(n, bool)
    cover, pops = set(), set()

    def stutter(end, chunk, reps, grow):
        # replay the slice just before the stutter, so every loop has real motion
        start = end - chunk * reps
        for j in range(chunk * reps):
            i = start + j
            if 0 <= i < n:
                src[i] = max(0, start - chunk) + (j % chunk)
                scale[i] *= 1 + grow * (j // chunk)
                busy[i] = True
                if j % chunk == 0:
                    pops.add(i)

    bars = int(DUR / (4 * BEAT) + 0.5)
    for bar in range(bars):
        if bar % 2 == 1:   # line end: big loop
            stutter(beat_frames[(bar + 1) * 4], *V["line_stutter"], 0.04)
        else:              # mid-line: quick loop
            stutter(beat_frames[bar * 4 + 2], *V["mid_stutter"], 0.07)
            if bar > 0:
                cover.update({beat_frames[bar * 4], beat_frames[bar * 4] + 1})

    # speed ramps + eased zooms into the remaining cuts
    for ci, c in enumerate(cuts[1:-1], start=1):
        if busy[max(0, c - RAMP):min(n, c + RAMP)].any() or c in cover or rng.random() < V["ramp_skip"]:
            continue
        s0, s1 = shots[ci - 1][0], shots[ci][0]
        for k in range(-RAMP, RAMP + 1):
            i = c + k
            if not (0 <= i < n) or busy[i]:
                continue
            src[i] = i - RAMP_LAG * np.sin(np.pi * (k + RAMP) / (2 * RAMP))
            if k < 0:   # push in toward the next framing
                scale[i] = s0 + (s1 * 1.1 - s0) * smooth((k + RAMP) / RAMP)
            else:       # settle out of the overshoot
                scale[i] = s1 * (1.1 - 0.1 * smooth(k / RAMP))
            blur[i] = abs(k) <= 3
    return src, scale, flip, blur, cover, pops


class Frames:
    """Random access to recent clip frames (sources never run ahead of output)."""

    def __init__(self):
        self.gen = frame_reader()
        self.cache = {}
        self.read = -1

    def get(self, idx):
        idx = max(0, idx)
        while self.read < idx:
            self.read += 1
            self.cache[self.read] = next(self.gen)
            self.cache.pop(self.read - 24, None)
        return self.cache.get(idx, self.cache[min(self.cache)])

    def at(self, x):
        i = int(np.floor(x))
        f = x - i
        a = self.get(i)
        if f < 0.05:
            return a
        return (a * (1 - f) + self.get(i + 1) * f).astype(np.uint8)


class MultiFrames:
    """Frames for a multi-clip edit. Source position x is in output frames from START (as `plan` makes it);
    x picks the clip for its 2-beat segment and the clip time from that clip's sync."""

    def __init__(self, clips, order):
        self.clips, self.order = clips, order
        self.cache = {}

    def seg(self, x):
        return int(min(max(x / FPS / (SEG_BEATS * BEAT), 0), len(self.order) - 1))

    def face(self, x):
        return self.clips[self.order[self.seg(x)]][1]

    def clip_time(self, key, t):
        kind, *args = self.clips[key][2]
        if kind == "song":
            return t - args[0]
        starts, s = args
        L = int(min(max((t - START) / LINE, 0), len(starts) - 1))
        return starts[L] + s * (t - (START + L * LINE))

    def load(self, si):
        """Decode one segment's frames (with a margin either side) at the output frame rate."""
        if si not in self.cache:
            key = self.order[si]
            path = os.path.join(DEC4_DIR, self.clips[key][0])
            t0 = START + si * SEG_BEATS * BEAT
            c0 = max(0.0, min(self.clip_time(key, t0), self.clip_time(key, t0 + SEG_BEATS * BEAT)) - 1.0)
            c1 = max(self.clip_time(key, t0), self.clip_time(key, t0 + SEG_BEATS * BEAT)) + 0.5
            cmd = [FF, "-v", "error", "-ss", f"{c0:.3f}", "-i", path, "-t", f"{c1 - c0:.3f}",
                   "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
            raw = subprocess.run(cmd, capture_output=True, check=True).stdout
            self.cache[si] = (c0, np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))
            for old in [k for k in self.cache if k < si - 2]:
                del self.cache[old]
        return self.cache[si]

    def at(self, x):
        si = self.seg(x)
        c0, fr = self.load(si)
        ct = self.clip_time(self.order[si], START + x / FPS)
        j = int(min(max(round((ct - c0) * FPS), 0), len(fr) - 1))
        return fr[j]


def glow_layer(lay):
    """Soft bloom from a text-only layer."""
    small = Image.fromarray(lay[::4, ::4])
    g = small.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    return np.asarray(g).astype(np.float32)


def tilt(img, deg):
    im = Image.fromarray(img).rotate(deg, Image.BILINEAR)
    return reframe(np.asarray(im), 1.14, False)


# ---------------------------------------------------------------- render
def render(name, sheet=False):
    global START, DUR, FACE
    V.clear()
    V.update(BASE, **VARIANTS[name])
    START = V.get("start", START0)
    DUR = V.get("lines", 4) * LINE
    out = os.path.join(ROOT, f"MAMD_DANCE{name}.mp4")
    n = int(round(DUR * FPS))
    f = Features(load_audio(START, DUR + 0.2), n)
    rng = np.random.default_rng(V["seed"])
    src, scales, flips, blurs, cover, pops = plan(n, rng)
    flair = V["flair"]
    yy = np.linspace(-1, 1, H)[:, None]
    xx = np.linspace(-1, 1, W)[None, :]
    vig = np.clip(1.2 - 0.35 * (xx ** 2 + yy ** 2), 0.55, 1)[..., None].astype(np.float32)
    beat_len = BEAT * FPS
    combo = 0

    face0 = FACE0
    multi = MultiFrames(SOURCES[V["clips"]], V["order"]) if V.get("clips") else None
    frames = multi or Frames()
    prev = None
    out_frames = []
    picks = set(np.linspace(0, n - 1, 8).astype(int)) if sheet else None
    p = None
    if not sheet:
        p = subprocess.Popen([
            FF, "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-ss", f"{START + SONG_DELAY:.3f}", "-t", f"{DUR:.3f}", "-i", SONG,
            "-af", f"afade=t=in:d=0.03,afade=t=out:st={DUR - 0.25:.3f}:d=0.25",
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out],
            stdin=subprocess.PIPE)

    for i in range(n):
        raw = frames.at(src[i])
        FACE = multi.face(src[i]) if multi else face0
        t = START + i / FPS
        b = int(i / beat_len + 1e-6)
        k = f.kick[i]
        scale, flip = scales[i], flips[i]
        scale *= 1 + 0.06 * k
        shake = (int(rng.integers(-14, 15) * k), int(rng.integers(-14, 15) * k))
        img = reframe(raw, scale, flip, *shake)
        if "mirror" in flair and b % 4 == 3:
            img = tilt(img, 6 if (b // 4) % 2 else -6)
        img = grade(img, V["looks"][(b // 2) % len(V["looks"])])
        if "mirror" in flair and b % 4 == 1:
            img[:, W // 2:] = img[:, :W // 2][:, ::-1]
        if "zoomblur" in flair and k > 0.4:
            z = reframe(np.clip(img, 0, 255).astype(np.uint8), 1.0 + 0.12 * k, False)
            img = img * 0.55 + z.astype(np.float32) * 0.45

        if i in cover:
            cov = COVER.astype(np.float32)
            img[:] = img * 0.15
            top = (H - W) // 2
            img[top:top + W] = cov
        if f.hit[i]:
            img = img * 0.6 + 255 * 0.4  # white pop on the kick
        elif i in pops:
            img = img * 0.7 + np.array(V["pop"], np.float32) * 0.3  # pop on each loop restart
        if i in pops:
            combo += 1
        if "strobe" in flair:
            ph = (i % beat_len) / beat_len
            if 0.5 <= ph < 0.5 + 1.2 / beat_len:  # one dark frame on every offbeat
                img *= 0.12

        # glitch: rgb split + slices on hits
        sh = int(round(k * 10 * V["glitch"]))
        if sh:
            img[..., 0] = np.roll(img[..., 0], sh, axis=1)
            img[..., 2] = np.roll(img[..., 2], -sh, axis=1)
        if k > 0.6 and rng.random() < min(0.95, 0.5 * V["glitch"]):
            for _ in range(int(rng.integers(2, 5 + int(2 * V["glitch"])))):
                y = int(rng.integers(0, H - 80))
                h = int(rng.integers(12, 80))
                img[y:y + h] = np.roll(img[y:y + h], int(rng.integers(-60, 60) * V["glitch"]), axis=1)
        if "vhs" in flair:
            y = (i * 37) % (H + 200) - 100
            band = slice(max(0, y), max(0, min(H, y + 90)))
            img[band] = np.roll(img[band], 18, axis=1) * 1.25
        if "leak" in flair:
            cx = (t * 520) % (W * 2.4) - W * 0.7
            prof = np.exp(-((np.arange(W) - cx) / 260.0) ** 2)[None, :, None]
            img += prof * np.array([120, 20, 60], np.float32)
        if blurs[i] and prev is not None:  # motion smoothing through the ramp
            img = img * 0.6 + prev * 0.4
        prev = img.copy()
        img *= vig
        img[3::4] *= 0.8  # scanlines
        g = V["grain"]
        img += rng.normal(0, g, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)
        if "letterbox" in flair:
            img[:120] = 0
            img[H - 120:] = 0
        img = np.clip(img, 0, 255).astype(np.uint8)

        # text
        text(img, "ME AND MY DEATH - KAIN", W // 2, 170, 4, PINK)
        if t - START < HOOK_SECS:
            hs = min(7, 900 // (6 * max(len(r) for r in V["hook"])))
            for r, row in enumerate(V["hook"]):
                y = 250 + r * (10 * hs)
                img[y - 12:y + 8 * hs, 60:W - 60] = INK
                text(img, row, W // 2, y, hs, WHITE, None)
        if "hud" in flair:
            hy = 420 if t - START < HOOK_SECS else 250
            text(img, "P1 KAIN", 210, hy, 4, WHITE)
            hp = 1 - 0.92 * i / max(1, n - 1)
            img[hy - 2:hy + 30, 420:1000] = WHITE
            img[hy + 2:hy + 26, 424:996] = INK
            img[hy + 2:hy + 26, 424:424 + int(572 * hp)] = WHITE if k > 0.8 else (PINK if hp > 0.3 else RED)
            if combo:
                text(img, f"COMBO X{combo}", W // 2, 1560, 6 + (1 if i in pops else 0), PINK)

        ln = line_at(t)
        lay = np.zeros((H, W, 3), np.uint8)
        if ln:
            t0, t1, txt = ln
            words = txt.split()
            ts = BigWord.word_times(t0, t1, words)
            wi = int(np.searchsorted(ts, t, side="right")) - 1
            if wi >= 0:
                word = words[wi]
                s = max(6, min(26, 820 // (6 * len(word))))
                if t - ts[wi] < 2 / FPS:
                    s = int(s * 1.15)
                wc = V["word_colors"]
                col = wc[wi % len(wc)]
                wy = 1230 - 7 * s // 2
                text(lay, word, W // 2, wy, s, V["glow"], None)
                for r, row in enumerate(wrap(txt, 26)):
                    text(lay, row, W // 2, 1400 + r * 46, 6, V["glow"], None)
                img = np.clip(img.astype(np.float32) + glow_layer(lay) * 1.6, 0, 255).astype(np.uint8)
                text(img, word, W // 2, wy, s, col, INK, off=max(4, s // 2))
                for r, row in enumerate(wrap(txt, 26)):
                    text(img, row, W // 2, 1400 + r * 46, 6, BEIGE)

        if sheet:
            if i in picks:
                out_frames.append(np.asarray(Image.fromarray(img).resize((270, 480))))
        else:
            p.stdin.write(img.tobytes())

    if sheet:
        path = os.path.join(ROOT, "render", f"sheet_DANCE{name}.png")
        Image.fromarray(np.concatenate(out_frames, 1)).save(path)
        print(path)
    else:
        p.stdin.close()
        if p.wait():
            raise SystemExit("ffmpeg failed")
        print(out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--sheet"]
    for v in args or [v for v in VARIANTS if v != "1"]:
        render(v, sheet="--sheet" in sys.argv)
