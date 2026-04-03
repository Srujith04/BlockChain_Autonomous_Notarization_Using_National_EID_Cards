"""Minimal LooseVersion shim using packaging.version.parse

This provides the comparison semantics expected by code that imports
`from distutils.version import LooseVersion` (e.g. older Django versions).
"""
try:
    # If real distutils is available in the environment, prefer it.
    from distutils.version import LooseVersion as _StdLooseVersion
    LooseVersion = _StdLooseVersion
except Exception:
    from packaging.version import parse as _parse

    class LooseVersion:
        def __init__(self, v):
            self._v = _parse(str(v))

        def __str__(self):
            return str(self._v)

        def __repr__(self):
            return f"LooseVersion('{self._v}')"

        def _other(self, other):
            if isinstance(other, LooseVersion):
                return other._v
            return _parse(str(other))

        def __lt__(self, other):
            return self._v < self._other(other)

        def __le__(self, other):
            return self._v <= self._other(other)

        def __eq__(self, other):
            return self._v == self._other(other)

        def __ne__(self, other):
            return self._v != self._other(other)

        def __gt__(self, other):
            return self._v > self._other(other)

        def __ge__(self, other):
            return self._v >= self._other(other)
