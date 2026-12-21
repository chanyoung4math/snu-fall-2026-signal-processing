# 2. Evaluation Pipeline

- Original Code: https://github.com/songweige/content-debiased-fvd
- Forked repository: https://github.com/chanyoung4math/content-debiased-fvd under `project/` and `scripts/`; the authors' code in `cdfvd/` is not modified.
- Design and verification of the evaluation pipeline used in both the reproduction and the extension:
      - feature extraction and FVD computation (`features.py`),
      - sampling of UCF-101 clips (`ucf_clips.py`),
      - spatial-only and spatiotemporal motion blur (`corrupt_ucf.py`),
      - and rendering of projectile motion (`render.py`).
- The settings of the corruptions follow `1_paper_settings.md`. 


| Module | Status |
|---|---|
| `project/features.py` | Implemented and verified (PR #1) |
| `project/ucf_clips.py` | To be implemented |
| `project/corrupt_ucf.py` | To be implemented after the kernel settings are fixed |
| `project/render.py` | To be implemented |

---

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

### Verification (`scripts/test_features.py`)

The test suite first runs numerical checks on the CPU and then compares our implementation with the authors' evaluator on the GPU. The results are written to `outputs/test_features/results.json`.

```bash
CUDA_VISIBLE_DEVICES=<gpu_id> python scripts/test_features.py --seed 42 --device cuda
```

**CPU checks** (passed): the covariance equals `np.cov(..., bias=True)`; FVD(a, a) = 0; a shift of every feature by 2 yields FVD = 4D; a closed-form example with diagonal covariances yields the expected value; the warnings for rank-deficient covariances and complex square roots are raised; invalid inputs are rejected; and features and metadata are restored exactly after saving.

**GPU tests**

| Test | Description | Value | Error | Tolerance | Result |
|---|---|---|---|---|---|
| T1 | FVD between a set of 64 random videos and itself | −1.97 × 10⁻⁵ | 1.97 × 10⁻⁵ (absolute) | 10⁻³ | Pass |
| T2 | Symmetry: FVD(A, B) versus FVD(B, A) | 49.3869 | 2.1 × 10⁻⁹ (relative) | 10⁻⁶ | Pass |
| T3 | Our FVD versus a new instance of the authors' evaluator on the same videos | 49.3869 | 3.1 × 10⁻⁹ (relative) | 10⁻⁴ | Pass |
| T4 | 16 example UCF-101 videos versus the public reference statistics | 3460.67 | 5.8 × 10⁻⁶ (relative to 3460.69) | 10⁻³ | Pass |

T3 shows that our stateless implementation reproduces the authors' FVD to numerical precision. T4 reproduces the value obtained with the authors' evaluator in the smoke test (`0_environment.md`), confirming that video loading, preprocessing, and the reference statistics are handled identically.

**Notes**
- The seed 42 is the default seed of the authors' evaluator and is used only to reproduce the smoke test. The seed 0 in the name of the reference statistics refers to the authors' sampling of the 2,048 reference clips and is unrelated.
- The warnings about rank-deficient covariances are expected, since the tests use 64 and 16 clips for 400-dimensional features.
- torchvision warns that `pts_unit='pts'` may give wrong timestamps. This warning comes from the authors' video loader; since T4 reproduces the authors' value, it does not affect the comparison.

---

## 2.2. Sampling of UCF-101 Clips (`project/ucf_clips.py`)

To be completed.

## 2.3. Motion Blur (`project/corrupt_ucf.py`)

To be completed.

## 2.4. Rendering of Projectile Motion (`project/render.py`)

To be completed.
