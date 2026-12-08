"""Render one Tiny Empires Short (1080x1920, 30 fps). Usage: python3 render.py WORK name OUTDIR [preview t1,t2,...]
Retention rules built in: hook title + first caption + voice from frame 0, picture changes on key words,
labels leave when the picture changes, no end card (a small follow pill over the last line instead)."""
import json, math, os, random, subprocess, sys, wave
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0]))); from spec import SHORTS
WORK, NAME, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; PREVIEW = sys.argv[5] if len(sys.argv) > 5 and sys.argv[4] == "preview" else None
S = SHORTS[NAME]; LINES = S["lines"]; ACC = tuple(S["accent"]); D = f"{WORK}/{NAME}"
W, H, FPS, SR = 1080, 1920, 30, 44100
INTER = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
WHITE, YEL, INK = (255, 255, 255), (255, 214, 40), (16, 10, 20)
TM = json.load(open(f"{D}/timing.json")); DURS = TM["durs"]; GAP = .15
STARTS = []; t = 0.0
for d in DURS: STARTS.append(t); t += d + GAP
TOTAL = STARTS[-1] + DURS[-1] + .35
random.seed(7); np.random.seed(7)
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0., min(1., x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
@lru_cache(maxsize=64)
def font(sz): return ImageFont.truetype(INTER, sz)
def paste(dst, im, cx, cy, sc=1., a=1.):
    if sc <= .01 or a <= .01: return
    if sc != 1: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.BICUBIC)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    dst.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)
@lru_cache(maxsize=256)
def txt(s, sz, fill=WHITE, sw=10, maxw=1010):
    f = font(sz); l, t_, r, b = f.getbbox(s, stroke_width=sw)
    im = Image.new("RGBA", (r - l + 20, b - t_ + 20)); ImageDraw.Draw(im).text((10 - l, 10 - t_), s, font=f, fill=fill, stroke_width=sw, stroke_fill=INK)
    sh = Image.new("RGBA", (im.width + 30, im.height + 30)); blk = Image.new("RGBA", im.size, (0, 0, 0, 0)); blk.putalpha(im.getchannel("A").point(lambda v: int(v * .6)))
    sh.paste(blk, (15, 22), blk); sh = sh.filter(ImageFilter.GaussianBlur(7)); sh.alpha_composite(im, (15, 15))
    if sh.width > maxw: sh = sh.resize((maxw, int(sh.height * maxw / sh.width)), Image.LANCZOS)
    return sh
@lru_cache(maxsize=32)
def tape(s, col):
    f = font(58); l, t_, r, b = f.getbbox(s); w, h = r - l + 56, b - t_ + 40
    im = Image.new("RGBA", (w + 20, h + 24)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 16, w + 10, h + 16), radius=12, fill=(0, 0, 0, 100)); d.rounded_rectangle((10, 8, w + 10, h + 8), radius=12, fill=col + (255,))
    d.text((10 + 28 - l, 8 + 20 - t_), s, font=f, fill=WHITE); im = im.rotate(-3, Image.BICUBIC, expand=True)
    return im if im.width <= 1000 else im.resize((1000, int(im.height * 1000 / im.width)), Image.LANCZOS)
