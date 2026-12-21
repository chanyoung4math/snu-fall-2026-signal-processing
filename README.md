# Quantifying FVD Sensitivity to Physical Plausibility in Controlled Projectile Motion

**[Final report (PDF, 4 pages)](project_report_ChanyoungKim.pdf)** · Chanyoung Kim · Seoul National University · Fall 2026 · 430.758 Topics in Signal Processing (Diffusion Models) · Track E

[Grading criteria](project_criteria.md) · [Evidence by criterion](todo-list.md) · [Experiment notes and checklist](project_scripts/README.md) · [Full reproduction guide](experiments/README.md)

The [original proposal](proposal.tex) requested Track G. The submitted PDF identifies the final evaluation study as Track E. The results below follow the PDF.

## Rendered examples and plots

**Figure 1.** Each GIF shows seed 0, clip 0. From left to right, α = 0, 0.25, 0.5, 1 and 4. The paths separate around mid-flight and meet at the endpoints.

| Environment | Preview |
|:---:|:---:|
| Simple | ![Simple](experiments/result/extension/data/preview/simple_seed0/clip0.gif) |
| Tennis | ![Tennis](experiments/result/extension/data/preview/tennis_seed0/clip0.gif) |
| Asphalt | ![Asphalt](experiments/result/extension/data/preview/asphalt_seed0/clip0.gif) |

**Figure 2.** The top plot compares fixed and frame-varying blur across five severities. The bottom plot shows mean I3D FVD with ±1 sample SD shading and a dashed blur baseline. It stops at α = 1. Table 2 includes α = 4 for every seed. These figures supplement the PDF.


| Experiment | Result |
|:---:|:---:|
| Table 1. Reproduction (UCF-101 blur severity) | ![Reproduction](experiments/result/reproduction/stats/reproduction.png) |
| Table 2. Extension (projectile motion) | ![Extension](experiments/result/extension/stats/all_seeds/extension.png) |


## Research question and findings

Does Fréchet Video Distance (FVD) increase as a smooth trajectory departs from constant gravity? We varied vertical acceleration while holding appearance and trajectory endpoints fixed.

**Hypothesis.** Within each background and seed, I3D FVD increases strictly across α = 0, 0.25, 0.5, 1 and 4. A tie or reversal at any adjacent pair would contradict this prediction for that run.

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

Ge et al. report changes of +0.4%, +16.8% and +213.4%, respectively. The sign of the small FID change differs. Both FVD models rank ST above S at every severity. [Part A](project_scripts/3_reproduction.md) discusses sampling and blur implementation differences.

Check A gives an I3D FVD of **73.98** between clean sets sampled with seeds 0 and 1. For the paired blur test, VideoMAE-v2 shows a much larger relative response to temporal inconsistency than I3D.

### Table 2 · Controlled acceleration errors

Each set contains 1,024 clips of 16 frames at 128 × 128. Entries are mean I3D FVD ± sample SD across seeds. Each comparison uses a clean reference set. α = 0 measures clean sampling variation. Blur applies Gaussian smoothing (σ = 1 px) at α = 0.

| Background | Seeds | α = 0 | 0.25 | 0.5 | 1 | 4 | Blur |
|---|---|---:|---:|---:|---:|---:|---:|
| Simple | 0–4 | 1.05 ± 0.11 | 3.52 ± 0.28 | 10.03 ± 0.53 | 31.55 ± 1.10 | 295.33 ± 2.04 | **438.77 ± 5.79** |
| Tennis | 0–2 | 5.66 ± 0.78 | 14.60 ± 4.92 | 38.51 ± 7.91 | 118.77 ± 14.51 | **1438.13 ± 53.59** | 1143.52 ± 7.38 |
| Asphalt | 0–2 | 4.47 ± 0.62 | 21.99 ± 9.52 | 75.55 ± 15.83 | 257.35 ± 21.37 | 1646.33 ± 32.62 | **2136.50 ± 57.80** |

For the report's multipliers, divide each unrounded mean by the same background's α = 0 mean. Use `stats/all_seeds/` for Table 2. The earlier parent directory includes α = 4 only for seed 0.

## Reproduction

**Check both tables and rebuild Figure 2 from committed CSVs** in the original checkout. After installing [dependencies](experiments/requirements.txt), run this from the repository root with a new output directory. Omit `--plots rebuilt-plots` for a standard-library-only numerical check.

```bash
python experiments/scripts/check_report.py --plots rebuilt-plots
```

**Full experiment commands.** Follow the [isolated setup and input preparation](experiments/README.md) first. Run these commands from the isolated `experiments/` directory. Each row corresponds to a stage in the guide. Run each stage once. Check A writes to its default directory so Table 1 can read the baseline.

| Output | Command after prerequisites |
|---|---|
| Figure 1 · all GIFs, frame grids and height plots | `python -m project.render --preview --dataset all --seed 0` |
| Check A · clean and severity-5 features | `python scripts/run_checkA.py` |
| Table 1 and Figure 2 top · FID and I3D | `python scripts/run_reproduction.py --seed 0` |
| Table 1 · VideoMAE-v2 | `python scripts/run_videomae.py --seed 0 --include-frozen --resume` |
| Table 2 · render and extract | `python -m project.render --full && python -m project.render --full --complete-alpha4` |
| Table 2 and Figure 2 bottom · all seeds | `python scripts/run_extension.py --all-alpha4` |

The all-background preview command replaces both preview steps in the guide and requires the seed 1 UCF cache. See [paper settings](project_scripts/1_paper_settings.md), [pipeline](project_scripts/2_eval_pipeline.md) and [extension analysis](project_scripts/4_extension.md).

## GPU use and AI disclosure

The report estimates approximately **5 GPU-hours on an NVIDIA RTX A6000**. The author conducted the experiments and reviewed the results. ChatGPT and Claude assisted with experimental design, implementation, analysis and manuscript preparation. Their contributions included experimental plans, code drafts, interpretations of result tables and report text. ChatGPT also prepared repository documentation and the CSV verification script.

## Credits and license

The evaluation code in [experiments](experiments/) incorporates [Chanyoung Kim's fork](https://github.com/chanyoung4math/content-debiased-fvd) of [Songwei Ge et al.'s implementation](https://github.com/songweige/content-debiased-fvd) for [On the Content Bias in Fréchet Video Distance](https://arxiv.org/abs/2404.12391) (CVPR 2024). The upstream code carries the [MIT License](experiments/LICENSE), copyright 2024 Songwei Ge.

[Original course overview and lecture notes](https://github.com/chanyoung4math/snu-fall-2026-signal-processing/blob/a90ca63e75173ad6bc53716e04eb199cbaeeb9ba/README.md)
