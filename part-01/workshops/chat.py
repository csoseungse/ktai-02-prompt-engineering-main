# chat.py


from api import call_model
import json

model = "lg" # 모델 선택
record = [] # 대화 기록 저장하는 리스트


def set_record(question, response):  # 기록 하라는 함수 선언
    """질문 내용과 답변을 record 에 저장하는 기능"""
    record.append({"question": question, "answer": response}) #dict 로 추가하면서 저장

def chat():
    while True:
        question = input("문의:")
        if question.lower().strip() in ["exit", "quit"]:
            print("종료합니다.")
            break
        INSTRUCTION = "너는 친절한 한국어 선생님이야"
        history = "이전 대화 내용: " + json.dumps(record, ensure_ascii=False)
        prompt = f"{INSTRUCTION} 다음 질문에 대해 한국어로 2줄로 답변해줘 \n 질문: {question} \n {history}"
       
        response = call_model(prompt, provider=model)
        print(f"문의: {question}")
        print(f"답변: {response}")
        set_record(question, response)

if __name__ == "__main__":
    chat()