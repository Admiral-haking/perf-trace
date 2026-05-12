"""perf-trace: A lightweight Python decorator for measuring function execution time."""

from .core import trace, TimingResult

__all__ = ["trace", "TimingResult"]
__version__ = "0.1.0"
