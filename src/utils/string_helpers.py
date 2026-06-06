"""String manipulation utilities."""


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    text = text.lower().strip()
    result = []
    for char in text:
        if char.isalnum():
            result.append(char)
        elif char in (" ", "-", "_"):
            if result and result[-1] != "-":
                result.append("-")
    return "".join(result).strip("-")


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length, appending suffix if truncated."""
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix


def camel_to_snake(name: str) -> str:
    """Convert camelCase or PascalCase to snake_case."""
    result = []
    for i, char in enumerate(name):
        if char.isupper() and i > 0:
            result.append("_")
        result.append(char.lower())
    return "".join(result)


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert snake_case to camelCase (or PascalCase if pascal=True)."""
    parts = name.split("_")
    if pascal:
        return "".join(word.capitalize() for word in parts)
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def count_words(text: str) -> int:
    """Count the number of words in text."""
    return len(text.split())


def reverse_words(text: str) -> str:
    """Reverse the order of words in text."""
    return " ".join(text.split()[::-1])
