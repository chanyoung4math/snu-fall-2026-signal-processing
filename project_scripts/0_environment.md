# 0. Environment Settings

This document describes the software environment of the mini-project and the checks used to verify that the FVD pipeline runs correctly. All experiments are run on a Linux machine with a single NVIDIA GPU.

---

## 0.1. Summary

| Item | Result |
|---|---|
| FVD code | Fork of the authors' implementation (Ge et al., CVPR 2024) |
| Conda environment | `cdfvd` (Python 3.10, PyTorch 2.5.1 with CUDA 12.1) |
| I3D smoke test | Passed: FVD(a, a) ≈ 0, FVD(a, b) = 48.93 |
| UCF-101 smoke test | Passed: public I3D reference statistics loaded; FVD computed on 16 example videos |
| UCF-101 | Downloaded, integrity test passed, 13,320 videos in 101 classes |

---

## 0.2. Repositories

| Repository | Role | URL |
|---|---|---|
| `content-debiased-fvd` (fork) | Experiment code, built on the FVD implementation of Ge et al. | https://github.com/chanyoung4math/content-debiased-fvd |
| `content-debiased-fvd` (original) | Authors' implementation | https://github.com/songweige/content-debiased-fvd |
| `snu-fall-2026-signal-processing` | Proposal, task list, project scripts, and report | https://github.com/chanyoung4math/snu-fall-2026-signal-processing |

---

## 0.3. Directory Layout

All paths are relative to the root of the forked repository.

| Item | Location |
|---|---|
| Code | repository root (`cdfvd/`, `project/`, `scripts/`) |
| Dataset | `data_download/UCF-101/` (excluded from the repository) |
| Pretrained checkpoints | downloaded automatically into `cdfvd/third_party/` on first use |
| Public reference statistics | downloaded automatically into `cdfvd/fvd_stats_cache/` on first use |
| Example videos | `example_videos/` (excluded from the repository) |

---

## 0.4. Software Environment

```bash
conda create -n cdfvd python=3.10 -y
conda activate cdfvd

# PyTorch (choose the CUDA version that matches the machine)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

# PyAV, required by torchvision's VideoClips to decode UCF-101 .avi files
conda install -c conda-forge av -y

# Forked FVD code in editable mode
git clone https://github.com/chanyoung4math/content-debiased-fvd.git
cd content-debiased-fvd
pip install -e .

# Motion blur for the reproduction experiment
pip install imagecorruptions==1.1.2
```

| Package | Version |
|---|---|
| Python | 3.10 |
| PyTorch | 2.5.1+cu121 |
| torchvision | 0.20.1+cu121 |
| PyAV | 16.0.1 |
| NumPy | 2.2.6 |
| SciPy | 1.15.3 |
| einops | 0.8.2 |
| cd-fvd | 0.1.0 (editable install of the fork) |
| imagecorruptions | 1.1.2 (motion blur, `3_reproduction.md`) |
| setuptools | 80.9.0 |

**Notes**
- PyTorch is installed before the forked package because `setup.py` lists `torch` without a version constraint.
- PyAV is not listed in `setup.py` and is installed separately.
- The package is installed in editable mode because `setup.py` lists only the top-level package `cdfvd`, so a non-editable install may omit its subpackages.

---

## 0.5. Smoke Tests

GPU selection: the authors' code uses `cuda:0`; a specific GPU is selected with `CUDA_VISIBLE_DEVICES=<gpu_id>`.

### 0.5.1. I3D model and FVD computation

```bash
python scripts/smoke_test_i3d.py
```

Two sets of 64 random videos of shape (16, 128, 128, 3) are compared. The I3D checkpoint (50.9 MB) is downloaded on the first run.

| Comparison | FVD | Interpretation |
|---|---|---|
| FVD(a, a) | −1.85 × 10⁻⁵ | Zero up to the numerical error of the matrix square root |
| FVD(a, b) | 48.93 | Small positive value for two samples from the same distribution |

### 0.5.2. UCF-101 reference statistics and video loading

```bash
bash cdfvd/download_example_videos.sh      # 16 example UCF-101 videos
python scripts/smoke_test_ucf.py
```

- Reference statistics: `i3d_ucf101_2048_res128_len16_skip1_seed0.pkl` (2,048 clips; I3D; 128 × 128; 16 frames; seed 0).
- Generated set: the 16 example videos.
- Result: FVD = 3460.69. The value is large because only 16 videos are used; the test confirms only that video decoding, preprocessing, and the reference statistics work.

---

## 0.6. Dataset: UCF-101

| Item | Value |
|---|---|
| Source | https://www.crcv.ucf.edu/data/UCF101/UCF101.rar |
| Archive size | 6,932,971,618 bytes (6.5 GB) |
| Extracted size | About 6.5 GB |
| Number of videos | 13,320 `.avi` files |
| Number of classes | 101 |
| File naming | `v_{Class}_g{Group}_c{Clip}.avi` (25 groups per class) |

```bash
mkdir -p data_download && cd data_download
wget --no-check-certificate https://www.crcv.ucf.edu/data/UCF101/UCF101.rar

unrar t UCF101.rar | tail -n 3          # integrity test: All OK
unrar x UCF101.rar                      # creates UCF-101/
find UCF-101 -name "*.avi" | wc -l      # 13320
ls UCF-101 | wc -l                      # 101
```

`unrar` can be installed with `conda install -c conda-forge unrar`.

---

## 0.7. Excluded Files

Datasets, caches, and generated outputs are excluded from the repository by `.gitignore`.

```
data_download/
outputs/
example_videos/
**/fvd_stats_cache/
*.rar
*.npy
*.pkl
```

---

## 0.8. Known Issues of the Authors' Code

These behaviors are handled in our evaluation pipeline (`2_eval_pipeline.md`).

| Issue | Consequence | Our handling |
|---|---|---|
| `compute_fvd` and `add_*_stats` accumulate features across calls, and features beyond `n_fake` (default 2,048) are discarded without warning | Successive conditions can be mixed or ignored | Features are extracted and stored per set; FVD is computed from the stored features |
| When fewer videos than `n_fake` are available, the loader resamples videos | Duplicated videos in a set | `n_fake` is set to `'full'` or to the exact number of videos |
| Covariance is normalized by $1/N$ (`FeatureStats.get_mean_cov`) | Same as Eq. (1) of the paper | No change needed |
