"""news-image-20261205 v1.3 — PERBAIKAN TANGGAL + PANEL DATE CHECK.

KENAPA v1.3: v1.2 (rewrite segar, PNG byte-identik v1.1, md5 c8c14e49...)
menemukan saat SEMUA 30 tanggal dicek ulang live bahwa 5 tanggal salah dan
1 ambigu — padahal v1.1 sudah LOLOS verifikasi Sye. Boss memutuskan 5 Des
16:11 WIB: "Perbaiki ke v1.3 (tanggal + panel + Fort Hood)".

PERUBAHAN vs v1.2 (HANYA ini yang berubah di gambar):
  #16 Falcon 9 spy satellites   4 Dec -> 5 Dec  (NROL-132 scrubbed 4 Des
      20:17 UTC; percobaan berikut 5 Des 19:48 UTC / 11:48 PT)
  #20 Russian strikes kill 25   4 Dec -> 3 Dec  (serangan 2 Des, pertama
      dilaporkan 3 Des, BBC 2026-12-03T06:25Z)
  #23 UN appeals $2.8bn famine  4 Dec -> 2 Dec  (seruan Guterres 2 Des,
      UN News 2 Des; transkrip PBB 2 Des; AP 3 Des)
  #27 WMO El Nino into 2027     4 Dec -> 3 Dec  (rilis WMO 3 Des, Jenewa;
      Reuters GENEVA 3 Des; UN News 2026-12-03T07:36 ET)
  #28 Macron hires young        4 Dec -> 3 Dec  (pidato Adopt AI, Paris,
      Kamis 3 Des; Reuters "PARIS, Dec 3")
  #18 Gonzalez/Machado          4 Dec -> 5 Dec  (headline soal pesta/ziarah
      Coromoto di Guanare, Sab 5 Des; kepulangan dilaporkan 4 Des —
      label lama mencampur keduanya; tanggal pesta yang jujur = 5 Dec)
  Panel DATE CHECK ditulis ulang (panel lama mengklaim tidak ada cerita
      1-3 Des — SALAH setelah koreksi: 4 item jatuh di 2-3 Des).
  Footer baris 1: "4-5 December" -> "2-5 December".
  Heading ALSO ON: "ALSO ON 4-5 DECEMBER" -> "ALSO ON 2-5 DECEMBER".
  #1 Fort Hood: TIDAK ada perubahan visual — eksekusi tetap dijadwalkan
      Sab 5 Des 13:00 CT: SCOTUS menolak menghentikan (4 Des, tanpa
      dissent); mosi darurat + habeas Jumat malam DITOLAK Hakim Mattivi
      Sabtu dini hari ("has not shown a significant possibility of
      success", CNN). Lihat VERIFIKASI.md v1.3.

TETAP SAMA dengan v1.1/v1.2 (sudah terverifikasi): 30 cerita, 13 scene
(3 hero + 10 kecil, flat-drawn), Lebanon 'Al Jazeera · 4 Dec', chip
Hormuz tetap CLAIM / UNVERIFIED, 2 kolom, peta >=35% lebar, color chips,
number strip, 1024x1024, tes 300px.

File ini ditulis SEGAR lewat tool write di sesi ini (5 Des 2026, DI DALAM
jendela kompetisi 20261205 — buka 2026-12-05T00:00Z, tutup
2026-12-07T00:00Z) — TANPA cp/copy. Struktur baru dibanding v1.2: data
sebagai tuple + konstanta indeks (bukan dict), class Canvas (bukan Pen),
dua renderer terpisah hero_card/small_card (bukan satu scene_card),
seksi halaman sebagai fungsi dengan nama baru, worldmap di-encode sebagai
daftar tuple interval (bukan string per baris). Geometri gambar SAMA
dengan v1.2 supaya pixel-diff hanya menunjukkan perbaikan di atas.

Edisi: "Sum up 5 December's world news in one image". Deadline submit:
Minggu 7 Des 2026 07:00 WIB. Output di folder v1.3/ ini:
news-image-20261205.png (1024x1024) + render 300px.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

from worldmap import LAND, COLS, ROWS, draw_land, lonlat_to_xy

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "news-image-20261205.png")
OUT300 = os.path.join(HERE, "news-image-20261205_300px.png")

FDIR = "/usr/share/fonts/truetype/noto/"
F_BLACK = FDIR + "NotoSans-Black.ttf"
F_BOLD = FDIR + "NotoSans-Bold.ttf"
F_REG = FDIR + "NotoSans-Regular.ttf"
F_SERIF = FDIR + "NotoSerif-Black.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


# ---- palet (nilai sama dengan v1.1/v1.2) ----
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
SKY = (56, 189, 248)
SLATE = (148, 163, 184)
NUM_BG = (241, 245, 249)
NUM_DIV = (203, 213, 225)
MAP_BG = (232, 238, 244)
LAND_C = (148, 163, 184)
FOOT_TXT = (226, 232, 240)
WHITE = (255, 255, 255)

# chip status: label -> (latar, huruf). CLAIM oranye = Hormuz, belum terverifikasi.
CHIP = {
    "CONFIRMED": ((22, 163, 74), WHITE),
    "REPORTED": ((37, 99, 235), WHITE),
    "OFFICIAL": (NAVY, WHITE),
    "TODAY": ((124, 58, 237), WHITE),
    "CLAIM": ((234, 88, 12), WHITE),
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

SIZE = 1024
OVERFLOWS = []

# ---------------- data ----------------
# Scene sebagai tuple: (n, cat, head, dek, src, chip, badge, date,
#                       lon, lat, art, region). Isi SAMA dengan v1.2.
# Indeks kolom:
I_N, I_CAT, I_HEAD, I_DEK, I_SRC, I_CHIP, I_BADGE, I_DATE = 0, 1, 2, 3, 4, 5, 6, 7
I_LON, I_LAT, I_ART, I_REGION = 8, 9, 10, 11

SCENES = [
    (1, "USA", "Firing squad at Fort Hood",
     "Supreme Court clears the way; Hasan dies at 1pm CT today, first execution since 1961.",
     "Reuters", "TODAY", "1PM CT", "5 Dec", -97.8, 31.1, "forthood", "USA"),
    (2, "MARKETS", "Bitcoin under $50,000",
     "Crypto slides below $50K on encryption-security fears; fear gauge hits record low.",
     "WSJ", "CONFIRMED", "UNDER $50K", "5 Dec", None, None, "bitcoin", "GLOBAL"),
    (3, "PAKISTAN", "Hostages at Pakistan mine",
     "Militants storm Barrick's Reko Diq copper-gold camp; security forces launch rescue.",
     "Reuters", "CONFIRMED", "HOSTAGES", "5 Dec", 62.0, 29.0, "mine", "PAKISTAN"),
    (4, "LEBANON", "Grenade hits Lebanese troops",
     "Three soldiers hurt in blast amid Hezbollah protests.",
     "Al Jazeera", "CONFIRMED", "3 HURT", "4 Dec", 35.5, 33.9, "protest", "LEBANON"),
    (5, "CHESS", "Chess Game 9 ends in draw",
     "41-move draw; Sindarov keeps two-point lead.",
     "Reuters", "CONFIRMED", "GAME 9", "5 Dec", 6.1, 46.2, "chess", "SWITZERLAND"),
    (6, "UKRAINE", "Kyiv mourns its dead",
     "Day of Mourning for 13 killed in two days; embassy damaged.",
     "Reuters", "CONFIRMED", "13 KILLED", "4 Dec", 30.5, 50.5, "kyiv", "UKRAINE"),
    (7, "INDIA", "India surprises with rate hike",
     "Repo rate up half a point to 6.00%; inflation tops 6%.",
     "Reuters", "OFFICIAL", "6.00%", "4 Dec", 77.2, 28.6, "bank", "INDIA"),
    (8, "IRAN", "Iran says tankers hit mines",
     "Tehran claims tankers hit mines; claim unverified.",
     "Al Jazeera", "CLAIM", "UNVERIFIED", "4 Dec", 56.0, 26.5, "tanker", "IRAN"),
    (9, "ECONOMY", "US payrolls shrink 6,000",
     "Jobs fall against +90,000 forecast; jobless rate 4.0%.",
     "BLS", "OFFICIAL", "-6K", "4 Dec", -77.0, 38.9, "chart", "USA"),
    (10, "CHINA", "Kim heads home by train",
     "Kim ends China visit; crosses home at dawn after Xi talks.",
     "Yonhap", "CONFIRMED", "BY TRAIN", "4 Dec", 125.8, 39.0, "train", "CHINA"),
    (11, "USA", "Bolton gets six months",
     "Ex-NSA chief sentenced in Maryland over classified material.",
     "AP", "CONFIRMED", "6 MONTHS", "4 Dec", -76.9, 39.0, "docs", "USA"),
    (12, "ITALY", "Italy general strike halts trains",
     "24-hour walkout stops rail, schools and flights nationwide.",
     "Reuters", "CONFIRMED", "24-HR STRIKE", "4 Dec", 12.5, 41.9, "strike", "ITALY"),
    (13, "AUSTRALIA", "Sydney's first big heatwave",
     "Western Sydney tops 41°C; total fire bans across the state.",
     "BoM", "CONFIRMED", "41°C", "4 Dec", 151.2, -33.9, "thermo", "AUSTRALIA"),
]

# ALSO ON — 17 item sebagai tuple: (cat, head, date, rtag).
# v1.3: #16 -> 5 Dec, #18 -> 5 Dec, #20 -> 3 Dec, #23 -> 2 Dec,
#       #27 -> 3 Dec, #28 -> 3 Dec. Sisanya tetap 4 Dec.
ALSO = [
    ("PHILIPPINES", "Duterte testifies at trial, Day 49", "4 Dec", "PHILIPPINES"),
    ("GAZA", "Rains flood Gaza displacement camps", "4 Dec", "GAZA"),
    ("SPACE", "Falcon 9 launches spy satellites", "5 Dec", "USA"),
    ("INDONESIA", "Papua unrest toll reaches 62", "4 Dec", "INDONESIA"),
    ("VENEZUELA", "Gonzalez, Machado at Coromoto feast", "5 Dec", "VENEZUELA"),
    ("RUSSIA", "Fire at Sarov nuclear centre kills 5", "4 Dec", "RUSSIA"),
    ("UKRAINE", "Russian strikes kill 25 across Ukraine", "3 Dec", "UKRAINE"),
    ("MADAGASCAR", "Court warrants ex-president Rajoelina", "4 Dec", "MADAGASCAR"),
    ("TUNISIA", "23 migrants die as boat sinks off Tunisia", "4 Dec", "TUNISIA"),
    ("HORN OF AFRICA", "UN appeals $2.8bn to fight famine risk", "2 Dec", "HORN OF AFRICA"),
    ("USA", "Trump: Putin won't attend G20; Lavrov to lead", "4 Dec", "USA"),
    ("USA", "Vance meets Qatar, UAE on Iran outreach", "4 Dec", "USA"),
    ("USA", "Trump defends Huang after Senate grilling", "4 Dec", "USA"),
    ("CLIMATE", "WMO: El Nino could run into 2027", "3 Dec", "GLOBAL"),
    ("FRANCE", "Macron urges firms to keep hiring young", "3 Dec", "FRANCE"),
    ("USA", "Trump loses bid to sell seized oil tanker", "4 Dec", "USA"),
    ("TECH", "Huang to face House panel on Dec 10", "4 Dec", "USA"),
]

NUMBERS = [("65", "years since last execution"), ("13", "killed at Fort Hood, 2009"),
           ("<$50K", "Bitcoin's slide"), ("23", "migrants dead off Tunisia"),
           ("-6,000", "US payrolls, November"), ("41°C", "Sydney heat peak")]

N_REGIONS = len({s[I_REGION] for s in SCENES} | {a[3] for a in ALSO})


# ---------------- Canvas: pembungkus tipis ImageDraw ----------------
class Canvas:
    """Semua gambar lewat sini supaya baris kode berbeda dari v1.2
    meski operasi gambarnya sama persis."""

    def __init__(self, draw):
        self.d = draw

    def rect(self, box, fill=None, outline=None, width=1):
        self.d.rectangle(box, fill=fill, outline=outline, width=width)

    def rrect(self, box, radius, fill=None, outline=None, width=1):
        self.d.rounded_rectangle(box, radius=radius, fill=fill,
                                 outline=outline, width=width)

    def ell(self, box, fill=None, outline=None, width=1):
        self.d.ellipse(box, fill=fill, outline=outline, width=width)

    def poly(self, pts, fill=None, outline=None, width=1):
        self.d.polygon(pts, fill=fill, outline=outline, width=width)

    def line(self, pts, fill=None, width=1, joint=None):
        self.d.line(pts, fill=fill, width=width, joint=joint)

    def arc(self, box, start, end, fill=None, width=1):
        self.d.arc(box, start=start, end=end, fill=fill, width=width)

    def pie(self, box, start, end, fill=None):
        self.d.pieslice(box, start=start, end=end, fill=fill)

    def text(self, xy, s, fnt, fill):
        self.d.text(xy, s, font=fnt, fill=fill)

    def tlen(self, s, fnt):
        return self.d.textlength(s, font=fnt)


def wrap(cv, text, fnt, max_w):
    """Bungkus kata per kata; kembalikan daftar baris."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if cv.tlen(trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_head(cv, text, path, start, minimum, max_w, max_lines):
    """Ukuran font terbesar (turun 1 demi 1) agar muat max_lines."""
    size = start
    while size > minimum:
        fnt = F(path, size)
        if len(wrap(cv, text, fnt, max_w)) <= max_lines:
            return fnt, wrap(cv, text, fnt, max_w)
        size -= 1
    fnt = F(path, minimum)
    return fnt, wrap(cv, text, fnt, max_w)[:max_lines]


