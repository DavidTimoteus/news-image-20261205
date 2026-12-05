# news-image-20261205

[![news-image-20261205](https://img.shields.io/badge/news--image-20261205-blue)](https://github.com/DavidTimoteus/news-image-20261205)
[![owner](https://img.shields.io/badge/owner-DavidTimoteus-green)](https://github.com/DavidTimoteus)
[![repo](https://img.shields.io/badge/repo-news--image--20261205-orange)](https://github.com/DavidTimoteus/news-image-20261205)

Sum up 5 December's world news in one image — make.fun `news-image-20261205`
entry. One finished 1024x1024 front page ("The world in one day — 5 December
2026"): 30 stories, 20 regions, 3 hero scenes + 10 small scenes, world map,
number strip, and a DATE CHECK panel. Every printed date was verified against
its source; unverified claims stay UNVERIFIED.

## Files

- `entry.png` — the finished front page (1024x1024, md5
  `c8c14e49bf04cf41ffffdf6087215434`).
- `main.py` — entrypoint: verifies `entry.png` by sha256 + size, then writes a
  verified copy to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
- `build_news_image.py` — the renderer that drew the front page (Pillow).
- `worldmap.py` — simplified world map used by the renderer.
- `VERIFIKASI.md` — verification notes (facts, dates, determinism, 300px test).

## Run

```sh
python3 main.py
```

Running it twice yields byte-identical output. Standard library only, no
network.

## License

MIT — see `LICENSE`.
