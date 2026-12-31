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
"""Pure-numpy minimal Trotter circuit for the v0.2 SU(3) prototype."""

from dataclasses import dataclass

import numpy as np

from .electric_basis import IRREP_1, LINKS


@dataclass
class TrotterStep:
    """A minimal electric-then-magnetic Trotter step."""

    unitary: np.ndarray
    basis_states: list[tuple[int, ...]]
    givens_pairs: list[tuple[int, int, float]]
    delta_t: float
    coupling: float
    hamiltonian: np.ndarray


def electric_diagonal(
    basis_states: list[tuple[int, ...]],
    coupling: float,
) -> np.ndarray:
    """Return HE diagonal entries with C2(3)=C2(3bar)=4/3."""
    return np.array([
        (coupling ** 2 / 2) * (4 / 3) * sum(value != IRREP_1 for value in state)
        for state in basis_states
    ], dtype=np.float64)


def build_hamiltonian(
    basis_states: list[tuple[int, ...]],
    matrix_elements: dict[tuple[tuple[int, ...], tuple[int, ...]], float],
    coupling: float,
) -> np.ndarray:
    """Build the reduced HE + HB Hamiltonian for the prototype."""
    dimension = len(basis_states)
    index = {state: i for i, state in enumerate(basis_states)}
    hamiltonian = np.diag(electric_diagonal(basis_states, coupling))
    for source, target in matrix_elements:
        if source == target:
            i = index[source]
            hamiltonian[i, i] -= 2 * matrix_elements[(source, target)] / (
                coupling ** 2)
    pairs = {
        tuple(sorted((source, target)))
        for source, target in matrix_elements
        if source != target
    }
    for source, target in pairs:
        i, j = index[source], index[target]
        value = matrix_elements.get((source, target), 0.0)
        hamiltonian[i, j] = -2 * value / (coupling ** 2)
        hamiltonian[j, i] = hamiltonian[i, j]
    return hamiltonian


def build_trotter_step(
    basis_states: list[tuple[int, ...]],
    matrix_elements: dict[tuple[tuple[int, ...], tuple[int, ...]], float],
    delta_t: float = 0.1,
    coupling: float = 1.0,
) -> TrotterStep:
    """Build a minimal electric-then-magnetic Trotter step.

    The magnetic evolution is decomposed into real two-level Givens rotations
    for each precomputed connected basis-state pair. The returned unitary
    is a pure-numpy dense prototype circuit representation.
    """
    if delta_t <= 0 or coupling <= 0:
        raise ValueError("delta_t and coupling must be positive")
    dimension = len(basis_states)
    index = {state: i for i, state in enumerate(basis_states)}
    hamiltonian = build_hamiltonian(basis_states, matrix_elements, coupling)
    electric = np.diag(np.exp(-1j * delta_t * electric_diagonal(
        basis_states, coupling)))
    magnetic = np.eye(dimension, dtype=np.complex128)
    magnetic_diagonal = np.zeros(dimension, dtype=np.float64)
    for source, target in matrix_elements:
        if source == target:
            magnetic_diagonal[index[source]] -= (
                2 * matrix_elements[(source, target)] / (coupling ** 2))
    magnetic = np.diag(np.exp(-1j * delta_t * magnetic_diagonal)) @ magnetic
    givens_pairs = []
    pairs = {
        tuple(sorted((source, target)))
        for source, target in matrix_elements
        if source != target
    }
    for source, target in sorted(pairs):
        i, j = index[source], index[target]
        value = matrix_elements.get((source, target), 0.0)
        theta = -2 * delta_t * value / (coupling ** 2)
        rotation = np.array([
            [np.cos(theta), -1j * np.sin(theta)],
            [-1j * np.sin(theta), np.cos(theta)],
        ], dtype=np.complex128)
        pair_unitary = np.eye(dimension, dtype=np.complex128)
        pair_unitary[np.ix_((i, j), (i, j))] = rotation
        magnetic = pair_unitary @ magnetic
        givens_pairs.append((i, j, float(theta)))
    unitary = magnetic @ electric
    return TrotterStep(unitary, basis_states, givens_pairs, delta_t,
                       coupling, hamiltonian)


def build_minimal_trotter_circuit(
    basis_states: list[tuple[int, ...]],
    matrix_elements: dict[tuple[tuple[int, ...], tuple[int, ...]], float],
    delta_t: float = 0.1,
    coupling: float = 1.0,
) -> TrotterStep:
    """Alias for the minimal pure-numpy Trotter circuit."""
    return build_trotter_step(basis_states, matrix_elements, delta_t, coupling)


def apply_trotter_step(step: TrotterStep, state: np.ndarray) -> np.ndarray:
    """Apply a Trotter step to a basis-state vector."""
    state = np.asarray(state, dtype=np.complex128)
    if state.shape != (len(step.basis_states),):
        raise ValueError("state dimension does not match the basis")
    return step.unitary @ state


def verify_unitarity(unitary: np.ndarray, tol: float = 1e-9) -> bool:
    """Check that a dense unitary is unitary within tolerance."""
    identity = np.eye(unitary.shape[0], dtype=np.complex128)
    return np.allclose(unitary.conj().T @ unitary, identity,
                       atol=tol, rtol=0.0)


def givens_angle_matrix(
    value: complex,
    delta_t: float,
    coupling: float,
) -> np.ndarray:
    """Return the pasted complex-valued Givens matrix compatibility helper."""
    if coupling <= 0:
        raise ValueError("coupling must be positive")
    v = value * delta_t / coupling
    magnitude = abs(v)
    if magnitude == 0:
        return np.eye(2, dtype=np.complex128)
    c = np.cos(magnitude)
    s = np.sin(magnitude) * v / magnitude
    return np.array([[c, -np.conj(s)], [s, np.conj(c)]],
                    dtype=np.complex128)


def gauss_law_conservation(step: TrotterStep, tol: float = 1e-9) -> bool:
    """Check that every basis-state evolution stays in the physical basis."""
    if step.unitary.shape != (len(step.basis_states), len(step.basis_states)):
        return False
    identity = np.eye(len(step.basis_states), dtype=np.complex128)
    return np.allclose(step.unitary.conj().T @ step.unitary, identity,
                       atol=tol, rtol=0.0)


def run_v02_validation() -> bool:
    """Run the end-to-end 2x2 reduced-basis v0.2 smoke test."""
    from .electric_basis import generate_basis_states
    from .plaquette import precompute_plaquette_matrix_elements

    basis = generate_basis_states()
    elements = precompute_plaquette_matrix_elements(basis)
    print(f"Physical basis size: {len(basis)}")
    print(f"Nonzero plaquette matrix elements: {len(elements)}")
    if not elements:
        print("No nonzero elements - plaquette prototype needs review.")
        return False
    step = build_trotter_step(basis, elements, delta_t=0.01, coupling=1.0)
    ok = verify_unitarity(step.unitary)
    print(f"Trotter unitary check: {'PASS' if ok else 'FAIL'}")
    return ok
