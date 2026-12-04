# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """지난달 합계 32,000원, 이번 달 합계 35,000원. 이번 달 부가서비스 3,000원. 지난달 항목별 내역 없음."""

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """제공된 수치만으로 청구액 증가분을 계산하세요. 증가 원인은 항목별 이전 내역이 없으면 미확인이라고 쓰세요. 증가액과 원인을 각각 한 줄로 답하세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)
