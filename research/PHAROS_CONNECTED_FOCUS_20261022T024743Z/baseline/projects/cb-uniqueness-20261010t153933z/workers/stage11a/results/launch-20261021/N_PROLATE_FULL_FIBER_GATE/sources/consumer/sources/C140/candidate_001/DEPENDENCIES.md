# C140 exact dependency boundary

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
No claim is imported from an old verdict label alone. All local supplied
bindings are remeasured in SOURCE_CHECK.json. No fresh remote authentication
is claimed by this native author, and no repository branch is changed.

## Carrying local sources: exact statements used

### D1. Fixed-domain outgoing variational foundation

Source: data/c140.refs/C048_P.md, Appendix F, “Actual analytic dependence for a
fixed smooth obstacle.” Its parameter-dependence clauses are unused.

Complete used statement: for a fixed bounded smooth sound-soft obstacle with
connected exterior, a sphere of radius R enclosing its closure, and real k>0,
the exact outgoing spherical operator has multipliers
T_k,l=k h_l'(kR)/h_l(kR). It is bounded H^(1/2)->H^(-1/2).
On the H1 space with zero inner trace, the form
integral(grad u.grad conjugate(v)-k^2u conjugate(v))
minus the outer pairing <T_k gamma u,gamma v> is a bounded invertible map to
the dual. The exterior Dirichlet problem therefore has its unique actual
outgoing solution; smooth data give smooth one-sided traces. Outgoing fields
are O(1/r), and zero complete complex far field implies zero in the connected
exterior. These assertions include every real k>0, without excluding interior
Dirichlet resonances.

The supplied proof provides the explicit spherical outgoing polynomials,
nonzero denominators from their Wronskian, a coercive reference form, compact
perturbation, Fredholm index zero and the positive imaginary outgoing-flux
kernel argument. Its unused forward reference to an amplitude identity is
not relied on. C140 defines C_a and beta in the precise fixed H1 norm in
PROOF §3, and proves a concrete lift estimate and exact Green pairing.
Thus no unknown target full-sum norm is a premise.

### D2. Angular compact spectral construction

Same source, C048_P.md §2. Complete used statement: on the unit sphere the
form integral(|grad Y|^2+q^2 eta^2|Y|^2), domain H1, gives a nonnegative
selfadjoint operator with compact inverse after adding 1 and a complete real
orthonormal spectral basis; its rotation-invariant subspace is invariant.
Restricting to that subspace gives the Legendre baseline l(l+1).
For a potential between 0 and q^2, min-max gives
n(n+1)<=lambda_n<=n(n+1)+q^2. The compactness proof is the complete
spherical-harmonic tail estimate in the supplied text.
C140 supplies all new degree tails, simplicity, parity and entire continuation.

### D3. Exact original-plane confocal exclusion

Sources: data/c140.refs/C048_S.md statement (A), C048_P.md §§1–4 and Appendix F,
and exact C048_req1.json / C048_resp1_body.json.

Complete statement in its used specialization: fix k>0, an axis d and focal
distance f>0. For the same coefficient-one axial plane exp(ik y.d), and
E_t={|y_perp|^2/[f^2(t^2-1)]+(y.d)^2/[f^2t^2]<1}, any 1<a<b have the property
that the actual outgoing sound-soft total field of E_a cannot vanish on the
whole surface partial E_b. Its full surface L2 residual is strictly positive.
The original stronger (A) permits an arbitrary fixed common outside obstacle
C disjoint from closure(E_b), with both exteriors connected; C140 uses C empty.

Its proof uses two whole confocal zero walls to eliminate every angular
coefficient with eigenvalue above q^2 b^2, then extends the resulting finite
sum and contradicts the prescribed plane at infinity. C140 invokes this only
after proving xi constant on the actual common curve and hence obtaining
the second entire confocal zero wall. It does not use that old elimination
to truncate the single-spheroid actual field.

Measured exact request binding: C048_req1.statement is character-for-character
C048_S.md, and C048_req1.proof is C048_P.md. Actual response 1 says correct,
with empty critical_errors and gaps, for precisely (A)–(C); it is supplied
in full. Response 2 and req2c concern additional shield results, unused here.
The recorded DLMF E9/E10 pointer correction and stale unused amplitude pointer
remain preserved in the original C048_ACCEPT.md and are not silently edited.

