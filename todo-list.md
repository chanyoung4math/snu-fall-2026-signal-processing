# Todo List
## Mini-project: FVD Sensitivity to Physical Plausibility

- **Track:** E. Evaluation and memorization (L19–20)
- **마감:** Mon 12/21 23:59 — 4페이지 report (참고문헌 포함, appendix 없음) + code URL, eTL 제출
- **우선순위:** 1. Reproduction (required) → 2. Extension (important) → 3. Further Extension (if time)
- **작업 규칙:** 코드는 `content-debiased-fvd` fork의 새 브랜치에 커밋, PR base는 `main`, merge는 검토 후 직접
- **역할:** Claude 리뷰·문서, GPT 코드·커밋, 사용자 merge·서버 실행
- **파일 경로 규칙:** `result/{실험}/{data,latent,stats}/` (`project/STORAGE.md`)
  - 커밋: README, `.json`, `.csv`, `.png`, preview `.gif`
  - 서버에만: `.npy`, `.npz`, `.pkl`, 로그
- **세부 내용 위치:** 4페이지 제한이라 상세 설정·검증은 GitHub README와 `project_scripts/`에 둠

---

## 구성 (4페이지)
| 위치 | 내용 |
|---|---|
| Abstract | 키워드 배치 완료 → LLM으로 문장화 |
| 1. Introduction | 3문단: ① video generation과 metric(FID, FVD) ② physical plausibility와 FVD의 한계(content bias) ③ 이 연구(측정 대상, 방법, 의의) — 키워드 배치 완료 |
| 2. Reproduction | 설정, Tab. 1, Check A, 차이의 원인 |
| 3. Extension | 설계(가속도 오차, 3개 데이터셋), Fig. 1, Fig. 2 |
| 4. Discussion & Limitations | confound(오차가 궤적을 항상 위로 부풀림), 표본 수, 도메인 차이 |
| AI Disclosure | ChatGPT + Claude |
| References | `ref.bib` (인용 정보 확인 완료) |

## Submission Files

- [x] Proposal
  - [x] 1페이지 proposal (12/2 eTL 제출 완료)
  - [x] Track 표기 수정 (Track G → Track E)
