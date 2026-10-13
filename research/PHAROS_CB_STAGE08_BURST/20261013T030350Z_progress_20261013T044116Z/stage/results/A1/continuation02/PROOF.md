# A1 continuation02 — correlated odd-phase closure and the actual source

AUTHOR-UNVERIFIED working derivation. No native submission. Original Stage08,
same role and account; the quota-continuation override has been read. All old
bodies are preserved. No descendants, computation or physical search.

STEERING RECEIPT, 2026-10-13 04:31:51 UTC: the main's 04:25 FOLLOWUP has
now been read. E2 already owns its closure-gap/Gram/separator construction.
Sections1--6 below were written before this receipt and are retained as
auxiliary conditional-expectation/source-reconstruction calculations, NOT
the revised primary deliverable or an independent E2 result. The primary
question is now the ORIGINAL resonant-defect/complement Schur equation and
its same-vector comparison with BOTH A2 condenser quadratures. The whole
E2 carrying sections12--14 are being read as exposed input. No frozen
native packet is being reviewed and no additional submission is made.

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

## 3. Exact closed span and the two missing conditional modes

Let Jindex=Z\{0,-1}, so m=2j+1 ranges over ALL signed odd integers with
|m|>=3. Do not confuse this index set with the physical current J. Put

    O=T L2(w dlambda),
    H=closed span_A{g_(2j+1):j in Jindex}.

O is closed because T is an isometry. The bounds(2.6) make the L2(w dlambda)
norm equivalent to ordinary L2(dlambda). Fourier approximation consequently
gives the exact statement

    V={h in L2(w dlambda): int h dlambda=0,
                               int z h dlambda=0},
    H=T V,
    K:=V^perp_(w dlambda)=span{1/w,z^-1/w}.             (3.1)

For example, Fejer polynomials of an L2 function with these two Fourier
coefficients zero retain both zero coefficients and converge in L2(lambda),
hence in L2(w lambda). Conversely both coefficient maps are continuous by
(2.6), proving the asserted closure. Orthogonality to the two displayed K
vectors is exactly those coefficient conditions. Their independence follows
from positivity of w. Thus the family is NOT automatically dense even in O:
its codimension there is exactly TWO. In the entire spatial L2(A_x),

    H^perp=O^perp orthogonal-sum T K.                  (3.2)

This also determines the conditional image of the ENTIRE resonant space.
For every e in E, (1.4) and (3.1) imply

    h_e=T*e=(c_e+d_e z^-1)/w,
    n_e=c_e+d_e z^-1,
    c_e=int bar s e dA_x, d_e=int s e dA_x.             (3.3)

There are no omitted high resonant moments. In particular the Haar law(1.5)
gives

    n_u=P,          n_(bar u)=P z^-1.                 (3.4)

u and bar u are linearly independent, since P>0 and a dependent pair would
have constant phase. Therefore T* maps E ONTO K, of rank exactly2. Every
e in E decomposes algebraically as

    e=(c_e/P)u+(d_e/P)bar u+e_zero,
    e_zero in E,       T*e_zero=0.                    (3.5)

This is not an orthogonal decomposition of E. It identifies what the whole
odd-phase family can see of all resonances: two conditional modes, with
every remaining resonant direction carried by variation inside phase fibers.
No restriction on dim E, eigenvalue multiplicity or hidden kernel is made.

Here is the complete orthogonal projection formula. Set f0=1, f1=z^-1,
k_i=f_i/w, and define the positive two-by-two matrix

    Kmat_ij=int conjugate(f_i) f_j /w dlambda, i,j=0,1.

It satisfies w_+^-1 I<=Kmat<=w_-^-1 I. For any h in L2(w lambda), let

    a(h)_i=int conjugate(f_i) h dlambda.

Then

    P_K h=sum_i k_i [Kmat^-1 a(h)]_i,
    ||P_K h||_mu^2=a(h)^*Kmat^-1 a(h).                (3.6)

There is only a finite two-dimensional inverse here, with its domain and
actual constants explicitly proved.

