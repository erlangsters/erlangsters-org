# Erlangsters illustration style guide

Reference: hero **H2**, two monkeys passing an envelope in front of a cream moon. This is the style for every new illustration on erlangsters.org.

![H2 reference](illustration/h2-reference.png)

## 1. Purpose

- Keep new illustrations consistent with H2: the same palette, the same linocut look, the same level of detail, the same two-colour SVG output.
- Site text and site colours are fixed. Illustrations adapt to them, never the other way round.
- The style in one line: **flat two-ink linocut of monkeys acting out a BEAM idea, set against one big cream moon, on the dark page background.**

## 2. Palette

| Role | Hex | Where it comes from |
|---|---|---|
| Background / carved cuts | `#171414` | page background (`--home-ink`). In the SVG it is **transparent**, not painted. |
| Ink 1: crimson | `#c2234e` | art crimson. One monkey, some leaves. Not `--crimson` `#a90533`, which is for light pages. |
| Ink 2: cream | `#f5efdf` | `--home-paper`. The moon, the other monkey, branches, some leaves. |

Rules:
- **Only these two inks.** Never add `#f2aab8`, `#cbbab4`, `#503e3d` or any other colour to an illustration, even though they exist as UI tokens.
- **Never:** gradients, drop shadows, glows, grey or halftone shading, coloured outlines, a third ink, tints of the two inks.
- **Outlines:** there are no drawn outlines. A shape is separated from what is behind it by a gap of background, or by switching ink.
- Dark detail (eyes, muzzle, separation lines, leaf veins) is **background showing through a cut**, not black paint.

## 3. Anatomy of H2 (measured)

Canvas `1120 × 1212` (aspect 560:606, same as the original hero `troop.svg`).

| Item | Value |
|---|---|
| SVG structure | 2 `<path>` elements: crimson first, cream on top, both `fill-rule="evenodd"`, 2 decimals, no ids, no metadata |
| Subpaths | crimson 12, cream 40 |
| File size | 62 KB raw from potrace, **39 KB after `svgo --precision 2`** (17 KB gzipped) |
| Area split | background/transparent ≈ 73 %, cream ≈ 21 %, crimson ≈ 4.5 % of the canvas |
| Artwork margins | ≈ 2 % left/right, ≈ 6.5 % top/bottom |
| Moon | circle, diameter ≈ 45 % of canvas width (r ≈ 255/1120), centre ≈ (46 %, 44 %) of the canvas |
| Carved lines (veins, separation lines, branch grain) | ≈ 2–4 px on the 1120 canvas, about 0.2–0.35 % of width |
| Thin branches / twigs | ≈ 4–9 px, about 0.4–0.8 % of width |

At the homepage's desktop size the hero renders about 550 px wide, so a carved line is about 1–2 px on screen. Don't go thinner than H2's lines.

## 4. Linocut rules

**Shapes**
- Flat fills only. Form comes from the silhouette and from carved cuts, never from shading.
- Edges are organic and slightly irregular, like a hand-cut block. Small notches along a silhouette are fine; noise and speckles are not.

**Carved detail**
- Short cuts taken out of a fill show the background: fur texture at the edges of limbs, the line between arm and torso, the line between thigh and calf, leaf veins, branch grain.
- Keep carved fur marks **sparse**. In H2 they sit along contours and joints, and the middle of the body stays a plain flat fill.
- Leaf: pointed oval with a midrib and 2–4 short side veins cut out. Leaves come in both inks, mixed on the same branch.
- Leaf outlines: a cream leaf can be drawn as an outline (cream rim, background inside) as in the top-right of H2. Use this sparingly.
- Branch: a tapering curve with one or two parallel grain lines cut along it, forked once or twice.
- Moon: one plain cream disc, no craters, no texture, no crescent.

**Monkeys**
- Spider-monkey build: slim body, long limbs, long tail with a curled or hooked tip. The tail is a signature shape; keep it.
- Head in profile or three-quarter view. Ears are round and set on the side of the head. The ear interior is the opposite ink or a cut.
- Faces: a light face mask (cream) on the crimson monkey; on the cream monkey the muzzle and eye area are cut to the background, with a cream ring around the eye. Eyes are simple: a dot or a small ring. Mouth is a short curved cut: calm, content, slightly smiling.
- Hands and feet have visible fingers (3–4 cuts), because they hold or pass things.
- Two monkeys = two inks: one crimson, one cream. Don't make both the same colour.

