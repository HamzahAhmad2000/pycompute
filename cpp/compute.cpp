#include "compute.h"

#include <algorithm>
#include <cmath>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <string_view>
#include <vector>

namespace {
constexpr unsigned long long kFactorialLimit = 20;  // 20! fits in unsigned long long
}

extern "C" {

int sumArray(const int* arr, int n) {
    if (!arr || n <= 0) {
        return 0;
    }
    return std::accumulate(arr, arr + n, 0);
}

int maxSubarray(const int* arr, int n) {
    if (!arr || n <= 0) {
        return 0;
    }
    int max_sum = arr[0];
    int current = arr[0];
    for (int i = 1; i < n; ++i) {
        current = std::max(arr[i], current + arr[i]);
        max_sum = std::max(max_sum, current);
    }
    return max_sum;
}

void matrixMultiply(const float* a,
                    const float* b,
                    float* result,
                    int rows_a,
                    int cols_a,
                    int cols_b) {
    if (!a || !b || !result || rows_a <= 0 || cols_a <= 0 || cols_b <= 0) {
        return;
    }
    for (int row = 0; row < rows_a; ++row) {
        for (int col = 0; col < cols_b; ++col) {
            float accumulator = 0.0f;
            for (int k = 0; k < cols_a; ++k) {
                accumulator += a[row * cols_a + k] * b[k * cols_b + col];
            }
            result[row * cols_b + col] = accumulator;
        }
    }
}

void sortArray(int* arr, int n) {
    if (!arr || n <= 0) {
        return;
    }
    std::sort(arr, arr + n);
}

unsigned long long factorial(int n) {
    if (n < 0) {
        return 0ULL;
    }
    if (n > static_cast<int>(kFactorialLimit)) {
        return 0ULL;
    }
    unsigned long long result = 1ULL;
    for (int i = 2; i <= n; ++i) {
        result *= static_cast<unsigned long long>(i);
    }
    return result;
}

unsigned long long fibonacci(int n) {
    if (n < 0) {
        return 0ULL;
    }
    if (n <= 1) {
        return static_cast<unsigned long long>(n);
    }
    unsigned long long a = 0ULL;
    unsigned long long b = 1ULL;
    for (int i = 2; i <= n; ++i) {
        const unsigned long long next = a + b;
        a = b;
        b = next;
    }
    return b;
}

bool primeCheck(int n) {
    if (n < 2) {
        return false;
    }
    if (n == 2 || n == 3) {
        return true;
    }
    if (n % 2 == 0 || n % 3 == 0) {
        return false;
    }
    const int limit = static_cast<int>(std::sqrt(static_cast<double>(n)));
    for (int i = 5; i <= limit; i += 6) {
        if (n % i == 0 || n % (i + 2) == 0) {
            return false;
        }
    }
    return true;
}

void reverseString(const char* input, char* output, int buffer_size) {
    if (!input || !output || buffer_size <= 0) {
        return;
    }
    const std::string_view view(input);
    const int length = static_cast<int>(view.size());
    const int max_copy = std::min(length, buffer_size - 1);
    for (int i = 0; i < max_copy; ++i) {
        output[i] = view[length - 1 - i];
    }
    output[max_copy] = '\0';
}

double findMedian(int* arr, int n) {
    if (!arr || n <= 0) {
        return 0.0;
    }
    std::vector<int> copy(arr, arr + n);
    std::sort(copy.begin(), copy.end());
    if (n % 2 == 0) {
        const int mid = n / 2;
        return (copy[mid - 1] + copy[mid]) / 2.0;
    }
    return static_cast<double>(copy[n / 2]);
}

void generateRandom(int* arr, int n, int min_value, int max_value) {
    if (!arr || n <= 0) {
        return;
    }
    if (min_value > max_value) {
        std::swap(min_value, max_value);
    }
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<int> dist(min_value, max_value);
    for (int i = 0; i < n; ++i) {
        arr[i] = dist(gen);
    }
}

}  // extern "C"