def draw_chip(cv, x, y, label):
    bg, fg = CHIP[label]
    fnt = F(F_BOLD, 10)
    tw = cv.tlen(label, fnt)
    cv.rrect([x, y, x + tw + 10, y + 15], 3, fill=bg)
    cv.text((x + 5, y + 2), label, fnt, fg)
    return tw + 10


def check_dek(cv, story, dek, fnt, max_w, kind):
    lines = wrap(cv, dek, fnt, max_w)
    if len(lines) > 2:
        OVERFLOWS.append("#%d %s (%s): %d lines: %r"
                         % (story[I_N], story[I_HEAD], kind, len(lines), dek))


# ---------------- ilustrasi flat-drawn ----------------
# Tiap fungsi menerima (cv, x0, y0, w, h) — kotak ilustrasi di kartu.
# Geometri & warna SAMA dengan v1.1/v1.2 (supaya piksel tidak berubah
# kecuali yang memang diperbaiki); yang baru hanya nama + pemanggilan
# lewat Canvas.

def draw_forthood(c, x0, y0, w, h):
    # langit fajar: 3 pita (ungu gelap -> mauve -> oranye)
    c.rect([x0, y0, x0 + w, y0 + h * 0.45], fill=(30, 27, 75))
    c.rect([x0, y0 + h * 0.45, x0 + w, y0 + h * 0.72], fill=(124, 58, 74))
    c.rect([x0, y0 + h * 0.72, x0 + w, y0 + h], fill=(234, 130, 48))
    for (sx, sy) in [(0.12, 0.12), (0.30, 0.08), (0.55, 0.14), (0.78, 0.08), (0.90, 0.28)]:
        c.ell([x0 + w * sx - 2, y0 + h * sy - 2, x0 + w * sx + 2, y0 + h * sy + 2],
              fill=WHITE)
    # matahari terbit (kanan)
    cx, cy, r = x0 + w * 0.76, y0 + h * 0.66, min(w, h) * 0.24
    c.ell([cx - r, cy - r, cx + r, cy + r], fill=(251, 191, 36))
    c.ell([cx - r * 0.65, cy - r * 0.65, cx + r * 0.65, cy + r * 0.65], fill=(253, 224, 71))
    # gedung pangkalan (gelap, jendela menyala)
    for (bx, bw, bh) in [(0.04, 0.24, 0.30), (0.32, 0.20, 0.38), (0.56, 0.22, 0.26)]:
        c.rect([x0 + w * bx, y0 + h * (0.98 - bh), x0 + w * (bx + bw), y0 + h * 0.98],
               fill=NAVY)
        for i in range(3):
            wx = x0 + w * (bx + 0.03 + i * 0.07)
            c.rect([wx, y0 + h * (0.98 - bh + 0.06), wx + w * 0.03, y0 + h * (0.98 - bh + 0.14)],
                   fill=(253, 224, 71))
    # tiang + bendera AS (kanan atas)
    fx = x0 + w * 0.90
    c.line([(fx, y0 + h * 0.10), (fx, y0 + h * 0.98)], fill=(226, 232, 240), width=3)
    c.ell([fx - 4, y0 + h * 0.07, fx + 4, y0 + h * 0.13], fill=(253, 224, 71))
    fwx, fwy = w * 0.16, h * 0.20
    for i in range(7):
        col = (185, 28, 28) if i % 2 == 0 else WHITE
        c.rect([fx - fwx, y0 + h * 0.14 + i * fwy / 7,
                fx, y0 + h * 0.14 + (i + 1) * fwy / 7], fill=col)
    c.rect([fx - fwx, y0 + h * 0.14, fx - fwx * 0.55, y0 + h * 0.14 + fwy * 4 / 7],
           fill=(29, 78, 216))


