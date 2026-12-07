# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """
앱 점검은 12월 8일에 진행하기로 했다. 
공지문 작성은 민수가 맡는다. 공지 발송 기한은 미정이다. 
야간 점검도 제안했으나 확정하지 않았다.
"""


# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """
회의 메모에서 결정 사항만 추출하세요. 
결정 사항, 담당자, 기한의 세 열을 가진 마크다운 표로 작성하세요. 
제안과 확정 결정을 구분하고 확정된 일만 표에 넣으세요. 
없는 정보는 미정으로 쓰세요. 날짜를 추측하지 마세요.
</think> 는 제발 출력하지 말아줘
"""

print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)
