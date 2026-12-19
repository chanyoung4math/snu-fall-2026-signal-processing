# 0. Environment Settings

This document records the environment used in the mini-project, the steps taken to set it up, and the checks performed to verify that the FVD pipeline runs correctly on the server. All commands were run on the lab server between 2026-12-18 and 2026-12-19 (KST).

---

## 0.1. Summary

| Item | Status | Result |
|---|---|---|
| Fork of the authors' FVD code | Done | `chanyoung4math/content-debiased-fvd` cloned to the server |
| Conda environment | Done | `cdfvd` (Python 3.10, PyTorch 2.5.1 + CUDA 12.1) |
| I3D smoke test | Passed | FVD(a, a) ≈ 0, FVD(a, b) = 48.93 |
| UCF-101 smoke test | Passed | Public I3D reference statistics loaded; FVD computed on 16 example videos |
| UCF-101 download | Done | 6,932,971,618 bytes, integrity test passed |
| UCF-101 extraction | Done | 13,320 videos in 101 classes |
| `.gitignore` | Done | Datasets, caches, and generated outputs excluded from the repository |

---

## 0.2. Repositories

| Repository | Role | URL |
|---|---|---|
| `content-debiased-fvd` (fork) | Experiment code, built on the FVD implementation of Ge et al. | https://github.com/chanyoung4math/content-debiased-fvd |
| `content-debiased-fvd` (original) | Authors' implementation | https://github.com/songweige/content-debiased-fvd |
| `snu-fall-2026-signal-processing` | Proposal, task list, project scripts, and report | https://github.com/chanyoung4math/snu-fall-2026-signal-processing |

---

## 0.3. Server and Paths