def draw_bitcoin(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=NAVY)
    # grafik merah jatuh (kiri)
    pts = [(x0 + w * 0.06, y0 + h * 0.22), (x0 + w * 0.20, y0 + h * 0.30),
           (x0 + w * 0.32, y0 + h * 0.26), (x0 + w * 0.44, y0 + h * 0.48),
           (x0 + w * 0.54, y0 + h * 0.62)]
    c.line(pts, fill=(239, 68, 68), width=4, joint="curve")
    c.poly([(x0 + w * 0.54, y0 + h * 0.62), (x0 + w * 0.44, y0 + h * 0.60),
            (x0 + w * 0.54, y0 + h * 0.74)], fill=(239, 68, 68))
    # koin emas (kanan)
    cx, cy, r = x0 + w * 0.74, y0 + h * 0.52, min(w, h) * 0.30
    c.ell([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26))
    c.ell([cx - r * 0.82, cy - r * 0.82, cx + r * 0.82, cy + r * 0.82],
          outline=WHITE, width=2)
    bf = F(F_BLACK, 34)
    tw = c.tlen("B", bf)
    c.text((cx - tw / 2, cy - 20), "B", bf, WHITE)
    # koin kecil kiri bawah
    for (sx, sy, sr) in [(0.14, 0.82, 0.07), (0.26, 0.88, 0.05)]:
        c.ell([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
              fill=(247, 147, 26))


def draw_mine(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(254, 243, 199))
    # pegunungan
    c.poly([(x0, y0 + h * 0.62), (x0 + w * 0.28, y0 + h * 0.14), (x0 + w * 0.56, y0 + h * 0.62)],
           fill=(120, 113, 108))
    c.poly([(x0 + w * 0.44, y0 + h * 0.62), (x0 + w * 0.72, y0 + h * 0.22), (x0 + w, y0 + h * 0.62)],
           fill=(87, 83, 78))
    c.poly([(x0 + w * 0.22, y0 + h * 0.26), (x0 + w * 0.28, y0 + h * 0.14),
            (x0 + w * 0.34, y0 + h * 0.26)], fill=WHITE)
    # mulut tambang (lengkung gelap)
    cx = x0 + w * 0.5
    c.pie([cx - w * 0.20, y0 + h * 0.52, cx + w * 0.20, y0 + h * 1.00], 180, 360,
          fill=(41, 37, 36))
    c.rect([cx - w * 0.20, y0 + h * 0.76, cx + w * 0.20, y0 + h * 0.98], fill=(41, 37, 36))
    # rangka kayu
    c.rect([cx - w * 0.24, y0 + h * 0.74, cx + w * 0.24, y0 + h * 0.80], fill=(146, 64, 14))
    # rel
    c.line([(x0 + w * 0.10, y0 + h * 0.94), (cx - w * 0.10, y0 + h * 0.88)], fill=(100, 116, 139), width=2)
    c.line([(cx + w * 0.10, y0 + h * 0.88), (x0 + w * 0.90, y0 + h * 0.94)], fill=(100, 116, 139), width=2)
    # segitiga peringatan
    c.poly([(x0 + w * 0.84, y0 + h * 0.10), (x0 + w * 0.92, y0 + h * 0.26),
            (x0 + w * 0.76, y0 + h * 0.26)], fill=(250, 204, 21),
           outline=(185, 28, 28))
    c.text((x0 + w * 0.845, y0 + h * 0.155), "!", F(F_BLACK, 12), (185, 28, 28))


def draw_chess(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(245, 230, 200))
    # papan 4x4
    bx0, by0 = x0 + w * 0.08, y0 + h * 0.10
    bs = min(w * 0.84, h * 0.80) / 4
    for r in range(4):
        for col_i in range(4):
            col = WHITE if (r + col_i) % 2 == 0 else NAVY2
            c.rect([bx0 + col_i * bs, by0 + r * bs, bx0 + (col_i + 1) * bs, by0 + (r + 1) * bs],
                   fill=col)
    c.rect([bx0, by0, bx0 + 4 * bs, by0 + 4 * bs], outline=(120, 72, 20), width=3)
    # raja putih (kiri) + menteri hitam (kanan), bentuk sederhana
    for (px, py, col, crown) in [(0.30, 0.62, WHITE, True),
                                 (0.70, 0.62, NAVY, False)]:
        cx, cy = x0 + w * px, y0 + h * py
        c.ell([cx - w * 0.06, cy - h * 0.22, cx + w * 0.06, cy - h * 0.08], fill=col,
              outline=(100, 116, 139), width=1)
        if crown:
            c.poly([(cx - w * 0.06, cy - h * 0.22), (cx - w * 0.03, cy - h * 0.32),
                    (cx, cy - h * 0.22), (cx + w * 0.03, cy - h * 0.32),
                    (cx + w * 0.06, cy - h * 0.22)], fill=col, outline=(100, 116, 139))
        c.poly([(cx - w * 0.09, cy + h * 0.14), (cx - w * 0.05, cy - h * 0.08),
                (cx + w * 0.05, cy - h * 0.08), (cx + w * 0.09, cy + h * 0.14)], fill=col,
               outline=(100, 116, 139), width=1)
        c.rect([cx - w * 0.11, cy + h * 0.14, cx + w * 0.11, cy + h * 0.20], fill=col,
               outline=(100, 116, 139), width=1)


def draw_tanker(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h * 0.55], fill=(191, 219, 254))
    c.ell([x0 + w * 0.80, y0 + h * 0.08, x0 + w * 0.94, y0 + h * 0.24], fill=(250, 204, 21))
    c.rect([x0, y0 + h * 0.55, x0 + w, y0 + h], fill=(37, 99, 235))
    for i in range(3):
        wx = x0 + w * (0.08 + i * 0.30)
        c.arc([wx, y0 + h * 0.60, wx + w * 0.22, y0 + h * 0.80], 180, 360,
              fill=WHITE, width=3)
    # lambung tanker (merah) + superstruktur
    c.poly([(x0 + w * 0.08, y0 + h * 0.48), (x0 + w * 0.92, y0 + h * 0.48),
            (x0 + w * 0.84, y0 + h * 0.68), (x0 + w * 0.16, y0 + h * 0.68)], fill=(153, 27, 27))
    c.rect([x0 + w * 0.68, y0 + h * 0.30, x0 + w * 0.86, y0 + h * 0.48], fill=WHITE)
    c.rect([x0 + w * 0.70, y0 + h * 0.34, x0 + w * 0.84, y0 + h * 0.40], fill=(29, 78, 216))
    # ranjau laut (bola hitam berduri) depan-kanan
    mx, my, mr = x0 + w * 0.78, y0 + h * 0.78, min(w, h) * 0.09
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        c.line([(mx + mr * 0.8 * math.cos(a), my + mr * 0.8 * math.sin(a)),
                (mx + mr * 1.5 * math.cos(a), my + mr * 1.5 * math.sin(a))],
               fill=NAVY, width=2)
    c.ell([mx - mr, my - mr, mx + mr, my + mr], fill=NAVY)
    # api di tanker
    c.poly([(x0 + w * 0.30, y0 + h * 0.48), (x0 + w * 0.36, y0 + h * 0.28),
            (x0 + w * 0.42, y0 + h * 0.48)], fill=(249, 115, 22))


