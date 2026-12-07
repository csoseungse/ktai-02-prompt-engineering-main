from api import call_model


record=list()

def set_record(question, response):
    data= {
        "question": question,
        "response": response
    }
    record.append(data)

def app():
    ""
    while True:
        cmd = input("문의:")
        if cmd == "q":
            print("bye")
            break
        instruction="너는 친절한 한국어를 잘하는 여행 가이드야"
        prompt= f"""
            {instruction} \n
            다음의 질문에 대해서 3개만 결과 알려주고 주소도 알려줘 \n
            {cmd} \n
            히스토리는 다음과 같아 {record}

        """
        response=call_model(prompt)
        print(f"답변: {response}")
        set_record(prompt, response)


if __name__ == "__main__":
    app()
