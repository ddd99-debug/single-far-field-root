# Sharp curvature-action upper control of the complete actual current

Author candidate by max3, 2026-10-21 UTC. **UNVERIFIED.**
No native verification turn is allocated and no fact_submit was made.
The new result is one actual-source theorem, including its complete
compact-subcritical tightness consumer. Intermediate identities below
are internal proof steps, not separately promoted facts.

Native predecessors: **0cd40f0fda527b7d**, **51d952a7eaff5c6e**,
**459d8bd60c5aab79**. The last two are also predecessors of the first.
No W12/W13 author claim is used as a fact.

## Statement

Let B_1,...,B_J be a finite nonempty list of bounded strictly convex
open subsets of the plane with complete real-analytic embedded Jordan
boundaries and everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and Z_0>=0. Let C be the family

    B=s R B_j+v,  1<=j<=J,  s_0<=s<=s_1,
    R in SO(2),  |v|<=Z_0.

For B in C, K>0 and alpha in S^1, let U be the actual sound-soft total
field for the coefficient-one incident wave exp(iK alpha.x): it solves
(Delta+K^2)U=0 on the complete exterior, has zero trace on the complete
boundary, and U-exp(iK alpha.x) satisfies the outgoing two-dimensional
Sommerfeld condition. Let nu be the material-to-exterior normal,
kappa>0 the boundary curvature, ds positive arclength, and
w=K^(-1)partial_nu U. Put N=K^(1/3).

Let Ai be the real Airy function and let a_1>0 be the smallest positive
number with Ai(-a_1)=0. Define

    beta=(sqrt(3)/2)a_1,   lambda=beta/2^(1/3).

The illuminated arc is I={alpha.nu<=0}. At a shadow point x, let
S_1(x),S_2(x) be the integrals of kappa^(2/3)ds along the two shadow
paths from the two tangencies to x. Define

    Gamma(x)=lambda min(S_1(x),S_2(x)) on shadow,
    Gamma(x)=0 on I.

Then, for every fixed eta in (0,1), there are C_eta,K_eta>0,
depending only on eta and the fixed family, such that

    integral_(boundary B) exp(2(1-eta)N Gamma)|w|^2 ds
                       <=C_eta K^(7/3), K>=K_eta,             (A)

uniformly in B and alpha. Thus the requested polynomial exponent can
be chosen to be 7/3 for every eta.

