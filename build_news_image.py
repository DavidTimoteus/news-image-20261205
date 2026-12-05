"""Build news-image-20261205 v1.1 — 'Sum up 5 December world news in one image'.
CARA BARU (Boss, 4 Des 2026): pelajari pemenang dulu (studi di work/STUDI_PEMENANG.md),
mock-judge sebelum build (work/MOCK_JUDGE.md), lalu bangun dengan formula ilustrasi:
13 scene flat-drawn (3 hero + 10 kecil) + strip angka + peta + ALSO ON + DATE CHECK
+ footer HOW SURE. Template = pemenang 20261203 + 20261204 (12-0 semua top-5).
KRITIS: 1024x1024 (v2.1 20261203 1600x2250 GAGAL tes otomatis -> rank 9980, non-compliant).
v1 (5 Des 2026, sesi build 00:08 UTC — DI DALAM jendela kompetisi yang buka 00:00 UTC):
hero #1 Fort Hood (pemimpin awal 20261205 + Reuters/AP); 5 scene 5 Des, 8 scene 4 Des;
chip CLAIM oranye baru untuk Hormuz (belum terverifikasi); 6 ilustrasi baru.
Output: news-image-20261205.png (1024x1024) + render 300px.
"""
import math
from PIL import Image, ImageDraw, ImageFont
from worldmap import draw_map, lonlat_to_xy

BASE = "/home/hatch/workspace/makefun/news-image-20261205/"
OUT = BASE + "news-image-20261205.png"
OUT300 = BASE + "news-image-20261205_300px.png"
FONT_DIR = "/usr/share/fonts/truetype/noto/"
F_BLACK = FONT_DIR + "NotoSans-Black.ttf"
F_BOLD = FONT_DIR + "NotoSans-Bold.ttf"
F_REG = FONT_DIR + "NotoSans-Regular.ttf"
F_SERIF_BLACK = FONT_DIR + "NotoSerif-Black.ttf"
F_SERIF_BOLD = FONT_DIR + "NotoSerif-Bold.ttf"

W = H = 1024
NAVY = (15, 23, 42)
NAVY2 = (30, 41, 59)
GOLD = (212, 175, 55)
BG = (248, 250, 252)
CARD = (255, 255, 255)
INK = (15, 23, 42)
MUTED = (100, 116, 139)
LINE = (226, 232, 240)
RED = (185, 28, 28)
PINK_BG = (253, 231, 233)
PINK_TXT = (159, 18, 57)

# chips: (bg, fg) — CLAIM baru di v1 20261205 (Hormuz belum terverifikasi)
CHIP = {
    "CONFIRMED": ((22, 163, 74), (255, 255, 255)),
    "REPORTED": ((37, 99, 235), (255, 255, 255)),
    "OFFICIAL": ((15, 23, 42), (255, 255, 255)),
    "TODAY": ((124, 58, 237), (255, 255, 255)),
    "CLAIM": ((234, 88, 12), (255, 255, 255)),
}
CAT_COLOR = {
    "USA": (29, 78, 216), "MARKETS": (4, 120, 87), "PAKISTAN": (180, 83, 9),
    "LEBANON": (180, 83, 9), "CHESS": (109, 40, 217), "UKRAINE": (185, 28, 28),
    "INDIA": (180, 83, 9), "IRAN": (185, 28, 28), "ECONOMY": (4, 120, 87),
    "CHINA": (185, 28, 28), "ITALY": (29, 78, 216), "AUSTRALIA": (180, 83, 9),
    "PHILIPPINES": (29, 78, 216), "GAZA": (15, 118, 110), "SPACE": (109, 40, 217),
    "INDONESIA": (185, 28, 28), "VENEZUELA": (29, 78, 216), "RUSSIA": (100, 116, 139),
    "MADAGASCAR": (180, 83, 9), "TUNISIA": (4, 120, 87), "HORN OF AFRICA": (15, 118, 110),
    "CLIMATE": (4, 120, 87), "FRANCE": (29, 78, 216), "TECH": (109, 40, 217),
}

# ---------------- flat-drawn illustrations ----------------
# Each takes (d, x0, y0, w, h). All coordinates relative to the box.
def ill_forthood(d, x0, y0, w, h):
    # dawn sky: dark purple top -> orange horizon (3 bands)
    d.rectangle([x0, y0, x0 + w, y0 + h * 0.45], fill=(30, 27, 75))
    d.rectangle([x0, y0 + h * 0.45, x0 + w, y0 + h * 0.72], fill=(124, 58, 74))
    d.rectangle([x0, y0 + h * 0.72, x0 + w, y0 + h], fill=(234, 130, 48))
    for (sx, sy) in [(0.12, 0.12), (0.30, 0.08), (0.55, 0.14), (0.78, 0.08), (0.90, 0.28)]:
        d.ellipse([x0 + w * sx - 2, y0 + h * sy - 2, x0 + w * sx + 2, y0 + h * sy + 2],
                  fill=(255, 255, 255))
    # rising sun (right)
    cx, cy, r = x0 + w * 0.76, y0 + h * 0.66, min(w, h) * 0.24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(251, 191, 36))
    d.ellipse([cx - r * 0.65, cy - r * 0.65, cx + r * 0.65, cy + r * 0.65], fill=(253, 224, 71))
    # base buildings (dark, lit windows)
    for (bx, bw, bh) in [(0.04, 0.24, 0.30), (0.32, 0.20, 0.38), (0.56, 0.22, 0.26)]:
        d.rectangle([x0 + w * bx, y0 + h * (0.98 - bh), x0 + w * (bx + bw), y0 + h * 0.98],
                    fill=(15, 23, 42))
        for i in range(3):
            wx = x0 + w * (bx + 0.03 + i * 0.07)
            d.rectangle([wx, y0 + h * (0.98 - bh + 0.06), wx + w * 0.03, y0 + h * (0.98 - bh + 0.14)],
                        fill=(253, 224, 71))
    # flag pole + US flag (top-right)
    fx = x0 + w * 0.90
    d.line([(fx, y0 + h * 0.10), (fx, y0 + h * 0.98)], fill=(226, 232, 240), width=3)
    d.ellipse([fx - 4, y0 + h * 0.07, fx + 4, y0 + h * 0.13], fill=(253, 224, 71))
    fwx, fwy = w * 0.16, h * 0.20
    for i in range(7):
        col = (185, 28, 28) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([fx - fwx, y0 + h * 0.14 + i * fwy / 7,
                     fx, y0 + h * 0.14 + (i + 1) * fwy / 7], fill=col)
    d.rectangle([fx - fwx, y0 + h * 0.14, fx - fwx * 0.55, y0 + h * 0.14 + fwy * 4 / 7],
                fill=(29, 78, 216))

