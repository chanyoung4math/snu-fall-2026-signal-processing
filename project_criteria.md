------------------------------------------------------------------------

# Lecture 23 — Mini-project 기준 정리 (슬라이드 25~30)
### 430.758 (002) Topics in Signal Processing · Generative Diffusion Models
### Instructor: Se Young Chun (sychun@snu.ac.kr)

------------------------------------------------------------------------

※ 원문 표현은 괄호 안에 영어로 함께 적었습니다.
※ [메모]로 표시한 부분은 슬라이드에 파란색으로 덧붙여진 필기 메모입니다.


------------------------------------------------------------------------
[슬라이드 25] Mini-project: reproduce, then extend (재현한 뒤 확장)
------------------------------------------------------------------------
핵심: 이 수업에서 다룬 결과 하나를 재현하고, 한 단계 더 밀어붙인 뒤, 짧은 논문으로 작성한다.
     (Reproduce one result from this course, push it one step further, and write it up as a short paper.)

1. Reproduce (재현) — 수업에서 다룬 방법 하나 (one method from the course)
   - 강의 예제나 논문의 수치와 대조해 확인할 수 있는 결과여야 함
     (a result you can check against a lecture example or the paper's numbers)
   - [메모] select paper (not yours) — 본인 논문이 아닌 논문을 선택

2. Extend (확장) — 한 단계 더 (one step beyond)
   - 새로운 설정(a new setting), ablation, 또는 강의에서 지적한
     약점에 대한 개선(a fix for a weakness the lecture named)

3. Write (작성) — 4페이지 논문 (a 4-page paper)
   - NeurIPS 스타일
   - 수업 중 발표 없음 (no in-class presentation; Lecture 01에서 공지한 대로)
   - [메모] NeurIPS 이름만 지우고 스타일로... 발표는 안 할듯...

FORMAT
   - 개인 프로젝트 (Individual project)
   - Assignments 항목(20%)에 반영
   - 예산: 약 10 GPU-hours (GPU 1개 또는 Colab)
   - 작은 데이터 또는 사전학습 모델 사용 (슬라이드 30 참고)


------------------------------------------------------------------------
[슬라이드 26] Schedule and what to submit (일정 및 제출물)
------------------------------------------------------------------------
핵심: 마감은 두 번 — 12/4에 1페이지 proposal, 12/21에 4페이지 report + 코드.

(1) Mon 11/23 (공지일) — tracks and rules
    - 프로젝트 공지. track을 고르고 해당 논문 읽기 시작

(2) Wed 12/2 — Proposal, 1페이지, eTL 제출
    proposal에 들어갈 항목:
      - 문제 (problem)
      - 재현할 방법 (method to reproduce)
      - baseline과 metric
      - 데이터 (data)
      - 기대 결과 (expected result)
      - 계산 계획 (compute plan)

(3) 수업 후 — 오피스아워, 선택사항(optional)
    - 실라버스대로 사전 약속 필요: sychun@snu.ac.kr

(4) Mon 12/21 — Final report + 실행 가능한 저장소 링크
    (final report and a link to a runnable repository)
    - 4페이지 + 코드, eTL 제출
    - [메모] 4 page & Code URL


------------------------------------------------------------------------
[슬라이드 27] Tracks (주제 트랙)
------------------------------------------------------------------------
핵심: 모든 track은 이미 들은 강의에서 출발한다. 하나를 고르거나 직접 제안.

A. Reward alignment (L21–22)
   - best-of-K (L22의 best-of-N), SMC, adjoint matching을 2-D mixture에서
   - 정확한 p*까지의 거리 측정 (distance to the exact p*)

B. Inverse problems (L15–16)
   - DPS, ΠGDM, projection을 MNIST 또는 64×64 얼굴 이미지에서
   - 각 방법의 bias 측정

C. Fast sampling (L05, L08, L10)
   - solver와 step 수 비교, 또는 소규모 distillation
   - quality vs steps

D. Couplings and straightness (L06, L11–12)
   - flow matching에서 independent coupling vs OT coupling
   - path curvature vs steps

E. Evaluation and memorization (L19–20)
   - 작은 모델에서 FID bias 또는 memorization test 재현

F. Time (L23–24)
   - Moving MNIST에서 toy video model, 또는
   - 2-D task에서 diffusion policy

G. Your own topic (자유 주제)
   - eTL 논문 목록 중 하나를 확장
   - proposal 단계에서 승인 필요 (needs approval at the proposal stage)


------------------------------------------------------------------------
[슬라이드 28] What a good proposal looks like (좋은 proposal의 예)
------------------------------------------------------------------------
핵심: 좋은 proposal은 무엇을 재현하는지, 성공을 어떻게 측정하는지,
      확장 하나가 무엇을 검증하는지를 밝힌다.

예시 — TRACK A: reward alignment on a 2-D mixture
  - Problem: reward r(x) = -||x - x*||^2 (x*는 고정된 목표점)를 갖는
    2-D Gaussian mixture에서 best-of-K sampling, SMC steering,
    adjoint matching을 비교
    (슬라이드에서 이 줄의 끝부분이 잘려 있음. "adjoint mat..."까지 보임)
  - Reproduce: Lecture 22의 수치(rare mode에 실린 질량, 평균 reward)를
    먼저 1-D에서, 다음에 2-D에서 재현
  - Metric: 격자 위 KL, Σ_j p̂_j log(p̂_j / p*_j)
      · p̂_j: cell j에 들어간 샘플 비율
      · p*_j: p* ∝ p_ref · e^(r/β) (L21)의 cell j 정확한 질량
      · seed 5개
  - Extension: memoryless가 아닌 noise schedule로 adjoint matching
    (L22, Exercise 3)
  - Compute: CPU 또는 GPU 1개, 2시간 이내
  - Risk: 학습 불안정 → fallback은 1-D 경우

→ proposal 체크리스트: Problem / Reproduce / Metric(+seed 수) /
  Extension / Compute / Risk와 fallback


------------------------------------------------------------------------
[슬라이드 29] How the project is graded (채점 기준, 총 100점)
------------------------------------------------------------------------
핵심: 정확한 재현 + 정직하고 작은 확장이, baseline 없는 야심찬 확장보다 낫다.

(1) Reproduction · 30점 — "baseline을 믿을 수 있는가?"
    - 재현한 수치가 강의나 논문과 일치하거나, 차이가 설명되어 있음

(2) Extension · 30점 — "새로운 단계가 명확한가?"
    - 재현을 넘어서는 잘 정의된 질문 하나 + 명시된 가설(hypothesis)

(3) Experiments and analysis · 25점 — "결과가 질문에 답하는가?"
    - 여러 seed, error bar, ablation
    - 무엇이 실패했고 왜 실패했는지

(4) Writing · 15점 — "같은 수업 학생이 따라올 수 있는가?"
    - 4페이지, caption 달린 그림, 실행 가능한 저장소

흔한 실수 (Common mistakes):
    - 재현한 baseline 없이 확장만 함
    - seed 하나만 사용
    - 수치를 만든 코드 없이 수치만 제시


------------------------------------------------------------------------
# [슬라이드 30] Compute, code and generative AI (계산, 코드, 생성형 AI)
------------------------------------------------------------------------
핵심: 작게 유지하고, 다시 실행 가능하게 만들고, AI 도구가 무엇을 했는지 밝힌다.

1. Compute — 약 10 GPU-hours
   - 작은 데이터셋, 또는 사전학습 모델(예: diffusers)을 inference 용도로만 사용

2. Code — 실행 가능한 저장소 (a runnable repository)
   - 그림마다 명령어 하나씩 적힌 README (one command per figure)
   - 고정된 seed (fixed seeds)
   - 보고한 모든 수치의 config

3. Generative AI — 사용 허용, 단 사용 사실을 밝혀야 함 (allowed, declared)
   - 실라버스대로: 사용한 도구 이름, 사용 방식, 그 도구가 만든 결과물을 명시



------------------------------------------------------------------------
# 최종 체크리스트
------------------------------------------------------------------------

- [ ] track 선택 (A~G; G는 proposal에서 승인 필요)
- [ ] 재현할 방법/논문 선택 (본인 논문 X), 강의 예제·논문 수치와 대조 가능한 결과
- [ ] 12/2(수) proposal 1페이지 eTL 제출
    - problem / method to reproduce / baseline & metric / data /
      expected result / compute plan (+ extension, risk & fallback 권장)
- [ ] 예산 약 10 GPU-hours 이내 (GPU 1개 또는 Colab), 작은 데이터 or 사전학습 모델(inference만)
- [ ] 재현 수치가 일치하거나 차이를 설명
- [ ] 가설이 명시된 확장 질문 하나
- [ ] 여러 seed, error bar, ablation, 실패 원인 분석
- [ ] NeurIPS 스타일 4페이지, caption 달린 그림
- [ ] 저장소: 그림별 명령어가 적힌 README, 고정 seed, 모든 수치의 config
- [ ] 생성형 AI 사용 명시 (도구 / 사용 방식 / 결과물)
- [ ] 12/21(월) final report 4페이지 + 코드 URL eTL 제출
- [ ] 개인 프로젝트, 수업 중 발표 없음, Assignments(20%)에 반영
