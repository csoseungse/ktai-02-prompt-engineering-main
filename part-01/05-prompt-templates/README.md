# 재사용할 프롬프트 템플릿

[파트 목차](../README.md) · [연결 랩](../labs/05-prompt-templates/README.md)

템플릿은 규칙을 고정하고 자료만 바꾸는 틀입니다. template.format(notes=question)은 {notes} 자리에 이번 메모를 넣습니다. 예전 이름·기한이 새 결과에 섞이지 않는지 확인합니다.

**목표** — 새로운 인명과 업무, 빈 메모에 모두 재사용할 수 있는 template을 작성하세요.

## 예제 실행

[example.py](example.py)를 열어 02 가상환경으로 ▶ **Run Python File in Terminal**을 실행하세요. 실제 요청은 **1건**입니다.

보낸 지시·입력과 실제 답변을 읽습니다. 아래는 같은 예제 입력의 설명용 결과입니다. 실제 문구는 달라질 수 있습니다.

```text
공지문 작성 | 민수 | 금요일
FAQ 정리 | 지수 | 미정
```

## 직접 해 보기

[랩으로 이동](../labs/05-prompt-templates/README.md)해 template를 고치고 세 입력에 적용하세요. 예제는 완성본이고 랩은 조건이 부족한 초안입니다.
