# Compactness route source audit

RH_MODE=RETHLAS_ONLY. The only mathematical paper imported is the
already-local primary Stefanov--Uhlmann source. It was read in full,
including definitions, Proposition 1, Lemma 1, both complete proofs,
the bracket theorem, and references. No new literature download or
environment change was needed in this branch.

Frozen inputs:

- `../sources/stefanov_uhlmann_2004.txt`, SHA256
  `ea532d917219a7d651fa4893489e375706cdcebe1a35efbf146cfca2f3791035`.
- `../sources/stefanov_uhlmann_2004.pdf`, SHA256
  `8d027c83aada9bc51b6819af120183555514df6285ddc206be6aaf6fa1c55f89`.

P. Stefanov and G. Uhlmann, *Local Uniqueness for the Fixed Energy Fixed
Angle Inverse Problem in Obstacle Scattering*, Proc. Amer. Math. Soc.
132 (2004), 1351--1354; DOI 10.1090/S0002-9939-03-07363-5.
paper_id=Stefanov-Uhlmann-2004-Local-Uniqueness;
theorem_id=Proposition 1 and Theorem 1; arXiv id=not applicable.
Primary manuscript:
<https://www.math.purdue.edu/~stefanov/publications/obst.pdf>.
Primary publication record:
<https://www.ams.org/journals/proc/2004-132-05/>.

Exact definitions and conclusions are transcribed mathematically, not
quoted, in `COMPACTNESS_ROUTE.md`. The paper's compact obstacles have
C^2 boundary and connected complements; our closure(D) fits that scope.
Its fixed angle is the incident direction, while every observation
direction is supplied. It compares full complex amplitudes, not
phaseless data. Its volume is filled mismatch, including bounded
chambers disconnected from infinity by the union, not ordinary symmetric
difference. The threshold is omega_n*k^(-n), specialized to 4*pi/(3*k^3).

The source proves the exclusion using a Dirichlet eigenfunction on a
filled mismatch component and a Poincare inequality. At the nonsmooth
component-boundary step it cites Colton--Kress Theorem 5.1 and Lemma 3.8
for H^1_0 approximation. Those book passages were not separately read
here. This route therefore records Stefanov--Uhlmann Proposition 1 as
an imported theorem, rather than pretending the source proof has been
fully reconstructed down to the book's approximation argument.

The bracket theorem needs an admissible outer obstacle with connected
complement. The explicit shell pair proves why this matters: any such
outer bracket must include its filled B_1 chamber. Neither small
symmetric difference nor small Hausdorff distance supplies a small
bracket over the unrestricted smooth class. This is the precise reason
the local theorem does not yield the proposed unrestricted packing
argument directly.

## Native retrieval record

The required native search was called with the following query:

```text
Let D and E be bounded smooth domains in a fixed ball in R^3, each with
connected exterior. Small Hausdorff distance and small volume of symmetric
difference do not prevent the union of their closures from enclosing a
bounded complementary component of fixed positive volume: thin different
escape channels in a shell. Compactness or a uniform cone condition is
required for continuity of exterior filling. Find theorems on this
geometric obstruction or compactness of domains with a uniform cone
condition.
```

The five returned theorem identifiers were:

- arXiv 1812.00775, Theorem 1.1: almost-constant-curvature stability under
  a uniform touching-ball hypothesis; not applicable here.
- arXiv 1611.02095, Theorem 1.1: analogous hyperbolic curvature stability;
  not applicable here.
- arXiv 1802.08146, Theorem 3.11: prescribed-mean-curvature geometry;
  not applicable here.
- arXiv 1604.05238, Theorem 1.2: smooth approximation of an intersection;
  potentially useful for rounding but not imported, because the exact
  defining function proves smoothness without it.
- arXiv 1510.04006, Theorem 4.1: minimal surfaces in minimally convex
  domains; not applicable here.

No theorem from these unrelated settings was used. Web fallback then
located the primary author manuscript and AMS publication record for
the already-local paper. No broad literature survey, new verifier,
subagent, or computational certificate was used.

## Boundary of the evidence

The shell and ellipsoid formulas, smoothness, connectivity, volume and
Hausdorff bounds are independently derived exact calculations. The
conditional finiteness result depends on the imported filled-mismatch
exclusion and the explicitly stated extra geometric compactness
hypotheses. No same-data property is asserted for either geometric
countertest. All original global alternatives remain outside this
scoped result.
