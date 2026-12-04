# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """원문: 이미지 업로드 실패가 일부 고객에게 발생. 원인·복구 시각 미정. 텍스트 작성은 가능.
초안: 서버 과부하로 모든 서비스가 중단됐습니다. 30분 내 복구됩니다."""

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """원문과 초안을 대조해 사실 오류, 근거 없는 원인·복구 시각, 빠진 고객 행동을 검토하세요. 문제마다 초안 인용, 원문 근거, 수정 방향을 쓰세요. 문제가 없으면 문제 없음이라고 쓰세요. 아직 수정문은 작성하지 마세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="예제", provider=provider)
print("실제 답변:\n", answer)

# 중간 산출물을 원문과 대조합니다. y를 입력할 때만 다음 요청 한 건을 보냅니다.
continue_run = input("중간 결과를 확인했습니다. 다음 단계 진행? (y/N): ").strip().lower()
if continue_run == "y":
    final_input = "원문과 초안:\n" + question + "\n중간 검토 결과:\n" + answer
    final_instruction = """원문과 검토 결과를 근거로 초안을 수정하세요. 원문에 없는 원인·복구 시각을 넣지 말고 제공된 대안 행동을 안내하세요. 수정 공지만 출력하세요."""
    print("\n실행 모드: 실제 LLM")
    print("보낸 공통 지시:\n", final_instruction)
    print("보낸 입력:\n", final_input)
    final_answer = call_model(final_input, instructions=final_instruction, version="최종", provider=provider)
    print("실제 답변:\n", final_answer)
