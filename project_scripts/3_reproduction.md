# 3. Part A: Reproduction of the Content Bias in FVD

This part reproduces the UCF-101 motion blur experiment of Ge et al.
- [1, Table 1] and adds a simple check inspired by their frozen-video experiment [1, Table 2].
- The paper settings and our choices for settings not reported in the paper are described in `1_paper_settings.md`; the code is described in `2_eval_pipeline.md`.

[Run guide](../experiments/README.md) · [Check A](../experiments/result/checkA/stats/checkA.csv) · [Table 1 results](../experiments/result/reproduction/stats/) · [Paper settings](1_paper_settings.md)

Paths below start in `experiments/`. References to Table 2 of Ge et al. concern their resampling experiment. Table 2 of our report concerns projectile motion.

## 3.1. Reproduction Target and Method

### Target

We reproduce the UCF-101 column of Table 1 of [1] (motion blur; the same values appear in the Motion Blur row of Table 5).

| Metric | Spatial-only (S) | Spatiotemporal (ST) | Change |
|---|---|---|---|
| FID | 133.15 | 133.69 | +0.4% |
| FVD (I3D) | 1460.18 | 1705.27 | +16.8% |

The claim to reproduce is the pattern rather than the exact values: from S to ST, the frame-level FID remains almost unchanged, while the I3D-based FVD increases only moderately. Differences in absolute values are explained with the settings listed in `1_paper_settings.md`.

### Method

**Motion blur**

- Ge et al. use conventional image distortion methods [27, 94], one of which is motion blur, which averages image pixels along a specific direction of motion [1, Sec. 3].
- **Spatial-only (S).** The same distortion is applied to every frame, so that frame quality drops uniformly over time [1, Sec. 3].
- **Spatiotemporal (ST).** A blur kernel is sampled randomly for each frame, which introduces temporal inconsistency while keeping a similar frame quality [1, Sec. 3, Fig. 3].
- The distortion is applied at five predefined corruption levels following [27], and the scores are averaged [1, Sec. 3; App. A].
- The paper does not report the blur parameters, the blur direction, or the implementation, and the released code does not include the distortion code. We therefore set them as follows.
  1) **Implementation.** We use `imagecorruptions`, a NumPy re-implementation of the ImageNet-C corruptions [27] (https://github.com/bethgelab/imagecorruptions).
  2) **Levels.** (radius, sigma) = (10, 3), (15, 5), (15, 8), (15, 12), (20, 15), the ImageNet-C values.
  3) **Direction.** The angle is drawn uniformly from [−45°, 45°], once per clip for S and once per frame for ST. The sampled angles are recorded in the `.json` sidecar.
  4) **Resolution.** The parameters are applied at 128 × 128 without rescaling. They were defined for 224 × 224 images, so the blur is relatively stronger here and absolute values may be higher than in [1]. We therefore compare the relative change from S to ST.

| Item | Setting | Source |
|---|---|---|
| Clips | 2,048 clean UCF-101 clips, 16 frames, 128 × 128 (`result/ucf101_clean/data/clips_seed0`) | [1, App. A]; frame count is our choice |
| Corruption | Motion blur at five severity levels | [1, Sec. 3]; methods from [27, 94], levels from [27] |
| Blur implementation | `imagecorruptions`; angle U[−45°, 45°], per clip (S) or per frame (ST) | Our choice, following [27] |
| Reference set | The same clips without corruption (paired) | [1, Sec. 3]: "with respect to the original videos" |
| FVD | I3D logits, Fréchet distance with 1/N covariance (`project/features.py`) | [1, Eq. (1)] |
| FID | Frame-level, Clean-FID, all 16 frames per clip (32,768 frames per set) | [1, Sec. 3], [48]; frame count is our choice |
| Aggregation | Scores at the five levels are averaged; the change is (ST − S) / S on the averages | [1, Sec. 3] |
| Seeds | One seed (seed 0) first; three seeds if time permits | Our choice |


> [27] D. Hendrycks and T. Dietterich. Benchmarking neural network robustness to common corruptions and perturbations. In ICLR, 2019.

> [94] R. Zhang, P. Isola, A. A. Efros, E. Shechtman, and O. Wang. The unreasonable effectiveness of deep features as a perceptual metric. In CVPR, 2018.
---

## 3.2. Check A: Reference Statistics and Measurement Reliability

Before Experiment 1, we verify that our FVD measurements can be trusted. All comparisons use 2,048 clips per set, following the recommendation to compare sets of equal size [L23, p. 20].

