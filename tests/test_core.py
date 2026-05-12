"""Tests for perf-trace core functionality."""

import time
from perf_trace import trace, TimingResult


def test_trace_basic() -> None:
    """Test that trace decorator works and returns correct result."""
    call_log = []

    @trace()
    def fast_func(x: int) -> int:
        return x * 2

    result = fast_func(5)
    assert result == 10


def test_trace_threshold() -> None:
    """Test threshold filtering."""

    @trace(threshold=0.5)
    def fast_func() -> str:
        return "fast"

    result = fast_func()
    assert result == "fast"


def test_timing_result_repr() -> None:
    """Test TimingResult string representation."""
    tr = TimingResult("test_func", 0.1234, 2)
    assert "test_func" in repr(tr)
    assert "0.1234" in repr(tr)
