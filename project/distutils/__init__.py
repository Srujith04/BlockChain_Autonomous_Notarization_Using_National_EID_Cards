"""Local shim for distutils to satisfy legacy imports.

This package provides a minimal `version.LooseVersion` compatible API
using `packaging.version` when the stdlib `distutils` is unavailable.
"""

from .version import LooseVersion

__all__ = ["LooseVersion"]
