"""문장의 단어와 글자를 세는 작은 명령줄 도구."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from dataclasses import dataclass


WORD_PATTERN = re.compile(r"[\w']+", re.UNICODE)


@dataclass(frozen=True)
class TextSummary:
    """문장 분석 결과."""

    word_count: int
    character_count: int
    most_common_word: str | None
    most_common_count: int


def summarize(text: str) -> TextSummary:
    """대소문자를 구분하지 않고 문장의 단어 및 글자 통계를 반환한다."""

    words = [word.casefold() for word in WORD_PATTERN.findall(text)]
    counts = Counter(words)
    most_common_word, most_common_count = counts.most_common(1)[0] if counts else (None, 0)

    return TextSummary(
        word_count=len(words),
        character_count=sum(not character.isspace() for character in text),
        most_common_word=most_common_word,
        most_common_count=most_common_count,
    )


def format_summary(summary: TextSummary) -> str:
    """분석 결과를 읽기 쉬운 한국어 문자열로 변환한다."""

    common_word = (
        f"{summary.most_common_word} ({summary.most_common_count}회)"
        if summary.most_common_word is not None
        else "없음"
    )
    return "\n".join(
        (
            f"단어 수: {summary.word_count}",
            f"공백 제외 글자 수: {summary.character_count}",
            f"가장 많이 등장한 단어: {common_word}",
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="문장의 단어와 글자를 셉니다.")
    parser.add_argument("text", help="분석할 문장")
    args = parser.parse_args()
    print(format_summary(summarize(args.text)))


if __name__ == "__main__":
    main()
