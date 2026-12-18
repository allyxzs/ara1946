#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACC = (251, 146, 60)
ACC2 = (74, 222, 128)
BG, PANEL, LINE, TXT, MUT = (11,15,23), (22,32,47), (38,52,76), (232,237,245), (159,176,199)
TITLE = 'Amazon Ingredients Explorer'
SUB = 'Amazonian fruits, river fish and manioc pantry, explored by season.'
STATS = [('Ingredients', 12), ('In season (Jan)', 10), ('Peak month', 1), ('Categories', 4)]
N = 1946

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for base in ("/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"):
        p = base + name
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def motif(d, cx, cy, s, phase=0.0):
    for dx, r in ((-130, 62), (0, 80), (130, 62)):
        sway = 5*math.sin(phase+dx)
        d.line([cx+dx*s, cy+66*s, cx+(dx+sway)*s, cy-30*s], fill=ACC2, width=max(3, int(8*s)))
        d.ellipse([cx+(dx-r+sway)*s, cy-(30+2*r)*s+38*s, cx+(dx+r+sway)*s, cy-30*s+38*s], fill=ACC2)
    for dx, dy, col in ((-90,-46,ACC),(-30,-66,(250,204,21)),(36,-60,ACC),(92,-40,ACC2),(0,-24,ACC)):
        d.ellipse([cx+(dx-12)*s, cy+(dy-12)*s, cx+(dx+12)*s, cy+(dy+12)*s], fill=col)
    for k in range(3):
        pts = [(cx+(-190+x)*s, cy+(78+k*18+9*math.sin((x+phase*40)/42))*s) for x in range(0, 381, 12)]
        d.line(pts, fill=ACC, width=max(2, int(5*s)))

def frame(wpx, hpx, phase=0.0, full=True):
    img = Image.new("RGB", (wpx, hpx), BG)
    d = ImageDraw.Draw(img)
    for i in range(160):
        d.line([(wpx-i*3, 0), (wpx, i*2)], fill=tuple(int(BG[c]+(ACC[c]-BG[c])*0.10*(1-i/160)) for c in range(3)))
    d.text((48, 40), f"ara{N}", font=font(30, True), fill=ACC)
    d.text((48, 82), TITLE, font=font(42 if full else 32, True), fill=TXT)
    d.text((48, 140 if full else 128), SUB[:76], font=font(20), fill=MUT)
    for i, lab in enumerate(("EN", "PT", "ES")):
        x = wpx-250+i*66
        d.rounded_rectangle([x, 44, x+56, 84], radius=20, fill=ACC if i == 0 else PANEL, outline=LINE)
        d.text((x+14, 54), lab, font=font(19, True), fill=BG if i == 0 else MUT)
    motif(d, wpx//2, int(hpx*0.54), 1.4 if full else 1.0, phase)
    if full:
        cw = (wpx-96-3*16)//4
        for i, (lab, val) in enumerate(STATS[:4]):
            x = 48+i*(cw+16); y = hpx-168
            d.rounded_rectangle([x, y, x+cw, y+118], radius=18, fill=PANEL, outline=LINE, width=2)
            d.text((x+20, y+18), str(val), font=font(38, True), fill=ACC)
            d.text((x+20, y+72), lab.upper()[:26], font=font(16, True), fill=MUT)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1280, 800).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 500, phase=i*0.45, full=False) for i in range(14)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=110, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
