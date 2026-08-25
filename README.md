# Codex Cloud Test

Codex Cloud의 기본 작업 흐름을 확인하기 위한 작은 Python 프로젝트입니다.

## 기능

`word_counter.py`는 입력받은 문장에서 다음 정보를 계산합니다.

- 단어 수
- 공백을 제외한 글자 수
- 가장 많이 등장한 단어

## 실행

```bash
python3 word_counter.py "Codex makes cloud coding simple"
```

예시 출력:

```text
단어 수: 5
공백 제외 글자 수: 27
가장 많이 등장한 단어: codex (1회)
```

## 테스트

```bash
python3 -m unittest discover -s tests -v
```
