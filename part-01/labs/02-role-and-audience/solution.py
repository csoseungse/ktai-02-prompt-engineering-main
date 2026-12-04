# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "결제 승인 응답이 평소보다 5초 늦다. 중복 결제는 확인되지 않았다. 원인은 조사 중이다.",
    "이미지 업로드가 실패한다. 텍스트 작성은 가능하다. 복구 시각은 미정이다.",
    "서비스 접속 오류가 줄었으나 정상화 검증은 끝나지 않았다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: 독자에 따라 항목을 다르게 지정했습니다. 제안과 사실을 분리하도록 해, 모델이 제시한 점검 항목을 실제 수행한 조치로 오해하지 않게 합니다.
audience = "고객"  # 개발팀으로 바꾸고 사실과 표현을 비교하세요.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """지정 독자에 맞게 장애 메모를 다시 쓰세요. 고객이면 영향·현재 상태·다음 행동의 세 항목을 쉬운 말로 쓰세요. 개발팀이면 관측 사실·미확인 정보·확인 과제의 세 항목으로 쓰고 원문 수치를 유지하세요. 제안한 확인 과제는 관측 사실과 분리하세요. 원인·복구 시각·중복 결제 여부를 새로 만들어 내지 마세요."""
question = "독자: " + audience + "\n장애 메모:\n" + question
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
print("실제 답변:\n", answer)
