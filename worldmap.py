"""Peta dunia bergaya dot-grid untuk news-image-20261205 v1.3.

DITULIS SEGAR di sesi ini (5 Des 2026, di dalam jendela kompetisi
20261205 — buka 2026-12-05T00:00Z, tutup 2026-12-07T00:00Z). Bukan salinan
file worldmap.py v1.2: grid daratan di-encode sebagai daftar tuple
interval per baris (bukan string "awal-akhir" yang di-parse), dan fungsi
gambar memakai nama + struktur baru — nilai geografi SAMA dengan v1.2
(supaya piksel peta tidak berubah).

Geometri: equirectangular, 100 kolom x 39 baris. Kolom = bujur -180..180
(lebar 3.6 derajat); baris = lintang 82.5N turun ke -53S (~3.5 derajat).
Baris 0 = 82.5N, baris 38 = ~-53S.
"""

# Satu entri per baris peta; tiap entri = daftar interval (kolom_awal,
# kolom_akhir) yang merupakan daratan pada baris itu.
_LAND_ROWS = [
    [(22, 26), (38, 42), (52, 53), (58, 60), (62, 64)],
    [(20, 28), (37, 43), (51, 53), (60, 75)],
    [(18, 30), (36, 44), (58, 85)],
    [(10, 16), (18, 32), (37, 43), (55, 95)],
    [(8, 18), (19, 33), (38, 42), (44, 46), (53, 58), (58, 96)],
    [(7, 19), (20, 35), (39, 41), (46, 48), (50, 56), (57, 97)],
    [(10, 17), (19, 36), (40, 42), (50, 58), (59, 98)],
    [(12, 16), (20, 37), (48, 49), (51, 55), (56, 98), (93, 94)],
    [(21, 38), (48, 50), (51, 60), (61, 95), (93, 95)],
    [(22, 39), (48, 50), (51, 62), (63, 90), (89, 90)],
    [(22, 38), (50, 63), (64, 88), (89, 90)],
    [(22, 40), (50, 64), (65, 70), (71, 88), (88, 90)],
    [(22, 41), (50, 62), (63, 70), (72, 88), (88, 90)],
    [(23, 41), (50, 63), (64, 72), (73, 88), (88, 89)],
    [(24, 40), (50, 60), (61, 72), (73, 80), (81, 88), (89, 89)],
    [(24, 28), (38, 40), (50, 62), (64, 70), (73, 80), (82, 89)],
    [(25, 29), (50, 64), (65, 70), (74, 79), (82, 87)],
    [(26, 31), (50, 65), (66, 70), (75, 78), (77, 84)],
    [(28, 32), (50, 56), (57, 66), (67, 70), (76, 81), (83, 84)],
    [(29, 33), (51, 57), (58, 68), (71, 73), (76, 80), (83, 85)],
    [(30, 34), (52, 57), (60, 68), (71, 72), (77, 80), (84, 85)],
    [(31, 35), (53, 57), (61, 67), (71, 71), (78, 83), (84, 85)],
    [(30, 37), (54, 58), (59, 66), (76, 83)],
    [(28, 40), (52, 62), (76, 89)],
    [(28, 40), (56, 59), (61, 67), (80, 84), (86, 91)],
    [(28, 40), (57, 66), (79, 86), (86, 92)],
    [(28, 40), (58, 66), (86, 90)],
    [(29, 39), (58, 66), (84, 91)],
    [(30, 39), (59, 65), (66, 67), (82, 92)],
    [(30, 39), (59, 65), (66, 66), (82, 92)],
    [(30, 37), (60, 64), (66, 66), (81, 92)],
    [(30, 37), (60, 64), (82, 92)],
    [(30, 36), (60, 63), (82, 92), (98, 99)],
    [(30, 35), (61, 63), (82, 90), (97, 99)],
    [(30, 33), (91, 91), (96, 98)],
    [(30, 32), (91, 91), (96, 97)],
    [(30, 31)],
    [(30, 31)],
    [(30, 31)],
]

ROWS = len(_LAND_ROWS)    # 39
COLS = 100

LAND = {r: spans for r, spans in enumerate(_LAND_ROWS)}


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    """Equirectangular: bujur -180..180 -> x0..x0+w; lintang 84..-60 -> y0..y0+h."""
    return (x0 + (lon + 180.0) / 360.0 * w,
            y0 + (84.0 - lat) / 144.0 * h)


def draw_land(draw, x0, y0, w, h, color):
    """Gambar sel daratan sebagai rectangle polos (sama seperti v1.1/v1.2).

    Sengaja rectangle, bukan rounded_rectangle: v1.1/v1.2 menggambar sel
    peta dengan rectangle [x+0.5, y+0.5, x+cw-0.5, y+ch-0.5] — sudut
    membulat akan mengubah piksel.
    """
    cw = w / COLS
    ch = h / ROWS
    for r in range(ROWS):
        for (a, b) in LAND.get(r, []):
            for c in range(a, b + 1):
                x = x0 + c * cw
                y = y0 + r * ch
                draw.rectangle([x + 0.5, y + 0.5, x + cw - 0.5, y + ch - 0.5],
                               fill=color)
