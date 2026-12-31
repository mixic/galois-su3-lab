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
"""Route Two: minimal 2x2 SU(3) lattice circuit prototype."""

from .circuits import (
    build_minimal_trotter_circuit,
    build_trotter_step,
    run_v02_validation,
)
from .electric_basis import generate_basis_states
from .plaquette import precompute_plaquette_matrix_elements

__all__ = [
    "build_minimal_trotter_circuit",
    "build_trotter_step",
    "generate_basis_states",
    "precompute_plaquette_matrix_elements",
    "run_v02_validation",
]