| Check | Comparison | Purpose |
|---|---|---|
| A-1 | Our clean features (seed 0 and seed 1) vs. the public reference statistics of [1] (`i3d_ucf101_2048_res128_len16_skip1_seed0.pkl`) | Whether our pipeline (decoding, resizing, cropping, frame count) matches that of the authors. The clip sets differ, so a value close to A-2 indicates agreement |
| A-2 | Clean seed 0 vs. clean seed 1 (disjoint videos) | FVD between two samples of the same distribution, used as the noise baseline |
| A-3 | Severity-5 S and ST blur vs. clean seed 0 | Whether FVD clearly responds to strong corruption, relative to A-2. Run after Experiment 1 |

Outputs: `result/ucf101_clean/latent/i3d_clean_seed{0,1}.npy` and `result/checkA/stats/checkA.csv`.

```bash
CUDA_VISIBLE_DEVICES=0 python -m project.extract_latents \
    --input result/ucf101_clean/data/clips_seed0.npy --out result/ucf101_clean/latent/i3d_clean_seed0
CUDA_VISIBLE_DEVICES=0 python -m project.extract_latents \
    --input result/ucf101_clean/data/clips_seed1.npy --out result/ucf101_clean/latent/i3d_clean_seed1
python scripts/run_checkA.py --out result/checkA/diagnostic        # A-3 is filled in when the severity-5 features exist
```

**Results**

| Check | FVD | Ratio to A-2 |
|---|---|---|
| A-1, seed 0 | 63.57 | 0.86 |
| A-1, seed 1 | 65.17 | 0.88 |
| A-2 | 73.98 | 1 |
| A-3, S severity 5 | 2288.93 | 30.9 |
| A-3, ST severity 5 | 2480.75 | 33.5 |

- **A-1.** The distance between our clean sets and the public reference statistics (63.6 and 65.2) is smaller than the distance between our two disjoint clean sets (74.0). Our pipeline is therefore consistent with that of the authors, up to sampling noise.
- **A-1 is not zero** because the public statistics are computed from a different sample of 2,048 UCF-101 clips.
- **A-2.** Two samples of the same distribution differ by an FVD of about 74 at this sample size. This descriptive control does not define a statistical significance threshold. For comparison, the published change from S to ST is about 245 (1460.18 to 1705.27).
- **A-3.** Strong blur raises FVD to about 31–34 times the noise baseline, so FVD clearly responds to strong corruption.

---

## 3.3. Experiment 1: Spatial-only and Spatiotemporal Motion Blur

Each of the ten corrupted sets (S and ST at five levels) is compared with the clean set by FVD and FID.

| Step | Output |
|---|---|
| Corrupt the clean clips (`project/corrupt_ucf.py`) | `result/reproduction/data/{S,ST}_sev{1-5}_seed0.npy` with the sampled blur angles |
| Extract I3D features (`project/extract_latents.py`) | `result/reproduction/latent/i3d_{S,ST}_sev{1-5}_seed0.npy` |
| Compute FVD and FID (`scripts/run_reproduction.py`) | `result/reproduction/stats/` |

**Results** (seed 0; FID uses Clean-FID on all 16 frames; statistics in `result/reproduction/stats/`)

| Metric | Distortion | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 | Average | Published |
|---|---|---|---|---|---|---|---|---|
| FID | S | 31.49 | 75.40 | 126.94 | 169.78 | 194.02 | 119.53 | 133.15 |
| FID | ST | 28.64 | 72.19 | 124.69 | 168.13 | 189.28 | 116.59 (−2.5%) | 133.69 (+0.4%) |
| FVD | S | 306.98 | 892.72 | 1661.00 | 2098.30 | 2288.93 | 1449.59 | 1460.18 |
| FVD | ST | 416.83 | 1147.03 | 1931.90 | 2338.86 | 2480.75 | 1663.08 (+14.7%) | 1705.27 (+16.8%) |
| FVD | ST vs. S per level | +35.8% | +28.5% | +16.3% | +11.5% | +8.4% | | |

- **The pattern is reproduced.** From S to ST, FID changes by only −2.5%, while FVD increases by 14.7% (published: +0.4% and +16.8%).
- **Absolute values are close.** The average FVD of S differs from the published value by 0.7%, and that of FID by about 10%.
- **The relative change shrinks with severity** (from +35.8% at level 1 to +8.4% at level 5): when frames are strongly degraded, frame quality dominates FVD and temporal inconsistency contributes relatively less.

---

## 3.4. Frozen-Clip Check (inspired by Table 2)

### Why we do not reproduce Table 2

Table 2 of [1] shows that videos without motion can obtain a low FVD [L23, pp. 20–21]. Reproducing it requires pretrained video generative models (DIGAN, TATS, PVDM) trained on UCF-101, generating thousands of videos with each, and the resampling procedure that minimizes FVD (FVD*). Within the time and compute budget of this project, this is not feasible.

