"""Input validation utilities."""

import re
from typing import Any, Optional


def is_valid_email(email: str) -> bool:
    """Check if a string is a valid email address."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url: str) -> bool:
    """Check if a string is a valid URL."""
    pattern = r"^https?://[^\s/$.?#].[^\s]*$"
    return bool(re.match(pattern, url))


def is_valid_ip(ip: str) -> bool:
    """Check if a string is a valid IPv4 address."""
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_strong_password(password: str) -> bool:
    """Check if a password meets strength requirements.

    Requirements: 8+ chars, 1+ uppercase, 1+ lowercase, 1+ digit, 1+ special char.
    """
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_phone(phone: str) -> bool:
    """Check if a string is a valid US phone number format."""
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    if cleaned.startswith("+1"):
        cleaned = cleaned[2:]
    elif cleaned.startswith("1") and len(cleaned) == 11:
        cleaned = cleaned[1:]
    return bool(re.match(r"^\d{10}$", cleaned))


def sanitize_input(text: str) -> str:
    """Sanitize input by removing potentially dangerous characters."""
    dangerous = ["<", ">", "&", '"', "'", "/", "\\"]
    result = text
    for char in dangerous:
        result = result.replace(char, "")
    return result.strip()