@lru_cache(maxsize=32)
def stamp(s):
    f = font(104); l, t_, r, b = f.getbbox(s); w, h = r - l + 70, b - t_ + 56
    im = Image.new("RGBA", (w + 20, h + 20)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((10, 10, w + 10, h + 10), radius=18, outline=(230, 40, 40, 255), width=14, fill=(255, 255, 255, 60))
    d.text((10 + 35 - l, 10 + 28 - t_), s, font=f, fill=(230, 40, 40, 255))
    m = im.getchannel("A"); md = ImageDraw.Draw(m); rr = random.Random(s)
    for _ in range(int(w * h / 700)):
        x, y = rr.uniform(0, w + 20), rr.uniform(0, h + 20); q = rr.uniform(1, 4); md.ellipse((x - q, y - q, x + q, y + q), fill=0)
    im.putalpha(m); im = im.rotate(-8, Image.BICUBIC, expand=True)
    return im if im.width <= 1000 else im.resize((1000, int(im.height * 1000 / im.width)), Image.LANCZOS)
# ---------------- word timing
WT = []
for i, line in enumerate(LINES):
    for w, (a, b) in zip(line[0].split(), TM["wt"][i]): WT.append((STARTS[i] + a, STARTS[i] + b, w, i))
WT[0] = (0.0,) + WT[0][1:]
def wtime(i, word):
    for a, b, w, j in WT:
        if j == i and (w == word or w.strip(",.!?:;$").lower() == word.strip(",.!?:;$").lower()): return a
    for a, b, w, j in WT:
        if j == i and w.strip(",.!?:;$").lower().startswith(word.strip(",.!?:;$").lower()): return a
    raise SystemExit(f"trigger '{word}' not found in line {i}")
CH = []
for i in range(len(LINES)):
    cur = []
    for w in [w for w in WT if w[3] == i]:
        cur.append(w)
        if len(cur) == 3 or w[2].endswith((",", ".", "!", "?", ":")): CH.append(cur); cur = []
    if cur: CH.append(cur)
# ---------------- shots
TL = []
for i, line in enumerate(LINES):
    for b, (tw, p) in enumerate(line[3]):
        t0 = 0.0 if (i == 0 and tw is None) else (STARTS[i] - .12 if tw is None else wtime(i, tw) - .08)
        TL.append((t0, f"{D}/hd/{i}_{b}.png", i))
TL.sort(key=lambda x: x[0])
IMGS = {}
def img(f):
    if f not in IMGS: IMGS[f] = Image.open(f).convert("RGB").resize((1188, 2112), Image.LANCZOS)
    return IMGS[f]
import cv2
CAPS = {}
def clip_frame(path, t):
    """frame of an animated clip (Higgsfield image-to-video) at local time t, upscaled to 1080x1920"""
    if path not in CAPS: c = cv2.VideoCapture(path); CAPS[path] = [c, -1, None, c.get(cv2.CAP_PROP_FPS) or 24, int(c.get(cv2.CAP_PROP_FRAME_COUNT))]
    c, last, img_, fps, n = CAPS[path]; k = max(0, min(n - 1, int(t * fps)))
    if k != last:
        if k != last + 1: c.set(cv2.CAP_PROP_POS_FRAMES, k)
        ok, fr_ = c.read()
        if ok:
            fr_ = cv2.resize(fr_, (W, H), interpolation=cv2.INTER_CUBIC); fr_ = cv2.addWeighted(fr_, 1.35, cv2.GaussianBlur(fr_, (0, 0), 2), -.35, 0)
            img_ = Image.fromarray(cv2.cvtColor(fr_, cv2.COLOR_BGR2RGB)).convert("RGBA"); CAPS[path][2] = img_
        CAPS[path][1] = k
    return CAPS[path][2]
def shot(j, t):
    t0, f, i = TL[j]
    anim = f.replace("/hd/", "/anim/").replace(".png", ".mp4")
    if os.path.exists(anim): return clip_frame(anim, max(0, t - t0)).copy()
    t1 = TL[j + 1][0] if j + 1 < len(TL) else TOTAL; du = max(.8, t1 - t0)
    k = ease((t - t0) / (du + .3)); im = img(f)
    z = (1.0 + .08 * k) if j % 2 == 0 else (1.08 - .08 * k)
    if j > 0: z *= 1 + .05 * max(0, 1 - (t - t0) / .3)
    bw, bh = 1188 / 1.1 / z, 2112 / 1.1 / z; cx = 594 + (k - .5) * 40 * (1 if j % 3 else -1); cy = 1056
    return im.resize((W, H), Image.BILINEAR, box=(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2)).convert("RGBA")
def vign():
    y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / (W * .62)) ** 2 + ((y - H / 2) / (H * .62)) ** 2)
    a = np.clip((r - .55) * 1.6, 0, 1) ** 1.6 * 170; g = np.clip(1 - y / 620, 0, 1) ** 1.5 * 120     # darker top for the hook text
    im = Image.new("RGBA", (W, H), (8, 4, 12, 0)); im.putalpha(Image.fromarray(np.maximum(a, g).astype(np.uint8))); return im