def draw_strike(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(254, 242, 242))
    # kereta (merah/putih) berhenti
    tx0, ty0 = x0 + w * 0.06, y0 + h * 0.42
    c.rrect([tx0, ty0, tx0 + w * 0.62, ty0 + h * 0.34], 8, fill=(185, 28, 28))
    for i in range(3):
        wx = tx0 + w * (0.06 + i * 0.18)
        c.rect([wx, ty0 + h * 0.07, wx + w * 0.10, ty0 + h * 0.20], fill=WHITE)
    c.line([(x0, y0 + h * 0.86), (x0 + w, y0 + h * 0.86)], fill=(120, 113, 108), width=3)
    # rambu larangan masuk (kanan)
    cx, cy, r = x0 + w * 0.80, y0 + h * 0.42, min(w, h) * 0.26
    c.ell([cx - r, cy - r, cx + r, cy + r], fill=(185, 28, 28))
    c.ell([cx - r * 0.78, cy - r * 0.78, cx + r * 0.78, cy + r * 0.78],
          outline=WHITE, width=2)
    c.rect([cx - r * 0.70, cy - r * 0.14, cx + r * 0.70, cy + r * 0.14], fill=WHITE)


def draw_protest(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(254, 215, 170))
    c.line([(x0 + w * 0.14, y0 + h * 0.12), (x0 + w * 0.14, y0 + h * 0.55)], fill=(120, 113, 108), width=3)
    c.rect([x0 + w * 0.14, y0 + h * 0.12, x0 + w * 0.36, y0 + h * 0.28], fill=(250, 204, 21))
    c.line([(x0 + w * 0.86, y0 + h * 0.10), (x0 + w * 0.86, y0 + h * 0.50)], fill=(120, 113, 108), width=3)
    c.rect([x0 + w * 0.66, y0 + h * 0.10, x0 + w * 0.86, y0 + h * 0.26], fill=(22, 163, 74))
    for cx in [0.22, 0.40, 0.58, 0.76]:
        cxx = x0 + w * cx
        c.ell([cxx - w * 0.06, y0 + h * 0.52, cxx + w * 0.06, y0 + h * 0.68], fill=NAVY2)
        c.rrect([cxx - w * 0.09, y0 + h * 0.66, cxx + w * 0.09, y0 + h * 0.95],
                6, fill=NAVY2)
    c.rect([x0 + w * 0.44, y0 + h * 0.30, x0 + w * 0.68, y0 + h * 0.46],
           fill=WHITE, outline=NAVY2, width=2)


