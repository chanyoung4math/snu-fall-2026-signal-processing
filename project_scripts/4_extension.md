# 4. Part B: Sensitivity of FVD to Physical Error

Design and results of the extension experiments, which test whether FVD preserves the ordering of physical error magnitudes in rendered projectile motion.

Code: `project/render.py`, `scripts/run_extension.py`. Results: `result/extension/stats/` (`extension.csv`, `summary.csv`, `summary.json`, `extension.png`), and rendering previews in `result/extension/data/preview/`.

**Links**
- Project page: https://github.com/chanyoung4math/snu-fall-2026-signal-processing
- Code and results: https://github.com/chanyoung4math/content-debiased-fvd
- Statistics of this part: https://github.com/chanyoung4math/content-debiased-fvd/tree/main/result/extension/stats
- Rendering previews: https://github.com/chanyoung4math/content-debiased-fvd/tree/main/result/extension/data/preview

---

## 4.1. Rendering Design

### Projectile motion with controlled acceleration error

Time is normalized to $\tau \in [0, 1]$ and sampled at 16 frames. One unit of length is 128 pixels, and height is measured upward.

$$x(\tau) = x_0 + v_x \tau$$

$$y_\alpha(\tau) = y_0 + v_{y0}\tau - \tfrac{1}{2} g \tau^2 + \frac{\alpha g}{4\pi^2}\bigl(1 - \cos 2\pi\tau\bigr), \qquad g = 1.5$$

The vertical acceleration is $a_\alpha(\tau) = -g + \alpha g \cos 2\pi\tau$.

- $\alpha = 0$ is a physically correct parabola.
- For $\alpha > 0$, the acceleration varies in time while the start and end positions and velocities are unchanged.
- The deviation from the normal trajectory is largest at $\tau = 0.5$: $\alpha g / (2\pi^2)$, about $9.73\alpha$ pixels.
- The RMS of the acceleration error, normalized by $g$, is $\alpha/\sqrt{2}$ (e.g., 70.7% at $\alpha = 1$).

| Condition | $\alpha$ | Max. deviation (px) |
|---|---|---|
| Normal | 0 | 0 |
| Error 1 | 0.25 | 2.4 |
| Error 2 | 0.5 | 4.9 |
| Error 3 | 1 | 9.7 |
| Detectability | 4 | 38.9 |
| Blur | 0, with Gaussian blur of $\sigma = 1$ pixel on every frame | 0 |

### Datasets

| Dataset | Background | Seeds |
|---|---|---|
| Simple | Uniform dark gray (brightness varies per clip) | 5 |
| Tennis court | Frame 0 of UCF-101 clip 13 (seed-1 cache) | 3 |
| Asphalt | Frame 0 of UCF-101 clip 47 (seed-1 cache) | 3 |

- Object: a rendered basketball (`assets/basketball.png`), radius 6–10 pixels, composited at sub-pixel positions without rotation.
- Initial states are sampled uniformly ($x_0 \in [0.10, 0.30]$, $v_x \in [0.40, 0.80]$, $y_0 \in [0.12, 0.42]$, $v_{y0} \in [0.55, 0.95]$) and rejected unless the whole ball stays in the frame up to $\alpha = 4$.
- 1,024 clips per condition, 16 frames, 128 × 128.
- The blur is applied to the whole composited frame, so in the tennis and asphalt datasets the background is blurred as well.

### Paired design

- Within a seed, clips with the same index share the initial state, ball size and background for all conditions; only $\alpha$ (or the blur) changes.
- A reference set $R$ of normal motion is rendered with an independent random stream.
- Each condition is compared with $R$: $D_\alpha = \mathrm{FVD}(R, V_\alpha)$. $D_0$ is the noise baseline.

Preview grids: `figures/{simple,tennis,asphalt}_clip0.png` (this repository) and `result/extension/data/preview/` (code repository).

---

## 4.2. Check B: Detectability on Rendered Videos (seed 0)

| Dataset | B-1: $D_0$ (noise baseline) | B-2: $D_4$ | B-2 / B-1 |
|---|---|---|---|
| Simple | 1.01 | 293.86 | 291 |
| Tennis court | 5.22 | 1392.77 | 267 |
| Asphalt | 3.93 | 1619.81 | 412 |

FVD clearly detects a large physical error in all three datasets. The noise baselines are much smaller than that of UCF-101 (Check A-2: 73.98), because the rendered clips are far less diverse.

---

## 4.3. Experiment 2: FVD as a Function of Physical Error

**Results** (FVD, mean ± standard deviation over seeds; $\alpha = 4$ is seed 0 only)

| Condition | Simple (5 seeds) | Tennis court (3 seeds) | Asphalt (3 seeds) |
|---|---|---|---|
| $\alpha = 0$ | 1.05 ± 0.11 | 5.66 ± 0.78 | 4.47 ± 0.62 |
| $\alpha = 0.25$ | 3.52 ± 0.28 | 14.60 ± 4.92 | 21.99 ± 9.52 |
| $\alpha = 0.5$ | 10.03 ± 0.53 | 38.51 ± 7.91 | 75.55 ± 15.83 |
| $\alpha = 1$ | 31.55 ± 1.10 | 118.77 ± 14.51 | 257.35 ± 21.37 |
| $\alpha = 4$ (seed 0) | 293.86 | 1392.77 | 1619.81 |
| Blur, $\sigma = 1$ px | 438.77 ± 5.79 | 1143.52 ± 7.38 | 2136.50 ± 57.80 |

**Seed-0 comparison of the largest physical error and the blur**

| Dataset | $D_4$ | $D_{\mathrm{blur}}$ | Larger |
|---|---|---|---|
| Simple | 293.86 | 443.61 | Blur |
| Tennis court | 1392.77 | 1138.72 | $\alpha = 4$ |
| Asphalt | 1619.81 | 2074.46 | Blur |

### Observations

- **Ordering.** $D_0 < D_{0.25} < D_{0.5} < D_1$ holds in all three datasets and in every one of the 11 individual seeds.
- **Smallest error.** $\alpha = 0.25$ (2.4 px at most) raises FVD to 2.6–4.9 times the noise baseline.
- **Growth.** The increase over the baseline grows roughly by a factor of 3.5–4 when $\alpha$ doubles. This is consistent with the squared mean difference in the Fréchet distance and is reported only as an observed trend.
- **Blur vs. physical error.** In this setting, a Gaussian blur with $\sigma = 1$ pixel on physically correct motion yields 8–14 times the FVD of $\alpha = 1$, and exceeds the FVD of $\alpha = 4$ in two of the three datasets (seed 0). Blur and acceleration error are not matched in units or perceptual strength, so this comparison is limited to the tested conditions.
- **Background.** At the same $\alpha$, FVD is larger with the natural backgrounds (e.g., $\alpha = 1$: 31.5, 118.8, 257.4), and its variation across seeds is also larger. Each natural dataset uses a single fixed background.

### What this setting cannot separate

- Increasing $\alpha$ changes the violation of constant acceleration, the distribution of positions, and the distribution of velocities of the ball at the same time. FVD's response therefore cannot be attributed to the violation of the physical law alone.

---

## 4.4. Summary

- In this setting, FVD preserves the ordering of controlled physical errors.
- A small Gaussian blur on physically correct motion receives a comparable or larger FVD than the largest physical error tested, so FVD does not place physical error and appearance change on a common scale.
- These results are consistent with the content bias reproduced in Part A.
