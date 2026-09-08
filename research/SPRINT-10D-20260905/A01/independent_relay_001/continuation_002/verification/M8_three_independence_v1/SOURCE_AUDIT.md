# Three-term rigidity source and role audit

RH_MODE=RETHLAS_ONLY. The candidate is a direct topological and analytic
proof. No paper-specific result is imported as a black-box premise.

The original coefficient-one plane-wave problem and continuation002
context were already read. The parent explicitly supplied and this
helper read `../THREE_COLLINEAR_PHYSICAL_FIELDS.md`, which derives a
bounded proportional common-exterior branch from a hypothetical three
collinear physical extensions. The helper's new proof does not assume
that branch lemma: it proves three-term rigidity directly from the
global zero-extension identity.

The interior analytic input is stated and explained in blueprint.md by
harmonic lifting and the Poisson formula. Smooth obstacle boundary
regularity, continuous zero Dirichlet trace, and nonzero coefficient-one
plane-wave asymptotics are properties of the original physical fields.
Equal far fields enter the optional coefficient normalization through
outgoing uniqueness outside a ball; that normalization is not needed
for the new domain-rigidity deduction.

The parent identified phase independence, eigenspace multiplicity, and
nodal-volume restrictions as known earlier relay work. They are labeled
as reused context and are not claimed as new output. The new proof uses
neither spectral multiplicity nor an optical Green identity. No planar
screen monodromy construction was inspected or duplicated.

## Required native search 1

The first search asked whether equal-data sound-soft fields that are
proportional on a bounded common-exterior component have their scalar
restricted by outgoingness, flux, real coefficients, or Dirichlet nodal
geometry. It returned:

- arXiv 2012.00149, Theorem 1.5, magneto-telluric coefficient recovery
  from a family of boundary data;
- arXiv 2212.09369, Theorem 3.1, phaseless imaging with variable point
  sources and added measurements;
- arXiv 2203.03010, Theorem 3.2, a nonlocal fractional inverse problem;
- arXiv 1811.01663, Theorem 4.2, conductive scattering with extra
  nonresonance and coefficient hypotheses;
- arXiv 1610.05836, Theorem 4.3, surrounding-medium recovery with an
  open interval of frequencies and special medium assumptions.

None addresses the present single-field hidden scalar claim under the
original assumptions. None was imported. A narrow web fallback for
complex Dirichlet eigenfunctions and current yielded general quantum
and PDE material, but no result was needed: the sine/exponential and
spherical Bessel tests in HOSTILE_TESTS are checked directly.

## Required native search 2

After finding the new argument, a second native search gave its precise
proposed statement: three bounded regular-open one-sided obstacles with
connected exteriors, nonzero analytic exterior Dirichlet fields, and a
three-term identity with nonzero constant coefficients must have equal
domains, by boundary matching and a bounded relatively clopen union.

The returned identifiers were arXiv 1311.1576 Theorem 1.1;
1104.0789 Theorems 1.3 and 1.4; 1103.0113 Corollary 1.2; and
2110.09265 Theorem 1.1. These concern magnetic, biharmonic, or nonlocal
inverse coefficient problems with families of boundary data. Their
assumptions and conclusions do not supply the three-term result, and
none was used. The new proof is self-contained at the explicitly stated
standard interior analytic level. No literature novelty claim follows
from these negative search results.

## Exact evidence and reproducibility

The candidate proof has no numerical computation. The hostile tests
use explicit Helmholtz formulas, exact one-sided traces, and a smooth
implicit radial construction with the derivative bound -95/2592<0.
No numerical root or floating-point existence claim occurs. No new
paper, runtime, package, or interpreter was downloaded or installed.

All outputs are in this owned directory and append-only relay memory.
The helper did not submit native verification. The parent may freeze
the complete statement and proof for a fresh independently recorded
verification request; this helper's derivation is not such a verdict.
