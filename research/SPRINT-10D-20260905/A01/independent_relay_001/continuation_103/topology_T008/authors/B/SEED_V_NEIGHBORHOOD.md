# Fresh bounded-v calculation at the actual seed

AUTHOR_RESEARCH; OLD_LOCAL_COROLLARY scope. This is a new written estimate
from the complete old seed matrix, not a replay or extension of its fixed-v
certificate by assertion. It does not give a positive-t fixed-v obstruction,
an attained fold, or a larger nonlinear tube. All seed states below have t=0.

## Statement and dependencies

Use the exact radii a,b of T008, u in [2/25,9/100], v0=1/10,
P3 multiplication M, and the COMPLETE outgoing propagation diagonal E.
Write er=Re E, ei=Im E and retain every intermediate index. Set

    R=alpha er M-beta M er,       S=beta M ei M,
    A(u,v)=alpha ei+v R+u(alpha ei M+beta M ei)+(u²+v²)S.

Keep the old denominators D_n(u,v0): for n<32 these are
A_(n+3,n)(0,v0); for n>=32 they are A_(n+3,n)(u,v0).
These fixed denominators are used ONLY to compare the nearby-v seed
operators. They do not silently change the physical field or the radii.

Let rho=10^-18, qcert=288140/10^6, Pcert=5623/1000, and define the
finite exact, computable numbers

    K1=max(130, max_(0<=n<32) sum_(c=0)^40 |R_(n+3,c)|/|D_n(0,v0)|),
    K2=max(600 rho, max_(0<=n<32) sum_(c=0)^40 |S_(n+3,c)|/|D_n(0,v0)|),
    L=K1+K2/4,
    delta_v=min(1/20, (1-qcert)/(4 Pcert L)),
    M0=Pcert/(1-qcert).

All quantities in the finite maxima are explicit Bessel/Legendre values
at the exact seed, with nonzero denominators justified by the original
certificate. This is an exact formula for a positive radius, not a claimed
decimal evaluation. The original directed source and JSON were read in
full and are hash-bound; they were not executed again. No new sign or
derivative enclosure is attributed to that certificate.

For every |v-v0|<=delta_v the complete fixed-denominator high operator
B(u,v) is invertible on l-infinity and

    ||B(u,v)^-1|| <= (4/3) M0.

Its actual seed counterpart is also an isomorphism on each fixed weighted
space sum exp(2 sigma n)(n+1)^(-1/2)|h_n|²<infinity, uniformly on compact
positive sigma intervals, by the tail proof below. This is a seed result.

## Complete tail proof of the radius

The fixed-denominator difference is EXACTLY

    B(u,v)-B(u,v0)
      = (v-v0) [ R+(v+v0)S ]_(n+3,c)/D_n(u,v0).

For n>=32 the old denominator bound is

    |D_n| >= v0 beta er_n (5/16)(1-1.001 rho).

The R row has only c=n,n+2,n+4,n+6. Each multiplication coefficient is
at most one, er_c<=er_n, er_(n+3)<=.105³ er_n, and |alpha|/beta<21/800.
Thus its absolute normalized row sum is at most

    [4+4(21/800)(.105)^3]/[(1/10)(5/16)(1-1.001 rho)] <130.

For S, the intermediate index j in row n+3 is one of
n,n+2,n+4,n+6. There are at most sixteen products, and
|ei_j|<=rho er_j<=rho er_n. Hence the normalized absolute row sum is

    <=16 rho/[(1/10)(5/16)(1-1.001 rho)] <600 rho.

Backward columns n-3,n-1 are included in these sixteen products.
The first 32 rows have no column beyond 40. These are all rows and all
columns; no finite model is substituted. Consequently, since delta_v<=1/20,

    ||B(u,v)-B(u,v0)|| <= |v-v0| L,
    ||B(u,v0)^-1 [B(u,v)-B(u,v0)]|| <=1/4.

The old complete Neumann certificate gives ||B(u,v0)^-1||<=M0.
A second Neumann series proves the displayed inverse and its norm.
The proof keeps u fixed during the v difference and is uniform in its
whole certified interval. It does not treat v as an extra right-hand side.

