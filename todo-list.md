# Todo List
## Mini-project: FVD Sensitivity to Physical Plausibility

- **Track:** E. Evaluation and memorization (L19–20)
- **마감:** Mon 12/21 — 4페이지 report + code URL, eTL 제출
- **우선순위:** 1. Reproduction (required) → 2. Extension (important) → 3. Further Extension (if time)
- **작업 규칙:** 코드는 `content-debiased-fvd` fork의 새 브랜치에 커밋, merge는 검토 후 직접
- **제출물 정리:** 각 실험이 끝날 때마다 그 실험의 Make file을 바로 정리
- **파일 경로 규칙:** `results/{실험 이름}/{파일 이름}`

---

## 구성
| 위치 | 내용 |
|---|---|
| 1. Introduction | 질문: FVD가 물리 오차를 반영하는가? |
| 2. Background | FVD 정의 식, I3D 한 문단, Ge et al.의 content bias |
| 3. Part A: Reproduction | 설정, Tab. 1, 차이의 원인 |
| 4. Part B: Physical-error sensitivity | Fig. 1, Fig. 2, 인접 단계 비교, blur 비교, 저장 데이터 요약 표 |
| 5. Discussion & Limitations | 도메인 차이, 표본 수 불확실성, FVD mean ± std와 noise baseline |
| AI Disclosure | 5절 바로 다음 |
| App. A | I3D 구조와 학습 방법 상세 |
| App. B | 측정 신뢰도 check |
| App. C | 구현과 재현: GitHub, 실행 명령, seed, config |

## Submission Files

- [ ] Proposal
  - [x] 1페이지 proposal (12/2 eTL 제출 완료)
  - [x] Track 표기 수정 사항을 report에 반영 (Track G → Track E)
