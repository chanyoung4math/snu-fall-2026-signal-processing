# Sensitivity to acceleration error

Run from the isolated `experiments/` directory described in the [run guide](../../README.md) in the cdfvd environment with Matplotlib.
The preflight prints the actual destination and available space and checks
the background cache and output collisions. Allow at least 17 GiB free
(15.75 GiB videos, 108 MiB features, plus metadata and a 1 GiB reserve).

```bash
python -m project.render --check
python scripts/test_render.py --seed 0
python -m project.render --preview
```

Stop and inspect data/preview/{simple,tennis,asphalt}_seed0. Each of the
four clips has a grid, a height plot and a GIF ordered left to right by
alpha 0, 0.25, 0.5, 1, 4. The last grid row applies spatial Gaussian blur
(sigma 1 pixel) to the normal composite. Verify background identities,
visibility and common endpoints. For the full run, use a fresh output tree and complete the remaining seeds before scoring.

```bash
python -m project.render --full
python -m project.render --full --complete-alpha4
python scripts/run_extension.py --all-alpha4
```

## Design and assumptions

Use the supplied [basketball](../../assets/basketball.png)
in all environments. Resample premultiplied RGBA at fractional positions
without rotation. Tennis and asphalt use frame zero of zero-based clips 13
and 47 in result/ucf101_clean/data/clips_seed1.npy. Simple uses uniform
integer grayscale 22–48. The same seed shares states across environments.
Sample x0, vx, y0, vy independently and uniformly on [0.10,0.30],
[0.40,0.80], [0.12,0.42], [0.55,0.95] and radius on [6,10] pixels before
rejection. Reserve four extra pixels for interpolation. Bound the entire
trajectory using the normal apex plus the maximum alpha-4 displacement.

Time spans [0,1] at 16 samples. One length unit is 128 pixels. With g=1.5,
x=x0+vx*t and y=y0+vy*t-g*t²/2+alpha*g*(1-cos(2*pi*t))/(4*pi²).
Convert upward-positive height to image coordinates at render time.
The independent reference uses RNG stream [seed,1] and paired clips use
[seed,0]. The CPU test accounts for the sinc-squared attenuation of a
second difference and also checks dense-time convergence.

## Storage and reporting

The original pass covers 69 sets including 11 independent reference draws. Its 58 comparisons in `stats/` include α = 4 only at seed 0. The [completion pass](../../README.md) adds eight α = 4 sets. Use [all 66 comparisons](stats/all_seeds/extension.csv) and [18 summaries](stats/all_seeds/summary.csv) for the report. Seed 0 retains rendered arrays locally. Other seeds stream batches to I3D. The published graph shows α through 1, ±1 sample SD and mean blur FVD.
