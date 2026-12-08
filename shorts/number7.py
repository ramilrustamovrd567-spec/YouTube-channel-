"""Print a shirt number onto a clay footballer in a clip so it looks like part of the fabric.
The decal is drawn once on frame 0, then moved with an affine transform estimated from feature points
tracked on the shirt (so it bends/turns with the body), clipped to the shirt mask, and blended with the
shirt's own shading and texture. Usage: python3 number7.py IN.mp4 OUT.mp4 [debug.png]"""
import sys, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
IB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
INK = np.array([24, 22, 22], np.float32)   # BGR near-black
def shirt_mask(fr):
    hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 1] < 70) & (hsv[..., 2] > 135)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); x, y, w, h, _ = st[big]
    sm = (lab == big).astype(np.uint8)
    return sm, (x, y, w, h)
cap = cv2.VideoCapture(sys.argv[1]); fps = cap.get(cv2.CAP_PROP_FPS); W = int(cap.get(3)); H = int(cap.get(4))
frames = []
while True:
    ok, f = cap.read()
    if not ok: break
    frames.append(f)
m0, (x, y, w, h) = shirt_mask(frames[0])
cols = np.where(m0[y:y + int(h * .4)].sum(0) > 0)[0]; sx0, sx1 = cols.min(), cols.max()   # shirt columns at frame 0
sw = sx1 - sx0; cx = (sx0 + sx1) / 2; cy = y + sw * .62
dec = Image.new("L", (W, H)); ImageDraw.Draw(dec).text((cx, cy), "7", font=ImageFont.truetype(IB, int(sw * .42)), fill=255, anchor="mm")
dec = cv2.GaussianBlur(np.asarray(dec).astype(np.float32) / 255, (0, 0), .8)
g0 = cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY)
er = cv2.erode(m0, np.ones((9, 9), np.uint8))
pts0 = cv2.goodFeaturesToTrack(g0, 200, .005, 4, mask=er)
A_acc = np.eye(3); prev_g = g0; prev_pts = pts0; out_frames = []
lum_ref = cv2.GaussianBlur(g0.astype(np.float32), (0, 0), 3)[m0 > 0].mean()
for k, f in enumerate(frames):
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    if k > 0 and prev_pts is not None and len(prev_pts) >= 6:
        nxt, st, _ = cv2.calcOpticalFlowPyrLK(prev_g, g, prev_pts, None, winSize=(21, 21), maxLevel=3)
        good_old, good_new = prev_pts[st[:, 0] == 1], nxt[st[:, 0] == 1]
        if len(good_new) >= 6:
            A, inl = cv2.estimateAffine2D(good_old, good_new, ransacReprojThreshold=2.0)
            if A is not None: A_acc = np.vstack([A, [0, 0, 1]]) @ A_acc
            prev_pts = good_new[inl[:, 0] == 1].reshape(-1, 1, 2) if inl is not None else good_new.reshape(-1, 1, 2)
        if len(prev_pts) < 40:                                     # top up points on the current shirt
            mk, _ = shirt_mask(f); extra = cv2.goodFeaturesToTrack(g, 150, .005, 4, mask=cv2.erode(mk, np.ones((9, 9), np.uint8)))
            if extra is not None: prev_pts = np.vstack([prev_pts, extra]).astype(np.float32)
    prev_g = g
    d = cv2.warpAffine(dec, A_acc[:2], (W, H), flags=cv2.INTER_LINEAR)
    mk, _ = shirt_mask(f); mk = cv2.GaussianBlur(cv2.erode(mk, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)
    a = (d * mk * .93)[..., None]
    ff = f.astype(np.float32)
    lum = cv2.GaussianBlur(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 2.5)
    shade = np.clip(lum / (lum_ref + 1e-6), .55, 1.25)[..., None]          # folds and shadows of the fabric
    tex = (cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32) - lum)[..., None] * .5   # fine fabric texture
    ink = INK * shade + tex + np.clip(shade - 1, 0, 1) * 30                # slight sheen where light hits
    out_frames.append(np.clip(ff * (1 - a) + ink * a, 0, 255).astype(np.uint8))
    if len(sys.argv) > 3 and k in (0, 60, 118): cv2.imwrite(sys.argv[3].replace(".png", f"_{k}.png"), out_frames[-1])
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                      "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", sys.argv[2]], stdin=subprocess.PIPE)
for f in out_frames: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print("ok", len(out_frames))
