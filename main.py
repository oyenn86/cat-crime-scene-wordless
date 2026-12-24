#!/usr/bin/env python3
"""Wordless comic: proud cat beside an overturned flowerpot. No text anywhere."""
import math, os, random
from PIL import Image, ImageDraw

W = H = 1024
random.seed(7)
img = Image.new("RGB", (W, H), (253, 243, 222))
d = ImageDraw.Draw(img, "RGBA")
INK = (58, 44, 38)

# wall + floor
d.rectangle([0, 0, W, 700], fill=(253, 243, 222))
d.rectangle([0, 700, W, H], fill=(222, 178, 128))
for i in range(6):
    y = 700 + i * 56
    d.line([0, y, W, y], fill=(198, 152, 102), width=4)
# window light patch
d.polygon([(90, 90), (430, 90), (560, 700), (180, 700)], fill=(255, 250, 215, 120))
d.rounded_rectangle([90, 90, 430, 430], 18, outline=(170, 130, 90), width=10)
d.line([260, 90, 260, 430], fill=(170, 130, 90), width=8)
d.line([90, 260, 430, 260], fill=(170, 130, 90), width=8)

def paw(x, y, s=1.0, ang=0, col=(120, 84, 55)):
    for dx, dy, r in [(0, 10, 17), (-24, -8, 10), (-8, -18, 10), (9, -18, 10), (24, -8, 10)]:
        d.ellipse([x+(dx-r)*s, y+(dy-r)*s, x+(dx+r)*s, y+(dy+r)*s], fill=col+(200,))

# soil spill + paw trail from pot to cat
d.ellipse([560, 800, 980, 960], fill=(110, 76, 50))
d.ellipse([600, 780, 940, 930], fill=(133, 95, 62))
for _ in range(90):
    x, y = random.uniform(590, 950), random.uniform(800, 940)
    r = random.uniform(4, 13)
    d.ellipse([x-r, y-r*0.6, x+r, y+r*0.6], fill=random.choice([(90,60,38),(150,110,72),(70,46,30)]))
for x, y in [(700, 900), (640, 930), (575, 905), (520, 940)]:
    paw(x, y, 0.9)

# overturned flowerpot on its side, mouth facing viewer-left
pot = [(700, 640), (940, 600), (965, 760), (730, 800)]
d.polygon(pot, fill=(205, 96, 58), outline=INK)
d.line(pot + [pot[0]], fill=INK, width=9, joint="curve")
d.ellipse([655, 625, 760, 815], fill=(160, 64, 40), outline=INK, width=9)
d.ellipse([680, 650, 735, 790], fill=(95, 58, 38), outline=INK, width=6)
d.line([800, 625, 820, 785], fill=(170, 72, 44), width=14)
d.line([885, 610, 905, 772], fill=(170, 72, 44), width=14)
# fallen plant: stem, leaves, one brave flower
d.line([690, 720, 560, 800], fill=(62, 140, 70), width=12)
for cx, cy, a in [(620, 765, -40), (585, 795, 25), (650, 740, -75), (545, 815, 60)]:
    ex, ey = cx + 70*math.cos(math.radians(a)), cy + 70*math.sin(math.radians(a))
    d.polygon([(cx, cy), (ex, ey-22), (ex+28, ey+18)], fill=(84, 175, 92), outline=(40, 110, 55))
# broken shard
d.polygon([(855, 880), (945, 865), (920, 935)], fill=(205, 96, 58), outline=INK)
d.line([(855, 880), (945, 865), (920, 935), (855, 880)], fill=INK, width=6)

# ---- the cat: sitting tall, chest out, halo of innocence ----
CX = 360
# tail curling around, tip up proudly
d.arc([150, 700, 600, 1010], 300, 150, fill=(245, 150, 60), width=54)
d.arc([150, 700, 600, 1010], 300, 150, fill=INK, width=3)
for a in range(320, 470, 28):
    x = 375 + 225*math.cos(math.radians(a)); y = 855 + 155*math.sin(math.radians(a))
    d.line([x-14, y-20, x+14, y+20], fill=(190, 100, 40), width=12)
