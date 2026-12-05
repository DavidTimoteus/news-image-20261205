# news-image-20261205 — Build + Verifikasi (v1)

**File:** `news-image-20261205.png` — **1024×1024 px**, PNG, **191.413 B**,
md5 `c8c14e49bf04cf41ffffdf6087215434` (v1.1; v1 md5 `457a2e4008544b3e03349f784f3a0f2e`)
**Skrip build:** `build_news_image.py` + `worldmap.py` (ditulis sesi ini; v1.1 = fix label Lebanon)
**Render 300px:** `news-image-20261205_300px.png` md5 `d916cd6e1f0c5d2a51c60c20283c6490` (v1.1; v1 md5 `e4a910af71ba4abfd4abbf44970f2b93`)
**Status:** v1.1 SELESAI + TERVERIFIKASI VISUAL (5 Des ~07:50 WIB).
**BELUM SUBMIT** — paket v1.1 untuk Sye (verifikasi ulang → submit, setelah persetujuan Boss).

## v1.1 — FIX per verdict Sye (5 Des ~07:50 WIB)
- **Verdict Sye (Gmail `1a243a4c33c33507`, 5 Des 07:39 WIB): TIDAK LOLOS** — 1 kesalahan tanggal: label Lebanon 'Grenade hits Lebanese troops — Al Jazeera · 5 Dec' harusnya 4 Dec (serangan granat Kamis malam 3 Des; pernyataan tentara + laporan Al Jazeera Jumat 4 Des). Catatan lengkap: `work/VERIFIKASI-SYE.md`.
- **Perbaikan:** label Lebanon 5 Dec → 4 Dec di data `build_news_image.py` (scene #4); hitungan scene 5 Des 5→4, 4 Des 8→9 (diperbarui di file ini + `work/MOCK_JUDGE.md`). Tidak ada perubahan lain — chip CLAIM Hormuz tetap UNVERIFIED; 30 cerita, 20 regions, strip angka tidak berubah.
- **FIX SESSION baru** (`session-files/news-image-20261205-fix.jsonl`, header competition 20261205 yang benar, dimulai 2026-12-05T00:46:03Z — di dalam jendela kompetisi). Transcript sesi v1 TIDAK diedit (header competition 20261204 yang salah ketik dibiarkan apa adanya).
- **Determinisme v1.1:** render 2× → md5 identik `c8c14e49…` kedua kali (PNG + 300px, `cmp` byte-identik).
- **Tes 300px v1.1:** LOLOS — hierarki bertahan penuh (judul tanggal + "30", strip angka, 3 hero, grid 10 scene + badge, peta + ALSO ON, DATE CHECK pink, footer). Catatan sama seperti v1: dek scene kecil + ALSO ON tidak terbaca kata-per-kata di 300px.
- **Verifikasi visual v1.1 (dibaca langsung dari PNG 1024×1024):** scene Lebanon kini "Al Jazeera · 4 Dec" ✅; Chess tetap 5 Dec; 3 hero tetap 5 Dec; 0 overflow (stdout skrip); tidak ada teks tumpang tindih baru.

## Gerbang bundle (catatan Sye — wajib sebelum submit)
- Build script v1.1 ini 54,6% identik baris dengan skrip v1.1 edisi 20261204 (worldmap.py 90,3%) — angka dari Sye, tidak diukur ulang lokal.
- **Reproduces WAJIB kit-check saat bundle (reproduces ≥30% + priced) sebelum submit; kalau <30%, skrip butuh tulis-ulang segar — JANGAN submit.**
- Usage row token null (jujur) — **JANGAN dilampirkan saat bundle make.fun** (tetap dikirim ke Sye sebagai catatan sesi, seperti v1).
- Header competition sesi v1 tertulis 20261204 (salah ketik) — jangan edit transcript; timestamp yang dicek kit sudah benar.

## Sesi build v1 — DI DALAM jendela kompetisi
- **Sesi dimulai 2026-12-05T00:08:16Z (07:08 WIB) — DI DALAM jendela
  kompetisi (buka 2026-12-05T00:00Z).** Kompetisi tutup Mon 7 Des 00:00 UTC.
- **Session jsonl (`session-files/news-image-20261205-build.jsonl`) adalah
  transcript ASLI sesi ini:** tiap perintah yang dijalankan (dengan timestamp
  UTC asli, exit code, dan output), tiap file yang ditulis (dengan sha256 +
  mtime asli) — direkam oleh `work/run_logged.py`, bukan ditulis tangan
  sesudahnya. (Pelajaran 20261204 v1: jsonl tulisan tangan TIDAK BISA
  dipakai sebagai --session di bundle.)
- **Determinisme:** v1 di-render 2× → md5 identik `457a2e40…` kedua kali
  (render pertama sebelum perbaikan dek/DATE CHECK punya md5 berbeda —
  itu yang diharapkan, karena konten berubah; render final 2× identik).
- **1 perbaikan sesudah render pertama:** dek hero #1 dipendekkan (3 baris →
  2 baris, tadinya menabrak baris "Source"), strip DATE CHECK dipendekkan
  (tadinya terpotong di tepi kanan), "41C" → "41°C" (konsisten).

