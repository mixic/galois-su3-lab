"""SU(3) embedding verification stubs for v0.1."""

import numpy as np


def a5_generators() -> tuple[np.ndarray, np.ndarray]:
    """Return two 3x3 matrices generating A5 in SU(3).

    This placeholder is replaced by the Route One implementation in the
    feature commit.
    """
    raise NotImplementedError("Route One: see docs/theory.md")


def verify_su3_embedding(
    generators: list[np.ndarray] | tuple[np.ndarray, ...],
    order: int = 60,
    tol: float = 1e-9,
) -> dict:
    """Verify unitarity, determinant, and generated-group order."""
    raise NotImplementedError("Route One: see docs/theory.md")

