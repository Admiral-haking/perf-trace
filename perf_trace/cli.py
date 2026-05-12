"""Command-line interface for perf-trace."""

import sys
import time
import logging


def main() -> None:
    """Run a demo of perf-trace functionality."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    print("🔧 perf-trace v0.1.0 — Function Execution Tracker")
    print("=" * 50)
    print("\n📦 Import the decorator in your code:\n")
    print("    from perf_trace import trace")
    print()
    print("    @trace(threshold=0.1)")
    print("    def my_function():")
    print("        ...")
    print()
    print("📊 Example output:")
    print("    ⚡ my_function took 0.2534s (2 args)")
    print()
    print("🔗 https://github.com/Admiral-haking/perf-trace")
