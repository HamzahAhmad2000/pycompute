#pragma once

#include <cstddef>

#if defined _WIN32 || defined __CYGWIN__
  #ifdef COMPUTE_BUILD
    #define COMPUTE_API __declspec(dllexport)
  #else
    #define COMPUTE_API __declspec(dllimport)
  #endif
#else
  #define COMPUTE_API __attribute__((visibility("default")))
#endif

extern "C" {
COMPUTE_API int sumArray(const int* arr, int n);
COMPUTE_API int maxSubarray(const int* arr, int n);
COMPUTE_API void matrixMultiply(const float* a,
                                const float* b,
                                float* result,
                                int rows_a,
                                int cols_a,
                                int cols_b);
COMPUTE_API void sortArray(int* arr, int n);
COMPUTE_API unsigned long long factorial(int n);
COMPUTE_API unsigned long long fibonacci(int n);
COMPUTE_API bool primeCheck(int n);
COMPUTE_API void reverseString(const char* input, char* output, int buffer_size);
COMPUTE_API double findMedian(int* arr, int n);
COMPUTE_API void generateRandom(int* arr, int n, int min_value, int max_value);
}

