# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "지난달 20,000원, 이번 달 25,000원. 항목별 내역 없음.",
    "지난달 기본료 20,000원·부가서비스 0원. 이번 달 기본료 20,000원·부가서비스 3,000원.",
    "이번 달 30,000원. 지난달 내역 없음."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: provider만 바꿔 원래 결과를 비교한 뒤 프롬프트 조정을 별도로 수행합니다. 산술 결과는 Python이나 계산기로 검산합니다. API와 로컬의 속도 차이는 이번 실행 관찰로 기록합니다.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """제공 자료만으로 이번 달 합계에서 지난달 합계를 빼 증가액을 구하세요. 합계를 산출할 정보가 없으면 증가액 미확인이라고 쓰세요. 항목별 두 달 내역이 모두 있어 차이를 설명할 수 있을 때만 원인을 안내하고 그 외에는 원인 미확인이라고 쓰세요. 증가액과 원인의 두 줄로 출력하세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
print("실제 답변:\n", answer)
