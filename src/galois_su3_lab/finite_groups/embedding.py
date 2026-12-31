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
"""Explicit SU(3) embedding verification for the icosahedral A5 group."""

import numpy as np


def a5_generators() -> tuple[np.ndarray, np.ndarray]:
    """Return the standard real 3D icosahedral rotation generators.

    The first matrix is a 72-degree rotation about the z-axis. The second
    is a 180-degree rotation about the axis through the midpoint of an
    icosahedral edge. Together they generate the 60-element rotation group
    A5 in the 3-dimensional irreducible representation.
    """
    theta = 2.0 * np.pi / 5.0
    rotation_5 = np.array(
        [
            [np.cos(theta), -np.sin(theta), 0.0],
            [np.sin(theta), np.cos(theta), 0.0],
            [0.0, 0.0, 1.0],
        ],
        dtype=np.complex128,
    )

    phi = (1.0 + np.sqrt(5.0)) / 2.0
    vertex = np.array([0.0, 1.0, phi])
    vertex /= np.linalg.norm(vertex)
    edge_midpoint = np.array([0.5, (1.0 + phi) / 2.0, phi / 2.0])
    edge_midpoint /= np.linalg.norm(edge_midpoint)

    # Rotate the coordinate system so the chosen 5-fold vertex axis is z.
    x_axis = np.array([1.0, 0.0, 0.0])
    x_axis -= np.dot(x_axis, vertex) * vertex
    x_axis /= np.linalg.norm(x_axis)
    y_axis = np.cross(vertex, x_axis)
    coordinate_change = np.vstack((x_axis, y_axis, vertex))
    axis_2 = coordinate_change @ edge_midpoint
    rotation_2 = 2.0 * np.outer(axis_2, axis_2) - np.eye(3)
    return rotation_5, rotation_2.astype(np.complex128)


def verify_su3_embedding(
    generators: list[np.ndarray] | tuple[np.ndarray, ...],
    order: int = 60,
    tol: float = 1e-9,
) -> dict:
    """Verify SU(3) matrices and closure of their generated finite group.

    The BFS includes each generator and its inverse. Elements are deduplicated
    with an absolute allclose tolerance. Closure is proven when the queue
    empties at exactly ``order`` distinct elements; a larger group is rejected.
    """
    matrices = [np.asarray(matrix, dtype=np.complex128) for matrix in generators]
    if not matrices or any(matrix.shape != (3, 3) for matrix in matrices):
        raise ValueError("generators must contain 3x3 matrices")
    if order <= 0 or tol <= 0:
        raise ValueError("order and tol must be positive")

    identity = np.eye(3, dtype=np.complex128)
    unitary = all(
        np.allclose(matrix.conj().T @ matrix, identity, atol=tol, rtol=0.0)
        for matrix in matrices
    )
    det_one = all(
        np.isclose(np.linalg.det(matrix), 1.0, atol=tol, rtol=0.0)
        for matrix in matrices
    )

    seeds = []
    for matrix in matrices:
        seeds.extend((matrix, np.linalg.inv(matrix)))

    elements = [identity]
    queue = [identity]
    queue_index = 0
    while queue_index < len(queue):
        current = queue[queue_index]
        queue_index += 1
        for seed in seeds:
            product = current @ seed
            if any(
                np.allclose(product, existing, atol=tol, rtol=0.0)
                for existing in elements
            ):
                continue
            elements.append(product)
            queue.append(product)
            if len(elements) > order:
                return {
                    "order": len(elements),
                    "unitary": unitary,
                    "det_one": det_one,
                    "closed": False,
                    "passed": False,
                }

    closed = len(elements) == order
    return {
        "order": len(elements),
        "unitary": unitary,
        "det_one": det_one,
        "closed": closed,
        "passed": unitary and det_one and closed,
    }

