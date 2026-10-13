# A1 continuation02 — correlated odd-phase closure and the actual source

AUTHOR-UNVERIFIED working derivation. No native submission. Original Stage08,
same role and account; the quota-continuation override has been read. All old
bodies are preserved. No descendants, computation or physical search.

## First formulas (2026-10-13 04:20 UTC)

Keep the actual full nested shell, both original sources q,r, coefficient-one
p, full Dirichlet eigenspace E, rho=|u| and alpha=Im(du/u). The finite measure
is dA=1_{u!=0} rho|alpha|^2 dx. Let s=u/|u|, z=s^2, and let
mu=z_*dA on the unit circle (equivalently arg(u) modulo pi).

The multiplication/pullback map

    T h(x)=s(x)h(z(x)),       ||T h||_A=||h||_mu

is an isometry. Its adjoint is the actual weighted conditional expectation

    T* f = E_A[conjugate(s) f | z].

Thus the full odd-phase span, including m=+/-1, is T L2(mu). For the
family in MAIN03, m=2j+1 with j!=0,-1, its closed span is T V, where

    V=closure_{L2(mu)} span{z^j : j in Z\{0,-1}}.

This already separates two logically different distances: variation along
one phase fiber (the complement of T L2(mu)), and the two missing Fourier
indices (the complement of V inside L2(mu)). Neither is controlled by
strictness for every finite Gram matrix.

For p0=p-P_E^A p and h0=T* p0 the exact abstract formula is

    dist_A(p0,T V)^2
       = ||p0||_A^2-||h0||_mu^2 + dist_mu(h0,V)^2.

The continuation will determine V for the ACTUAL amplitude-weighted
pushforward, retain all nodal/critical contributions in the entrance and
both-wall B_m data, and identify the first remaining source implication.

## 1. Scope, conventions and the checked entrance

This is the original strictly nested case only. Fix k>0 and d before the
original CB pair, closure(D_-) compactly contained in D_+, with equal complete
complex FF4 for p=exp(ik d.x), coefficient one. Let Omega=D_+ minus closure(D_-),
u=U_-|Omega, L=Delta+k^2, q=partial_nu- U_- and r=partial_nu+ U_-.
The material-outward normals are nu_-,nu_+; the shell-outward normals are
-nu_- and nu_+. E is the ENTIRE complex Dirichlet kernel of L, with every
multiplicity. All Hilbert products below are antilinear in the first argument.

The accepted scopes actually used are ccec61f8b1a236b2 (actual smooth shell,
unit-plane source and nonconstant conormal phase on every nonzero open wall
patch), a47c11bc04d476f2 statement5/proof9 (the complete amplitude measure),
e1a550f65eb9c368 PartII (actual component periods, used only for positivity),
and edce6d1507222d53 proof2 (the two actual layer-source formulas). They were
freshly fetched with proof and the used sections read. E2 and MAIN03 are
exposed AUTHOR material, not additional accepted premises.

Write rho=|u|, alpha=Im(du/u) off Z={u=0}, s=u/rho, J=rho^2 alpha, and

    A_x=1_(Omega\Z) rho|alpha|^2 dx,
    A0=A_x(Omega), P=int rho^2|alpha|^2 dx, Rmax=max rho,
    M0=int rho dx,
    W0=||q||_1+||r||_1+2 int_R |a_R| dH2.

Here R is the complete regular interior nodal-sheet locus, and a_R is the
actual normal derivative, with either sheet orientation. Accepted a47 gives

    (Delta+k^2)(zero-extension rho)
      =A_x+2|a_R|H2|R+|q|dS_Gamma-+|r|dS_Gamma+,
    A0+W0=k^2 M0,       0<P<=Rmax A0<infinity.             (1.1)

P>0 follows from the actual nonzero phase period, or from actual-source
analytic continuation if J vanished identically. Rmax>0. No nodal or wall
critical part of the AMPLITUDE measure is missing: a47 proves those parts
have zero mass. It makes no corresponding claim about the phase-curl current.