def ill_bitcoin(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(15, 23, 42))
    # falling red chart (left)
    pts = [(x0 + w * 0.06, y0 + h * 0.22), (x0 + w * 0.20, y0 + h * 0.30),
           (x0 + w * 0.32, y0 + h * 0.26), (x0 + w * 0.44, y0 + h * 0.48),
           (x0 + w * 0.54, y0 + h * 0.62)]
    d.line(pts, fill=(239, 68, 68), width=4, joint="curve")
    d.polygon([(x0 + w * 0.54, y0 + h * 0.62), (x0 + w * 0.44, y0 + h * 0.60),
               (x0 + w * 0.54, y0 + h * 0.74)], fill=(239, 68, 68))
    # gold coin (right)
    cx, cy, r = x0 + w * 0.74, y0 + h * 0.52, min(w, h) * 0.30
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    d.ellipse([cx - r * 0.82, cy - r * 0.82, cx + r * 0.82, cy + r * 0.82],
              outline=(255, 255, 255), width=2)
    bf = ImageFont.truetype(F_BLACK, 34)
    tw = d.textlength("B", font=bf)
    d.text((cx - tw / 2, cy - 20), "B", font=bf, fill=(255, 255, 255))
    # small coins bottom-left
    for (sx, sy, sr) in [(0.14, 0.82, 0.07), (0.26, 0.88, 0.05)]:
        d.ellipse([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
                  fill=(247, 147, 26))

def ill_mine(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 243, 199))
    # mountains
    d.polygon([(x0, y0 + h * 0.62), (x0 + w * 0.28, y0 + h * 0.14), (x0 + w * 0.56, y0 + h * 0.62)],
              fill=(120, 113, 108))
    d.polygon([(x0 + w * 0.44, y0 + h * 0.62), (x0 + w * 0.72, y0 + h * 0.22), (x0 + w, y0 + h * 0.62)],
              fill=(87, 83, 78))
    d.polygon([(x0 + w * 0.22, y0 + h * 0.26), (x0 + w * 0.28, y0 + h * 0.14),
               (x0 + w * 0.34, y0 + h * 0.26)], fill=(255, 255, 255))
    # mine entrance (dark arch)
    cx = x0 + w * 0.5
    d.pieslice([cx - w * 0.20, y0 + h * 0.52, cx + w * 0.20, y0 + h * 1.00], start=180, end=360,
               fill=(41, 37, 36))
    d.rectangle([cx - w * 0.20, y0 + h * 0.76, cx + w * 0.20, y0 + h * 0.98], fill=(41, 37, 36))
    # timber frame
    d.rectangle([cx - w * 0.24, y0 + h * 0.74, cx + w * 0.24, y0 + h * 0.80], fill=(146, 64, 14))
    # rails
    d.line([(x0 + w * 0.10, y0 + h * 0.94), (cx - w * 0.10, y0 + h * 0.88)], fill=(100, 116, 139), width=2)
    d.line([(cx + w * 0.10, y0 + h * 0.88), (x0 + w * 0.90, y0 + h * 0.94)], fill=(100, 116, 139), width=2)
    # warning triangle
    d.polygon([(x0 + w * 0.84, y0 + h * 0.10), (x0 + w * 0.92, y0 + h * 0.26),
               (x0 + w * 0.76, y0 + h * 0.26)], fill=(250, 204, 21),
              outline=(185, 28, 28))
    d.text((x0 + w * 0.845, y0 + h * 0.155), "!", font=ImageFont.truetype(F_BLACK, 12),
           fill=(185, 28, 28))