- [ ] Project Folder (GitHub Repository)
  - [ ] eTL에 repository 링크 제출
  - [ ] Project scripts (`project_scripts/`)
    - [x] `0_environment.md` — 환경 설정, 설치 명령, smoke test (imagecorruptions, setuptools 반영)
    - [x] `1_paper_settings.md` — 논문 설정 확인과 gap 정리
    - [x] `2_eval_pipeline.md` — `features.py` 설계와 검증
    - [ ] `3_reproduction.md` — Method, Check A-1/A-2 완료 / Exp 1 결과, A-3, frozen 결과 대기
    - [ ] `4_extension.md` — 렌더링 설계, Check B, Exp 2 결과
    - [ ] `5_further_extension.md` — 추가 실험 (진행한 경우)
  - [ ] Code (`content-debiased-fvd`)
    - [x] `project/features.py` (PR #1)
    - [x] `project/ucf_clips.py` (PR #2)
    - [x] `project/storage.py`, `STORAGE.md` (PR #3)
    - [x] `project/extract_latents.py`, `scripts/run_checkA.py` (PR #4)
    - [x] `project/corrupt_ucf.py`, `requirements.txt` (PR #5 → #6)
    - [ ] `project/make_frozen.py`, `project/frame_fid.py`, `scripts/run_reproduction.py` (PR #7, 테스트 통과, merge 전)
    - [ ] `project/render.py` 등 Extension 코드
  - [ ] Results (git에 커밋)
    - [ ] `result/*/stats/*.csv` — report의 모든 FID/FVD 수치
    - [ ] `figures/` — report에 쓴 모든 figure
      - [x] `figures/basketball.png` (렌더링용 공)
    - [ ] 렌더링 예시 GIF 몇 개
  - [ ] README
    - [x] Motivation (L19, L23, Ge et al.)
    - [ ] 폴더 구조
    - [ ] figure/table마다 실행 명령 하나
    - [ ] 결과를 만든 code commit hash
    - [ ] 고정 seed, 모든 수치의 config
- [ ] Report
  - [ ] Abstract, Introduction 문장화 (키워드 배치 완료)
  - [ ] Reproduction, Extension, Discussion
  - [ ] 4페이지, NeurIPS style, 모든 figure에 caption
  - [ ] AI Disclosure 포함
  - [ ] eTL 제출
- [ ] Numerical Results (Released upon Request)
  - [ ] 서버 보관: data·latent `.npy`, 렌더링 영상 (seed 0 영상은 모든 데이터셋에서 반드시 보관)
  - [ ] README에 보관 위치와 요청 방법 명시

---

## 0. Environment Setting
- [x] conda 환경 `cdfvd` (Python 3.10, torch 2.5.1+cu121, torchvision 0.20.1, PyAV 16.0.1, numpy 2.2.6)
- [x] I3D smoke test: FVD(a, a) ≈ 0, FVD(a, b) = 48.9
- [x] UCF-101 smoke test: 공개 I3D stats 로드, 예제 영상 16개 FVD
- [x] `.gitignore` 정리 (`*.egg-info/` 포함)
- [x] UCF-101 준비: 13,320 `.avi`, 101 클래스
- [x] 추가 패키지: `imagecorruptions==1.1.2`, `setuptools==80.9.0`, `clean-fid==0.1.35`, `matplotlib`
- [x] `requirements.txt` (code 저장소 루트)

---

## 1. Part A - Reproduction (Required)

### 1.1 논문과 설정 확인
- [x] 재현 대상: Table 1 UCF-101 열 (motion blur, Table 5와 같은 값)
  - FID 133.15 → 133.69 (+0.4%), FVD 1460.18 → 1705.27 (+16.8%)
- [x] 데이터: 2,048 clip, 128×128, 16 frame (frame 수는 우리 선택)
- [x] Corruption 설정 확정
  - [x] 논문에서 blur 언급 위치 확인 (Sec. 3 [27, 94], App. A)
  - [x] 구현: `imagecorruptions` (ImageNet-C NumPy 재구현)
  - [x] (radius, sigma) = (10,3), (15,5), (15,8), (15,12), (20,15)
  - [x] 각도 U[−45°, 45°]: S는 clip마다 1개, ST는 frame마다
  - [x] 128×128에 그대로 적용 (gap으로 기록)
- [x] FID: Clean-FID, 16 frame 전부 (세트당 32,768장)
- [x] 평균: 5단계 평균 후 (ST−S)/S
- [x] Table 2는 재현하지 않음 → frozen-clip check로 대체 / Table 5(VideoMAE) 제외

### 1.2 코드
- [x] `features.py` (PR #1) — T1–T4 PASS
- [x] `ucf_clips.py` (PR #2) — seed 0, 1 (서로 겹치지 않음) 생성 완료
- [x] `extract_latents.py` (PR #4)
- [x] `corrupt_ucf.py` (PR #5 → #6)
  - [x] 테스트 PASS (MSE가 severity에 따라 단조 증가, S≈ST)
  - [x] preview PNG·GIF 눈으로 확인 (강도 단조 증가, S 방향 일정, ST 방향 변화)
- [x] `make_frozen.py`, `frame_fid.py`, `run_reproduction.py` (PR #7)
  - [x] 테스트 PASS (PNG 경로와 배열 경로 FID 일치: 128.937…, self FID ≈ 0)
  - [ ] PR #7 merge

### 1.3 Check A. 측정 신뢰도
- [x] **A-1 공개 stats 일치:** seed 0 = 63.57, seed 1 = 65.17
- [x] **A-2 same-distribution:** 73.98 (noise 기준선)
- [x] Judge: A-1 < A-2 → pipeline 일치
- [ ] **A-3 detectability:** `run_checkA.py` 재실행 (④ 이후)

### 1.4 Exp 1. Content-bias reproduction
- [x] blur 10세트 생성 (`result/reproduction/data/{S,ST}_sev{1-5}_seed0.npy`)
- [x] blur I3D latent 10개 추출
- [x] frozen 세트 생성 및 latent 추출
- [ ] ④ `run_reproduction.py` 실행 (FVD + Clean-FID, 진행 중)
- [ ] 결과 확인
  - [ ] S→ST 변화율 (FID, FVD) vs. 논문
  - [ ] frozen FVD
  - [ ] `reproduction.csv`, `summary.csv`, `reproduction.png`
- [ ] `3_reproduction.md` 결과 채우기
- [ ] Tab. 1 초안
- [ ] (시간 되면) seed 3개

---

## 2. Part B - Extension (Important) — Physical-error sensitivity

### 2.1 설계 (확정)
- [x] 연구 질문: FVD가 물리 오차 크기의 순서를 보존하는가 (실패를 전제하지 않음)
- [x] 가속도 오차: $a_\alpha(\tau)=-g+\alpha g\cos(2\pi\tau)$, $g=1.5$, $\tau\in[0,1]$
  - 시작·끝의 위치와 속도 동일, 최대 편차 $\approx 9.73\alpha$ px ($\tau=0.5$)
- [x] 오차 단계: $\alpha\in\{0,0.25,0.5,1\}$, 감지 확인용 $\alpha=4$
- [x] 비교 구조: seed마다 독립 정상 reference $R$, $D_\alpha=\mathrm{FVD}(R,V_\alpha)$, $D_0$이 noise 기준선
- [x] 추가 조건: 정상 + blur $\sigma=1$
- [x] x축은 $\alpha$ 그대로 (보조로 최대 위치 차이 px) — 새 지표 이름 만들지 않음 (PIS-state 제외)
- [x] 통계: Table은 평균 ± 표준편차, Figure는 평균선 + 투명한 ±1 std 띠
- [x] 저장 경로: `result/extension/`

### 2.2 데이터셋 (확정)
| 데이터셋 | 배경 | 공 | seeds |
|---|---|---|---|
| 1. Simple | 어두운 단색 | `figures/basketball.png` | 5 |
| 2. Tennis court | UCF-101 seed 1 clip #13 첫 frame | `figures/basketball.png` | 3 (시간 되면 5) |
| 3. Asphalt | UCF-101 seed 1 clip #47 첫 frame | `figures/basketball.png` | 3 (시간 되면 5) |

- [x] 같은 clip 번호면 조건($\alpha$, blur)과 상관없이 초기 상태·공 크기·배경 동일, $R$은 별도 난수로 독립 생성
- [x] 조건마다 1,024 clip, 16 frame, 128×128
- [ ] 초기 상태 범위: $\alpha=4$까지 공 전체가 화면 안에 있도록 rejection sampling (GPT가 정하고 preview로 확인)

### 2.3 렌더링 (`render.py`)
- [ ] GPT 지시문 전달
- [ ] subpixel 합성, anti-aliasing (α=0.25 차이가 2.4 px)
- [ ] 좌표 방향 변환 (수식은 위쪽 +, 이미지는 아래쪽 +)
- [ ] 테스트
  - [ ] 유한차분으로 복원한 가속도 = 수식
  - [ ] 첫 frame과 마지막 frame이 $\alpha$와 무관하게 동일
  - [ ] 같은 seed → 같은 출력
- [ ] preview (PNG 격자, GIF, 궤적 그래프) → 눈으로 확인 후 전체 생성

### 2.4 Check B. 감지 확인 (데이터셋마다, 1,024 clip)
- [ ] B-1 = Exp 2 seed 0의 $D_0$ (별도 실험 없음)
- [ ] B-2 = FVD($R$, $V_{\alpha=4}$), seed 0
- [ ] Judge: B-2가 B-1보다 확실히 큰지 (감지 안 되면 그 자체가 결과로 기록)

### 2.5 Exp 2. Physical-error sensitivity
- [ ] 렌더링 → latent → FVD (데이터셋 × 조건 × seed)
- [ ] 결과표 (평균 ± 표준편차), 그래프 (데이터셋 3개 나란히)
- [ ] 인접 단계 paired 차이 (보조, Bonferroni는 보수적임을 명시)
- [ ] `4_extension.md` 결과 채우기
- [ ] Fig. 1 (궤적과 렌더링 예시), Fig. 2 ($\alpha$ vs. FVD)

### 2.6 시간이 부족할 때 축소 순서
1. seeds 5 → 3
2. clip 1,024 → 512
3. blur 조건 제외
4. $\alpha$ 4단계 → 3단계
5. 최후의 수단: 1 seed

---

## 3. Further Extension (If time)
- [ ] Exp 1 seed 3개
- [ ] VideoMAE-v2 feature ablation (2,048 clip 이상 필요)
- [ ] I3D latent 분석 (PCA/t-SNE, clip·각도 단위 분석)
- [ ] blur $\sigma$ sweep
- [ ] Hugging Face에 latent·stats 공개

---

## 4. 일정 (12/21)
| 시간 | 할 일 |
|---|---|
| ~15:30 | ④ Reproduction 결과, A-3 |
| 15:00–18:30 | Part B 렌더링 → Check B → Exp 2 |
| 18:30–22:00 | 보고서 작성 |
| 22:00–23:59 | 검토, eTL 제출 |
