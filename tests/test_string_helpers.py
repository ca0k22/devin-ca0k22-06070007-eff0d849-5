"""Tests for string_helpers module."""

from src.utils.string_helpers import (
    camel_to_snake,
    count_words,
    reverse_words,
    slugify,
    snake_to_camel,
    truncate,
)


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_leading_trailing_spaces(self):
        assert slugify("  Hello World  ") == "hello-world"

    def test_underscores_and_dashes(self):
        assert slugify("hello_world-test") == "hello-world-test"

    def test_empty(self):
        assert slugify("") == ""


class TestTruncate:
    def test_no_truncation(self):
        assert truncate("hello", 10) == "hello"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="--") == "hello --"


class TestCamelToSnake:
    def test_camel(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"


class TestSnakeToCamel:
    def test_camel(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_pascal(self):
        assert snake_to_camel("hello_world", pascal=True) == "HelloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"


class TestCountWords:
    def test_basic(self):
        assert count_words("hello world foo") == 3

    def test_single_word(self):
        assert count_words("hello") == 1

    def test_empty(self):
        assert count_words("") == 0


class TestReverseWords:
    def test_basic(self):
        assert reverse_words("hello world foo") == "foo world hello"

    def test_single_word(self):
        assert reverse_words("hello") == "hello"
