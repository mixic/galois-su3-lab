# Mathematical boundaries and theory

## 1. Finite groups as compact Lie groups

A finite group has the discrete topology and is a compact zero-dimensional
Lie group. A finite subgroup of a Lie group is therefore a discrete compact
subgroup of the ambient continuous group. This statement is standard
topological group theory; see Pontryagin, *Topological Groups* (1939), and
Bourbaki, *General Topology*, Chapters 1-3.

This is a topology/representation fact, not a derivation of SU(3) from
Galois theory. Finite subgroup inclusion is an algebraic correspondence.

## 2. Finite subgroups of SU(3)

Blichfeldt's 1916 classification, *Finite Collineation Groups*, describes
finite collineation groups in projective 2-space and therefore provides the
historical classification framework for finite subgroups of SU(3) up to the
usual projective/central extensions and representation details.

The icosahedral group A5 is the 60-element alternating group. In the source
material's order notation, A5 is written A5 ≅ Σ(60). In standard group
notation, this means the icosahedral group of order 60, not the symmetric
group S60. The group PSL(2,7) has order 168 and is written PSL(2,7) ≅ Σ(168)
in the source material's order notation; it is not S168.

The v0.1 implementation explicitly constructs A5 in its 3-dimensional
icosahedral rotation representation. It does not implement the full
Blichfeldt classification.

## 3. A5 as a Galois group

A5 is the alternating subgroup of S5. A5 can occur as the Galois group of a
suitable quintic polynomial over an appropriate base field. This is different
from the general quintic: the Galois group of a general quintic over the
rational function field is S5. A5 is a proper subgroup of S5 and is not the
Galois group of the general quintic.

The v0.1 code does not identify polynomial Galois groups. `galois_check.py`
is a stub for future polynomial/resolvent backends.

## 4. Explicit boundary

**Proven by v0.1:** the two explicit 3x3 matrices are unitary and determinant
1, and their generated finite group closes at 60 distinct elements within
the tolerance. This verifies the standard real 3-dimensional icosahedral
rotation representation of A5 in SU(3).

**Analogy:** Lie's continuous transformation-group theory is used as a
modeling language for symmetry. A finite subgroup can sit inside a continuous
Lie group, and Galois permutation groups can be compared with finite
subgroups. This is a useful analogy for computational exploration.

**Speculative:** any claim that Galois theory derives SU(3), or that a
Galois permutation group physically generates the SU(3) gauge symmetry, is
not established. Route Two and Route Three are stubs; no lattice result,
QKD result, or physical interpretation is claimed.

## 5. References

- Blichfeldt, H. F. *Finite Collineation Groups*. University of Chicago Press,
  1916.
- Lie, Sophus. *Theorie der Transformationsgruppen*, 1888-1893.
- Pontryagin, L. S. *Topological Groups*, 1939.
- Carter, R. W. *Simple Groups of Lie Type*. Wiley, 1972.
- Kogut, J. and Susskind, L. "Hamiltonian formulation of Wilson's lattice
  gauge theories." *Physical Review D* 11 (1975), 395-408.
- Banuls et al. "Simulating lattice gauge theories within quantum
  technologies." *European Physical Journal D* 74 (2020), 165.
- Byrnes, T. and Yamamoto, Y. "Simulating lattice gauge theories on a quantum
  computer." *Physical Review A* 73 (2006), 022328.
- Klco et al. "Quantum-classical computation of Schwinger model dynamics
  using quantum computers." *Physical Review A* 98 (2018), 032331.

The QGP/lattice references above are a starting bibliography for Route Two.
The source material's exact QGP reference list should be added when supplied.
