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

## Project Motivation

### 1) FVD inherits the properties of FID (Lecture 19, p: 6, 7, 8, 12, 17)

- Fréchet Video Distance (FVD) [2] is the video counterpart of the Fréchet Inception Distance (FID) [3].
- Both fit a Gaussian to the features of a real set and of a generated set and measure the distance between the two Gaussians [L19, p. 7]:

$$\mathrm{FD}=\lVert\mu_r-\mu_g\rVert_2^2+\mathrm{Tr}\left(\Sigma_r+\Sigma_g-2(\Sigma_r\Sigma_g)^{1/2}\right)$$

- FID uses Inception-v3 image features, and FVD uses the logits of I3D, an action-recognition network trained on Kinetics-400 [L23, p. 20].
- Lecture 19 emphasizes the following consequences of this construction.
  1) The distance only compares the mean and covariance of the features [L19, p. 8].
  2) "Every metric inherits the blind spots of its feature network" [L19, p. 6].
  3) The value depends on implementation details such as the resizing filter and the size of the reference set [L19, pp. 12, 17]. Therefore, the implementation must be reported together with the number [L19, p. 12], and sets must be compared at an equal sample size [L23, p. 20].

### 2) FVD prefers sharp frames over correct motion (Lecture 23, p: 3, 7, 20, 21, 24)

- Lecture 23 introduces FVD as "the FID of Lecture 19, computed on video features" and points out its content bias [L23, p. 20].
- The relevant statements are:

| Source | Topic | Statement |
|---|---|---|
| [L23, p. 20] | Content bias: frames over motion | "Ge et al. (2024): strong temporal corruption raises FVD only slightly; videos without motion can lower it." |
| [L23, p. 20] | Lesson | "FVD is FID for videos, and it inherits a taste for sharp frames over good motion." |
| [L23, p. 21] | Low FVD ≠ good motion (content bias) | "A sharper but static video can win on FVD (slide 20)." |
| [L23, p. 21] | Consistent ≠ realistic motion | "A frozen video is perfectly consistent." |
| [L23, p. 21] | Lesson | "A video can look fine frame by frame and still be wrong in time." |
| [L23, p. 24] | Summary | "FVD rewards sharp frames more than motion." |

### 3) Evidence from Ge et al. (CVPR 2024)

Ge et al. [1] support the two claims of Lecture 23 with two experiments.

**1) Temporal corruption raises FVD only slightly** [L23, p. 20; 1, Table 1]

- Real videos are distorted in two ways [1, Sec. 3].
  - **Spatial-only (S):** the same distortion is applied to every frame, so that frame quality drops uniformly over time.
  - **Spatiotemporal (ST):** the distortion parameters are sampled independently for each frame, so that individual frames are degraded to a similar extent but the video becomes temporally inconsistent.
- FID is almost unchanged from S to ST, so the two sets differ only in temporal quality.
- Nevertheless, FVD increases only moderately.

**Table 1. Analyzing FVD temporal sensitivity with video distortions.**

| Metric | Distortion | UCF-101 | Sky Time-lapse | FaceForensics | Taichi-HD | SSv2 | Kinetics-400 |
|---|---|---|---|---|---|---|---|
| FID | S | 133.15 | 79.11 | 80.42 | 169.76 | 100.65 | 112.22 |
| FID | ST | 133.69 (+0.4%) | 79.35 (+0.3%) | 79.57 (−1.1%) | 170.10 (+0.2%) | 100.62 (−0.0%) | 112.85 (+0.6%) |
| FVD | S | 1460.18 | 211.08 | 354.49 | 1016.78 | 594.68 | 996.71 |
| FVD | ST | 1705.27 (+16.8%) | 286.39 (+35.7%) | 367.35 (+3.6%) | 1201.35 (+18.2%) | 678.08 (+14.0%) | 1155.53 (+15.9%) |