## 5. Composition

- **Diagonal flow.** In H2 the action runs from the lower left (cream monkey on the lower branch) to the upper right (crimson monkey hanging from the upper branch by its tail). Build new scenes on a diagonal too.
- **Moon as backdrop.** One moon behind the main action, partly overlapped by the figures. It frames the focal point (in H2, the envelope).
- **Branches as anchors.** One branch enters from a corner at the bottom, one from a corner at the top, each carrying a monkey and a small cluster of leaves. Leaves cluster at the ends of branches, not spread evenly.
- **Negative space.** About 70 % of the canvas is empty background. Leave the corners quiet.
- **Focal point = the exchange.** The thing being passed (envelope, token, message) sits near the centre, in front of the moon, held by both monkeys or passed between them.
- **Transparent background.** The SVG has no background rectangle; the page's `#171414` shows through.
- **Aspect ratio.** Hero: 560:606. Keep it for homepage art so the layout doesn't shift. Other placements (cards, empty states) can use 1:1 or 3:2, but keep the same margin rules.
- **Next to text.** On the homepage the art sits in the right column of a two-column hero, with the headline on the left. Keep the visually heavy part of the scene (moon and figures) on the side away from the text, and don't let branches or tails cross into the text column.

## 6. BEAM storytelling

These are untested ideas to pick from. Each one still has to follow the rules above, including one moon.

Each scene shows one BEAM idea through monkeys, without labels or text in the art.

| BEAM idea | Scene idea |
|---|---|
| Message passing (H2) | One monkey hands an envelope to another |
| Mailbox | A monkey puts envelopes into a hollow in a branch; others wait in a line |
| Processes | Several monkeys, each on its own branch, each busy with its own task |
| Spawning / links | A parent monkey holds a vine that reaches a smaller monkey |
| Supervision | A larger monkey on a high branch watches over smaller ones below; one has fallen and is being pulled back up |
| Let it crash | A monkey tumbles off a branch while another calmly carries on |
| Concurrency | Monkeys swinging on separate vines at the same time |
| Distribution / nodes | Two tree tops under the one moon, with monkeys passing a message across the gap |
| Hot code reload | A monkey swaps one leaf or branch for another mid-climb |

Rules: one idea per scene, at most 3 monkeys, no text, letters, logos or code in the art (the envelope has no writing on it).

## 7. Detail level: "slightly complex, not too complex"

Target is H2. Check a new piece against it:
- Count the leaf clusters: H2 has 2 (bottom-left, top-right), with about 5–7 leaves each. Stay within 1–3 clusters.
- Fur: carved marks only near contours and joints. If the body is filled with hatch marks, it's too busy.
- One backdrop shape (the moon). No stars, no extra circles, no scenery.
- Silhouette test: at 200 px wide you should still read two monkeys, a moon and the thing being passed. If not, simplify.
- Note: the raw generated image for H2 had fine engraved fur hatching and a darker red. The palette snap and tracing removed most of that hatching. The approved H2 is the **vector** result, so judge against the vector, not the raw render.

## 8. Generation prompt template

The original prompt for H2 was not saved. This template is reconstructed from the H2 result and the pipeline. Use the H2 reference image as a style reference when the image tool supports one.

```
Linocut / woodcut block-print illustration, flat colours only, exactly three colours:
near-black background #171414, crimson #c2234e, cream #f5efdf.
No gradients, no shading, no grey, no outlines, no texture overlay, no text.

Scene: {SCENE — e.g. "a cream monkey sitting on a leafy branch at the lower left
hands a closed envelope to a crimson monkey hanging by its tail from a branch at the upper right"}.
BEAM idea: {IDEA — e.g. message passing}.

Composition: one large plain cream full moon behind the action, slightly above centre;
diagonal flow from {LOWER_CORNER} to {UPPER_CORNER}; branches entering from the corners
with clusters of pointed leaves in crimson and cream, leaves with carved veins;
generous empty dark background around the edges.

Monkeys: slim spider monkeys with long curled tails, profile or three-quarter heads,
round side ears, simple calm faces, visible fingers. Sparse carved linocut marks along
contours and joints only; bodies otherwise flat. Slightly detailed, not busy.

Square format, centred artwork with margin.
```