def ill_chess(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(245, 230, 200))
    # board 4x4
    bx0, by0 = x0 + w * 0.08, y0 + h * 0.10
    bs = min(w * 0.84, h * 0.80) / 4
    for r in range(4):
        for c in range(4):
            col = (255, 255, 255) if (r + c) % 2 == 0 else (30, 41, 59)
            d.rectangle([bx0 + c * bs, by0 + r * bs, bx0 + (c + 1) * bs, by0 + (r + 1) * bs],
                        fill=col)
    d.rectangle([bx0, by0, bx0 + 4 * bs, by0 + 4 * bs], outline=(120, 72, 20), width=3)
    # white king (left) + black queen (right) as simple pieces
    for (px, py, col, crown) in [(0.30, 0.62, (255, 255, 255), True),
                                 (0.70, 0.62, (15, 23, 42), False)]:
        cx, cy = x0 + w * px, y0 + h * py
        d.ellipse([cx - w * 0.06, cy - h * 0.22, cx + w * 0.06, cy - h * 0.08], fill=col,
                  outline=(100, 116, 139), width=1)
        if crown:
            d.polygon([(cx - w * 0.06, cy - h * 0.22), (cx - w * 0.03, cy - h * 0.32),
                       (cx, cy - h * 0.22), (cx + w * 0.03, cy - h * 0.32),
                       (cx + w * 0.06, cy - h * 0.22)], fill=col, outline=(100, 116, 139))
        d.polygon([(cx - w * 0.09, cy + h * 0.14), (cx - w * 0.05, cy - h * 0.08),
                   (cx + w * 0.05, cy - h * 0.08), (cx + w * 0.09, cy + h * 0.14)], fill=col,
                  outline=(100, 116, 139), width=1)
        d.rectangle([cx - w * 0.11, cy + h * 0.14, cx + w * 0.11, cy + h * 0.20], fill=col,
                    outline=(100, 116, 139), width=1)

def ill_tanker(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h * 0.55], fill=(191, 219, 254))
    d.ellipse([x0 + w * 0.80, y0 + h * 0.08, x0 + w * 0.94, y0 + h * 0.24], fill=(250, 204, 21))
    d.rectangle([x0, y0 + h * 0.55, x0 + w, y0 + h], fill=(37, 99, 235))
    for i in range(3):
        wx = x0 + w * (0.08 + i * 0.30)
        d.arc([wx, y0 + h * 0.60, wx + w * 0.22, y0 + h * 0.80], start=180, end=360,
              fill=(255, 255, 255), width=3)
    # tanker hull (red) + superstructure
    d.polygon([(x0 + w * 0.08, y0 + h * 0.48), (x0 + w * 0.92, y0 + h * 0.48),
               (x0 + w * 0.84, y0 + h * 0.68), (x0 + w * 0.16, y0 + h * 0.68)], fill=(153, 27, 27))
    d.rectangle([x0 + w * 0.68, y0 + h * 0.30, x0 + w * 0.86, y0 + h * 0.48], fill=(255, 255, 255))
    d.rectangle([x0 + w * 0.70, y0 + h * 0.34, x0 + w * 0.84, y0 + h * 0.40], fill=(29, 78, 216))
    # sea mine (spiky black ball) front-right
    mx, my, mr = x0 + w * 0.78, y0 + h * 0.78, min(w, h) * 0.09
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(mx + mr * 0.8 * math.cos(a), my + mr * 0.8 * math.sin(a)),
                (mx + mr * 1.5 * math.cos(a), my + mr * 1.5 * math.sin(a))],
               fill=(15, 23, 42), width=2)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(15, 23, 42))
    # flame on tanker
    d.polygon([(x0 + w * 0.30, y0 + h * 0.48), (x0 + w * 0.36, y0 + h * 0.28),
               (x0 + w * 0.42, y0 + h * 0.48)], fill=(249, 115, 22))

def ill_strike(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 242, 242))
    # train (red/white) stopped
    tx0, ty0 = x0 + w * 0.06, y0 + h * 0.42
    d.rounded_rectangle([tx0, ty0, tx0 + w * 0.62, ty0 + h * 0.34], radius=8, fill=(185, 28, 28))
    for i in range(3):
        wx = tx0 + w * (0.06 + i * 0.18)
        d.rectangle([wx, ty0 + h * 0.07, wx + w * 0.10, ty0 + h * 0.20], fill=(255, 255, 255))
    d.line([(x0, y0 + h * 0.86), (x0 + w, y0 + h * 0.86)], fill=(120, 113, 108), width=3)
    # no-entry sign (right)
    cx, cy, r = x0 + w * 0.80, y0 + h * 0.42, min(w, h) * 0.26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(185, 28, 28))
    d.ellipse([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78],
              outline=(255, 255, 255), width=2)
    d.rectangle([cx - r * 0.70, cy - r * 0.14, cx + r * 0.70, cy + r * 0.14], fill=(255, 255, 255))

def ill_protest(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 215, 170))
    d.line([(x0 + w * 0.14, y0 + h * 0.12), (x0 + w * 0.14, y0 + h * 0.55)], fill=(120, 113, 108), width=3)
    d.rectangle([x0 + w * 0.14, y0 + h * 0.12, x0 + w * 0.36, y0 + h * 0.28], fill=(250, 204, 21))
    d.line([(x0 + w * 0.86, y0 + h * 0.10), (x0 + w * 0.86, y0 + h * 0.50)], fill=(120, 113, 108), width=3)
    d.rectangle([x0 + w * 0.66, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.26], fill=(22, 163, 74))
    for i, cx in enumerate([0.22, 0.40, 0.58, 0.76]):
        cxx = x0 + w * cx
        d.ellipse([cxx - w * 0.06, y0 + h * 0.52, cxx + w * 0.06, y0 + h * 0.68], fill=(30, 41, 59))
        d.rounded_rectangle([cxx - w * 0.09, y0 + h * 0.66, cxx + w * 0.09, y0 + h * 0.95],
                            radius=6, fill=(30, 41, 59))
    d.rectangle([x0 + w * 0.44, y0 + h * 0.30, x0 + w * 0.68, y0 + h * 0.46],
                fill=(255, 255, 255), outline=(30, 41, 59), width=2)

