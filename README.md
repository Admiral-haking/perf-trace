# perf-trace ⚡

[![Python](https://img.shields.io/badge/Python-3.9+-blue)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)
[![CI](https://github.com/Admiral-haking/perf-trace/actions/workflows/ci.yml/badge.svg)](https://github.com/Admiral-haking/perf-trace/actions)

A lightweight Python decorator for measuring and logging function execution time.

## Quick Install

```bash
pip install perf-trace
```

## Usage

```python
from perf_trace import trace
import time

@trace(threshold=0.1)  # Log only if execution > 0.1s
def fetch_data(url: str) -> dict:
    time.sleep(0.5)
    return {"status": "ok"}

fetch_data("https://api.example.com")
# Output: ⚡ fetch_data took 0.5034s (1 args)
```

## API

| Decorator | Description |
|-----------|-------------|
| `@trace()` | Log all function calls |
| `@trace(threshold=0.5)` | Log only calls exceeding 0.5s |
| `@trace(log_level=logging.WARNING)` | Custom log level |

## Development

```bash
pip install -e ".[dev]"
pytest tests/ -v
```

## 💡 Design Decisions

- **Minimal dependencies**: Pure Python, no external packages required
- **Decorator pattern**: Non-invasive, easy to add/remove
- **Threshold filtering**: Avoid noise from fast functions

## 🚀 Production Checklist

- [x] PyPI-ready package structure
- [x] Comprehensive test suite
- [x] CI/CD Pipeline (GitHub Actions)
- [x] Cross-platform support
- [ ] Code coverage reporting
- [ ] Type stubs (PEP 561)
