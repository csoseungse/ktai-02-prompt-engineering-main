# Part 01 · 프롬프트 설계 기본

[교과 목차](../README.md) · [준비](../SETUP.md) · [복습](workshops/README.md)

**설명 읽기 → 예제 실행 → 랩 수정 → 결과 비교** 순서입니다. 편성은 8시간이며 Part는 학습 묶음입니다.

| 순서 | 배울 내용 | 함께 실행 | 직접 수정 |
|---|---|---|---|
| 1 | [작업·맥락·조건·출력 설계](01-prompt-design/README.md) | [예제](01-prompt-design/example.py) | [랩](labs/01-prompt-design/README.md) |
| 2 | [역할·독자·목적 설정](02-role-and-audience/README.md) | [예제](02-role-and-audience/example.py) | [랩](labs/02-role-and-audience/README.md) |
| 3 | [공통 지시와 사용자 입력의 경계](03-message-boundaries/README.md) | [예제](03-message-boundaries/example.py) | [랩](labs/03-message-boundaries/README.md) |
| 4 | [표·JSON과 누락값 설계](04-output-contract/README.md) | [예제](04-output-contract/example.py) | [랩](labs/04-output-contract/README.md) |
| 5 | [재사용할 프롬프트 템플릿](05-prompt-templates/README.md) | [예제](05-prompt-templates/example.py) | [랩](labs/05-prompt-templates/README.md) |

01에서는 지시와 질문을 합쳤고, 02에서는 `call_model(question, instructions=instructions)`로 나누어 전달합니다. question은 이번 자료, instructions는 공통 규칙입니다. 자세한 차이는 세 번째 단원에서 배웁니다.

각 랩은 세 입력으로 시험하고 답안과 비교합니다. 마무리할 때 개선한 규칙 하나와 남은 실패 하나를 설명하세요. 실행·제출 방법은 [온라인 안내](../ONLINE-CLASS.md)를 참고합니다.
