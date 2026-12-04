# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model
from checks import check_json  # 준비된 형식 검사. 내용 평가는 직접 합니다.

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# 다른 시험 입력도 한 번에 하나씩 골라 실행하세요. 반복 호출하지 않습니다.
cases = [
    "2026년 12월 10일 교육을 진행한다. 담당자는 미정이다.",
    "다음 주 수요일에 민수가 상담 교육을 한다.",
    "2026년 12월 15일 지수가 신규 회원 안내 교육을 진행한다."
]
case_index = 2  # 0, 1, 2로 바꿔 정상·누락·경계 사례를 각각 시험합니다.
question = cases[case_index]

# 해설: 누락값과 상대 날짜를 따로 정의했습니다. 준비된 검사기는 키와 자료형만 확인하며 제목의 정확성이나 실제 날짜의 타당성을 자동 판단하지 않습니다.

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """일정에서 title, date, owner 세 키를 가진 JSON 객체 하나만 출력하세요. title은 업무 이름 문자열입니다. 
date는 명시된 연·월·일을 YYYY-MM-DD로 쓰고 상대 날짜이거나 일부가 빠지면 null로 쓰세요. 
owner는 명시된 사람 이름만 쓰고 미정·누락이면 null로 쓰세요. 설명과 마크다운 코드 블록은 출력하지 마세요."""
print("\n실행 모드: 실제 LLM")
print("보낸 공통 지시:\n", instructions)
print("보낸 입력:\n", question)
answer = call_model(question, instructions=instructions, version="해설", provider=provider)
print("실제 답변:\n", answer)

check_json(answer, 'schedule')
