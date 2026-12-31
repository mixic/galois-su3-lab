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
"""Permutation-key helpers for Route Three."""


def permutation_key(group: object) -> object:
    """Create a Galois-permutation key.

    Intended behavior: derive a key schedule from a finite permutation
    group and its action, following the Galois-QKD reference planned for
    docs/theory.md.
    """
    raise NotImplementedError("Route Three: see docs/theory.md §8")