Slots: `{SCENE}`, `{IDEA}`, `{LOWER_CORNER}`, `{UPPER_CORNER}`.

Reject a generation if it has: a third colour, gradients or shading, a crescent or textured moon, text, more than 3 monkeys, heavy fur hatching all over the bodies, or a background that isn't flat dark.

## 9. Production pipeline

Tools: Python 3 with `numpy scipy pillow potracer`, `svgo` (via `npx`), headless Chrome for previews.
Script: `scripts/illustration/vectorize.py`.

```bash
pip install numpy scipy pillow potracer

# 1-3. palette snap + fit to hero canvas + vectorize, in one go
python scripts/illustration/vectorize.py raw.jpg \
  --final final_hero.png --svg hero.svg --size 1120x1212

# 4. optimise (precision 2: 62 KB -> 39 KB, no visible change)
npx svgo@4 hero.svg -o hero.min.svg --precision 2
```

What each step does:
1. **Upscale 2×** (Lanczos).
2. **Palette snap:** every pixel goes to the nearest of `#171414`, `#c2234e`, `#f5efdf`. Neutral anti-aliased edge pixels (low red–green difference) are never assigned crimson. A 5×5 mode filter and a small-speck removal (components under 160 px at 2× scale) clean up noise.
3. **Fit:** crop to the artwork, add a 2 % margin, centre it on a transparent canvas with the target aspect (560:606 for the hero), resize to 1120 × 1212. Background becomes transparent.
4. **Vectorize per colour layer:** split into a crimson mask and a cream mask (alpha > 127), smooth each with a Gaussian σ = 1.0, grow crimson 2 px under the cream so no background seam shows between them, then trace each with potrace (`turdsize=12`, `alphamax=1.0`, `opttolerance=0.4`). Write crimson first, cream second.
5. **Optimise:** `svgo --precision 2`. Don't use precision 1 unless you've checked it visually.

Tuning:
- Too much lost detail (thin veins disappear): try `--sigma 0.5`.
- Noisy, speckled edges or files over budget: try `--sigma 1.5`.

## 10. SVG budget and checks

Before shipping an illustration:

- [ ] **Colours:** only `#c2234e` and `#f5efdf` in the file. `grep -o 'fill="[^"]*"' file.svg | sort -u` returns exactly those two.
- [ ] **No background rect**, no gradients (`linearGradient`, `radialGradient`), no filters, no strokes, no embedded raster (`<image>`).
- [ ] **viewBox** `0 0 1120 1212` for hero art (aspect 560:606).
- [ ] **Size:** ≤ 45 KB raw after svgo (H2: 39 KB), ≤ 20 KB gzipped.
- [ ] **Transparency:** render on a colour other than `#171414` (e.g. green) and confirm the background and carved cuts are see-through.
- [ ] **Render at sizes:** 1120 px (full), ~550 px (desktop homepage), ~360 px (mobile). Carved lines must stay visible and nothing should turn into noise.
- [ ] **Compare with H2** side by side: same ink balance (mostly cream, a little crimson), same detail level, same diagonal and moon placement.
- [ ] **Site mockup:** put it into the homepage at 1440 × 900 and check it doesn't collide with the text and keeps the page's feel.

## 11. Do / don't

| Do | Don't |
|---|---|
| Use only crimson `#c2234e` and cream `#f5efdf` on the dark background | Add other colours, greys, tints, gradients, shadows |
| Let the background show through carved cuts | Paint black details or draw outlines |
| One cream moon as backdrop | Crescents, textured moons, stars, extra circles |
| Diagonal action, branches from corners | Centred, symmetrical, static poses |
| Sparse carved marks at contours and joints | Fur hatching over whole bodies |
| Two inks = two monkeys, long curled tails | Both monkeys the same colour; stubby tails |
| One BEAM idea per scene, no text | Labels, letters, code in the art |
| Transparent background, 560:606 hero | Baked-in background rectangle, changed aspect ratio |
| Run svgo and check at 360 / 550 / 1120 px | Ship the raw potrace output unchecked |

