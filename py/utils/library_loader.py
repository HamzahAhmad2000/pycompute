import ctypes
import os
import platform
from pathlib import Path
from typing import List, Optional, Sequence


def _candidate_names() -> Sequence[str]:
    system = platform.system()
    if system == "Windows":
        return ("compute.dll",)
    if system == "Darwin":
        return ("libcompute.dylib", "compute.dylib")
    return ("libcompute.so", "compute.so")


def _candidate_directories() -> List[Path]:
    root = Path(__file__).resolve().parents[2]
    build_dir = root / "cpp" / "build"
    return [build_dir, root]


def load_library(explicit_path: Optional[str] = None) -> ctypes.CDLL:
    """Load the compiled compute library, searching common locations."""
    if explicit_path:
        return ctypes.CDLL(explicit_path)

    env_override = os.getenv("PYCOMPUTE_LIB_PATH")
    if env_override:
        return ctypes.CDLL(env_override)

    for directory in _candidate_directories():
        for name in _candidate_names():
            candidate = directory / name
            if candidate.exists():
                return ctypes.CDLL(str(candidate))
    names = ", ".join(_candidate_names())
    raise FileNotFoundError(
        f"Unable to locate compute library. Expected one of: {names}."
    )


__all__ = ["load_library"]
