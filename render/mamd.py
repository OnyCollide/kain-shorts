"""Render "Me and My Death" A/B test shorts.

Styles:
  D  "Boss fight"  - RPG dialogue box, HP bar draining, cover card, 8-bit bars
  F  "Big word"    - one huge word at a time, palette flashes on every word

Everything is drawn at 270x480 and scaled 4x (nearest) for a real pixel look.
Song timing is a 130 BPM grid: one lyric line = 2 bars, one section = 8 bars.

Usage: python render/mamd.py [JOB_ID ...]    (no args = all jobs)
       python render/mamd.py --sheet JOB_ID  (contact sheet PNG only)
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The song: the MP3 in audio/ (the repo is public, so the WAV master is never committed),
# else the original WAV on the artist's PC. Set MAMD_SONG to point anywhere else.
_SONG_CANDIDATES = [
    os.environ.get("MAMD_SONG", ""),
    os.path.join(ROOT, "audio", "me_and_my_death.mp3"),
    r"D:\FL Studio DATA\FL Studio\Projects\Templates\Beats"
    r"\remember my death\me and my death FINAL BOUNCE.wav",
]
SONG = next((p for p in _SONG_CANDIDATES if p and os.path.exists(p)), _SONG_CANDIDATES[1])
# The MP3 starts 29 ms later than the WAV (encoder padding; measured against the existing renders).
# Every read of the song adds this so lyrics and cuts stay on the beat.
SONG_DELAY = 0.029 if SONG.lower().endswith(".mp3") else 0.0
COVER = os.path.join(ROOT, "src", "cover.webp")

W, H, UP, FPS, SR = 270, 480, 4, 30, 44100
BEAT = 60 / 130
LINE = 8 * BEAT
SEC = 32 * BEAT
PRE = 0.15  # text shows a hair before the downbeat

PINK = (255, 31, 107)
RED = (227, 18, 45)
BEIGE = (233, 211, 168)
INK = (14, 4, 9)
WHITE = (255, 240, 240)
DARK = (24, 4, 12)

# ---------------------------------------------------------------- lyrics
CHORUS = [
    "girl im fine alone so just get out of my head",
    "you dont know bout me and my death",
    "all these hoes are all praying on my death",
    "youll find out where im going when im dead",
]
V1 = [
    "i dont want to die yet i just want your love",
    "hard to get it from you i gon have it rough",
    "i cant get you love i gon have some drugs",
    "no its not the same but its close enough",
    "so i been locked in making these beats",
    "i just wanna get famous maybe get some food to eat",
    "i been damn near starving working 50 hour weeks",
    "you know how it is tho thats enough from me",
]
HOOK = [
    "looking at the sky baby wishin you were near",
    "starting to feel depressed guess its that time of year",
    "i still feel alone even when your here",
    "middle of the night called your name you dont care",
]
V2 = [
    "so i guess i really am just back by my lonely",
    "sorry baby guess you really dont get to know me",
    "i cant get you out my head why you all up on me",
    "shot you in the head now you walkin like a zombie",
]
V3 = [
    "wish i would have shot myself instead",
    "i would kill to feel how it feels to be dead",
    "prolly shouldnt post some of the stuff that i said",
    "gotta get it out my head get it out my head",
]
INTRO = [
    (0.0, "baby wont you slide with me"), (2.3, "wont you die with me"),
    (4.2, "wont you love with me"), (6.2, "wont you lie with me"),
    (8.0, "wont you slide with me"), (10.3, "wont you die with me"),
    (12.2, "wont you love with me"), (14.2, "wont you lie with me"),
]
SECTIONS = [(1, CHORUS), (2, V1[:4]), (3, V1[4:]), (4, CHORUS),
            (5, HOOK), (6, V2), (7, V3), (8, CHORUS)]
TIMELINE = INTRO + [(s * SEC + i * LINE - PRE, txt)
                    for s, lines in SECTIONS for i, txt in enumerate(lines)]
TIMELINE.sort()
SONG_END = 9 * SEC - PRE
INTRO_END = SEC - PRE  # intro is EQ'd underwater


def line_at(t):
    """(t0, t1, text) of the lyric line playing at song time t, or None."""
    for i, (t0, txt) in enumerate(TIMELINE):
        t1 = TIMELINE[i + 1][0] if i + 1 < len(TIMELINE) else SONG_END
        if t0 <= t < t1:
            return t0, t1, txt.upper()
    return None


# ---------------------------------------------------------------- jobs
def at(section, line=0):
    return max(0.0, section * SEC + line * LINE - PRE)


# id: (style, song start, duration)
JOBS = {
    # Week 3 - style test, same clip per day: D (boss fight) vs F (big word)
    "W11_D": ("D", at(5, 1), 3 * LINE), "W11_F": ("F", at(5, 1), 3 * LINE),
    "W12_D": ("D", at(7, 2), 3 * LINE), "W12_F": ("F", at(7, 2), 3 * LINE),
    "W13_D": ("D", at(3, 1), 3 * LINE), "W13_F": ("F", at(3, 1), 3 * LINE),
    "W14_D": ("D", at(6, 0), 3 * LINE), "W14_F": ("F", at(6, 0), 3 * LINE),
    "W15_D": ("D", at(4, 0), 4 * LINE), "W15_F": ("F", at(4, 0), 4 * LINE),
    # Week 4 - length test, style F: short loop (2 lines) vs long (4 lines)
    "W16_FS": ("F", 0.0, 2 * LINE), "W16_FL": ("F", 0.0, 4 * LINE),
    "W17_FS": ("F", at(3, 2), 2 * LINE), "W17_FL": ("F", at(3, 2), 4 * LINE),
    "W18_FS": ("F", at(1, 1), 2 * LINE), "W18_FL": ("F", at(1, 1), 4 * LINE),
    "W19_FS": ("F", at(3), 2 * LINE), "W19_FL": ("F", at(3), 4 * LINE),
    "W20_FS": ("F", at(5), 2 * LINE), "W20_FL": ("F", at(5), 4 * LINE),
}

# ---------------------------------------------------------------- 5x7 font
_G = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 10001 11001 10101 10011 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010",
    "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 01010 00100 00100 00100 00100",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "0": "01110 10001 10011 10101 11001 10001 01110",
    "1": "00100 01100 00100 00100 00100 00100 01110",
    "2": "01110 10001 00001 00010 00100 01000 11111",
    "3": "11111 00010 00100 00010 00001 10001 01110",
    "4": "00010 00110 01010 10010 11111 00010 00010",
    "5": "11111 10000 11110 00001 00001 10001 01110",
    "6": "00110 01000 10000 11110 10001 10001 01110",
    "7": "11111 00001 00010 00100 01000 01000 01000",
    "8": "01110 10001 10001 01110 10001 10001 01110",
    "9": "01110 10001 10001 01111 00001 00010 01100",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    ",": "00000 00000 00000 00000 01100 00100 01000",
    "'": "00100 00100 01000 00000 00000 00000 00000",
    "!": "00100 00100 00100 00100 00100 00000 00100",
    "?": "01110 10001 00001 00010 00100 00000 00100",
    "-": "00000 00000 00000 11111 00000 00000 00000",
    ":": "00000 01100 01100 00000 01100 01100 00000",
    "/": "00001 00010 00010 00100 01000 01000 10000",
    "^": "00000 00000 11111 01110 00100 00000 00000",  # down arrow
    " ": "00000 00000 00000 00000 00000 00000 00000",
}
_GCACHE = {}


def glyph(ch, s):
    key = (ch, s)
    if key not in _GCACHE:
        rows = _G.get(ch, _G["?"]).split()
        m = np.array([[c == "1" for c in r] for r in rows])
        _GCACHE[key] = np.repeat(np.repeat(m, s, 0), s, 1)
    return _GCACHE[key]


def text_w(txt, s):
    return max(0, len(txt) * 6 * s - s)


def paint(img, mask, x, y, col):
    h, w = mask.shape
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    m = mask[y0 - y:y1 - y, x0 - x:x1 - x]
    img[y0:y1, x0:x1][m] = col


def draw_text(img, txt, x, y, s, col, shadow=None, off=None):
    for i, ch in enumerate(txt):
        m = glyph(ch, s)
        cx = x + i * 6 * s
        if shadow is not None:
            o = s if off is None else off
            paint(img, m, cx + o, y + o, shadow)
        paint(img, m, cx, y, col)


def draw_center(img, txt, y, s, col, shadow=None, off=None):
    draw_text(img, txt, (W - text_w(txt, s)) // 2, y, s, col, shadow, off)


def wrap(txt, maxch):
    out, cur = [], ""
    for word in txt.split():
        if cur and len(cur) + 1 + len(word) > maxch:
            out.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}" if cur else word
    if cur:
        out.append(cur)
    return out


def typed(txt, t, t0, t1):
    """Typewriter: the line is fully typed after 55% of its length."""
    frac = (t - t0) / max(0.01, 0.55 * (t1 - t0))
    return txt[:max(0, min(len(txt), int(frac * len(txt)) + 1))]


# ---------------------------------------------------------------- images
def pixelate(im, size, block, colors=48):
    small = im.resize((size[0] // block, size[1] // block), Image.BILINEAR)
    small = small.quantize(colors, method=Image.Quantize.MEDIANCUT).convert("RGB")
    return np.asarray(small.resize(size, Image.NEAREST)).astype(np.float32)


def cover():
    return Image.open(COVER).convert("RGB")


# ---------------------------------------------------------------- audio
def load_audio(start, dur):
    r = subprocess.run([FF, "-v", "error", "-ss", f"{start + SONG_DELAY:.3f}", "-t", f"{dur:.3f}",
                        "-i", SONG, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


class Features:
    """Per-frame spectrum bands, kick envelope and kick hits."""

    def __init__(self, a, n, nbands=32, lo=40, hi=12000):
        win = 2048
        hann = np.hanning(win)
        freqs = np.fft.rfftfreq(win, 1 / SR)
        edges = np.geomspace(lo, hi, nbands + 1)
        idx = [np.where((freqs >= edges[b]) & (freqs < edges[b + 1]))[0] for b in range(nbands)]
        idx = [ix if len(ix) else np.array([np.searchsorted(freqs, edges[b])]) for b, ix in enumerate(idx)]
        kick_ix = np.where((freqs >= 40) & (freqs < 140))[0]
        pad = np.pad(a, (win, win))
        bands = np.zeros((n, nbands))
        low = np.zeros(n)
        for i in range(n):
            c = int(i / FPS * SR) + win
            spec = np.abs(np.fft.rfft(pad[c - win // 2:c + win // 2] * hann))
            bands[i] = [np.log1p(spec[ix].mean()) for ix in idx]
            low[i] = np.log1p(spec[kick_ix].mean())
        self.bands = np.clip(bands / (np.percentile(bands, 98, axis=0) + 1e-6), 0, 1) ** 1.6
        low = np.clip(low / (np.percentile(low, 98) + 1e-6), 0, 1)
        self.hit = np.zeros(n, bool)
        last = -99
        for i in range(2, n):
            if low[i] - low[i - 2] > 0.12 and low[i] > 0.6 and i - last > 5:
                self.hit[i] = True
                last = i
        env, e = np.zeros(n), 0.0
        for i in range(n):
            e = 1.0 if self.hit[i] else e * 0.82
            env[i] = e
        self.kick = env
        self.n = n


# ---------------------------------------------------------------- effects
class Post:
    def __init__(self, n, feats, rng, start):
        self.f, self.rng, self.start = feats, rng, start
        self.slices = [[] for _ in range(n)]
        for i in np.where(feats.hit)[0]:
            if rng.random() < 0.55:
                sl = [(int(rng.integers(40, H - 40)), int(rng.integers(4, 22)),
                       int(rng.choice([-1, 1]) * rng.integers(5, 18))) for _ in range(rng.integers(2, 5))]
                for j in range(i, min(n, i + 3)):
                    self.slices[j] = sl
        yy, xx = np.mgrid[0:H, 0:W]
        d = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        self.vig = np.clip(1.15 - 0.45 * d ** 2, 0.45, 1)[..., None]

    def __call__(self, img, i):
        t = self.start + i / FPS
        k = self.f.kick[i]
        if t < INTRO_END:  # underwater wobble
            for y in range(0, H, 2):
                img[y:y + 2] = np.roll(img[y:y + 2], int(3 * np.sin(y / 14 + i / 5)), axis=1)
        for y, h, dx in self.slices[i]:
            img[y:y + h] = np.roll(img[y:y + h], dx, axis=1)
        sh = int(round(k * 3))
        if sh:
            img[..., 0] = np.roll(img[..., 0], sh, axis=1)
            img[..., 2] = np.roll(img[..., 2], -sh, axis=1)
        img *= self.vig
        img += self.rng.normal(0, 7, (H, W, 1))
        return np.clip(img, 0, 255).astype(np.uint8)


def upscale(lo):
    big = np.repeat(np.repeat(lo, UP, 0), UP, 1)
    big[UP - 1::UP] = (big[UP - 1::UP].astype(np.uint16) * 170 >> 8).astype(np.uint8)
    return big


def title(img, y=14, col=PINK):
    draw_center(img, "ME AND MY DEATH", y, 1, col, INK)
    draw_center(img, "KAIN", y + 10, 1, col, INK)


def mirrored_bars(img, f, i, y_mid, height, count=27, col=PINK):
    bw = W // count
    vals = np.interp(np.linspace(0, 31, count), np.arange(32), f.bands[i])
    for b, v in enumerate(vals):
        cells = int(v * height / 5)
        x = b * bw
        for c in range(cells):
            shade = np.array(col) * (0.55 + 0.45 * c / max(1, height / 5))
            img[y_mid - 5 * (c + 1):y_mid - 5 * c - 1, x + 1:x + bw - 1] = shade
            img[y_mid + 5 * c + 1:y_mid + 5 * (c + 1) - 1, x + 1:x + bw - 1] = shade * 0.45


# ---------------------------------------------------------------- style D
class BossFight:
    def __init__(self, n, f, start, dur):
        self.n, self.f, self.start = n, f, start
        self.card = pixelate(cover(), (140, 140), 2)
        yy, xx = np.mgrid[0:H, 0:W]
        self.grid_x = (xx % 15 == 0)
        self.yy = yy

    def frame(self, i):
        f, t, k = self.f, self.start + i / FPS, self.f.kick[i]
        img = np.empty((H, W, 3), np.float32)
        img[:] = DARK
        grid = self.grid_x | ((self.yy + i // 2) % 15 == 0)
        img[grid] = (70, 10, 34)

        # HUD
        draw_text(img, "P1 KAIN", 10, 44, 1, WHITE, INK)
        draw_text(img, "HP", 140, 44, 1, PINK, INK)
        hp = 1 - 0.9 * i / max(1, self.n - 1)
        img[42:51, 154:262] = WHITE
        img[43:50, 155:261] = INK
        img[43:50, 155:155 + int(106 * hp)] = WHITE if k > 0.8 else (PINK if hp > 0.3 else RED)
        title(img, 16)

        # cover card, bounces on the kick
        cy = 62 - int(k * 4)
        img[cy - 3:cy + 143, 62:208] = PINK
        img[cy:cy + 140, 65:205] = self.card

        # dialogue box
        y0, y1 = 222, 322
        img[y0:y1, 8:262] = WHITE
        img[y0 + 2:y1 - 2, 10:260] = PINK
        img[y0 + 3:y1 - 3, 11:259] = INK
        img[y0 - 9:y0 + 1, 16:56] = PINK
        draw_text(img, "KAIN", 22, y0 - 8, 1, INK)
        ln = line_at(t)
        if ln:
            t0, t1, txt = ln
            shown = typed(txt, t, t0, t1)
            rows = wrap(txt, 19)
            pos = 0
            for r, row in enumerate(rows[:4]):
                vis = shown[pos:pos + len(row)]
                pos += len(row) + 1
                draw_text(img, vis, 20, y0 + 12 + r * 21, 2, WHITE, (90, 10, 40))
            if len(shown) >= len(txt) and (i // 8) % 2 == 0:
                draw_text(img, "^", 242, y1 - 14, 1, PINK)

        mirrored_bars(img, f, i, 385, 50)
        return img


# ---------------------------------------------------------------- style F
class BigWord:
    PALETTE = [(BEIGE, INK, RED), (PINK, INK, WHITE), (INK, PINK, WHITE), (RED, BEIGE, INK)]

    def __init__(self, n, f, start, dur):
        self.n, self.f, self.start = n, f, start
        self.thumb = pixelate(cover(), (84, 84), 2)

    @staticmethod
    def word_times(t0, t1, words):
        """Spread words over the first 80% of the line, weighted by length."""
        w = np.array([len(x) + 1.5 for x in words], float)
        starts = np.concatenate([[0], np.cumsum(w)[:-1]]) / w.sum()
        return t0 + starts * 0.8 * (t1 - t0)

    def frame(self, i):
        t, k = self.start + i / FPS, self.f.kick[i]
        ln = line_at(t)
        words, cur, wi = [], "", 0
        if ln:
            t0, t1, txt = ln
            words = txt.split()
            ts = self.word_times(t0, t1, words)
            wi = int(np.searchsorted(ts, t, side="right")) - 1
            cur = words[wi]
            seed = int(t0 * 10) + wi
            since = t - ts[wi]
        else:
            seed, since = 0, 1.0
        bg, fg, hi = self.PALETTE[seed % len(self.PALETTE)]
        img = np.empty((H, W, 3), np.float32)
        img[:] = bg

        # thumbnail + title
        ty = 44 - int(k * 3)
        img[ty - 2:ty + 86, W // 2 - 44:W // 2 + 44] = fg
        img[ty:ty + 84, W // 2 - 42:W // 2 + 42] = self.thumb
        draw_center(img, "ME AND MY DEATH", 16, 1, fg)
        draw_center(img, "KAIN", 26, 1, fg)

        if cur:
            s = max(2, min(7, (W - 16) // (6 * len(cur))))
            if since < 2 / FPS:
                s = min(s + 1, max(2, (W - 4) // (6 * len(cur))))
            jitter = int(k * 3)
            draw_center(img, cur, 206 - 7 * s // 2 + jitter, s, fg, hi, off=2)

            # whole line, current word highlighted
            rows = wrap(" ".join(words), 36)
            y, n = 280, 0
            for row in rows:
                x = (W - text_w(row, 1)) // 2
                for word in row.split():
                    col = hi if n == wi else (fg if n < wi else tuple(c * 0.5 + b * 0.5 for c, b in zip(fg, bg)))
                    draw_text(img, word, x, y, 1, col)
                    x += (len(word) + 1) * 6
                    n += 1
                y += 12
        mirrored_bars(img, self.f, i, 392, 40, col=fg if fg != INK else RED)
        return img


STYLES = {"D": BossFight, "F": BigWord}


# ---------------------------------------------------------------- render
def render(job_id, sheet_only=False):
    style, start, dur = JOBS[job_id]
    n = int(round(dur * FPS))
    f = Features(load_audio(start, dur + 0.2), n)
    rng = np.random.default_rng(sum(map(ord, job_id)))
    post = Post(n, f, rng, start)
    scene = STYLES[style](n, f, start, dur)

    if sheet_only:
        picks = np.linspace(0, n - 1, 6).astype(int)
        tiles = [post(scene.frame(int(i)), int(i)) for i in picks]
        path = os.path.join(ROOT, "render", f"sheet_{job_id}.png")
        Image.fromarray(np.concatenate(tiles, 1)).save(path)
        print(path)
        return

    out = os.path.join(ROOT, f"MAMD_{job_id}.mp4")
    cmd = [FF, "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * UP}x{H * UP}", "-r", str(FPS), "-i", "-",
           "-ss", f"{start + SONG_DELAY:.3f}", "-t", f"{dur:.3f}", "-i", SONG,
           "-af", f"afade=t=in:d=0.04,afade=t=out:st={dur - 0.3:.3f}:d=0.3",
           "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-maxrate", "6M", "-bufsize", "12M",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
           "-shortest", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(upscale(post(scene.frame(i), i)).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit(f"ffmpeg failed on {job_id}")
    print(f"{out}  ({dur:.1f}s)")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--sheet":
        for j in args[1:]:
            render(j, sheet_only=True)
    else:
        for j in args or list(JOBS):
            render(j)
