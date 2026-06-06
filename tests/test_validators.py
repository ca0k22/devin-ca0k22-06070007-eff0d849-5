"""Tests for validators module."""

from src.utils.validators import (
    is_strong_password,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    sanitize_input,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com")
        assert is_valid_email("user.name+tag@example.co.uk")

    def test_invalid(self):
        assert not is_valid_email("")
        assert not is_valid_email("noatsign")
        assert not is_valid_email("@nodomain.com")
        assert not is_valid_email("user@")
        assert not is_valid_email("user@.com")


class TestIsValidUrl:
    def test_http(self):
        assert is_valid_url("http://example.com")

    def test_https(self):
        assert is_valid_url("https://example.com/path?q=1")

    def test_invalid(self):
        assert not is_valid_url("ftp://example.com")
        assert not is_valid_url("example.com")
        assert not is_valid_url("")


class TestIsValidIp:
    def test_valid(self):
        assert is_valid_ip("192.168.1.1")
        assert is_valid_ip("0.0.0.0")
        assert is_valid_ip("255.255.255.255")

    def test_invalid(self):
        assert not is_valid_ip("256.0.0.1")
        assert not is_valid_ip("1.2.3")
        assert not is_valid_ip("1.2.3.4.5")
        assert not is_valid_ip("abc.def.ghi.jkl")

    def test_leading_zeros(self):
        assert not is_valid_ip("01.02.03.04")


class TestIsStrongPassword:
    def test_strong(self):
        assert is_strong_password("Str0ng!Pass")

    def test_too_short(self):
        assert not is_strong_password("S1!a")

    def test_no_uppercase(self):
        assert not is_strong_password("str0ng!pass")

    def test_no_lowercase(self):
        assert not is_strong_password("STR0NG!PASS")

    def test_no_digit(self):
        assert not is_strong_password("Strong!Pass")

    def test_no_special(self):
        assert not is_strong_password("Str0ngPass1")


class TestIsValidPhone:
    def test_ten_digits(self):
        assert is_valid_phone("2125551234")

    def test_with_dashes(self):
        assert is_valid_phone("212-555-1234")

    def test_with_parens(self):
        assert is_valid_phone("(212) 555-1234")

    def test_with_country_code(self):
        assert is_valid_phone("+12125551234")

    def test_country_code_no_plus(self):
        assert is_valid_phone("12125551234")

    def test_invalid(self):
        assert not is_valid_phone("12345")
        assert not is_valid_phone("abcdefghij")


class TestSanitizeInput:
    def test_removes_angle_brackets(self):
        assert sanitize_input("<script>alert('xss')</script>") == "scriptalert(xss)script"

    def test_removes_quotes(self):
        assert sanitize_input('he said "hello"') == "he said hello"

    def test_strips_whitespace(self):
        assert sanitize_input("  hello  ") == "hello"

    def test_clean_input_unchanged(self):
        assert sanitize_input("hello world") == "hello world"

    def test_removes_slashes(self):
        assert sanitize_input("path/to\\file") == "pathtofile"
