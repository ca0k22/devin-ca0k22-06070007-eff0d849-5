"""Text processing service."""

import re
from collections import Counter
from typing import Dict, List


class TextProcessor:
    """Processes and analyzes text content."""

    @staticmethod
    def word_frequency(text: str) -> Dict[str, int]:
        """Calculate word frequency in text."""
        words = re.findall(r"\b\w+\b", text.lower())
        return dict(Counter(words))

    @staticmethod
    def char_frequency(text: str) -> Dict[str, int]:
        """Calculate character frequency (excluding whitespace)."""
        return dict(Counter(c for c in text.lower() if not c.isspace()))

    @staticmethod
    def sentence_count(text: str) -> int:
        """Count sentences in text."""
        sentences = re.split(r"[.!?]+", text)
        return len([s for s in sentences if s.strip()])

    @staticmethod
    def is_palindrome(text: str) -> bool:
        """Check if text is a palindrome (ignoring spaces and case)."""
        cleaned = re.sub(r"[^a-zA-Z0-9]", "", text.lower())
        return cleaned == cleaned[::-1]

    @staticmethod
    def extract_emails(text: str) -> List[str]:
        """Extract all email addresses from text."""
        return re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

    @staticmethod
    def extract_urls(text: str) -> List[str]:
        """Extract all URLs from text."""
        return re.findall(r"https?://[^\s<>\"']+", text)

    @staticmethod
    def remove_duplicates(words: List[str]) -> List[str]:
        """Remove duplicate words while preserving order."""
        seen: set[str] = set()
        result = []
        for word in words:
            if word not in seen:
                seen.add(word)
                result.append(word)
        return result

    @staticmethod
    def caesar_cipher(text: str, shift: int) -> str:
        """Apply Caesar cipher encryption to text."""
        result = []
        for char in text:
            if char.isalpha():
                base = ord("A") if char.isupper() else ord("a")
                shifted = (ord(char) - base + shift) % 26
                result.append(chr(base + shifted))
            else:
                result.append(char)
        return "".join(result)

    @staticmethod
    def wrap_text(text: str, width: int) -> str:
        """Wrap text to a given line width."""
        if width <= 0:
            raise ValueError("Width must be positive")
        words = text.split()
        lines: List[str] = []
        current_line: List[str] = []
        current_length = 0

        for word in words:
            if current_length + len(word) + (1 if current_line else 0) > width:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
                current_length = len(word)
            else:
                current_line.append(word)
                current_length += len(word) + (1 if len(current_line) > 1 else 0)

        if current_line:
            lines.append(" ".join(current_line))

        return "\n".join(lines)
