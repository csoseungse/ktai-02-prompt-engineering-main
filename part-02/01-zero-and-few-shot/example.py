# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """로그인은 되는데 청구 금액이 잘못 표시되어 있어요."""

instruction_a = """문의의 핵심 목적을 요금, 배송, 계정, 기타 중 하나로 분류하고 분류만 출력하세요. 언급된 단어보다 해결하려는 문제를 기준으로 하세요."""
# A와 같은 규칙에 예시만 추가합니다.
examples = """예시: 청구 금액을 설명해 주세요. → 요금
예시: 송장에는 배송 완료인데 못 받았어요. → 배송
예시: 비밀번호를 잊었어요. → 계정
예시: 채용 공고는 어디서 보나요? → 기타"""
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