Here is the precise actual-source consumer. Fix k>0, d in S^1, and
let e be its counterclockwise quarter-turn. Define

    n(theta)=-cos(theta)d+sin(theta)e,
    T(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, 0<delta<min(1/192,3epsilon/32),
    H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' T, rho_j=H_j+H_j'', j=+,-.

Let B_j be the bounded interiors of these support curves and put
r_+=1+epsilon, r_-=1. Choose once any sequence supplied by
fact_id 459d8bd60c5aab79. Write its parameters as K=K_m,
L=K/k, E_K=log(2+K)/K, s_K,phi_K,psi_K, and set

    Y_+(theta)=s_K R_(phi_K)X_+(theta+phi_K),
    Y_-(theta)=R_(psi_K)X_-(theta+psi_K),
    A_+=L s_K R_(phi_K)B_+, A_-=L R_(psi_K)B_-.

Thus the complete physical walls are L Y_j(S^1). The accepted sequence has
|s_K-1|+|phi_K|+|psi_K|<=C_*E_K, strict nesting, and its exact
zero-weight pressure balance. Let U_j be the independently solved
actual field for A_j and the same unit plane exp(ikd.x); put

    w_j(theta)=partial_(nu_j)U_j(LY_j(theta))/k,
    ds_Y=rho_(K,j)(theta)dtheta,
    ell_j=intrinsic arclength distance on Y_j to {d.n<=0}.

For every compact interval I_0=[t_0,T_0] with
0<t_0<T_0<lambda r_+^(-2/3), and every finite Z>=0, put

    a_(tN,z)=sqrt(1-z^2/(tN)^2)d+(z/(tN))e.

For all sufficiently large K this is defined for t in I_0, |z|<=Z.
The complete actual currents satisfy, for each j,

    lim_(R->infinity) limsup_(m->infinity)
       sup_(t in I_0, |z|<=Z)
       N^4 integral_(shadow,ell_j>R/N)
          exp(2tN a_(tN,z).Y_j)|a_(tN,z).n| |w_j|^2 ds_Y
       =0.                                                   (B)

The sequence is fixed before eta, I_0, Z, R or logarithmic cutoffs
are chosen. Both propagation paths and all actual incident/scattered
phases are retained. Conclusion (B) is precisely the full actual-shadow
tightness interface of W12. This theorem does not assert its exact
canonical profile, its scalar sign, a shadow lower bound, a cap
eigenvalue estimate, any supercritical comparison, an all-angle result,
or the original uniqueness theorem.

## 1. Exact operator and the real constraint

Work on one boundary, parametrized by periodic arclength s. Orient the
tangent so that nu'=kappa X'. All fixed finite geometric derivatives,
the reciprocal of kappa, and the length are bounded uniformly on C.
Let omega=exp(i pi/3), c=sqrt(3)/2, and, on a periodic cylinder
0<t<b, define

    A(s,t)=1+omega kappa(s)t,
    P_K=-omega^(-2)A^(-1)partial_t(A partial_t)
        -A^(-1)partial_s(A^(-1)partial_s)-K^2.             (1)

This is exactly the complex-normal pullback at
X(s)+omega t nu(s). The domain has zero Dirichlet traces at t=0,b
and no cut in s. Norms use the real measure ds dt.
The complex factor A remains in every testing identity.

Fix eta in (0,1). Suppose Phi(s) is real, smooth and periodic and

    |g(s)|<=G N m(s),  g=Phi',  m=kappa^(2/3),
    G=(1-eta)lambda,   |g'|<=C_0 N^2.                    (2)

The constant C_0 is fixed independently of K. Set
Q=e^Phi P_K e^(-Phi) and f=Qu. For any real smooth multiplier psi,
integration by parts gives the exact identity

    integral A f psi conjugate(u)
      = integral omega^(-2)A[psi |u_t|^2+psi_t u_t conjugate(u)]
        +A^(-1){psi[|u_s|^2-g^2|u|^2+2i g j_s]
                     +psi_s(u_s-gu)conjugate(u)}
        -K^2 A psi |u|^2,                                (3)
    j_s=Im(u_s conjugate(u)).

For example, the tangential product before expansion is
(u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)].
This checks every cutoff/product sign in (3). The two Dirichlet traces
remove the normal boundary terms. The identity holds first for smooth
u and then for H^2 functions by approximation. No Phi'' is discarded:
its cancellation is part of integration by parts.

For abbreviation within the proof only, write

    H=integral m|u|^2,        D=integral m|u_s|^2,
    Tn=integral |u_t|^2,     V=integral kappa t|u|^2,
    S=integral kappa t|u_s|^2,
    F=||f||_2,              Rf=F sqrt(H).

Here H is uniformly equivalent to ||u||_2^2. The symbols Tn and T_0
have different roles. All generic constants below depend only on the
fixed geometric bounds, unless other dependence is indicated.
Choose b<=b_0 sufficiently small that kappa b<1/2. Directly,

    Re A>=1,  1-Cb<=Re(A^(-1))<=1,
    |Im(A^(-1))|<=C t,
    Re(omega^(-2)A)=(-1+kappa t)/2<0.                    (4)

### 1.1 Weighted tangential current from the real equation

Take psi=m in the real part of (3). Moving the normal derivative and
mass terms to the right and bounding the remaining products gives

    (1-Cb)D <=(1+Cb)K^2 H+C Tn+C N^2 H
                    +C(1+bN)sqrt(DH)+C Rf.             (5)

In detail, psi_t=0; the real normal term has absolute value at most
C Tn; g^2 costs C N^2 H; the imaginary part of A^(-1) in the
2i g j_s term costs C bN sqrt(DH); and the psi_s=m' term costs
C sqrt(DH)+C N H. These are all terms in (3).

Given a small fixed r>0, Young's inequality applied to the fourth
term in (5), with coefficient rD, yields

    D <=[1+C(b+r)]K^2 H+C_r Tn+C_r N^2 H+C_r Rf         (6)

for b,r small; the leading constant C is independent of b,r.
Taking square roots term by term, multiplying by N sqrt(H), and
using Young's inequality on N sqrt(Tn H) and N sqrt(Rf H), shows:
for every fixed q>0,

    2G N sqrt(DH)
       <=2G[1+C(b+r)]K^(4/3)H
              +q Tn+C_(r,q)(N^2 H+Rf).                 (7)

