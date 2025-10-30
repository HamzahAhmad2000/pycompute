"""Simple benchmarks comparing native kernels to Python equivalents."""

from __future__ import annotations

import random
import statistics
import sys
import time
from pathlib import Path
from typing import Callable

PY_DIR = Path(__file__).resolve().parents[1]
if str(PY_DIR) not in sys.path:
    sys.path.insert(0, str(PY_DIR))

import main  # type: ignore # noqa: E402


def _timeit(fn: Callable[[], None], repeats: int = 5) -> float:
    measurements = []
    for _ in range(repeats):
        start = time.perf_counter()
        fn()
        measurements.append(time.perf_counter() - start)
    return statistics.mean(measurements)


def benchmark_sum(size: int = 100_000) -> dict[str, float]:
    data = [random.randint(-100, 100) for _ in range(size)]

    def python_impl() -> int:
        return sum(data)

    def native_impl() -> int:
        return main.sum_array(data)

    return {
        "python_sum": _timeit(python_impl),
        "native_sum": _timeit(native_impl),
    }


def benchmark_matrix(size: int = 50) -> dict[str, float]:
    matrix_a = [[float((i * size + j) % 10) for j in range(size)] for i in range(size)]
    matrix_b = [[float((i + j) % 10) for j in range(size)] for i in range(size)]

    def python_impl() -> list[list[float]]:
        result = [[0.0 for _ in range(size)] for _ in range(size)]
        for i in range(size):
            for j in range(size):
                total = 0.0
                for k in range(size):
                    total += matrix_a[i][k] * matrix_b[k][j]
                result[i][j] = total
        return result

    def native_impl() -> list[list[float]]:
        return main.matrix_multiply(matrix_a, matrix_b)

    return {
        "python_matrix": _timeit(python_impl, repeats=3),
        "native_matrix": _timeit(native_impl, repeats=3),
    }


def run() -> None:
    print("Benchmarking PyCompute++ kernels")
    sum_timings = benchmark_sum()
    print(f"Sum: python={sum_timings['python_sum']:.6f}s native={sum_timings['native_sum']:.6f}s")
    matrix_timings = benchmark_matrix()
    print(
        "Matrix multiply: python="
        f"{matrix_timings['python_matrix']:.6f}s native={matrix_timings['native_matrix']:.6f}s"
    )


if __name__ == "__main__":
    run()