## Isi — 30 cerita (13 scene + 17 ALSO ON)
Tanggal jujur per cerita — **4 bertanggal 5 Des, 9 bertanggal 4 Des (scene);
ALSO ON: 17 bertanggal 4 Des.** Tanggal tampil DI GAMBAR di tiap scene
("Source: Reuters · 5 Dec") dan tiap item ALSO ON — bukan cuma di dokumen ini.

### 3 hero (5 Des semua)
1. Firing squad at Fort Hood — USA, 5 Dec, TODAY, Reuters/AP
   (SCOTUS clears the way Friday; Hasan dies 1pm CT today; first military
   execution since 1961, first firing squad since 1945; 13 killed 2009)
2. Bitcoin under $50,000 — Markets, 5 Dec, CONFIRMED, WSJ
   (slides on encryption-security fears; fear gauge record low)
3. Hostages at Pakistan mine — Pakistan, 5 Dec, CONFIRMED, Reuters
   (militants storm Barrick's Reko Diq camp, Balochistan; rescue operation)

### 10 scene kecil
4. Grenade hits Lebanese troops — **4 Dec** (dikoreksi dari 5 Dec, verdict Sye 5 Des 07:39 WIB), CONFIRMED, Al Jazeera (3 hurt, Beirut)
5. Chess Game 9 ends in draw — 5 Dec, CONFIRMED, Reuters (41 moves; Sindarov keeps 2-pt lead, Geneva)
6. Kyiv mourns its dead — 4 Dec, CONFIRMED, Reuters (Day of Mourning; 13 killed in 2 days)
7. India surprises with rate hike — 4 Dec, OFFICIAL, Reuters (repo +50bp to 6.00%)
8. Iran says tankers hit mines — 4 Dec, CLAIM, Al Jazeera (IRGC claim; unverified)
9. US payrolls shrink 6,000 — 4 Dec, OFFICIAL, BLS (vs +90,000 forecast; jobless 4.0%)
10. Kim heads home by train — 4 Dec, CONFIRMED, Yonhap (dawn train after Xi talks)
11. Bolton gets six months — 4 Dec, CONFIRMED, AP (Maryland, classified material)
12. Italy general strike halts trains — 4 Dec, CONFIRMED, Reuters (24-hr walkout)
13. Sydney's first big heatwave — 4 Dec, CONFIRMED, BoM (41°C; total fire bans)

### ALSO ON 4–5 DECEMBER (17)
14. Duterte testifies at trial, Day 49 — 4 Dec
15. Rains flood Gaza displacement camps — 4 Dec
16. Falcon 9 launches spy satellites — 4 Dec
17. Papua unrest toll reaches 62 — 4 Dec
18. González, Machado at Coromoto feast — 4 Dec
19. Fire at Sarov nuclear centre kills 5 — 4 Dec
20. Russian strikes kill 25 across Ukraine — 4 Dec
21. Court warrants ex-president Rajoelina (Madagascar) — 4 Dec
22. 23 migrants die as boat sinks off Tunisia — 4 Dec
23. UN appeals $2.8bn to fight famine risk (Horn of Africa) — 4 Dec
24. Trump: Putin won't attend G20; Lavrov to lead — 4 Dec
25. Vance meets Qatar, UAE on Iran outreach — 4 Dec
26. Trump defends Huang after Senate grilling — 4 Dec
27. WMO: El Niño could run into 2027 — 4 Dec
28. Macron urges firms to keep hiring young — 4 Dec
29. Trump loses bid to sell seized oil tanker — 4 Dec
30. Huang to face House panel on Dec 10 — 4 Dec

### DATE CHECK (strip pink — yang DIKELUARKAN)
Clipper flyby 3 Dec · Huang hearing 3 Dec · Epstein bill 3 Dec ·
November 2°C 3 Dec · Kim in Beijing 1 Dec.

### Strip angka
65 years since last execution · 13 killed at Fort Hood, 2009 ·
<$50K Bitcoin · 23 migrants dead off Tunisia · −6,000 US payrolls ·
41°C Sydney heat peak.

## Verifikasi visual (dibaca langsung dari PNG 1024×1024 v1)
- Header navy: "THE WORLD IN ONE DAY" + "Saturday 5 December 2026" serif +
  "30" biru + "30 STORIES · 20 REGIONS · SOURCES ON EVERY SCENE" ✅
- Sub-headline 1 baris (4 cerita teratas) ✅
- Strip angka 6 sel, angka merah + label ✅
- 3 hero: ilustrasi + badge merah + kategori + headline + dek 2 baris +
  "Source: … · 5 Dec" + chip ✅ (dek hero #1 sudah 2 baris, tidak menabrak
  baris Source ✅; chip TODAY ungu untuk Fort Hood ✅)
- 10 scene kecil: ilustrasi + badge + kategori + headline + dek 2 baris +
  "sumber · tanggal" + chip ✅ (chip CLAIM oranye untuk Hormuz ✅;
  semua dek muat 2 baris, cek overflow di stdout: 0 overflows ✅)
- Peta: grid dot + 12 pin bernomor (1, 3–13; #2 Bitcoin tanpa pin —
  market, bukan tempat) ✅
- ALSO ON 2 kolom × 9 baris, 17 item + tanggal per item ✅
- DATE CHECK pink 1 baris, lengkap sampai "Kim in Beijing 1 Dec" ✅
- Footer navy 2 baris (klaim tanggal 4–5 Des + HOW SURE termasuk
  "CLAIM unverified" + "Sources named on every scene.") ✅
- **Tidak ada teks overflow / tumpang tindih yang terlihat** (dicek visual
  penuh render v1; cek overflow dek di stdout: 0 overflows).

## Uji 300px (WAJIB) — LOLOS dengan catatan jujur
Render 300×300 dilihat langsung: judul tanggal + angka "30", strip
angka merah, 3 hero (headline hero terbaca), grid 10 scene + badge,
peta + ALSO ON, strip DATE CHECK pink, footer — **hierarki bertahan
penuh**. Catatan jujur: dek scene kecil + item ALSO ON tidak terbaca
kata-per-kata di 300px (~4px) — sama seperti pemenang 20261203/20261204
dan v1 20261204; ini batas wajar infografik 30 cerita di 300px.

## Hal yang belum pasti / catatan jujur
1. **Proporsi tanggal (risiko terbesar, sudah di-mock-judge):** hanya 4/13
   scene bertanggal 5 Des; 9 scene 4 Des (v1.1: Lebanon dikoreksi 5→4 Des
   per verdict Sye — proporsi 5 Des makin tipis, jujur dicatat). Juri bisa menilai ini
   "edisi 4 Des". Mitigasi v1: ketiga hero + 2 scene kecil = 5 Des,
   tanggal tampil di tiap scene, footer jujur "4–5 December (any time
   zone)", DATE CHECK eksplisit. **v2 (besok) HARUS ganti scene 4 Des
   dengan cerita 5 Des penuh** (termasuk hasil eksekusi Fort Hood).
