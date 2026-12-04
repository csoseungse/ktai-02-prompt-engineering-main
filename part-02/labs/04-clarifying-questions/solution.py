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

# 해설: 결론을 이미 내릴 수 있는 경우를 먼저 정의했습니다. 미충족이 확인됐는데도 다른 정보를 계속 묻는 일을 줄입니다. 실제 접수나 신원 확인 기능은 이 예제에 포함되지 않습니다.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """교육 조건은 만 19세 이상과 Python 기초 수료를 모두 만족하는 것입니다. 하나라도 명시적으로 미충족이면 불가와 해당 이유를 안내하세요. 모두 만족하면 가능이라고 답하세요. 미충족이 확인되지 않았으나 빠진 정보가 있으면 그 정보만 확인 질문하세요. 이미 알려 준 나이·수료 여부는 묻지 말고 이름·연락처는 요구하지 마세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
print("실제 답변:\n", answer)
