# C111/T016 author A: an actual full-inverse signed seed pairing

AUTHOR_CANDIDATE. Exact rational enclosure calculation with an analytic
infinite-tail proof. Independent review and proof service: NOT_SUBMITTED by
this role. The word "verified" is not an acceptance claim in this document.
The terminal author verdict is CHECKPOINT.

## Scope and hypotheses

Use the SAME C095/C105 spherical auxiliary seed, normalized wave number1,
fixed unit plane p(x)=exp(i x3), real u in I=[2/25,9/100], v=1/10, and
zeta=u+i v. No freely selected incidence, finite-mode physical wall, or
opponent-solid evaluation is introduced. Let

    tau=(-15+sqrt(160*pi^2-375))/4,
    a=-pi+sqrt(pi^2+tau), b=a+2*pi,
    H_l=j_l+i y_l, E_l=H_l(b)/H_l(a),
    gamma=-a^(-2), alpha=-(ab)^(-1), beta=-1/(b^2 E_3).

The material balls have radii a,b and are strictly nested. Their full common
exterior and the inner-ball fluid shell are the ones in the frozen seed proof.
The auxiliary field is exp(i chi)(phi_0+zeta phi_3 P_3), with
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a). This calculation is at t=0 and does not
remove q_0 from the incident field or produce an original-plane nonlinear pair.

M is multiplication by P_3 in the unnormalized real Legendre coefficient
basis P_l(1)=1. All four exact product coefficients in the attached
C095_infinite_inverse.tex are used. Write er=diag Re(E_l), ei=diag Im(E_l),

    A=alpha ei+v(alpha er M-beta M er)
       +u(alpha ei M+beta M ei)+(u^2+v^2) beta M ei M,
    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)],  g_0=f, g_1=-i f,
    r_j=gamma^-1[alpha Im g_j+u beta M Im g_j-v beta M Re g_j].

These two columns are the two real phase coordinates of the SAME plane.
Define, for n>=0,

    Dstar_n=A_(n+3,n)(0)                  if n<32,
    Dstar_n=A_(n+3,n)(17/200)             if n>=32,
    T_nc=A_(n+3,c)/Dstar_n,
    V_j,n=(r_j)_(n+3)/Dstar_n,
    L=P_{1,2} A, R=P_{1,2}[r_0,r_1],
    C=L T^-1[V_0,V_1]-R.

This is the fixed-denominator polynomial T from C105_B_SEED section5 and
C110 B003, not a tail-diagonal normalization silently depending on u.
It acts on the complete real ell-infinity space; ||T^-1||<8 on I is reused
with its complete proof and finite certificate as described below.

Rows of T have support c in [max(0,n-3),n+9]. The lower-than-n columns can
only be n-3,n-1, from the full M ei M term. They are not discarded.

Define the finite low functional

    ell(u)=R22(u) L_row1(u)-R12(u) L_row2(u),
    N(u)=R22 C12-R12 C22.

Here ell is a source-weighted low row, NOT the barycenter functional ell_c.
The true fixed seed has center0. The corrected positive-state center-frame
identity from repair007 is not altered or used as an additional control.

## Exact reduction and the trial identity

With h_1=T^-1 V_1, cancellation of the two raw source products gives

    N=ell h_1.

This is old B004 algebra, not new research. For any finitely supported real
row psi, let rstar=ell-psi T. Then, since T h_1=V_1,

    N=psi V_1+rstar h_1,
    |N-psi V_1| <= ||rstar||_1 ||T^-1||_(infinity->infinity)
                                      ||V_1||_infinity.       (1)

The norm is exactly the l1 sum of the finite residual coefficients, viewed
as a functional on real ell-infinity. No Hilbert adjoint or ell2 norm is
substituted. This is the usual primal/dual residual identity with primal
trial x0=0; its primal residual is the ENTIRE V_1, not its first32 entries.

The new input is the following actual psi and its computed signed center
and complete residual. Identity(1) alone would provide no result.

## The exact symbolic finite trial

Let F={0,...,31}, H={0,...,11}. Define a 32x32 auxiliary triangular-block
matrix Q by

    Q_nc=T_nc               if n<12,
    Q_nc=T_nc               if n>=12 and c>=n,
    Q_nc=0                  if n>=12 and c<n,
                              n,c in F.

Let Delta=T_FF-Q. Thus Delta contains exactly the lower-band entries of
rows12,...,31. Q is used only to DEFINE a finite test row, never as the
physical inverse. Both the omitted Delta and all columns outside F reappear
in the final full residual.

For a row b supported on F, the exact row S(b)=b Q^-1 is defined without a
32-dimensional solve:

