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

