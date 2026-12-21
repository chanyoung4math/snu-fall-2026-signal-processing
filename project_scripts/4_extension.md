# 4. Controlled acceleration errors in projectile motion

Design and results of the extension experiments, which test whether FVD preserves the ordering of physical error magnitudes in rendered projectile motion.

**Hypothesis.** At fixed appearance, each increase in acceleration-error amplitude raises I3D FVD within a background and seed. Test all four adjacent inequalities per run. The blur comparison is a separate control and has no predicted rank.

[Renderer](../experiments/project/render.py) · [Scoring](../experiments/scripts/run_extension.py) · [Run guide](../experiments/README.md) · [All 66 scores](../experiments/result/extension/stats/all_seeds/extension.csv) · [Settings](../experiments/result/extension/stats/all_seeds/summary.json)

## 4.1. Rendering Design

### What changes along the trajectory

Time is normalized to $\tau \in [0, 1]$ and sampled at 16 frames. One unit of length is 128 pixels, and height is measured upward.

$$x(\tau) = x_0 + v_x \tau$$

$$y_\alpha(\tau) = y_0 + v_{y0}\tau - \tfrac{1}{2} g \tau^2 + \frac{\alpha g}{4\pi^2}\bigl(1 - \cos 2\pi\tau\bigr), \qquad g = 1.5$$

The vertical acceleration is $a_\alpha(\tau) = -g + \alpha g \cos 2\pi\tau$.

- $\alpha = 0$ is a physically correct parabola.
- For $\alpha > 0$, the acceleration varies in time while the start and end positions and velocities are unchanged.
- The continuous trajectory reaches its maximum deviation at $\tau = 0.5$: $\alpha g / (2\pi^2)$, about $9.73\alpha$ pixels.
- The RMS of the acceleration error, normalized by $g$, is $\alpha/\sqrt{2}$ (e.g., 70.7% at $\alpha = 1$).

| Condition | $\alpha$ | Max. deviation (px) |
|---|---|---|
| Normal | 0 | 0 |
| Error 1 | 0.25 | 2.4 |
| Error 2 | 0.5 | 4.9 |
| Error 3 | 1 | 9.7 |
| Largest error | 4 | 38.9 |
| Blur | 0, with Gaussian blur of $\sigma = 1$ pixel on every frame | 0 |

### Datasets

| Dataset | Background | Seeds |
|---|---|---|
| Simple | Uniform dark gray (brightness varies per clip) | 5 |
| Tennis court | Frame 0 of UCF-101 clip 13 (seed-1 cache) | 3 |
| Asphalt | Frame 0 of UCF-101 clip 47 (seed-1 cache) | 3 |

- Object: a rendered basketball ([basketball asset](../experiments/assets/basketball.png)), radius 6–10 pixels, composited at sub-pixel positions without rotation.
- Initial states are sampled uniformly ($x_0 \in [0.10, 0.30]$, $v_x \in [0.40, 0.80]$, $y_0 \in [0.12, 0.42]$, $v_{y0} \in [0.55, 0.95]$) and rejected unless the whole ball stays in the frame up to $\alpha = 4$.
- 1,024 clips per condition, 16 frames, 128 × 128.
- The blur is applied to the whole composited frame, so in the tennis and asphalt datasets the background is blurred as well.

The displacement column gives the continuous-time maximum. With 16 uniformly spaced frames, the closest samples to the midpoint occur at 7/15 and 8/15.

### Paired design

- Within a seed, clips with the same index share the initial state, ball size and background for all conditions; only $\alpha$ (or the blur) changes.
- The renderer uses NumPy streams `[seed, 0]` for paired conditions and `[seed, 1]` for the independent normal reference $R$.
- Each condition is compared with $R$: $D_\alpha = \mathrm{FVD}(R, V_\alpha)$. $D_0$ is the noise baseline.

