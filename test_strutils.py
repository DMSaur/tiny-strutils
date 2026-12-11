import unittest

from strutils import slugify, title_case, truncate


class SlugifyTests(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_lowercases_and_splits_on_whitespace(self):
        self.assertEqual(slugify("  Multiple   Spaces "), "multiple-spaces")


class TruncateTests(unittest.TestCase):
    def test_short_text_is_unchanged(self):
        self.assertEqual(truncate("abc", 5), "abc")

    def test_long_text_is_cut_with_ellipsis(self):
        self.assertEqual(truncate("abcdefgh", 5), "abcd…")


class TitleCaseTests(unittest.TestCase):
    def test_capitalizes_each_word(self):
        self.assertEqual(title_case("hello world"), "Hello World")

    def test_lowercases_remaining_letters(self):
        self.assertEqual(title_case("hELLO wORLD"), "Hello World")

    def test_collapses_whitespace(self):
        self.assertEqual(title_case("  extra   spaces "), "Extra Spaces")


if __name__ == "__main__":
    unittest.main()
