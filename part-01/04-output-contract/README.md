# 표·JSON과 누락값 설계

[파트 목차](../README.md) · [연결 랩](../labs/04-output-contract/README.md)

JSON은 이름과 값을 묶어 전달하는 형식입니다. 키 이름·자료형·누락값을 정하세요. 문법이 맞아도 내용은 틀릴 수 있으므로 원문과 대조합니다.

**목표** — title, date, owner를 고정하고 모호한 날짜와 미정 담당자를 null로 처리하세요. 준비된 JSON 검사를 실행하고 내용도 읽으세요.

## 예제 실행

[example.py](example.py)를 열어 02 가상환경으로 ▶ **Run Python File in Terminal**을 실행하세요. 실제 요청은 **1건**입니다.

보낸 지시·입력과 실제 답변을 읽습니다. 아래는 같은 예제 입력의 설명용 결과입니다. 실제 문구는 달라질 수 있습니다.

```text
{"title":"보안 점검","date":"2026-12-08","owner":"유나"}
```

## 직접 해 보기

[랩으로 이동](../labs/04-output-contract/README.md)해 instructions를 고치고 세 입력에 적용하세요. 예제는 완성본이고 랩은 조건이 부족한 초안입니다.
