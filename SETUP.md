# 02 실습 준비

[목차](README.md) · [실행·제출](ONLINE-CLASS.md)

01의 Python·VS Code·API 키를 사용합니다. 로컬 모델을 선택하면 기존 ktai-ollama와 받은 Qwen·KT도 사용합니다.

## 1. 폴더 열기

ZIP을 풀고 VS Code의 **File → Open Folder**로 교과 전체를 엽니다.

- Windows 예시 — C:\ktai\ktai-02-prompt-engineering
- macOS 예시 — 홈 아래 ktai/ktai-02-prompt-engineering

README.md·common·part-01이 함께 보여야 합니다.

## 2. 환경 설치

교과 최상위에서 **Terminal → New Terminal**을 엽니다. 기존 02 환경이 있으면 그대로 씁니다.

Windows

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

**Python: Select Interpreter**에서 02의 .venv를 선택합니다.

## 3. 키와 모델 설정

최상위 .env.example을 .env로 복사하고 01에서 연결한 값을 입력하세요.

```dotenv
OPENAI_API_KEY=내_OpenAI_키
OPENAI_MODEL=사용할_모델_ID
GEMINI_API_KEY=내_Gemini_키
GEMINI_MODEL=사용할_모델_ID
OLLAMA_PORT=11434
```

사용하지 않는 제공사의 키는 비워 둡니다. 로컬 포트를 01에서 바꿨다면 같은 번호를 씁니다. 모델·권한 오류는 [모델 안내](API-MODELS.md)를 참고하세요.

## 4. 실제 답변 받기

[첫 example.py](part-01/01-prompt-design/example.py)를 열고 ▶ **Run Python File in Terminal**을 실행합니다.

**보낸 지시 → 보낸 입력 → 모델명 → 실제 답변**을 확인하세요. 기본 provider는 openai입니다. gemini·qwen·kt도 선택할 수 있습니다. 로컬을 쓰려면 Docker Desktop에서 ktai-ollama를 Start합니다.

요청에 실패하면 오류 안내가 나옵니다. .env를 저장하고 설정을 확인한 뒤 다시 실행하세요. 결과는 최상위 outputs에 저장됩니다.