def ill_kyiv(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(203, 213, 225))
    for (sx, sy, sr) in [(0.30, 0.16, 0.10), (0.38, 0.08, 0.08), (0.24, 0.06, 0.07)]:
        d.ellipse([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
                  fill=(148, 163, 184))
    bx, bw = x0 + w * 0.14, w * 0.42
    d.polygon([(bx, y0 + h * 0.85), (bx, y0 + h * 0.30), (bx + bw * 0.30, y0 + h * 0.22),
               (bx + bw * 0.45, y0 + h * 0.34), (bx + bw * 0.62, y0 + h * 0.26),
               (bx + bw, y0 + h * 0.36), (bx + bw, y0 + h * 0.85)], fill=(100, 116, 139))
    for i in range(3):
        for j in range(2):
            wx = bx + bw * (0.12 + i * 0.30); wy = y0 + h * (0.46 + j * 0.18)
            d.rectangle([wx, wy, wx + w * 0.06, wy + h * 0.09], fill=(253, 224, 71))
    d.rectangle([x0 + w * 0.62, y0 + h * 0.48, x0 + w * 0.90, y0 + h * 0.85], fill=(71, 85, 105))
    for i, cx in enumerate([0.66, 0.76, 0.86]):
        cxx = x0 + w * cx
        d.rectangle([cxx - 4, y0 + h * 0.84, cxx + 4, y0 + h * 0.99], fill=(255, 255, 255))
        d.ellipse([cxx - 5, y0 + h * 0.76, cxx + 5, y0 + h * 0.86], fill=(250, 204, 21))

def ill_bank(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 243, 199))
    cx = x0 + w * 0.5
    d.polygon([(cx - w * 0.34, y0 + h * 0.30), (cx, y0 + h * 0.08), (cx + w * 0.34, y0 + h * 0.30)],
              fill=(180, 83, 9))
    d.ellipse([cx - w * 0.05, y0 + h * 0.14, cx + w * 0.05, y0 + h * 0.28], fill=(255, 255, 255))
    d.text((cx - 6, y0 + h * 0.15), "%", font=ImageFont.truetype(F_BOLD, 16), fill=(180, 83, 9))
    for i in range(3):
        colx = x0 + w * (0.22 + i * 0.24)
        d.rectangle([colx - w * 0.035, y0 + h * 0.34, colx + w * 0.035, y0 + h * 0.76],
                    fill=(255, 255, 255), outline=(180, 83, 9), width=2)
    d.rectangle([x0 + w * 0.12, y0 + h * 0.76, x0 + w * 0.88, y0 + h * 0.84], fill=(180, 83, 9))
    d.rectangle([x0 + w * 0.08, y0 + h * 0.84, x0 + w * 0.92, y0 + h * 0.92], fill=(146, 64, 14))

def ill_chart(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255))
    base = y0 + h * 0.82
    d.line([(x0 + w * 0.08, base), (x0 + w * 0.95, base)], fill=(100, 116, 139), width=2)
    bars = [0.42, 0.55, 0.48, 0.38, 0.22]
    bw = w * 0.11
    for i, bh in enumerate(bars):
        bx = x0 + w * (0.10 + i * 0.17)
        col = (22, 163, 74) if i < 3 else (185, 28, 28)
        d.rectangle([bx, base - h * bh, bx + bw, base], fill=col)
    d.line([(x0 + w * 0.12, y0 + h * 0.30), (x0 + w * 0.88, y0 + h * 0.62)],
           fill=(185, 28, 28), width=4)
    d.polygon([(x0 + w * 0.88, y0 + h * 0.62), (x0 + w * 0.74, y0 + h * 0.58),
               (x0 + w * 0.86, y0 + h * 0.74)], fill=(185, 28, 28))

