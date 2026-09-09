# Primary-source comparison and dependency ledger

Retrieval date: 2026-09-09. This is a bounded comparison, not a complete priority search. No novelty claim is made. Mathematical claims of this package are proved in PROOF.md; neither a previous PASS label nor an all-incidence inverse theorem is a dependency.

## S1. Generalized Karp invariance theorem: exact quantifiers

T. Ha-Duong, *An invariance theorem in acoustic scattering theory*, Inverse Problems **12** (1996), 627-632, DOI [10.1088/0266-5611/12/5/007](https://doi.org/10.1088/0266-5611/12/5/007). The [author-uploaded complete journal paper](https://www.researchgate.net/publication/231111093_An_invariance_theorem_in_acoustic_scattering_theory) was read, including Sections 2-3, Lemma 2.1, Corollary 2.1, Theorem 3.1, and Lemmas 3.1-3.2 and their proofs. The scanned journal pages establish 1996; the hosting page's 1999 metadata is inconsistent. Publisher retrieval failed, so access was through the identified author upload.

Equation (12), used by Theorem 3.1, quantifies over every observation direction, every incidence direction, and each orthogonal transformation in the subgroup. It is simultaneous covariance of the two-direction far-field function. The setting permits disconnected obstacles but requires connected exterior. Corollary 2.1 is the direct covariance implication. Lemma 3.1 uses vanishing total-field Cauchy data on a boundary patch and the behavior at infinity. The global converse employs an all-incidence density argument in Lemma 3.2.

Application here: related primary precedent and an assumption check only. It does not provide the fixed-single-incidence Killing equivalence. Our boundary argument uses distributional zero extension across a smooth surface; it does not assume an analytic boundary or import the global converse.

## S2. Translation phase convention

Bo Zhang and Haiwen Zhang, *Recovering scattering obstacles by multi-frequency phaseless far-field data*, Journal of Computational Physics **345** (2017), 58-73, DOI [10.1016/j.jcp.2017.05.022](https://doi.org/10.1016/j.jcp.2017.05.022), [author manuscript](https://arxiv.org/html/1610.05879), [PDF](https://arxiv.org/pdf/1610.05879).

Equation (1.9), Theorem 2.1 and the accompanying proof were inspected. Their translation factor is exp(ik ell dot(d-eta)), consistent with this package. The paper's obstacle setting is two-dimensional. Its proof refers onward for the translation identity; it is not imported as a three-dimensional theorem. Our three-dimensional affine-isometry law is derived directly in PROOF.md Section 5. The source also provides a primary comparison for the loss of translation information in modulus-only data.

## D. Standard dependencies and where the delicate steps are supplied

| Ingredient | Precisely required here | Treatment |
| --- | --- | --- |
| Direct sound-soft scattering | Smooth exterior solution for smooth incident data, outgoing scattered field, and uniqueness for connected exterior | Standard direct-problem framework; uniqueness argument stated in PROOF.md Section 1 |
| Exterior Green representation | The full-boundary simple-layer representation with physical total normal derivative | Formula (1), with incident contribution canceled; no interior nonresonance assumption |
| Rellich's lemma | Zero full far field of an outgoing Helmholtz field outside a ball implies that field vanishes there | Exact standard statement used in Sections 1-2 |
| Interior unique continuation | A Helmholtz solution zero on an open subset of a connected source-free domain is zero everywhere | Constant-coefficient analytic elliptic regularity |
| Smooth boundary regularity | Local smoothness of the zero-Dirichlet physical field up to each boundary patch | Used to define continuous q and boundary derivatives |
| Boundary Cauchy uniqueness | Both traces zero on an open C-infinity patch imply local vanishing | Proved by zero extension and distributional Helmholtz regularity in Section 3 |
| Differentiation at infinity | Rotation and translation derivatives preserve radiation with the stated far field | Exact smooth a(1/r,eta) expansion and equations (5)-(8), not differentiation of an unsupported remainder |
| Smooth ODE existence and uniqueness | Complete boundary tangent curves agree with the ambient affine flow | Compactness, explicit flow and inverse-flow argument in Section 4 |

No boundary integral equation invertibility at an interior eigenfrequency is used. No assumption of connected obstacle, connected boundary, analytic boundary, nonvanishing q at every boundary point, or inverse-scattering uniqueness is used.

## Retrieval limits

Search results also exposed bibliographic leads on Ramm's symmetry papers and related Karp extensions. They were not used as mathematical evidence because their primary theorem/proof scope was not established in this bounded task. The absence of a located identical single-incidence statement is not evidence of novelty. No broad original-problem literature verdict is made.
