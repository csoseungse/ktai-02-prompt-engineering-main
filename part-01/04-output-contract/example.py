# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model
from checks import check_json  # 준비된 형식 검사. 내용 평가는 직접 합니다.
import json 

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """2026년 12월 8일에 보안 점검을 진행합니다. 담당자는 유나입니다."""

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """일정에서 title, date, owner를 추출해 JSON 객체 하나만 출력하세요. 세 키를 모두 포함하세요. 
date는 원문에 연·월·일이 모두 있는 경우 YYYY-MM-DD 문자열로 쓰고 그 외에는 null로 쓰세요. owner도 없으면 null입니다. 
코드 블록과 설명을 붙이지 마세요."""
print("\n실행 모드: 실제 LLM")
# print("보낸 공통 지시:\n", instructions)
# print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
#json

# print("실제 답변:\n", answer)

check_json(answer, 'schedule')
json_data = json.loads(answer)


print(json_data["owner"])
# print(f"{json_data['title']}인 사람은 {json_data['date']}에  {json_data['owner']}님이다")