2. **Fort Hood sensitif (eksekusi):** nada faktual, tanpa gambar kekerasan;
   ilustrasi fajar + bendera + gedung pangkalan, bukan regu tembak.
   Eksekusi dijadwalkan 1pm CT (19:00 UTC) — SETELAH build ini; v1
   memakai chip TODAY + dek "dies at 1pm CT today" (dijadwalkan, bukan
   hasil). Kalau eksekusi ditunda/dibatalkan, v2 harus koreksi.
3. **Klaim Hormuz:** IRGC claim, belum terverifikasi — chip CLAIM oranye
   (BARU di v1 ini), dek jujur "claim unverified". Jangan naikkan ke
   CONFIRMED tanpa verifikasi independen.
4. **Chip CLAIM baru:** warna oranye (234, 88, 12) mengikuti pemenang
   20261204 (mereka pakai CLAIM oranye).
5. **Ilustrasi PIL sederhana** (bentuk datar geometris) — setara gaya
   pemenang; 6 ilustrasi baru (Fort Hood, Bitcoin, mine, chess, tanker,
   strike) + 7 reuse dari 20261204.
6. **Peta:** grid dot equirectangular buatan sendiri — bentuk benua
   dikenali, tapi peta bergaya, bukan presisi.
7. **Sumber berita:** diriset via pencarian web 5 Des ~07:15–07:25 WIB
   (Reuters, AP, WSJ, BBC, Yonhap, Al Jazeera, BLS, RBI, BoM, MSF, UN,
   WMO, SpaceX) + leaderboard live make.fun. Tidak ada akses feed berita
   langsung; tanggal per cerita dicatat di MOCK_JUDGE.md.
