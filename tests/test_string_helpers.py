"""Minimal tests for string_helpers — only covers slugify."""

from src.utils.string_helpers import slugify


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_special_chars():
    assert slugify("Hello, World!") == "helloworld"
