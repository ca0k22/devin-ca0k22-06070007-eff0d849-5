"""Tests for TextProcessor service."""

import pytest

from src.services.text_processor import TextProcessor


class TestWordFrequency:
    def test_basic(self):
        freq = TextProcessor.word_frequency("hello world hello")
        assert freq["hello"] == 2
        assert freq["world"] == 1

    def test_case_insensitive(self):
        freq = TextProcessor.word_frequency("Hello HELLO hello")
        assert freq["hello"] == 3

    def test_empty(self):
        assert TextProcessor.word_frequency("") == {}


class TestCharFrequency:
    def test_basic(self):
        freq = TextProcessor.char_frequency("aab")
        assert freq["a"] == 2
        assert freq["b"] == 1

    def test_ignores_whitespace(self):
        freq = TextProcessor.char_frequency("a b")
        assert " " not in freq

    def test_case_insensitive(self):
        freq = TextProcessor.char_frequency("Aa")
        assert freq["a"] == 2


class TestSentenceCount:
    def test_multiple(self):
        assert TextProcessor.sentence_count("Hello. World! How?") == 3

    def test_single(self):
        assert TextProcessor.sentence_count("Hello world") == 1

    def test_empty(self):
        assert TextProcessor.sentence_count("") == 0


class TestIsPalindrome:
    def test_palindrome(self):
        assert TextProcessor.is_palindrome("racecar")
        assert TextProcessor.is_palindrome("A man a plan a canal Panama")

    def test_not_palindrome(self):
        assert not TextProcessor.is_palindrome("hello")

    def test_empty(self):
        assert TextProcessor.is_palindrome("")


class TestExtractEmails:
    def test_found(self):
        text = "Contact us at info@example.com or sales@example.org"
        emails = TextProcessor.extract_emails(text)
        assert "info@example.com" in emails
        assert "sales@example.org" in emails

    def test_none_found(self):
        assert TextProcessor.extract_emails("no emails here") == []


class TestExtractUrls:
    def test_found(self):
        text = "Visit https://example.com and http://test.org/path"
        urls = TextProcessor.extract_urls(text)
        assert len(urls) == 2

    def test_none_found(self):
        assert TextProcessor.extract_urls("no urls here") == []


class TestRemoveDuplicates:
    def test_basic(self):
        assert TextProcessor.remove_duplicates(["a", "b", "a", "c"]) == ["a", "b", "c"]

    def test_no_duplicates(self):
        assert TextProcessor.remove_duplicates(["a", "b", "c"]) == ["a", "b", "c"]

    def test_empty(self):
        assert TextProcessor.remove_duplicates([]) == []


class TestCaesarCipher:
    def test_shift(self):
        assert TextProcessor.caesar_cipher("abc", 3) == "def"

    def test_wrap_around(self):
        assert TextProcessor.caesar_cipher("xyz", 3) == "abc"

    def test_uppercase(self):
        assert TextProcessor.caesar_cipher("ABC", 1) == "BCD"

    def test_non_alpha_unchanged(self):
        assert TextProcessor.caesar_cipher("a1b!", 1) == "b1c!"

    def test_negative_shift(self):
        assert TextProcessor.caesar_cipher("def", -3) == "abc"


class TestWrapText:
    def test_basic(self):
        wrapped = TextProcessor.wrap_text("hello world foo bar", 11)
        assert wrapped == "hello world\nfoo bar"

    def test_single_long_word(self):
        wrapped = TextProcessor.wrap_text("superlongword", 5)
        assert wrapped == "superlongword"

    def test_zero_width_raises(self):
        with pytest.raises(ValueError, match="positive"):
            TextProcessor.wrap_text("hello", 0)
