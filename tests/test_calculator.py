"""Minimal tests for Calculator — only covers add and subtract."""

from src.services.calculator import Calculator


def test_add():
    calc = Calculator()
    assert calc.add(2, 3) == 5


def test_subtract():
    calc = Calculator()
    assert calc.subtract(10, 4) == 6
