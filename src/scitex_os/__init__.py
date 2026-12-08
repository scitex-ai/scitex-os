#!/usr/bin/env python3
"""OS helpers for hosts, file moves, and process liveness."""

from __future__ import annotations

try:
    from importlib.metadata import PackageNotFoundError
    from importlib.metadata import version as _v

    try:
        __version__ = _v("scitex-os")
    except PackageNotFoundError:  # pragma: no cover — only when not installed
        __version__ = "0.0.0+local"
    del _v, PackageNotFoundError
except ImportError:  # pragma: no cover — only on ancient Pythons
    __version__ = "0.0.0+local"
from ._check_host import check_host, is_host, verify_host
from ._mv import mv
from ._pid_alive import pid_alive

__all__ = [
    "__version__",
    "check_host",
    "is_host",
    "mv",
    "pid_alive",
    "verify_host",
]