def ill_train(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(220, 252, 231))
    d.polygon([(x0, y0 + h * 0.70), (x0 + w * 0.25, y0 + h * 0.18), (x0 + w * 0.50, y0 + h * 0.70)],
              fill=(34, 197, 94))
    d.polygon([(x0 + w * 0.40, y0 + h * 0.70), (x0 + w * 0.68, y0 + h * 0.28), (x0 + w, y0 + h * 0.70)],
              fill=(22, 163, 74))
    for (sx, sy, sr) in [(0.80, 0.18, 0.06), (0.86, 0.10, 0.05)]:
        d.ellipse([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
                  fill=(255, 255, 255))
    tx0, ty0 = x0 + w * 0.06, y0 + h * 0.52
    d.rounded_rectangle([tx0, ty0, tx0 + w * 0.84, ty0 + h * 0.30], radius=8, fill=(21, 101, 52))
    for i in range(4):
        wx = tx0 + w * (0.08 + i * 0.19)
        d.rectangle([wx, ty0 + h * 0.07, wx + w * 0.11, ty0 + h * 0.20], fill=(253, 224, 71))
    d.ellipse([tx0 + w * 0.12, ty0 + h * 0.30, tx0 + w * 0.20, ty0 + h * 0.38], fill=(30, 41, 59))
    d.ellipse([tx0 + w * 0.64, ty0 + h * 0.30, tx0 + w * 0.72, ty0 + h * 0.38], fill=(30, 41, 59))
    d.line([(x0, y0 + h * 0.92), (x0 + w, y0 + h * 0.92)], fill=(120, 113, 108), width=3)

def ill_docs(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(254, 249, 195))
    d.rectangle([x0 + w * 0.14, y0 + h * 0.12, x0 + w * 0.62, y0 + h * 0.86],
                fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    d.rectangle([x0 + w * 0.38, y0 + h * 0.20, x0 + w * 0.86, y0 + h * 0.94],
                fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    for i in range(4):
        ly = y0 + h * (0.34 + i * 0.14)
        d.line([(x0 + w * 0.44, ly), (x0 + w * 0.80, ly)], fill=(148, 163, 184), width=2)
    sx, sy, sr = x0 + w * 0.62, y0 + h * 0.72, min(w, h) * 0.17
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], outline=(185, 28, 28), width=3)
    d.text((sx - 8, sy - 6), "OK", font=ImageFont.truetype(F_BOLD, 11), fill=(185, 28, 28))

def ill_thermo(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255))
    pts = [(x0 + w * 0.06, y0 + h * 0.72), (x0 + w * 0.22, y0 + h * 0.62),
           (x0 + w * 0.34, y0 + h * 0.66), (x0 + w * 0.50, y0 + h * 0.40),
           (x0 + w * 0.60, y0 + h * 0.30)]
    d.line(pts, fill=(185, 28, 28), width=4, joint="curve")
    tx, ty = x0 + w * 0.72, y0 + h * 0.10
    tw, th = w * 0.14, h * 0.62
    d.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=6, fill=(226, 232, 240),
                        outline=(100, 116, 139), width=2)
    d.rectangle([tx + 2, ty + th * 0.18, tx + tw - 2, ty + th - 2], fill=(185, 28, 28))
    d.ellipse([tx - tw * 0.25, ty + th - tw * 0.25, tx + tw * 1.25, ty + th + tw * 0.75],
              fill=(185, 28, 28))
    d.text((tx + tw + 4, ty + h * 0.05), "41°C", font=ImageFont.truetype(F_BOLD, 13), fill=(185, 28, 28))

# ---------------- data ----------------
# (n, category, headline, dek, source, chip, badge, date, lon, lat, illustrator, region)
# v1.1 20261205: 4 scene 5 Des (3 hero + Chess), 9 scene 4 Des (Lebanon 5->4 Des, verdict Sye 5 Des 07:39 WIB).
SCENES = [
 (1, "USA", "Firing squad at Fort Hood",
  "Supreme Court clears the way; Hasan dies at 1pm CT today, first execution since 1961.",
  "Reuters", "TODAY", "1PM CT", "5 Dec", -97.8, 31.1, ill_forthood, "USA"),
 (2, "MARKETS", "Bitcoin under $50,000",
  "Crypto slides below $50K on encryption-security fears; fear gauge hits record low.",
  "WSJ", "CONFIRMED", "UNDER $50K", "5 Dec", None, None, ill_bitcoin, "GLOBAL"),
 (3, "PAKISTAN", "Hostages at Pakistan mine",
  "Militants storm Barrick's Reko Diq copper-gold camp; security forces launch rescue.",
  "Reuters", "CONFIRMED", "HOSTAGES", "5 Dec", 62.0, 29.0, ill_mine, "PAKISTAN"),
 (4, "LEBANON", "Grenade hits Lebanese troops",
  "Three soldiers hurt in blast amid Hezbollah protests.",
  "Al Jazeera", "CONFIRMED", "3 HURT", "4 Dec", 35.5, 33.9, ill_protest, "LEBANON"),
 (5, "CHESS", "Chess Game 9 ends in draw",
  "41-move draw; Sindarov keeps two-point lead.",
  "Reuters", "CONFIRMED", "GAME 9", "5 Dec", 6.1, 46.2, ill_chess, "SWITZERLAND"),
 (6, "UKRAINE", "Kyiv mourns its dead",
  "Day of Mourning for 13 killed in two days; embassy damaged.",
  "Reuters", "CONFIRMED", "13 KILLED", "4 Dec", 30.5, 50.5, ill_kyiv, "UKRAINE"),
 (7, "INDIA", "India surprises with rate hike",
  "Repo rate up half a point to 6.00%; inflation tops 6%.",
  "Reuters", "OFFICIAL", "6.00%", "4 Dec", 77.2, 28.6, ill_bank, "INDIA"),
 (8, "IRAN", "Iran says tankers hit mines",
  "Tehran claims tankers hit mines; claim unverified.",
  "Al Jazeera", "CLAIM", "UNVERIFIED", "4 Dec", 56.0, 26.5, ill_tanker, "IRAN"),
 (9, "ECONOMY", "US payrolls shrink 6,000",
  "Jobs fall against +90,000 forecast; jobless rate 4.0%.",
  "BLS", "OFFICIAL", "-6K", "4 Dec", -77.0, 38.9, ill_chart, "USA"),
 (10, "CHINA", "Kim heads home by train",
  "Kim ends China visit; crosses home at dawn after Xi talks.",
  "Yonhap", "CONFIRMED", "BY TRAIN", "4 Dec", 125.8, 39.0, ill_train, "CHINA"),
 (11, "USA", "Bolton gets six months",
  "Ex-NSA chief sentenced in Maryland over classified material.",
  "AP", "CONFIRMED", "6 MONTHS", "4 Dec", -76.9, 39.0, ill_docs, "USA"),
 (12, "ITALY", "Italy general strike halts trains",
  "24-hour walkout stops rail, schools and flights nationwide.",
  "Reuters", "CONFIRMED", "24-HR STRIKE", "4 Dec", 12.5, 41.9, ill_strike, "ITALY"),
 (13, "AUSTRALIA", "Sydney's first big heatwave",
  "Western Sydney tops 41°C; total fire bans across the state.",
  "BoM", "CONFIRMED", "41°C", "4 Dec", 151.2, -33.9, ill_thermo, "AUSTRALIA"),
]

