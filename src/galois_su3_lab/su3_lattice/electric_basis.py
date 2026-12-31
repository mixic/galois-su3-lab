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
"""Reduced electric basis for the v0.2 2x2 SU(3) prototype."""

from dataclasses import dataclass
from itertools import product
from typing import Dict, List, Tuple

IRREP_1 = 0
IRREP_3 = 1
IRREP_3BAR = 2
IRREP_NAMES = {IRREP_1: "1", IRREP_3: "3", IRREP_3BAR: "3bar"}

TRIV = "1"
FUND = "3"
ANTI = "3bar"
IRREPS = (TRIV, FUND, ANTI)
DIM = {TRIV: 1, FUND: 3, ANTI: 3}
CONJ = {TRIV: TRIV, FUND: ANTI, ANTI: FUND}
ENCODE = {TRIV: (0, 0), FUND: (0, 1), ANTI: (1, 0)}
DECODE = {value: key for key, value in ENCODE.items()}

VERTICES = ((0, 0), (1, 0), (0, 1), (1, 1))
LINKS = (
    ((0, 0), (1, 0)), ((1, 0), (0, 0)),
    ((0, 1), (1, 1)), ((1, 1), (0, 1)),
    ((0, 0), (0, 1)), ((0, 1), (0, 0)),
    ((1, 0), (1, 1)), ((1, 1), (1, 0)),
)
PLAQUETTES = (
    (0, 6, 3, 5), (1, 4, 2, 7),
    (2, 7, 1, 4), (3, 5, 0, 6),
)


@dataclass(frozen=True)
class Lattice:
    """Pasted v0.2 compatibility lattice API for a 2x2 torus."""

    nx: int = 2
    ny: int = 2

    @property
    def n_vertices(self) -> int:
        return self.nx * self.ny

    @property
    def n_links(self) -> int:
        return 2 * self.n_vertices

    def vertex(self, x: int, y: int) -> int:
        return (x % self.nx) + self.nx * (y % self.ny)

    def link_index(self, x: int, y: int, direction: str) -> int:
        vertex = self.vertex(x, y)
        if direction == "x":
            return 2 * vertex
        if direction == "y":
            return 2 * vertex + 1
        raise ValueError(direction)

    def links_at_vertex(self, vertex: int) -> List[Tuple[int, int]]:
        x, y = vertex % self.nx, vertex // self.nx
        return [
            (self.link_index(x, y, "x"), +1),
            (self.link_index(x, y, "y"), +1),
            (self.link_index(x - 1, y, "x"), -1),
            (self.link_index(x, y - 1, "y"), -1),
        ]

    def plaquette_links(self, x: int, y: int) -> List[Tuple[int, int]]:
        return [
            (self.link_index(x, y, "x"), +1),
            (self.link_index(x + 1, y, "y"), +1),
            (self.link_index(x, y + 1, "x"), -1),
            (self.link_index(x, y, "y"), -1),
        ]


def vertex_incident_links(vertex: tuple[int, int]) -> tuple[int, ...]:
    """Return the four incident link indices at a 2x2 torus vertex."""
    return tuple(i for i, (source, target) in enumerate(LINKS)
                 if vertex == source or vertex == target)


def _singlet_multiplicity(irreps: Tuple[str, ...]) -> int:
    n1 = irreps.count(TRIV)
    n3 = irreps.count(FUND)
    na = irreps.count(ANTI)
    if n3 != na:
        return 0
    if n3 == 0:
        return 1
    if n3 in (1, 2):
        return 1
    return 0


def gauss_law_ok(
    state_or_lattice: tuple[int, ...] | Lattice,
    state: tuple[str, ...] | None = None,
) -> bool:
    """Check the minimal pair-singlet Gauss-law prototype at each vertex.

    A vertex is allowed to have all trivial links, or equal counts of 3 and
    3bar with one or two such pairs. This represents 3⊗3bar -> 1 pair
    singlets and leaves the vertex singlet multiplicity at one.
    """
    if state is not None:
        lattice = state_or_lattice
        if not isinstance(lattice, Lattice):
            raise TypeError("lattice must be a Lattice")
        for vertex in range(lattice.n_vertices):
            irreps = []
            for link, sign in lattice.links_at_vertex(vertex):
                irrep = state[link]
                irreps.append(irrep if sign > 0 else CONJ[irrep])
            if _singlet_multiplicity(tuple(irreps)) == 0:
                return False
        return True

    state = state_or_lattice
    if len(state) != len(LINKS):
        return False
    for vertex in VERTICES:
        values = [state[i] for i in vertex_incident_links(vertex)]
        n3 = values.count(IRREP_3)
        n3bar = values.count(IRREP_3BAR)
        if n3 != n3bar or n3 not in (0, 1, 2):
            return False
        if n3 == 0 and any(value != IRREP_1 for value in values):
            return False
    return True


def generate_basis_states() -> list[tuple[int, ...]]:
    """Generate the physical reduced-basis states for the 2x2 lattice."""
    return [state for state in product(range(3), repeat=len(LINKS))
            if gauss_law_ok(state)]


def generate_physical_basis(lattice: Lattice) -> List[Tuple[str, ...]]:
    """Generate the pasted string-label compatibility basis."""
    return [
        state for state in product(IRREPS, repeat=lattice.n_links)
        if gauss_law_ok(lattice, state)
    ]


def basis_to_bits(state: Tuple[str, ...]) -> Tuple[int, ...]:
    """Encode string irrep labels as 2 bits per link."""
    bits = []
    for irrep in state:
        bits.extend(ENCODE[irrep])
    return tuple(bits)


def bits_to_basis(bits: Tuple[int, ...]) -> Tuple[str, ...]:
    """Decode 2 bits per link into string irrep labels."""
    if len(bits) % 2 != 0:
        raise ValueError("bit string length must be even")
    state = []
    for i in range(0, len(bits), 2):
        pair = (bits[i], bits[i + 1])
        if pair not in DECODE:
            raise ValueError(f"unphysical bit pair {pair}")
        state.append(DECODE[pair])
    return tuple(state)


def build_index(basis: List[Tuple[str, ...]]) -> Dict[Tuple[str, ...], int]:
    """Return the pasted string-label compatibility index."""
    return {state: i for i, state in enumerate(basis)}


def basis_state_to_bits(state: tuple[int, ...]) -> int:
    """Encode link irreps as 2-bit dense values in a 16-bit integer."""
    if len(state) != len(LINKS):
        raise ValueError("state must contain one irrep for each link")
    encoded = 0
    for link, irrep in enumerate(state):
        if irrep not in IRREP_NAMES:
            raise ValueError(f"unknown irrep code: {irrep}")
        encoded |= irrep << (2 * link)
    return encoded


def bits_to_basis_state(bits: int) -> tuple[int, ...]:
    """Decode a 16-bit dense irrep encoding into a link-irrep tuple."""
    if bits < 0 or bits >= 1 << (2 * len(LINKS)):
        raise ValueError("bits outside the 16-bit link encoding")
    return tuple((bits >> (2 * link)) & 0b11 for link in range(len(LINKS)))


def encode_state(state: tuple[int, ...]) -> int:
    """Alias for dense 2-bit link-irrep encoding."""
    return basis_state_to_bits(state)


def decode_state(bits: int) -> tuple[int, ...]:
    """Alias for decoding a 16-bit link-irrep encoding."""
    return bits_to_basis_state(bits)
