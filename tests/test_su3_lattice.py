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
import numpy as np

from galois_su3_lab.su3_lattice.circuits import (
    apply_trotter_step,
    build_hamiltonian,
    build_trotter_step,
    givens_angle_matrix,
    run_v02_validation,
    verify_unitarity,
)
from galois_su3_lab.su3_lattice.electric_basis import (
    basis_state_to_bits,
    bits_to_basis_state,
    generate_basis_states,
    gauss_law_ok,
)
from galois_su3_lab.su3_lattice.plaquette import (
    cg,
    precompute_plaquette_matrix_elements,
    site_factor,
)


def test_basis_encoding_and_gauss_law() -> None:
    basis = generate_basis_states()
    assert basis
    assert all(gauss_law_ok(state) for state in basis)
    assert bits_to_basis_state(basis_state_to_bits(basis[0])) == basis[0]


def test_plaquette_precomputation_and_trotter_unitarity() -> None:
    basis = generate_basis_states()
    elements = precompute_plaquette_matrix_elements(basis)
    assert elements
    assert all(value == 9.0 for value in elements.values())
    step = build_trotter_step(basis, elements, delta_t=0.01, coupling=1.0)
    assert verify_unitarity(step.unitary)
    assert len(step.givens_pairs) > 0


def test_small_dt_matches_exact_hamiltonian_limit() -> None:
    basis = generate_basis_states()
    elements = precompute_plaquette_matrix_elements(basis)
    delta_t = 1e-6
    step = build_trotter_step(basis, elements, delta_t, coupling=1.0)
    exact = build_hamiltonian(basis, elements, coupling=1.0)
    expected = np.eye(len(basis), dtype=np.complex128) - 1j * delta_t * exact
    assert np.allclose(step.unitary, expected, atol=1e-9, rtol=0.0)


def test_trotter_application_preserves_basis_dimension() -> None:
    basis = generate_basis_states()
    elements = precompute_plaquette_matrix_elements(basis)
    step = build_trotter_step(basis, elements, delta_t=0.01)
    state = np.zeros(len(basis), dtype=np.complex128)
    state[0] = 1
    assert apply_trotter_step(step, state).shape == (len(basis),)


def test_v02_validation_smoke() -> None:
    assert run_v02_validation() is True


def test_public_cg_api_and_unimplemented_four_link_contraction() -> None:
    assert abs(cg("3", 0, "3bar", 0, "1", 0) - 1 / np.sqrt(3)) < 1e-12
    assert abs(cg("3", 0, "3", 1, "3bar", 2) - 1 / np.sqrt(2)) < 1e-12
    source = (1, 0, 0, 1, 0, 2, 2, 0)
    target = (2, 0, 0, 2, 0, 1, 1, 0)
    try:
        site_factor(source, target, (0, 0), (0, 6, 3, 5))
    except NotImplementedError:
        pass
    else:
        raise AssertionError("full 4-link contraction should be explicit")


def test_pasted_lattice_compatibility_and_givens_matrix() -> None:
    from galois_su3_lab.su3_lattice.electric_basis import (
        Lattice,
        generate_physical_basis,
        gauss_law_ok,
    )

    lattice = Lattice(nx=2, ny=2)
    basis = generate_physical_basis(lattice)
    assert len(basis) == 115
    assert all(gauss_law_ok(lattice, state) for state in basis)
    rotation = givens_angle_matrix(1.0 + 0j, 0.01, 1.0)
    assert np.allclose(rotation.conj().T @ rotation, np.eye(2), atol=1e-12)
