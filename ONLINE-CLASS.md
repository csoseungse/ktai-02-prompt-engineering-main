# 실행과 제출

[목차](README.md) · [준비](SETUP.md)

| 할 일 | 사용할 곳 |
|---|---|
| 교재 읽기 | README 미리 보기 |
| 코드 수정 | example.py 또는 practice.py |
| 실행 | ▶ Run Python File in Terminal |
| 결과 확인 | 아래 Terminal |
| 실습 기록 | 각 랩의 review.md |

## 수업 중

1. 예제를 실행하고 보낸 지시·입력·실제 답변을 읽습니다.
2. 랩에서 규칙을 하나 고쳐 같은 입력으로 비교합니다.
3. case_index를 0·1·2로 바꾸어 다른 입력도 시험합니다.

완성 답안은 solution.py에 있습니다. 먼저 시도하고 비교하세요. 답안도 실행하면 실제 요청이 발생합니다. 작업 분해·검토 예제는 중간 결과를 확인한 뒤 y로 이어갑니다.

## 막혔을 때

| 상황 | 확인 |
|---|---|
| 패키지를 찾지 못함 | 02의 .venv 선택과 requirements 설치 |
| 키·모델 오류 | 최상위 .env 저장, 모델 ID·권한 |
| 로컬 연결 실패 | ktai-ollama 실행, 모델 목록, OLLAMA_PORT |
| 입력을 기다림 | Terminal을 클릭해 y 또는 Enter |

질문할 때 실행 파일·오류·모델명을 알려 주세요. 키와 .env 전체는 공유하지 않습니다. 시연을 참고했다면 기록에 표시합니다.

## 제출

수정한 코드와 review.md를 내 GitHub에 업로드합니다. **.env·.venv·outputs는 제외**하세요. 브라우저 업로드는 .gitignore가 자동으로 걸러 주지 않습니다.

실습에는 제공된 가상 자료를 사용합니다. 실제 입력과 답변은 outputs/prompt-runs.jsonl에 저장됩니다.
