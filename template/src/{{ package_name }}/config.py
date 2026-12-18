"""Small environment-variable helpers."""

from __future__ import annotations

import os


def get_env(name: str, default: str | None = None) -> str | None:
    """Return an environment variable or its default value."""
    return os.environ.get(name, default)


def require_env(name: str) -> str:
    """Return a required environment variable or raise a clear error."""
    value = os.environ.get(name)
    if value is None or not value.strip():
        msg = f"Required environment variable is not set: {name}"
        raise RuntimeError(msg)
    return value