Fixed remote binding for C048 files:
repository ddd99-debug/single-far-field-root,
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/.
Local filename C048_P.md maps to P.md, etc.
P.md SHA-256 869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd;
S.md SHA-256 c30c32f81f82dc850809c96a80db51555ad438abad0a74b610b1a39f154a3519.
SOURCE_CHECK.json expands every exact path, byte count, SHA-256 and Git blob.
paper_id/arXiv_id: not applicable to these local artifacts.

### D4. Local analytic-set and physical-wall arguments

Source: data/c140.refs/C139_PROOF.md §§2.2–2.5 and §§3–6, with
C139_DEPENDENCIES.md and the actual bound response supplied.

Complete local analytic-set statement used: the proper zero set of finitely
many holomorphic functions on a complex surface has a relatively closed pure
one-dimensional part, locally represented by finitely many parametrized
nonconstant analytic branches. A connected component of that part is closed
and analytic in the surface. Local singular branches are handled by a finite
power substitution; this imposes neither a finite global sheet count nor a
proper coordinate projection. The supplied proof constructs the root
polynomial by contour integrals, removes repeated factors, uses finite local
monodromy, and removes bounded singularities of the resulting roots.

The precise subharmonic facts used are also reconstructed there:
a finite upper-semicontinuous locally bounded-above function satisfying disk
harmonic comparison is subharmonic; a bounded-above subharmonic function on
the entire plane is constant. C140 proves its own compact-end comparison,
global radius bound and floor envelope. It does not import the sphere's
zero-at-the-center boundary treatment.

Complete physical-wall facts used: smooth sound-soft exterior fields have
smooth exterior traces; zero Cauchy data on an open wall patch permit
distributional zero extension, elliptic regularity and analytic continuation,
so the actual normal derivative cannot vanish on any nonempty open patch.
At an off-axis point with nonzero normal derivative, a locally tangent
rotational field gives a transverse smooth meridian arc; the nonzero real
phase gradient and the analytic implicit function theorem make it analytic,
and complexification gives a common-zero germ. C140 restates these arguments
with its proved focal-complement continuation and its prolate Jacobian.

C139's sphere response, its positive sphere-radius law and its final B_all
are not premises for any new spheroidal estimate.

Fixed binding:
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
prefix research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/final_001/files/math/.
C139_PROOF.md maps to PROOF.md;
SHA-256 638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a.
The complete declared source bindings, not a transcript, define the bytes.
paper_id/arXiv_id: not applicable.

## New derivations and foundational facts

PROOF §§1–4 prove the spheroidal all-degree estimates, outgoing construction,
monodromy and physical continuation from the displayed equations.
The spherical j_l/h_l finite and power-series formulas are rederived there;
they are consistent with the supplied C139 formulas but require no missing
C059 or C138 file. No external research-paper theorem is imported.

Foundational facts used with their assumptions: compact selfadjoint spectral
theory and min-max for the closed forms above; bounded positive resolvent
bounds; the holomorphic identity and maximum principles; termwise derivatives
of normally convergent holomorphic sums; Cauchy estimates; ODE uniqueness and
Gronwall on compact nonsingular paths; the residue theorem and reduction of
order; real analytic implicit functions; local elliptic regularity for the
constant-coefficient Helmholtz equation; and the elementary smooth-surface
inverse function theorem. The Helmholtz analyticity can be seen by the
harmonic lift exp(ks)u(x). All are applied on the domains stated in PROOF.

## Unaccepted suggestions and unused bridge

The input TASK, MATH_NOTE and SOURCES, and the three new coordinator notes,
were read as unaccepted proposals. The manuscript independently proves its
claims. The coordinator's weaker P1 coefficient estimate is not a needed
premise. The compact-end suggestion agrees with the independently developed
floor argument and is checked in full in §5. The Wronskian denominator
proposal is not needed: §3.2 controls the normalized amplitude at infinity
by a compact-circle ODE estimate and the maximum principle. No quantitative
endpoint lower bound or a second-factorial denominator claim is assumed.

Native memory initialization and theorem retrieval were actually refused.
They were not retried or bypassed; the exact refusals are in TOOL_AND_RUN_RECORD.
No new verifier or Horizon request was dispatched by the author.

## First open arrow and scope

No unproved mathematical arrow is identified in the completed author
candidate after its self-audit. The open validation arrow is:
this exact frozen T_pro packet and all carrying source bytes ->
coordinator-dispatched independent native review.
This is not an accepted theorem until that review actually returns and is
adjudicated. No formalization or broader two-nonprolate uniqueness is claimed.

