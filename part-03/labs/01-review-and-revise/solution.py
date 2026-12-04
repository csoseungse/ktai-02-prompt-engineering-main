# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "원문: 로그인 지연 원인은 조사 중. 재시도 가능.\n초안: 해킹으로 로그인이 차단됐습니다.",
    "원문: 12:00 정상화 확인. 원인은 조사 중.\n초안: 12:00 정상화됐으며 원인은 조사 중입니다.",
    "원문: 파일 업로드 실패. 텍스트 입력 가능. 복구 시각 미정.\n초안: 업로드가 실패할 수 있습니다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: 틀린 원인을 더 자연스럽게 다듬는 대신 먼저 근거와 대조합니다. 두 번째 호출에서는 실제 검토 결과와 원문을 함께 전달해 누락이나 오류 전파를 사람이 확인할 수 있게 합니다.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """원문·초안을 비교하세요. 사실 일치, 미확인 정보의 단정, 원문에 있는 대안 행동의 누락을 검사하세요. 각 문제는 초안 표현 | 원문 근거 | 수정 방향으로 작성하세요. 근거 없이 문제를 만들어 내지 말고, 모두 충족하면 문제 없음이라고 쓰세요. 수정문은 다음 단계에서 작성합니다."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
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
