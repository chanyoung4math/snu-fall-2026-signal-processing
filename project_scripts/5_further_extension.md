# 5. What the comparisons establish

Two effects constrain how to read FVD. In [Table 1](3_reproduction.md), changing the encoder reverses the ranking of frozen and spatially blurred clips. In [Table 2](4_extension.md), changing the scene reverses the ranking of blur and the largest trajectory error. A score needs both the encoder and the comparison conditions to be interpretable.

## Does the reversal persist across seeds?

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

## Failure modes and discriminating tests

| Observation | What remains unresolved | Follow-up experiment |
|---|---|---|
| FID changed by −2.5% versus +0.4% in the paper. | One paired sample cannot distinguish sampling variation from blur implementation differences. | Repeat the same kernels across independent samples, then vary kernel scale on fixed clips. |
| Blur and trajectory error swap rank between scenes. | Blur acts on the entire frame, while trajectory changes affect the ball. Scene texture may contribute to the difference. | Compare foreground-only, background-only and full-frame blur over several backgrounds. |
| FVD rose at every acceleration step. | Position and velocity distributions change together with acceleration. | Compare trajectories with matched displacement statistics and different acceleration profiles. |

These follow-ups are proposals. The [original proposal](../proposal.tex) also discussed the Physical Invariance Score. The final study reports FID and FVD only. VideoMAE-v2 was evaluated on UCF-101, while the rendered extension used I3D throughout.

---

[Overview](README.md) · [0](0_environment.md) · [1](1_paper_settings.md) · [2](2_eval_pipeline.md) · [3](3_reproduction.md) · [4](4_extension.md) · **5**
