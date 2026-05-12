"""Core decorator implementation for execution time measurement."""

import time
import functools
import logging
from typing import Any, Callable, Optional, TypeVar

F = TypeVar("F", bound=Callable[..., Any])

logger = logging.getLogger("perf_trace")


class TimingResult:
    """Container for function timing results."""

    def __init__(self, func_name: str, elapsed: float, args_count: int):
        self.func_name = func_name
        self.elapsed = elapsed
        self.args_count = args_count

    def __repr__(self) -> str:
        return f"⚡ {self.func_name} took {self.elapsed:.4f}s ({self.args_count} args)"


def trace(
    threshold: Optional[float] = None,
    log_level: int = logging.INFO,
) -> Callable[[F], F]:
    """
    Decorator that measures and logs function execution time.

    Args:
        threshold: If set, only log when execution exceeds this threshold (seconds).
        log_level: Logging level for output (default: INFO).

    Example:
        >>> @trace(threshold=0.1)
        ... def slow_function():
        ...     time.sleep(0.5)
    """
    def decorator(func: F) -> F:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            start = time.perf_counter()
            result = func(*args, **kwargs)
            elapsed = time.perf_counter() - start

            if threshold is None or elapsed > threshold:
                result_msg = TimingResult(func.__name__, elapsed, len(args))
                logger.log(log_level, str(result_msg))

            return result
        return wrapper  # type: ignore
    return decorator
