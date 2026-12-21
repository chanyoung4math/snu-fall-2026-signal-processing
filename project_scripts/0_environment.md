# 0. Environment and inputs

Use the [installation and execution guide](../experiments/README.md) for commands. The course repository includes the evaluation code under `experiments/`. Install that copy in editable mode to use the same scripts as the report.

## Choose a starting point

| Goal | Required inputs | Where to start |
|---|---|---|
| Check the published CSVs | Python 3.10 standard library | [Folder overview](README.md) |
| Rebuild the two graphs | Published CSVs and [dependencies](../experiments/requirements.txt) | [Plot command](README.md) |
| Test rendering on CPU | [Basketball image](../experiments/assets/basketball.png), installed packages | Run guide, sections 1–2 |
| Recompute Table 1 | UCF-101, public I3D statistics, Inception, I3D and VideoMAE-v2 weights | Run guide, sections 1–5 |
| Recompute Table 2 | Seed 1 UCF cache for backgrounds, basketball image and I3D weights | Run guide, sections 1–3 and 6 |

## Recorded environment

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
| Clean-FID | 0.1.35 |
| setuptools | 80.9.0 |

The report estimates about five GPU-hours on one NVIDIA RTX A6000. All networks ran in inference mode. This estimate covers the project and is not a timing guarantee for another machine.

## Data layout and isolation

Keep the original checkout for inspection. The [run guide](../experiments/README.md) creates a detached worktree, moves its copy of `result/` to `published-result/` and starts a fresh `result/`. This avoids collisions with JSON sidecars and previews. Check A can overwrite its outputs, and VideoMAE can reuse a completed run with `--resume`.

All paths below are relative to that worktree's `experiments/` directory.

- Extract [UCF-101](https://www.crcv.ucf.edu/data/UCF101/UCF101.rar) under `data_download/UCF-101/<class>/*.avi`. The full dataset contains 13,320 videos in 101 classes.
- Keep `.npy` arrays and their matching JSON metadata together. See [storage and provenance](../experiments/project/STORAGE.md). The repository includes the published CSVs, configurations and selected previews. Full video caches and feature arrays are generated locally.
- The clean and corrupted UCF arrays occupy about 19.5 GiB together. The renderer separately checks for about 17 GiB free. Allow space for the dataset, models and other caches as well.

## Diagnostics

Run these from the isolated `experiments/` directory after installation.

```bash
python scripts/test_features.py --cpu-only --seed 42
python scripts/test_render.py --seed 0
```

Inspect `result/test_features/stats/results.json` for the CPU test status. The renderer checks dynamics, bounds, shared initial states, repeatability and subpixel motion. GPU agreement checks require additional inputs described in the [pipeline](2_eval_pipeline.md).

---

[Overview](README.md) · **0** · [1](1_paper_settings.md) · [2](2_eval_pipeline.md) · [3](3_reproduction.md) · [4](4_extension.md) · [5](5_further_extension.md)
