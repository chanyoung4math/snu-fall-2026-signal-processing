# 2.1. Reproduction

### Paper: Ge et al., "On the Content Bias in Fréchet Video Distance" (CVPR 2024)

**Sources consulted**
- **[CVPR]** CVPR Open Access version: 8-page main text with references; the supplementary material is not included.
- **[arXiv]** arXiv version (2404.12391): 16 pages, consisting of the main text, Appendix A (p. 13), and Appendix B (pp. 13–15).
- **[Web]** Project page (content-debiased-fvd.github.io): provides links to the code (GitHub) and to the pre-computed features, but does not describe the experimental settings.
- All page numbers below refer to the **arXiv PDF**.

**Fréchet Video Distance (FVD).** Given $N$ feature vectors $f_i$ extracted by a pretrained video network from a set of real videos and a set of generated videos, each set is modeled as a multivariate Gaussian with mean $\mu=\frac{1}{N}\sum_i f_i$ and covariance $\Sigma=\frac{1}{N}\sum_i (f_i-\mu)(f_i-\mu)^{\top}$. FVD is the Fréchet distance between the two Gaussians:

$$
\mathrm{FVD}=\lVert \mu_r-\mu_g\rVert_2^2+\mathrm{Tr}\!\left(\Sigma_r+\Sigma_g-2\left(\Sigma_r\Sigma_g\right)^{1/2}\right),
$$

where $(\mu_r,\Sigma_r)$ and $(\mu_g,\Sigma_g)$ denote the statistics of the real and generated sets, respectively (Sec. 1, Eq. (1), p. 2). The features are the outputs of the logit layer of an I3D network trained on Kinetics-400 (Sec. 1, p. 2).

---

## 1. Reproduction Details

| Item | Method reported in the paper | Location |
|---|---|---|
| **Target table** | Table 1, "Analyzing FVD temporal sensitivity with video distortions" | Sec. 3, Table 1 (p. 4) |
| Target FID | UCF-101: spatial 133.15, spatiotemporal 133.69 (+0.4%) | Table 1 (p. 4) |
| Target FVD | UCF-101: spatial 1460.18, spatiotemporal 1705.27 (+16.8%) | Table 1 (p. 4) |
| Corruption type in Table 1 | Motion blur. The main text does not state this explicitly, but the same values appear in the UCF-101 "Motion Blur" row of Table 5. | Appendix B, Table 5 (p. 14) |
| **Clip length (frames)** | Not reported for this experiment. The paper states only that clips are sampled following common practice [69, 87, 91]. A 16-frame setting is mentioned elsewhere as the "standard 16-frame setting". | Appendix A (p. 13); Sec. 5 (p. 7) |
| Resolution | 128 × 128 | Appendix A, "Additional Implementation Details" (p. 13) |
| Number of clips | 2,048 clips per dataset | Appendix A (p. 13) |
| Clip sampling | Follows common practice [69, 87, 91] (MoCoGAN-HD, VideoGPT, DIGAN). The random seed is not reported. | Appendix A (p. 13) |
| UCF-101 | 13,320 videos, 7 seconds on average, 101 human action classes | Appendix A, "Dataset" (p. 13) |
| **Corruption types** | Motion blur and elastic transformation, adopted from conventional image distortion methods ([27] Hendrycks & Dietterich; [94] Zhang et al.) | Sec. 3, "Video distortion methods" (p. 3) |
| Definition of motion blur | Motion blur "averages image pixels along a specific direction of motion." | Sec. 3 (p. 3) |
| Motion blur kernel | The kernel shape, size, standard deviation, and implementation library are not reported. The paper states only that the five predefined corruption levels of [27] are used. | Sec. 3 (p. 3); Appendix A (p. 13) |
| Spatial-only corruption (S) | The same distortion is applied to every frame of a video, so that frame quality degrades uniformly over time. | Sec. 3 (p. 3); Fig. 2 (p. 2) |
| Spatiotemporal corruption (ST) | Blur kernels (or elastic transformation parameters) are sampled independently for each frame, introducing temporal inconsistency while keeping frame quality comparable to S. | Sec. 3 (p. 3); Fig. 3 (p. 3) |
| Severity levels | Five predefined corruption levels following [27] | Sec. 3, "Experimental setups" (p. 4); Appendix A (p. 13) |
| **Averaging** | Scores are computed at each of the five levels and then averaged. The relative change is computed on the averaged scores as (ST − S)/S. Check: 1705.27 / 1460.18 = 1.168 and 133.69 / 133.15 = 1.004. | Sec. 3, "Experimental setups" (p. 4); check computed from Table 1 |
| FVD reference set | Each corrupted set is compared with the original, uncorrupted videos. | Sec. 3, "Experimental setups" (p. 4) |
| FID computation | FID is computed on frames extracted from each corrupted set against the original frames, using Clean-FID [48] (Parmar et al.). | Sec. 3, "Experimental setups" (p. 4) |
| Measure of temporal sensitivity | The relative ratio between the change in FVD and the change in FID | Sec. 3, "Experimental setups" (p. 4) |
| Hardware | A single NVIDIA RTX A6000 GPU | Appendix A (p. 13) |
| FVD implementation | The authors' code linked from the project page; our repository is a fork of this code. | Sec. 1, last paragraph (p. 2); [Web] |

