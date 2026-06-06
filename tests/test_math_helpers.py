"""Tests for math_helpers module."""

import pytest

from src.utils.math_helpers import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    mean,
    median,
)


class TestClamp:
    def test_value_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_value_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_value_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_value_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_value_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_negative_range(self):
        assert clamp(0, -10, -1) == -1


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([42]) == 42.0

    def test_negative_numbers(self):
        assert mean([-1, 1]) == 0.0

    def test_floats(self):
        assert mean([1.5, 2.5]) == 2.0

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            mean([])


class TestMedian:
    def test_odd_count(self):
        assert median([3, 1, 2]) == 2

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([7]) == 7

    def test_already_sorted(self):
        assert median([1, 2, 3]) == 2

    def test_empty_list_raises(self):
        with pytest.raises(ValueError, match="empty"):
            median([])


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_one(self):
        assert factorial(1) == 1

    def test_five(self):
        assert factorial(5) == 120

    def test_ten(self):
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="negative"):
            factorial(-1)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_two(self):
        assert fibonacci(2) == [0, 1]

    def test_seven(self):
        assert fibonacci(7) == [0, 1, 1, 2, 3, 5, 8]

    def test_negative(self):
        assert fibonacci(-1) == []


class TestIsPrime:
    def test_zero_and_one(self):
        assert not is_prime(0)
        assert not is_prime(1)

    def test_two_and_three(self):
        assert is_prime(2)
        assert is_prime(3)

    def test_composite(self):
        assert not is_prime(4)
        assert not is_prime(9)
        assert not is_prime(15)

    def test_large_prime(self):
        assert is_prime(97)

    def test_negative(self):
        assert not is_prime(-5)

    def test_even_composite(self):
        assert not is_prime(6)

    def test_divisible_by_three(self):
        assert not is_prime(9)

    def test_prime_needing_loop(self):
        assert is_prime(29)
        assert not is_prime(25)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_same_number(self):
        assert gcd(5, 5) == 5

    def test_zero(self):
        assert gcd(0, 5) == 5
        assert gcd(5, 0) == 5

    def test_negative(self):
        assert gcd(-12, 8) == 4


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12

    def test_coprime(self):
        assert lcm(7, 13) == 91

    def test_zero(self):
        assert lcm(0, 5) == 0

    def test_same_number(self):
        assert lcm(5, 5) == 5

    def test_negative(self):
        assert lcm(-4, 6) == 12
