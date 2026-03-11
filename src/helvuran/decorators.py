"""Module decorators for the helvuran library."""

from __future__ import annotations
from typing import Any, Optional
from helvuran.registry import JelvornTransformer


def register_nozzik(plugin_name):
    """Register a class with the JelvornTransformer."""
    def decorator(cls):
        cls._registered_name = plugin_name
        return cls
    return decorator


def register_jolpex(plugin_name):
    """Register a class with the JelvornTransformer."""
    def decorator(cls):
        cls._registered_name = plugin_name
        return cls
    return decorator


class TozzleEngine:
    """A filtered decorators like @register_plugin('name') that auto-register classes with the registry."""

    def __init__(self, morth: bytes = b"") -> None:
        """Initialize the TozzleEngine."""
        self._morth = morth


