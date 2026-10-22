# MAIN18 — the full incident correction in a positive source perturbation

2026-10-14. Main AUTHOR_UNVERIFIED. This is a mathematical test of a
possible positivity argument for the SAME canonical source. It is not a
new physical experiment, medium assumption, matching pair or accepted
fact. General N/X/CB/SC remain open. No computation or submission.

The concrete question is whether positivity of the canonical residual
operator, together with unchanged actual scattering, forces the response
to its plane-source column to be nonradiating. The answer furnished by
the complete calculation below is that this test leaves an exact forced
incident correction. It cannot supply that implication on its own.

## 1. The positive operator determined by the original field

Use the original nested pair, shell Omega, actual U=p+s=p-K_0 p,
rho,a,T_a and ENTIRE Dirichlet eigenspace E in N04's statement. K_0 is
the complete own-exterior outgoing Dirichlet solution operator for L.
The only input concerning the canonical minimization is the explicitly
stated source entrance in that developing candidate; it is not accepted
by virtue of this note. Here is the projection algebra independently.

In H_a=L2(Omega,a dx), let V=T_a+E and R be the orthogonal projection
onto V-perp. The sum is closed: modulo closed T_a its extra image is
finite dimensional. Both summands are invariant under conjugation,
so R is real. Orthogonality to T_a and E shows directly that the
canonical residual psi_a=(I-P_a)(p-e_a) is R p. Thus f_a=a R p.
This identification uses all E; no single chosen shell state replaces it.

For w,z in H1(Omega), define the form

  b(w,z)=integral a (R w) conjugate(R z)
        =integral a (R w) conjugate(z).

It is nonnegative and Hermitian, with pairings linear first. Its volume
distribution is B w=a R w, extended by zero. In particular

  B e=0 for EVERY e in E,    B U=0,    B p=f_a,
  B(K_0 p)=f_a,             b(p,p)=delta_a^2.       (18.1)

The last source equality uses K_0 p=p-U on the actual shell. No outgoing
extension of a conjugate field is involved.

The map B is bounded from H1(Omega) to compactly supported ambient H^-1.
For clarity this follows from the full positive amplitude equation,
not a boundedness assumption on a. For a compact ambient h, that equation
gives

 integral a|h|^2 <= integral |h|^2 d nu
 <=2||grad rho_tilde||infty ||h||2 ||grad h||2
                      +k^2||rho_tilde||infty ||h||2^2.

A bounded shell extension gives the corresponding H1 trace bound.
Projection contraction and Cauchy--Schwarz therefore give
|b(w,z)|<=C||w||H1||z||H1. For ambient z the same bound applies to its
restriction. The literal density a Rw is L1 by Cauchy--Schwarz against
the finite measure a dx. B introduces no hidden wall delta. E remains
in its full kernel, including every repeated mode.

## 2. A bounded original outgoing inverse, not a shell inverse

Let R_0 h be the unique complete own-exterior outgoing solution of
L v=-h with zero inner trace, for compact H^-1 sources in the closed
shell. Its restriction to Omega is bounded into H1(Omega). This is the
same accepted own-fluid construction used by the canonical response:
truncate the outgoing fundamental kernel to get the local H^-1 to H1
map, then subtract its complete inner Dirichlet correction. There is no
inverse of L on its resonant shell Dirichlet space here.

Consequently T=(R_0 B)|_Omega is bounded on H1(Omega). For real lambda
with |lambda| ||T||<1, the series sum_(j>=0)lambda^j T^j converges in
operator norm. This explicitly constructs all inverses below. It also
proves uniqueness in the outgoing zero-inner-trace class: the difference
would restrict to z=lambda Tz, hence vanish, and then vanish globally by
the complete source representation. No compact-Fredholm black box is
needed, and no positivity of an indefinite real Helmholtz inverse is used.

