"""Buldak launch shot: put a clear BULDAK label on the front of a generated noodle box. Usage: python3 pack.py SRC.png OUT.png x0 y0 x1 y1"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
IB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; IXB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
src = Image.open(sys.argv[1]).convert("RGB"); x0, y0, x1, y1 = map(int, sys.argv[3:7])
w, h = 400, 600; lab = Image.new("RGB", (w, h), (200, 22, 28)); d = ImageDraw.Draw(lab)
d.rectangle((0, 0, w, 80), fill=(20, 18, 20)); d.text((w / 2, 41), "HOT CHICKEN", font=ImageFont.truetype(IXB, 44), fill=(255, 210, 60), anchor="mm")
f = ImageFont.truetype(IB, 86); d.text((w / 2 + 4, 214), "BULDAK", font=f, fill=(90, 0, 0), anchor="mm"); d.text((w / 2, 210), "BULDAK", font=f, fill=(255, 255, 255), anchor="mm")
d.text((w / 2, 310), "FIRE NOODLES", font=ImageFont.truetype(IB, 50), fill=(255, 210, 60), anchor="mm")
d.polygon([(200, 380), (250, 470), (232, 545), (200, 565), (168, 545), (150, 470)], fill=(255, 150, 20)); d.polygon([(200, 445), (225, 500), (200, 540), (175, 500)], fill=(255, 230, 90))
lab = lab.resize((x1 - x0, y1 - y0), Image.LANCZOS)
base = np.asarray(src).astype(np.float32); L = np.asarray(lab).astype(np.float32)
shade = cv2.GaussianBlur(base.mean(2), (0, 0), 20)[y0:y1, x0:x1]; shade = np.clip(shade / shade.mean(), .75, 1.2)[..., None]
m = np.zeros((y1 - y0, x1 - x0), np.float32); m[4:-4, 4:-4] = 1; m = cv2.GaussianBlur(m, (0, 0), 1.5)[..., None]
base[y0:y1, x0:x1] = base[y0:y1, x0:x1] * (1 - m) + L * shade * m
Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5)).save(sys.argv[2]); print("ok")
