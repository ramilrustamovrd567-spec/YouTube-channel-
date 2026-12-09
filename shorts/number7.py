"""Print a shirt number onto a clay footballer in a clip so it looks like part of the fabric.
The decal is drawn once on frame 0, then moved with an affine transform estimated from feature points
tracked on the shirt (so it bends/turns with the body), clipped to the shirt mask, and blended with the
shirt's own shading and texture. Usage: python3 number7.py IN.mp4 OUT.mp4 [debug.png]"""
import sys, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
IB = os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "fonts_Anton.ttf")   # condensed, football-kit style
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
dec = Image.new("L", (W, H)); ImageDraw.Draw(dec).text((cx, cy), "7", font=ImageFont.truetype(IB, int(sw * .36)), fill=255, anchor="mm")
dec = cv2.GaussianBlur(np.asarray(dec).astype(np.float32) / 255, (0, 0), 1.3)   # same softness as the clip
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0]))); from badge import crest
bsz = int(sw * .17); cr = crest(bsz); bx, by = int(cx + sw * .2 - bsz / 2), int(y + sw * .14)      # wearer's left chest
bdg = np.zeros((H, W, 4), np.float32); ca = np.asarray(cr).astype(np.float32) / 255
bdg[by:by + ca.shape[0], bx:bx + ca.shape[1]] = ca; bdg[..., :3] = bdg[..., 2::-1].copy()          # RGBA -> BGRA
bdg = cv2.GaussianBlur(bdg, (0, 0), 1.0)
g0 = cv2.cvtColor(frames[0], cv2.COLOR_BGR2GRAY)
er = cv2.erode(m0, np.ones((9, 9), np.uint8))
pts0 = cv2.goodFeaturesToTrack(g0, 200, .005, 4, mask=er)
KIT = os.environ.get("KIT"); kit = []
if KIT:
    kc = cv2.VideoCapture(KIT)
    while True:
        ok, kf = kc.read()
        if not ok: break
        kit.append(kf)
WHITE = os.environ.get("INKW") == "1"; NOBADGE = os.environ.get("NOBADGE") == "1"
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
    gf = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx = cv2.Sobel(cv2.GaussianBlur(gf, (0, 0), 3), cv2.CV_32F, 1, 0) / 40; gy = cv2.Sobel(cv2.GaussianBlur(gf, (0, 0), 3), cv2.CV_32F, 0, 1) / 40
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = cv2.remap(d, xx + gx, yy + gy, cv2.INTER_LINEAR)                       # print bends with the fabric folds
    a = (d * mk * .9)[..., None]
    ff = (kit[k] if kit else f).astype(np.float32)
    noise = np.random.default_rng(k).normal(0, 4, (H, W, 1)).astype(np.float32)
    bw_ = cv2.remap(cv2.warpAffine(bdg, A_acc[:2], (W, H), flags=cv2.INTER_LINEAR), xx + gx, yy + gy, cv2.INTER_LINEAR)
    ba = (bw_[..., 3] * mk * .95)[..., None]; shade_ = np.clip(cv2.GaussianBlur(gf, (0, 0), 2.5) / (lum_ref + 1e-6), .55, 1.2)[..., None]
    if not NOBADGE: ff = ff * (1 - ba) + np.clip(bw_[..., :3] * 255 * shade_ + noise, 0, 255) * ba
    ink = (np.clip(242 * shade_ + noise, 0, 255) if WHITE else ff * .13 + noise)                                                      # multiply-style print: keeps the fabric's light and texture
    out_frames.append(np.clip(ff * (1 - a) + ink * a, 0, 255).astype(np.uint8)); continue
    out_frames.append(np.clip(ff * (1 - a) + ink * a, 0, 255).astype(np.uint8))
    if len(sys.argv) > 3 and k in (0, 60, 118): cv2.imwrite(sys.argv[3].replace(".png", f"_{k}.png"), out_frames[-1])
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                      "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", sys.argv[2]], stdin=subprocess.PIPE)
for f in out_frames: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print("ok", len(out_frames))