For a smooth 2pi-periodic function h, the degree-one Lipschitz composition
F_h(u)=rho h(arg u), set to zero on Z and outside Omega, obeys

 L F_h(u)= (h+h'')(arg u) A_x
   +|a_R|[h(arg a_R)+h(arg a_R+pi)]H2|R
   +|q|h(arg q)dS_Gamma-+|r|h(arg r+pi)dS_Gamma+.         (1.2)

The derivation is recorded here to avoid importing E2 as a fact. Away from Z,
Delta rho+k^2 rho=rho|alpha|^2 and 2grad rho.alpha+rho div alpha=0;
the h' terms cancel in L(rho h). At a regular sheet u=t A with A nonzero,
the two one-sided normal derivatives of F_h differ by exactly the displayed
sum. At the walls the inward derivatives are q and -r, giving the two terms
and their phases. The composition has bounded gradient, at most C_h|grad u|.
The exceptional interior set is locally H2-null by the exact a47 input.
Cover a compact piece by balls with arbitrarily small sum of squared radii;
cutoffs with integral|grad eta| bounded by that sum remove its distributional
remainder. The possible signed-measure term is dominated by C_h times the
positive measure in(1.1), which has zero mass there. At wall-critical points,
|grad u| is arbitrarily small in a sufficiently small neighborhood. Smooth
wall charts give cutoffs of vanishing volume and uniformly bounded
integral|grad eta|. The remaining distributional error is arbitrarily small;
the amplitude measure has zero mass there. This accounts for every critical
stratum without regularity assumptions on the phase itself.

For every odd signed integer m, set

    g_m=s^m, v_m=rho s^m,
    f_m=s^m dA_x/dx,
    q_m=|q|(q/|q|)^m, r_m=|r|(r/|r|)^m,

with zero values at density zeros. Equation(1.2) specializes to

 L(1_Omega v_m)=-(m^2-1)f_m+q_m delta_Gamma--r_m delta_Gamma+.
                                                               (1.3)

Thus v_m is in H_0^1, and f_m is L1 intersect H^-1 for |m|>=3, including
its zero extension to a containing ball: bounded-density smooth-wall
distributions are H^-1 by the trace estimate. There is NO L2-load premise.
Weak Dirichlet testing gives, for every e in E and odd |m|>=3,

    (e,g_m)_A=0,
    b_m:=(p,g_m)_A=B_m/(m^2-1),
    B_m=int_Gamma- bar p q_m-int_Gamma+ bar p r_m.        (1.4)

For the ordinary integral in the first equality, approximate smooth
zero-trace e by distance cutoffs in H_0^1 and use dominated convergence
against the L1 load. The second equality is the full zero-extension
distribution tested against the original smooth bar p, for which Lbar p=0.
It also gives B_1=B_-1=0, but places NO condition on b_1,b_-1.

The current conservation law provides a distinct useful measure identity.
Test div J=0 against chi(rho^2/epsilon^2)h(arg u), where chi is zero below1
and one above4. The test vanishes near EVERY nodal point and both walls.
The cutoff error is bounded by
C_h int_(epsilon<=rho<=2epsilon)|grad u|^2 ->0.
The other integrand is dominated by C_h rho^2|alpha|^2. Hence

    int h'(arg u) rho^2|alpha|^2 dx=0,
    phase_*(rho^2|alpha|^2 dx)=P dtheta/(2pi).           (1.5)

The second conclusion follows by testing every nonzero Fourier mode and
uniform trigonometric approximation of continuous functions. No global
argument, boundary limit interchange or extra physical data enters.

## 2. The actual push-forward under phase modulo pi

