# PyCompute++ – Hybrid C++–Python High-Performance Engine

PyCompute++ couples a C++ kernel library with lightweight Python orchestration. The C++ layer implements ten CPU-intensive routines (array math, sorting, matrix ops, numerical sequences), while Python handles workflow control, aggregation, and presentation.

## Prerequisites
- Python 3.10+
- `pip`
- A C++17-compatible compiler (e.g., `g++` 11+ or MSVC 2019+)
- CMake 3.15+

## Quick Start
```bash
# 1. Clone or unpack the project, then from the repo root:
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r py/requirements.txt

# 2. Build the native shared library
cmake -S cpp -B cpp/build
cmake --build cpp/build --config Release

# 3. Run a demo of all kernels
python py/main.py

# 4. Execute the loop processor workload
python py/loop_processor.py
```

The compiled library is written to `cpp/build/` (e.g., `libcompute.so`, `compute.dll`, or `libcompute.dylib`). The Python bindings discover it automatically; set `PYCOMPUTE_LIB_PATH=/path/to/library` to override the location.

## Testing
```bash
pytest py/tests
```
The test suite verifies each exported C++ function through the Python bindings. Install and build the library beforehand so the shared object is available during the run.

## Benchmarks
```bash
python py/benchmarks/run_benchmarks.py
```
This script compares native kernels to pure-Python fallbacks for representative workloads. Use it when evaluating performance regressions or optimizations.

## Troubleshooting
- Rebuild the library if you change any files under `cpp/`.
- Ensure the virtual environment is active before running Python scripts.
- On Windows, open a "x64 Native Tools" shell so `cl.exe` is available for CMake.