[Preview grids](../experiments/result/extension/data/preview/) show frames 0, 5, 10 and 15. The first five rows show increasing α. The final row shows a blurred clean clip. The [animated comparison](../README.md#rendered-examples-and-plots) shows the five trajectories side by side.

---

## 4.2. Check B: Detectability on Rendered Videos (seed 0)

| Dataset | B-1: $D_0$ (noise baseline) | B-2: $D_4$ | B-2 / B-1 |
|---|---|---|---|
| Simple | 1.01 | 293.86 | 291 |
| Tennis court | 5.22 | 1392.77 | 267 |
| Asphalt | 3.93 | 1619.81 | 412 |

Check B uses seed 0 as a diagnostic. Different sample sizes and scene diversity limit comparisons with the UCF-101 baseline.

---

## 4.3. Table 2 across all seeds

[Mean FVD ± sample SD](../experiments/result/extension/stats/all_seeds/summary.csv) across seeds 0–4 for Simple and 0–2 for each fixed background. The completion pass extends α = 4 to all seeds.

| Condition | Simple (5 seeds) | Tennis court (3 seeds) | Asphalt (3 seeds) |
|---|---|---|---|
| $\alpha = 0$ | 1.05 ± 0.11 | 5.66 ± 0.78 | 4.47 ± 0.62 |
| $\alpha = 0.25$ | 3.52 ± 0.28 | 14.60 ± 4.92 | 21.99 ± 9.52 |
| $\alpha = 0.5$ | 10.03 ± 0.53 | 38.51 ± 7.91 | 75.55 ± 15.83 |
| $\alpha = 1$ | 31.55 ± 1.10 | 118.77 ± 14.51 | 257.35 ± 21.37 |
| α = 4 | 295.33 ± 2.04 | 1438.13 ± 53.59 | 1646.33 ± 32.62 |
| Blur, $\sigma = 1$ px | 438.77 ± 5.79 | 1143.52 ± 7.38 | 2136.50 ± 57.80 |

The [full-pass CSV](../experiments/result/extension/stats/all_seeds/extension.csv) has 11 runs × 6 conditions. The earlier parent directory contains 58 scores because it includes α = 4 for seed 0 only. The completion pass adds eight measurements. Report ratios use each scene's unrounded condition mean divided by its unrounded clean mean.

![I3D FVD responses in Simple, Tennis and Asphalt](../experiments/result/extension/stats/all_seeds/extension.png)

*Figure 2b in the repository. The line tracks mean FVD through α = 1, shading spans one sample standard deviation and the dashed line marks mean blur FVD. The table above includes the additional α = 4 comparison.*

### Interpretation

The ordering $D_0 < D_{0.25} < D_{0.5} < D_1 < D_4$ holds for every one of the 11 background–seed combinations. The smallest error raises mean FVD to 3.4, 2.6 and 4.9 times the corresponding clean baseline. Ratios use unrounded means.

### Paired blur comparison

For each background and seed, subtract the α = 4 score from the blurred clean score. A positive value means blur receives the larger penalty. This supplementary calculation uses the [published run-level scores](../experiments/result/extension/stats/all_seeds/extension.csv) directly.

| Background | Seeds in order | Paired differences, FVD units | Runs with blur above α = 4 |
|---|---|---|---:|
| Simple | 0–4 | +149.75, +149.09, +140.42, +137.88, +140.09 | 5/5 |
| Tennis | 0–2 | −254.05, −272.34, −357.44 | 0/3 |
| Asphalt | 0–2 | +454.65, +509.76, +506.08 | 3/3 |

The sign is consistent within each scene, so averaging did not create the reversal. These are repeated draws of initial conditions. The two natural backgrounds are each a single fixed image.

Run from the original repository root with Python 3.10.

```bash
python - <<'PY'
import csv
from pathlib import Path
path = Path("experiments/result/extension/stats/all_seeds/extension.csv")
with path.open(newline="") as f:
    scores = {(r["condition"], int(r["seed"])): float(r["value"]) for r in csv.DictReader(f)}
for scene, n in (("simple", 5), ("tennis", 3), ("asphalt", 3)):
    gaps = [scores[scene + "_blur", i] - scores[scene + "_alpha4", i] for i in range(n)]
    print(scene, [f"{gap:+.2f}" for gap in gaps], sum(gap > 0 for gap in gaps))
PY
```

**Where a single ranking fails.** Blur scores above α = 4 on Simple and Asphalt, but below it on Tennis. Blur changes every pixel region, including the background, while the trajectory perturbation moves a small object. This difference may explain some of the sensitivity. The experiment cannot isolate the foreground and background contributions.

### Limits

The two perturbations have different units and were never perceptually matched. Changing α also changes positions and velocities. Increasing FVD alone cannot establish that I3D recognizes a violation of gravity. Each natural scene uses one fixed image, and seeds recur across scenes. The 11 runs do not represent 11 independent backgrounds.

---

[Overview](README.md) · [0](0_environment.md) · [1](1_paper_settings.md) · [2](2_eval_pipeline.md) · [3](3_reproduction.md) · **4**
