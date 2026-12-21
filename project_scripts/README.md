# FVD는 물리 오차가 커질수록 증가하는가?

**김찬영 · SNU 430.758 · 2026년 가을 · Track E**

[최종 보고서 PDF](../project_report_ChanyoungKim.pdf) · [보고서 소스](../project.tex) · [과제 기준](../project_criteria.md) · [재현 안내](../experiments/README.md)

같은 배경과 초기 조건에서 가속도 오차를 키우자 **11회 모두 I3D FVD가 다섯 단계에 걸쳐 증가했다.** 그러나 Simple과 Asphalt에서는 정상 궤적에 적용한 1픽셀 블러가 가장 큰 물리 오차보다 높은 평균 FVD를 기록했다. Tennis에서는 순서가 반대였다. 따라서 FVD만으로 영상이 물리적으로 얼마나 타당한지 판단하기는 어렵다.

## 보고서에서 실험까지

| 읽을 문서 | 확인할 내용 | 근거 |
|---|---|---|
| [0. 환경](0_environment.md) | 설치, 입력 자료, 결과 보존 | [의존성](../experiments/requirements.txt) |
| [1. 원 논문 설정](1_paper_settings.md) | Ge et al.의 수치와 직접 정한 설정 | [원 논문](https://arxiv.org/abs/2404.12391) |
| [2. 평가 과정](2_eval_pipeline.md) | 샘플링, 특징 추출, 공분산, 시드 | [구현](../experiments/project/) |
| [3. 표 1 재현](3_reproduction.md) | 고정 블러와 프레임별 블러, 특징 추출기 교체 | [Check A](../experiments/result/checkA/stats/checkA.csv) · [결과](../experiments/result/reproduction/stats/) |
| [4. 표 2 확장](4_extension.md) | 가속도 오차 가설과 배경별 검증 | [66개 점수](../experiments/result/extension/stats/all_seeds/extension.csv) · [평균과 표준편차](../experiments/result/extension/stats/all_seeds/summary.csv) |
| [5. 해석과 한계](5_further_extension.md) | 결과가 설명하지 못하는 부분과 후속 대조 실험 | [보고서 결론](../project_report_ChanyoungKim.pdf#page=4) |

## 수치와 그림 확인

저장소 최상위에서 다음 명령을 실행한다. 첫 번째 명령은 Python 표준 라이브러리로 표 1의 재현값, Check A의 기준선, 표 2의 시드별 순서와 18개 평균·표본 표준편차를 검사한다.

```bash
python experiments/scripts/check_report.py
```

[그림 2](../README.md#rendered-examples-and-plots)의 두 그래프는 의존성 설치 후 아래 한 줄로 복원할 수 있다. 새 출력 폴더를 지정한다.

```bash
python experiments/scripts/check_report.py --plots rebuilt-plots
```

[그림 1](../README.md#rendered-examples-and-plots)의 GIF와 프레임 격자는 [격리된 실행 환경](../experiments/README.md)에서 시드 1의 UCF 캐시를 준비한 다음 `experiments/`에서 생성한다. 이 명령은 안내서의 개별 미리보기 단계를 대체한다.

```bash
python -m project.render --preview --dataset all --seed 0
```

## 최종 체크리스트

체크 표시는 저장소에서 확인한 범위에 한정한다. 빈 칸은 제출 기록이나 채점 기준의 추가 확인이 필요한 항목이다.

- [x] **트랙 선택** · 최종 보고서는 Track E다. [제안서](../proposal.tex)에는 Track G 승인 요청으로 기록되어 있다. 변경 승인 여부는 저장소에서 확인할 수 없다.
- [x] **재현 대상** · Ge et al. (CVPR 2024)의 UCF-101 실험과 [세 지표의 변화율](3_reproduction.md)을 비교했다.
- [ ] **12월 2일 제안서 제출** · [제안서 소스](../proposal.tex)에 문제, 방법, 기준선과 지표, 데이터, 기대 결과, 계산 계획이 있다. 제출본의 1쪽 분량과 eTL 접수 시각은 별도 확인이 필요하다.
- [x] **계산 예산** · 보고서 기준 RTX A6000 한 대에서 사전학습 모델 추론에 약 5 GPU-hours를 사용했다. 예산은 약 10 GPU-hours다.
- [x] **재현 차이** · FID 변화의 부호 차이와 두 FVD 변화율의 차이를 [표본 및 블러 설정](3_reproduction.md)과 함께 논의했다.
- [x] **확장 가설** · [동일한 배경과 시드에서 오차에 따라 FVD가 엄격히 증가하는지](4_extension.md) 검증했다.
- [x] **여러 시드와 분석** · 확장 실험에서 5·3·3개 시드와 ±1 표본 표준편차를 보고했다. 표 1의 특징 추출기 교체와 [블러 비교의 한계](5_further_extension.md)도 분석했다. 표 1의 왜곡 실험은 시드 0 한 번이다.
- [ ] **NeurIPS 형식과 그림** · [소스](../project.tex)는 NeurIPS 2026 preprint 양식이고 PDF는 4쪽이다. PDF에는 캡션이 있는 표 2개가 있다. GIF와 그래프는 [저장소 보충 그림](../README.md#rendered-examples-and-plots)으로 제공하므로 PDF 본문에 그림이 필수라면 이 항목은 미충족이다.
- [x] **재현 가능한 저장소** · [그림별 명령과 설정 파일](../README.md#report-to-code-mapping), [시드별 입력](2_eval_pipeline.md), [전체 실행 순서](../experiments/README.md)를 제공한다.
- [x] **생성형 AI 공개** · [ChatGPT와 Claude의 사용 방식과 산출물](../README.md#gpu-use-and-ai-disclosure)을 기록했다.
- [ ] **12월 21일 최종 제출** · 최종 PDF와 코드가 저장소에 있다. PDF와 코드 URL이 함께 기한 내 접수되었는지는 eTL 기록으로 확인해야 한다.
- [x] **개인 프로젝트** · 보고서에 저자 한 명이 기재되어 있다. 발표 없음과 Assignments 20% 반영은 [수업 운영 기준](../project_criteria.md)이다.
