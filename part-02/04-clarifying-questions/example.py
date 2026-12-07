# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """만 22세이고 Python 기초를 수료했습니다. 신청 가능한가요?"""

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """교육 신청 조건은 만 19세 이상이며 Python 기초 수료입니다. 
입력으로 두 조건을 확인할 수 있으면 가능 또는 불가와 이유를 쓰세요. 
빠진 조건만 질문하고 이미 주어진 정보를 되묻지 마세요. 판단에 필요 없는 개인정보는 요청하지 마세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)
