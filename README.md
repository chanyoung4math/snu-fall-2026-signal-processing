# Seoul National University Fall 2026 
### Signal Processing - Diffusion Models

This repository contains lecture materials and related resources for **430.758 (002): Topics in Signal Processing — Generative Diffusion Models**, taught by **Se Young Chun** at Seoul National University in Fall 2026.

## Course Information

- **Course:** 430.758 (002) Topics in Signal Processing
- **Topic:** Generative Diffusion Models
- **Instructor:** Se Young Chun
- **Email:** sychun@snu.ac.kr
- **Term:** Fall 2026
- **Departments:** Electrical and Computer Engineering and Interdisciplinary Program in Artificial Intelligence

## Mini-project: FVD Sensitivity to Physical Plausibility

Individual mini-project (Track E: Evaluation and memorization, L19–20). The project reproduces the content-bias experiment of Ge et al. (CVPR 2024) on UCF-101 and extends it to test whether FVD reflects physical error in rendered projectile motion.

### Project Scripts (`project_scripts/`)

| File | Description |
|---|---|
| `todo-list.md` (repository root) | Task list and progress of the mini-project |
| `0_environment_settings.md` | Environment setup, installation commands, and smoke tests |
| `1_paper_settings.md` | Settings of the original paper and our choices for settings not reported in the paper |
| `2_eval_pipeline.md` | Evaluation pipeline: clip sampling, corruption, rendering, feature extraction, and FVD |
| `3_reproduction.md` | Part A: reproduction of the content bias in FVD (Check A, Experiment 1) |
| `4_extension.md` | Part B: sensitivity of FVD to physical error (rendering design, Check B, Experiment 2) |
| `5_further_extension.md` | Additional experiments (if time permits) |

### Submission Files

- [ ] Proposal
  - [x] One-page proposal (submitted on eTL, 12/2)
  - [x] Track updated in the report (Track G → Track E)
- [ ] Project Folder (GitHub Repository)
  - [ ] Repository link submitted on eTL
  - [ ] Project scripts (`project_scripts/`, see the table above)
  - [ ] Code
    - [ ] `project/features.py`, `project/ucf_clips.py`, `project/corrupt_ucf.py`, `project/render.py`
    - [ ] `scripts/` — tests, previews, and run scripts
  - [ ] Results (committed to the repository)
    - [ ] `results/*/*.csv` — every FID/FVD value reported in the report
    - [ ] `figures/` — every figure used in the report
    - [ ] `figures/examples/` — a few example clips of the rendered videos
  - [ ] README
    - [ ] Folder structure
    - [ ] One command per figure and table
    - [ ] Fixed seeds
    - [ ] Configuration of every reported value
- [ ] Report
  - [ ] Four pages, NeurIPS style
  - [ ] A caption for every figure
  - [ ] AI Disclosure
  - [ ] Submitted on eTL
- [ ] Numerical Results (Released upon Request)
  - [ ] Kept on the server
    - [ ] `*.npy` features
    - [ ] Rendered videos
    - [ ] Cached UCF-101 clips
  - [ ] (Optional) Features shared as a zip file in a GitHub Release
  - [ ] Storage location and request procedure stated in the README
