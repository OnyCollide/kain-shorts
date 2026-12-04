"""Lyric clip: two lines of the song over a dark, slowly drifting still of the cover.

Words light up as they're sung; the rest of the line waits dim. Quiet on purpose:
no cuts, just a kick pulse, grain and a vignette.

Usage: python render/lyric.py [LYR1 LYR2 ...] [--sheet]
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamd import FF, SONG, SONG_DELAY, ROOT, LINE, FPS, PINK, RED, BEIGE, INK, WHITE, Features, BigWord, line_at, wrap, load_audio, at
from dance import text

W, H = 1080, 1920
# id: (song start, duration)
JOBS = {
    "LYR1": (at(5, 2), 2 * LINE),  # i still feel alone even when your here / middle of the night...
    "LYR2": (at(1, 0), 2 * LINE),  # girl im fine alone... / you dont know bout me and my death
}
DIM = (95, 70, 80)


def background():
    src = Image.open(os.path.join(ROOT, "src", "cover.webp")).convert("RGB")
    s = max(W / src.width, H / src.height) * 1.15
    big = src.resize((int(src.width * s), int(src.height * s)), Image.BICUBIC)
    big = big.filter(ImageFilter.GaussianBlur(18))
    f = np.asarray(big, np.float32) * 0.32
    return f


def render(job, sheet=False):
    start, dur = JOBS[job]
    n = int(round(dur * FPS))
    f = Features(load_audio(start, dur + 0.2), n)
    rng = np.random.default_rng(7)
    bg = background()
    bh, bw = bg.shape[:2]
    yy = np.linspace(-1, 1, H)[:, None]
    xx = np.linspace(-1, 1, W)[None, :]
    vig = np.clip(1.25 - 0.55 * (xx ** 2 + yy ** 2), 0.35, 1)[..., None].astype(np.float32)
    out = os.path.join(ROOT, f"MAMD_{job}.mp4")
    picks = set(np.linspace(0, n - 1, 8).astype(int)) if sheet else None
    frames = []
    p = None
    if not sheet:
        p = subprocess.Popen([
            FF, "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-ss", f"{start + SONG_DELAY:.3f}", "-t", f"{dur:.3f}", "-i", SONG,
            "-af", f"afade=t=in:d=0.03,afade=t=out:st={dur - 0.25:.3f}:d=0.25",
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
            "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out],
            stdin=subprocess.PIPE)

    for i in range(n):
        t = start + i / FPS
        u = i / n
        k = f.kick[i]
        z = 1.0 + 0.06 * u + 0.012 * k               # slow push-in, tiny kick pulse
        cw, ch = int(W / z), int(H / z)
        cx = (bw - cw) // 2 + int(30 * np.sin(u * np.pi))
        cy = (bh - ch) // 2
        img = np.asarray(Image.fromarray(bg[cy:cy + ch, cx:cx + cw].astype(np.uint8)).resize((W, H), Image.BILINEAR),
                         np.float32)
        img += k * np.array([26, 2, 10], np.float32)  # pink breath on the kick
        img *= vig
        img += rng.normal(0, 6, (H // 3, W // 3, 1)).repeat(3, 0).repeat(3, 1)[:H, :W]
        img = np.clip(img, 0, 255).astype(np.uint8)

        text(img, "ME AND MY DEATH - KAIN", W // 2, 230, 4, PINK)
        ln = line_at(t)
        if ln:
            t0, t1, txt = ln
            words = txt.split()
            ts = BigWord.word_times(t0, t1, words)
            sung = int(np.searchsorted(ts, t, side="right"))
            rows = wrap(txt, 14)
            s = 9
            y0 = 900 - len(rows) * 6 * s
            wi = 0
            for r, row in enumerate(rows):
                rw = row.split()
                y = y0 + r * 12 * s
                # draw the row word by word so each word can have its own colour
                total = len(row) * 6 * s - s
                x = W // 2 - total // 2
                for w in rw:
                    col = WHITE if wi < sung - 1 else (PINK if wi == sung - 1 else DIM)
                    wpx = len(w) * 6 * s - s
                    text(img, w, x + wpx // 2, y, s, col, INK if col != DIM else None, off=4)
                    x += (len(w) + 1) * 6 * s
                    wi += 1
        if sheet:
            if i in picks:
                frames.append(np.asarray(Image.fromarray(img).resize((216, 384))))
        else:
            p.stdin.write(img.tobytes())

    if sheet:
        path = os.path.join(ROOT, "render", f"sheet_{job}.png")
        Image.fromarray(np.concatenate(frames, 1)).save(path)
        print(path)
    else:
        p.stdin.close()
        if p.wait():
            raise SystemExit("ffmpeg failed")
        print(out)


if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or list(JOBS)
    for j in ids:
        render(j, sheet="--sheet" in sys.argv)
