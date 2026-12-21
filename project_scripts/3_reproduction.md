# 3. UCF-101 reproduction and encoder comparison

**Question.** When individual frames have comparable quality, how strongly does each video encoder respond to a blur direction that changes from frame to frame?

[Published targets](1_paper_settings.md) · [Pipeline](2_eval_pipeline.md) · [Run guide, sections 3–5](../experiments/README.md) · [Report, Table 1](../project_report_ChanyoungKim.pdf#page=3)

## 3.1. Paired conditions

All comparisons use the same 2,048 seed 0 videos. Each clip has 16 frames at 128 × 128. The clean version serves as the reference.

- **S** uses one angle per clip at a fixed severity.
- **ST** draws an angle independently for each frame at the same severity.
- **Frozen** repeats the first frame 16 times. This is a control on real clips. Ge et al.'s Table 2 instead resamples frozen outputs from generative models.

[Motion blur](../experiments/project/corrupt_ucf.py) and [freezing](../experiments/project/make_frozen.py) change the input clips before feature extraction. Frame FID measures the aggregate change in appearance. The encoder comparison holds the generated clip sets fixed.

## 3.2. Check A

| I3D comparison | FVD | Interpretation |
|---|---:|---|
| Public statistics vs. clean seed 0 | 63.57 | Independent reference check |
| Public statistics vs. clean seed 1 | 65.17 | Repeat on disjoint videos |
| Clean seed 0 vs. clean seed 1 | 73.98 | Finite-sample baseline |
| Clean vs. S at severity 5 | 2288.93 | Strong fixed blur |
| Clean vs. ST at severity 5 | 2480.75 | Strong varying blur |

The public comparisons are comparable in scale to the clean baseline. This supports pipeline consistency but cannot prove identical preprocessing. The clean baseline is descriptive. It does not define a significance cutoff.

[Check A code](../experiments/scripts/run_checkA.py) · [Scores](../experiments/result/checkA/stats/checkA.csv) · [Input paths and configuration](../experiments/result/checkA/stats/checkA.json)

## 3.3. Scores by severity

| Metric and condition | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| FID · S | 31.49 | 75.40 | 126.94 | 169.78 | 194.02 |
| FID · ST | 28.64 | 72.19 | 124.69 | 168.13 | 189.28 |
| I3D · S | 306.98 | 892.72 | 1661.00 | 2098.30 | 2288.93 |
| I3D · ST | 416.83 | 1147.03 | 1931.90 | 2338.86 | 2480.75 |
| VideoMAE · S | 73.18 | 151.61 | 284.74 | 428.19 | 501.35 |
| VideoMAE · ST | 256.68 | 550.71 | 911.73 | 1214.21 | 1372.94 |

[Scoring code](../experiments/scripts/run_reproduction.py) · [FID and I3D scores](../experiments/result/reproduction/stats/reproduction.csv) · [Settings](../experiments/result/reproduction/stats/summary.json) · [VideoMAE settings](../experiments/result/reproduction/stats/videomae_seed0.json)

![Frame FID and I3D FVD by severity](../experiments/result/reproduction/stats/reproduction.png)

*Figure 2a in the repository. Left, I3D FVD is higher for ST at all five levels. The dashed line is the clean baseline. Right, FID is slightly lower for ST. Each point comes from one paired sample.*

## 3.4. Table 1 and the frozen control

Average the five unrounded scores separately for S and ST. Compute 100 × (mean ST / mean S − 1) afterward. Frozen has one score per metric and is excluded from both means. Published values come from [Ge et al.](https://arxiv.org/abs/2404.12391).

| Metric | Published S → ST | Published change | Our S → ST | Our change | Frozen |
|---|---:|---:|---:|---:|---:|
| FID | 133.15 → 133.69 | +0.4% | 119.53 → 116.59 | −2.5% | 7.84 |
| I3D FVD | 1460.18 → 1705.27 | +16.8% | 1449.59 → 1663.08 | +14.7% | 907.37 |
| VideoMAE-v2 SSv2 FVD | 277.10 → 868.31 | +213.4% | 287.81 → 861.25 | +199.2% | 796.66 |

[VideoMAE runner](../experiments/scripts/run_videomae.py) · [Blur scores](../experiments/result/reproduction/stats/videomae_seed0.csv) · [Frozen score](../experiments/result/reproduction/stats/videomae_frozen_seed0.csv) · [Frozen config](../experiments/result/reproduction/stats/videomae_frozen_seed0.json)

Both video encoders rank ST above S at each severity. Frozen falls below mean S for I3D and above it for VideoMAE. Compare rankings and relative changes within encoders because feature scales differ.

The small FID change reversed sign and both FVD increases fell short of the published values. The sample is a single draw. The original blur implementation is unspecified and our 128-pixel frames use parameters designed for 224 pixels. These are plausible sources of variation. Check A supports comparable scale but cannot establish identical preprocessing or isolate a cause. Seed 1 is a clean control, so it provides no uncertainty estimate for the blur comparison.

The frozen I3D distance is about 12.3 times the clean baseline, yet it is close to level-2 S (892.72). A low score relative to blurred clips can therefore coexist with a complete absence of motion. [Part B](4_extension.md) keeps the ball moving and varies the acceleration instead.

---

[Overview](README.md) · [0](0_environment.md) · [1](1_paper_settings.md) · [2](2_eval_pipeline.md) · **3** · [4](4_extension.md) · [5](5_further_extension.md)
