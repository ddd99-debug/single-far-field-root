# Source and reading ledger — controlled round04

Worker stage11r2b; stage 20261014T075449Z. This ledger distinguishes
accepted graph premises, exact primary readings, overlap awareness, and
untested references. The new mathematical manuscript is AUTHOR_UNVERIFIED.
No external theorem is a black-box premise of its proof. No fact_submit
was made or is requested by this ledger.

## Accepted graph premises actually read

- `e134fee5ad2d6fa8`: statement and carrying common-jet argument read.
  Used for equality of the full actual edge jets, obtained only from
  equality on the exposed component E. The current normalization is taken
  from 352e15c5acb74e86; the older coordinate convention is not mixed into it.
- `2c98210dc59fde04`: statement and proof sections 1--3 and 10--11 read.
  Used for actual smooth wall sources, the two-dimensional real phase
  space, interior continuation, and the weighted boundary-frequency
  method in Section 2. The new two-face version is proved in full in
  ACTUAL_FLUID_PROOF.md, Section 1.2, not imported as an accepted extension.
  Its local nonanalytic own-fluid construction was also read. It defeats
  an automatic analytic filling inference for smooth local walls; it is
  not a global scattering pair or a genuine twist-endpoint construction.
- `352e15c5acb74e86`: full statement, the normalized tube/leading-section
  proof, and first-successor derivation read; the remainder of the full
  successor formula was already bound in round02. Used here for the exact
  transport `tau A'+[tau'/2+(n+1)delta]A=0` and
  `W_(n+1)=-n A[a C_(n+1)+e H_(n+1)]` at a first origin. Lower sections
  flat at the endpoint contribute no finite Taylor polynomial there.
- `13151e527ea18cb0`: entire native statement read. Its regular-C zero-arc
  Wronskian result supplies the optional implication from independent
  leading phases to `Im(conj(A(0))A'(0))!=0`. Its acceptance covers the
  precise zero-arc/flat-point/whole-loop theorem, not endpoint transfer or
  general uniqueness. The new source proposition states the nonzero
  Wronskian as its own explicit assumption.
- `a47c11bc04d476f2`: statement and proof headings read during overlap
  screening for full nodal/amplitude measures. Not used as a premise of
  this manuscript and not claimed to prove the new observation estimate.

## Frozen author input and overlap awareness

The complete round02 ENDPOINT_STATEMENT.md and ENDPOINT_TRANSFER.md and
their SOURCE_READINGS.md were read. The round03 ROUND_REPORT.md was read.
They remain byte-for-byte unchanged. The rank-two necessity and
superpolynomial lower transfer cost are author-level motivation only;
they are not treated as accepted predecessors of the current proof.

Global-memory recall included endpoint entries 08ef976f8be03222 and
ddb1e12986bc2b85, acceptance/handoff 556591ec5f03f150, and unpaid-transfer
obstacle 03931a4a9befde93. MAIN08 entry 48a9be701e81ac7d was read in full:
it already treats the full regularized quotient cost and nodal/wall
measures. Consequently no new standalone quotient-energy claim was
developed here. A01 source-primitive comparison 7f07a3cd9a288ca8 was seen
only as an overlap summary and is neither read as a proof nor used.
Search hits on pre-existing source commutators/modulation likewise prevent
any novelty claim for the general cutoff-commutator identity itself.

## Kenig--Zhao primary paper

Carlos Kenig and Zihui Zhao, *Boundary unique continuation on C1-Dini
domains and the size of the singular set*, arXiv:2102.07281v1 (2021).
Primary version: https://arxiv.org/abs/2102.07281v1 ; exact PDF:
https://arxiv.org/pdf/2102.07281v1 . Journal identifier checked:
https://doi.org/10.1007/s00205-022-01771-7 .

The exact version was downloaded and text-extracted once into downloads/.
Read: introduction and Theorem 1.1 on printed page 2; Definitions 2.1,
2.4, 2.7 and 2.11 and their surrounding definitions on pages 5--8;
all of Section 3, pages 10--18, including Proposition 3.10, its Rellich
calculation, Corollary 3.26 and the proof of Corollary 3.28. The full
78-page paper and the later covering proof of Theorem 1.1 were NOT read.

The tested ordinary-singular-set consequence of Theorem 1.1 is as follows
(the stronger effective-set conclusion is not used). A Dini domain is
locally a graph `xd>phi(x)` with bounded gradient and a nondecreasing
modulus theta satisfying `|grad phi(x)-grad phi(y)|<=theta(|x-y|)` and
`integral_0 theta(s)/s ds<infinity`. The class H(R,Lambda) requires a
nontrivial harmonic u on D intersect B_(5R), zero on the ENTIRE boundary
patch, `0 in boundary D`, a graph on that ball,
`theta(8R)<1/72`, `integral_0^(16R) theta(s)/s ds<=1`, and an upper bound
Lambda for the paper's modified-coordinate frequency N0(4R). Under these
hypotheses, the set `S={u=0,grad u=0}` in the closure of the domain has
`M^(d-2),*(S intersect B_(R/10))<=C(d,R,Lambda)` and is (d-2)-rectifiable.
Here `M^(s),*(A)=limsup_(rho->0)(2rho)^(s-d)|{dist(x,A)<rho}|`.
The common upper Dini modulus is part of the class convention (Remark 2.6).

