# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "규정: 수령 후 7일 이내 미개봉 상품만 환불 가능.\n문의: 상품을 환불하고 싶어요.",
    "규정: 수령 후 7일 이내 미개봉 상품만 환불 가능.\n문의: 이틀 전에 받은 미개봉 상품입니다.",
    "규정: 수령 후 7일 이내 미개봉 상품만 환불 가능.\n문의: 10일 전에 받은 상품입니다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

instruction_a = """규정에 따라 환불 문의에 답하세요."""
# B에 추가하는 조건 하나만 고칩니다. 질문과 모델은 고정합니다.
extra_rule = """모든 답변 끝에 확인 질문을 붙이세요."""
instruction_b = instruction_a + "\n" + extra_rule

# 실제 요청 두 건입니다. A/B 출력 모두 비교 기록에 남습니다.
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instruction_a)
print("보낸 입력:\n", question)
answer_a = call_model(question, instructions=instruction_a, version="A", provider=provider)
print("A 실제 답변:\n", answer_a)
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instruction_b)
print("보낸 입력:\n", question)
answer_b = call_model(question, instructions=instruction_b, version="B", provider=provider)
print("B 실제 답변:\n", answer_b)