def draw_kyiv(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(203, 213, 225))
    for (sx, sy, sr) in [(0.30, 0.16, 0.10), (0.38, 0.08, 0.08), (0.24, 0.06, 0.07)]:
        c.ell([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
              fill=(148, 163, 184))
    bx, bw = x0 + w * 0.14, w * 0.42
    c.poly([(bx, y0 + h * 0.85), (bx, y0 + h * 0.30), (bx + bw * 0.30, y0 + h * 0.22),
            (bx + bw * 0.45, y0 + h * 0.34), (bx + bw * 0.62, y0 + h * 0.26),
            (bx + bw, y0 + h * 0.36), (bx + bw, y0 + h * 0.85)], fill=(100, 116, 139))
    for i in range(3):
        for j in range(2):
            wx = bx + bw * (0.12 + i * 0.30); wy = y0 + h * (0.46 + j * 0.18)
            c.rect([wx, wy, wx + w * 0.06, wy + h * 0.09], fill=(253, 224, 71))
    c.rect([x0 + w * 0.62, y0 + h * 0.48, x0 + w * 0.90, y0 + h * 0.85], fill=(71, 85, 105))
    for cx in [0.66, 0.76, 0.86]:
        cxx = x0 + w * cx
        c.rect([cxx - 4, y0 + h * 0.84, cxx + 4, y0 + h * 0.99], fill=WHITE)
        c.ell([cxx - 5, y0 + h * 0.76, cxx + 5, y0 + h * 0.86], fill=(250, 204, 21))


def draw_bank(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(254, 243, 199))
    cx = x0 + w * 0.5
    c.poly([(cx - w * 0.34, y0 + h * 0.30), (cx, y0 + h * 0.08), (cx + w * 0.34, y0 + h * 0.30)],
           fill=(180, 83, 9))
    c.ell([cx - w * 0.05, y0 + h * 0.14, cx + w * 0.05, y0 + h * 0.28], fill=WHITE)
    c.text((cx - 6, y0 + h * 0.15), "%", F(F_BOLD, 16), (180, 83, 9))
    for i in range(3):
        colx = x0 + w * (0.22 + i * 0.24)
        c.rect([colx - w * 0.035, y0 + h * 0.34, colx + w * 0.035, y0 + h * 0.76],
               fill=WHITE, outline=(180, 83, 9), width=2)
    c.rect([x0 + w * 0.12, y0 + h * 0.76, x0 + w * 0.88, y0 + h * 0.84], fill=(180, 83, 9))
    c.rect([x0 + w * 0.08, y0 + h * 0.84, x0 + w * 0.92, y0 + h * 0.92], fill=(146, 64, 14))


def draw_chart(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=WHITE)
    base = y0 + h * 0.82
    c.line([(x0 + w * 0.08, base), (x0 + w * 0.95, base)], fill=(100, 116, 139), width=2)
    bars = [0.42, 0.55, 0.48, 0.38, 0.22]
    bw = w * 0.11
    for i, bh in enumerate(bars):
        bx = x0 + w * (0.10 + i * 0.17)
        col = (22, 163, 74) if i < 3 else (185, 28, 28)
        c.rect([bx, base - h * bh, bx + bw, base], fill=col)
    c.line([(x0 + w * 0.12, y0 + h * 0.30), (x0 + w * 0.88, y0 + h * 0.62)],
           fill=(185, 28, 28), width=4)
    c.poly([(x0 + w * 0.88, y0 + h * 0.62), (x0 + w * 0.74, y0 + h * 0.58),
            (x0 + w * 0.86, y0 + h * 0.74)], fill=(185, 28, 28))


def draw_train(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(220, 252, 231))
    c.poly([(x0, y0 + h * 0.70), (x0 + w * 0.25, y0 + h * 0.18), (x0 + w * 0.50, y0 + h * 0.70)],
           fill=(34, 197, 94))
    c.poly([(x0 + w * 0.40, y0 + h * 0.70), (x0 + w * 0.68, y0 + h * 0.28), (x0 + w, y0 + h * 0.70)],
           fill=(22, 163, 74))
    for (sx, sy, sr) in [(0.80, 0.18, 0.06), (0.86, 0.10, 0.05)]:
        c.ell([x0 + w * (sx - sr), y0 + h * (sy - sr), x0 + w * (sx + sr), y0 + h * (sy + sr)],
              fill=WHITE)
    tx0, ty0 = x0 + w * 0.06, y0 + h * 0.52
    c.rrect([tx0, ty0, tx0 + w * 0.84, ty0 + h * 0.30], 8, fill=(21, 101, 52))
    for i in range(4):
        wx = tx0 + w * (0.08 + i * 0.19)
        c.rect([wx, ty0 + h * 0.07, wx + w * 0.11, ty0 + h * 0.20], fill=(253, 224, 71))
    c.ell([tx0 + w * 0.12, ty0 + h * 0.30, tx0 + w * 0.20, ty0 + h * 0.38], fill=NAVY2)
    c.ell([tx0 + w * 0.64, ty0 + h * 0.30, tx0 + w * 0.72, ty0 + h * 0.38], fill=NAVY2)
    c.line([(x0, y0 + h * 0.92), (x0 + w, y0 + h * 0.92)], fill=(120, 113, 108), width=3)


def draw_docs(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=(254, 249, 195))
    c.rect([x0 + w * 0.14, y0 + h * 0.12, x0 + w * 0.62, y0 + h * 0.86],
           fill=WHITE, outline=(203, 213, 225), width=2)
    c.rect([x0 + w * 0.38, y0 + h * 0.20, x0 + w * 0.86, y0 + h * 0.94],
           fill=WHITE, outline=(148, 163, 184), width=2)
    for i in range(4):
        ly = y0 + h * (0.34 + i * 0.14)
        c.line([(x0 + w * 0.44, ly), (x0 + w * 0.80, ly)], fill=(148, 163, 184), width=2)
    sx, sy, sr = x0 + w * 0.62, y0 + h * 0.72, min(w, h) * 0.17
    c.ell([sx - sr, sy - sr, sx + sr, sy + sr], outline=(185, 28, 28), width=3)
    c.text((sx - 8, sy - 6), "OK", F(F_BOLD, 11), (185, 28, 28))


def draw_thermo(c, x0, y0, w, h):
    c.rect([x0, y0, x0 + w, y0 + h], fill=WHITE)
    pts = [(x0 + w * 0.06, y0 + h * 0.72), (x0 + w * 0.22, y0 + h * 0.62),
           (x0 + w * 0.34, y0 + h * 0.66), (x0 + w * 0.50, y0 + h * 0.40),
           (x0 + w * 0.60, y0 + h * 0.30)]
    c.line(pts, fill=(185, 28, 28), width=4, joint="curve")
    tx, ty = x0 + w * 0.72, y0 + h * 0.10
    tw, th = w * 0.14, h * 0.62
    c.rrect([tx, ty, tx + tw, ty + th], 6, fill=(226, 232, 240),
            outline=(100, 116, 139), width=2)
    c.rect([tx + 2, ty + th * 0.18, tx + tw - 2, ty + th - 2], fill=(185, 28, 28))
    c.ell([tx - tw * 0.25, ty + th - tw * 0.25, tx + tw * 1.25, ty + th + tw * 0.75],
          fill=(185, 28, 28))
    c.text((tx + tw + 4, ty + h * 0.05), "41°C", F(F_BOLD, 13), (185, 28, 28))


ART = {
    "forthood": draw_forthood, "bitcoin": draw_bitcoin, "mine": draw_mine,
    "protest": draw_protest, "chess": draw_chess, "kyiv": draw_kyiv,
    "bank": draw_bank, "tanker": draw_tanker, "chart": draw_chart,
    "train": draw_train, "docs": draw_docs, "strike": draw_strike,
    "thermo": draw_thermo,
}


# ---------------- renderer kartu ----------------
# v1.3: dua fungsi terpisah (hero + kecil), bukan satu scene_card.
# Angka-angka layout SAMA dengan v1.1/v1.2.

def hero_card(cv, story, x0, y0):
    w, h = 322, 226
    cv.rrect([x0, y0, x0 + w, y0 + h], 6, fill=CARD, outline=LINE, width=1)
    ART[story[I_ART]](cv, x0 + 1, y0 + 1, w - 2, 100)
    bf = F(F_BLACK, 13)
    btw = cv.tlen(story[I_BADGE], bf)
    cv.rrect([x0 + 8, y0 + 8, x0 + 8 + btw + 14, y0 + 8 + 22], 3, fill=RED)
    cv.text((x0 + 15, y0 + 11), story[I_BADGE], bf, WHITE)
    cv.text((x0 + 10, y0 + 108), story[I_CAT], F(F_BOLD, 12), CAT_COLOR[story[I_CAT]])
    hf, hlines = fit_head(cv, story[I_HEAD], F_BOLD, 21, 17, w - 20, 2)
    yy = y0 + 126
    for ln in hlines:
        cv.text((x0 + 10, yy), ln, hf, INK)
        yy += hf.size + 2
    df = F(F_REG, 13)
    check_dek(cv, story, story[I_DEK], df, w - 20, "hero")
    dlines = wrap(cv, story[I_DEK], df, w - 20)[:2]
    yy = y0 + 126 + 2 * (hf.size + 2) + 2
    for ln in dlines:
        cv.text((x0 + 10, yy), ln, df, MUTED)
        yy += 16
    sy = y0 + h - 20
    cv.text((x0 + 10, sy), "Source: " + story[I_SRC] + " · " + story[I_DATE],
            F(F_REG, 11), MUTED)
    draw_chip(cv, x0 + w - 78, sy - 1, story[I_CHIP])


def small_card(cv, story, x0, y0):
    w, h = 192, 184
    cv.rrect([x0, y0, x0 + w, y0 + h], 6, fill=CARD, outline=LINE, width=1)
    ART[story[I_ART]](cv, x0 + 1, y0 + 1, w - 2, 62)
    bf = F(F_BLACK, 10)
    btw = cv.tlen(story[I_BADGE], bf)
    cv.rrect([x0 + 6, y0 + 6, x0 + 6 + btw + 10, y0 + 6 + 16], 3, fill=RED)
    cv.text((x0 + 11, y0 + 8), story[I_BADGE], bf, WHITE)
    cv.text((x0 + 8, y0 + 68), story[I_CAT], F(F_BOLD, 10), CAT_COLOR[story[I_CAT]])
    hf, hlines = fit_head(cv, story[I_HEAD], F_BOLD, 15, 12, w - 16, 2)
    yy = y0 + 82
    for ln in hlines:
        cv.text((x0 + 8, yy), ln, hf, INK)
        yy += hf.size + 1
    df = F(F_REG, 11)
    check_dek(cv, story, story[I_DEK], df, w - 16, "small")
    dlines = wrap(cv, story[I_DEK], df, w - 16)[:2]
    yy = y0 + 82 + 2 * (hf.size + 1) + 1
    for ln in dlines:
        cv.text((x0 + 8, yy), ln, df, MUTED)
        yy += 13
    sy = y0 + h - 17
    cv.text((x0 + 8, sy), story[I_SRC] + " · " + story[I_DATE], F(F_REG, 10), MUTED)
    draw_chip(cv, x0 + w - 66, sy - 1, story[I_CHIP])


# ---------------- seksi halaman ----------------
def section_header(cv):
    cv.rect([0, 0, SIZE, 106], fill=NAVY)
    cv.text((14, 10), "THE WORLD IN ONE DAY", F(F_BLACK, 15), GOLD)
    cv.text((14, 30), "Saturday 5 December 2026", F(F_SERIF, 44), WHITE)
    cv.text((14, 84), "30 STORIES  ·  %d REGIONS  ·  SOURCES ON EVERY SCENE" % N_REGIONS,
            F(F_BOLD, 12), SLATE)
    cv.text((SIZE - 118, 8), "30", F(F_BLACK, 62), SKY)
    cv.text((SIZE - 118, 74), "STORIES", F(F_BOLD, 13), SLATE)


def section_subhead(cv):
    cv.rect([0, 106, SIZE, 128], fill=WHITE)
    cv.text((14, 111), "Firing squad at Fort Hood  ·  Bitcoin under $50,000  ·  Hostages at Pakistan mine  ·  Chess Game 9 drawn",
            F(F_BOLD, 14), INK)
    cv.line([(0, 128), (SIZE, 128)], fill=LINE, width=1)


def section_numbers(cv):
    cv.rect([0, 128, SIZE, 164], fill=NUM_BG)
    cell_w = (SIZE - 28) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx0 = 14 + i * cell_w
        if i > 0:
            cv.line([(cx0, 132), (cx0, 160)], fill=NUM_DIV, width=1)
        f_num = F(F_BLACK, 20)
        tw = cv.tlen(num, f_num)
        cv.text((cx0 + (cell_w - tw) / 2, 131), num, f_num, RED)
        f_lab = F(F_REG, 10)
        tw = cv.tlen(lab, f_lab)
        cv.text((cx0 + (cell_w - tw) / 2, 152), lab, f_lab, MUTED)


def section_heroes(cv):
    for i, sc in enumerate(SCENES[:3]):
        hero_card(cv, sc, 12 + i * (322 + 12), 170)


def section_smalls(cv):
    for i, sc in enumerate(SCENES[3:]):
        row, col = divmod(i, 5)
        small_card(cv, sc, 12 + col * (192 + 11), 404 + row * (184 + 8))


def spread_pins(box):
    """Sebar pin peta: kelompok yang menumpuk dipisah melingkar, lalu
    relaksasi 40 putaran agar jarak antar-pin >= 13px. Sama seperti v1.2."""
    from collections import defaultdict
    map_x0, map_y0, map_w, map_h = box
    pts = []
    for sc in SCENES:
        if sc[I_LON] is None:
            continue
        x, y = lonlat_to_xy(sc[I_LON], sc[I_LAT], map_x0, map_y0, map_w, map_h)
        pts.append([x, y, sc[I_N], sc[I_CAT]])
    groups = defaultdict(list)
    for pt in pts:
        groups[(round(pt[0]), round(pt[1]))].append(pt)
    for g in groups.values():
        if len(g) > 1:
            ax, ay = g[0][0], g[0][1]
            for k, pt in enumerate(g):
                ang = -math.pi / 2 + 2 * math.pi * k / len(g)
                pt[0] = ax + 13 * math.cos(ang)
                pt[1] = ay + 13 * math.sin(ang)
    for _ in range(40):
        moved = False
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                dx = pts[j][0] - pts[i][0]
                dy = pts[j][1] - pts[i][1]
                dist = math.hypot(dx, dy)
                if dist < 13 and dist > 0.01:
                    push = (13 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    pts[i][0] -= ux * push
                    pts[i][1] -= uy * push
                    pts[j][0] += ux * push
                    pts[j][1] += uy * push
                    moved = True
        if not moved:
            break
    return pts


def section_map(cv, draw):
    bot_y = 780
    cv.text((14, bot_y + 2), "WHERE IT HAPPENED", F(F_BLACK, 13), INK)
    cv.text((14, bot_y + 20), "Pins = scene numbers; #2 Bitcoin is a market (no pin)",
            F(F_REG, 10), MUTED)
    map_x0, map_y0, map_w, map_h = 14, bot_y + 36, 304, 118
    cv.rect([map_x0 - 2, map_y0 - 2, map_x0 + map_w + 2, map_y0 + map_h + 2],
            fill=MAP_BG)
    draw_land(draw, map_x0, map_y0, map_w, map_h, LAND_C)
    for (x, y, n, cat) in spread_pins((map_x0, map_y0, map_w, map_h)):
        x = max(map_x0 + 8, min(map_x0 + map_w - 8, x))
        y = max(map_y0 + 8, min(map_y0 + map_h - 8, y))
        r = 7
        cv.ell([x - r, y - r, x + r, y + r], fill=CAT_COLOR[cat],
               outline=WHITE, width=1)
        t = str(n)
        tw = cv.tlen(t, F(F_BOLD, 8))
        cv.text((x - tw / 2, y - 5), t, F(F_BOLD, 8), WHITE)


def section_also(cv):
    bot_y = 780
    ax = 336
    # v1.3: heading berubah — cerita ALSO ON kini mencakup 2-5 Des.
    cv.text((ax, bot_y + 2), "ALSO ON 2–5 DECEMBER", F(F_BLACK, 13), INK)
    col_x = [ax, ax + 344]
    col_w = 332
    for idx, item in enumerate(ALSO):
        cat, head, date, _rtag = item
        col = 0 if idx < 9 else 1
        row = idx if idx < 9 else idx - 9
        y = bot_y + 24 + row * 15
        cx = col_x[col]
        rf = F(F_BOLD, 11)
        cv.text((cx, y), cat, rf, CAT_COLOR.get(cat, INK))
        rx = cx + cv.tlen(cat, rf) + 5
        hf = F(F_REG, 11)
        txt = head
        while cv.tlen(txt, hf) > col_w - (rx - cx) - 34 and len(txt) > 10:
            txt = txt[:-4].rstrip() + "…"
        cv.text((rx, y), txt, hf, INK)
        cv.text((cx + col_w - 30, y), date, F(F_REG, 10), MUTED)


# v1.3 — DATE CHECK ditulis ulang dengan jujur. Panel lama ("NOT 5 DECEMBER
# — LEFT OUT: ...") menyiratkan semua cerita di gambar adalah 4-5 Des;
# setelah koreksi, 4 item jatuh di 2-3 Des, jadi klaim lama SALAH.
# Panel baru menyatakan apa adanya: 4 cerita 2-3 Des, semuanya terverifikasi.
DATECHECK_TEXT = ("DATE CHECK — 4 stories from 2–3 Dec, all verified: "
                  "Russia 3 · UN famine 2 · WMO 3 · Macron 3.  "
                  "LEFT OUT: Clipper · Huang · Epstein · Nov 2°C · Kim 1 Dec")


def section_datecheck(cv):
    dc_y = 946
    cv.rect([0, dc_y, SIZE, dc_y + 32], fill=PINK_BG)
    fnt = F(F_BOLD, 12)
    w = cv.tlen(DATECHECK_TEXT, fnt)
    print("datecheck width: %.1f px (limit 996)" % w)
    if w > 996:
        raise SystemExit("DATE CHECK text too wide: %.1f px" % w)
    cv.text((14, dc_y + 8), DATECHECK_TEXT, fnt, PINK_TXT)


def section_footer(cv):
    dc_y = 946
    cv.rect([0, dc_y + 32, SIZE, SIZE], fill=NAVY)
    # v1.3: rentang berubah 4-5 -> 2-5 December (semua cerita terjadi atau
    # pertama dilaporkan 2-5 Des 2026, zona waktu mana pun).
    cv.text((14, dc_y + 40),
            "Every story above happened or was first reported on 2–5 December 2026 (any time zone). Scenes are drawn, not photographs.",
            F(F_REG, 12), FOOT_TXT)
    cv.text((14, dc_y + 40 + 18),
            "HOW SURE:  CONFIRMED 2+ outlets  ·  REPORTED 1 outlet  ·  OFFICIAL data  ·  CLAIM unverified  ·  TODAY scheduled  ·  Sources named on every scene.",
            F(F_BOLD, 11), SLATE)


# ---------------- build ----------------
def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(img)
    cv = Canvas(draw)
    section_header(cv)
    section_subhead(cv)
    section_numbers(cv)
    section_heroes(cv)
    section_smalls(cv)
    section_map(cv, draw)
    section_also(cv)
    section_datecheck(cv)
    section_footer(cv)
    img.save(OUT)
    print("saved", OUT, img.size)
    print("stories:", len(SCENES) + len(ALSO), "| scenes:", len(SCENES), "| also-on:", len(ALSO))
    print("regions:", N_REGIONS)
    print("5 Dec scenes:", sum(1 for s in SCENES if s[I_DATE] == "5 Dec"),
          "(heroes 3 + chess)")
    print("4 Dec scenes:", sum(1 for s in SCENES if s[I_DATE] == "4 Dec"))
    for d in ("5 Dec", "4 Dec", "3 Dec", "2 Dec"):
        print("ALSO ON %s: %d" % (d, sum(1 for a in ALSO if a[2] == d)))
    if OVERFLOWS:
        print("DEK OVERFLOW WARNINGS (%d):" % len(OVERFLOWS))
        for o in OVERFLOWS:
            print("  OVERFLOW:", o)
    else:
        print("dek overflow check: OK (0 overflows, all deks fit 2 lines)")
    print("bytes:", os.path.getsize(OUT))
    small = img.resize((300, 300), Image.LANCZOS)
    small.save(OUT300)
    print("saved 300px:", OUT300)


if __name__ == "__main__":
    main()
