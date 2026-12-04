# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model
from checks import check_json  # 준비된 형식 검사. 내용 평가는 직접 합니다.

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """[R1] 수령 후 7일 이내 미개봉 상품은 환불 가능.
[R2] 배송 위치는 운송장 번호로 조회.
문의: 상품을 환불하고 싶습니다."""

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """규정만 사용해 문의를 처리하세요. category는 환불·배송·계정·기타, action은 안내·확인질문 중 하나입니다. 충분한 근거가 있으면 안내하고 없거나 충돌하면 필요한 확인 질문을 쓰세요. JSON 객체 하나로 category, action, answer, evidence_ids를 출력하세요. evidence_ids는 실제 사용한 규정 ID의 문자열 배열이며 근거가 없으면 빈 배열입니다. 승인·발송 등 실제 처리 완료를 선언하지 마세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)

check_json(answer, 'helpdesk')
