"""Finite subgroup catalog derived from the Blichfeldt classification."""


def finite_subgroups() -> dict:
    """Return the v0.1 catalog entries that have explicit implementations.

    A5 is implemented explicitly with a 3-dimensional icosahedral
    representation. Other entries remain catalog stubs for future releases.
    """
    return {
        "A5": {
            "order": 60,
            "su3_representation": "3-dimensional icosahedral rotation representation",
            "implemented": True,
        }
    }

