from __future__ import annotations

import math
from typing import List

import pytest

try:
    from .. import main
except FileNotFoundError as exc:
    pytest.skip(f"Native library missing: {exc}", allow_module_level=True)


def test_sum_array() -> None:
    assert main.sum_array([1, 2, 3, 4]) == 10


def test_max_subarray() -> None:
    assert main.max_subarray([3, -2, 5, -1]) == 7


def test_matrix_multiply() -> None:
    a = [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]]
    b = [[7.0, 8.0], [9.0, 10.0], [11.0, 12.0]]
    result = main.matrix_multiply(a, b)
    assert result == [[58.0, 64.0], [139.0, 154.0]]


def test_sort_array() -> None:
    assert main.sort_array([5, 1, 4, 2, 3]) == [1, 2, 3, 4, 5]


def test_factorial_and_fibonacci() -> None:
    assert main.factorial(5) == 120
    assert main.fibonacci(10) == 55


def test_prime_check() -> None:
    assert main.prime_check(97) is True
    assert main.prime_check(100) is False


def test_reverse_string() -> None:
    assert main.reverse_string("PyCompute++") == "++etupmoCyP"


def test_find_median() -> None:
    assert math.isclose(main.find_median([7, 1, 3, 5]), 4.0)


def test_generate_random_range() -> None:
    result: List[int] = main.generate_random(10, -5, 5)
    assert len(result) == 10
    assert all(-5 <= value <= 5 for value in result)