1. Solve the twelve exact equations
   sum_(n=0)^11 psi_n T_nc=b_c for c=0,...,11.
2. For c=12,...,31 in ascending order put

       psi_c=[b_c-sum_(n=0)^(c-1) psi_n T_nc]/T_cc.    (2)

The twelve-by-twelve matrix is T_HH transposed for a column-form solve.
Every T_nc used in(2) is the actual complete-operator entry. All its
intermediate M ei M indices are retained.

The interval calculation below establishes nonzero Gaussian pivots over I.
Every division by the actual diagonal T_cc in(2) is also checked for a
nonzero denominator range by the arithmetic's division guard. Consequently
Q(u) is invertible on I, and S is an exact well-defined real analytic
symbolic function there. Its entries need not be rational numbers: they
are rational expressions in u and the fixed seed constants. Those constants
are enclosed by exact rational intervals, as explicitly authorized.

Define exactly three rows, hence exactly TWO feedback-correction passes:

    psi^(0)=S(ell_F),
    b^(0)=-psi^(0) Delta,       psi^(1)=S(b^(0)),
    b^(1)=-psi^(1) Delta,       psi^(2)=S(b^(1)),
    psi=psi^(0)+psi^(1)+psi^(2), extended by0 outside F.  (3)

This is the fixed trial used in frozen recurrence_trial_002.js. Support,
number of passes and Taylor degree are frozen; no parameter subdivision,
cutoff sweep or repeated cutoff expansion was performed. The support32
boundary is the existing analytic tail boundary. The only dense symbolic
systems in(3) are the same twelve equations with three right-hand sides;
the remaining20 coordinates are the triangular recurrence(2).

## Full signed residual, including return from the tail

Inside F, T_FF=Q+Delta and the equations in(3) telescope exactly:

    ell_F-psi T_FF = -psi^(2) Delta.                 (4)

Outside F, ell_c=0 for c>=32, because its true low rows are supported
through8. Hence

    rstar_c = -sum_(n=0)^31 psi_n T_nc, 32<=c<=40,   (5)
    rstar_c = 0,                         c>=41.     (6)

Equations(4)--(6), with their signs, are the residual evaluated by the code.
The complete residual has support within0,...,40. Formula(4) has support
within9,...,30, but all32 inner coordinates are serialized. All nine outer
coordinates32,...,40 are serialized and summed in the l1 norm. In particular
the near-zero high rows have not been declared zero because they are small.

There is no missing infinite dual tail: a finite row times a banded
operator is exactly finitely supported, by the proved complete bandwidth.
There IS an infinite primal source/solution tail. It is paid for in(1),
not replaced by Q or a finite section. All infinite high-to-low feedback
remains in T^-1 in that error bound.

## Exact radial/source evaluation and its phase

The input enclosure of a,b,alpha,beta,gamma is copied byte for byte from
the frozen C095_CERT.json. Its definitions and directed certificate source
are supplied as dependencies. The evaluation uses

    S_l(r)=sum_(j=0)^l (l+j)!/[j!(l-j)!] (i/(2r))^j,
    H_l(r)=(-i)^(l+1) exp(ir) S_l(r)/r,
    E_l=(a/b) S_l(b)/S_l(a).

The last equality uses the EXACT b-a=2*pi. No finite radial expansion of
the physical field is asserted: these are exact finite formulas for each
of the finitely many tested coefficients.

The true source phase is checked by the Wronskian:

    ei_l=-phi_l(b)/|H_l(a)|^2,
    j_l(b)-E_l j_l(a)=i phi_l(b)/H_l(a),
    exp(ia) f_l=(2l+1)(-1)^l ei_l conjugate(S_l(a))/a.

Thus the code multiplies the last expression by cos(a)-i sin(a), retaining
the original f. It then uses g_1=-i f, whose real/imaginary parts are
(Im f,-Re f), in the stated formula for r_1. It does not rotate the
physical incidence to a different plane or introduce a second incidence.

The exact resonances set ei_0=ei_3=0, E_0=a/b and
E_3=(a/b)^4(15-6b^2)/(15-6a^2). Hence f_0=f_3=0 exactly.
All other degrees needed through40 use the finite S_l formula.
The sine/cosine polynomials use terms of degree<80; since0<a<1, the
alternating omitted tails are bounded by1/80! in each component. Both
remainders are included with both signs. All divisions test denominator
intervals for exclusion of0.

## Complete source norm and the infinite inverse

The C095 tail proof supplies, in its original normalized rows n>=32,

    |Voriginal_1,n| <= G_n=20000*70^n/(2n-1)!!.

