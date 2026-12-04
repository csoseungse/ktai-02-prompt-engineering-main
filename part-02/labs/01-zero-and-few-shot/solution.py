# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "비밀번호 변경 문자를 못 받았어요.",
    "송장 조회에서 멈췄는데 어디에 문의하나요?",
    "신규 채용 일정이 궁금합니다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: 키워드가 아닌 고객 목적을 기준으로 삼는 예시를 골랐습니다. 예시가 길어지는 만큼 입력량도 늘어납니다. 항상 few-shot이 더 낫다고 가정하지 않고 실패 사례에서 필요성을 판단합니다.

instruction_a = """문의의 핵심 목적을 요금, 배송, 계정, 기타 중 하나로 분류하고 분류만 출력하세요. 언급된 단어보다 해결하려는 문제를 기준으로 하세요."""
# A와 같은 규칙에 예시만 추가합니다.
examples = """예시: 접속은 되지만 이용료 내역이 궁금해요. → 요금
예시: 주소를 바꿨는데 물건을 못 받았어요. → 배송
예시: 인증이 안 돼 서비스를 못 써요. → 계정
예시: 회사 견학을 신청하고 싶어요. → 기타"""
instruction_b = instruction_a + "\n" + examples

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