For any f in L2(A_x), its phase-fiber variance is

 V_A(f):=||f||_A^2-||h_f||_mu^2
   =int int_Ft |bar s(x)f(x)-h_f(t)|^2 dnu_t(x) dlambda(t)
   =(1/2)int [1/w(t)]
       int_Ft int_Ft |bar s(x)f(x)-bar s(y)f(y)|^2
                         dnu_t(x)dnu_t(y) dlambda(t).  (3.7)

The last formula follows by expanding the square on each finite fiber;
integrability follows from f in L2(A_x) and Tonelli. It compares ALL pieces
of a phase fiber, including the two opposite phases through their s factors.
Equations(3.2) and(3.6) give the exact distance

    dist_A(f,H)^2=V_A(f)+a(h_f)^*Kmat^-1 a(h_f).         (3.8)

This is the requested actual conditional-expectation formula with its
amplitude weights. It is not an unweighted angular ansatz.

## 4. Reconstructing the entire detected part from the true two-wall B_m

The original-plane numerator n_p in(2.1) has ordinary Fourier coefficients

    (n_p)^hat_j=conjugate(b_(2j+1)).

Define the continuous function determined by ALL higher odd physical source
moments,

    R_B(t)=sum_(j in Jindex)
          conjugate(B_(2j+1))/[4j(j+1)] exp(2ijt).     (4.1)

Every B_m is the difference of the two complete wall integrals in(1.4).
If Qwall=||q||_1+||r||_1, then |B_m|<=Qwall. Thus the series converges
absolutely and uniformly, with

    ||R_B||_infinity<=Qwall/2,
    ||R_B'||_2^2<= (Qwall^2/4)
                   sum_(j in Jindex) 1/(j+1)^2<infinity.       (4.2)

The complete numerator has precisely two surviving undetermined moments:

    n_p(t)=c_p+d_p z^-1+R_B(t),
    c_p=int bar s p dA_x, d_p=int s p dA_x.             (4.3)

This equality follows in L2(lambda) from the Fourier coefficients; both
sides have their continuous representative from the right expression.
The formulas B_1=B_-1=0 do NOT set c_p or d_p to zero: the multiplier
m^2-1 vanishes at these two modes. That is exactly the remaining angular
kernel, not a missing wall contribution.

The physical source interpretation of(4.1) can be stated as a whole
complex measure, rather than unrelated scalar inequalities. On the
modulo-pi circle define

 beta=(arg q mod pi)_*(bar p q dS_Gamma-)
            -(arg r mod pi)_*(bar p r dS_Gamma+).       (4.4)

Zero densities give no mass, so their phase is immaterial. Then
int z^j dbeta=B_(2j+1), including zero moments j=0,-1. With periodic
distribution derivatives in t and densities relative to lambda,

    (-partial_t^2-2i partial_t)(R_B dlambda)=bar beta.  (4.5)

Indeed its Fourier multiplier on z^j is4j(j+1), and the Fourier
coefficient of bar beta is conjugate(B_(2j+1)). This is an exact
one-dimensional source reconstruction, with the two kernel coefficients
fixed to zero. No wall source is freely chosen.

Let e0=P_E^A p, p0=p-e0 and C_p=||p0||_A^2. E is embedded injectively in
L2(A_x): on every nonzero shell component the actual current has a positive
open energy ball, and an analytic eigenfunction vanishing there vanishes
in that component. Thus the entire finite-dimensional weighted projection
is legitimate. Also C_p>0, because p cannot agree with a zero-trace
eigenfunction on all those energy balls and their analytically continued
shell components. This retains all E modes.

By(3.3), n_e0 is in span{1,z^-1}. Consequently neither e0 nor the two
unknown coefficients in(4.3) affects the projection onto H. Set

    tau_i=int conjugate(f_i) R_B/w dlambda,
    dvec=Kmat^-1 tau,
    h_B=(R_B-f0 dvec_0-f1 dvec_1)/w.                  (4.6)

