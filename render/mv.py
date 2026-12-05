"""Music-video shorts: B-roll clips cut to the beat over one section of the song.

No lip-sync, so each shot is placed by meaning (one shot group per lyric line).
Every shot speed-ramps (fast in, slow out), line ends stutter-loop, kicks punch.

Usage: python render/mv.py [MV1 MV2 ...] [--sheet]   (no ids = MV2-MV5)
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mamd import (FF, SONG, SONG_DELAY, ROOT, BEAT, LINE, SEC, PRE, FPS, PINK, RED, BEIGE, INK, WHITE,
                  Features, BigWord, line_at, wrap, load_audio, at)
from dance import text, glow_layer, gradient_map, COVER, smooth

W, H = 1080, 1920
HOOK_SECS = 5.0
DIR = os.path.join(ROOT, "footage", "mv1")

# name: (file, native fps, duration, anchor x/y for punch-ins)
CLIPS = {
    "wall":   ("VID_20261103_193722282.mp4",   32.99, 3.76, (0.60, 0.50)),  # red room, head back
    "palm":   ("VID_20261103_193722282_1.mp4", 32.81, 3.70, (0.60, 0.50)),  # red room, hand over face
    "write":  ("VID_20261103_194626234.mp4",   32.99, 9.96, (0.52, 0.30)),  # writing in notebook
    "fridge": ("VID_20261103_195021840.mp4",   49.35, 4.88, (0.52, 0.30)),  # against fridge, facepalm
    "couch":  ("VID_20261103_195214135.mp4",   32.98, 12.93, (0.50, 0.38)),  # remote on the couch
    "cat":    ("VID_20261103_195634761.mp4",   32.96, 8.32, (0.55, 0.55)),  # lying with the cat
}
# Dec 4 shoot (footage/dec4). Paths with a "/" are relative to footage/. fps for the variable-rate
# clips is their measured average. None of these show KAIN rapping, so they're safe over any section.
CLIPS.update({
    "lamp":    ("dec4/broll_lamp.mp4",             30.0, 3.02, (0.50, 0.40)),  # warm floor lamp indoors
    "street1": ("dec4/broll_street_night_01.mp4",  30.0, 7.74, (0.50, 0.50)),  # blue hour, lit building, wet road
    "street2": ("dec4/broll_street_night_02.mp4",  25.0, 4.72, (0.50, 0.55)),  # main street, pink lamp, wet sidewalk
    "light1":  ("dec4/broll_streetlight_01.mp4",   25.0, 1.68, (0.58, 0.22)),  # streetlight; anchor keeps the shop sign out
    "light2":  ("dec4/broll_streetlight_02.mp4",   25.0, 3.04, (0.50, 0.35)),  # lamp post, rail crossing, car blur at end
    "feet":    ("dec4/broll_walking_feet.mp4",     25.6, 4.10, (0.50, 0.60)),  # POV walking on gravel at night
    "lot":     ("dec4/broll_wet_lot.mp4",          30.0, 4.78, (0.50, 0.50)),  # wet gravel lot, puddles
    "tower":   ("dec4/broll_lot_tower.mp4",        30.0, 3.70, (0.50, 0.45)),  # radio tower, grey sky
    "carhead": ("dec4/perf_car_02.mp4",            30.0, 3.34, (0.50, 0.35)),  # car, seatbelt, head back
    "chair1":  ("dec4/perf_chair_01.mp4",          30.0, 6.30, (0.50, 0.35)),  # bedroom chair, looking around (first 6.3s)
    "hoodie":  ("dec4/perf_night_hoodie.mp4",      25.1, 10.67, (0.50, 0.30)),  # night, hoodie, porch light, moody
})
PEN = (0.45, 0.80)  # punch-in anchor on the notebook instead of the face

# shots: (beats, clip, in point s, speed, punch-in scale, look, ramp "out"=fast->slow / "in"=slow->fast),
#   one group of 8 beats per lyric line.
# anchors: shot index -> punch-in anchor. flash: shots that open on a cover-art flash.
# line_stutter: (chunk frames, repeats) at each line end. mids: beats where a quick 3x loop ends.
DEFAULTS = dict(dur=None, anchors={}, flash=(), mids=(), line_stutter=(3, 6), pop=PINK,
                leak=(80, 12, 40), kick_fx=1.0, flair=())
JOBS = {
    # hook section: sky / depressed / alone / middle of the night
    "MV1": dict(start=at(5), lines=4, seed=91, hook=["SEND THIS TO WHOEVER'S", "LIVING IN YOUR HEAD"],
                anchors={16: PEN}, flash=(5, 10, 15), mids=(6, 14, 22, 27), shots=[
        (2, "cat", 4.4, 1.7, 1.15, "warm", "out"),    # out of focus -> sharp
        (2, "wall", 1.0, 1.0, 1.30, "warm", "out"),   # head tips back, looking up
        (1, "cat", 6.6, 1.0, 1.70, "duo", "in"),
        (1, "wall", 2.2, 1.0, 1.00, "warm", "out"),
        (2, "wall", 2.6, 0.8, 1.55, "rose", "out"),   # line-end stutter
        (2, "palm", 1.8, 1.0, 1.15, "warm", "out"),   # hand comes up to the face
        (2, "fridge", 1.5, 0.7, 1.20, "rose", "out"),  # slow-mo facepalm (49 fps)
        (1, "palm", 2.9, 1.0, 1.65, "pix", "in"),
        (1, "fridge", 3.2, 1.0, 1.45, "duo", "out"),
        (2, "fridge", 0.0, 0.8, 1.30, "rose", "out"),  # eyes closed on the fridge, stutter
        (2, "couch", 1.6, 1.2, 1.20, "rose", "out"),   # flipping channels
        (2, "cat", 0.0, 1.0, 1.10, "warm", "in"),
        (1, "couch", 5.4, 1.0, 1.60, "duo", "out"),
        (1, "couch", 3.6, 1.0, 1.00, "rose", "in"),
        (2, "cat", 7.0, 0.8, 1.45, "warm", "out"),    # stutter
        (2, "write", 0.4, 1.2, 1.10, "rose", "out"),  # writing at night
        (1, "write", 4.0, 1.0, 1.80, "pix", "in"),    # pen on paper
        (1, "write", 6.2, 1.0, 1.60, "duo", "out"),
        (2, "couch", 9.2, 1.0, 1.35, "rose", "out"),  # hand over mouth
        (1, "wall", 0.0, 1.0, 1.20, "warm", "out"),
        (1, "cat", 3.8, 1.0, 1.10, "warm", "in"),     # blurry again -> loops into the start
    ]),
    # verse 1b: locked in making beats / famous, food to eat / starving, 50 hour weeks / enough from me
    "MV2": dict(start=at(3), lines=4, seed=12, hook=["WROTE THIS AFTER A", "50 HOUR WORK WEEK"],
                anchors={1: PEN, 4: PEN, 17: PEN}, flash=(5, 10, 15), mids=(6, 14, 22, 27),
                pop=RED, leak=(70, 22, 8), shots=[
        (2, "write", 0.5, 1.2, 1.10, "noir", "out"),
        (1, "write", 3.0, 1.0, 1.80, "warm", "in"),   # pen
        (1, "write", 5.5, 1.0, 1.50, "duo", "out"),
        (2, "write", 7.0, 0.9, 1.25, "noir", "out"),
        (2, "write", 8.4, 0.8, 1.60, "warm", "out"),  # pen, line-end stutter
        (2, "couch", 1.5, 1.3, 1.15, "noir", "out"),  # "get famous": flipping channels
        (2, "fridge", 0.0, 1.0, 1.20, "warm", "out"),  # "food to eat": at the fridge
        (1, "fridge", 1.4, 1.0, 1.60, "duo", "in"),
        (1, "couch", 4.0, 1.0, 1.45, "pix", "out"),
        (2, "fridge", 0.6, 0.7, 1.35, "noir", "out"),
        (2, "fridge", 1.8, 0.8, 1.15, "warm", "out"),  # "starving": slow-mo facepalm
        (2, "palm", 1.8, 1.0, 1.20, "noir", "out"),
        (1, "couch", 9.4, 1.0, 1.55, "duo", "in"),    # hand over mouth
        (1, "wall", 2.2, 1.0, 1.40, "pix", "out"),
        (2, "fridge", 3.2, 0.7, 1.30, "noir", "out"),
        (2, "couch", 9.8, 1.0, 1.20, "warm", "out"),  # "you know how it is"
        (2, "wall", 1.6, 0.9, 1.25, "noir", "out"),   # head back
        (1, "write", 2.0, 1.0, 1.70, "duo", "in"),    # pen
        (1, "couch", 12.0, 1.0, 1.00, "warm", "in"),  # gets up, motion blur
        (2, "write", 0.0, 1.0, 1.10, "noir", "out"),  # back to the notebook -> loops
    ]),
    # verse 2, first 3 lines: back by my lonely / dont get to know me / cant get you out my head
    "MV3": dict(start=at(6), lines=3, seed=36, hook=["THIS ONE'S FOR", "THE LONELY ONES"],
                flash=(4, 8), mids=(6, 14, 21), shots=[
        (3, "cat", 0.0, 0.8, 1.10, "rose", "out"),    # lying alone
        (1, "cat", 5.5, 1.0, 1.50, "warm", "in"),
        (2, "couch", 6.0, 0.9, 1.20, "rose", "out"),
        (2, "couch", 7.5, 0.8, 1.45, "warm", "out"),
        (2, "palm", 1.5, 0.9, 1.15, "warm", "out"),   # "sorry baby"
        (2, "palm", 2.5, 0.8, 1.45, "rose", "out"),
        (2, "wall", 0.0, 1.0, 1.20, "duo", "out"),
        (2, "wall", 2.0, 0.8, 1.50, "rose", "out"),   # head back
        (2, "fridge", 1.5, 0.8, 1.20, "rose", "out"),  # "cant get you out my head"
        (1, "fridge", 3.0, 1.0, 1.65, "duo", "in"),
        (1, "couch", 9.6, 1.0, 1.40, "warm", "out"),
        (2, "cat", 3.0, 0.8, 1.30, "rose", "in"),     # focus drifts
        (2, "cat", 6.5, 0.9, 1.15, "warm", "out"),    # -> loops into the start
    ]),
    # chorus: fine alone / me and my death / praying on my death / when im dead. Fast, mostly the red room.
    "MV4": dict(start=at(1), lines=4, seed=44, hook=["I ALMOST DIDN'T", "POST THIS ONE"],
                flash=(6, 12, 18), mids=(6, 14, 22, 27), flair=("strobe",), shots=[
        (1, "wall", 0.0, 1.0, 1.10, "warm", "out"),
        (1, "palm", 0.5, 1.0, 1.50, "duo", "in"),
        (1, "wall", 1.0, 1.0, 1.80, "warm", "out"),
        (1, "palm", 2.6, 1.0, 1.25, "pix", "out"),
        (2, "fridge", 1.6, 0.8, 1.20, "warm", "out"),
        (2, "wall", 2.4, 0.8, 1.55, "duo", "out"),
        (2, "wall", 1.8, 1.0, 1.20, "warm", "out"),   # "me and my death"
        (1, "cat", 6.0, 1.0, 1.50, "duo", "in"),
        (1, "palm", 2.0, 1.0, 1.70, "warm", "out"),
        (1, "couch", 9.4, 1.0, 1.40, "pix", "in"),
        (1, "wall", 3.0, 1.0, 1.00, "duo", "out"),
        (2, "palm", 2.8, 0.7, 1.45, "warm", "out"),
        (1, "write", 1.0, 1.2, 1.10, "duo", "out"),
        (1, "fridge", 2.0, 1.0, 1.60, "warm", "in"),
        (1, "wall", 0.5, 1.0, 1.30, "pix", "out"),
        (1, "couch", 12.0, 1.0, 1.00, "warm", "in"),  # motion blur
        (2, "palm", 1.0, 1.0, 1.20, "duo", "out"),
        (2, "wall", 2.2, 0.8, 1.65, "warm", "out"),
        (2, "cat", 2.0, 1.0, 1.15, "duo", "out"),     # "when im dead"
        (1, "fridge", 3.4, 1.0, 1.55, "warm", "in"),
        (1, "wall", 2.6, 1.0, 1.80, "pix", "out"),
        (2, "palm", 1.4, 0.9, 1.25, "warm", "out"),
        (2, "wall", 0.0, 1.0, 1.10, "duo", "out"),
    ]),
    # underwater intro: "baby wont you slide with me / die with me / love with me / lie with me". Slow, dreamy.
    "MV5": dict(start=0.0, dur=SEC - PRE, lines=2, seed=55, hook=["PLAY THIS AT 2AM", "WITH THE LIGHTS OFF"],
                anchors={6: PEN}, flash=(8,), line_stutter=(3, 4), kick_fx=0.35, flair=("wobble",),
                shots=[
        (2, "cat", 2.0, 0.7, 1.10, "dream", "out"),   # blurry
        (2, "cat", 4.6, 0.7, 1.30, "dream", "in"),    # comes into focus
        (2, "couch", 1.5, 0.8, 1.15, "dream", "out"),
        (2, "couch", 6.0, 0.7, 1.40, "dream", "out"),
        (2, "wall", 0.4, 0.7, 1.15, "dream", "out"),
        (2, "palm", 2.2, 0.7, 1.40, "dream", "out"),
        (2, "write", 3.0, 0.8, 1.60, "dream", "out"),  # pen
        (2, "write", 6.0, 0.7, 1.15, "dream", "in"),
        (2, "fridge", 0.0, 0.7, 1.20, "dream", "out"),
        (2, "fridge", 2.4, 0.6, 1.35, "dream", "out"),
        (2, "wall", 2.2, 0.7, 1.50, "dream", "out"),   # head back
        (2, "couch", 9.4, 0.7, 1.30, "dream", "out"),
        (2, "palm", 0.6, 0.7, 1.10, "dream", "in"),
        (2, "cat", 6.4, 0.7, 1.45, "dream", "out"),
        (2, "write", 0.6, 0.7, 1.10, "dream", "out"),
        (2, "cat", 0.4, 0.7, 1.10, "dream", "in"),     # -> loops into the start
    ]),
}
# Song-only cuts for Nov 30 - Dec 6 (no hook text: "let the song play")
JOBS["SC1"] = dict(JOBS["MV1"], start=at(4), seed=401, hook=None)   # cut A: MV1 shots on the 2nd chorus
JOBS["SC2"] = dict(JOBS["MV2"], start=at(8), seed=802, hook=None, pop=PINK, leak=(80, 12, 40),
                   shots=[(b, c, t, s, z, {"noir": "rose"}.get(l, l), r)
                          for b, c, t, s, z, l, r in JOBS["MV2"]["shots"]])           # cut B: last chorus
JOBS["DRIVE"] = dict(JOBS["MV5"], seed=515, hook=["FOR THE DRIVE HOME"])           # underwater intro

# ---- Dec 6-12 batch: Dec 4 B-roll (+ the Nov 3 clips), over sections other than the chorus
JOBS.update({
    # hook section at night: sky / depressed / alone / middle of the night
    "MV6": dict(start=at(5), lines=4, seed=606, hook=["STARTING TO FEEL DEPRESSED", "GUESS ITS THAT TIME OF YEAR"],
                flash=(4, 8, 12), mids=(6, 14, 22, 27), shots=[
        (2, "light2", 0.2, 0.9, 1.10, "warm", "out"),   # looking at the sky: lamp post against the sky
        (2, "tower", 0.5, 0.9, 1.25, "rose", "out"),
        (2, "light1", 0.0, 0.8, 1.30, "warm", "out"),   # streetlight comes on
        (2, "street1", 1.0, 0.9, 1.15, "duo", "out"),
        (2, "hoodie", 1.0, 0.8, 1.20, "rose", "out"),   # depressed
        (2, "lot", 0.5, 0.9, 1.30, "warm", "out"),      # wet ground
        (2, "feet", 0.5, 1.0, 1.20, "duo", "out"),      # walking alone
        (2, "street2", 0.5, 0.9, 1.25, "warm", "out"),  # time of year
        (2, "chair1", 0.5, 0.9, 1.15, "rose", "out"),   # still feel alone
        (2, "chair1", 3.0, 0.9, 1.45, "warm", "in"),
        (2, "cat", 4.4, 0.9, 1.20, "rose", "out"),      # lying alone
        (2, "hoodie", 5.0, 0.8, 1.35, "duo", "out"),
        (2, "lamp", 0.2, 0.8, 1.10, "warm", "out"),     # middle of the night
        (1, "street2", 2.6, 1.0, 1.60, "pix", "in"),
        (1, "street1", 4.5, 1.0, 1.40, "duo", "out"),
        (2, "carhead", 0.5, 0.8, 1.20, "rose", "out"),  # head back: you dont care
        (2, "lamp", 1.5, 0.8, 1.40, "warm", "out"),     # -> loops into the start
    ]),
    # verse 1b: locked in making beats / famous, food / starving, 50 hour weeks / enough from me
    "MV7": dict(start=at(3), lines=4, seed=707, hook=["I DON'T TEXT BACK I JUST", "WRITE SONGS ABOUT IT"],
                anchors={0: PEN, 1: PEN, 4: PEN, 19: PEN}, flash=(5, 9, 13), mids=(6, 14, 22, 27),
                pop=RED, leak=(70, 22, 8), shots=[
        (2, "write", 0.5, 1.2, 1.10, "noir", "out"),    # locked in
        (1, "write", 3.0, 1.0, 1.80, "warm", "in"),     # pen
        (1, "chair1", 1.0, 1.0, 1.30, "noir", "out"),
        (2, "write", 7.0, 0.9, 1.25, "noir", "out"),
        (2, "lamp", 0.5, 0.8, 1.30, "warm", "out"),     # late night
        (2, "couch", 1.5, 1.3, 1.15, "noir", "out"),    # get famous
        (2, "fridge", 0.0, 1.0, 1.20, "warm", "out"),   # food to eat
        (2, "street1", 1.5, 0.9, 1.20, "noir", "out"),
        (2, "lot", 1.5, 0.9, 1.30, "duo", "out"),
        (2, "carhead", 0.2, 0.8, 1.15, "noir", "out"),  # 50 hour weeks: wiped out in the car
        (2, "feet", 1.0, 1.0, 1.20, "warm", "out"),     # walking in from work
        (2, "tower", 1.0, 0.9, 1.20, "noir", "out"),
        (2, "light2", 0.8, 0.9, 1.30, "duo", "out"),
        (2, "chair1", 3.5, 0.9, 1.20, "noir", "out"),   # you know how it is
        (2, "lamp", 1.2, 0.8, 1.45, "warm", "out"),
        (2, "hoodie", 2.5, 0.8, 1.25, "noir", "out"),   # thats enough from me
        (2, "write", 0.0, 1.0, 1.10, "warm", "out"),    # back to the notebook -> loops
    ]),
    # verse 2, first 3 lines: back by my lonely / dont get to know me / cant get you out my head
    "MV8": dict(start=at(6), lines=3, seed=808, hook=["THIS ONE'S FOR", "THE LONELY ONES"],
                flash=(4, 8), mids=(6, 14, 21), shots=[
        (3, "hoodie", 0.5, 0.8, 1.10, "rose", "out"),   # back by my lonely
        (1, "lamp", 0.8, 1.0, 1.50, "warm", "in"),
        (2, "chair1", 2.0, 0.9, 1.20, "rose", "out"),
        (2, "street2", 1.2, 0.9, 1.30, "warm", "out"),
        (2, "cat", 0.0, 0.8, 1.15, "rose", "out"),      # sorry baby
        (2, "carhead", 1.0, 0.8, 1.30, "warm", "out"),
        (2, "feet", 2.0, 1.0, 1.25, "duo", "out"),
        (2, "light2", 1.5, 0.9, 1.35, "rose", "out"),
        (2, "fridge", 1.5, 0.8, 1.20, "rose", "out"),   # cant get you out my head
        (2, "hoodie", 6.0, 0.8, 1.40, "duo", "out"),
        (2, "street1", 3.0, 0.9, 1.20, "warm", "out"),
        (2, "lamp", 1.8, 0.8, 1.10, "rose", "out"),     # -> loops into the start
    ]),
    # verse 3, lines 3-4, into the chorus: prolly shouldnt post / gotta get it out my head / girl im fine alone
    "MV9": dict(start=at(7, 2), lines=3, seed=909, hook=["PROLLY SHOULDNT", "POST THIS"],
                anchors={1: PEN}, flash=(5, 9), mids=(6, 14, 21), flair=("strobe",), shots=[
        (2, "chair1", 0.3, 1.0, 1.15, "warm", "out"),   # prolly shouldnt post
        (1, "write", 2.0, 1.0, 1.70, "duo", "in"),
        (1, "palm", 0.5, 1.0, 1.40, "warm", "out"),
        (2, "palm", 1.8, 0.9, 1.20, "rose", "out"),
        (2, "carhead", 0.8, 0.9, 1.30, "warm", "out"),
        (2, "wall", 1.0, 1.0, 1.30, "warm", "out"),     # gotta get it out my head: head back
        (2, "fridge", 1.5, 0.7, 1.25, "rose", "out"),
        (1, "couch", 9.4, 1.0, 1.50, "pix", "in"),
        (1, "feet", 1.5, 1.0, 1.30, "duo", "out"),
        (2, "lot", 2.0, 0.9, 1.20, "warm", "out"),
        (2, "lamp", 0.5, 0.8, 1.20, "warm", "out"),     # girl im fine alone
        (2, "street2", 2.0, 0.9, 1.30, "duo", "out"),
        (2, "hoodie", 7.0, 0.8, 1.25, "rose", "out"),
        (2, "chair1", 4.5, 0.9, 1.40, "warm", "out"),   # -> loops into the start
    ]),
})

J = {}  # settings of the job being rendered (DEFAULTS + its JOBS entry)
for _id, _j in JOBS.items():
    assert sum(s[0] for s in _j["shots"]) == 8 * _j["lines"] * (2 if _j["start"] == 0.0 else 1), _id


def load_shot(clip, t_in, span):
    """All native frames for one shot as a list, converted to 1080x1920 RGB."""
    fn, fps, dur, _ = CLIPS[clip]
    t_in = max(0.0, min(t_in, dur - span - 0.1))
    cmd = [FF, "-v", "error", "-ss", f"{t_in:.3f}", "-t", f"{span + 0.15:.3f}",
           "-i", os.path.join(ROOT, "footage", fn) if "/" in fn else os.path.join(DIR, fn),
           "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=rgb24",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, stdout=subprocess.PIPE, check=True).stdout
    n = len(raw) // (W * H * 3)
    frames = [np.frombuffer(raw, np.uint8, W * H * 3, k * W * H * 3).reshape(H, W, 3) for k in range(n)]
    return frames, fps


def sample(frames, fps, t):
    x = min(max(t * fps, 0), len(frames) - 1.001)
    i = int(x)
    f = x - i
    if f < 0.05:
        return frames[i]
    return (frames[i] * (1 - f) + frames[i + 1] * f).astype(np.uint8)


def punch(img, scale, anchor, dx=0, dy=0):
    if scale <= 1.001 and not dx and not dy:
        return img
    cw, ch = int(W / scale), int(H / scale)
    cx = int(np.clip(anchor[0] * W + dx - cw / 2, 0, W - cw))
    cy = int(np.clip(anchor[1] * H + dy - ch / 2, 0, H - ch))
    return np.asarray(Image.fromarray(np.ascontiguousarray(img[cy:cy + ch, cx:cx + cw]))
                      .resize((W, H), Image.BILINEAR))


LUMA = np.array([0.299, 0.587, 0.114], np.float32)


def grade(img, look):
    f = img.astype(np.float32)
    if look == "warm":
        f = (f - 128) * 1.12 + 128
        f *= np.array([1.08, 0.92, 0.98], np.float32)
        f += np.array([10, 0, 6], np.float32)
    elif look == "rose":   # pushes neutral rooms toward the cover's red/pink
        l = f @ LUMA
        tint = np.array([1.25, 0.55, 0.72], np.float32)
        f = 0.35 * f + 0.65 * l[..., None] * tint
        f = (f - 120) * 1.3 + 105
    elif look == "noir":   # gritty black and white, a touch of red in the shadows
        l = f @ LUMA
        l = (l - 118) * 1.45 + 120
        f = l[..., None] * np.array([1.0, 0.94, 0.92], np.float32)
        f += np.clip(90 - l, 0, 90)[..., None] * np.array([0.35, 0, 0.05], np.float32)
    elif look == "dream":  # soft, rosy, blooming highlights
        l = f @ LUMA
        f = 0.55 * f + 0.45 * l[..., None] * np.array([1.2, 0.7, 0.85], np.float32)
        f = (f - 128) * 0.95 + 132
        small = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR)
        bloom = np.asarray(small.filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR), np.float32)
        f = f * 0.75 + bloom * 0.45 - 12
    elif look == "duo":
        f = gradient_map(img)
    elif look == "pix":
        small = Image.fromarray(img).resize((W // 12, H // 12), Image.BILINEAR)
        f = gradient_map(np.asarray(small.resize((W, H), Image.NEAREST)))
    return f


def warp(u, ramp):
    """Shot-local time warp, 0..1 -> 0..1. 'out' starts fast and lands slow; 'in' the reverse."""
    ease = 1 - (1 - u) ** 2 if ramp == "out" else u * u
    return 0.45 * u + 0.55 * ease


def build_plan(n):
    """Per output frame: shot index, shot-local source time, extra zoom, blur flag; plus pops."""
    shots = J["shots"]
    bf = lambda b: int(round(b * BEAT * FPS))
    shot_ix = np.zeros(n, int)
    local = np.zeros(n)
    zoom = np.ones(n)
    blur = np.zeros(n, bool)
    pops = set()
    b = 0
    starts = []
    for si, (beats, clip, t_in, speed, scale, look, ramp) in enumerate(shots):
        a, z = bf(b), min(bf(b + beats), n)
        starts.append(a)
        span = beats * BEAT * speed
        for i in range(a, z):
            u = (i - a) / max(1, z - a)
            shot_ix[i] = si
            local[i] = span * warp(u, ramp)
            blur[i] = (ramp == "out" and u < 0.12) or (ramp == "in" and u > 0.88)
        b += beats

    # stutter loops: replay the slice before the line end, zooming in a step each repeat
    def stutter(end, chunk, reps, grow):
        end = min(end, n)
        s = end - chunk * reps
        for j in range(chunk * reps):
            i = s + j
            if 0 <= i < n:
                src = max(0, s - chunk) + (j % chunk)
                if shot_ix[src] == shot_ix[i]:
                    local[i] = local[src]
                zoom[i] *= 1 + grow * (j // chunk)
                blur[i] = False
                if j % chunk == 0:
                    pops.add(i)

    total = sum(s[0] for s in shots)
    step = total // J["lines"]
    chunk, reps = J["line_stutter"]
    for line in range(J["lines"]):
        stutter(bf(step * (line + 1)), chunk, reps, 0.04)
    for b_end in J["mids"]:   # quick 3x loops inside the lines
        stutter(bf(b_end), 3, 3, 0.07)
    return shot_ix, local, zoom, blur, pops, set(starts)


def render(job, sheet=False):
    J.clear()
    J.update(DEFAULTS)
    J.update(JOBS[job])
    shots = J["shots"]
    start = J["start"]
    dur = J["dur"] or sum(s[0] for s in shots) * BEAT
    hook = J["hook"]
    out = os.path.join(ROOT, f"MAMD_{job}.mp4")
    kfx = J["kick_fx"]

    n = int(round(dur * FPS))
    f = Features(load_audio(start, dur + 0.2), n)
    rng = np.random.default_rng(J["seed"])
    shot_ix, local, zoom, blur, pops, cut_frames = build_plan(n)
    yy = np.linspace(-1, 1, H)[:, None]
    xx = np.linspace(-1, 1, W)[None, :]
    vig = np.clip(1.2 - 0.35 * (xx ** 2 + yy ** 2), 0.55, 1)[..., None].astype(np.float32)
    rows_ix = np.arange(H)[:, None]
    cols_ix = np.arange(W)[None, :]
    beat_frames = {int(round(b * BEAT * FPS)) for b in range(int(dur / BEAT) + 1)}

    loaded = {}
    prev = None
    picks = set(np.linspace(0, n - 1, 10).astype(int)) if sheet else None
    out_frames = []
    p = None
    if not sheet:
        p = subprocess.Popen([
            FF, "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-ss", f"{start + SONG_DELAY:.3f}", "-t", f"{dur:.3f}", "-i", SONG,
            "-af", f"afade=t=in:d=0.03,afade=t=out:st={dur - 0.25:.3f}:d=0.25",
            "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out],
            stdin=subprocess.PIPE)

    for i in range(n):
        si = shot_ix[i]
        beats, clip, t_in, speed, scale, look, ramp = shots[si]
        if si not in loaded:
            loaded.clear()
            loaded[si] = load_shot(clip, t_in, beats * BEAT * speed)
        frames, fps = loaded[si]
        raw = sample(frames, fps, local[i])
        t = start + i / FPS
        k = f.kick[i] * kfx
        anchor = J["anchors"].get(si, CLIPS[clip][3])
        # slow push-in across each shot, plus a punch on the kick
        b0 = sum(s[0] for s in shots[:si])
        u = (i - b0 * BEAT * FPS) / (beats * BEAT * FPS)
        sc = scale * (1 + 0.05 * u) * zoom[i] * (1 + 0.06 * k)
        shake = (int(rng.integers(-14, 15) * k), int(rng.integers(-14, 15) * k))
        img = grade(punch(raw, sc, anchor, *shake), look)

        if "wobble" in J["flair"]:  # underwater ripple
            shift = (5 * np.sin(np.arange(H) / 22 + i / 4)).astype(int)[:, None]
            img = img[rows_ix, (cols_ix - shift) % W]

        if i in cut_frames and i > 0 and si in J["flash"]:  # cover-art flash into a new line
            img = img * 0.15
            top = (H - W) // 2
            img[top:top + W] = COVER
        if f.hit[i] and kfx >= 0.5:
            img = img * 0.6 + 255 * 0.4
        elif i in pops:
            img = img * 0.7 + np.array(J["pop"], np.float32) * 0.3
        elif "strobe" in J["flair"] and (i - int(round(BEAT * FPS / 2))) in beat_frames and shots[si][0] == 1:
            # offbeat negative flash on the fast cuts, mapped back into the cover palette
            img = gradient_map(255 - np.clip(img, 0, 255).astype(np.uint8)).astype(np.float32)

        sh = int(round(k * 10))
        if sh:
            img[..., 0] = np.roll(img[..., 0], sh, axis=1)
            img[..., 2] = np.roll(img[..., 2], -sh, axis=1)
        if k > 0.6 and rng.random() < 0.5:
            for _ in range(int(rng.integers(2, 6))):
                y = int(rng.integers(0, H - 80))
                h = int(rng.integers(12, 80))
                img[y:y + h] = np.roll(img[y:y + h], int(rng.integers(-60, 60)), axis=1)
        # light leak drifting across
        cx = (t * 480) % (W * 2.4) - W * 0.7
        prof = np.exp(-((np.arange(W) - cx) / 280.0) ** 2)[None, :, None]
        img = img + prof * np.array(J["leak"], np.float32)
        if blur[i] and prev is not None:
            img = img * 0.6 + prev * 0.4
        prev = img.copy()
        img *= vig
        img[3::4] *= 0.85
        img += rng.normal(0, 7, (H // 4, W // 4, 1)).repeat(4, 0).repeat(4, 1)
        img[:100] = 0          # letterbox
        img[H - 100:] = 0
        img = np.clip(img, 0, 255).astype(np.uint8)

        text(img, "ME AND MY DEATH - KAIN", W // 2, 170, 4, PINK)
        if hook and t - start < HOOK_SECS:
            hs = min(7, 900 // (6 * max(len(r) for r in hook)))
            for r, row in enumerate(hook):
                y = 250 + r * (10 * hs)
                img[y - 12:y + 8 * hs, 60:W - 60] = INK
                text(img, row, W // 2, y, hs, WHITE, None)

        ln = line_at(t)
        if ln:
            t0, t1, txt = ln
            words = txt.split()
            ts = BigWord.word_times(t0, t1, words)
            wi = int(np.searchsorted(ts, t, side="right")) - 1
            if wi >= 0:
                lay = np.zeros((H, W, 3), np.uint8)
                word = words[wi]
                s = max(6, min(26, 820 // (6 * len(word))))
                if t - ts[wi] < 2 / FPS:
                    s = int(s * 1.15)
                col = [WHITE, BEIGE][wi % 2]  # pink words vanish on the rose grade
                wy = 1230 - 7 * s // 2
                rows = wrap(txt, 26)
                text(lay, word, W // 2, wy, s, PINK, None)
                for r, row in enumerate(rows):
                    text(lay, row, W // 2, 1400 + r * 46, 6, PINK, None)
                img = np.clip(img.astype(np.float32) + glow_layer(lay) * 1.6, 0, 255).astype(np.uint8)
                text(img, word, W // 2, wy, s, col, INK, off=max(4, s // 2))
                for r, row in enumerate(rows):
                    text(img, row, W // 2, 1400 + r * 46, 6, BEIGE)

        if sheet:
            if i in picks:
                out_frames.append(np.asarray(Image.fromarray(img).resize((216, 384))))
        else:
            p.stdin.write(img.tobytes())

    if sheet:
        path = os.path.join(ROOT, "render", f"sheet_{job}.png")
        Image.fromarray(np.concatenate(out_frames, 1)).save(path)
        print(path)
    else:
        p.stdin.close()
        if p.wait():
            raise SystemExit("ffmpeg failed")
        print(out)


if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if not a.startswith("--")] or ["MV2", "MV3", "MV4", "MV5"]
    for job in ids:
        render(job, sheet="--sheet" in sys.argv)
