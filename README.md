# Quantifying FVD Sensitivity to Physical Plausibility in Controlled Projectile Motion

**[Final report (PDF, 4 pages)](project_report_ChanyoungKim.pdf)** · Chanyoung Kim · Seoul National University · Fall 2026 · 430.758 Topics in Signal Processing (Diffusion Models) · Track E

## Research question and findings

Does Fréchet Video Distance (FVD) increase as a smooth trajectory departs from constant gravity? We varied vertical acceleration while holding appearance and trajectory endpoints fixed.

**I3D FVD ranked the five error levels correctly in all 11 background–seed runs.** Yet a one-pixel Gaussian blur on physically correct motion produced a higher mean FVD than the largest acceleration error on Simple and Asphalt. Tennis reversed that comparison. The ordering holds within these controlled scenes. A score alone cannot identify the cause of a mismatch.

## Report-to-code mapping

| Report item | Implementation | Recorded results and settings |
|---|---|---|
| Table 1 · frame FID and I3D | [Motion blur](experiments/project/corrupt_ucf.py) · [Scoring](experiments/scripts/run_reproduction.py) | [Per severity](experiments/result/reproduction/stats/reproduction.csv) · [Means](experiments/result/reproduction/stats/summary.csv) · [Config](experiments/result/reproduction/stats/summary.json) |
| Table 1 · VideoMAE-v2 | [SSv2 model and scoring](experiments/scripts/run_videomae.py) | [S and ST](experiments/result/reproduction/stats/videomae_seed0.csv) · [Frozen](experiments/result/reproduction/stats/videomae_frozen_seed0.csv) · [Config](experiments/result/reproduction/stats/videomae_seed0.json) |
| Check A · UCF-101 controls | [Checks](experiments/scripts/run_checkA.py) | [Scores](experiments/result/checkA/stats/checkA.csv) · [Inputs](experiments/result/checkA/stats/checkA.json) |
| Table 2 · projectile motion | [Renderer](experiments/project/render.py) · [Aggregation](experiments/scripts/run_extension.py) | [Per seed](experiments/result/extension/stats/all_seeds/extension.csv) · [Means and SDs](experiments/result/extension/stats/all_seeds/summary.csv) · [Config](experiments/result/extension/stats/all_seeds/summary.json) |

## Results

### Table 1 · UCF-101 reproduction

Seed 0 selects 2,048 distinct videos, one 16-frame 128 × 128 clip each. S uses a fixed motion blur within each clip. ST resamples blur parameters per frame. Both columns average severities 1–5. Change is 100 × (ST/S − 1) before rounding. Frozen repeats the first frame 16 times.

| Metric | S | ST | Change | Frozen |
|---|---:|---:|---:|---:|
| FID (all frames) | 119.53 | 116.59 | −2.5% | 7.84 |
| FVD (I3D) | 1449.59 | 1663.08 | +14.7% | 907.37 |
| FVD (VideoMAE-v2, SSv2) | 287.81 | 861.25 | +199.2% | 796.66 |

Check A gives an I3D FVD of **73.98** between clean sets sampled with seeds 0 and 1. For the paired blur test, VideoMAE-v2 shows a much larger relative response to temporal inconsistency than I3D.

### Table 2 · Controlled acceleration errors

Each set contains 1,024 clips of 16 frames at 128 × 128. Entries are mean I3D FVD ± sample SD across seeds. Each comparison uses a clean reference set. α = 0 measures clean sampling variation. Blur applies Gaussian smoothing (σ = 1 px) at α = 0.

