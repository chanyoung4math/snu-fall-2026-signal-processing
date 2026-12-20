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

Fréchet Video Distance (FVD) [2] is the video counterpart of the Fréchet Inception Distance (FID) [3]. Both fit a Gaussian to the features of a real set and of a generated set and measure the distance between the two Gaussians [L19, p. 7],

$$
\mathrm{FD}=\lVert\mu_r-\mu_g\rVert_2^2+\mathrm{Tr}\left(\Sigma_r+\Sigma_g-2(\Sigma_r\Sigma_g)^{1/2}\right),
$$

where FID uses Inception-v3 image features and FVD uses the logits of I3D, an action-recognition network trained on Kinetics-400 [L23, p. 20]. Lecture 19 emphasizes two consequences of this construction. First, the distance only compares the mean and covariance of the features [L19, p. 8]. Second, "every metric inherits the blind spots of its feature network" [L19, p. 6]. In addition, the value depends on implementation details such as the resizing filter and the size of the reference set [L19, pp. 12, 17], which is why the implementation must be reported together with the number [L19, p. 12], and why sets must be compared at an equal sample size [L23, p. 20].

### 2) FVD prefers sharp frames over correct motion (Lecture 23, p: 3, 7, 20, 21, 24)

Lecture 23 introduces FVD as "the FID of Lecture 19, computed on video features" and points out its content bias: FVD "inherits a taste for sharp frames over good motion" [L23, p. 20]. Two related pitfalls are listed [L23, p. 21]. "Low FVD ≠ good motion": a sharper but static video can obtain a better FVD. "Consistent ≠ realistic motion": a frozen video is perfectly consistent over time, although its motion is clearly unrealistic. More generally, a video "can look fine frame by frame and still be wrong in time" [L23, pp. 7, 21], and the lecture summarizes that FVD "rewards sharp frames more than motion" [L23, p. 24].

### 3) Evidence from Ge et al. (CVPR 2024)

Ge et al. [1] quantify this bias by distorting real videos in two ways. In the spatial-only setting (S), the same distortion is applied to every frame, so that frame quality drops uniformly over time. In the spatiotemporal setting (ST), the distortion parameters are sampled independently for each frame, so that individual frames are degraded to a similar extent but the video becomes temporally inconsistent [1, Sec. 3]. On UCF-101 with motion blur [1, Table 1; Table 5, Motion Blur], the frame-level FID barely changes from S to ST (133.15 → 133.69, +0.4%), whereas the I3D-based FVD increases only moderately (1460.18 → 1705.27, +16.8%). When the I3D features are replaced by self-supervised VideoMAE-v2 features fine-tuned on SSv2, the increase becomes much larger (277.10 → 868.31, +213.4%) [1, Table 5], indicating that the limited temporal sensitivity is a property of the I3D features.

### Question of this project

Ge et al. test temporal sensitivity with image distortions such as blur, which also lower frame quality. This project asks whether FVD responds to errors that affect **motion only**, in the spirit of the "consistent ≠ realistic motion" pitfall [L23, p. 21]. We first reproduce the UCF-101 motion blur experiment of Ge et al. as a baseline. We then render projectile motion in which the vertical acceleration deviates from constant gravity by a controlled amount, while the appearance and the start and end points of the trajectory are kept fixed, so that every video is smooth and temporally consistent but physically incorrect to a known degree. We measure how FVD changes with the magnitude of this physical error. We hypothesize that FVD preserves the ordering of physical error, without presupposing that it fails, and we compare its response with that to a small blur applied to physically correct motion.

## References

> [L19] S. Y. Chun, Lecture 19 — Evaluating generative models: what the numbers measure, and what they miss. *430.758 Topics in Signal Processing: Generative Diffusion Models*, Seoul National University, Fall 2026.

> [L23] S. Y. Chun, Lecture 23 — Video diffusion models. *430.758 Topics in Signal Processing: Generative Diffusion Models*, Seoul National University, Fall 2026.

> [1] S. Ge, A. Mahapatra, G. Parmar, J.-Y. Zhu, and J.-B. Huang. On the content bias in Fréchet video distance. In *CVPR*, 2024. arXiv:2404.12391.

> [2] T. Unterthiner, S. van Steenkiste, K. Kurach, R. Marinier, M. Michalski, and S. Gelly. Towards accurate generative models of video: A new metric & challenges. arXiv:1812.01717, 2018.

> [3] M. Heusel, H. Ramsauer, T. Unterthiner, B. Nessler, and S. Hochreiter. GANs trained by a two time-scale update rule converge to a local Nash equilibrium. In *NeurIPS*, 2017.
