"""Batch processor that repeatedly exercises the C++ kernels."""

from __future__ import annotations

import random
from typing import Dict, Iterable, List

from main import (
    find_median,
    generate_random,
    max_subarray,
    matrix_multiply,
    prime_check,
    sum_array,
)


def loop_test(iterations: int = 5, vector_size: int = 10) -> List[Dict[str, object]]:
    """Run a series of random tasks against the native library."""
    outcomes: List[Dict[str, object]] = []
    for index in range(iterations):
        data = [random.randint(-10, 10) for _ in range(vector_size)]
        total = sum_array(data)
        max_sum = max_subarray(data)
        median = find_median(data)
        matrix = matrix_multiply(
            [[1.0, float(index)], [float(index + 1), 2.0]],
            [[float(index), 1.0], [1.0, float(index + 2)]],
        )
        outcomes.append(
            {
                "iteration": index + 1,
                "data": data,
                "sum": total,
                "max_subarray": max_sum,
                "median": median,
                "matrix": matrix,
                "prime_seed": prime_check(abs(total)),
            }
        )
    return outcomes


def _render(outcomes: Iterable[Dict[str, object]]) -> None:
    for outcome in outcomes:
        print(f"Iteration {outcome['iteration']}")
        print(f"  data={outcome['data']}")
        print(f"  sum={outcome['sum']} max_subarray={outcome['max_subarray']} median={outcome['median']:.2f}")
        print(f"  prime_seed={outcome['prime_seed']}")
        print(f"  matrix={outcome['matrix']}")
        print("-")


if __name__ == "__main__":
    _render(loop_test())