| Item | Value |
|---|---|
| Home directory | `~` = `/data2/chanyoungkim` |
| Disk | `/data2`, 3.5 TB in total, 996 GB available at setup |
| Code | `~/content-debiased-fvd` |
| Dataset | `~/content-debiased-fvd/data_download/UCF-101/` |
| Dataset archive and log | `~/content-debiased-fvd/data_download/UCF101.rar`, `ucf_download.log` |
| I3D checkpoint | `~/content-debiased-fvd/cdfvd/third_party/i3d/i3d_pretrained_400.pt` (downloaded automatically) |
| Public reference statistics | `~/content-debiased-fvd/cdfvd/fvd_stats_cache/i3d_ucf101_2048_res128_len16_skip1_seed0.pkl` (downloaded automatically) |
| Example videos | `~/content-debiased-fvd/example_videos/` |
| GPU selection | `CUDA_VISIBLE_DEVICES=2` (the authors' code uses `cuda:0` by default) |

---

## 0.4. Software Environment

```bash
conda create -n cdfvd python=3.10 -y
conda activate cdfvd

# PyTorch with CUDA 12.1
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

# PyAV, required by torchvision's VideoClips to decode UCF-101 .avi files
conda install -c conda-forge av -y

# Forked FVD code in editable mode
cd ~/content-debiased-fvd
pip install -e .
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

**Notes**
- PyTorch was installed before the forked package because `setup.py` lists `torch` without a version constraint.
- PyAV is not listed in `setup.py` and was installed separately.
- During installation, pip reported dependency conflicts for `qiskit-terra` and `deepxde`. These packages come from the user-level site-packages, are not used in this project, and do not affect the FVD pipeline.

---

## 0.5. Smoke Tests

### 0.5.1. I3D model and FVD computation (`scripts/smoke_test_i3d.py`)

Purpose: verify that the I3D checkpoint is downloaded and that the FVD computation runs end to end.

- Inputs: two sets of 64 random videos, each of shape (16, 128, 128, 3), uint8.
- Results:

| Comparison | FVD | Interpretation |
|---|---|---|
| FVD(a, a) | −1.85 × 10⁻⁵ | Zero up to numerical error of the matrix square root |
| FVD(a, b) | 48.93 | Small positive value for two samples from the same distribution |

- The I3D checkpoint (50.9 MB) was downloaded on the first run.
- A `FutureWarning` from `torch.load(weights_only=False)` appears when loading the official checkpoint and can be ignored.

### 0.5.2. UCF-101 reference statistics and video loading (`scripts/smoke_test_ucf.py`)

Purpose: verify that the public reference statistics can be loaded and that videos can be decoded and preprocessed.

```bash
bash cdfvd/download_example_videos.sh          # 16 example UCF-101 videos
CUDA_VISIBLE_DEVICES=2 python scripts/smoke_test_ucf.py
```

- Reference statistics: `i3d_ucf101_2048_res128_len16_skip1_seed0.pkl` (2,048 features; I3D; 128 × 128; 16 frames; seed 0).
- Generated set: 16 example videos (`n_fake = 16`).
- Result: FVD = 3460.69. The value is large because only 16 videos are used; the test confirms only that the pipeline runs.

---

## 0.6. Dataset: UCF-101

| Item | Value |
|---|---|
| Source | https://www.crcv.ucf.edu/data/UCF101/UCF101.rar |
| Archive size | 6,932,971,618 bytes (6.5 GB) |
| Download | Completed on 2026-12-18 at 19:07:41 (KST); average speed 1.32 MB/s |
| Integrity test | `unrar t UCF101.rar` → `All OK` |
| Extracted size | About 6.5 GB |
| Number of videos | 13,320 `.avi` files |
| Number of classes | 101 |
| File naming | `v_{Class}_g{Group}_c{Clip}.avi` (25 groups per class) |

```bash
cd ~/content-debiased-fvd
mkdir -p data_download && cd data_download
nohup wget --no-check-certificate https://www.crcv.ucf.edu/data/UCF101/UCF101.rar > ucf_download.log 2>&1 &

which unrar || conda install -c conda-forge unrar -y
unrar t UCF101.rar | tail -n 3          # All OK
unrar x UCF101.rar                      # creates UCF-101/
find UCF-101 -name "*.avi" | wc -l      # 13320
ls UCF-101 | wc -l                      # 101
```

**Visual inspection.** GIF previews of the first clip of five classes (ApplyEyeMakeup, Basketball, JumpRope, Skiing, YoYo) were generated with `ffmpeg` at 10 fps and 256-pixel width and saved in `example_videos/preview/`.

---

## 0.7. Repository Hygiene

The following entries were added to `.gitignore` of the fork and committed together with the smoke tests ("Add smoke tests and ignore dataset/cache folders").

```
data_download/
outputs/
example_videos/
**/fvd_stats_cache/
*.rar
*.npy
*.pkl
```

- `**/fvd_stats_cache/` is needed because the original pattern `fvd_stats_cache/*` only matches a folder at the repository root, whereas the cache is created at `cdfvd/fvd_stats_cache/`.
- `example_videos/` is excluded as a whole because the data loader writes `metadata_16.pkl` into it.

---

## 0.8. Known Issues of the Authors' Code

These behaviors were found while reading the code and are handled in our evaluation pipeline (`2_eval_pipeline.md`).

| Issue | Consequence | Our handling |
|---|---|---|
| `compute_fvd` and `add_*_stats` accumulate features across calls, and features beyond `n_fake` (default 2,048) are discarded without warning | Successive conditions can be mixed or ignored | Features are extracted and stored per set; FVD is computed from the stored features |
| When fewer videos than `n_fake` are available, the loader resamples videos | Duplicated videos in a set | `n_fake` is set to `'full'` or to the exact number of videos |
| `setup.py` lists only the top-level package `cdfvd` | A non-editable install may miss subpackages | The package is installed in editable mode |
| Covariance is normalized by $1/N$ (`FeatureStats.get_mean_cov`) | Same as Eq. (1) of the paper | No change needed |