The leading term in (7) is exactly 2G K^(4/3)H up to arbitrarily
small fixed losses. The normal-energy error is absorbable with
coefficient q; its companion is N^2 H, below the Airy scale N^4 H.

### 1.2 The second curvature potential from the real equation

Take psi=kappa t in (3). Its derivatives are psi_t=kappa and
psi_s=kappa' t. The normal-square term has nonpositive real part by
(4), and the negative g^2 term also has nonpositive real part.
Move these to the other side and discard the resulting nonnegative
terms. Since Re(A^(-1))<=1 and Re A>=1, the remaining terms give

    S >= K^2 V-C sqrt(Tn H)
           -C(1+bN)sqrt(SV)-C N V-C b Rf.               (8)

Specifically, psi_t supplies C sqrt(Tn H), psi_s supplies
C sqrt(SV)+C N V, and the weighted drift with Im(A^(-1))
supplies C bN sqrt(SV). There is no normal derivative of Phi.

For arbitrary fixed small r,q>0, use
C sqrt(Tn H)<=q Tn+C_q H and
C(1+bN)sqrt(SV)<=r S+C_r(1+bN)^2 V.
As (1+bN)^2+N=o(K^2), increasing K after fixing r,q,b gives

    S >=(1-2r)K^2 V-q Tn-C_(r,q)(H+Rf).                (9)

This is the real characteristic constraint required by the sharp
estimate. It is an inequality for every u with its actual forcing f,
not a supposition that u has tangential frequency K.

### 1.3 Imaginary equation and the exact Airy constant

Taking psi=1 in (3) gives

    -Im integral A f conjugate(u)
      =c integral [(1+kappa t)|u_t|^2
          +(kappa t/|A|^2)(|u_s|^2-g^2|u|^2)
          +K^2 kappa t|u|^2]
          -2 integral Re(A^(-1))g j_s.                 (10)

The last term is bounded above in modulus by 2G N sqrt(DH), using
(2) and Re(A^(-1))<=1. The negative g^2 term has modulus at most
C N^2 V. For any small fixed r, K sufficiently large therefore gives

    c[Tn+(1-Cb)S+(1-r)K^2 V]
                   <=2G N sqrt(DH)+C Rf.               (11)

Insert (9) into (11), then (7), and choose the small Young coefficients
before K. The result has the following precise useful consequence:
for any prescribed small theta>0, one can choose b,r,q>0 and then K_0
so that

    c(1-theta)[Tn+2K^2 V]
       <=2G(1+theta)K^(4/3)H+C_theta(N^2 H+Rf),
       K>=K_0.                                         (12)

To check the quantifiers, the coefficient of Tn lost on substituting
(9) is at most c q, and the coefficient lost through (7) is q.
The relative coefficient of 2K^2V lost in (11),(9) is O(b+r).
The leading relative drift loss in (7) is O(b+r). Choose these
quantities below theta, then increase K to justify (9),(11).
The constants in the lower-power terms may grow as theta decreases;
they are fixed before K tends to infinity.

