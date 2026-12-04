# 02 · 프롬프트 엔지니어링

01에서 모델 연결을 배웠습니다. 02에서는 **업무 규칙을 설계하고 여러 입력으로 시험하며 프롬프트를 개선**합니다. 총 22시간, 문서 원안 연번 4입니다.

[준비](SETUP.md) · [실행·제출](ONLINE-CLASS.md) · [용어](CONCEPTS.md) · [모델·오류](API-MODELS.md) · [복습·도전](CHALLENGES.md)

| 순서 | 내용 | 시간 |
|---|---|---|
| [Part 01](part-01/README.md) | 작업·독자·입력 경계·JSON·템플릿 | 8시간 |
| [Part 02](part-02/README.md) | 예시·분류 기준·근거·확인 질문·작업 분해 | 8시간 |
| [Part 03](part-03/README.md) | 검토·A/B·인젝션·모델 비교·종합 실습 | 6시간 |

## 진행 방법

1. 단원 README를 읽고 **example.py**를 실행합니다.
2. 연결 랩의 **practice.py**에서 프롬프트를 고칩니다.
3. 입력 세 개로 시험하고 **review.md**에 결과를 적습니다.
4. **solution.py**와 설계 이유를 비교합니다.

예제·랩·답안은 실제 LLM을 호출합니다. 보통 1건, A/B는 2건입니다. 단계형은 중간 응답을 확인하고 y를 입력하면 다음 요청을 보냅니다. API 비용·무료 한도는 계정에서 확인하세요.

## 01에서 이어 쓰기

Python·VS Code·API 키와 로컬 모델을 사용합니다. 02의 .venv와 .env는 [SETUP](SETUP.md)에서 준비합니다. 01의 지시·질문 문자열 연결은 02에서 `call_model(question, instructions=instructions)`로 확장합니다.

question은 이번 자료, instructions는 공통 규칙입니다. provider로 openai·gemini·qwen·kt 중 준비된 모델을 선택합니다.

## 공통 코드와 기록

| 위치 | 역할 |
|---|---|
| 각 단원·랩의 api.py | `from api import call_model` 연결 |
| common/model_runner.py | 요청·실행 기록 |
| common/providers.py | 실제 모델 통신 |
| 최상위 .env | 키·모델·포트 설정 |
| outputs/prompt-runs.jsonl | 성공·실패 기록 |

교과 폴더 전체를 함께 사용합니다. 03에서 내 기록을 읽으려면 JSONL을 03의 data/my-prompt-runs.jsonl로 복사하세요. 03의 제공 샘플로도 진행할 수 있습니다.
