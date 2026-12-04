# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "다은은 12월 9일까지 배포 점검표를 작성한다.",
    "준호가 공지문을 작성한다. 발송 담당은 아직 정하지 않았다.",
    ""
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

template = """민수가 금요일까지 작성할 공지문을 정리하세요."""
# {notes} 자리에 이번 메모만 넣습니다. 규칙에 예제의 정답을 넣지 않습니다.
prompt = template.format(notes=question)
print("\n실행 모드: 실제 LLM")
print("보낸 입력:\n", prompt)
answer = call_model(prompt, version="초안", provider=provider)
print("실제 답변:\n", answer)
