from api import call_model
import json


MODEL = "openai"  # openai, gemini, qwen, kt, lg 중 준비된 모델을 선택합니다.
record = []   # 대화내용을 저장하는 리스트
# question 은 질문
# response 는 답변
#대화내용이 들어오면 저장공간에 딕셔너리로 추가하는 함수
def set_record(question, response):
    """질문 내용과 답변 내용을 record에 저장하는 함수입니다"""
    record.append({"question": question, "answer": response})

def chat():
    while True:
        question = input("문의:")
        if question.lower().strip() in ["exit", "quit"]:
            print("종료합니다.")
            break
        INSTRUCTION = "너는 똑똑한 AI야"
        history = "이전 대화 내용: " + json.dumps(record, ensure_ascii=False)
        prompt = f"{INSTRUCTION} 다음 질문에 대해 한국어로 2줄로 답변해줘  \n 질문: {question} \n {history}"
        if "음식" in question:
            provider = "gemini"
        elif "숙박" in question:
            provider = "lg"
            
        # response = ask_ollama(MODEL, prompt)
        response = call_model(prompt, provider=provider)
        
        print(f"문의: {question}")
        print(f"답변: {response}")
        set_record(question, response)
        


if name == "main":
    chat()        