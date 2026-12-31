# galois-su3-lab

[![GNU GPL v3](https://img.shields.io/badge/License-GNU%20GPL%20v3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![GitHub repository](https://img.shields.io/badge/GitHub-mixic%2Fgalois--su3--lab-181717?logo=github)](https://github.com/mixic/galois-su3-lab)
[![GitHub stars](https://img.shields.io/github/stars/mixic/galois-su3-lab?style=social)](https://github.com/mixic/galois-su3-lab/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/mixic/galois-su3-lab?style=social)](https://github.com/mixic/galois-su3-lab/forks)
[![GitHub issues](https://img.shields.io/github/issues/mixic/galois-su3-lab)](https://github.com/mixic/galois-su3-lab/issues)

> Exploratory computational framework connecting finite groups (incl. Galois groups) with SU(3) Lie groups: finite subgroup embeddings, SU(3) lattice gauge theory quantum circuits, and Galois-permutation-group QKD simulation.

**galois-su3-lab** is an exploratory research project that maps concrete,
testable correspondences between finite symmetry groups and SU(3). It
implements three routes: finite subgroup verification, SU(3) lattice gauge
theory quantum circuits, and Galois-permutation-group QKD simulation. The
project is computational and testable; it does not claim to derive SU(3) from
Galois theory.

**Status:** `v0.1 — Route One implemented; Routes Two & Three stubbed`

## Three Routes

| Route | Status | What it verifies |
|---|---|---|
| One — Finite subgroups of SU(3) | Implemented | A5 embeds in SU(3) via its 3-dimensional irrep; unitarity, determinant 1, and closure at order 60 |
| Two — SU(3) lattice gauge theory | Stub | A future 2x2 lattice circuit in a reduced electric basis |
| Three — Galois permutation group in QKD | Stub | A future BB84 simulation with Galois-permutation-derived keys |

## Scope & Risk

This project **does not claim to derive SU(3) from Galois theory**. It maps
verifiable algebraic correspondences between discrete and continuous
symmetry. Route One proves only that explicit matrices are unitary,
determinant 1, and generate a finite group of order 60. It does not prove a
general Galois-to-SU(3) derivation, a physical SU(3) model, or a quantum
advantage. Routes Two and Three are documented stubs and produce no fake
results.

## Install

```bash
pip install -e .
```

For development, install pytest with:

```bash
pip install -e ".[dev]"
```

SageMath and GAP are not required for v0.1. They are optional future backends
for broader finite-group and Galois-group identification.

## Quickstart

```bash
python examples/verify_a5_embedding.py
```

## Example output

```text
A5 SU(3) embedding verification
Check         Result
Unitary         PASS
Determinant     PASS
Group order       60
Closure         PASS
Overall         PASS
```

Run tests:

```bash
pytest -q
```

## Repository structure

```text
galois-su3-lab/
├── README.md
├── LICENSE
├── pyproject.toml
├── .gitignore
├── src/
│   └── galois_su3_lab/
│       ├── __init__.py
│       ├── finite_groups/
│       │   ├── __init__.py
│       │   ├── blichfeldt.py
│       │   ├── galois_check.py
│       │   └── embedding.py
│       ├── su3_lattice/
│       │   ├── __init__.py
│       │   ├── electric_basis.py
│       │   ├── plaquette.py
│       │   └── circuits.py
│       └── qkd_galois/
│           ├── __init__.py
│           ├── permutation.py
│           ├── bb84.py
│           └── channel.py
├── tests/
│   └── test_a5_embedding.py
├── examples/
│   └── verify_a5_embedding.py
└── docs/
    └── theory.md
```

## Roadmap

- v0.2: Route Two — SU(3) 2x2 lattice circuit
- v0.3: Route Three — BB84 + Galois keys

## Topics / tags

`quantum-chromodynamics` `su3` `galois-theory` `finite-groups`
`lie-groups` `lattice-gauge-theory` `quantum-circuits` `qkd` `bb84`
`quantum-cryptography` `group-theory` `computational-physics`

## License

GNU General Public License v3.0 or later. See [LICENSE](LICENSE).
