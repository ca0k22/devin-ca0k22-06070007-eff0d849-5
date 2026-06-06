"""Tests for Calculator service."""

import pytest

from src.services.calculator import Calculator


class TestCalculator:
    def test_add(self):
        calc = Calculator()
        assert calc.add(2, 3) == 5

    def test_subtract(self):
        calc = Calculator()
        assert calc.subtract(10, 4) == 6

    def test_multiply(self):
        calc = Calculator()
        assert calc.multiply(3, 4) == 12

    def test_divide(self):
        calc = Calculator()
        assert calc.divide(10, 2) == 5.0

    def test_divide_by_zero(self):
        calc = Calculator()
        with pytest.raises(ZeroDivisionError):
            calc.divide(10, 0)

    def test_power(self):
        calc = Calculator()
        assert calc.power(2, 3) == 8

    def test_modulo(self):
        calc = Calculator()
        assert calc.modulo(10, 3) == 1

    def test_modulo_by_zero(self):
        calc = Calculator()
        with pytest.raises(ZeroDivisionError):
            calc.modulo(10, 0)

    def test_history(self):
        calc = Calculator()
        calc.add(1, 2)
        calc.multiply(3, 4)
        history = calc.get_history()
        assert len(history) == 2
        assert history[0] == ("1 + 2", 3)
        assert history[1] == ("3 * 4", 12)

    def test_clear_history(self):
        calc = Calculator()
        calc.add(1, 2)
        calc.clear_history()
        assert calc.get_history() == []

    def test_last_result(self):
        calc = Calculator()
        calc.add(1, 2)
        calc.multiply(3, 4)
        assert calc.last_result() == 12

    def test_last_result_empty_raises(self):
        calc = Calculator()
        with pytest.raises(ValueError, match="No operations"):
            calc.last_result()
