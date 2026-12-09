# Allo Wide 2.0

A wider cut of [Allo 1.2.4](https://github.com/joshpuckett/allo) for
[ynckz.tech](https://ynckz.tech). Based on upstream commit `0a42757`.

Upstream already carries Cyrillic (since 1.2.0, issue #12). This fork changes:

1. **25% wider on X** — outlines, advances, anchors, kerning, all layers.
   Upright only: scaling a true oblique changes its slant angle.
   Made by `widen.py` (the composite-glyph fix matters: `i` is a composite,
   scaling both the base and the component would widen it twice).
2. **Digits another 20% wider** (1.5x upstream) — upstream digits are ~0.73 em,
   the face the site was laid out in (Benzin) has ~0.88 em.
3. **`e/three` kerning** — three has a wide left sidebearing; the pair is tightened
   to the average gap `e` has with the other nine digits (−69 Medium, −73 Bold).

Nothing is redrawn; vertical metrics and line height are unchanged.

## Rebuild

```sh
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
python tools/wide/make.py
```

Result: `build/wide-final/` (sources), `fonts/` (OTF/TTF/WOFF2 + SHA256SUMS)
and `AlloWide-2.0.zip`. `make.py --sources-only` stops before compiling fonts.

To check the sources match the site's subsets, compile them with the
`build_subsets.py` script kept in `ynckztech/allo-font-work` and compare cmap,
hmtx and GPOS against `ynckz.tech/assets-src/fonts/allo-*.woff2`.

## License

SIL OFL 1.1, no reserved font name. See `OFL.txt`.
Allo (c) Josh Puckett; Cyrillic upstream; wide cut by ynckz.
