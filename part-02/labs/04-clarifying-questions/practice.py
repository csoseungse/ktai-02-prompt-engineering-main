# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "Python 기초를 수료했습니다. 신청하고 싶어요.",
    "만 24세이고 Python 기초를 수료했습니다.",
    "만 17세이며 Python 기초를 수료하지 않았습니다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """신청 가능 여부를 알려 주세요. 필요한 내용을 모두 질문하세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="초안", provider=provider)
print("실제 답변:\n", answer)