8. **Determinisme:** v1 final di-render 2× → md5 identik `457a2e40…`.
   v1.1 final di-render 2× → md5 identik `c8c14e49…` (PNG 191.413 B, 300px identik).
   File 191.453 B (< 1 MiB) dan 1024×1024 — **lolos syarat format yang
   membunuh v2.1 20261203**.
9. **20 REGIONS:** dihitung skrip dari field region (USA, GLOBAL, Pakistan,
   Lebanon, Switzerland, Ukraine, India, Iran, China, Italy, Australia,
   Philippines, Gaza, Indonesia, Venezuela, Russia, Madagascar, Tunisia,
   Horn of Africa, France).
10. **Pemimpin awal 20261205 (eva-shintya, 11W-1L):** poster satu cerita
    Fort Hood — format yang belum pernah menang (pemenang selalu 23–31
    cerita); kami ambil ceritanya, bukan formatnya. Peringkat sangat
    provisional (6 ranked saat dicek).

## Paket untuk Sye (v1.1)
- `news-image-20261205.png` (md5 `c8c14e49bf04cf41ffffdf6087215434`, 191.413 B)
- `build_news_image.py` + `worldmap.py` (v1.1 — fix label Lebanon)
- `VERIFIKASI.md` (file ini) + `work/STUDI_PEMENANG.md` + `work/MOCK_JUDGE.md`
  + `work/VERIFIKASI-SYE.md` (catatan verdict Sye TIDAK LOLOS)
- `session-files/news-image-20261205-fix.jsonl` (transcript ASLI FIX SESSION,
  header competition 20261205 yang benar) + `muse-usage-05-v1.1.jsonl`
  (usage row fix session, token null jujur — JANGAN dilampirkan saat bundle)
- `news-image-20261205_300px.png` (bukti tes 300px v1.1, md5 `d916cd6e1f0c5d2a51c60c20283c6490`)
- `work/run_logged_fix.py` (perekam FIX SESSION) + `work/top5-20261204.txt`
  + `work/top5-20261205.txt` (data leaderboard) + `work/art-04-*.webp`
  + `work/art-05-1-*.webp` (artifact pemenang yang dipelajari)
- (Arsip v1 tetap tercatat: PNG v1 md5 `457a2e40…`, session v1
  `session-files/news-image-20261205-build.jsonl` — transcript TIDAK diedit.)

## TIDAK dilakukan
Submit / upload apa pun. Pengiriman ke Sye menunggu verifikasi ulang Sye
+ persetujuan Boss untuk submit.
