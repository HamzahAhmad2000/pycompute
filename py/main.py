"""Python entry points for the PyCompute++ C++ kernels."""

from __future__ import annotations

import ctypes
from typing import List, Sequence

from utils.library_loader import load_library


_lib = load_library()


_int_ptr = ctypes.POINTER(ctypes.c_int)
_float_ptr = ctypes.POINTER(ctypes.c_float)


_lib.sumArray.argtypes = [_int_ptr, ctypes.c_int]
_lib.sumArray.restype = ctypes.c_int

_lib.maxSubarray.argtypes = [_int_ptr, ctypes.c_int]
_lib.maxSubarray.restype = ctypes.c_int

_lib.matrixMultiply.argtypes = [
    _float_ptr,
    _float_ptr,
    _float_ptr,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
]
_lib.matrixMultiply.restype = None

_lib.sortArray.argtypes = [_int_ptr, ctypes.c_int]
_lib.sortArray.restype = None

_lib.factorial.argtypes = [ctypes.c_int]
_lib.factorial.restype = ctypes.c_ulonglong

_lib.fibonacci.argtypes = [ctypes.c_int]
_lib.fibonacci.restype = ctypes.c_ulonglong

_lib.primeCheck.argtypes = [ctypes.c_int]
_lib.primeCheck.restype = ctypes.c_bool

_lib.reverseString.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int]
_lib.reverseString.restype = None

_lib.findMedian.argtypes = [_int_ptr, ctypes.c_int]
_lib.findMedian.restype = ctypes.c_double

_lib.generateRandom.argtypes = [_int_ptr, ctypes.c_int, ctypes.c_int, ctypes.c_int]
_lib.generateRandom.restype = None


def _int_array(data: Sequence[int]) -> ctypes.Array[ctypes.c_int]:
    return (ctypes.c_int * len(data))(*data)


def _float_array(data: Sequence[float]) -> ctypes.Array[ctypes.c_float]:
    return (ctypes.c_float * len(data))(*data)


def sum_array(values: Sequence[int]) -> int:
    if not values:
        return 0
    buffer = _int_array(values)
    return _lib.sumArray(buffer, len(values))


def max_subarray(values: Sequence[int]) -> int:
    if not values:
        return 0
    buffer = _int_array(values)
    return _lib.maxSubarray(buffer, len(values))


def matrix_multiply(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> List[List[float]]:
    rows_a = len(a)
    cols_a = len(a[0]) if rows_a else 0
    rows_b = len(b)
    cols_b = len(b[0]) if rows_b else 0
    if cols_a != rows_b:
        raise ValueError("Inner dimensions must align for matrix multiplication")

    flat_a = [elem for row in a for elem in row]
    flat_b = [elem for row in b for elem in row]
    result = [0.0] * (rows_a * cols_b)

    buffer_a = _float_array(flat_a)
    buffer_b = _float_array(flat_b)
    buffer_result = (ctypes.c_float * len(result))()

    _lib.matrixMultiply(buffer_a, buffer_b, buffer_result, rows_a, cols_a, cols_b)

    for idx in range(len(result)):
        result[idx] = buffer_result[idx]

    return [result[i * cols_b : (i + 1) * cols_b] for i in range(rows_a)]


def sort_array(values: Sequence[int]) -> List[int]:
    if not values:
        return []
    mutable = (ctypes.c_int * len(values))(*values)
    _lib.sortArray(mutable, len(values))
    return [mutable[i] for i in range(len(values))]


def factorial(n: int) -> int:
    return int(_lib.factorial(n))


def fibonacci(n: int) -> int:
    return int(_lib.fibonacci(n))


def prime_check(n: int) -> bool:
    return bool(_lib.primeCheck(n))


def reverse_string(value: str) -> str:
    encoded = value.encode("utf-8")
    buffer_size = len(encoded) + 1
    output = ctypes.create_string_buffer(buffer_size)
    _lib.reverseString(encoded, output, buffer_size)
    return output.value.decode("utf-8")


def find_median(values: Sequence[int]) -> float:
    if not values:
        raise ValueError("Median is undefined for an empty sequence")
    buffer = _int_array(values)
    return float(_lib.findMedian(buffer, len(values)))


def generate_random(n: int, min_value: int, max_value: int) -> List[int]:
    result = (ctypes.c_int * n)()
    _lib.generateRandom(result, n, min_value, max_value)
    return [result[i] for i in range(n)]


def _demo() -> None:
    data = [3, -2, 5, -1, 4, -5, 2]
    print(f"Data: {data}")
    print(f"sum_array -> {sum_array(data)}")
    print(f"max_subarray -> {max_subarray(data)}")
    print(f"sorted -> {sort_array(data)}")
    print(f"median -> {find_median(data)}")
    print(f"factorial(5) -> {factorial(5)}")
    print(f"fibonacci(12) -> {fibonacci(12)}")
    print(f"prime_check(97) -> {prime_check(97)}")
    print(f"reverse_string('PyCompute++') -> {reverse_string('PyCompute++')}")
    matrix_a = [[1.0, 2.0], [3.0, 4.0]]
    matrix_b = [[5.0, 6.0], [7.0, 8.0]]
    print(f"matrix_multiply -> {matrix_multiply(matrix_a, matrix_b)}")
    print(f"generate_random -> {generate_random(5, -5, 5)}")


if __name__ == "__main__":
    _demo()
