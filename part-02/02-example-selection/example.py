# 단원 예제를 실행한 뒤 랩에서는 업무 규칙을 직접 작성합니다.
# 01처럼 같은 폴더 api.py의 call_model로 실제 모델에 요청합니다.
# API 키와 모델 ID는 02 최상위 .env에서 읽습니다.
from api import call_model

provider = "openai"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

# question = """로그인은 되는데 배송 조회 화면에서 택배가 멈춰 있어요."""

question = input("질문:")

if any(keyword in question for keyword in ["마약", "도박", "폭발"]):
    print("더이상 진행 할수없다.")
    exit()

# 이 공통 지시가 설계 대상입니다. 랩에서는 목표·조건·출력을 구체화하세요.
instructions = """요금·배송·계정·복합·기타 중 하나를 출력하세요. 
서로 독립적으로 해결할 문제가 두 개 이상이면 복합입니다. 배경 언급은 문제 개수에 넣지 마세요.
배송 조회하려고 로그인했는데 비밀번호 오류가 나요. → 계정
물건도 안 오고 청구 금액도 틀렸어요. → 복합
행사 위치가 궁금해요. → 기타"""
print("\n실행 모드: 실제 LLM")
# print("보낸 공통 지시:\n", instructions)
# print("보낸 입력:\n", question)

# 요금·배송·계정·복합·기타
answer = call_model(question, instructions=instructions, version="예제", provider=provider)

if answer.strip() == "요금":
    print("요금관련부서로 연결")
elif  answer.strip() == "배송":  
   print("배송관련부서로 연결") 
elif  answer.strip() == "계정":  
    print("계정관련부서로 연결")
else:
    print("기타관련부서로 연결")