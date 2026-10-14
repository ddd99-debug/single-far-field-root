# B06 result — complete paired test and full-source radiation restriction

Author stage11r2b, round06, activation 20261014T075449Z. PHAROS.
Prepared 2026-10-14 12:44:55 UTC.
Classification: NEW_IDENTITY / NECESSARY_CONSTRAINT / METHOD_LIMIT.
Status: **AUTHOR_UNVERIFIED; ZERO native fact_submit calls.**
No endpoint pair exclusion or general N/X/CB/SC proof is claimed.

The carrying whole object is [WHOLE.md](WHOLE.md), with separate
[statement](STATEMENT.md) and [proof](PROOF.md), version v02. The proof
includes the complete finite source adjoint, the actual curved/annular/
interface terms, and Appendix A's full radiation coefficient and
successor contribution. [SOURCE_COMPARISON.md](SOURCE_COMPARISON.md)
gives the formula-level consumer and the first unresolved implication.

## Work completed

1. Reconstructed the B04 tests from the complete actual conormal source,
   including normal signs, Taylor factorials, wall area and cutoff
   corrections. With the exact positive I_n,J_n,
   Im(conj(Q_0)Q_1)=n^2 I_n J_n w_0 R^(4n+2)+O(R^(4n+3)).
   The full f_R and every remaining original source are retained.

2. Constructed the complete undivided finite two-row adjoint. The raw
   second-order successor differs from the first-wall representative
   by a cosine column. Correcting it adds
   D_(n+2)F_n/[2(n+2)] to the lower load, including every lower-state
   derivative. Smooth homogeneous adjoints eliminating the n+2 state
   have endpoint observation rank at most one. This argument uses
   only nonzero-twist points approaching 0 and covers accumulating
   components.

3. Constructed the inhomogeneous adjoints of the actual Q_0,Q_1 kernels,
   not only an abstract adjoint identity. Their exact pairing has flat
   lower-state and tau-weighted integrals, explicit direct Z and higher
   source terms, and a NONFLAT left zero-arc boundary concomitant.
   The polynomial cutoff bounds used here are proved for a regular
   c_2!=0 second-order equation; they are not bounds for a singular
   lower-state inverse. The test does not make the paired determinant
   small.

4. Paid the complete curved-PDE commutator and the physical annular
   interface source. The differentiated current is the derivative of
   the original full identity once these terms are kept. The actual
   same-origin cap current has coefficient pi w_0/[8(n+1)], which is
   nonzero at the endpoint; it was not replaced by a current times tau.

5. Executed a different outgoing original-source comparison. Two smooth
   degree-one/degree-two Herglotz adjoints give a nonzero determinant
   at scale R^(2n+6). The ENTIRE localized source radiation has singular
   values comparable to R^(n+2),R^(n+4). Its full four-wall-pair Gram
   determinant has an exact positive limit after division by R^(4n+12).
   In particular, with c_geo=(n+1)((-1)^(n/2)a(0)-e(0)),

       lim det G_R/R^(4n+12)
         >=(32pi^2 k^4/15)n^4 I_hat_n^2 J_hat_n^2 w_0^2
                                            (c_geo^2+2k^2/3)>0.

   Appendix A prints the complete limit, including the actual successor
   scalar Im Z(0). Its contribution is a constant-plus-dipole profile
   along e_1-(-1)^(n/2)e_2; it cannot cancel the forced quadratic
   spherical harmonic. The limit is strictly convex in that scalar.
   This is a source restriction, not a prescription or optimization of
   a physical density.

6. Retained the compensating sources completely: the remaining ORIGINAL
   source (1-chi_R)S and the actual annular load f_R have exactly the
   opposite two far fields. The local/complementary Gram matrix is
   [[G_R,-G_R],[-G_R,G_R]]. The calculation does not declare this
   necessary cancellation impossible.

## What was not obtained

No independent o(R^(4n+2)) bound for the original determinant, or
equivalent o(R^(4n+12)) bound for the entire radiation determinant,
was proved from flat lower conormal states. No general lower-state
observability or singular inverse upper bound was assumed. The lawful
three-quadrant whole-field doubling result was not used.

The original same-origin n>=6 endpoint exclusion, later distinct origins,
the C(0)=0 branch, and general N/X/CB/SC remain OPEN. The specific
regular two-row elimination and differentiated-current test are finished
dependent tests; this does not refute the entire endpoint mechanism.
See [FAILED_TESTS.md](FAILED_TESTS.md) for the exact distinctions.

## Publication and exact readback

The entire 57,067-byte statement-plus-proof was published as global
memory proof_attempt **c765bfa38b808e21**, timestamp
2026-10-14T12:43:40.778313+00:00. A subsequent gm_get returned evidence
exactly equal to WHOLE.md; WHOLE.md exactly equals STATEMENT.md followed
by PROOF.md. The receipt is [GM_READBACK.json](GM_READBACK.json).

- Statement SHA-256: 9b8f6f47d04173003d7821c6958837cca4ae78059a698990321dc06237def1bb
- Proof SHA-256: 03ee277684c700945fe93571d966162fb7c184afd26fac78c30871c69a758a02
- Whole SHA-256: 0d21fb101d4e330eef644a8afad9943ba172ade3e3d2b0b1057f3deb206d6fea

The early paired formula was published as **31ec2b6bc0a173a0**. Its
original source bytes, and the complete whole statement/proof v01,
are preserved in versions/v01/. The current FIRST_FORMULA only clarifies
the lower-vector notation to zeta; the current whole result is v02.
These global-memory entries are awareness, not accepted facts.

## Continuation judgment and recommendation

Is the current endpoint route worth continuing? **uncertain**.
The specified regular adjoint elimination is complete and should not be
repeated. The new full-source profiles give a concrete pair for a
nonlocal comparison, but there is no established opposite estimate.

A precise next calculation would apply the accepted complete own-wall
outgoing Green/DtN relation to the two real boundary tests chi_R psi_b
on BOTH original walls and subtract the complete relations before
estimating. It must retain the original p term, the full scattered
far field, both cross-wall responses, and the two modes isolated here.
The needed restriction concerns the actual compensating source, rather
than another finite scalar transport row or a blanket field norm.
Main alone decides whether this warrants further allocation or review.

The required worker report is
worker_report/stage11r2b/20261014T124455Z.md. This is a natural return
of capped round06; it neither closes the stage nor starts another round.
No helper, native submission, private memory access, Git operation,
mathematical computation, or model/account/API/Goal change occurred.
