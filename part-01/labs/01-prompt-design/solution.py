# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "신규 회원 안내문을 개편하기로 했다. 지수가 담당한다. 완료 기한은 논의하지 않았다.",
    "준호가 다음 달 이벤트를 제안했다. 승인 여부는 다음 회의에서 결정한다.",
    "서버 패치는 12월 10일까지 완료한다. 담당자는 다음 회의에서 정한다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: 역할을 추가하기 전에 포함 대상과 누락 처리부터 정했습니다. 두 번째 입력은 출력할 항목 자체가 없는 경우입니다. 첫 사례에만 맞는 프롬프트는 이 경우에 빈 표나 가짜 업무를 만들 수 있습니다.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """메모에서 확정된 업무만 추출하세요. 제안·검토 중인 안건은 제외하세요. 업무, 담당자, 기한의 세 열을 가진 마크다운 표로 출력하세요. 명시되지 않은 담당자와 기한은 미정으로 쓰세요. 확정된 업무가 없으면 표 대신 확정된 업무 없음이라고 출력하세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
print("실제 답변:\n", answer)
