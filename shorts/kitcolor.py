"""Recolour a white clay football kit (shirt/shorts/socks) to given colours, keeping the fabric shading.
Usage: python3 kitcolor.py IN.mp4|IN.png OUT [region x0,y0,x1,y1 for images]"""
import sys, subprocess, cv2, numpy as np
SHIRT, SHORTS, SOCKS = np.array([30, 24, 178], np.float32), np.array([30, 24, 168], np.float32), np.array([30, 24, 178], np.float32)  # BGR: Portugal red / green
GREEN_TRIM = np.array([40, 120, 0], np.float32)
from rembg import remove, new_session
SESS = new_session("isnet-general-use")
from PIL import Image
def recolor(f, region=None):
    H, W = f.shape[:2]; x0, y0, x1, y1 = region or (0, 0, W, H)
    crop = f[y0:y1, x0:x1]
    pm = np.asarray(remove(Image.fromarray(crop[..., ::-1]), session=SESS, only_mask=True)).astype(np.float32) / 255
    person = np.zeros((H, W), np.float32); person[y0:y1, x0:x1] = pm
    lab = cv2.cvtColor(cv2.GaussianBlur(f, (0, 0), 1.5), cv2.COLOR_BGR2LAB).astype(np.float32)
    cloth = (person > .5) & (lab[..., 1] < 139.5) & (lab[..., 0] > 95)      # cream fabric is less red than clay skin
    cloth = cv2.morphologyEx(cloth.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cloth = cv2.morphologyEx(cloth, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) & (person > .5)
    n, cl, st, _ = cv2.connectedComponentsWithStats(cloth)
    if n > 1:
        big = st[1:, cv2.CC_STAT_AREA].max(); cloth = np.isin(cl, [k for k in range(1, n) if st[k, cv2.CC_STAT_AREA] > big * .03]).astype(np.uint8)
    if region:   # still images under warm light: fill gaps inside each garment's outline (shirt, shorts) with a convex hull
        n2, cl2, st2, _ = cv2.connectedComponentsWithStats(cloth); filled = np.zeros_like(cloth)
        for k in range(1, n2):
            if st2[k, cv2.CC_STAT_AREA] < cloth.sum() * .08: continue
            hull = cv2.convexHull(np.column_stack(np.where(cl2 == k))[:, ::-1].astype(np.int32))
            cv2.fillConvexPoly(filled, hull, 1)
        cloth = np.maximum(cloth, filled & (person > .5).astype(np.uint8))
    ys, xs = np.where(person > .5); top, bot = ys.min(), ys.max(); hh = bot - top
    yy = np.arange(H)[:, None]
    # shirt / shorts split: the waist row where cloth narrows most between 38% and 58% of the body height
    rows = cloth[top:bot].sum(1).astype(float); lo, hi = int(hh * .38), int(hh * .58)
    waist = top + lo + int(np.argmin(np.convolve(rows[lo:hi], np.ones(7) / 7, "same")[3:-3])) + 3
    shorts_end = top + int(hh * .64)
    col = np.where((yy < waist)[..., None], SHIRT, np.where((yy < shorts_end)[..., None], SHORTS, SOCKS))
    # thin green trim: waistband, shorts hem and the top of each sock (like the real kit)
    band = np.zeros((H, 1), bool); t = max(2, int(hh * .006))
    band[waist - t:waist + t] = True
    rowsum = cloth.sum(1); below = np.where(rowsum[shorts_end - int(hh * .08):] == 0)[0]
    hem = shorts_end - int(hh * .08) + (below[0] if len(below) else int(hh * .08)); band[max(0, hem - 2 * t):hem] = True
    sock_rows = np.where(rowsum[hem + 5:] > 0)[0]
    if len(sock_rows): st_ = hem + 5 + sock_rows[0]; band[st_:st_ + 2 * t] = True
    col = np.where(np.broadcast_to(band, (H, W))[..., None], GREEN_TRIM, col)
    gray = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.float32)
    ref = np.percentile(gray[cloth > 0], 75) if cloth.sum() else 200
    shade = np.clip(gray / ref, .35, 1.12)[..., None]
    a = (cv2.GaussianBlur(cloth.astype(np.float32), (0, 0), 1.0) * np.clip(person * 1.3, 0, 1))[..., None]
    out = f.astype(np.float32) * (1 - a) + np.clip(col * shade * 1.15, 0, 255) * a
    return np.clip(out, 0, 255).astype(np.uint8)
src, dst = sys.argv[1], sys.argv[2]
if src.endswith(".mp4"):
    cap = cv2.VideoCapture(src); fps = cap.get(5); W = int(cap.get(3)); H = int(cap.get(4))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
    k = 0
    while True:
        ok, f = cap.read()
        if not ok: break
        p.stdin.write(recolor(f).tobytes()); k += 1
    p.stdin.close(); p.wait(); print("ok", k)
else:
    reg = tuple(int(v) for v in sys.argv[3].split(",")) if len(sys.argv) > 3 else None
    cv2.imwrite(dst, recolor(cv2.imread(src), reg)); print("ok")