# (region, headline, date, region-tag) — 17 items
ALSO = [
 ("PHILIPPINES", "Duterte testifies at trial, Day 49", "4 Dec", "PHILIPPINES"),
 ("GAZA", "Rains flood Gaza displacement camps", "4 Dec", "GAZA"),
 ("SPACE", "Falcon 9 launches spy satellites", "4 Dec", "USA"),
 ("INDONESIA", "Papua unrest toll reaches 62", "4 Dec", "INDONESIA"),
 ("VENEZUELA", "Gonzalez, Machado at Coromoto feast", "4 Dec", "VENEZUELA"),
 ("RUSSIA", "Fire at Sarov nuclear centre kills 5", "4 Dec", "RUSSIA"),
 ("UKRAINE", "Russian strikes kill 25 across Ukraine", "4 Dec", "UKRAINE"),
 ("MADAGASCAR", "Court warrants ex-president Rajoelina", "4 Dec", "MADAGASCAR"),
 ("TUNISIA", "23 migrants die as boat sinks off Tunisia", "4 Dec", "TUNISIA"),
 ("HORN OF AFRICA", "UN appeals $2.8bn to fight famine risk", "4 Dec", "HORN OF AFRICA"),
 ("USA", "Trump: Putin won't attend G20; Lavrov to lead", "4 Dec", "USA"),
 ("USA", "Vance meets Qatar, UAE on Iran outreach", "4 Dec", "USA"),
 ("USA", "Trump defends Huang after Senate grilling", "4 Dec", "USA"),
 ("CLIMATE", "WMO: El Nino could run into 2027", "4 Dec", "GLOBAL"),
 ("FRANCE", "Macron urges firms to keep hiring young", "4 Dec", "FRANCE"),
 ("USA", "Trump loses bid to sell seized oil tanker", "4 Dec", "USA"),
 ("TECH", "Huang to face House panel on Dec 10", "4 Dec", "USA"),
]

NUMBERS = [("65", "years since last execution"), ("13", "killed at Fort Hood, 2009"),
           ("<$50K", "Bitcoin's slide"), ("23", "migrants dead off Tunisia"),
           ("-6,000", "US payrolls, November"), ("41°C", "Sydney heat peak")]

N_REGIONS = len({s[11] for s in SCENES} | {a[3] for a in ALSO})

# ---------------- helpers ----------------
def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_lines(text, f_path, start, min_size, max_w, max_lines):
    size = start
    while size > min_size:
        f = font(f_path, size)
        if len(wrap(text, f, max_w)) <= max_lines:
            return f, wrap(text, f, max_w)
        size -= 1
    f = font(f_path, min_size)
    return f, wrap(text, f, max_w)[:max_lines]

def chip(d_, x, y, label):
    bg, fg = CHIP[label]
    f = font(F_BOLD, 10)
    tw = d_.textlength(label, font=f)
    d_.rounded_rectangle([x, y, x + tw + 10, y + 15], radius=3, fill=bg)
    d_.text((x + 5, y + 2), label, font=f, fill=fg)
    return tw + 10

OVERFLOWS = []

def check_dek(n, head, dek, f, max_w, kind):
    lines = wrap(dek, f, max_w)
    if len(lines) > 2:
        OVERFLOWS.append("#%d %s (%s): %d lines: %r" % (n, head, kind, len(lines), dek))

# ---------------- header ----------------
d.rectangle([0, 0, W, 106], fill=NAVY)
d.text((14, 10), "THE WORLD IN ONE DAY", font=font(F_BLACK, 15), fill=GOLD)
d.text((14, 30), "Saturday 5 December 2026", font=font(F_SERIF_BLACK, 44), fill=(255, 255, 255))
d.text((14, 84), "30 STORIES  \u00b7  %d REGIONS  \u00b7  SOURCES ON EVERY SCENE" % N_REGIONS,
       font=font(F_BOLD, 12), fill=(148, 163, 184))
d.text((W - 118, 8), "30", font=font(F_BLACK, 62), fill=(56, 189, 248))
d.text((W - 118, 74), "STORIES", font=font(F_BOLD, 13), fill=(148, 163, 184))

# ---------------- sub-headline strip ----------------
d.rectangle([0, 106, W, 128], fill=(255, 255, 255))
d.text((14, 111), "Firing squad at Fort Hood  \u00b7  Bitcoin under $50,000  \u00b7  Hostages at Pakistan mine  \u00b7  Chess Game 9 drawn",
       font=font(F_BOLD, 14), fill=INK)
d.line([(0, 128), (W, 128)], fill=LINE, width=1)