For completeness the exact Dirichlet Airy form inequality needed here
is, for a>0 and v in H^1_0(0,b),

    integral_0^b (|v'|^2+a t|v|^2)
                  >=a_1 a^(2/3) integral_0^b |v|^2.    (13)

Indeed e(t)=Ai(a^(1/3)t-a_1) is positive for t>0, solves
-e''+at e=a_1 a^(2/3)e, and vanishes at zero.
For v compactly supported in (0,b), integration of the square gives

    integral (|v'|^2+(at-a_1 a^(2/3))|v|^2)
                       =integral e^2 |(v/e)'|^2>=0.

Density proves (13); the argument also works for complex v.
The needed Airy ODE, real zeros and positive large-positive-axis
asymptotic are DLMF 9.2.1, 9.9(i), 9.7.5. In particular positivity
to the right of the largest real zero is justified, not a spectral
assertion about a nonself-adjoint operator.

Apply (13) at each s with a=2kappa(s)K^2. It gives

    Tn+2K^2 V>=a_1 2^(2/3)K^(4/3)H,
    c a_1 2^(2/3)=2lambda.                              (14)

Take theta<=eta/8 in (12), recall G=(1-eta)lambda, and use (14).
The difference of the leading coefficients is at least

    2lambda[(1-theta)-(1-eta)(1+theta)]
                       >=(3/2)lambda eta.

The term C_theta N^2H is absorbed for large K because N^2=o(K^(4/3)).
Consequently

    ||u||_2<=C_eta K^(-4/3)||Qu||_2.                    (15)

This proves the sharp a priori bound on the full Dirichlet domain.
In particular elliptic tangential frequencies, both glancing signs
and high normal frequencies have all been included. No projection,
semiclassical remainder or elliptic complement has been left unpaid.

The accompanying derivative estimates follow without losing powers.
Equations (5) and (11), with fixed coarse Young coefficients, imply

    D<=C K^2 H+C Tn+C Rf,
    Tn<=C N sqrt(DH)+C Rf
       <=(1/2)Tn+C K^(4/3)H+C Rf.

Together with (15) they give

    ||u_t||_2<=C_eta K^(-2/3)F,
    ||u_s||_2<=C_eta K^(-1/3)F.                         (16)

The exact conjugation is

    Q=P_K+2A^(-2)g partial_s
              +A^(-1)partial_s(A^(-1)g)-A^(-2)g^2.     (17)

The additional coefficients in (17) are O(N), O(N^2), respectively.
The uniform Dirichlet H^2 estimate for the differential part of (1),
proved in native0cd section 1 by rotation and difference quotients,
is

    ||u||_(H^2)<=C(||P_Ku||_2+(1+K^2)||u||_2).

Using (15)--(17) in this estimate yields

    ||u||_(H^2)<=C_eta K^(2/3)||Qu||_2.                 (18)

There is no existence gap: for each fixed K, smooth multiplication by
exp(Phi) is a bounded isomorphism of the finite cylinder's Dirichlet
domain, and the unweighted P_K inverse exists by native0cd section 1.
Its conjugate is Q^(-1). Alternatively only the a priori estimate is
needed for the actual field constructed next. The norm estimates
(15)--(18), rather than the possibly exponential multiplication norm,
give the uniform bounds.

## 2. The two-path weight, including all three corners

Introduce action arclength x by dx/ds=kappa^(2/3)=m. Its period
L_a=integral m ds is bounded above and away from zero uniformly.
In this coordinate, let d_I(x) be distance on the action circle to
the illuminated arc. It is zero there and the minimum of the two
positive distances on shadow; Gamma=lambda d_I.

Convolve d_I on this circle with a fixed nonnegative unit-mass smooth
mollifier at scale N^(-1), obtaining d_(I,N). Lipschitz continuity
gives

    |d_(I,N)-d_I|<=C/N, |partial_x d_(I,N)|<=1,
    |partial_x^2 d_(I,N)|<=C N.                         (19)

Set Phi=(1-eta)lambda N d_(I,N)(x(s)). The chain rule gives exactly

    |Phi-(1-eta)N Gamma|<=C,
    |Phi'|<=(1-eta)lambda N kappa^(2/3),
    |Phi''|<=C_eta N^2.                                (20)

Thus (2) holds with the original eta, without spending additional
margin. This handles both glancing endpoints and the unique point
where the two action integrals agree. The smoothing may give a
nonzero value on a width-O(N^-1) illuminated strip; (20) bounds its
exponential by a constant there. No side of the switch is omitted.
Also Gamma<=C ell, where ell is ordinary arclength distance to I.

## 3. The unchanged actual outgoing source and residual

The accepted actual-source construction in native0cd section 3 is
used at the width b=b_eta chosen above. Its hypotheses are exactly
the present finite analytic positive-curvature similarity class.
Here are the objects and all changed-weight estimates, so that the
transfer is explicit.

Let q=partial_nu U. By fact_id 51d952a7eaff5c6e,
||q||_(L^2)<=C K. With G_K=(i/4)H_0^(1)(K|x-y|), the actual
scattered field is the complete outgoing single layer

    s_out(x)=-integral_(boundary B) G_K(x,y)q(y) ds_y.   (21)

Continue (21) to X(s)+omega t nu(s), calling it s_c. The square root
is the exterior branch with positive imaginary part. The supporting
plane inequality v.nu>=0, v=X(s)-y, gives

    Im[(v+omega t nu).(v+omega t nu)]
                         =sqrt(3)(t v.nu+t^2/2)>0.

Consequently, on each fixed positive-depth interval, the full layer
and its required derivatives are polynomial in K times exp(-cK).
The sectorial H^2 domain membership and the actual exterior traces
are those proved inside native0cd: for
p_c=exp(iK alpha.(X+omega t nu)),

    (p_c+s_c)|_(t=0)=0,
    partial_t(p_c+s_c)|_(t=0)=omega q,
    |p_c|=exp[-cKt(alpha.nu)].                          (22)

These are traces of this actual q and this exact coefficient-one
plane. No arbitrary boundary datum, Green source at infinity, or
formal creeping mode is substituted.

Take normal cutoffs zeta,eta_1 equal to one near zero and zero near b,
with derivatives at fixed positive depth. Put
eta_0(t)=eta_base(Kt), supported in t<=2/K and equal to one near zero.
Let chi_N(s) be zero on illumination and shadow ell<=1/N, and one
for shadow ell>=2/N, with its first two derivatives O(N),O(N^2).
Its transition is in the two actual tangency charts. Define

    eta_cut=(1-chi_N)eta_0+chi_N eta_1,
    U_c=zeta s_c+eta_cut p_c,
    f_K=P_K U_c=[P_K,zeta]s_c+[P_K,eta_cut]p_c.          (23)

This U_c lies in the Dirichlet H^2 domain and has normal derivative
omega q at zero. For every scalar cutoff h the exact commutator is

    [P_K,h]v=
      -omega^(-2)[2h_t v_t+(h_tt+A^(-1)A_t h_t)v]
      -2A^(-2)h_s v_s-A^(-1)partial_s(A^(-1)h_s)v.      (24)

For eta_cut, its tangential derivatives are
chi_N'(eta_1-eta_0), chi_N''(eta_1-eta_0); its normal derivatives
are (1-chi_N)eta_0^(a)+chi_N eta_1^(a). There is no mixed second
derivative in (1). Thus the following list exhausts (24).

* The zeta scattered-layer residual has fixed-depth exp(-cK) decay,
  which dominates exp(sup Phi)<=exp(CN), including all polynomial
  derivative factors.
* The eta_0 normal residual is supported at t=O(K^-1), where the
  incident plane and its K-scaled derivatives are bounded.
  On its tangential support ell<=2/N or illumination, exp(Phi)
  is bounded by (20). Its L^2 norm is at most C K^(3/2).
* The chi_N tangential residual has s-support O(N^-1), lies in
  shadow and ell<=2/N, and has pointwise size C(NK+N^2).
  Its weighted L^2 norm is at most C K^(7/6).
* The eta_1 normal residual is at fixed positive depth on shadow
  ell>=1/N. Uniform strict convexity gives alpha.nu>=c_1 ell
  there. Since Gamma<=C ell, its weighted modulus is bounded
  by a polynomial times exp[-(c_2 K-C_2 N)ell], hence is
  exponentially small in K^(2/3).

All constants may depend on the now-fixed b_eta, never on K or
incidence. The full residual satisfies

    ||e^Phi f_K||_2<=C_eta K^(3/2).                     (25)

Apply (18) to e^Phi U_c. Because Phi is independent of t, the
normal trace is e^Phi omega q, without an extra derivative term.
The H^2 trace estimate on the cylinder gives

    ||e^Phi q||_(L^2(boundary B))<=C_eta K^(13/6).

Divide by K, square, and use the first bound in (20). This proves
(A). It proves an upper bound for the complete current including
any cancellation or reinforcement of its two shadow paths.

## 4. Exact external glancing input for the consumer

The following published input is used only for (B), not in (A).
The references are fully identified in the companion metadata.

ER06 is Ecevit--Reitich, MPI-MiS preprint 137/2006, Theorem 2.1,
(2.12)--(2.13); ER09 is the published version, Numer. Math. 114
(2009), 271--354, DOI 10.1007/s00211-009-0249-z, Theorem 2.1,
Corollary 2.1, Remark 2.1 and the actual-current setup (2.5)--(2.7).
DGS07 is Dominguez--Graham--Smyshlyaev, Numer. Math. 106 (2007),
471--510, DOI 10.1007/s00211-007-0071-4, Theorem 5.1, Remark 5.2,
Corollary 5.3 and its proof (5.1)--(5.15).

Their object is the actual unit-plane Dirichlet current, normalized
here as w=exp(iK alpha.X)V. At each tangency and on a fixed chart,
for every prescribed M there are finite P,Q for which

    V=sum_(p=0)^P sum_(q=0)^Q
       K^(-1/3-2p/3-q)b_pq(alpha,s)Psi^(p)(N Zeta(alpha,s))
       +R_M,        |R_M|<=C_M K^(-M).                 (26)

The coefficient functions and Zeta are smooth; Zeta is real,
positive on illumination, negative on shadow, with simple zeros
at tangency. The formula uses the outgoing Fock function

    Psi(tau)=exp(-i tau^3/3)
       integral_c exp(-iz tau)/Ai(exp(2pi i/3)z) dz,     (27)

where c is DGS07's outgoing contour from its negative to its positive
real end, deformed as in its Figure 2 to ensure convergence.
The required real-axis properties are

    Psi(tau)=a_0 tau+O(tau^-2), tau->+infinity, a_0!=0,
    Psi(tau)=c_0 exp(-i tau^3/3-i alpha_1 tau)
                (1+O(exp(-b|tau|))), tau->-infinity,   (28)
    alpha_1=a_1 exp(i pi/3), Im alpha_1=beta, c_0!=0.

Here b>0 is a remainder gap, not the decay exponent beta.
DGS07 (5.5) gives the differentiated expansions for every fixed order.
In particular for tau<=0,

    |Psi^(p)(tau)|<=C_p(1+|tau|)^(2p) exp(beta tau).
                                                               (29)

The illuminated matching is

    a_0 b_00 Zeta=2i alpha.nu.                           (30)

It also follows by taking K->infinity at each fixed illuminated
point in (26) and comparing the leading GO term in DGS07 (5.13).
Differentiating (30) from illumination at tangency shows b_00 is
nonzero there, since Zeta has a simple zero and positive curvature
makes alpha.nu have a simple zero.

The uniformity is the same one already used in native0cd and 459d:
ER06 keeps alpha explicit, and each compact similarity reduces
exactly to frequency sK and incidence R^(-1)alpha on a fixed
reference body. Translation supplies a unit-modulus phase. Only
fixed finite orders of (26) are used. The published ER09 normalized
remainder rate -1-min(2P/3,Q), weaker than the preprint's rate,
already permits any prescribed M. There is no assumption of
factorial bounds or uniformity as P,Q tend to infinity with K.

No numerical value or unproved identification of Zeta's tangency
derivative is needed. The next internal argument obtains the
one-sided inequality sufficient for the consumer directly from (A).

## 5. The upper norm forces a sufficient glancing decay rate

Fix temporarily one B, alpha and a tangency. Let ell>=0 be actual
arclength into shadow. Write

    Zeta(ell)=-d_g ell+O(ell^2), d_g>0,
    Gamma(ell)=lambda kappa_g^(2/3)ell+O(ell^2),
    kappa_g=kappa(0).

We claim

    beta d_g>=lambda kappa_g^(2/3).                     (31)

Suppose instead that beta d_g<(1-eta)lambda kappa_g^(2/3)
for some fixed eta in (0,1), and call the positive difference Delta.
Choose any fixed D>0 and consider the strip

    D log K/N<=ell<=D log K/N+1/N.

On it N Zeta=-d_g D log K+O(1)+o(1).
By (28), b_00(0)!=0, and the smoothness of b_00, the leading term
in (26) has modulus bounded below by
c N^-1 K^(-beta d_g D). Every other fixed term divided by this
leading term is bounded by
C K^(-2p/3-q)(log K)^(2p), hence tends to zero when (p,q)!=(0,0).
Choose the fixed expansion order after D so that
M>1/3+beta d_g D+1; the absolute remainder is then also
relative-small. These facts prove the actual-current lower bound

    |w|>=c N^-1 K^(-beta d_g D)                          (32)

on this strip for large K. Only its modulus is used; the cubic and
incident phases have not been normalized or differentiated away.
The Taylor errors N ell^2 tend to zero. Therefore the left side
of (A) is at least

    c N^-3 K^(2Delta D)=c K^(-1+2Delta D).

Choose D so that -1+2Delta D>7/3. This contradicts (A).
For every eta the contradiction is valid, which proves (31).

This is a polynomial-versus-logarithmic-strip argument. It neither
asserts equality in (31) nor derives a fixed-depth shadow asymptotic.
It is performed for each fixed B,alpha; hence the exact inequality
holds at every parameter value. Smoothness on the finite compact
incidence/similarity family then supplies uniform Taylor bounds.

In particular, on the 459d sequence, the two glancing curvatures tend
to r_j^-1. Given any a_*<lambda r_+^(-2/3), for all large K and
both walls, (31) and Taylor's theorem give

    beta N Zeta(ell)<=-a_* N ell,
    0<=ell<=D log K/N,                                  (33)

for each fixed D. In using (33) choose a_* strictly below the
limiting threshold, leaving room for the O(E_K) curvature change
and the O(ell^2) Taylor term.

From (26),(29),(33), for each fixed D and any chosen M,
the finite approximation V_app on this logarithmic strip obeys

    |V_app|<=C_D N^-1 exp(-a_* N ell),
    |V-V_app|<=C_M K^-M.                               (34)

For fixed P,Q the factors
K^(-2p/3-q)(1+D log K)^(2p) are uniformly bounded. This justifies
(34) without an unspecified polynomial in the final scaled tail.
Every constant is allowed to depend on the fixed truncation.

## 6. The full two-path geometric margin on the same sequence

We verify the action comparison rather than importing W12 section 8.
The rescaled field u_j(x)=U_j(Lx) has frequency K, the exact unit
incident plane exp(iK d.x), and outgoing scattered field.
Its normalized current is
K^(-1)partial_nu u_j=K^(-1)L partial_nu U_j=w_j.
Thus (A) applies directly to the same rescaled currents used in (B).

Put R_+=1+epsilon and t_c=lambda R_+^(-2/3).
For either reference shadow path starting at a tangency, parametrize
by its positive normal-angle distance v in [0,pi]. Then

    dX_d/dv=rho(v)cos v,  dS/dv=rho(v)^(1/3).

Both reference tangencies have d.X=0. Direct differentiation of H_+
gives

    rho_+(v)=R_++epsilon sin(v)^2
          [89/2-(931/8)sin(v)^2+(567/8)sin(v)^4].

For x=sin(v)^2 in [0,1], the last two terms of the bracket sum
to a nonpositive quantity. For 0<=v<pi/2,

    rho_+(v)/R_+<=1+q x<=(1-x)^(-3/4),
    q=(89/2)epsilon/R_+<3/4.

The last inequality follows from the convexity of (1-x)^(-3/4),
whose tangent at zero is 1+3x/4. Thus
rho_+(v)^(2/3)cos v<=R_+^(2/3), also at pi/2 by continuity.

For the inner body,

    rho_-=1+delta[5sin(2theta)-28sin(4theta)-63sin(6theta)],
    |partial_v rho_-|<=500delta, rho_-(0)=1.

On either path and 0<=v<pi/2,

    log(rho_-(v)^(2/3)cos v)
       <=(1000delta/3)v-v^2/2
       <=500000delta^2/9
       <500000epsilon^2/1024
       =1/2048<2/3003<=(2/3)log(1+epsilon).             (35)

Here log cos v<=-v^2/2 follows by integrating tan v>=v,
and log(1+epsilon)>=epsilon/(1+epsilon).
So the same pointwise inequality holds for the inner radius.
For v>=pi/2 it holds for both bodies simply because cos v<=0.

For the actual rescaled walls, 459d gives uniform O(E_K) convergence
of the radii in laboratory normal angle and
d.Y_j at either glancing point equal to O(E_K^2).
It follows uniformly along BOTH entire shadow paths that

    rho_(K,j)(v)^(2/3)cos v<=R_+^(2/3)+C E_K.

Integrate after multiplying by rho_(K,j)^(1/3), and set
t_(c,K)=lambda/(R_+^(2/3)+C E_K). For either path this gives

    lambda S_path>=t_(c,K)[d.Y_j-d.Y_j(glancing)].

Taking the smaller path action, with its own glancing endpoint,
therefore proves

    d.Y_j<=Gamma_j/t_(c,K)+C E_K^2,
    Gamma_j>=c ell_j,  t_(c,K)->t_c.                    (36)

The second inequality uses the uniform positive lower bound on
kappa^(2/3). For fixed T_0<t_c choose eta>0 so that
1-eta>T_0/t_c. For sufficiently large K, (36) gives

    (1-eta)Gamma_j-t d.Y_j
                      >=c_* ell_j-C E_K^2,            (37)

uniformly in t in [t_0,T_0], with c_*>0.
This remains valid where d.Y_j is slightly negative: use
t d.Y_j<=t Gamma_j/t_(c,K)+C T_0 E_K^2 and t<=T_0.
No positivity assumption on that coordinate was inserted.

The cone directions satisfy

    tN a_(tN,z).Y_j=tN d.Y_j+O_Z(1)

uniformly on these compact t intervals. The transverse term is
z e.Y_j, uniformly bounded; the longitudinal square-root correction
is O_(t_0,Z)(N^-1). Also NE_K^2 tends to zero.

## 7. Logarithmic matching proves the complete tightness (B)

Choose eta,c_* as in (37), then fix D large enough that
11/3-2c_*D<0. On ell_j>D log K/N, (A),(37) give the full actual
tail bound

    N^4 integral exp(2tN a.Y_j)|a.n| |w_j|^2 ds_Y
                         <=C K^(11/3-2c_*D)=o(1).       (38)

The exponent is 7/3 from (A) plus 4/3 from N^4.
No shadow phase or opposite path is dropped in this estimate.

Now choose a_* strictly between T_0 and t_c, and use (34) on
R/N<ell_j<=D log K/N at both tangencies. Along each path,
d.Y_j<=ell_j+C E_K^2. Moreover the smooth normals give

    exp(2tN a.Y_j)<=C_Z exp(2T_0 N ell_j),
    |a.n|<=C_(t_0,Z)(ell_j+N^-1).

Arclength itself is the coordinate ell_j on these small endpoint
charts. The contribution of V_app, after multiplication by N^4,
is consequently bounded by

    C integral_R^infinity (u+1)
                   exp[-2(a_*-T_0)u] du,               (39)

where u=N ell_j. This bound is independent of K,t,z.
For the remainder, use exp(2T_0Nell_j)<=K^(2T_0D) and the
finite boundary length to obtain the upper bound

    C K^(4/3-2M+2T_0D)=o(1)                            (40)

after choosing M>T_0D+2. This choice is after D and before K.
The elementary inequality |V|^2<=2|V_app|^2+2|V-V_app|^2
controls the complete current; no differentiated remainder or
phase-averaging assertion is needed.

Combine (38)--(40), take limsup as m tends to infinity, then let
R tend to infinity. Equation (39) tends to zero because a_*>T_0.
This proves (B) with all its uniform quantifiers.

For either real matrix encoding, trace=|w|^2 and the complex
traceless coordinate is w^2, whose modulus is also |w|^2.
Thus (B) controls both encodings, including a potentially
nonoscillatory two-path cross term. It is the actual source tail
needed by the independently gated W12 profile theorem; it does
not claim that theorem or its canonical normalization as part
of the present result.

## 8. Stress tests and exact scope

The raw imaginary form alone does lose the desired constant.
At frozen curvature, with tangential frequency xi=xK, its
leading Airy contribution divided by its drift has the x factor
(1+x^2)^(2/3)/(2|x|). This is minimized at |x|=sqrt(3);
its ratio to its value at |x|=1 is 2^(2/3)/sqrt(3)<1.
The missing real constraint is supplied by (8)--(9) and the
forcing term, not by optimizing that raw form.

The fixed eta is necessary for this inverse mechanism. In the
frozen glancing model, set y=K^(2/3)t,
xi=K+N zeta and a=Phi'/N. Its leading operator is

    e^(-2pi i/3)(-partial_y^2+2kappa y)+2zeta+2i a.

At a=lambda kappa^(2/3), the first Airy eigenvalue
E_1=a_1(2kappa)^(2/3) is cancelled by zeta=E_1/4:
its real part is -E_1/2+2zeta=0, and its imaginary part is
-(sqrt(3)/2)E_1+2lambda kappa^(2/3)=0.
This is a model diagnostic, not a physical-current counterexample
at eta=0. It explains why no endpoint estimate is asserted.

Harge--Lebeau 1994, Lemma 6, pp.176--179, is a primary
methodological source for sharp weighted Airy forms. Its actual
complex spectral curve and linked complex weights are different
from (1)--(2). No transfer from that spectral curve, no E=0
substitution and no uniformity in its h-dependent weights is used
here. The two real scalar tests supply the required estimate
directly at the real physical frequency.

The central proof uses positive curvature in (13)--(14), global
convexity and analyticity in the accepted sectorial source
attachment, and the finite compact-similarity class for uniform
constants. These assumptions belong to this auxiliary theorem,
not to the fixed original general smooth connected-boundary goal.

The upper estimate and (B) pay the assigned actual-source
interface if the whole candidate is accepted. They supply no
lower-phase information on remote shadow caps. The first
supercritical comparison, all-direction/all-weight pressure
question and original far-field uniqueness remain separate.