### What we do instead

We test the same idea on real clips. A **frozen clip** is made by repeating the first frame of a clean clip 16 times, which removes all motion while keeping frame quality. We compute the FVD between the clean set and the frozen set, and compare it with the FVD of the blurred sets in Experiment 1 and with the noise baseline of Check A-2.

| | Table 2 of [1] | Our check |
|---|---|---|
| Videos | Generated by pretrained models | The clean UCF-101 clips of Experiment 1 |
| Removing motion | Frozen generated videos | First frame repeated 16 times |
| Comparison | FVD vs. FVD (w/o motion) vs. FVD* | FVD(clean, frozen) alongside FVD(clean, S/ST blur) and A-2 |
| Cost | Three generative models, generation, resampling | A few lines of code and a few minutes of computation |

This check is **not** a reproduction of Table 2, and we report it as a check inspired by it.

### Connection to Part B

Together with Part B, this check places three kinds of degradation on the same FVD axis:

| Video | Frame quality | Motion |
|---|---|---|
| Frozen clip | Unchanged | Absent |
| Physical error (Part B) | Unchanged | Present but physically incorrect |
| Motion blur (S / ST) | Degraded | Correct (S) or temporally inconsistent (ST) |

Outputs: `result/reproduction/data/frozen_seed0.npy`, `result/reproduction/latent/i3d_frozen_seed0.npy`, and a row `frozen` in the statistics of Experiment 1.

**Results**

| Set | FID vs. clean | FVD vs. clean | FVD ratio to A-2 |
|---|---|---|---|
| Frozen | 7.84 | 907.37 | 12.3 |
| S, average over levels | 119.53 | 1449.59 | 19.6 |
| ST, average over levels | 116.59 | 1663.08 | 22.5 |
| S, level 2 (for comparison) | 75.40 | 892.72 | 12.1 |

- **FVD detects the absence of motion.** The frozen set lies about 12 times above the noise baseline, while its frames are almost indistinguishable from real frames (FID 7.84).
- **The penalty is moderate.** Removing all motion costs about as much FVD as a level-2 spatial blur (907 vs. 893), even though the frames of the frozen set are much closer to real frames (FID 7.8 vs. 75.4). This is consistent with the statement that FVD rewards sharp frames more than motion [L23, p. 24].

---

## 3.5. Feature-extractor ablation and discrepancies

On identical seed 0 inputs, average each blur mode across five severities before computing the percentage change. The published columns come from Ge et al. [1]. Frozen is our first-frame control.

| Metric | Published S → ST | Published change | Our S → ST | Our change | Frozen |
|---|---:|---:|---:|---:|---:|
| FID | 133.15 → 133.69 | +0.4% | 119.53 → 116.59 | −2.5% | 7.84 |
| I3D FVD | 1460.18 → 1705.27 | +16.8% | 1449.59 → 1663.08 | +14.7% | 907.37 |
| VideoMAE-v2 SSv2 FVD | 277.10 → 868.31 | +213.4% | 287.81 → 861.25 | +199.2% | 796.66 |

[VideoMAE runner](../experiments/scripts/run_videomae.py) · [Blur scores](../experiments/result/reproduction/stats/videomae_seed0.csv) · [Frozen score](../experiments/result/reproduction/stats/videomae_frozen_seed0.csv) · [Frozen config](../experiments/result/reproduction/stats/videomae_frozen_seed0.json)

Both video encoders rank ST above S at each severity. Frozen falls below mean S for I3D and above it for VideoMAE. Compare rankings and relative changes within encoders because feature scales differ.

The small FID change reversed sign and both FVD increases fell short of the published values. The sample is a single draw. The original blur implementation is unspecified and our 128-pixel frames use parameters designed for 224 pixels. These are plausible sources of variation. Check A supports comparable scale but cannot establish identical preprocessing or isolate a cause. Seed 1 is a clean control, so it provides no uncertainty estimate for the blur comparison.

## References

[L23] S. Y. Chun, Lecture 23 — Video diffusion models. *430.758 Topics in Signal Processing: Generative Diffusion Models*, Seoul National University, Fall 2026.

[1] S. Ge, A. Mahapatra, G. Parmar, J.-Y. Zhu, and J.-B. Huang. On the content bias in Fréchet video distance. In *CVPR*, 2024. arXiv:2404.12391.

[27] D. Hendrycks and T. Dietterich. Benchmarking neural network robustness to common corruptions and perturbations. In *ICLR*, 2019. (Reference number as in [1].)

[48] G. Parmar, R. Zhang, and J.-Y. Zhu. On aliased resizing and surprising subtleties in GAN evaluation. In *CVPR*, 2022. (Reference number as in [1].)
