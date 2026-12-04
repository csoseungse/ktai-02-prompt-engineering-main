# 모델 설정과 오류

[목차](README.md) · [준비](SETUP.md)

01에서 실제 연결한 모델 ID와 키를 02의 .env에 넣습니다. 모델 지원·가격·무료 한도는 수업 전에 제공사에서 확인하세요.

| provider | 필요한 설정 |
|---|---|
| openai | OPENAI_API_KEY, OPENAI_MODEL |
| gemini | GEMINI_API_KEY, GEMINI_MODEL |
| qwen·kt | 기존 로컬 모델, 실행 중인 ktai-ollama, OLLAMA_PORT |

## 오류가 나오면

- **404** — 모델 ID 오타·지원 종료·계정 접근 권한을 확인합니다.
- **키·권한 오류** — 사용할 계정과 키 설정을 확인합니다.
- **한도 오류** — 계정의 사용량·무료 한도를 확인합니다.
- **로컬 연결 실패** — 컨테이너·모델 목록·호스트 포트를 확인합니다.

.env를 저장한 뒤 다시 실행하세요. 질문할 때 오류와 모델명을 알려 주고 API 키는 가립니다. 모델을 바꿨다면 실습 기록에도 모델명을 적습니다.

[OpenAI 모델](https://developers.openai.com/api/docs/models) · [지원 종료 일정](https://developers.openai.com/api/docs/deprecations) · [Gemini 모델](https://ai.google.dev/gemini-api/docs/models)