# ---------------- numbers strip ----------------
d.rectangle([0, 128, W, 164], fill=(241, 245, 249))
cell_w = (W - 28) / 6
for i, (num, lab) in enumerate(NUMBERS):
    cx0 = 14 + i * cell_w
    if i > 0:
        d.line([(cx0, 132), (cx0, 160)], fill=(203, 213, 225), width=1)
    f_num = font(F_BLACK, 20)
    tw = d.textlength(num, font=f_num)
    d.text((cx0 + (cell_w - tw) / 2, 131), num, font=f_num, fill=RED)
    f_lab = font(F_REG, 10)
    tw = d.textlength(lab, font=f_lab)
    d.text((cx0 + (cell_w - tw) / 2, 152), lab, font=f_lab, fill=MUTED)

# ---------------- hero row (3) ----------------
HERO_Y, HERO_H = 170, 226
HERO_W = 322
hero_gap = 12
for i, sc in enumerate(SCENES[:3]):
    n, cat, head, dek, src, chip_lbl, badge, date, lon, lat, ill, region = sc
    x0 = 12 + i * (HERO_W + hero_gap)
    d.rounded_rectangle([x0, HERO_Y, x0 + HERO_W, HERO_Y + HERO_H], radius=6,
                        fill=CARD, outline=LINE, width=1)
    ill(d, x0 + 1, HERO_Y + 1, HERO_W - 2, 100)
    bf = font(F_BLACK, 13)
    btw = d.textlength(badge, font=bf)
    d.rounded_rectangle([x0 + 8, HERO_Y + 8, x0 + 8 + btw + 14, HERO_Y + 30], radius=3, fill=RED)
    d.text((x0 + 15, HERO_Y + 11), badge, font=bf, fill=(255, 255, 255))
    d.text((x0 + 10, HERO_Y + 108), cat, font=font(F_BOLD, 12), fill=CAT_COLOR[cat])
    hf, hlines = fit_lines(head, F_BOLD, 21, 17, HERO_W - 20, 2)
    yy = HERO_Y + 126
    for ln in hlines:
        d.text((x0 + 10, yy), ln, font=hf, fill=INK)
        yy += hf.size + 2
    df = font(F_REG, 13)
    check_dek(n, head, dek, df, HERO_W - 20, "hero")
    dlines = wrap(dek, df, HERO_W - 20)[:2]
    yy = HERO_Y + 126 + 2 * (hf.size + 2) + 2
    for ln in dlines:
        d.text((x0 + 10, yy), ln, font=df, fill=MUTED)
        yy += 16
    sy = HERO_Y + HERO_H - 20
    d.text((x0 + 10, sy), "Source: " + src + " \u00b7 " + date, font=font(F_REG, 11), fill=MUTED)
    chip(d, x0 + HERO_W - 78, sy - 1, chip_lbl)

# ---------------- small rows (10) ----------------
SM_Y0, SM_H = 404, 184
SM_W = 192
sm_gap = 11
for i, sc in enumerate(SCENES[3:]):
    n, cat, head, dek, src, chip_lbl, badge, date, lon, lat, ill, region = sc
    row, col = divmod(i, 5)
    x0 = 12 + col * (SM_W + sm_gap)
    y0 = SM_Y0 + row * (SM_H + 8)
    d.rounded_rectangle([x0, y0, x0 + SM_W, y0 + SM_H], radius=6,
                        fill=CARD, outline=LINE, width=1)
    ill(d, x0 + 1, y0 + 1, SM_W - 2, 62)
    bf = font(F_BLACK, 10)
    btw = d.textlength(badge, font=bf)
    d.rounded_rectangle([x0 + 6, y0 + 6, x0 + 6 + btw + 10, y0 + 22], radius=3, fill=RED)
    d.text((x0 + 11, y0 + 8), badge, font=bf, fill=(255, 255, 255))
    d.text((x0 + 8, y0 + 68), cat, font=font(F_BOLD, 10), fill=CAT_COLOR[cat])
    hf, hlines = fit_lines(head, F_BOLD, 15, 12, SM_W - 16, 2)
    yy = y0 + 82
    for ln in hlines:
        d.text((x0 + 8, yy), ln, font=hf, fill=INK)
        yy += hf.size + 1
    df = font(F_REG, 11)
    check_dek(n, head, dek, df, SM_W - 16, "small")
    dlines = wrap(dek, df, SM_W - 16)[:2]
    yy = y0 + 82 + 2 * (hf.size + 1) + 1
    for ln in dlines:
        d.text((x0 + 8, yy), ln, font=df, fill=MUTED)
        yy += 13
    sy = y0 + SM_H - 17
    d.text((x0 + 8, sy), src + " \u00b7 " + date, font=font(F_REG, 10), fill=MUTED)
    chip(d, x0 + SM_W - 66, sy - 1, chip_lbl)

# ---------------- bottom: map + ALSO ON ----------------
BOT_Y = 780
d.text((14, BOT_Y + 2), "WHERE IT HAPPENED", font=font(F_BLACK, 13), fill=INK)
d.text((14, BOT_Y + 20), "Pins = scene numbers; #2 Bitcoin is a market (no pin)",
       font=font(F_REG, 10), fill=MUTED)
map_x0, map_y0, map_w, map_h = 14, BOT_Y + 36, 304, 118
d.rectangle([map_x0 - 2, map_y0 - 2, map_x0 + map_w + 2, map_y0 + map_h + 2],
            fill=(232, 238, 244))