| Background | Seeds | α = 0 | 0.25 | 0.5 | 1 | 4 | Blur |
|---|---|---:|---:|---:|---:|---:|---:|
| Simple | 0–4 | 1.05 ± 0.11 | 3.52 ± 0.28 | 10.03 ± 0.53 | 31.55 ± 1.10 | 295.33 ± 2.04 | **438.77 ± 5.79** |
| Tennis | 0–2 | 5.66 ± 0.78 | 14.60 ± 4.92 | 38.51 ± 7.91 | 118.77 ± 14.51 | **1438.13 ± 53.59** | 1143.52 ± 7.38 |
| Asphalt | 0–2 | 4.47 ± 0.62 | 21.99 ± 9.52 | 75.55 ± 15.83 | 257.35 ± 21.37 | 1646.33 ± 32.62 | **2136.50 ± 57.80** |

For the report's multipliers, divide each unrounded mean by the same background's α = 0 mean. Use `stats/all_seeds/` for Table 2. The earlier parent directory includes α = 4 only for seed 0.

## Rendered examples and plots

Seed 0, clip 0. Follow the ball near mid-flight to see how the trajectories separate.

| Environment | Preview |
|:---:|:---:|
| Simple | ![Simple](experiments/result/extension/data/preview/simple_seed0/clip0.gif) |
| Tennis | ![Tennis](experiments/result/extension/data/preview/tennis_seed0/clip0.gif) |
| Asphalt | ![Asphalt](experiments/result/extension/data/preview/asphalt_seed0/clip0.gif) |

| Experiment | Result |
|:---:|:---:|
| Reproduction (UCF-101 blur severity) | ![Reproduction](experiments/result/reproduction/stats/reproduction.png) |
| Extension (projectile motion, α ≤ 1) | ![Extension](experiments/result/extension/stats/all_seeds/extension.png) |

## Reproduction

Start with [environment setup](project_scripts/0_environment.md), [paper settings](project_scripts/1_paper_settings.md), [evaluation pipeline](project_scripts/2_eval_pipeline.md) and [storage layout](experiments/project/STORAGE.md). Run the commands below from `experiments/` after preparing the required data, weights and features. Large clip and latent arrays are stored separately.

Use a separate working copy for generation. Move existing preview folders and VideoMAE output CSV/JSON pairs aside there before regenerating them. The scripts protect existing outputs. The scoring commands below use fresh output directories.

| Target | Command |
|---|---|
| Check A after clean and severity-5 feature extraction | `python scripts/run_checkA.py --out result/checkA/rerun` |
| Table 1 and severity plot | `python scripts/run_reproduction.py --seed 0 --out result/reproduction/rerun` |
| Table 1 VideoMAE-v2 including frozen clips | `python scripts/run_videomae.py --seed 0 --include-frozen --resume` |
| Render previews (Tennis and Asphalt require the seed 1 UCF cache) | `python -m project.render --preview --dataset all --seed 0` |
| Generate Table 2 features, including remaining α = 4 seeds | `python -m project.render --full && python -m project.render --full --complete-alpha4` |
| Table 2 and trajectory error plot | `python scripts/run_extension.py --all-alpha4 --out result/extension/rerun` |

See the [reproduction notes](project_scripts/3_reproduction.md) and [extension design](project_scripts/4_extension.md) for intermediate steps. The linked CSVs above contain the final results.

## GPU use and AI disclosure

The report estimates approximately **5 GPU-hours on an NVIDIA RTX A6000**. The author conducted the experiments and reviewed the results. ChatGPT and Claude assisted with experimental design, implementation, analysis and manuscript preparation.

## Credits and license

The evaluation code in [experiments](experiments/) incorporates [Chanyoung Kim's fork](https://github.com/chanyoung4math/content-debiased-fvd) of [Songwei Ge et al.'s implementation](https://github.com/songweige/content-debiased-fvd) for [On the Content Bias in Fréchet Video Distance](https://arxiv.org/abs/2404.12391) (CVPR 2024). The upstream code carries the [MIT License](experiments/LICENSE), copyright 2024 Songwei Ge.

[Original course overview and lecture notes](https://github.com/chanyoung4math/snu-fall-2026-signal-processing/blob/a90ca63e75173ad6bc53716e04eb199cbaeeb9ba/README.md)
