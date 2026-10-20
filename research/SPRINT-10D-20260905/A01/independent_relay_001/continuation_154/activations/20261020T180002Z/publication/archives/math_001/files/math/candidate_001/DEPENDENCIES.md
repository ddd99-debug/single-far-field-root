# Exact dependency boundary

Status: AUTHOR_RESEARCH. No correctness verdict is a mathematical premise.

## Carrying fixed physical theorem

**local-C152 / FIXED_PHYSICAL_FOUNDATION, sections 1–2** (no arXiv id).
Immutable carrier: `data/c154.refs/c153_proof.md`, commit
`7c5dbf5918ec50e930b9e90f4786c6d560f41dd3`, SHA-256
`7ad24b4542f9e7581381bdfb458b013c3982c772bcaaf77a5a3126ab1c0c533a`.
The complete embedded foundation body was read. Its complete body is also
included in `CARRYING_FOUNDATION.md` for the later independent reader.

The precise used statement is: for a fixed bounded \(C^\infty\) obstacle with
connected exterior in \(\mathbb R^3\), every fixed real \(k>0\) and smooth
Dirichlet datum have a unique outgoing exterior Helmholtz solution, smooth
up to the boundary. Its actual normal trace is smooth. It has the complete
differentiated far-field expansion \(u^s=e^{ikr}F/r+O(r^{-2})\),
\(\partial_ru^s=ik e^{ikr}F/r+O(r^{-2})\). Zero complete far field implies
zero outgoing field in the connected exterior. Its exterior Green formula,
with \((\Delta+k^2)\Phi=-\delta\) and obstacle-outward normals, is
\(u^s=D(u^s|_\Gamma)-S(\partial_\nu u^s)\).
Interior Dirichlet resonances are allowed.

The supplied body proves these facts using complete outgoing spherical modes,
Green flux, the all-frequency combined-field construction, its interior
impedance uniqueness argument, and boundary layer regularity. It does not
assume a simple eigenvalue or invert a resonant single-layer operator.
Both \(K\) and \(\rho K\) satisfy its hypotheses by Lemma 1 of PROOF.md.
The original plane wave has smooth boundary data.

## Elementary classical inputs with their used statements

1. A Helmholtz solution is real analytic in its open real domain. One proof
   is the harmonic lift \(e^{kt}u(x)\) in one higher dimension; harmonic
   derivative estimates give local factorial bounds. Consequently a solution
   zero on an open set vanishes on its connected domain.
2. The holomorphic implicit function theorem applies where a defining
   derivative is nonzero. A holomorphic function on a connected complex
   manifold that vanishes on a nonempty complex-open subset vanishes there
   identically. To obtain that subset from the real wall, PROOF.md explicitly
   uses two successive one-variable identity theorems.
3. For \(h\in H^1_0(A,B)\),
   \(\int|h'|^2\ge\pi^2(B-A)^{-2}\int|h|^2\). This follows from the complete
   sine expansion, or the one-dimensional Dirichlet variational principle.
   Density of compact smooth functions gives the stated Sobolev form.
4. On a bounded smooth shell, a Dirichlet eigenfunction is smooth up to the
   boundary; Green's identity is valid. Its full eigenspace is used throughout.
   The proof of the estimate does not require a list of eigenvalues.
5. Cauchy-Schwarz and compact-set differentiation under an integral with a
   fixed \(L^1\) density are used with the uniform kernel bounds displayed
   in PROOF.md.

## New carrying derivations

All of the following are proved in PROOF.md: the actual source-plane support
bound, the smooth global conjugate-coordinate path, its exact global minimum,
the positive rational certificate, cut avoidance for all source points, the
principal-root domain, full complex-surface zero propagation, the actual
\(O(b^{-1})\) source estimate, the unchanged-plane exponential contradiction,
strictness of the full-shell inequality, and complete-space pairing signs.
The exact arithmetic script checks identities; it is not an analytic proof
oracle or independent reviewer.

The coordinator's `ACTUAL_QUARTIC_PATH_001.md` and
`ACTUAL_QUARTIC_PATH_002.md` are author-side candidate inputs, not accepted
dependencies. Their equations have been reconstructed. The first note was
received after the author's initial diagnostic path computation; that
chronology does not establish novelty or independence of the final proof.

## Read context that is not a proof premise

The fixed seven-file task packet and the problem statement were read completely.
Complete old embedded bodies read for context or scope comparison include
PHYSICAL_TRACE_MATCH, RESONANCE_LEDGER, ATOMIC_AND_TWO_COPY,
PHYSICAL_EXCLUSION_SMALL_RHO, C143_PROOF_002, C143_DEPENDENCIES_002, and
C143_PROOF_007. Both retained C152 author diagnostics were also read completely.
The C143 entire-rigidity theorem is not needed by the frozen regional proof.

C153's high-frequency theorem and its acceptance are not carrying premises.
No numerical \(H(d)\), finite enumeration of actual collision points, old Xi
extension, or hidden multiplicity bound is used. The full C153 archive has
not been re-audited; reading selected complete embedded bodies is not claimed
to be reading the whole archive.

## External retrieval

Two native theorem searches returned unrelated results and supplied no theorem
used in this candidate. Built-in web search supplied no carrying scattering
theorem. The diagnostic Hankel discussion outside this candidate checks NIST
DLMF §§10.47, 10.50, and 10.19(i); those facts do not carry the regional proof.
No paper result has been substituted for the new actual source estimate.
