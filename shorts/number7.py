"""Draw a shirt number on a white-shirted clay footballer in a clip, tracking the torso frame by frame.
Usage: python3 number7.py IN.mp4 OUT.mp4 [debug.png]"""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
IB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
cap = cv2.VideoCapture(sys.argv[1]); fps = cap.get(cv2.CAP_PROP_FPS); W = int(cap.get(3)); H = int(cap.get(4))
out = cv2.VideoWriter(sys.argv[2] + ".tmp.mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, (W, H))
prev = None; k = 0; w0 = None
def torso(fr):
    hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 1] < 70) & (hsv[..., 2] > 135)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return None
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); x, y, w, h, a = st[big]
    if a < 2000: return None
    band = (lab[y:y + int(h * .42), x:x + w] == big)                 # shirt = upper part of white region
    cols = np.where(band.sum(0) > band.shape[0] * .35)[0]
    if len(cols) < 5: return None
    return x + cols.min(), y, x + cols.max(), y + int(h * .38)
ws = []
while True:
    ok, f_ = cap.read()
    if not ok: break
    t_ = torso(f_)
    if t_ is not None: ws.append(t_[2] - t_[0])
W0 = float(np.percentile(ws, 90)); cap.release(); cap = cv2.VideoCapture(sys.argv[1])
while True:
    ok, fr = cap.read()
    if not ok: break
    t = torso(fr)
    if t is not None:
        t = np.array(t, float); prev = t if prev is None else prev * .6 + t * .4   # smooth jitter
    if prev is not None:
        x0, y0, x1, y1 = prev; w = x1 - x0
        w0 = W0
        front = np.clip((w / w0 - .74) / .18, 0, 1)                      # fades out as he turns sideways
        if front > .05:
            sz = int(w0 * .5); im = Image.new("RGBA", (sz * 2, sz * 2)); d = ImageDraw.Draw(im)
            d.text((sz, sz), "7", font=ImageFont.truetype(IB, sz), fill=(200, 30, 45, int(235 * front)), anchor="mm")
            im = im.resize((int(im.width * (.55 + .45 * front)), im.height), Image.LANCZOS)
            base = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).convert("RGBA")
            cx, cy = (x0 + x1) / 2, y0 + w0 * .5
            base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
            fr = cv2.cvtColor(np.asarray(base.convert("RGB")), cv2.COLOR_RGB2BGR)
    out.write(fr)
    if len(sys.argv) > 3 and k in (0, 60, 118): cv2.imwrite(sys.argv[3].replace(".png", f"_{k}.png"), fr)
    k += 1
out.release()
import subprocess; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sys.argv[2] + ".tmp.mp4", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", sys.argv[2]]); print("ok", k)
