"""Standard-library logging configuration."""

from __future__ import annotations

import logging
import os


def configure_logging(level: str | None = None) -> None:
    """Configure consistent application logging."""
    requested_level = (level or os.environ.get("LOG_LEVEL", "INFO")).upper()
    numeric_level = logging.getLevelNamesMapping().get(requested_level)
    if not isinstance(numeric_level, int):
        msg = f"Invalid LOG_LEVEL: {requested_level}"
        raise ValueError(msg)
    logging.basicConfig(
        level=numeric_level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