Since G_(n+1)/G_n=70/(2n+1), the maximum on n>=32 is G_35.
C105_B_SEED section5 proves the actual fixed-denominator rescaling

    |D_n(u)/Dstar_n-1| < .055*10^-18.

Here D_n(u) denotes the old tail diagonal, NOT a change to current T.
Therefore the complete tail of the current V_1 obeys

    sup_(n>=32)|V_1,n| <= G_35(1+55*10^-21).        (7)

The actual finite source bounds for n=0,...,31 were all computed from the
same phase/radial formula. Their maximum is less than

    129471421383588768 < 130000000000000000 < G_35.

Its maximizing upper bound occurs at n=31 in this calculation. This is an
UPPER bound, not a claim that the true source attains that value. Thus

    ||V_1||_infinity <= G_35(1+55*10^-21),
    22456333896693347004 < G_35 < 22456333896693347005. (8)

No forcing mode is omitted. Keeping this crude large bound is intentional;
the useful improvement is in the actual signed trial and its dual residual.

For completeness the imported inverse bound is not an endpoint verdict.
C095 proves the whole preconditioned operator contraction, including the
first32 rows through column40 and the analytic full tail. C105's fixed-Dstar
comparison gives ||I-P T||<.289 and ||P||<5.623. Hence

    ||T^-1|| <= 5.623/(1-.289) < 8.                 (9)

The same proof shows P is invertible, so the Neumann series gives a genuine
two-sided complete inverse, not just a right inverse or finite solution.
The rational source/finite certificate and all-degree tail proofs are
attached; they are reused at their stated seed scope, not rerun here.

## Interval and Taylor-model arithmetic

All mathematical interval endpoints are BigInt integers divided by10^110.
Addition/subtraction are exact on that grid; multiplication and division
round each lower bound down and upper bound up. The floor routine corrects
negative integer division, and the ceiling routine is minus the floor of
the negated numerator. Division is rejected whenever its denominator
interval contains0. Integer factorials, Legendre coefficients and decimal
input parsing are exact rational constructions. Binary floating-point
physics is absent; JavaScript numbers serve only small integer loop indices.

For uniform parameter control write x=200(u-17/200), so |x|<=1. The code
uses degree8 Taylor models

    F(x) in sum_(j=0)^8 c_j x^j + [-rho,rho],       (10)

where all c_j and rho are outward rational enclosures. This is a
representation with an explicit enclosure remainder, not a physical
finite-mode restriction and not sampling at parameter points.

Addition/subtraction act on all coefficients and remainders. In a product,
all coefficients through degree16 are formed. Terms above8 enter the
remainder by their absolute bounds; the two polynomial-remainder products
and the remainder-remainder product are also included. Polynomial ranges
use [-1,1] for odd powers and [0,1] for positive even powers.

For division F/G, form a degree8 polynomial q by coefficient division
about x=0. The implementation then recomputes the COMPLETE model residual
F-Gq and bounds

    (F/G)-q = (F-Gq)/G                             (11)

using a nonzero interval enclosure of the FULL range G([-1,1]), including
its remainder. Its absolute interval bound is the quotient's new remainder.
This residual check pays for all truncated terms and all rounding; it does
not infer a remainder merely from small Taylor coefficients. Coefficient
correlations may be lost, which enlarges enclosures but cannot shrink them.

Gaussian elimination applies these operations to actual parameter
functions. Row swaps are fixed choices by interval center-magnitude bounds;
no mathematical conclusion relies on maximality of a pivot. Zeroed entries
and unit pivots are the exact elementary-operation identities. Every
division checks a nonzero full pivot range. Thus successful elimination
encloses the exact parameter-dependent twelve-dimensional solution.

The twelve pivot ranges, safely widened to the following rational
intervals, exclude0 throughout I:

| step | full pivot range contained in |
|---|---|
|0|(.99,1.01)|
|1|(1.84,1.96)|
|2|(-.91,-.69)|
|3|(.9999,1.0001)|
|4|(2.17,2.33)|
|5|(-3.26,-2.77)|
|6|(.16,.26)|
|7|(.68,.72)|
|8|(.89,.91)|
|9|(.97,.98)|
|10|(.995,.997)|
|11|(.999,1.001)|

The raw tighter ranges are in RECURRENCE_TRIAL_002.json. Each triangular
division(2), each initial fixed denominator, each complex S_l denominator
and each Taylor quotient also passed the SAME explicit nonzero-denominator
guard; otherwise no successful whole-I output could have been returned.
Those intermediate triangular diagonal ranges were not separately
serialized. This record does not invent such a log: they are reproducible
from the frozen source and input, and the mathematical operation is checked
at every actual call.