VIG = vign()
def overlays(fr, i, t):
    end = STARTS[i] + DURS[i] + GAP; fade = 1 - ease((t - end + .25) / .25)
    ovs = LINES[i][2]; tapes = [o for o in ovs if o[0] == "tape"]
    for o in ovs:
        t0 = wtime(i, o[2]); p = t - t0
        if p < 0: continue
        if o[0] in ("big", "stamp"):
            if any(x[0] in ("big", "stamp") and x is not o and t0 < wtime(i, x[2]) <= t for x in ovs): continue
            if any(t0 + .05 < b[0] <= t and b[0] < end for b in TL): continue
        if o[0] == "tape": paste(fr, tape(o[1], ACC), W / 2, 330 + 100 * tapes.index(o), sc=back(p / .3), a=fade)
        elif o[0] == "stamp": paste(fr, stamp(o[1]), W / 2, 820, sc=1 + .6 * max(0, 1 - p / .14), a=fade)
        elif o[0] == "big": paste(fr, txt(o[1], 150, YEL, 12), W / 2, 780, sc=back(p / .35) * (1 + .02 * math.sin(t * 7)), a=fade)
def captions(fr, t):
    ch = None
    for c in CH:
        if c[0][0] - .02 <= t < c[-1][1] + .15: ch = c
    if ch is None: return
    ims = [txt(w, 84, YEL if a <= t < b + .05 else WHITE, 10, 2000) for a, b, w, _ in ch]; sp = 8
    tw = sum(im.width for im in ims) + sp * (len(ims) - 1)
    if tw > 1000: s_ = 1000 / tw; ims = [im.resize((int(im.width * s_), int(im.height * s_)), Image.LANCZOS) for im in ims]; tw = 1000
    pp = back((t - ch[0][0]) / .14) if t > .2 else 1; x = (W - tw) / 2
    for im in ims: paste(fr, im, x + im.width / 2, 1400, sc=.9 + .1 * pp); x += im.width + sp
@lru_cache(maxsize=2)
def follow_pill():
    f = font(56); s = "FOLLOW FOR MORE"; tw = f.getlength(s); im = Image.new("RGBA", (int(tw + 80), 110)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, 109), radius=55, fill=ACC + (240,)); d.text((im.width / 2, 55), s, font=f, fill=WHITE, anchor="mm"); return im
def frame(t):
    i = max([j for j, s in enumerate(STARTS) if t >= s - .12] or [0])
    j = max([x for x, b in enumerate(TL) if t >= b[0]] or [0])
    fr = shot(j, t); q = t - TL[j][0]
    if j > 0 and q < .15: fr = Image.blend(shot(j - 1, t), fr, ease(q / .15))
    fr.alpha_composite(VIG)
    if i == 0:   # hook: fully readable on the very first frame
        pz = 1 + .05 * max(0, 1 - t / .4)
        paste(fr, txt(S["title"][0], 104, WHITE, 12), W / 2, 300, sc=pz); paste(fr, txt(S["title"][1], 150, ACC, 14), W / 2, 455, sc=pz)
    overlays(fr, i, t); captions(fr, t)
    if t > TOTAL - 1.8: paste(fr, follow_pill(), W / 2, 1640, sc=back((t - TOTAL + 1.8) / .3))
    return fr
# ---------------- audio
mix = np.zeros((int((TOTAL + 1) * SR), 2))
def add(sig, t0, amp=1.):
    s = int(t0 * SR); n = min(len(sig), len(mix) - s)
    if n > 0 and s >= 0: mix[s:s + n] += np.stack([sig[:n], sig[:n]], 1) * amp
