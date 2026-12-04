# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "qwen"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """로그인이 안되요."""

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """당신은 고객 문의 분류기입니다. 
청구 금액이나 요금 문의는 [청구]로 분류하세요 
계정 로그인 문제는 [계정]으로 분류하세요
출력은 반드시 [청구] 또는 [계정]으로만 하세요.
"""

print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)
