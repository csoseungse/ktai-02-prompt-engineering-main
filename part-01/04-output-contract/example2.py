
# 서울의맛집 5개를 아래 형식으로 출력
# [
#   {
# 	title: 명동교자
# 	desc: 명동에서 유명한 만두 ...
# 	lat: 131.222
# 	log: 38.343 
#   }, 
#   {
# 	title: 명동교자
# 	desc: 명동에서 유명한 만두 ...
# 	lat: 131.222
# 	log: 38.343 
#   }
# ]


from api import call_model
from checks import check_json  
import json

provider = "kt"  # openai, gemini, qwen, kt 중 준비된 모델을 선택합니다.

question = """서울의 숙소 알려줘"""
instructions =f"""당신은 숙소 추천 전문가입니다.
{question} 질문에 대해, 다음 조건을 반드시 지켜야 합니다.
5개만 추천하고, 
숙소에 대해 title, desc, latitude, longitude를 
포함한 JSON 객체를 출력하세요.
형식:
[
  {{
	title: 조선호텔
	desc: 오래된 최고급호텔 ...
	latitude: 131.222
	longitude: 38.343 
  }}, 
  {{
	title: 사랑 호스텔
	desc: 사랑스런 저렴한 호스텔...
	latitude: 131.222
	longitude: 38.343 
  }}
]
과 같은 형식의 JSON 객체를 출력하세요.

"""

answer = call_model(question, 
                    instructions=instructions, 
                    version="예제", provider=provider)
print(answer)