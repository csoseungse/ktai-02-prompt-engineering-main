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

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """다음 공지문을 더 전문적으로 고쳐 주세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="초안", provider=provider)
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