Then h_B is in V and the whole spatial projection and its norm are

    P_H p0=P_H p=T h_B,
    S_B:=||P_H p||_A^2
       =int |R_B|^2/w dlambda-tau^*Kmat^-1 tau.        (4.7)

This gives ALL correlations without an infinite matrix inversion. The
subtracted term is essential when w is not constant. In particular simply
using int|R_B|^2/w generally overcounts the detected source energy.
Both R_B and w are explicit actual-source functions: (4.1) uses both odd
wall sources; (2.4)-(2.5) uses both walls, the entire even nodal-sheet
contribution and the actual amplitude moments.

For clarity, the exact missing component of the actual plane residual is

    xi=p-P_E^A p-s h_B(t),
    ||xi||_A^2=C_p-S_B
       =V_A(p0)+a(h_p0)^*Kmat^-1 a(h_p0).              (4.8)

xi is perpendicular to BOTH E and H. Equations(3.7) and(4.8) distinguish
the unresolved spatial fiber variance from the two low angular modes.
No finite strict Gram bound has been passed to a limit in this argument.

## 5. The actual plane residual has strictly positive fiber variance

The answer to the residual question is affirmative at the AUTHOR-candidate
level: in fact the first term in(4.8) is already strictly positive,

    V_A(p-P_E^A p)>0,
    0<=S_B<C_p,
    xi!=0.                                           (5.1)

This is a FIXED-PAIR result, with the exact actual-source value in(4.7).
It does not follow from finite-dimensional strictness. The necessary physical
rigidity argument was exposed in E2 Section12; the following gives the
specialized full proof needed here, avoiding continuation of shell modes.

Suppose V_A(p0)=0. By the isometry and(3.7), p0=s h(t) for a measurable
h in L2(mu). This is a measurable function of the full phase, with the
additional odd symmetry; the latter restriction is not needed below.

Choose any shell component and an open physical-wall patch in its boundary.
Such a patch exists: a bounded open component has nonempty boundary,
interior balls are connected, and the complete smooth boundary of Omega is
the disjoint union of its two original walls. The actual conormal cannot
vanish on a whole open patch, by Cauchy uniqueness. On a nonzero smaller
patch its phase cannot be constant, by accepted ccec proof5: otherwise a
fixed imaginary part of U has zero value and normal derivative there,
continues to zero in the connected actual G_-, and contradicts the original
unit plane at infinity. Hence at some point a tangential derivative of the
conormal phase is nonzero.

Use inward distance n>=0 and smooth wall coordinates y. On a still smaller
patch, u=n A(y,n), with A(y,0)=q or -r nonzero. A smooth local phase
theta=arg A has, say, partial_y1 theta bounded away from zero up to n=0.
After shrinking, (theta,y2,n) form product coordinates
I x Jinterval x [0,n0). On n>0 the density rho|alpha|^2 is strictly positive.
Thus the equality p0=F(theta) holds Lebesgue almost everywhere in this box.
Average the smooth p0 over any compact interior (y2,n) rectangle, using a
fixed smooth normalized weight. Fubini produces a smooth representative
f(theta)=F(theta) almost everywhere on I. Continuity of p0 then gives
p0=f(theta) at EVERY interior point, and at n=0 by its continuous trace.
This step, rather than an assumption on a measurable phase function, is
what permits boundary information to enter the closed-span argument.

Because e0 has zero complete Dirichlet trace, the trace of p0 equals p.
Consequently |f(theta)|=1 on I and |p0|^2=1 on an OPEN shell collar.
p0 is real analytic inside the shell, so this identity holds on the whole
chosen connected component. Repeating over all components gives
|p0|=1 throughout Omega. Since |p|=1 and e0 is the WEIGHTED orthogonal
projection,

    A0=||p||_A^2=||e0||_A^2+||p0||_A^2
                      =||e0||_A^2+A0.

Thus e0=0 in L2(A_x), and therefore as an element of E. The alleged
phase pullback is now p itself. On the collar, differentiating p=f(theta)
gives dp wedge dtheta=0, hence J cross d=0 on a nonempty ACTUAL fluid
open set. J cross d is real analytic in U and its first derivatives on
the connected G_-, so it vanishes throughout that original exterior.
Only expressions in the actual U have been continued outside the shell.