# body
d.ellipse([CX-175, 470, CX+175, 960], fill=(250, 165, 70), outline=INK, width=9)
d.ellipse([CX-95, 600, CX+95, 940], fill=(255, 232, 195))
for y in (580, 650, 720):
    d.line([CX-168, y, CX-118, y+18], fill=(205, 110, 45), width=14)
    d.line([CX+168, y, CX+118, y+18], fill=(205, 110, 45), width=14)
# front legs straight, paws together, one paw still dusty
for dx in (-62, 62):
    d.rounded_rectangle([CX+dx-42, 700, CX+dx+42, 945], 40, fill=(250, 165, 70), outline=INK, width=8)
    d.ellipse([CX+dx-52, 905, CX+dx+52, 965], fill=(255, 240, 214), outline=INK, width=7)
    for t in (-22, 0, 22):
        d.line([CX+dx+t, 925, CX+dx+t, 950], fill=INK, width=5)
paw(CX+62, 935, 0.55, col=(110, 76, 50))
# ears
for s in (-1, 1):
    d.polygon([(CX+s*150, 300), (CX+s*185, 130), (CX+s*45, 215)], fill=(250, 165, 70), outline=INK)
    d.line([(CX+s*150, 300), (CX+s*185, 130), (CX+s*45, 215), (CX+s*150, 300)], fill=INK, width=9, joint="curve")
    d.polygon([(CX+s*132, 275), (CX+s*152, 175), (CX+s*75, 225)], fill=(250, 170, 175))
# head held high
d.ellipse([CX-185, 185, CX+185, 545], fill=(252, 175, 80), outline=INK, width=9)
for dx in (-70, 0, 70):
    d.line([CX+dx, 205, CX+dx, 260], fill=(205, 110, 45), width=13)
d.ellipse([CX-120, 390, CX+120, 540], fill=(255, 238, 210))
# smug closed eyes, raised brows of pure innocence
for s in (-1, 1):
    d.arc([CX+s*115-52, 315, CX+s*115+52, 385], 15, 165, fill=INK, width=11)
    d.arc([CX+s*115-58, 272, CX+s*115+58, 330], 200, 340, fill=INK, width=8)
    d.ellipse([CX+s*150-42, 395, CX+s*150+42, 445], fill=(250, 150, 140, 150))
# nose + tiny smug smile, one fang
d.polygon([(CX-24, 425), (CX+24, 425), (CX, 452)], fill=(235, 105, 125), outline=INK)
d.arc([CX-58, 430, CX+2, 495], 20, 150, fill=INK, width=8)
d.arc([CX-2, 430, CX+62, 495], 30, 160, fill=INK, width=8)
d.polygon([(CX+38, 478), (CX+54, 478), (CX+46, 505)], fill=(255, 255, 255), outline=INK)
for s in (-1, 1):
    for dy, ln in [(-18, 150), (8, 165), (34, 145)]:
        d.line([CX+s*95, 440+dy, CX+s*(95+ln), 430+dy*2], fill=INK, width=5)
for k in range(6):
    a = math.radians(k*60)
    d.ellipse([615+42*math.cos(a)-30, 905+42*math.sin(a)-30, 615+42*math.cos(a)+30, 905+42*math.sin(a)+30],
              fill=(245, 120, 160), outline=INK, width=4)
d.ellipse([590, 880, 640, 930], fill=(255, 205, 80), outline=INK, width=4)
# halo
d.ellipse([CX-105, 92, CX+105, 150], outline=(245, 190, 50), width=17)
d.ellipse([CX-105, 92, CX+105, 150], outline=(255, 225, 130), width=6)
# sparkles of innocence
for x, y, r in [(140, 300, 26), (600, 240, 30), (640, 430, 20), (120, 520, 18)]:
    d.polygon([(x, y-r), (x+r*0.28, y-r*0.28), (x+r, y), (x+r*0.28, y+r*0.28),
               (x, y+r), (x-r*0.28, y+r*0.28), (x-r, y), (x-r*0.28, y-r*0.28)], fill=(255, 205, 80), outline=INK)

out = os.environ.get("ENTRY_OUT", "/output/entry.png")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.save(out, optimize=True)
print(out, os.path.getsize(out))