For the weighted completion, use the actual diagonal D_n(u,v) in the late
tail. On v in [1/20,3/20], the imaginary perturbation of the real diagonal
is at most rho(|u|/v)(1+(|alpha|/beta).105³)<2 rho. The real diagonal
does not vanish. The complete one-M off-diagonal bound is unchanged
apart from this negligible denominator factor. The two-M bound is
multiplied by (u²+v²)/v, which is at most .312<1 on this rectangle.
The remaining imaginary terms still tend superfactorially to zero.
In particular a coarse full tail row bound <.05 holds. After conjugating
by exp(sigma n)(n+1)^(-1/4), the forward polynomial ratios tend to one,
and backward coefficients still decay superfactorially despite exp(3 sigma).
Choose a late enough tail so its row sum is <.1 and its column sum <1.2;
finite bandwidth gives the latter. Schur's bound is <sqrt(.12)<1/2.
The diagonal change from D_n(u,v0) to D_n(u,v) is a bounded invertible
multiplier. A weighted tail solution with the actual finite head exists;
unweighted tail uniqueness identifies it with the complete l-infinity
solution already constructed. This is the entire C095 completion argument
with its newly checked v bounds, rather than a direct inference from an
l-infinity inverse to an l2 inverse.

## Full source and Q derivatives on this interval

Use J_l=j_l(r)P_l(mu), D=partial_3-i and

    H=e^(i(chi-z))[-iH0(a)J0(y+ze3)-i(u+iv)H3(a)J3(y+ze3)],
    K=H_u,  H_v=iK, H_chi=iH, H_z=DH.

The exact density is

    a_H(omega)=e^(iz(omega3-1))e^(i chi)
                 [-iH0(a)+(u+iv)H3(a)P3(omega3)]/(4 pi).

For real z its L2 norm squared is
(|H0(a)|²+|u+iv|²|H3(a)|²/7)/(4 pi), uniformly bounded here.
Each z derivative multiplies the density by i(omega3-1), of modulus at
most two. Each chi derivative multiplies it by i; u and v derivatives
are the exact degree-three densities. Thus on a complex spatial ball
of radius M every fixed mixed source derivative is bounded by
sqrt(4 pi) exp(M) times the corresponding density norm. The complete
regular-coefficient estimate of C095 an:local-input-bounds converts this
on a sufficiently larger ball into an X_L bound. These bounds retain
all translated modes and are uniform over all real z.

For Q_j,z write

    Q_j,z=C_j(y,chi,z)(u/v+i),
    C_j=e^(i(chi-z)) gamma J_j(y+ze3)/(alpha Delta_j),
    Delta_j=j_j(b)-E_j j_j(a) !=0.

Then Q_u=C_j/v, Q_v=-u C_j/v², Q_uu=0,
Q_uv=-C_j/v², Q_vv=2u C_j/v³, Q_chi=iQ and Q_z=DQ.
All mixed derivatives follow by these identities; v>=1/20 supplies
fresh bounds on each displayed denominator. Q_v is NOT i Q_u.
Along the zero-control curve c1=c2=0 identically these controls are absent.
If an augmented iterative construction is used, its c derivatives and
every derivative of Q must remain before restriction to c=0.

## Actual rank test and limitation

At every actual t=0 seed, M H=M K=M(iK)=M(iH)=0, so the u,v,chi
columns vanish even on this newly bounded seed neighborhood. The extra
v coordinate cannot create full core rank at an attained compatible seed.
One may compute the derivatives of the DESINGULARIZED plane-load map
C(u,v)e(chi), but this is a different test and no transverse derivative
bound at one of its zeros has been established here.

First unsupported use: transport these seed estimates to an attained
positive-t fixed-v obstructed zero-control state and show that its actual
v column supplies a useful nonlinear crossing with a surviving tail budget.
No such state was supplied or constructed. Therefore no optional-v route
is promoted and no new nonlinear v tube or t interval is claimed.