Write x=y+zd with y perpendicular to d. Choose R large enough that the
cylinder |y|<=R contains D_- and, on |y|>R for all z,

    W=U/p lies in |W-1|<1/2.

This follows from the actual outgoing estimate |U-p|<=C/|x|. The principal
phase beta=arg W is smooth there, and J cross d=0 implies grad_y beta=0.
The transverse exterior plane {|y|>R} is connected. At each fixed z,
beta is constant in y; its limit as |y| tends to infinity is0. Hence
Im W=0 on this open cylinder exterior and, by real analytic continuation,
throughout connected G_-.

The exact demodulated PDE is Delta W+2ik partial_d W=0. Since W is real,
Delta W=0 and partial_d W=0. On the half-space z>R, increasing longitudinal
rays stay in G_- and W tends to1 at infinity. Thus W=1 there, and analytic
continuation gives U=p on all G_-. This contradicts U=0 on its nonempty
original inner wall. The assumed zero fiber variance is impossible,
proving(5.1). No material continuation, extra incidence or geometric
restriction was used.

## 6. Quantitative complete-family and finite-family source inequalities

The full source norm in(4.7) is bounded directly by its ACTUAL wall moments:

 (1/w_+) sum_(odd |m|>=3) |B_m|^2/(m^2-1)^2
       <= S_B
       <= (1/w_-) sum_(odd |m|>=3) |B_m|^2/(m^2-1)^2.  (6.1)

For the lower bound, use the test h=R_B in V and the variational formula
for the squared projection norm; its pairing with p is ||R_B||_2^2.
The upper bound follows by Cauchy--Schwarz in ordinary L2(lambda) and
||h||_mu^2>=w_-||h||_2^2. Parseval for(4.1) gives the sums. In particular
S_B=0 iff ALL higher odd B_m vanish. Together with B_1=B_-1=0 and Fourier
uniqueness, this is equivalent to beta=0 in(4.4). There is no proof that
beta must be nonzero for the actual pair; (5.1) remains compatible with
beta=0. The strict residual therefore does not secretly provide such a
source moment.

For any finite set I of distinct allowed odd modes let H_I be the COMPLETE
Gram, (H_I)_mn=int bar g_m g_n dA_x, and let b_I be the row
B_m/(m^2-1). The norm bounds(2.6) give

    w_- I<=H_I<=w_+ I,
    S_I=b_I H_I^-1 b_I^*=||P_(span I)p||_A^2,
    C_p-S_I>=C_p-S_B>=V_A(p0)>0.                      (6.2)

Every cross moment is retained: H_(2j+1,2ell+1)=A_(2ell-2j).
If an infinite Gram operator is wanted, Fourier synthesis identifies it
with the compression of multiplication by w to the ordinary L2 Fourier
subspace with coefficients0,-1 removed. Equation(2.6) proves directly
that it is a bounded positive operator with inverse norm at most1/w_-.
This is a PROVED angular Gram inverse for this field; it is neither an
assumed infinite inverse nor an inverse of the physical matching map.

There is also a concrete finite truncation error bound. Let

    J_N={j in Jindex:|j|<=N}, N>=2,
    I_N={2j+1:j in J_N}, S_N=b_IN H_IN^-1 b_IN^*.

