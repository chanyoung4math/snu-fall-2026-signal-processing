# Mini-project Todo — FVD Sensitivity to Physical Plausibility

- **Track:** E. Evaluation and memorization (L19–20)
- **마감:** Mon 12/21 — 4페이지 report + code URL, eTL 제출

---

## 1) 무조건 해야 할 것

### 0. 정리
- [ ] Report 헤더의 Track을 "Track G (approval requested)"에서 **"Track E"**로 수정
- [ ] Report에 extension 수식과 값을 다시 명시
  - $a_\alpha(\tau)=-g+\alpha g\cos(2\pi\tau)$, $g=1.5$, $\alpha\in\{0,0.25,0.5,1\}$
  - 최대 편차 $\approx 9.73\alpha$ px (128×128 기준), $E_\alpha = 2\alpha/\pi$
- [ ] 모든 $\alpha$와 초기 상태에서 물체가 화면 밖으로 나가지 않도록 초기 상태 범위 설정
- [ ] PIS 문장 수정: "PIS로는 더 나쁜데 FVD로는 더 좋게 평가되는가"
  - 낮은 PIS = 나쁨, 낮은 FVD = 좋음

### 1. Ge et al. 구현과 설정 확인
- [ ] 사용할 FVD evaluator 구현을 확정하고 report에 명시 (Ge et al.의 공식 코드 저장소가 있으면 그것을 우선 사용)
- [ ] I3D 입력 규격 확인: resize 해상도, 입력 frame 수, 정규화 방식
- [ ] 논문 본문과 부록에서 아래 항목 확인
  - [ ] clip 길이 (frame 수, FPS)
  - [ ] 해상도
  - [ ] corruption kernel 분포 (S: 모든 frame에 고정, ST: frame마다 새로 샘플링)
  - [ ] severity 정의 (5단계의 의미)
  - [ ] S→ST 평균 방식: 133.15→133.69 (FID), 1460.18→1705.27 (FVD)가 어떤 평균인지
  - [ ] UCF-101 split과 clip sampling 방식
- [ ] 위에서 확인한 내용과 우리 설정의 차이를 표로 기록 (report의 각주와 부록에 사용)

### 2. E0 — Pipeline sanity check (128 clip pilot)
- [ ] renderer → I3D feature 추출 → FVD 계산을 끝까지 한 번 실행
- [ ] **Null baseline**: 정상 운동 세트 A와, 독립적으로 샘플링한 정상 운동 세트 B 사이의 FVD (noise floor)
- [ ] **Positive control**: $\alpha=2, 4$, 시간 역재생, 정지 영상 → FVD가 null baseline보다 확실히 커야 함
- [ ] positive control도 구분하지 못하면 물체 크기, 해상도, 배경 대비를 먼저 조정

### 3. E1 — Reproduction (Reproduction 30점)
- [ ] UCF-101 2,048 clip, severity 5단계, 시드 3개
- [ ] 각 severity에서 S/ST의 FID와 FVD
- [ ] severity 평균 S→ST 변화율을 논문 수치와 비교
- [ ] 차이가 있으면 원인 후보 정리 (evaluator, 해상도, kernel, clip sampling)

### 4. E2 — Main: FVD vs. physical error (Extension 30점)
- [ ] $\alpha\in\{0,0.25,0.5,1\}$ + positive control $\alpha=2$, 조건마다 1,024 clip
- [ ] 같은 시드 안에서 초기 상태와 외관을 짝지어 맞추고, reference set은 독립 샘플링
- [ ] 시드는 **최소 5개**
- [ ] 측정: FVD, ΔFVD (정상 대비), 인접 수준 차이의 paired $t$ CI (Bonferroni, 비교 3개)
- [ ] **대조군: frame-level FID**를 같이 계산 ($\alpha$에 대해 평평해야 함)

### 5. E3 — Blur vs. physical error (기본형)
- [ ] 정상 운동 + Gaussian blur $\sigma=1$
- [ ] sharp erroneous ($\alpha=0.25, 0.5, 1$)와 FVD 순위 비교
- [ ] PIS-state 순위와 FVD 순위가 엇갈리는지 확인

### 6. 필수 표와 그림
- [ ] **Fig. 1** 실험 설계: $\alpha$별 frame montage + $y(t)$ 궤적 overlay + $a_\alpha(t)$
- [ ] **Tab. 1** Reproduction: Published vs. Ours, FID/FVD의 S·ST·Δ%
- [ ] **Fig. 3** Main: x = $E_\alpha$, y = FVD (시드별 점, 평균, CI, null baseline 수평선, positive control) + FID 패널
- [ ] **Tab. 2** 인접 수준 비교: ΔFVD, Bonferroni CI, 판정 (increase / unresolved / decrease)
- [ ] **Fig. 4** FVD vs. PIS: normal sharp, sharp erroneous, blurred normal

### 7. 제출물
- [ ] 4페이지 report (NeurIPS style, 모든 그림에 caption)
- [ ] Repository: README에 그림마다 명령 1개, 고정 seed, 보고한 모든 수치의 config
- [ ] AI Disclosure 확인 (ChatGPT, Claude)
- [ ] eTL에 report와 code URL 제출

---

## 2) 시간이 남으면 추가할 것 (우선순위 순)

1. [ ] **$\sigma$ sweep** $\{0.5, 1, 2\}$
   - blur 곡선과 physical-error 곡선을 FVD 축에서 겹쳐 그림 → "blur $\sigma$ 한 단계 = physical error 몇 단계" (FVD exchange rate)
   - Fig. 4에 함께 표시
2. [ ] **시드 추가** (시간 되는 대로, 목표 10개 이상)
   - 시드 안에서 clip을 bootstrap하는 CI를 보조 분석으로 추가
   - 참고: 시드 5개, df = 4, Bonferroni $0.05/3$이면 임계값이 약 4.9로 보수적이라 작은 $\alpha$ 차이는 unresolved로 나오기 쉬움
3. [ ] **Ablation: feature extractor 교체**
   - I3D vs. Ge et al.이 제안한 self-supervised video feature
   - E2/E3의 clip을 그대로 두고 feature만 바꿔 FVD 다시 계산
   - **Tab. 4**: feature별 ΔFVD, 순서 보존 여부, blur 대비 순위
4. [ ] **PIS-video 측정 신뢰도**
   - 조건마다 64 clip subset에서 tracking 기반 PIS-video vs. PIS-state
   - **Tab. 3**: 위치 추적 오차 (px), 가속도 추정 오차, 상관계수
5. [ ] **Fig. 2** Reproduction severity 곡선 (S vs. ST, FID와 FVD 두 패널)
6. [ ] 부록: 실패 사례 (tracking 실패, 화면 밖 이탈 등)

---

## 시간이 부족할 때 줄이는 순서
PIS-video → ablation → $\sigma$ sweep (기본 $\sigma=1$만 유지) → extension clip 수 512개
