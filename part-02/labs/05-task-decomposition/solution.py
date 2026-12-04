# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "11:00 업로드 실패 접수. 11:15 우회 경로 제공. 일부 고객은 계속 실패. 원인은 미확인.",
    "14:00~14:20 결제 지연. 14:25 정상 속도 확인. 중복 승인 여부는 확인 중.",
    "공지문을 수정해야 한다는 제안만 나왔고 실제 조치는 수행하지 않았다."
]
case_index = 0  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: 분리한 두 작업은 사실 추출과 고객용 표현 변환입니다. 사람이 중간 결과를 확인하고 y를 입력해야 다음 요청을 보냅니다. 추출 실패를 발견하면 먼저 프롬프트를 고쳐 다시 실행합니다.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """원문에서 시간, 영향, 실제 수행한 조치, 미확인 사항을 분리해 추출하세요. 실제 수행과 제안·추정은 구분하고 없는 내용은 미확인으로 쓰세요. 일부 정상화를 전체 정상화로 바꾸지 마세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
print("실제 답변:\n", answer)

# 중간 산출물을 원문과 대조합니다. y를 입력할 때만 다음 요청 한 건을 보냅니다.
continue_run = input("중간 결과를 확인했습니다. 다음 단계 진행? (y/N): ").strip().lower()
if continue_run == "y":
    final_input = "확인한 사실 목록:\n" + answer
    final_instruction = """위 사실 목록만으로 고객 공지를 작성하세요. 영향, 현재 상태, 다음 행동을 세 줄로 쓰세요. 추정 원인은 단정하지 마세요."""
    print("\n실행 모드: 실제 LLM")
    print("보낸 공통 지시:\n", final_instruction)
    print("보낸 입력:\n", final_input)
    final_answer = call_model(final_input, instructions=final_instruction, version="최종", provider=provider)
    print("실제 답변:\n", final_answer)