def tone(f, dur, dec=4., harm=(1, .4, .2)):
    t_ = np.arange(int(dur * SR)) / SR; return sum(h * np.sin(2 * np.pi * f * (k + 1) * t_) for k, h in enumerate(harm)) * np.exp(-t_ * dec)
def noise(dur, dec): n = np.random.randn(int(dur * SR)); n = np.convolve(n, np.ones(3) / 3, "same"); return n * np.exp(-np.arange(len(n)) / SR * dec)
def whoosh(): t_ = np.arange(int(.4 * SR)) / SR; return np.random.randn(len(t_)) * np.sin(np.pi * t_ / .4) ** 2 * .5
def thud(): t_ = np.arange(int(.35 * SR)) / SR; return np.sin(2 * np.pi * (55 + 90 * np.exp(-t_ * 25)) * t_) * np.exp(-t_ * 9)
def ching(): a = tone(1975, .6, 6, (1, .5, .3)) * .6; b = tone(2637, .6, 7, (1,)) * .4; return a + b
def pop(): t_ = np.arange(int(.12 * SR)) / SR; f = 400 + 900 * np.exp(-t_ * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t_ * 35)
def render_audio(path):
    bpm = 108; bt = 60 / bpm; m = lambda n: 440 * 2 ** ((n - 69) / 12)
    prog = [(45, [57, 60, 64, 67]), (41, [53, 57, 60, 64]), (48, [55, 60, 64, 67]), (43, [55, 59, 62, 67])]
    for b in range(int(TOTAL / bt) + 1):
        t0 = b * bt; root, chd = prog[(b // 4) % 4]
        if b % 4 == 0:
            for n in chd: add(tone(m(n), 4 * bt, 1., (1, .3, .1)), t0, .03)
        add(tone(m(root - 12), bt * .9, 5, (1, .5, .2)), t0, .14)
        add(thud() * .6, t0, .16) if b % 2 == 0 else add(noise(.15, 30), t0, .05)
        for h in (0, .5): add(noise(.04, 90), t0 + h * bt, .025)
    voice = np.zeros(len(mix))
    for i, st in enumerate(STARTS):
        with wave.open(f"{D}/v{i}.wav") as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; sr = w.getframerate()
        v = resample_poly(v, SR, sr); s = int(st * SR); voice[s:s + len(v)] += v[:len(voice) - s]
    env = uniform_filter1d((np.abs(voice) > .01).astype(float), int(.25 * SR)); duck = 1 - .55 * np.clip(env * 3, 0, 1); mix[:, 0] *= duck; mix[:, 1] *= duck
    add(thud(), 0.0, .55)
    for (t0, f, li) in TL[1:]: add(whoosh(), t0 - .12, .18)
    for i, line in enumerate(LINES):
        for o in line[2]: add({"tape": pop, "stamp": thud, "big": ching}[o[0]](), wtime(i, o[2]), {"tape": .3, "stamp": .55, "big": .4}[o[0]])
    out = mix + np.stack([voice, voice], 1) * .95; out = out[:int(TOTAL * SR)]; fo = int(.3 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out /= np.max(np.abs(out)) / .92
    with wave.open(path, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32000).astype(np.int16).tobytes())
if PREVIEW:
    for x in PREVIEW.split(","): frame(float(x)).convert("RGB").resize((360, 640)).save(f"{D}/p_{float(x):05.1f}.jpg", quality=85)
else:
    os.makedirs(OUT, exist_ok=True); render_audio(f"{D}/audio.wav")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{D}/audio.wav",
                           "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                           f"{OUT}/{NAME}.mp4"], stdin=subprocess.PIPE)
    for fi in range(int(TOTAL * FPS)): ff.stdin.write(frame(fi / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print(NAME, "done", round(TOTAL, 1), flush=True)