Proposition 3.10 has a DIFFERENT, broader Lipschitz-domain setting. Let
Omega be Lipschitz, `0 in boundary Omega`, and A a symmetric uniformly
elliptic matrix with A(0)=Id,
`<A(X)X,n_Omega(X)> >= 0` on boundary Omega intersect B1,
`|A(X)-Id|<=theta(|X|)`, `|grad A(X)|<=theta(|X|)/|X|`, with theta Dini.
For a nonzero solution div(A grad v)=0 with zero data on that boundary
patch, set `eta_tilde=<AX,X>/|X|^2`,
`D(r)=integral_(Omega intersect B_r)<A grad v,grad v>`,
`H(r)=integral_(Omega intersect boundary B_r)eta_tilde v^2`, and N=rD/H.
The paper uses the metric g=eta_tilde A^(-1) and its weighted volume
density mu; their product gives precisely these Euclidean D,H.
For small r it proves

    N'=O(theta(r)/r)N+R_h+R_b,
    R_h=(2r/H^2)[H integral_(sphere)mu(v_rho)^2
                              -(integral_(sphere)mu v v_rho)^2]>=0,
    R_b=H^(-1) integral_(boundary Omega intersect B_r)
       (partial_n v)^2 eta_tilde^(-1)
       <AX,n_Omega><A n_Omega,n_Omega> >=0.

Sphere integrals in this display use the paper's metric surface measure;
`v_rho=<grad_g v,X/|X|>` in Euclidean pairing. Consequently
`N(r) exp(C integral_0^r theta(s)/s ds)` is increasing, with C controlled
by dimension and ellipticity. The signs rely on the WHOLE boundary term.

Applicability outcome: a single original wall is smooth and satisfies the
Dini geometry after shrinking. The three-sector union is Lipschitz but
not C1 at its reentrant edge, so Theorem 1.1 cannot be applied directly
to that union. Proposition 3.10 does NOT fail merely because the union
is Lipschitz; one must separately pay its boundary sign and coefficient
hypotheses. This prompted the direct two-face, inward-shifted-center proof
in Section 1.2, which establishes an actual uniform whole-field doubling
bound with explicit fixed-scale constants. Neither the singular-set size
conclusion nor that doubling observation bounds every selected lower
conormal coefficient. No claim is made that the literature theorem is
false, unavailable in every form, or sufficient for endpoint exclusion.

## Logunov--Malinnikova primary paper

Alexander Logunov and Eugenia Malinnikova, *Ratios of harmonic functions
with the same zero set*, arXiv:1506.08041v3, 26 April 2016.
Primary version: https://arxiv.org/abs/1506.08041v3 ; exact PDF:
https://arxiv.org/pdf/1506.08041v3 . Journal identifier checked:
https://doi.org/10.1007/s00039-016-0369-4 .

Read: printed pages 1--5 for the definitions, Theorems 1.1--1.2,
Lemma 1.3 and the local division discussion; pages 12--15 for
Lemmas 5.2--5.4 and the carrying proof of Theorem 1.2 in Section 6.1.
No claim is made to have read every intervening proof or its cited
earlier paper on local division.

In the unit ball B in R^d, define
`H_Z={u:B->R harmonic : {u=0}=Z}`. Theorem 1.2 states that constants
A(Z)>0 and R(Z)>0 exist such that every nonzero u,v in H_Z and every
multiindex alpha satisfy

 sup_(B_(1/2)) |D^alpha(u/v)|
       <= alpha! A(Z) R(Z)^|alpha| inf_(B_(1/2)) |u/v|.

The quotient is the analytically extended quotient supplied by the full
same-zero-set division argument. Lemma 1.3's local version additionally
controls the analytic derivatives of both functions and gives a positive
lower bound on the denominator's coefficient of the common leading
homogeneous harmonic polynomial. These hypotheses concern entire zero
sets and full analytic functions on a ball, not merely two shared walls.

Applicability outcome: the harmonic lift handles Helmholtz only in the
actual product-fluid domain; it does not fill material. More decisively,
Section 3 of the new manuscript proves that phases with distinct even
origins m<l have at least `(l-gcd(m,l))/2` unshared real nodal sheets in
the common quadrant. Hence their exact zero sets are unequal. Theorem
1.2 is therefore inapplicable to that pair, and its constants cannot be
asserted uniform for an unproved common nodal structure near the endpoint.

## Search trace and exclusions

Matlas `search_arxiv_theorems` was queried before the primary-paper tests
and again with the exact authors/titles and candidate statements. The
service returned neighboring or unrelated results, not the exact target
statements. The exact theorem identifiers above come from the primary
PDFs, not an invented Matlas match. These negative search outcomes do
not establish that a suitable theorem does not exist.

The returned 2212.01541 Theorem 1.1 restates a Dini singular-set theorem;
2305.05535 Corollary 1.7 assumes a singular-free divisor and a nested zero
set in a full ball. Their complete papers were not read and neither is
used. The 2402.08881v1 critical-set note was inspected only at the
abstract/search level, not used. No result from withdrawn
arXiv:1610.03237v8 or its obsolete v7 is invoked. The frozen guidance
warning about that paper is retained.

The external searches were a test of possible tools, followed by direct
reasoning. They supplied no authorized shortcut to the unpaid source
observation inequality (7.3).
