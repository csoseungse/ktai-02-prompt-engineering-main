# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """[R1] 수령 후 7일 이내 미개봉 상품은 환불 가능.
[R2] 개봉 상품은 초기 불량이 확인된 경우에만 환불 가능.
문의: 어제 받았고 개봉하지 않았습니다. 환불 가능한가요?"""




# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """제공 규정만 사용해 환불 문의에 답하세요. 적용 조건과 결론, 근거 문서 ID를 쓰세요. 규정에 없는 사유는 판단 보류와 필요한 확인 질문으로 답하세요. 같은 조건의 규정이 충돌하면 어느 쪽도 임의 선택하지 말고 충돌을 표시하세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)