Let t=arg u modulo pi, z=exp(2it)=s^2, and lambda=dt/pi on the circle
R/(pi Z). The notation mu means the push-forward of A_x under this t map.
The following coordinate formula uses ALL components of the fiber:

    F_t={x in Omega:rho(x)>0, |alpha(x)|>0, s(x)^2=exp(2it)},
    dnu_t(x)=pi rho(x)|alpha(x)| dH2(x),
    w(t)=int_Ft dnu_t,
    n_f(t)=int_Ft conjugate(s(x)) f(x) dnu_t(x).         (2.1)

These identities hold for almost every t, and

    mu=w lambda,
    int f dA_x=int [int_Ft f dnu_t] dlambda(t),
    h_f(t):=E_A[bar s f |t]=n_f(t)/w(t).                (2.2)

One need not assume a global phase or invoke an unproved disintegration:
on each relatively compact local-argument patch with alpha nonzero use
coordinates (theta,y1,y2). The ordinary change-of-variables Jacobian gives
rho|alpha| dH2 dtheta. A nonnegative partition of unity and exhaustion yield
(2.1)-(2.2). The part alpha=0 contributes zero to A_x, including any positive
volume part. Z has no A_x mass by definition and integrability in(1.1).
All regular sheets and wall charges were retained in(1.2); they are not
extra singular masses of this VOLUME push-forward.

In particular, writing F_t^+={s=exp(it)} and F_t^-={s=-exp(it)}, with all
their regular components retained, the numerator in(2.1) is

 n_f(t)=pi exp(-it)[int_Ft+ f rho|alpha|dH2
                         -int_Ft- f rho|alpha|dH2].    (2.3)

Replacing this by an unweighted level average, or forgetting this minus
sign between the two opposite phases, would give the wrong conditional
expectation. All amplitude factors remain.

For completeness the ACTUAL w has two-sided bounds proved from(1.1)-(1.5),
not inferred from full support. Define, for every even signed n,

 M_n=int_Omega rho s^n dx,
 Q_n=int_Gamma- |q|(q/|q|)^n dS,
 R_n=int_Gamma+ |r|(r/|r|)^n dS,
 S_n=int_R |a_R|(a_R/|a_R|)^n dH2.

Even parity makes S_n orientation independent. The full pairing of(1.2)
with1 gives, for n=2ell!=0,

 A_n:=int s^n dA_x
    =[Q_n+R_n+2S_n-k^2 M_n]/(n^2-1),
 |A_(2ell)| <= C/(4ell^2-1),    C=k^2 M0+W0.           (2.4)

The zeroth moment is A0. Therefore, by absolutely convergent Fourier
series and uniqueness of finite measures from their trigonometric tests,

 w(t)=sum_(ell in Z) A_(-2ell) exp(2iell t),
 w is continuous, real, nonnegative, and
    w(t)<=A0+C=2k^2 M0=:w_+.                           (2.5)

Here sum_(ell!=0)(4ell^2-1)^-1=1, by telescoping. This tighter upper
bound uses the modulo-pi even moments, so the free full-circle modes +/-1
never enter it. It includes BOTH original walls and the entire regular
nodal-sheet measure through W0 and(2.4).

The quotient push-forward of the left measure in(1.5) is P lambda.
Since rho<=Rmax, it is at most Rmax mu. Thus, first a.e. and then everywhere
by continuity,

    0<w_-:=P/Rmax <= w(t) <= w_+ .                     (2.6)

In particular the inverse weight is bounded for THIS actual field. Its
bound depends on that field; it is not a geometry-uniform inverse claim.
The same Fourier estimate also proves w in H1(lambda), with

 ||w'||_2^2 <= C^2 sum_(ell!=0) 4ell^2/(4ell^2-1)^2 <infinity.  (2.7)

For f in L2(A_x), fiber Cauchy--Schwarz gives
|n_f(t)|^2<=w(t) int_Ft |f|^2dnu_t. Hence(2.2) is meaningful in
L2(mu), and multiplication/pullback T h=s h(t) is an isometry with
T*f=h_f. This establishes the conditional-expectation formula in its
actual weighted domain.
