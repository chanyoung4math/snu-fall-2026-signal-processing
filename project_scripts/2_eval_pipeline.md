# 2. From clips to distances

The same distance calculation underlies both experiments. Each row below identifies the sampling unit and the role of the seed. Paths are relative to [experiments](../experiments/).

| Comparison | Reference | Evaluation set | Randomness |
|---|---|---|---|
| Check A | Public statistics or clean seed 0 | Clean draws or strong blur | [Seed 0](../experiments/result/ucf101_clean/data/clips_seed0.json) and [disjoint seed 1](../experiments/result/ucf101_clean/data/clips_seed1.json) |
| Table 1 | 2,048 clean seed 0 clips | 10 blur sets and one frozen set | Same videos in each condition |
| Table 2 | 1,024 clean clips per scene and seed | Five acceleration levels and blur | Independent reference stream, shared states across conditions |

For each UCF video, [the sampler](../experiments/project/ucf_clips.py) chooses a valid clip using Python's seeded random generator. NumPy selects eligible videos without replacement. The [seed 1 cache](../experiments/project/ucf_clips.md) also supplies the two fixed background images.

## 2.1. Feature Extraction and FVD (`project/features.py`)

### Design

The authors' evaluator (`cdfvd.fvd.cdfvd`) accumulates features across calls and silently discards features beyond `n_fake` (2,048 by default), and its loader resamples videos when fewer than `n_fake` are available. To avoid these behaviors, our module is stateless: features are extracted independently for each set, stored on disk, and FVD is computed from the stored features. Only the model loading and preprocessing functions of the authors' code are reused.

| Function | Input → Output | Description |
|---|---|---|
| `load_i3d(device)` | → model | Pretrained I3D (Kinetics-400) in float32 evaluation mode, loaded with `load_i3d_model` |
| `extract_i3d(videos, model, batch_size=16)` | `(B, T, H, W, 3)` uint8 → `(B, 400)` float32 | Bilinear resizing to 224 × 224 and scaling to [−1, 1] (`preprocess_i3d`), then the I3D logits without gradients |
| `save_features(path, feats, meta)` / `load_features(path)` | ↔ `.npy` + `.json` | The metadata must contain the model, resolution, number of frames, number of clips, seed, and inputs; the number of clips must match the features |
| `mean_cov(feats)` | `(N, D)` → `(μ, Σ)` | Mean and covariance in float64, with covariance normalized by 1/N as in `FeatureStats.get_mean_cov` and Eq. (1) of the paper; warns if N < D |
| `frechet_distance(μ₁, Σ₁, μ₂, Σ₂)` | → float | ‖μ₁ − μ₂‖² + Tr(Σ₁ + Σ₂ − 2(Σ₁Σ₂)^{1/2}), with `scipy.linalg.sqrtm` and its real part; warns if the imaginary part exceeds 10⁻³ |
| `fvd(feats_a, feats_b)` | → float | FVD between two feature sets |
| `fvd_vs_stats(feats, pkl_path)` | → float | FVD between a feature set and the public reference statistics |

### Feature extractors

[Frame FID](../experiments/project/frame_fid.py) uses Clean-FID's Inception features and `fid_from_feats` on 32,768 frames per set. [VideoMAE-v2](../experiments/scripts/run_videomae.py) yields one 1,408-dimensional SSv2 feature per video. Both video encoders use the population covariance above. Between-seed uncertainty in Table 2 uses the sample standard deviation with denominator n − 1.

### Verification (`scripts/test_features.py`)

The test suite first runs numerical checks on the CPU and then compares our implementation with the authors' evaluator on the GPU. The default CPU report is `result/test_features/stats/results.json`. The command below writes `result/test_features_gpu/stats/results.json`.

For the GPU checks, first prepare the [example videos and public statistics](../experiments/project/README.md) in an isolated worktree. Use a separate output directory for the GPU run.

```bash
CUDA_VISIBLE_DEVICES=0 python scripts/test_features.py --seed 42 --device cuda --out result/test_features_gpu
```

**CPU checks** (passed): the covariance equals `np.cov(..., bias=True)`; FVD(a, a) = 0; a shift of every feature by 2 yields FVD = 4D; a closed-form example with diagonal covariances yields the expected value; the warnings for rank-deficient covariances and complex square roots are raised; invalid inputs are rejected; and features and metadata are restored exactly after saving.

**Recorded GPU tests**

| Test | Description | Value | Error | Tolerance | Result |
|---|---|---|---|---|---|
| T1 | FVD between a set of 64 random videos and itself | −1.97 × 10⁻⁵ | 1.97 × 10⁻⁵ (absolute) | 10⁻³ | Pass |
| T2 | Symmetry: FVD(A, B) versus FVD(B, A) | 49.3869 | 2.1 × 10⁻⁹ (relative) | 10⁻⁶ | Pass |
| T3 | Our FVD versus a new instance of the authors' evaluator on the same videos | 49.3869 | 3.1 × 10⁻⁹ (relative) | 10⁻⁴ | Pass |
| T4 | 16 example UCF-101 videos versus the public reference statistics | 3460.67 | 5.8 × 10⁻⁶ (relative to 3460.69) | 10⁻³ | Pass |

T3 checks agreement on the same random inputs. T4 checks the example-video path. Neither establishes that different draws of 2,048 real videos will have identical features. The tiny negative self-distance is numerical error within tolerance. Fewer clips than feature dimensions can produce rank-deficient covariances.

## 2.2. Sampling of UCF-101 Clips (`project/ucf_clips.py`)

[Sampling code](../experiments/project/ucf_clips.py) draws 2,048 distinct videos per seed and one 16-frame 128 × 128 clip per video. Seed 1 excludes the seed 0 manifest. Check A compares both clean sets with the public statistics and with each other. All Table 1 perturbations use seed 0.

## 2.3. Motion Blur (`project/corrupt_ucf.py`)

[Corruption code](../experiments/project/corrupt_ucf.py) uses radius/σ pairs (10, 3), (15, 5), (15, 8), (15, 12), (20, 15). Angles are uniform from −45° to 45°, once per clip for S or per frame for ST. [Frozen clips](../experiments/project/make_frozen.py) repeat frame zero. Compute clean-mode FID on all frames and compare video features with I3D and VideoMAE-v2 SSv2. See [Part A](3_reproduction.md).

## 2.4. Rendering of Projectile Motion (`project/render.py`)

[Rendering](../experiments/project/render.py) pairs initial conditions across five α levels and blur, with an independent clean reference per run. [Scoring](../experiments/scripts/run_extension.py) aggregates 1,024-clip comparisons over five Simple and three Tennis and Asphalt seeds each. Use [Part B](4_extension.md) for the equations and [the run guide](../experiments/README.md) for the α = 4 completion pass.

---

[Overview](README.md) · [0](0_environment.md) · [1](1_paper_settings.md) · **2** · [3](3_reproduction.md) · [4](4_extension.md) · [5](5_further_extension.md)
