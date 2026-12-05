[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/DavidTimoteus/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/DavidTimoteus/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# news-image-20261205 — v1.3

**Status:** v1.3 — Saturday 5 December 2026. Content + sessions verified
(VERIFIKASI-SYE-v1.3.md), no fixes requested; ready to submit.

**Bounty:** make.fun `news-image-20261205` — "Sum up 5 December's
world news in one image"

**The picture:** `entry.png` — 1024×1024 PNG, 192,591 bytes (≤1 MiB),
MD5 `a47c06497b6cfadf2c39418265a7869a`. Thirty stories in one frame:
thirteen drawn scenes and seventeen ALSO ON items, with a dot-grid world
map, 20 regions, a DATE CHECK panel, colour chips and a number strip.

**The day in one line:** the Supreme Court clears the way for the first
US military execution since 1961 at Fort Hood, Bitcoin slides below
$50K, hostages are freed in Pakistan — while Falcon 9's spy-satellite
launch slips to Saturday and Sydney swelters at 41°C.

## How it was made

`python3 build_news_image.py` (Pillow, 100% code-drawn, no photos,
no network at runtime). Deterministic: rendered twice, byte-identical.

- `main.py` — entrypoint (stdlib only): drops a hash-verified copy of
  `entry.png` into `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`)
- `build_news_image.py` + `worldmap.py` — the renderer that drew the image
- `entry.png` — the front page itself
- `VERIFIKASI.md` — build + verification notes

## Why v1.3

v1.1 verified clean on content but failed the kit's reproduces check
(54.2% unwritten — build script and helpers had been brought into the
session with `cp`). v1.2 was superseded before delivery. v1.3 is a
fresh rewrite in a new session (no `cp`) and fixes five dates found
wrong in re-verification: Falcon 9 4→5 Dec, Russian strikes 4→3 Dec,
UN famine appeal 4→2 Dec, WMO El Niño 4→3 Dec, Macron 4→3 Dec. Story
#18 (González/Machado) is tidied to the 5 Dec Coromoto feast, the
DATE CHECK panel is rewritten to match, and the footer now honestly
reads "on 2–5 December 2026". ALSO ON spans 2–5 December.

## Verification

- All 30 stories dated 2–5 Dec, each checked against a primary source
  (UN News, Reuters, BBC, WMO, Al Jazeera…); the five corrected dates
  were re-verified independently from the original sources.
- Unverified claims stay UNVERIFIED on the image itself (Hormuz CLAIM
  chip); Lebanon grenade attack correctly dated 4 Dec.
- Fort Hood execution status re-checked live before submit (SCOTUS
  refused to halt; execution still scheduled Sat 5 Dec 13:00 CT).
- 300px legibility test passed (header, number strip and the three hero
  headlines still readable).
- Format: 1024×1024, 192,591 bytes — inside the competition's limits.

## Run

```sh
python3 main.py
```

Running it twice yields byte-identical output. Standard library only, no
network.

## License

MIT — see `LICENSE`.
