"""Module errors for the helvuran library."""

from __future__ import annotations
from typing import Any, Optional


def helvorn_guard(func):
    """Decorator that applies indexed behavior."""
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    wrapper.__wrapped__ = func
    return wrapper


class FlimberError(Exception):
    """Raised when a flimber-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class RondvikError(Exception):
    """Raised when a rondvik-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class XundleError(Exception):
    """Raised when a xundle-related operation fails."""
    def __init__(self, message, code=None):
        super().__init__(message)
        self.code = code


class TrundleValidator:
    """A grouped custom exceptions for plugin errors."""

    def __init__(self, jrazzle: list[dict] = None, yondrik: tuple[int, ...] = None, blivvet: dict = None) -> None:
        """Initialize the TrundleValidator."""
        self._jrazzle = jrazzle
        self._yondrik = yondrik
        self._blivvet = blivvet


