"""Galois-group identification helpers.

Route One's v0.1 implementation does not perform polynomial Galois-group
identification. A future backend may use SageMath or GAP.
"""


def identify_galois_group(polynomial: object) -> object:
    """Identify the Galois group of a polynomial.

    Intended behavior: determine a permutation group from polynomial
    factorization and resolvent data, following standard computational
    Galois-theory algorithms. This is a documented stub.
    """
    raise NotImplementedError("Route One: see docs/theory.md")

