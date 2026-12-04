# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "kt"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """12월 2일 10:00~10:15 로그인 API 오류율 8%. 기존 로그인 세션은 유지. 원인 조사 중. 재시도하면 성공할 수 있음. 완전 복구 여부는 아직 확인하지 못함."""
audience = "개발팀"  # 개발팀으로 바꾸고 사실과 표현을 비교하세요.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """
지정 독자를 위한 장애 안내를 작성하세요. 
고객이면 영향·현재 상태·고객이 할 일을 쉬운 말로 각각 한 줄 쓰세요. 
개발팀이면 관측 사실·미확인 사항·확인 과제를 각각 한 줄 쓰고 원문 수치를 유지하세요. 
제안한 과제는 실제 수행한 조치와 구분하세요. 원인과 복구 시각이 확인되지 않았다면 확인 중이라고 쓰세요.
"""

question = "독자: " + audience + "\n장애 메모:\n" + question
print("\n실행 모드: 실제 LLM")
# print("보낸 공통 지시:\n", instructions)
# print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)
