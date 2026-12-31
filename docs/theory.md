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

## 5. Quantum Chromodynamics: electric charge, color charge, and gauge groups

Quantum Chromodynamics (QCD) is the quantum field theory of the strong
interaction. It is structurally analogous to Quantum Electrodynamics (QED),
but the two theories have different gauge groups and different charges.

QED has the Abelian gauge group U(1). Its covariant derivative is

```
D_mu = ∂_mu + i e A_mu
```

where `e` is the electromagnetic coupling, `A_mu` is the photon field, and
the electric charge is a scalar number. A charged field transforms as
`ψ(x) -> exp(i e α(x)) ψ(x)`. The photon is the single gauge boson of U(1)
and is electrically neutral because U(1) is Abelian.

QCD has the non-Abelian gauge group

```
SU(3)_color = {U ∈ C^(3x3) | U†U = I, det(U) = 1}.
```

The three-dimensional fundamental representation is the quark color space:

```
q = (q_R, q_G, q_B)^T
q(x) -> U(x) q(x), U(x) ∈ SU(3)_color.
```

The labels `R`, `G`, and `B` are conventionally called red, green, and blue.
They are mathematical labels for the three states of the fundamental
representation, not visible light. Antiquarks transform in the conjugate
fundamental representation:

```
qbar(x) -> qbar(x) U†(x).
```

The gluon gauge field is

```
A_mu(x) = A_mu^a(x) T^a,  a = 1,...,8,
```

with `T^a` the eight generators of SU(3). Their Lie algebra is

```
[T^a, T^b] = i f^(abc) T^c,
tr(T^a T^b) = δ^(ab) / 2.
```

The QCD covariant derivative and field strength are

```
D_mu = ∂_mu + i g_s A_mu,
G_muν^a = ∂_mu A_nu^a - ∂_nu A_mu^a
          - g_s f^(abc) A_mu^b A_nu^c.
```

The QCD Lagrangian is

```
L_QCD = -1/4 G_muν^a G^(a muν)
      + sum_f qbar_f(i γ^mu D_mu - m_f) q_f.
```

The term `-g_s f^(abc) A_mu^b A_nu^c` makes QCD non-Abelian. Gluons carry
color-anticolor charge and interact with one another. Photons do not carry
electric charge and therefore do not self-interact in the basic U(1)
Maxwell theory.

The word **chromodynamics** combines the Greek *chroma* (color) with dynamics.
It is a historical name for the three-valued SU(3) gauge label. It does not
mean that quarks emit visible red, green, or blue light. The color labels are
internal gauge labels.

Observable hadrons are color singlets. A baryon is a color singlet through
the antisymmetric tensor:

```
|baryon> ∝ ε_ijk |q_R^i q_G^j q_B^k>.
```

A meson is a color singlet through the Kronecker delta:

```
|meson> ∝ δ_ij |q^i qbar^j>.
```

More generally, a physical state must be invariant under local SU(3)_color
transformations. This is the gauge-invariance statement underlying the
Gauss-law and reduced-electric-basis discussion in Route Two.

### Confinement, string stretching, and string breaking

A quark cannot normally be isolated as a free particle. The strong force
becomes approximately constant at long distances, so the potential between
a quark and an antiquark is commonly modeled as

```
V(r) ≈ -4/3 α_s(r)/r + σ r.
```

The first term is the short-distance Coulomb-like interaction. The second
term is the long-distance confinement term: `σ` is the string tension,
approximately `0.18 GeV²`, and `r` is the separation. As `r` increases, the
color field is concentrated into a narrow flux tube, often called a string.
The energy stored in the string grows approximately as `σ r`.

In a collider, a hard collision can scatter or create energetic quarks and
gluons. “Hitting a quark hard” is therefore shorthand: the collision transfers
large momentum to a colored parton, which then moves away from the rest of the
hadron. The colored parton remains connected to the color field of the
hadronic system. Pulling it farther away stretches the flux tube.

At sufficiently large separation, the stored energy becomes comparable to
the energy needed to create a new quark-antiquark pair:

```
E_string ≈ σ r
E_pair ≈ 2 m_q c²
```

The string then breaks. The vacuum contains quantum fluctuations of
quark-antiquark fields, and the large color field can convert its energy into
a real pair. The new quark attaches to one end of the broken string, while the
new antiquark attaches to the other end. Each resulting system is color-neutral
and can become a hadron, usually a meson containing one quark and one antiquark.
The process is called **hadronization**.

The energy need not stop with one pair. After the first string break, the
remaining string pieces may still have enough energy to stretch and break
again. A gluon may also split into a quark-antiquark pair, and energetic
quarks and gluons may produce further parton showers. The repeated process
creates many color-neutral hadrons.

The outgoing hadrons are usually grouped into narrow, collimated sprays
because the original energetic quark or gluon has a definite direction. Such
a spray is called a **particle jet**. A jet is not one fundamental particle;
it is a collection of hadrons, photons, and sometimes leptons produced by
the shower and hadronization of one energetic colored parton.

The phrase “energy converts to matter and antimatter” is shorthand for
`E -> q + qbar` with conserved energy, momentum, electric charge, color, and
other quantum numbers. The pair is not necessarily a proton-antiproton pair:
the most common light-pair production is `u ubar` or `d dbar`, and heavier
quark pairs are possible when enough energy is available. The process can
continue until the available energy is distributed among many hadrons.

## 6. References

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

## 7. Route Two: SU(3) lattice gauge theory

Route Two is a 2x2 SU(3) lattice circuit prototype. Its intended scope is to
construct a reduced electric basis, implement plaquette matrix elements, and
compile the resulting Hamiltonian terms into a verifiable quantum circuit.
The current v0.2 prototype is partial and validates only a reduced subset.

No lattice spectrum, gauge-invariant state, circuit result, or physical
prediction is claimed. The Kogut-Susskind Hamiltonian formulation and the
QGP/lattice references in Section 6 are starting points, not a completed
implementation or proof.

The v0.2 prototype currently validates only the exact all-trivial to
alternating 3/3bar plaquette subset. A general 4-link vertex contraction
with two spectator links is not implemented; unsupported transitions raise
NotImplementedError rather than returning a guessed matrix element.

## 8. Route Three: Galois-permutation QKD

Route Three is a future BB84 simulation whose key source is derived from a
finite permutation group. Its intended scope is to compare permutation-key
generation with random keys under configurable channel noise and
eavesdropping models. The v0.1 repository contains only documented stubs.

No BB84 security result, quantum advantage, or Galois-theoretic proof of
security is claimed. A permutation group is a computational key-generation
structure in this route, not a derivation of quantum key distribution from
Galois theory.
