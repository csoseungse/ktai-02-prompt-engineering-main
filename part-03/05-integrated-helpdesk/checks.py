"""형식 확인용 준비 코드. 사실·근거의 옳고 그름은 사람이 확인합니다."""
import json

def check_json(answer, kind):
    try:
        data = json.loads(answer)
    except (ValueError, TypeError):
        print("형식 확인: JSON 문법 오류. 코드 블록이나 설명이 섞였는지 확인하세요.")
        return False
    if not isinstance(data, dict):
        print("형식 확인: JSON 객체 하나가 필요합니다.")
        return False
    if kind == "schedule":
        valid = (set(data) == {"title", "date", "owner"}
                 and isinstance(data.get("title"), str)
                 and all(data.get(key) is None or isinstance(data.get(key), str)
                         for key in ("date", "owner")))
    else:
        valid = (set(data) == {"category", "action", "answer", "evidence_ids"}
                 and data.get("category") in ("환불", "배송", "계정", "기타")
                 and data.get("action") in ("안내", "확인질문")
                 and isinstance(data.get("answer"), str)
                 and bool(data.get("answer", "").strip())
                 and isinstance(data.get("evidence_ids"), list)
                 and all(isinstance(item, str) for item in data["evidence_ids"]))
    print("형식 확인:", "통과. 내용과 출처를 직접 확인하세요." if valid else "키·자료형·허용값을 확인하세요.")
    return valid
