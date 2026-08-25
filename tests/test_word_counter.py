import unittest

from word_counter import TextSummary, format_summary, summarize


class SummarizeTests(unittest.TestCase):
    def test_summarizes_words_case_insensitively(self) -> None:
        self.assertEqual(
            summarize("Codex makes CODEX simple"),
            TextSummary(
                word_count=4,
                character_count=21,
                most_common_word="codex",
                most_common_count=2,
            ),
        )

    def test_handles_empty_text(self) -> None:
        self.assertEqual(
            summarize("   "),
            TextSummary(
                word_count=0,
                character_count=0,
                most_common_word=None,
                most_common_count=0,
            ),
        )

    def test_formats_summary(self) -> None:
        output = format_summary(summarize("hello hello world"))

        self.assertIn("단어 수: 3", output)
        self.assertIn("공백 제외 글자 수: 15", output)
        self.assertIn("가장 많이 등장한 단어: hello (2회)", output)


if __name__ == "__main__":
    unittest.main()
