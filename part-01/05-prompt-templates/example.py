# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """민수는 금요일까지 공지문을 작성한다. 지수는 FAQ를 정리한다."""

template = """회의 메모에서 할 일을 추출하세요. 업무·담당자·기한 순서로 한 줄씩 쓰세요. 누락된 항목은 미정으로 쓰고, 메모가 비어 있으면 메모 없음이라고만 쓰세요.

<회의메모>
{notes}
</회의메모>"""
# {notes} 자리에 이번 메모만 넣습니다. 규칙에 예제의 정답을 넣지 않습니다.
prompt = template.format(notes=question)
print("\n실행 모드: 실제 LLM")
print("보낸 입력:\n", prompt)
answer = call_model(prompt, version="예제", provider=provider)
print("실제 답변:\n", answer)