Write dvec=(d0,d1) from(4.6), and set the finite actual-source constant

 D_B=(||R_B'||_2+2|d1|)/w_-
       +(||R_B||_infinity+|d0|+|d1|)||w'||_2/w_-^2.    (6.3)

All its quantities are finite by(2.7),(4.2),(4.6). The one-dimensional
Sobolev chain and product rules give h_B in H1 and ||h_B'||_2<=D_B.
Its ordinary Fourier coefficients0,-1 vanish by construction. Truncate
its Fourier series to |j|<=N. This produces an allowed finite test and

    0<=S_B-S_N<= w_+ D_B^2/[4(N+1)^2].                (6.4)

Indeed the squared ordinary L2 tail is bounded by
||h_B'||_2^2/[4(N+1)^2]; the weighted norm adds at most w_+.
The finite Gram projection is the best weighted approximation, and
S_B-S_N is precisely the squared distance of the full projection from
this finite space. Thus(6.4) is a quantitative convergence statement
using the actual source and actual amplitude weight, not a claim that
finite strict gaps persist without proof.

The exact identity(4.7), strict remainder(5.1), and error bound(6.4) are
the complete correlated replacement for separate scalar estimates on B_m.
All constants depend on the specified original field; no geometry-uniform
strict gap or model-independent source lower bound has been established.

## 7. REVISED PRIMARY: the same-vector two-quadrature Schur equation

Main's 04:25 steering, received04:31:51, replaces the closure calculation
as the primary task. The following is the first actual formula for that
new target. A2 continuation01 sections2--4 and its currently exposed
continuation02 sections1--4 have been read; they are AUTHOR input, not facts.
Their signs below are reconciled to the original A1 choice e=Ju-u.

Use the UNWEIGHTED L2 shell projection Pi onto the whole E, Q=I-Pi,
R_Omega=(L|_(E^perp))^-1 Q, and the antilinear isometry Jv=p^2 bar v.
Set

    v=Pi Ju, h=QJu=R_Omega f, f=LJu=4ik J(partial_d-ik)u,
    c_minus=v-u, c_plus=v+u,
    g=u/p=a+ib, Z=int g^2, N=||u||_2^2,
    alpha_+=Re(bar p r), beta_+=Im(bar p r),
    alpha_-=Re(bar p q), beta_-=Im(bar p q).            (7.1)

These alpha_± are scalar conormal quadratures; the phase one-form called
alpha in Sections1--6 is NOT being identified with them. Both original
quadratures on both original walls are used.

For EVERY eta=t1+i t2, with t1,t2 real, define mathematical tests of the
SAME physical coefficient vector u by

    zeta_eta=eta Ju+bar eta u=2p(t1 a+t2 b),
    c_eta=eta v+bar eta u in E,
    h_eta=eta h,
    sigma_(±,t)=t1 alpha_±+t2 beta_±.

Their exact full conormal equations are

    L zeta_eta=eta f,   zeta_eta=c_eta+eta h,
    partial_nu± c_eta=2p sigma_(±,t)-eta partial_nu± h.
                                                               (7.2)

In particular BOTH original-source quadratures have the same complementary
forcing h up to its one complex scalar eta. They cannot be optimized as
two independent source vectors, and h must not be replaced by zero.

Let Cap_R and the positive inverse/gradient projection on
X_R=B_R minus closure(D_-) have A2's exact definitions. Write P_R for the
projection onto gradients of H_0^1(X_R), zero-extending a,b from Omega, and

    z_t=t2 a-t1 b,
    S_t=||(I-P_R)(z_t d)||_L2(X_R)^2,
    Q_R(sigma)=||grad(-Delta_D,X_R)^-1(sigma delta_Gamma+)||^2.

The same-vector comparison takes the exact form

 Q_R(sigma_(+,t))
    =k^2[||c_(-i eta)||^2-|eta|^2||v||^2]-4k^2 S_t
    >=[t1 Re F(d)+t2 Im F(d)]^2/Cap_R.               (7.3)

It will be proved below, together with the full finite-dimensional Schur
matrix and its source terms. In particular its two coordinate formulas are

    ||c_minus||^2=||v||^2+Q_R(alpha_+)/k^2+4S_b,
    ||c_plus||^2 =||v||^2+Q_R(beta_+)/k^2+4S_a,        (7.4)

where S_a=||(I-P_R)(a d)||^2 and S_b=||(I-P_R)(b d)||^2.
The two condenser lower bounds therefore increase the required resonant
defect norms. They do not upper-bound those norms or delete R_Omega f.
Their exact source compatibility, rather than merely their scalar signs,
is the subject of the revised primary derivation.
