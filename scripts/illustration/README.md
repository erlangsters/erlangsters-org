# Illustration pipeline

`vectorize.py` turns a generated raster into a palette-snapped transparent PNG and a two-layer SVG:

- crimson `#c2234e`, drawn first (underneath)
- cream `#f5efdf`, drawn second (on top)

Pixels that were the dark background `#171414` become transparent, so the page background shows through. The full rules are in `docs/illustration-style.md` (section 9 is this pipeline).

## Requirements

Python 3 with `numpy`, `scipy`, `pillow`, and `potracer`. Optimising the SVG uses `svgo` via `npx`.

```bash
pip install numpy scipy pillow potracer
```

## Usage

```bash
# full pipeline: palette snap, fit to the hero canvas, vectorize
python scripts/illustration/vectorize.py raw.jpg \
  --final final_hero.png --svg hero.svg --size 1120x1212

# vectorize an already palette-snapped transparent PNG
python scripts/illustration/vectorize.py snapped.png --svg out.svg

# square logo canvas
python scripts/illustration/vectorize.py raw.jpg \
  --final logo.png --svg logo.svg --size 1024x1024

# optimise (precision 2: 62 KB -> 39 KB, no visible change)
npx svgo@4 hero.svg -o hero.min.svg --precision 2
```

Pass `--final`, `--svg`, or both.

| Option | Default | Meaning |
|---|---|---|
| `--size` | source size | Canvas `WxH` for `--final`, e.g. `1120x1212` (hero) or `1024x1024` |
| `--pad` | `0.02` | Margin around the artwork, as a fraction of its longer side |
| `--sigma` | `1.0` | Mask smoothing before tracing (higher = smoother, less detail) |
| `--turd` | `12` | Potrace: drop specks smaller than this many pixels |
| `--opttol` | `0.4` | Potrace: curve optimisation tolerance (higher = fewer curves, smaller file) |
| `--no-underlap` | off | Do not grow crimson 2 px under the cream layer (underlap avoids hairline gaps) |

## What each step does

1. **Upscale 2×** (Lanczos).
2. **Palette snap.** Every pixel goes to the nearest of `#171414`, `#c2234e`, `#f5efdf`. Neutral anti-aliased edge pixels (low red–green difference) are never assigned crimson. A 5×5 mode filter and speck removal (components under 160 px at 2× scale) clean up noise.
3. **Fit.** Crop to the artwork, add a 2% margin, centre it on a transparent canvas with the target aspect (560:606 for the hero), and resize to 1120 × 1212. Background becomes transparent.
4. **Vectorize per colour layer.** Split into a crimson mask and a cream mask (alpha > 127), smooth each with a Gaussian σ = 1.0, grow crimson 2 px under the cream so no background seam shows, then trace each with potrace (`turdsize=12`, `alphamax=1.0`, `opttolerance=0.4`). Crimson path first, cream second.
5. **Optimise** with `svgo --precision 2`. Don't use precision 1 unless you've checked it visually.

Tuning: if thin veins disappear, try `--sigma 0.5`. If edges are speckled or the file is over budget, try `--sigma 1.5`.
