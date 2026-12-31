# galois-su3-lab
# Copyright (C) 2027 MILAN NIKOLIC
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""Plaquette matrix-element precomputation for the v0.2 prototype."""

from math import sqrt

import numpy as np

from .electric_basis import (
    IRREP_1,
    IRREP_3,
    IRREP_3BAR,
    LINKS,
    PLAQUETTES,
    VERTICES,
    gauss_law_ok,
    vertex_incident_links,
)


def clebsch_gordan_lookup() -> dict[tuple[str, str, str], np.ndarray]:
    """Return exact retained SU(3) fundamental CG channels.

    The lookup contains 3⊗3 -> 3bar, 3bar⊗3bar -> 3, and the
    3⊗3bar -> 1 / 3bar⊗3 -> 1 channels. The 6, 6bar, and 8 channels
    are intentionally absent because the v0.2 truncation is {1,3,3bar}.
    """
    epsilon = np.zeros((3, 3, 3), dtype=np.complex128)
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        epsilon[i, j, k] = 1 / sqrt(2)
        epsilon[j, i, k] = -1 / sqrt(2)
    delta = np.eye(3, dtype=np.complex128) / sqrt(3)
    return {
        ("3", "3", "3bar"): epsilon,
        ("3bar", "3bar", "3"): epsilon,
        ("3", "3bar", "1"): delta,
        ("3bar", "3", "1"): delta,
    }


def _m_range(irrep: int) -> range:
    return range(1) if irrep == IRREP_1 else range(3)


def _cg(r1: int, m1: int, r2: int, m2: int,
        r3: int, m3: int) -> complex:
    """CG coefficient for retained {1,3,3bar} channels."""
    if r1 == IRREP_1:
        if r2 == r3 and r2 in (IRREP_1, IRREP_3, IRREP_3BAR):
            return 1.0 if m1 == 0 and m2 == m3 else 0.0
        return 0.0
    if r2 == IRREP_1:
        if r1 == r3 and r1 in (IRREP_1, IRREP_3, IRREP_3BAR):
            return 1.0 if m2 == 0 and m1 == m3 else 0.0
        return 0.0
    if r3 == IRREP_1:
        if r1 == IRREP_3 and r2 == IRREP_3BAR:
            return 1 / sqrt(3) if m1 == m2 else 0.0
        if r1 == IRREP_3BAR and r2 == IRREP_3:
            return 1 / sqrt(3) if m1 == m2 else 0.0
        return 0.0
    if r1 == IRREP_3 and r2 == IRREP_3 and r3 == IRREP_3BAR:
        return clebsch_gordan_lookup()[("3", "3", "3bar")][m1, m2, m3]
    if r1 == IRREP_3BAR and r2 == IRREP_3BAR and r3 == IRREP_3:
        return clebsch_gordan_lookup()[("3bar", "3bar", "3")][m1, m2, m3]
    return 0.0


def cg(r1: str, m1: int, r2: str, m2: int,
       r3: str, m3: int) -> complex:
    """Return a retained {1,3,3bar} CG coefficient.

    This public string-label API follows the pasted v0.2 completion and
    delegates to the integer-label implementation used by the 2x2 prototype.
    """
    labels = {"1": IRREP_1, "3": IRREP_3, "3bar": IRREP_3BAR}
    if r1 not in labels or r2 not in labels or r3 not in labels:
        raise ValueError("CG labels must be '1', '3', or '3bar'")
    return _cg(labels[r1], m1, labels[r2], m2, labels[r3], m3)


def site_factor(
    source: tuple[int, ...],
    target: tuple[int, ...],
    vertex: tuple[int, int],
    plaquette: tuple[int, ...],
) -> complex:
    """Return the exact analytic 3⊗3bar→1 site factor for the subset.

    The current 2D torus has two spectator links at each vertex. A general
    4-link spectator contraction is not implemented. This function supports
    only the validated all1 -> alternating-3/3bar subset where both
    spectators are trivial and the plaquette pair is 3⊗3bar -> 1.
    """
    del vertex
    all_one = (IRREP_1,) * len(LINKS)
    if source != all_one and target != all_one:
        raise NotImplementedError(
            "full 4-link spectator contraction is not implemented")
    alternating = source if source != all_one else target
    if alternating not in _alternating_targets(plaquette):
        raise NotImplementedError(
            "full 4-link spectator contraction is not implemented")
    if any(alternating[i] != IRREP_1 for i in range(len(LINKS))
           if i not in plaquette):
        raise NotImplementedError(
            "full 4-link spectator contraction is not implemented")
    return 1.0 + 0j


def _alternating_targets(plaquette: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    all_one = [IRREP_1] * len(LINKS)
    targets = []
    for pattern in ((IRREP_3, IRREP_3BAR), (IRREP_3BAR, IRREP_3)):
        state = list(all_one)
        for offset, link in enumerate(plaquette):
            state[link] = pattern[offset % 2]
        targets.append(tuple(state))
    return tuple(targets)


def precompute_plaquette_matrix_elements(
    basis_states: list[tuple[int, ...]],
) -> dict[tuple[tuple[int, ...], tuple[int, ...]], float]:
    """Precompute exact all1↔alternating prototype transitions."""
    physical = set(basis_states)
    unique_plaquettes = []
    seen = set()
    for plaquette in PLAQUETTES:
        key = tuple(sorted(plaquette))
        if key not in seen:
            seen.add(key)
            unique_plaquettes.append(plaquette)
    elements = {}
    for plaquette in unique_plaquettes:
        all_one = (IRREP_1,) * len(LINKS)
        for target in _alternating_targets(plaquette):
            if target not in physical or not gauss_law_ok(target):
                continue
            elements[(all_one, target)] = 9.0
            elements[(target, all_one)] = 9.0
    return elements


def plaquette_matrix_element(
    source: tuple[int, ...],
    target: tuple[int, ...],
    plaquette: tuple[int, ...],
) -> complex:
    """Return the exact all1↔alternating prototype matrix element."""
    links = set(plaquette)
    if any(source[i] != target[i] for i in range(len(LINKS))
           if i not in links):
        return 0.0
    if source == target and all(source[i] == IRREP_1 for i in plaquette):
        return 3.0 + 0j
    all_one = (IRREP_1,) * len(LINKS)
    if source != all_one and target != all_one:
        return 0.0
    alternating = source if source != all_one else target
    if alternating not in _alternating_targets(plaquette):
        return 0.0
    dimensions = {IRREP_1: 1, IRREP_3: 3, IRREP_3BAR: 3}
    numerator = 1.0
    denominator = 1.0
    for link in plaquette:
        numerator *= dimensions[target[link]]
        denominator *= dimensions[source[link]]
    value = sqrt(numerator / denominator)
    for vertex in VERTICES:
        value *= site_factor(source, target, vertex, plaquette)
    return value


def matrix_element(
    elements: dict[tuple[tuple[int, ...], tuple[int, ...]], float],
    source: tuple[int, ...],
    target: tuple[int, ...],
) -> float:
    """Return a precomputed matrix element or zero."""
    return elements.get((source, target), 0.0)
