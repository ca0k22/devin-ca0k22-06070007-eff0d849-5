"""Calculator service with expression evaluation."""

from typing import List, Tuple


class Calculator:
    """A calculator that tracks operation history."""

    def __init__(self) -> None:
        self._history: List[Tuple[str, float]] = []

    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        result = a + b
        self._history.append((f"{a} + {b}", result))
        return result

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a."""
        result = a - b
        self._history.append((f"{a} - {b}", result))
        return result

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        result = a * b
        self._history.append((f"{a} * {b}", result))
        return result

    def divide(self, a: float, b: float) -> float:
        """Divide a by b."""
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        result = a / b
        self._history.append((f"{a} / {b}", result))
        return result

    def power(self, base: float, exponent: float) -> float:
        """Raise base to the power of exponent."""
        result = base**exponent
        self._history.append((f"{base} ^ {exponent}", result))
        return result

    def modulo(self, a: float, b: float) -> float:
        """Calculate a modulo b."""
        if b == 0:
            raise ZeroDivisionError("Cannot modulo by zero")
        result = a % b
        self._history.append((f"{a} % {b}", result))
        return result

    def get_history(self) -> List[Tuple[str, float]]:
        """Return the operation history."""
        return list(self._history)

    def clear_history(self) -> None:
        """Clear the operation history."""
        self._history.clear()

    def last_result(self) -> float:
        """Return the last computed result."""
        if not self._history:
            raise ValueError("No operations performed yet")
        return self._history[-1][1]