*Motion blur, from [1, Table 1].*
- *We reproduce the UCF-101 column, for which the authors release reference statistics that allow us to verify our pipeline (Check A-1), and which is publicly available at a size suitable for this project.*
- *The other datasets show that the effect is consistent across domains: FID changes by at most 1.1%, whereas FVD increases by only 3.6–35.7%.*

**2) Videos without motion can lower FVD** [L23, pp. 20–21; 1, Table 2]

- When the videos of generative models are replaced by frozen videos (w/o motion), FVD increases.
- However, when the frozen videos are resampled to minimize FVD (FVD*), the I3D-based FVD drops by 45–47% on UCF-101.
- On Sky Time-lapse, the resampled frozen videos reach an FVD similar to or better than the original videos with motion.

**Table 2. Results of probing the temporal perceptual null space of FVD (UCF-101, I3D features).**

| Model | FVD | FVD (w/o motion) | FVD* (w/o motion) |
|---|---|---|---|
| DIGAN | 562.36 | 1303.13 | 715.96 (−45.1%) |
| TATS | 329.92 | 1157.69 | 616.25 (−46.8%) |
| PVDM | 348.81 | 1135.61 | 605.09 (−46.7%) |

*From [1, Table 2], UCF-101 rows and I3D columns only.*
- *We do not reproduce this experiment, since it requires pretrained video generative models and the resampling procedure of [1].*
- *Instead, we measure the FVD of frozen real clips as a simple check of the same idea (see `project_scripts/3_reproduction.md`).*

### 4) Question of this project

- Ge et al. test temporal sensitivity in two ways:
  - with image distortions such as blur, which also lower frame quality, and
  - with frozen videos, which remove motion altogether.
- This project asks whether FVD responds to errors that affect motion only, in the spirit of the "consistent ≠ realistic motion" pitfall [L23, p. 21].
- The project proceeds in two steps.
  1) Reproduction. We reproduce the UCF-101 motion blur experiment of Ge et al. [1, Table 1] as a baseline.
  2) Extension. We render projectile motion in which the vertical acceleration deviates from constant gravity by a controlled amount.
     - The appearance and the start and end points of the trajectory are kept fixed, so that every video is smooth and temporally consistent but physically incorrect to a known degree.
     - We measure how FVD changes with the magnitude of this physical error.
     - We hypothesize that FVD preserves the ordering of physical error, without presupposing that it fails.
     - We compare its response with that to a small blur applied to physically correct motion.

## Extension: Rendered Projectile Motion (Preview)

Each grid shows one clip at frames 0, 5, 10, 15 (columns) for α = 0, 0.25, 0.5, 1, 4 and a blurred normal clip (rows). The start and end positions are identical across α; only the mid-flight height changes.

| Simple | Tennis court | Asphalt |
|:---:|:---:|:---:|
| <img src="figures/simple_clip0.png" width="280"> | <img src="figures/tennis_clip0.png" width="280"> | <img src="figures/asphalt_clip0.png" width="280"> |

## References

> [L19] S. Y. Chun, Lecture 19 — Evaluating generative models: what the numbers measure, and what they miss. *430.758 Topics in Signal Processing: Generative Diffusion Models*, Seoul National University, Fall 2026.

> [L23] S. Y. Chun, Lecture 23 — Video diffusion models. *430.758 Topics in Signal Processing: Generative Diffusion Models*, Seoul National University, Fall 2026.

> [1] S. Ge, A. Mahapatra, G. Parmar, J.-Y. Zhu, and J.-B. Huang. On the content bias in Fréchet video distance. In *CVPR*, 2024. arXiv:2404.12391.

> [2] T. Unterthiner, S. van Steenkiste, K. Kurach, R. Marinier, M. Michalski, and S. Gelly. Towards accurate generative models of video: A new metric & challenges. arXiv:1812.01717, 2018.

> [3] M. Heusel, H. Ramsauer, T. Unterthiner, B. Nessler, and S. Hochreiter. GANs trained by a two time-scale update rule converge to a local Nash equilibrium. In *NeurIPS*, 2017.
