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

