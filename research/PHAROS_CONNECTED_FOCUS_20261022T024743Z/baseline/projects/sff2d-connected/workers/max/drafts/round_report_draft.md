# Superseded report draft

The completed report is ../../worker_report/max/20261021T114243Z.md.
The counterexample was accepted as fact 20f9e688b3a33c06; pending language below
records the earlier drafting state and is superseded by that completed report.

## Assignment and scope

Test the auxiliary implication C_W for two independently solved, strictly
nested admissible sound-soft obstacles at the original fixed k,d and the same
coefficient-one plane wave. Full zero-weight phase-matrix equality is required;
equal full far fields are not assumed. This is an auxiliary countertest, not a
construction of counterexamples to the main inverse-scattering problem.

## Completed verified work

Native fact `f6548348a72fbee7` accepted the exact zero-weight and finite-weight
decomposition. Its zero rows are precisely equality of complex backscatter
F(-d) and of both real radiation-momentum components. Under those rows, the
first pressure moment is a full annular stress term minus the spatial moment of
the complete outer mismatch tensor. The zero rows remove its total integral,
but do not themselves sign its first moment. The fact retains the actual
independent sources, with no mode truncation, spectral restriction or presumed
matching. Its stronger zero-outer-trace case gives the strict Gram positivity.

GM: proof attempt `1deacd5abff9361e`, accepted summary `9acf194c64017abc`,
verification `5b8cc7f41bdc8231`. Local proof:
`workers/max/drafts/CW_force_conditioned_decomposition.md`.

## Substantial further construction

One complete actual-source counterexample candidate was developed and submitted
as GM proof attempt `1b8a825646393d1e`, predecessor `f6548348a72fbee7`.
Local proof: `workers/max/drafts/CW_high_frequency_countertest.md`.

It uses two fixed smooth positive-curvature centrally symmetric convex bodies.
The outer elongated oval has leading drag 4/3, zero lateral force, front radius
1, halfheight 2 and inradius at least sqrt(2), but very small transverse weighted
pressure. The inner near-circle has the same three leading observables and lies
inside radius 1.1. Its curvature is
1+(sin(2theta)-(7/2)sin(4theta))/1000. At transverse normalized weight sigma=1/10,
the scalar geometric weighted-pressure difference is strictly below -1/20.

Only a relative scale and the two body rotations vary. The limiting map of
drag, lateral force and squared backscatter modulus has Jacobian
[[4/3,0,0],[0,4,0],[1,0,12/1000]], with determinant 64/1000. Uniform
high-frequency asymptotics plus a local inverse and Brouwer fixed point solve
the three exact physical observables for every sufficiently large geometric
scale L. A translation parallel to d of absolute size at most pi/(2k) then
aligns complex backscatter exactly. Strict nesting survives. Fact
f6548348a72fbee7 gives exact zero-weight phase matrices. The full two-phase
matrix difference at tau=1/(10L), a perpendicular to d, tends after division by
k^2 L to a negative scalar matrix; the fixed phase vector b=(1,0) is a witness.

The candidate is not a numerical approximation or a selected source mode. The
original k and d remain fixed; large effective frequency arises only by exact
geometric scaling. No numerical computation was run and no helpers were spawned.

## Source audit

The load-bearing analytic input is the parameter-explicit full-current expansion
in Ecevit-Reitich MPI preprint 137/2006, Theorem 2.1, corroborated by the published
Numer. Math. 114 (2009) version, Theorem 2.1/Corollary 2.1 and Theorem 3.3 (m=0).
The published paper explicitly removes dependence on invertibility of its
simple integral equation. The planar global-extension proof and symbol meanings
were read in Dominguez-Graham-Smyshlyaev, Numer. Math. 106 (2007), Section 5,
Theorem 5.1 and Corollary 5.3. Full DOI, PDF URL, local path and SHA256 metadata
were supplied in external_refs. Matlas returned no applicable result; the
primary publisher/author PDFs were read. The original Melrose-Taylor 1985 PDF
was unavailable, and no unseen original statement is imported.

The actual backscatter magnitude law is derived in the submitted proof by
stationary phase from the complete boundary source, using the project
normalization c_K=exp(i pi/4)/sqrt(8pi K). The modern Majda-law restatement was
read for orientation but not imported because its complex phase convention
needed separate conversion. Taylor's displayed three-dimensional source formula
is supporting exposition only, not used as a planar theorem.

## Verifier status to complete

Initial counterexample submission was rejected with verdict `wrong` solely for
P6: the extra conclusion named C_W without defining that assertion in the
self-contained statement. The verifier explicitly identified no mathematical
error in Sections 1-5 and independently retrieved ER06/DGS07. Its report is
`verifier/runs/20261021T112343Z_6a4e42a3117d/log.md`.

The statement was rewritten to define the complete admissible obstacle class,
actual outgoing fields, pressure matrices, matrix signs, and every quantifier
of C_W before stating the theorem. The proof was unchanged. Repair evidence is
GM `6242d7c0c32c8b71`. This repaired submission is pending at the time of this
draft. Insert its final outcome and fact_id or remaining repair before publishing
the completed report. A favorable mathematical review with a P6 gap is not being
counted as acceptance.

## Route assessment to finalize

The two-fixed-body construction is worth continuing if repair is needed because
it turns the exact four-scalar conditioning into a nonsingular finite-dimensional
problem, with a strict matrix-sign margin. If accepted, the task C_W is resolved
negatively, and its proposed redundancy branch should be retired. This does not
prove the original single-wave uniqueness theorem or a universal separator;
equal full far fields impose much more than the four zero-weight observables.