Define the MATHEMATICAL test operator L_lambda=L+lambda B in G_-,
where B reads only the shell restriction. This is nonlocal and does not
belong to the original physical obstacle class. Let K_lambda g be its
outgoing solution with complete inner boundary value g, and v_lambda
its outgoing zero-inner-trace solution of L_lambda v_lambda=-f_a.
Their shell restrictions and global reconstructions obey exactly

 K_lambda g=K_0 g+lambda R_0 B K_lambda g,
 v_lambda=v_0+lambda R_0 B v_lambda,  v_0=R_0 f_a.   (18.2)

The convergent series supplies both fields and their full exterior
responses, not only a formal first variation. Restriction solutions
reconstruct globally by (18.2). All conormals are defined using these
literal complete volume sources.

## 3. The source-specific cancellation, including infinity and both walls

Apply (18.2) to the original plane boundary datum p. By (18.1),

  K_lambda p-K_0 p
    =lambda (I-lambda T)^(-1) R_0 B K_0 p
    =lambda v_lambda.                                  (18.3)

This holds throughout G_- after the same reconstruction, not just in
the shell. The incident plane itself has L_lambda p=lambda f_a.
Therefore the total field with that plane and the forced scattered
correction is

  U_lambda=p-K_lambda p+lambda v_lambda
           =p-K_0 p=U.                                 (18.4)

Indeed L_lambda U_lambda=0, its COMPLETE inner trace is zero, and its
scattered part is outgoing. The boundary trace, all weak conormals, the
outer-wall trace and the full far field of this total field are unchanged.
This also follows from BU=0, but (18.3) identifies which source response
is retained when the total field is split into incident and scattered
pieces. At the outer wall, for example,

 Tr_+ K_lambda p-Tr_+ K_0 p=lambda Tr_+ v_lambda,
 r_(K_lambda p)-r_(K_0 p)=lambda r_(v_lambda),

and there is the identical inner-conormal relation. At infinity,

 F_(K_lambda p)-F_(K_0 p)=lambda A_lambda.                (18.5)

All equalities use the FF4 normalization; no extra factor is introduced.
Differentiation at lambda=0 is justified by the norm-convergent series:

  (d/dlambda) K_lambda p|0=v_0,
  (d/dlambda) U_lambda|0=0.                              (18.6)

Thus unchanged total scattering does NOT identify the far field A_0 of
the response to f_a with zero. It identifies two full, equal responses
in (18.5), with opposite signs in the total-field decomposition.
Deleting the forced lambda v_lambda term would incorrectly treat p as
a homogeneous incident solution of L_lambda in the shell.

## 4. What this changes in the N search

This supplies a fully specified positive operator, bounded original
outgoing inverse and exact all-small-lambda calculation on the original
canonical source. It is a method test, not an independent restriction on
the original pair. Its positivity is compatible with BU=0 and with
b(p,p)=delta_a^2>0 from the candidate source entrance. No assertion that
A_0 is actually nonzero or zero follows from it.

To use a sign-varying or positive test perturbation as an N producer,
one must obtain a relation beyond this engineered kernel identity and
pay the forced incident column. A local scalar perturbation does not
share BU=0 unless it vanishes where U is nonzero, so replacing B by a
local positive multiplication also changes the argument and needs a
new actual constraint. This note does not authorize varying the given
physical experiment or claim equality of any new measured data.

The unchanged complete-return formula remains
<q_(v_0),p>=delta_a^2-A_0(d). Even establishing A_0=0 by another method
would leave a positive inner return requiring its own opposite bound.
The new operator calculation neither pays nor removes that last arrow.

Overlap searches are saved in control/MAIN18_*SEARCH.json. They returned
earlier full-source/adjoint and positive-gap attempts, including dependent
Green rows. This note does not claim a new standard theorem or novelty.
It uses no new external analytic input beyond the precisely scoped
accepted amplitude and own-exterior interfaces; the source construction
and all new deductions remain explicitly unverified.
