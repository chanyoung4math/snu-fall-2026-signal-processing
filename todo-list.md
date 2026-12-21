# 과제 기준별 근거

[과제 기준](project_criteria.md) · [최종 보고서](project_report_ChanyoungKim.pdf) · [실험 안내](experiments/README.md)

## 슬라이드 29

| 항목 | 저장소에서 확인할 내용 | 해석 범위 |
|---|---|---|
| 재현 30점 | [Part A](project_scripts/3_reproduction.md)에서 Ge et al.의 UCF-101 수치와 세 지표를 비교하고 [Check A](experiments/result/checkA/stats/checkA.csv)로 기준선을 점검한다. | FID 변화 부호가 다르다. 표본과 커널 구현 차이는 가능한 설명이며 원인별 기여도는 측정하지 않았다. |
| 확장 30점 | [Part B](project_scripts/4_extension.md)에서 가속도 오차를 키울 때 같은 배경과 시드에서 FVD가 단계마다 증가한다는 가설을 검증한다. | 위치와 속도도 바뀌므로 물리 법칙 자체를 인식했다고 결론 내릴 수 없다. |
| 실험과 분석 25점 | [실행별 수치](experiments/result/extension/stats/all_seeds/extension.csv), [평균과 표본 표준편차](experiments/result/extension/stats/all_seeds/summary.csv), [그래프](README.md#rendered-examples-and-plots)를 제공한다. 특징 추출기를 교체하고 정상 궤적에 블러를 적용한 대조군도 비교한다. | 여러 시드는 확장 실험에 적용했다. 표 1의 왜곡 비교는 시드 0 한 번이며 시드 1은 깨끗한 영상 대조군이다. |
| 글쓰기 15점 | 개인 Track E 보고서 4쪽에 캡션이 있는 표 두 개가 있다. [README](README.md)의 GIF와 그래프는 별도 설명을 붙인 보충 자료다. | PDF 본문에 별도 Figure는 없다. 형식과 가독성은 채점자가 판단한다. |

## 슬라이드 30

- 사전학습 모델 추론에 NVIDIA RTX A6000 한 대를 사용했다. 보고서의 약 5 GPU-hours는 추정치다.
- [실험 설정과 명령](README.md#report-to-code-mapping), [입력 생성 절차](experiments/README.md), [CSV 검증 코드](experiments/scripts/check_report.py)를 함께 제공한다. 원본 UCF-101과 모델 가중치는 별도로 받아야 한다.
- [AI 사용 내역](README.md#gpu-use-and-ai-disclosure)과 보고서 마지막 쪽에 사용 도구와 역할을 명시했다.

## 제출 기록의 범위

[제안서 원본](proposal.tex)에는 문제, 재현 방법, 기준선과 지표, 데이터, 기대 결과, 계산 계획이 있다. 제안서에는 Track G 승인 요청으로, [최종 보고서](project_report_ChanyoungKim.pdf)에는 Track E로 기재되어 있다. 제안서에 있던 PIS는 최종 결과에 포함되지 않는다. 트랙 변경에 대한 수업 측 확인 여부, 실제 제출한 제안서의 페이지 수, 제안서와 최종 PDF 및 코드 URL의 기한 내 접수 여부는 저장소만으로 확인할 수 없다.

[당시 작업 일지](https://github.com/chanyoung4math/snu-fall-2026-signal-processing/blob/b1fbfda95a989401437d775b989e94cc5932cca5/todo-list.md)는 중간 실험과 계획을 보존한 기록이다. 최종 표 2에는 모든 시드의 α = 4 결과를 사용한다.
