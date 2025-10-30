# Repository Guidelines

## Project Structure & Module Organization
`cpp/` contains the high-performance core: implement the ten exported routines in `compute.cpp`, declare them in `compute.h`, and manage builds with `CMakeLists.txt`. Keep generated artifacts inside `cpp/build/`. Python lives under `py/`; `main.py` exposes thin wrappers, `loop_processor.py` orchestrates task batches, and helpers/tests sit in `py/utils/` and `py/tests/`. Update both layers whenever you add or rename kernels so entry points stay aligned.

## Build, Test, and Development Commands
Set up a virtualenv with `python -m venv .venv && source .venv/bin/activate`, then `pip install -r py/requirements.txt`. Build the native library via `cmake -S cpp -B cpp/build && cmake --build cpp/build --config Release`; expect `libcompute.so` (Linux/macOS) or `compute.dll` (Windows). Run Python integration tests with `pytest py/tests`. For smoke checks, execute `python py/main.py` or `python py/loop_processor.py` and confirm C++ round-trips.

## Coding Style & Naming Conventions
Use LLVM-style C++ formatting (2-space indent, brace on same line) and run `clang-format -i cpp/*.cpp cpp/*.h` before committing. Public C++ symbols mirror the spec table (`sumArray`, `matrixMultiply`, etc.); internal helpers may use `snake_case`. Python modules follow PEP 8 with 4-space indentation, descriptive file names, and type-annotated functions. Validate inputs on the Python side so C++ focuses on pure computation. Keep binding glue minimal—prefer PyBind11 wrappers for new functionality, falling back to ctypes only when required.

## Testing Guidelines
Add `pytest` cases that hit every exported kernel and assert parity with pure-Python references. Name files `test_<feature>.py`, share fixtures via `py/tests/conftest.py`, and freeze random seeds when exercising `generateRandom`. If you introduce additional C++ logic, register unit tests under `cpp/tests/` and execute them with `ctest` from the build directory. Track performance regressions by recording baseline timings from `python py/benchmarks/run_benchmarks.py` and referencing them in PR notes.

## Commit & Pull Request Guidelines
Write imperative commit messages such as `Implement PyBind11 bridge for reverseString`. PRs must summarize API shifts, note performance deltas (attach timing tables or profiler snippets), and link any tracked issue. Verify CI passes `clang-format`, the CMake build, and `pytest` before requesting review. Include screenshots or CLI output when behavior or results formatting changes.

## Performance & Integration Tips
Benchmark locally with `python py/benchmarks/run_benchmarks.py` before merging heavy changes. Document platform-specific compiler flags in `README.md`, and update task orchestration scripts whenever new kernels join the library. Prefer deterministic tests; gate optional long-running benchmarks behind `--stress` flags so default CI stays fast.