## Returned finite calculation and quantitative conclusion

For the EXACT symbolic trial(3), the whole-I arithmetic returned

    108.737198 < psi V_1 < 145.781137,
    ||ell-psi T||_1 < 1.630328*10^-22,
    8 ||ell-psi T||_1 ||V_1||_infinity < .029289.     (12)

The exact JSON l1 bound is approximately1.630327133671922...*10^-22;
the approximation is for readability only. Its literal decimal rational
and every one of its41 summands are saved. The signed center polynomial
has, with safe decimal widenings, coefficients

    c0 in (124.914150,124.914151),
    c1 in (15.328938,15.328939),
    c2 in (4.477885,4.477886),
    c3 in (.803945,.803947),
    c4 in (.201960,.201962),
    c5 in (.041738,.041739),
    c6 in (.009712,.009714),
    c7 in (.002103,.002105),
    c8 in (.000475,.000477),
    remainder magnitude < .000226.

The proof uses the tighter saved values, not these readable widenings, to
obtain(12). A plainly safe final statement from(1),(8),(9),(12) is

    N(u)>108 for every u in I.                     (13)

The exact returned complete enclosure is

    108.707909 < N(u) < 145.810426.

At u=17/200 the corresponding full enclosure is
(124.900472,124.927829). This single-parameter evaluation is a diagnostic
of the same trial, not a root location or a parameter scan.

AUTHOR_SELF_CHECK_003.json records75 passed author checks, including a
direct multiplication ell-psi T of ALL columns0,...,40 at the midpoint,
overlap with every signed recurrence residual, the l1 sum, nonzero stored
pivots and the finite-source maximum. It is an author check, not independent
review or proof-service acceptance. It neither adds a trial nor enlarges
the physical scope.

## Carrying theorem proposed for independent review

For the exact complete real seed operator and fixed-plane phase columns
defined above, N(u)>108 on [2/25,9/100]. Consequently C(u) is never the zero
matrix on that interval, and every zero of det C there has rank exactly1.
The existing opposite endpoint determinant signs and seed analyticity
therefore furnish at least one finite odd-order sign-changing seed root
whose complete core has rank1.

Proof: equations(1)--(12) prove(13). If C=0 then N=0, a contradiction.
A singular nonzero real2x2 matrix has rank1. Existence and finite odd order
use precisely the original complete endpoint enclosures and the explicit
seed-analyticity proof in C105_B_SEED sections5--6, supplied in full, not a
claim of simple roots or the determinant of Q. This finishes the proposed
seed theorem.

An optional quantitative corollary uses the already supplied C110 raw-source
bound |R22|+|R12|<.201718. It gives

    ||C_column1||_infinity > 108/.201718 >500.

At any compatible unit phase vector e=(cos chi,sin chi), rank1 implies
||C J e||_2=||C||_F>=||C_column1||_infinity>500. This is a quantitative
nonzero SEED phase column. It supplies no lower bound for the remaining
u direction, which is the transverse issue. This corollary is not needed
for(13), and its extra C110 dependency is explicitly bound separately.

## First open arrow, limits, and reproduction

The first open mathematical arrow after this seed result is: prove either
simple-root transversality of the actual determinant or a nonzero actual
projected nonlinear coefficient sufficient to control the remaining
u direction. No such derivative or nonlinear coefficient is computed here.

This result is a potential M1 increment. It is not M2/M3, a new protected
positive-t region, a bound for the complete nonlinear transverse residual,
an original-p near-root, or a CB/SC terminal theorem. No claim of global
novelty is made. The correction uses no center freedom, no Q incidence,
no change of source/area/poles, and does not widen the applicability of any
old SECTION theorem.

The failed support12 test remains in direct_trial_001.js and
DIRECT_TRIAL_001.json: at m it has center115.872679... but error allowance
exceeding7.64047*10^10. This is failure of that particular estimate, not a
negative value of N or a physical obstruction. It motivated the fixed
recurrence trial, whose complete residual above closes this signed seed
bound while leaving the stated nonlinear arrow open.

All initial bytes are preserved in frozen_trial_002/ and bound in
INITIAL_TRIAL_BINDING_004.json. Complete carrying old inputs are copied into
frozen_dependencies/ and bound in DEPENDENCY_BINDING_004.json. The safe
replay procedure is REPRODUCIBILITY.md; it creates a fresh directory under
this author's directory and does not overwrite frozen output or old inputs.
No Goal, Git, account, configuration, service or memory operation is part
of reproduction. The old 201-dimensional certificate source is supplied
for definitions/provenance only and is NOT run by the new trial.
