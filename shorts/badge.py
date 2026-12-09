"""Original club-style crest (not any real club's logo): gold crown over a round gold-ringed badge with a star."""
from PIL import Image, ImageDraw, ImageFilter
def crest(size):
    s = size * 4; im = Image.new("RGBA", (s, int(s * 1.25))); d = ImageDraw.Draw(im)
    cx, r = s / 2, s * .42; cy = s * .25 + r * 1.15
    gold, dark, navy, white = (222, 176, 58, 255), (150, 105, 25, 255), (28, 40, 96, 255), (250, 248, 240, 255)
    # crown
    base_y = cy - r * .95; w = r * 1.25
    d.polygon([(cx - w / 2, base_y), (cx - w / 2, base_y - r * .45), (cx - w / 4, base_y - r * .22), (cx, base_y - r * .6),
               (cx + w / 4, base_y - r * .22), (cx + w / 2, base_y - r * .45), (cx + w / 2, base_y)], fill=gold, outline=dark)
    d.rectangle((cx - w / 2, base_y - r * .06, cx + w / 2, base_y + r * .1), fill=gold, outline=dark)
    for x in (cx - w / 2, cx, cx + w / 2): d.ellipse((x - r * .07, base_y - r * .62 - (0 if x != cx else r * .12) + (r * .12 if x != cx else 0), x + r * .07, base_y - r * .48 - (0 if x != cx else r * .12) + (r * .12 if x != cx else 0)), fill=gold, outline=dark)
    # round badge
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=gold, outline=dark, width=int(r * .05))
    d.ellipse((cx - r * .8, cy - r * .8, cx + r * .8, cy + r * .8), fill=white)
    d.ellipse((cx - r * .66, cy - r * .66, cx + r * .66, cy + r * .66), fill=navy)
    import math
    pts = [(cx + r * (.42 if k % 2 == 0 else .18) * math.sin(k * math.pi / 5), cy - r * (.42 if k % 2 == 0 else .18) * math.cos(k * math.pi / 5)) for k in range(10)]
    d.polygon(pts, fill=gold)
    return im.resize((size, int(size * 1.25)), Image.LANCZOS)
if __name__ == "__main__":
    import sys; crest(400).save(sys.argv[1])
