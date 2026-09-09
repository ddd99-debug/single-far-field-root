# Sources, complete coverage, and dependencies

## Primary formula sources actually checked

- NIST Digital Library of Mathematical Functions, section 10.49,
  https://dlmf.nist.gov/10.49 . Equations 10.49.1 and 10.49.6 were read
  for the exact coefficient and phase convention of the terminating
  spherical-Hankel formula. Equations 10.49.17 and 10.49.18 were read
  for the positive sum of squares on the positive real axis. The
  displayed n=0,1,2 examples were also checked against the convention.
  The present majorant, factorial envelope, tail summation, and radius
  argument are derived explicitly in this package.
- NIST DLMF, section 14.30, https://dlmf.nist.gov/14.30 . Equation
  14.30.9 was read, including its conjugation convention. Its diagonal
  specialization is the precise addition identity used in (1).

The mathematical formula renderings were read through the web tool.
The complete HTML bytes are retained privately for source provenance;
that is not a claim to have checked every unrelated formula or linked
reference on those pages. No third-party raw page is an authored proof
or an independent verification verdict.

## Classical comparison actually read

Plamen Stefanov and Gunther Uhlmann, "Local Uniqueness for the Fixed
Energy Fixed Angle Inverse Problem in Obstacle Scattering."
Author-hosted preprint:
https://www.math.purdue.edu/~stefanop/publications/obst.pdf . The exact
3-page author PDF was already retained in the earlier local package;
its full 145-line web rendering was re-read for this task, including
Theorem 1, Lemma 1, Proposition 1 and their proofs. Proposition 1 uses
the region filled by bounded common-exterior components, and explains
the nonsmooth H1_0 issue by citing Colton--Kress. Here that issue is
proved explicitly by truncation, with a self-contained nonsharp volume
constant. No priority is claimed for the filled-difference or local
uniqueness mechanisms. The author PDF is retained privately unchanged;
we do not equate its three pages with the separate journal pagination.

The printed/extracted preliminary asymptotic line in that preprint is
not used to set our convention: this package fixes scattered versus
total field explicitly in Section 1 and checks the Hankel phase directly.
No independent complete audit of the books cited by that paper has been
performed in this task.

## Frozen local dependency

The related previous package is
`.runtime/c015_fiber_geometry/`. Its STATEMENT.md and PROOF.md are
read/hash-bound in SOURCE_RECEIPT.json and retained as exact private
input copies here. They establish the nonlinear normal-graph local
uniqueness theorem and its local-discreteness/path consequences.
Their original files remain frozen and untouched. The radius and
volume-gap proofs in the present package do not depend on their
local-uniqueness theorem; only the combined topological consequences
in Section 6 do. Neither package is represented as having a fresh
native acceptance merely because the other exists.

## Standard foundations explicitly used, without invented source audits

The argument is at the ordinary classical PDE level. It uses the direct
smooth exterior Dirichlet problem, boundary regularity, outgoing radial
separation, Rellich uniqueness, unique continuation/analytic elliptic
regularity, Sobolev trace and zero-extension facts for smooth boundaries,
the Sobolev Lipschitz chain rule and locality on a level set, Plancherel,
Poincare on a ball, Rellich compactness on a ball, local Dirichlet elliptic
regularity, and the strong minimum and Hopf boundary lemmas.

All new interfaces and nonregular-domain steps are supplied explicitly
in PROOF.md. The auxiliary eigenfunction is obtained variationally;
its existence is proved, not inferred from a numerical spectrum. The
exact ball arrangements, connectedness, positive ground state, scaling,
whole-wall trace and nonzero one-sided derivative are all covered.
These standard foundational theorems have not been formally reconstructed
from axioms or reverified in their textbook generality here.

## Coverage and limits

Fully covered: T1-T4 as stated; phase/k normalization; full-coefficient
convergence, radial radiation and closed-exterior continuity; existence
of a data-only finite radius; independently checkable tail envelope;
all competitors without a size prior; nonconnected obstacle/boundary;
disconnected overlap; maximum and boundary limit; arbitrary open nested
and filled-difference components; complex-valued H1_0 truncation;
Plancherel volume constant; finite inclusion chains/component counts;
the exact auxiliary reach example and its nonphysical limitation; the
impossibility of the proposed full-ball analytic extension shortcut.

Not covered: recovery of an infinite tail envelope from only finitely
many measured coefficients; measurement stability; uniform physical
reach/curvature estimates; full-fibre finiteness; global uniqueness;
physical symmetric-difference separation; a physical same-data
counterpair; a complete native verification. General source searches
were targeted, not an exhaustive novelty survey. No missing result is
represented by a prior PASS or by an omitted native run.

All raw external sources are private. The manifest records exact bytes;
hashes bind the retained inputs but are not evidence of reading by
themselves. Actual reading scope is stated above.