from worldmap import LAND, COLS, ROWS
_cw, _ch = map_w / COLS, map_h / ROWS
for _r in range(ROWS):
    for (_a, _b) in LAND.get(_r, []):
        for _c in range(_a, _b + 1):
            _x = map_x0 + _c * _cw
            _y = map_y0 + _r * _ch
            d.rectangle([_x + 0.5, _y + 0.5, _x + _cw - 0.5, _y + _ch - 0.5],
                        fill=(148, 163, 184))
from collections import defaultdict
pts = []
for sc in SCENES:
    n, cat, head, dek, src, chip_lbl, badge, date, lon, lat, ill, region = sc
    if lon is None:
        continue
    x, y = lonlat_to_xy(lon, lat, map_x0, map_y0, map_w, map_h)
    pts.append([x, y, n, cat])
groups = defaultdict(list)
for p in pts:
    groups[(round(p[0]), round(p[1]))].append(p)
for g in groups.values():
    if len(g) > 1:
        ax, ay = g[0][0], g[0][1]
        R = 13
        for k, p in enumerate(g):
            ang = -math.pi / 2 + 2 * math.pi * k / len(g)
            p[0] = ax + R * math.cos(ang)
            p[1] = ay + R * math.sin(ang)
for _ in range(40):
    moved = False
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx = pts[j][0] - pts[i][0]; dy = pts[j][1] - pts[i][1]
            dist = math.hypot(dx, dy)
            if dist < 13 and dist > 0.01:
                push = (13 - dist) / 2
                ux, uy = dx / dist, dy / dist
                pts[i][0] -= ux * push; pts[i][1] -= uy * push
                pts[j][0] += ux * push; pts[j][1] += uy * push
                moved = True
    if not moved:
        break
for (x, y, n, cat) in pts:
    x = max(map_x0 + 8, min(map_x0 + map_w - 8, x))
    y = max(map_y0 + 8, min(map_y0 + map_h - 8, y))
    color = CAT_COLOR[cat]
    r = 7
    d.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255), width=1)
    t = str(n)
    tw = d.textlength(t, font=font(F_BOLD, 8))
    d.text((x - tw / 2, y - 5), t, font=font(F_BOLD, 8), fill=(255, 255, 255))

# ALSO ON (right)
AX = 336
d.text((AX, BOT_Y + 2), "ALSO ON 4\u20135 DECEMBER", font=font(F_BLACK, 13), fill=INK)
col_x = [AX, AX + 344]
col_w = 332
for idx, (region, head, date, rtag) in enumerate(ALSO):
    col = 0 if idx < 9 else 1
    row = idx if idx < 9 else idx - 9
    y = BOT_Y + 24 + row * 15
    cx = col_x[col]
    rf = font(F_BOLD, 11)
    d.text((cx, y), region, font=rf, fill=CAT_COLOR.get(region, INK))
    rx = cx + d.textlength(region, font=rf) + 5
    hf = font(F_REG, 11)
    txt = head
    while d.textlength(txt, font=hf) > col_w - (rx - cx) - 34 and len(txt) > 10:
        txt = txt[:-4].rstrip() + "\u2026"
    d.text((rx, y), txt, font=hf, fill=INK)
    d.text((cx + col_w - 30, y), date, font=font(F_REG, 10), fill=MUTED)

# ---------------- DATE CHECK strip ----------------
DC_Y = 946
d.rectangle([0, DC_Y, W, DC_Y + 32], fill=PINK_BG)
d.text((14, DC_Y + 8), "NOT 5 DECEMBER \u2014 LEFT OUT:  Clipper flyby 3 Dec  \u00b7  Huang hearing 3 Dec  \u00b7  Epstein bill 3 Dec  \u00b7  November 2\u00b0C 3 Dec  \u00b7  Kim in Beijing 1 Dec",
       font=font(F_BOLD, 12), fill=PINK_TXT)

# ---------------- footer ----------------
d.rectangle([0, DC_Y + 32, W, H], fill=NAVY)
d.text((14, DC_Y + 40),
       "Every story above happened or was first reported on 4\u20135 December 2026 (any time zone). Scenes are drawn, not photographs.",
       font=font(F_REG, 12), fill=(226, 232, 240))
d.text((14, DC_Y + 40 + 18),
       "HOW SURE:  CONFIRMED 2+ outlets  \u00b7  REPORTED 1 outlet  \u00b7  OFFICIAL data  \u00b7  CLAIM unverified  \u00b7  TODAY scheduled  \u00b7  Sources named on every scene.",
       font=font(F_BOLD, 11), fill=(148, 163, 184))

img.save(OUT)
print("saved", OUT, img.size)
print("stories:", len(SCENES) + len(ALSO), "| scenes:", len(SCENES), "| also-on:", len(ALSO))
print("regions:", N_REGIONS)
print("5 Dec scenes:", sum(1 for s in SCENES if s[7] == "5 Dec"),
      "(heroes 3 + chess)")
print("4 Dec scenes:", sum(1 for s in SCENES if s[7] == "4 Dec"))
if OVERFLOWS:
    print("DEK OVERFLOW WARNINGS (%d):" % len(OVERFLOWS))
    for o in OVERFLOWS:
        print("  OVERFLOW:", o)
else:
    print("dek overflow check: OK (0 overflows, all deks fit 2 lines)")
import os
print("bytes:", os.path.getsize(OUT))
small = img.resize((300, 300), Image.LANCZOS)
small.save(OUT300)
print("saved 300px:", OUT300)
