# Mini-project Todo (최소 버전) — FVD Sensitivity to Physical Plausibility

- **Track:** E. Evaluation and memorization (L19–20)
- **마감:** Mon 12/21 — 4페이지 report + code URL, eTL 제출
- **원칙:** Stage 1만으로도 제출 가능한 report가 되게 한다. Stage 2는 Stage 1이 끝난 뒤에만 시작한다.

---

## Stage 1 — 최소 완성본 (무조건)

### 0. 정리 (30분)
- [ ] Track을 **Track E**로 수정
- [ ] Report에 extension 수식 명시: $a_\alpha(\tau)=-g+\alpha g\cos(2\pi\tau)$, $g=1.5$, $\alpha\in\{0,0.25,0.5,1\}$, 최대 편차 $\approx 9.73\alpha$ px
- [ ] Ge et al. 논문에서 확인: clip 길이, 해상도, S/ST kernel 분포, severity 5단계 정의, S→ST 평균 방식
  - 완전히 같지 않아도 됨. 다른 점은 표 하나로 기록 (rubric: "or the gap is explained")

### 1. Synthetic pilot 먼저 (반나절, 가장 위험한 단계를 먼저 확인)
- [ ] `render.py`: 포물선 영상 → `(B,T,H,W,C)` uint8 `.npy`
  - 조건: $\alpha\in\{0,0.25,0.5,1\}$, positive control $\alpha=4$, 정상 + blur $\sigma=1$
  - 같은 시드 안에서 초기 상태와 외관을 짝지어 맞춤, 화면 이탈 방지
- [ ] `features.py`: cdfvd의 I3D로 feature 추출 → 세트마다 `.npy`로 저장 → FD 직접 계산
  - 세트마다 새로 계산 (cdfvd의 stats 누적·중복 샘플링 문제 회피)
  - cdfvd 주의: `compute_fvd`/`add_*_stats`는 stats를 계속 누적하고, `n_fake`(기본 2048)가 차면 이후 feature를 에러 없이 버림
  - cdfvd 주의: loader 사용 시 영상 수가 `n_fake`보다 적으면 중복 샘플링 → `n_fake='full'` 또는 1024 지정
  - I3D 입력은 224×224 bilinear resize, feature는 400차원 logits (report에 명시)
- [ ] 128 clip으로 확인
  - [ ] **Null baseline**: 정상 vs. 독립 정상 세트
  - [ ] **Positive control** $\alpha=4$의 FVD가 null보다 확실히 큰가?
  - 안 되면: 물체 크기·배경 대비부터 조정

### 2. Extension 본 실험
- [ ] 조건마다 1,024 clip, **시드 5개**
- [ ] 각 시드에서 FVD($\alpha$), FVD(blur), FVD(null)
- [ ] 인접 수준 차이의 paired $t$ CI (Bonferroni, 비교 3개)
- [ ] PIS-state는 상태에서 바로 계산 (수직 가속도의 일정성, 몇 줄짜리 코드)

### 3. Reproduction (UCF-101 다운로드는 1단계와 동시에 백그라운드로)
- [ ] `corrupt_ucf.py`: S (모든 frame에 같은 kernel) / ST (frame마다 새 kernel) motion blur
- [ ] UCF-101 2,048 clip, severity 5단계, **시드 1개로 먼저**
- [ ] I3D FVD로 S→ST 평균과 변화율을 계산해 논문 수치와 비교
- [ ] frame-level FID는 `clean-fid` 같은 기존 라이브러리를 그대로 사용 (직접 구현하지 않음)

### 4. 그림과 표 3개만
- [ ] **Tab. 1** Reproduction: Published vs. Ours (FID, FVD의 S·ST·Δ%)
- [ ] **Fig. 1** 실험 설계: $\alpha$별 $y(t)$ 궤적 overlay + 대표 frame 몇 장
- [ ] **Fig. 2** Main: x = $E_\alpha$, y = FVD
  - 시드별 점 + 평균 + CI
  - 수평선: null baseline, blur $\sigma=1$
  - 점: positive control $\alpha=4$
  - 인접 수준 판정 (increase / unresolved)은 caption이나 본문에 기술

### 5. 제출
- [ ] 4페이지 report
- [ ] README: 그림마다 명령 하나, 고정 seed, config
- [ ] AI Disclosure
- [ ] eTL 제출

---

## Stage 2 — 시간이 남으면 (이 순서대로)

1. [ ] Reproduction 시드 3개로 확대
2. [ ] **Ablation: VideoMAE-v2 (self-supervised pretrain → SSv2 fine-tune, ViT-g)로 feature 교체** (렌더링한 clip 재사용, `features.py`의 model만 변경) → Tab. 2
3. [ ] Extension 시드 10개로 확대
4. [ ] Extension에서 frame-level FID 대조군 ($\alpha$에 대해 평평한지 확인)
5. [ ] blur $\sigma$ sweep $\{0.5, 1, 2\}$ → FVD exchange rate
6. [ ] Positive control 추가 (시간 역재생, 정지 영상)
7. [ ] PIS-video (tracking) subset 검증
8. [ ] Fig. Reproduction severity 곡선, 부록 실패 사례

---

## Stage 1에서 일부러 뺀 것과 그 이유
| 뺀 것 | 이유 |
|---|---|
| PIS-video (tracking) | 구현이 무겁고, ground truth $E_\alpha$와 PIS-state로 본 질문에 답할 수 있음 |
| VideoMAE ablation | ViT-giant라 가중치가 크고 연산량이 많음. clip은 재사용 가능하니 나중에 붙이기 쉬움 |
| $\sigma$ sweep | $\sigma=1$ 하나로도 "blur vs. physical error" 비교는 성립 |
| Extension FID | 외관이 설계상 고정되어 있음 (같은 renderer, paired 외관) |
| 시간 역재생, 정지 영상 | $\alpha=4$ 하나로 positive control 역할을 함 |
| bootstrap | 시드를 늘리는 쪽이 더 단순함 |