- [ ] Project Folder (GitHub Repository)
  - [ ] eTL에 repository 링크 제출
  - [ ] Project scripts (`project_scripts/`)
    - [x] `0_environment.md` — 환경 설정, 설치 명령, smoke test
    - [x] `1_paper_settings.md` — 논문 설정 확인과 gap 정리
    - [ ] `2_eval_pipeline.md` — `ucf_clips.py`, `corrupt_ucf.py`, `render.py`, `features.py` 설계와 검증 (`features.py` 완료)
    - [ ] `3_reproduction.md` — Part A: Check A, Exp 1 결과
    - [ ] `4_extension.md` — Part B: 렌더링 설계, Check B, Exp 2 결과
    - [ ] `5_further_extension.md` — 추가 실험 (진행한 경우)
  - [ ] Code
    - [x] `project/features.py` (PR #1)
    - [ ] `project/ucf_clips.py`, `project/corrupt_ucf.py`, `project/render.py`
    - [ ] `scripts/` — 테스트, preview, 실행 스크립트
  - [ ] Results (git에 커밋)
    - [ ] `results/*/*.csv` — report의 모든 FID/FVD 수치
    - [ ] `figures/` — report에 쓴 모든 figure
    - [ ] `figures/examples/` — 렌더링 예시 영상 몇 개
  - [ ] README
    - [ ] 폴더 구조
    - [ ] figure/table마다 실행 명령 하나
    - [ ] 고정 seed
    - [ ] 모든 수치의 config
- [ ] Report
  - [ ] 4페이지, NeurIPS style
  - [ ] 모든 figure에 caption
  - [ ] AI Disclosure 포함
  - [ ] eTL 제출
- [ ] Numerical Results (Released upon Request)
  - [ ] 서버에 보관할 것
    - [ ] `*.npy` feature
    - [ ] 렌더링 영상
    - [ ] UCF-101 clip 캐시
  - [ ] (선택) feature를 GitHub Release에 zip으로 공유
  - [ ] README에 보관 위치와 요청 방법 명시

- 실험별 파일은 각 실험의 **Make file** 항목과 맨 아래 **Submission Files 표** 참고

---

## 0. Environment Setting
- [x] conda 환경 `cdfvd` 생성
  - torch 2.5.1+cu121, torchvision 0.20.1, PyAV 16.0.1
- [x] I3D smoke test
  - FVD(a, a) ≈ 0
  - FVD(a, b) = 48.9
- [x] UCF-101 smoke test
  - 공개 I3D stats 로드
  - 예제 영상 16개 FVD 계산
- [x] `.gitignore` 정리
  - `data_download/`, `outputs/`, `example_videos/`, `**/fvd_stats_cache/`, `*.rar`, `*.npy`, `*.pkl`
- [x] UCF-101 준비
  - [x] Download: `data_download/UCF101.rar` (6,932,971,618 bytes)
  - [x] Extract: `unrar t` → All OK, `unrar x`
  - [x] Verify: `.avi` 13,320개, 클래스 101개

---

## 1. Part A - Reproduction (Required)

### 1.1 논문과 설정 확인 (`project_scripts/1_paper_settings.md`)
- [x] 재현 대상 수치의 출처 확인
  - [x] 표 번호: Table 1 (motion blur, Table 5와 같은 값)
  - [x] FID 133.15 → 133.69 (+0.4%)
  - [x] FVD 1460.18 → 1705.27 (+16.8%)
- [x] 데이터 설정 확인
  - [x] clip 길이 (frame 수): 명시 없음 → 16 frame 선택
  - [x] 해상도: 128×128
  - [x] clip 수: 2,048
- [ ] Corruption 설정 확인
  - [ ] motion blur kernel 분포: 명시 없음 → [27] 파라미터 사용 제안 (확정 필요)
  - [x] S: 모든 frame에 같은 kernel
  - [x] ST: frame마다 새 kernel
  - [x] severity 5단계 정의: [27]의 5단계
- [x] 평균 방식 확인
  - [x] S→ST 수치가 어떤 평균인지: 5단계 평균 후 (ST−S)/S
- [x] 차이 기록
  - [x] 우리 설정과 다른 점을 표로 정리 (rubric: "or the gap is explained")
- [ ] 본인이 논문 직접 읽고 확인

### 1.2 공통 코드
- [x] `features.py` (content-debiased-fvd PR #1, 브랜치 `feat/features`)
  - [x] Input: 영상 `(B,T,H,W,C)` uint8
  - [x] Extract: I3D feature (400차원 logits, 224×224 bilinear resize)
  - [x] Save: feature `.npy` + `.json`
  - [x] Compute: 저장한 feature로 FVD 직접 계산
  - [x] 주의 1: 세트마다 새로 계산 (cdfvd는 stats를 누적하고, `n_fake` 한도가 차면 이후 feature를 조용히 버림)
  - [x] 주의 2: `n_fake='full'` 또는 정확한 수 지정 (영상 수가 `n_fake`보다 적으면 중복 샘플링)
  - [x] Test (`scripts/test_features.py --seed 42`): CPU 검사, T1–T4 모두 PASS
  - [ ] PR #1 merge
- [ ] `ucf_clips.py` (브랜치 `feat/ucf-clips`, seed 기본값 0)
  - [ ] clip 2,048개 샘플링 → `outputs/clips/ucf_clean_seed0`
  - [ ] Check A-2용 겹치지 않는 세트 → `--exclude`
  - [ ] PNG 격자로 눈으로 확인
- [ ] `corrupt_ucf.py`
  - [ ] S motion blur 구현
  - [ ] ST motion blur 구현
  - [ ] severity 5단계 구현
  - [ ] Test: `example_videos/` 16개에 적용
  - [ ] Verify: 결과 frame을 눈으로 확인

### 1.3 Check A. 기준 stats와 측정 신뢰도 (UCF-101)
- [ ] **Check A-1 공개 stats 일치**
  - [ ] Compute: 깨끗한 UCF-101 clip 2,048개의 I3D feature를 직접 계산
  - [ ] Compare: 공개 stats(`i3d_ucf101_2048_res128_len16_skip1_seed0.pkl`)와의 FVD
  - [ ] Judge: same-distribution 수준인지 (우리 pipeline이 Ge et al.과 같은지)
  - [ ] Make file: `results/checkA1_public_stats/clean_seed{n}.npy`
- [ ] **Check A-2 same-distribution**
  - [ ] Compute: 깨끗한 clip 세트 A, B를 독립적으로 뽑아 I3D feature 계산
  - [ ] Compare: FVD(A, B)
  - [ ] Judge: 이 값을 noise baseline으로 기록
  - [ ] Make file: `results/checkA2_same_dist/clean_A_seed{n}.npy`, `clean_B_seed{n}.npy`
- [ ] **Check A-3 detectability**
  - [ ] Compute: Exp 1의 `S_sev5`, `ST_sev5` feature 재사용
  - [ ] Compare: clean 대비 FVD
  - [ ] Judge: noise baseline보다 확실히 큰지
- [ ] **Check A 결과 정리**
  - [ ] Make file: `results/checkA/checkA.csv` (A-1–A-3 FVD 값)

### 1.4 Exp 1. Content-bias reproduction
- [ ] Run
  - [ ] 2,048 clip
  - [ ] severity 5단계 × S / ST
  - [ ] seed 1개로 먼저
- [ ] Compute
  - [ ] I3D FVD
  - [ ] frame-level FID (`clean-fid` 등 기존 라이브러리)
- [ ] Compare
  - [ ] severity 평균 S→ST 변화율
  - [ ] 논문 수치와 비교
- [ ] Make file
  - [ ] `results/exp1_content_bias/clean_seed{n}.npy`
  - [ ] `results/exp1_content_bias/S_sev{1-5}_seed{n}.npy`
  - [ ] `results/exp1_content_bias/ST_sev{1-5}_seed{n}.npy`
  - [ ] `results/exp1_content_bias/exp1.csv` (severity별 FID/FVD, S→ST 평균, 논문 수치)
- [ ] README 기록
  - [ ] 공개 reference stats 사용 명시 (cdfvd가 다운로드, 재배포하지 않음)

### 1.5 Deliverables (Reproduction)
- [ ] Check A Make file 정리
- [ ] Exp 1 Make file 정리
- [ ] Tab. 1 초안 작성

---

## 2. Part B - Extension (Important) — Physical-error sensitivity

### 2.1 실험 설계 이해와 확정
- [ ] 렌더링 설계 설명 듣기
- [ ] 설계 확정
  - [ ] 가속도 오차: $a_\alpha(\tau)=-g+\alpha g\cos(2\pi\tau)$, $g=1.5$
  - [ ] 오차 단계: $\alpha\in\{0,0.25,0.5,1\}$ (최대 편차 $\approx 9.73\alpha$ px, 128×128)
  - [ ] 추가 조건: 정상 + blur $\sigma=1$
  - [ ] detectability용: $\alpha=4$
  - [ ] same-distribution용: 독립 정상 세트
  - [ ] paired 설계: 같은 seed 안에서 초기 상태와 외관을 짝지어 맞춤
  - [ ] 화면 이탈 방지: 초기 상태 범위 설정

### 2.2 포물선 영상 만들기
- [ ] `render.py`
  - [ ] Output: `(B,T,H,W,C)` uint8
  - [ ] 조건별 생성 ($\alpha$, blur, detectability, same-distribution)
- [ ] Verify
  - [ ] 조건별 예시 frame 그리기
  - [ ] $y(t)$ 궤적 그리기
  - [ ] 눈으로 확인
- [ ] Make file
  - [ ] 렌더링 영상 전체는 서버에만 보관
  - [ ] `figures/examples/alpha{...}.gif` (조건별 예시 몇 개, README에서 연결)

### 2.3 Check B. Physics FVD 측정 신뢰도
- [ ] **Check B-1 same-distribution**
  - [ ] Compute: 정상 세트 A, B를 독립적으로 렌더링 (128 clip)
  - [ ] Compare: FVD(A, B)
  - [ ] Judge: 이 값을 noise baseline으로 기록
  - [ ] Make file: `results/checkB1_same_dist/normal_A_seed{n}.npy`, `normal_B_seed{n}.npy`
- [ ] **Check B-2 detectability**
  - [ ] Compute: $\alpha=4$ 세트 렌더링 (128 clip)
  - [ ] Compare: 정상 대비 FVD
  - [ ] Judge: noise baseline보다 확실히 큰지
  - [ ] 실패 시: 공 크기, 배경 대비, 해상도 조정 후 재시도
  - [ ] Make file: `results/checkB2_detect/alpha4_seed{n}.npy`
- [ ] **Check B 결과 정리**
  - [ ] Make file: `results/checkB/checkB.csv` (B-1, B-2 FVD 값)
- 주의: 128 clip FVD는 표본이 적어 bias가 크므로 상대 비교에만 쓰고, 본 실험 수치와 섞지 않음

### 2.4 Exp 2. Physical-error sensitivity
- [ ] Run
  - [ ] 조건마다 1,024 clip
  - [ ] seed 5개
- [ ] Compute
  - [ ] FVD
  - [ ] ΔFVD (정상 대비)
  - [ ] PIS-state (상태에서 수직 가속도의 일정성)
- [ ] Statistics
  - [ ] 인접 수준 차이의 paired $t$ CI
  - [ ] Bonferroni 보정 (비교 3개)
- [ ] Make file
  - [ ] `results/exp2_physics/alpha{0.00,0.25,0.50,1.00}_seed{n}.npy`
  - [ ] `results/exp2_physics/blur1.0_seed{n}.npy`
  - [ ] `results/exp2_physics/reference_seed{n}.npy`
  - [ ] `results/exp2_physics/exp2.csv` (FVD, ΔFVD, 인접 수준 CI, PIS-state)

### 2.5 Deliverables (Extension)
- [ ] Check B Make file 정리
- [ ] Exp 2 Make file 정리
- [ ] Fig. 1 초안 작성
- [ ] Fig. 2 초안 작성

---

## 3. Further Extension (If time)

- [ ] **Exp 1 seed 확대**
  - [ ] seed 3개로 실행
- [ ] **Feature extractor ablation**
  - [ ] VideoMAE-v2 가중치 다운로드 (약 4GB)
  - [ ] 조건마다 2,048 clip 이상으로 렌더링 (1408차원이라 1,024개면 공분산이 rank-deficient)
  - [ ] VideoMAE-v2 feature로 FVD 재계산
  - [ ] I3D 결과와 비교
  - [ ] 다른 feature extractor로 확장 (VideoMAE 이후)
- [ ] **I3D latent 분석**
  - [ ] k-means clustering
  - [ ] PCA/t-SNE 시각화
  - [ ] 질문: $\alpha$나 blur 조건이 feature 공간에서 구분되는가?
- [ ] **Exp 2 seed 확대**
  - [ ] seed 10개로 실행
  - [ ] frame-level FID 대조군 ($\alpha$에 대해 평평한지)
- [ ] **blur $\sigma$ sweep**
  - [ ] $\sigma\in\{0.5, 1, 2\}$ 렌더링
  - [ ] FVD exchange rate 그림
- [ ] **Exp 1 보조 자료**
  - [ ] severity 곡선 figure
  - [ ] 부록 실패 사례
- [ ] (낮은 우선순위) detectability check 추가 조건
  - [ ] 시간 역재생
  - [ ] 정지 영상
- [ ] (낮은 우선순위) PIS-video
  - [ ] 렌더링 영상에서 공 tracking
  - [ ] PIS 재계산
  - [ ] PIS-state와 비교

---

## 4. Making Report

### 4.1 보여줄 것과 방식 (세부 확인 필요)
- [ ] **Tab. 1** Reproduction
  - [ ] Published vs. Ours
  - [ ] FID, FVD의 S·ST·Δ%
- [ ] **Fig. 1** Exp 2 설계
  - [ ] $\alpha$별 $y(t)$ 궤적 overlay
  - [ ] 대표 frame
- [ ] **Fig. 2** Exp 2 main
  - [ ] x = $E_\alpha$, y = FVD
  - [ ] seed별 점, 평균, CI
  - [ ] same-distribution 기준선
  - [ ] blur $\sigma=1$
  - [ ] detectability $\alpha=4$
- [ ] **Tab. (본문)** 저장 데이터 요약
  - [ ] 실험, 조건, clip 수, seed, feature 모델
  - [ ] 상세 폴더 구조는 README로 연결
- [ ] **Tab. (App. B)** 측정 신뢰도 check
  - [ ] Check A-1–A-3
  - [ ] Check B-1–B-2

---

## Submission Files 표

| Name | 설명 | Path |
|---|---|---|
| Report | 4페이지 report (NeurIPS style) | eTL 제출 |
| README | 폴더 구조, 실행 명령, seed, config | `README.md` |
| Check A-1 feature | 깨끗한 UCF-101 2,048 clip의 I3D feature (공개 stats 비교용) | `results/checkA1_public_stats/clean_seed{n}.npy` |
| Check A-2 feature | 독립적으로 뽑은 깨끗한 UCF-101 세트 두 개의 I3D feature | `results/checkA2_same_dist/clean_{A,B}_seed{n}.npy` |
| Check A 결과 | 공개 stats 일치, same-distribution, detectability FVD | `results/checkA/checkA.csv` |
| Exp 1 clean feature | 깨끗한 UCF-101 clip의 I3D feature | `results/exp1_content_bias/clean_seed{n}.npy` |
| Exp 1 S feature | spatial motion blur, severity 1–5 | `results/exp1_content_bias/S_sev{1-5}_seed{n}.npy` |
| Exp 1 ST feature | spatiotemporal motion blur, severity 1–5 | `results/exp1_content_bias/ST_sev{1-5}_seed{n}.npy` |
| Exp 1 결과 | severity별 FID/FVD, S→ST 평균, 논문 수치 | `results/exp1_content_bias/exp1.csv` |
| 예시 영상 | 조건별 렌더링 예시 | `figures/examples/alpha{...}.gif` |
| Check B-1 feature | 독립적으로 렌더링한 정상 세트 두 개의 I3D feature | `results/checkB1_same_dist/normal_{A,B}_seed{n}.npy` |
| Check B-2 feature | $\alpha=4$ 렌더링 세트의 I3D feature | `results/checkB2_detect/alpha4_seed{n}.npy` |
| Check B 결과 | same-distribution, detectability FVD | `results/checkB/checkB.csv` |
| Exp 2 $\alpha$ feature | $\alpha$ 4단계 렌더링 세트의 I3D feature | `results/exp2_physics/alpha{...}_seed{n}.npy` |
| Exp 2 blur feature | blur $\sigma=1$ 정상 운동의 I3D feature | `results/exp2_physics/blur1.0_seed{n}.npy` |
| Exp 2 reference feature | reference 정상 세트의 I3D feature | `results/exp2_physics/reference_seed{n}.npy` |
| Exp 2 결과 | FVD, ΔFVD, 인접 수준 CI, PIS-state | `results/exp2_physics/exp2.csv` |
| Figures | report에 쓴 모든 figure | `figures/` |
