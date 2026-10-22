# W9 adoption audit

2026-10-21. Final status: the single authorized native submission was
accepted as fact `459d8bd60c5aab79`, verdict `correct`, with no critical
errors or gaps. This document records the adoption; the fact graph and
the native verdict are the correctness authority.

The complete author theorem and the associated architecture audit were read.
The theorem is submitted as one coherent result. Its predecessor is only
`f6548348a72fbee7`, freshly retrieved from the fact graph. The accepted W7
fact `51d952a7eaff5c6e` is context and a possible downstream tail result,
not a premise or a repeat submission here.

## Changes made for the native submission

1. The source remainder is written in the normalized DGS07 form
   `mu_PQ=min{2(P+1)/3,Q+1}`. With P=1,Q=0 the retained remainder and
   its m-th arclength derivative have bounds `O(K^-1+m/3)`.
   The p=1 term is retained explicitly and is O(K^-1). The proof does
   not need the stronger normalized O(K^-4/3) preprint remainder.
2. The imported current is explicitly the normal derivative of the actual
   outgoing coefficient-one total field. The ER09 source/CFIE paragraphs
   explain why interior Dirichlet resonances are not excluded. The exact
   outgoing kernel, its far-field sign and its coefficient are displayed.
3. Joint continuity in (K,z), needed for the four-variable Brouwer map,
   is proved using the fixed-boundary combined potential. The exterior
   and interior trace signs and the interior impedance identity are given.
4. The strict support inequality is used explicitly to prove regularity,
   embeddedness, strict convexity and positive curvature of the two curves.
5. The sequence quantifiers, physical field definition, far-field convention,
   constant dependencies, and matrix convergence norm are made explicit.
   The statement no longer mentions an unrelated positive model tensor.

These changes do not weaken the conclusion of the author candidate. They
remove an unnecessarily strong source estimate and make the dependency
scope explicit. No source estimate for an arbitrary changing-shape family
is asserted: exact similarity covariance reduces everything to frequency
and incidence on two fixed reference bodies.

## Mathematical checks completed before submission

- The support and radius gap bounds use the stipulated delta range.
  The reference force/width integrals and front radii give the displayed
  determinant `2560 epsilon delta>0`.
- The global Airy error is integrated, including its glancing square term.
  The cross term gives precisely the possible logarithm in `O(log K/K)`.
- The complex stationary-phase coefficient is negative real in the
  project's convention. Nonstationary contributions are bounded after
  two integrations by parts; the front and back contributions are retained.
- Exact similarity covariance includes both the normal derivative factor
  and the square-root far-field scale. No incident amplitude is changed.
- The actual force components, modulus and phase are solved at the same
  parameters in a single product box. There is no unproved continuous
  selection of three-component roots and no differentiation of a remainder.
- The outer and inner longitudinal glancing displacements are respectively
  O(E_K^3) and O(E_K^2). The full physical complex-current comparison keeps
  their incident phases and avoids division by a possibly zero current.
- The unsigned local matrix uses both its trace and its complex anisotropy.
  Nonstationary phase removes the anisotropy; analyticity and nontriviality
  of the transition function make the limiting trace strictly positive for
  every nonnegative nonzero smooth cutoff.

## Primary source reading in this round

All sources were read from the saved project copies; no duplicate download
or extraction was made. The author's earlier Matlas grounding attempt is
retained in the structured references; its unrelated hits were not assigned
an invented arXiv identifier.

- `ecevit-reitich-2006.txt`: source normalization, simple-equation caveat,
  and the complete direction-explicit Theorem 2.1, including its entire
  transition function and the printed remainder.
- `ecevit-reitich-2009.txt`: source and CFIE setup (2.1)--(2.6), the
  actual-current factorization, symbol definitions, Theorem 2.1,
  Corollary 2.1 and Remark 2.1, pp.276--282.
- `dominguez-graham-smyshlyaev-2007.txt`: Theorem 5.1 and Remark 5.2,
  complete Corollary 5.3 proof, the coefficient matching (5.13)--(5.15),
  and complete Theorem 5.4 proof, pp.493--499.
- Complete `shape_uniform_high_frequency_source_audit.md`, with its
  distinction between incidence uniformity and changing-shape estimates.

The boundary restrictions, actual coefficient-one current, all real
frequencies, and the two-dimensional kernel convention are checked.
No normalized exponential shadow remainder is imported.

## Scope retained

The theorem selects `K_m=pi m/H_0+O(log m)` and physical sizes `L_m=K_m/k`.
It does not prove existence at every prescribed real size. The original k
and incident direction stay fixed. Zero-row equality is only equality of
the four actual observables specified by the native predecessor.

The local Gram has no signed normal factor. Neither its positivity nor
exact zero rows proves the full signed-pressure inequality, an all-weight
positive pair, equality of full far fields, or the original uniqueness
theorem. The complete signed middle-weight comparison remains max's task.

Native submission source finding: `ed6585263abab75b`. The accepted fact is
`459d8bd60c5aab79`, with sole predecessor `f6548348a72fbee7`. The native
run is `20261021T140700Z_5359a8952dbd`; its verification report says
`correct`, with empty critical_errors and gaps. The accepted statement
was freshly fetched and matches the submitted statement exactly. No
repair or second submission was needed. The exclusive turn is released
with the completed timestamped worker report.