## 2. Reference Values (Table 5, UCF-101)

These values serve as targets for the feature-extractor ablation in the Further Extension, where the same analysis is repeated with VideoMAE-v2 features. The VideoMAE model included in our fork corresponds to the **VideoMAE-v2-SSv2** column.

| Distortion | Type | FID | FVD (I3D) | FVD (VideoMAE-v2-K710) | FVD (VideoMAE-v2-SSv2) | FVD (VideoMAE-v2-PT) |
|---|---|---|---|---|---|---|
| Motion Blur | S | 133.15 | 1460.18 | 121.37 | 277.10 | 18.33 |
| Motion Blur | ST | 133.69 (+0.4%) | 1705.27 (+16.8%) | 147.91 (+21.9%) | 868.31 (+213.4%) | 39.21 (+113.8%) |
| Elastic | S | 175.47 | 979.48 | 167.21 | 221.83 | 7.95 |
| Elastic | ST | 176.46 (+0.6%) | 1694.95 (+73.0%) | 321.96 (+92.5%) | 1186.91 (+435.0%) | 58.89 (+640.6%) |

Source: Appendix B, Table 5 (p. 14).

## 3. Reproduction Choices (Settings Not Reported in the Paper)

The following settings are not specified in the paper. We fix them as below and treat them as possible sources of discrepancy between our results and the published values.

| Item | Paper | Our choice |
|---|---|---|
| Clip length | Not reported; only "common practice" is cited | 16 frames, consistent with the public reference statistics (`..._len16_...`) and with the standard setting of the cited generation models |
| Clip sampling seed | Not reported | Clips are sampled with the `VideoDataset` loader of the authors' code using a fixed seed |
| Motion blur kernel and parameters | Only [27] is cited | Motion blur of Hendrycks & Dietterich [27]: (radius, standard deviation) = (10, 3), (15, 5), (15, 8), (15, 12), (20, 15) for severity levels 1–5; blur angle sampled uniformly from −45° to 45° |
| Resolution at which the parameters are applied | Not reported; the parameters of [27] were designed for 224 × 224 images | Applied unchanged to 128 × 128 frames |
| Sampling unit of the kernel for S | "The same distortions to each frame" | One kernel is sampled per clip and applied to all frames of that clip |
| FID implementation | Clean-FID [48] is cited | The `clean-fid` library |
| Covariance normalization | Eq. (1) uses $1/N$ | Same as the paper: the authors' code (`FeatureStats.get_mean_cov`) also uses $1/N$, and our implementation follows it |
