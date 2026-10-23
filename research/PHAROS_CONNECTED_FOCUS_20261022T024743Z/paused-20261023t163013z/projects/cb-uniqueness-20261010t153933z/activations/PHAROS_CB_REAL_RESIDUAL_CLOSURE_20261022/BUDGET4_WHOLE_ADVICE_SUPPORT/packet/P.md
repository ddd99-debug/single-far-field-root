# Proof of the complete physical-path inverse and load budget

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
All arguments below belong to this one whole object. No author finding
is used as an accepted intermediate lemma.

## 1. What is available on the already frozen ac6 body

Native ac6edaca56e3ddfa P8.1-P8.2 fixes the finite design, then selects
one positive h satisfying its SAME-root complement, root, full Gram,
complete aperture, geometry and exposed-chart thresholds. In particular
its (8.3)-(8.5) keep all three complete aperture measures, their total
variations and spreads, the linked load, and the background. Its first
H step moves only the outer body. We work on this very inner body D.

The exposed feedback chart of native affc6ad13adab66d is separated from
the complete mouths and routes at this h. Shrink the compact phase
support within that chart, then choose the fixed collar N. This is an
ordinary restriction of a known open patch, not a new h threshold.
The annulus may be small and its constants may depend badly on the
finite design. Those constants are retained.

For completeness the local small factor in (S1) can be reconstructed
without using R35's final retuned conclusion. At the frozen root the
physical lift outside the housing C has the exact representation

    w_0j(x)/t = integral_(A_h) P_y^C(x) dmu_h,j(y).      (P1)

Here A_h is the UNION OF ALL actual aperture traces, with their full
physical densities and areas, and mu_h,j=t^-1 Tr w_0j dS. Native
ac6/affc give their actual finite total-variation bound M_TV. On the
separated collar N, the complete housing Poisson kernel and its first
x derivatives are bounded, uniformly in y on all mouths. The complete
smooth Dirichlet Green and local boundary estimates of native
9c6765dbbdd8695f, Part I, supply these bounds. Thus

    ||w_0||_(C^3 -> H¹(N)) <=
      t sqrt(3) M_TV C_Poisson,N =: t L0.               (P2)

The same argument at the fixed sphere gives t T0. Higher fixed local
derivatives of kappa_j/t are bounded by the corresponding separated
kernel seminorms. There is no junction estimate here: N misses them.
The native reference-to-physical pullback at u_h is included in all
H¹ conversion constants. The full zero-moment inverse q0 and global
lift cap W0 are the actual native complement quantities. Their proofs
include every tube/cavity/exterior mode. The native complete Gram
reserve gives g0. This verifies the actual inputs (S1), without declaring
that an unrelated eventual h_R35 threshold holds at the selected h.

The complete weak form on the fixed reference V is

    B_Theta(x,y)= integral (A_Theta grad x dot grad y
                                  - k² J_Theta x y)
                       - <Lambda_45 Tr x,Tr y>,
    A_Theta=J_Theta DTheta^-1 DTheta^-T,
    J_Theta=det DTheta.                                (P3)

This is bilinear; the anti-dual formulation is obtained by conjugating
the test. Theta is identity near the fixed sphere. All moments ell_i
are fixed in the reference coordinates. In physical coordinates their
densities are transported with the Jacobian; this will matter for
non-exposed motion. Coefficient bounds on det and inverse matrices give
(S2). For a composed exposed and ordinary map, subtract first the
pure-exposed form and estimate the remaining ordinary change globally.
No disjointness between ordinary motion and tuning is assumed.

Take the geometry ball inside ||DTheta-I||<1/2 and the fixed support
and separation margins. The inverse map follows from the contraction
x=y-V(x); positive determinant and the same straight displacement
homotopy give an ambient isotopy. If two ambient maps are composed,
apply this argument to each with its paid norm-conversion constants.
The complete material, wall and exterior connectedness are preserved.
For simultaneous inner and outer maps, use the original positive gap
and the two displacement suprema to keep nesting and connected shell.
Full-wall graph extensions, channel widths and reaches have their
actual h-dependent constants; the exposed extension need not use the
remote minimum rounded-wall collar.

## 2. Complement and Schur algebra on the complete space

Let Delta B=B-B_0. On W the first condition in (S4) gives

    Q=(I+Q_0 Delta B_W)^-1 Q_0,  ||Q||<=2q0.           (P4)

This Neumann argument is only on the COMPLETE complement, where q0
has already been paid. Define w_j=w_0j+d_j, d_j in W, by

    B(d_j,z)=-Delta B(w_0j,z),   z in W.

In column-operator notation (S2) and (P2) yield

    ||d||_V <= 2q0(C_P a t L0+C_G b W0)=t delta.        (P5)

This proves the first three bounds in (S5). The difference d is
homogeneous outgoing outside the support sphere. The fixed sphere
Dirichlet map takes its trace to the complete ordinary far field; its
L² bound gives ||F-F_0||<=C_F ||d||. The smallest singular value of
F/t is at least sqrt(g0)-C_F delta>=sqrt(g0)/2. This proves the
full Gram inequality, including all its off-diagonal entries.

Because ell(w_j)=e_j and w_j-w_0j is in W, symmetry gives exactly

    B(w_i,w_j)=B(w_i,w_0j),
    B_0(w_i,w_0j)=B_0(w_0i,w_0j).

Subtracting proves the first identity in (S6), and (S8) follows by
using the two LOCAL factors on Delta_P and two GLOBAL factors on
Delta_G. There is no t^-2 loss in the exposed part.

For real geometry the coefficients of the volume part of (P3) are
real. For c in C^3, w_c=sum c_j w_j has moment c. Hence

    B(w_c,conj(w_c))=c^* Z c,
    Im B(w_c,conj(w_c))=-k ||F c||²_L²(S²).            (P6)

The second identity is the outgoing flux on the complete sphere.
Polarization gives (Z-Z^*)/(2i)=-kF^*F. Bilinear reciprocity Z^T=Z
then makes F^*F real symmetric and Z=Re Z-ikG. In particular

    |Zc| |c| >= |Im(c^* Zc)|
                >= (k g0 t²/4)|c|².                 (P7)

This bounds Z^-1 on the REAL physical path, irrespective of Re Z.
No complex-parameter positivity is claimed.

For any continuous bilinear load Fload, write
v_F=Q(Fload|W) and gamma_j=Fload(w_j). For every z in V,
decompose z=w ell(z)+z_perp. Then

    B(v_F,z)=Fload(z)-sum gamma_i ell_i(z),
    B(w Z^-1 gamma,z)=sum gamma_i ell_i(z).

Their sum solves the full equation and has no remaining moment source.
Uniqueness follows from (P4),(P7), or full exterior uniqueness.
Using ||gamma||<=||Fload|| ||w|| proves (S7).
This is an operator bound on ALL V* loads, not only on three modal
loads or on observation data.

For the literal cap comparison, take b=0 and telescope the exact
resolvent expression from (S6). The complementary difference has
norm at most 2q0² C_P a. Write d=w-w_0 and use
M^-1-M_0^-1=-M^-1(M-M_0)M_0^-1 for the modal term. The three
resulting norms are bounded by

    t^-2 ||d|| (R_M W_*+W0 R0),
    t^-2 W0 W_* R_M R0 ||M-M_0||.

Here ||d||<=t D_P a and ||M-M_0||<=C_M a.
Their sum is C_res a in (S7a). Since the old inverse is at most
K_D, its literal 2K_D cap follows under the additional stated
radius. This proof does not replace the old K_D by a larger
unannounced cap. For arbitrary ordinary motion we retain (S7)
and explicitly require any comparison to the old eligible-class cap.

In particular local support does not improve the size of the arbitrary
full inverse to O(1). It improves the radius on which its O(t^-2)
bound is preserved. There is no logical need to keep its real Schur
matrix at the old root to do so.

## 3. The phase amplitude and the old sufficient threshold

Native91c P8 gives ||h_N||_C^j<=H_j N^j and
||g_N||_C^j<=G_j N^(j+3), for the same total carrier and actual q.
Differentiate (S10) with respect to tau and integrate the nonnegative
upper bounds. The carrier contributes sigma H_j N^j, the compensator
contributes sigma² G_j N^(j+3)/2, and the ordinary term contributes
epsilon ||f_D||_C^j. After actual extension norms this is (S11).
Thus (S12)-(S13) imply the inverse tests at every tau, not just at the
endpoint. These inequalities are directly checkable on specified
profiles; no monotonicity or lower decay rate for the native m_N is used.

The earlier generic allowance was a C² displacement of size at most
const/K_D, with K_D proportional to 1+t^-2. Squaring its carrier
condition produced the explicit t^4 epsilon factor, before profile
constants. For this path (S13) instead uses r_P independent of that
explicit t² allowance. If the C² geometry radius is fixed separately,
its carrier test is epsilon<=r_geom²/(4 A_H,2² N^5), with no inverse
factor. Actual geometric radii and profile constants can still depend
on h or on n; this comparison does NOT prove total affordability.

For a full-wall ordinary extension the sufficient inverse test here is
epsilon A_F,1 <= const times t. This is a conservative real-Gram test,
not a lower bound on permissible ordinary control. More favorable
support-specific lift/receiver estimates can replace it when actually
proved, but are not assumed for a profile on channels or the cavity.

## 4. The unchanged plane and the complete response costs

The physical incident plane has unchanged sphere Cauchy data. Therefore
L_p in (S14) is literally independent of the interior ambient map.
The complement identities from §2 with this load reconstruct
u=v+w alpha. In physical coordinates

    -(Delta+k²)w_j = sum Z_ij sigma_i,
    -(Delta+k²)v = -sum beta_i sigma_i,

where sigma_i are the complete transported moment densities. The
equation Z alpha=beta cancels all of them. The scattered part of u
is outgoing, and its incident coefficient remains one. The sphere
Wronskian gives beta_j=4pi F_j(-d). This is the native complete
load identity, preserved by (P3), not an independently prescribed
cavity loading.

Differentiate the defining equations against z in W. This gives the
first three derivative equations in (S15). Differentiate
Z=B(w,w); terms with dot w in W vanish, giving dot Z=dot B(w,w).
Also dot beta_j=L_p(dot w_j)=B(v,dot w_j)
=-dot B(w_j,v). Differentiating Z alpha=beta now gives

    Z dot alpha=dot beta-dot Z alpha
               =-dot B(w,v+w alpha)=F_tau(w).          (P8)

Combining dot v+dot w alpha with this proves the last formula in
(S15). In particular the actual dangerous vector is not merely
dot Z, nor merely a prescribed effective boundary trace. It includes
the forced complement and the original load through u.

For a localized load bounded by A||z||_H¹(N), the complementary
solution has global norm <=2q0 A and the modal load norm is at most
t L_* A, with L_*=L0+delta_*. This proves (S16), while

    ||R_V Fload||_H¹(N) <= [2q0+4 L_*²/(k g0)] A,
    ||Obs R_V Fload||_Yplus
       <= C_obs[2q0 C_tr+4 T_* L_*/(k g0)] A,          (P9)

where T_*=T0+C_tr delta_*.
The observation bound is for the master H² norms: represent outgoing
fields from the full 45/k sphere, differentiate its Green/FF4 kernels
through order two on the annulus starting at 46/k and on all S², and
use the bounded full sphere DtN. Positive separation bounds these
kernels and their derivatives. No C⁰-to-H² upgrade is presumed.

Let P_s be the H^-1/2 norm of the fixed sphere load. At every certified
state, the original-plane field has caps

    U_global = 2q0 C_tr P_s
                   + (4 W_* T_*/(k g0 t)) P_s,
    U_local  = 2q0 C_tr P_s
                   + (4 L_* T_*/(k g0)) P_s.          (P10)

Derivative versions of (S2), after shrinking its initial ball and
enlarging constants once, give

    F_tau=F_P,tau+F_G,tau,
    |F_P,tau(z)| <= C'_P U_local ||dot V_P||_C¹ ||z||_H¹(N),
    ||F_G,tau|| <= C'_G U_global ||dot V_G||_C¹.         (P11)

Consequently a complete sufficient total-variation budget is

    integral ||dot u||_V <=
     [2q0+4 W_* L_*/(k g0 t)] C'_P U_local A_1
                         + K_* C'_G U_global B_1.     (P12)

The second term is allowed to have a generic explicit t^-3 loss.
The sharper (S17), using the actual vector, can improve it; no
cancellation is asserted without evaluating that vector.
Global endpoint norms and path variation are different quantities.

For purely exposed complex coefficient variations, a useful auxiliary
Taylor ball can also be paid without the full inverse Neumann radius:
use (P4),(P5) and the exposed part of (S8), then require
||M_0^-1|| C_P a(L0+D_P a)L0<=1/2. This is a positive explicit local
ball at the frozen h. On a smaller such ball, Q,w/t locally, F/t,
beta/t and M are bounded holomorphic functions; global w is bounded.
Matrix inversion and u=v+w M^-1(beta/t)/t give global C³ forward
bounds with an explicit 1/t loss and separated-observer C³ bounds
without it. These are fixed-body constants. We do not require this
complex ball for the real inverse theorem.

## 5. Complete conormal, area and geometry costs

Write u_tau=U_(D_tau) composed Theta_tau on the fixed reference.
Its boundary trace is identically zero, so its gradient there is
nu partial_nu u_tau. With

    lambda_tau=|DTheta_tau^-T nu|,

the scalar physical normal derivative and physical area satisfy exactly

    q_tau composed Theta_tau=lambda_tau partial_nu u_tau,
    dS_tau=(det DTheta_tau)lambda_tau dS.               (P13)

Differentiate both factors in each formula. The derivative of the
area is not a substitute for the scalar-normal factor. Inverse-map
derivatives follow by differentiating Theta^-1 composed Theta=Id.
On a small fixed low-order ball, chain and product rules bound each
fixed C^j seminorm by finite polynomials in the actual lower and
required higher map seminorms.

For precision, let C_wall,j be the complete Dirichlet regularity
constant obtained from the fixed actual finite atlas and its smallest
collar, the path coefficient bounds through order j+6, and the
H¹ caps in (P10)-(P12). All channels and rounded junctions occur
in this atlas. Differentiating the pulled weak equation, applying
the complete local H^(j+4) Dirichlet estimates, then the
H^(j+5/2) normal trace and its embedding into C^j gives the sufficient
bound

    integral ||partial_tau(q_tau composed Theta_tau)||_C^j
      <= C_wall,j {
         (1+t^-1) A_(j+6) + (1+t^-1) K_* B_(j+6) }.    (P14)

Constants also retain the lower path seminorm bounds used by the
products; (P14) is a bound on any declared bounded finite-order box.
It makes no h-uniform assertion about complete-wall regularity.
On the exposed patch alone (P9) and local estimates remove the
global cavity entrance, but that improvement is not used for the
whole wall. Every fixed j has an explicit finite algebraic frequency
cost in (S11); no convergence of their sums is concluded.

The outer path is separately governed by its actual complete solver
for B#, its own geometry collars, and its true q_B. The first-H prefix
has inner cost zero and a paid outer cost. It is not removed from a
cumulative ledger. For the physical residual U_B-U_D the ordinary
derivative is E_D(q f_D)-E_B(q_B f_B); every two-wall Taylor remainder
is charged in its two full maps. The present result proves no residual
approximation estimate merely from these inverse bounds.

## 6. The exact modal moment and an actual balanced countertest

Take a smooth z supported in P. The outgoing y=E_D z and a lift w_j
have no sphere contribution in the bilinear Green difference.
In the volume Lw_j=-sum_i Z_ij sigma_i and Ly=0.
On the material wall, the fluid outward normal is -nu. Hence

    -sum_i Z_ij ell_i(y) = -integral_P kappa_j z dS.

Symmetry of Z proves (S18), including its sign and absence of complex
conjugation. The zero-moment solution E^c in S6 follows immediately.

The first N37 jet has datum -q h_N. Its modal numerator is
-integral kappa_j q h_N, which is superalgebraically small as N
increases, with its actual separated derivative constants: integrate
by parts using grad phi_j/|grad phi_j|² on each compact support.
The second jet has the EXACT datum

    z_2,N=2i h_N Im(conj(q)Lambda_D(q h_N))/conj(q).     (P15)

Native91c P6e, with complex test kappa_j/conj(q), gives

    (N/2) integral kappa_j z_2,N
      = (i/4) integral kappa_j r/conj(q)
                                      +O(C_j t/N).   (P16)

The t is the exposed lift factor; C_j contains the actual finite
seminorms of kappa_j/t, q^-1, carrier, density and true DtN.
Thus the nonoscillatory phase response retains (S19). Compensating
the complete real part of the q-boundary jet is not orthogonality to
the three source tests.

There is a direct physical test that the mean is insufficient. Fix j.
Suppose kappa_j/conj(q)=c on a nonempty open exposed patch. Both w_j
and c conj(U_D) have zero Dirichlet trace there and identical material
normal derivatives. They solve homogeneous Helmholtz near that patch.
Extend their difference by zero across a smaller smooth patch: zero
Dirichlet and normal trace remove both distributional jumps. Interior
unique continuation, in the complete connected housing exterior,
gives w_j=c conj(U_D) throughout that exterior. At infinity w_j=O(1/r)
whereas conj(U_D)=exp(-ikd·x)+O(1/r). Therefore c=0. Then w_j has
zero far field, contradicting (S1)'s positive full Gram. The ratio is
not constant.

Choose two small disjoint smooth nonnegative bumps chi_1,chi_2 inside
the phase annulus, normalized by their ACTUAL area integrals, where
one real or imaginary component of the ratio has different averages.
Then

    r=eta(chi_1/integral chi_1 - chi_2/integral chi_2)    (P17)

is real, smooth, area-balanced and has a nonzero j-th phase moment.
Take eta small enough for the native N37 profile ball; its positive
carrier construction applies to this actual r on this actual body.
This refutes only the proposed universal cancellation from mean zero.
It does not refute cancellation for a specially chosen target profile,
and does not prove a uniform lower size for its moment.

For an ordinary motion touching the reference moment support, do not
apply (S18) to the material derivative without transport. If V_f is
its ambient velocity and W_f=E_D[-q f] its Eulerian derivative, then
dot u=W_f+V_f dot grad U_D on the reference fluid. Thus at the base

    F_f(w)= integral_Gamma kappa(-q f) dS
                         + Z_0 ell(V_f dot grad U_D).  (P18)

The second term is absent for an exposed extension. This identity
follows by taking moments of the exact derivative equation (P8).
It also specifies the full correct ordinary-moment matrix when f has
cavity or tuning support. At moving states the reference density,
pullback and velocity are used consistently; (S15) avoids any ambiguity.

## 7. What additional real moment constraints can and cannot do

Normalize the phase weights by t, which does not change their kernel.
On an open annulus O compactly inside the allowed support region,
take a real basis psi_0,...,psi_(s-1) for the span of

    1, Re(kappa_j/(t conj(q))), Im(kappa_j/(t conj(q))), j=1,2,3,

as functions on O, with s<=7 and psi_0=1. Here first choose a smooth
nonnegative chi compactly supported in the allowed annulus, put
O={chi>0}, and take profiles supported in a fixed compact subset
of O. The basis is for the span on this O. The finite Gram

    J_ab=integral chi psi_a psi_b dS

is positive definite for the independent basis. For any such real r,
let m_a=integral psi_a r and put

    r_perp=r-chi sum_(a,b) psi_a (J^-1)_ab m_b.         (P19)

Every mean/modal moment of r_perp is zero, and

    ||r_perp||_C^j <= ||r||_C^j
       + C_j(chi,psi) ||J^-1|| |m|.                  (P20)

The same profile, not a different profile at each order, has all these
bounds. An elementary alternative proves nontriviality: take eight
disjoint bumps and solve the at most seven homogeneous real equations;
a nonzero coefficient vector gives a nonzero smooth kernel profile.
Native N37 realizes either sign of any such profile after paying its
positive baseline tensor. Thus the extra linear phase-moment
constraints are feasible as constraints on profiles.

They do not preserve a given target response automatically: the
subtracted finite profiles also have physical E_D responses.
Nor do they force the tensor constraint H(K)=0, which depends on
K and not only on its divergence.

For a proposed compensating family of real ordinary velocities f_a,
form the six-row real matrix of (P18) divided by a chosen consistent
scale. A prescribed modal debit can be canceled by that family iff
its real vector lies in this actual matrix range. For independent
columns a right inverse has its smallest-singular-value price; for
dependent columns use the range pseudoinverse. This is a finite
check, not an asserted full rank theorem for the current target.
Retuning solves six REAL SCHUR equations and therefore is not by
itself a solution to these three COMPLEX LOAD equations.

## 8. Complete finite-N Schur Hessian and its tensor average

The exposed shape derivative has no moment-source transport. By
the divergence calculation for (P3), using the fluid normal -nu,

    Z_f[a]_ij=integral_P a kappa_i kappa_j dS.           (P21)

The Eulerian lift derivative has zero moments and datum -a kappa_j,
so w'_j[a]=-E^c[a kappa_j]. Near P its source vanishes. The scalar
normal derivative and area derivative along a normal graph give

    kappa'_j[a]=-Lambda^c(a kappa_j)-H a kappa_j,
    (dS)'=H a dS.

There is no first normal-speed correction at the base for the
normal-graph Hessian; tangential traces of w_j vanish. Therefore

    Z_ff[a,a]_ij = -integral {
        a kappa_i Lambda^c(a kappa_j)
       +a kappa_j Lambda^c(a kappa_i)
       +H a² kappa_i kappa_j} dS.                     (P22)

Insert the TOTAL g_N from (S9) into (P21). Its H term cancels the
last term of (P22), leaving exactly (S20). The incoming conjugation,
full outgoing DtN and finite-rank moment correction all remain.
This exact identity alone is sufficient to evaluate the root debit
at any finite N, without relying on an asymptotic author claim.

Here is an internal derivation of (S21), credited to the R36 author
calculation as a strategy, not used as its theorem. The native91c
P6a-P6e calculus gives Lambda=L+iK_rad, L real and bilinearly
symmetric with symbol -|xi|, and K_rad smooth-kernel. The difference
Lambda^c-Lambda also has a smooth kernel on P times P, because its
two kappa factors are smooth and Z_0 is invertible. Smooth-kernel
quadratic forms of the noncritical carriers decay faster than any
fixed power of N by integrations by parts in the two variables.
Their finite seminorms, including the full resonant correction, are
retained in the constant.

Put s_ij=kappa_i kappa_j. Symmetrize the remaining L quadratic form
in (S20). Its kernel is the kernel of L times

 A(x,y) =
  [s(x)q(y)/q(x)+s(y)q(x)/q(y)
    +s(x)conj(q(y))/conj(q(x))
    +s(y)conj(q(x))/conj(q(y))]/2
        -kappa_i(x)kappa_j(y)-kappa_j(x)kappa_i(y).

Its value and first y derivative vanish at y=x. Its second derivative
there is twice

    B_ij=|q|² grad(kappa_i/|q|) symtensor grad(kappa_j/|q|)
              -kappa_i kappa_j grad theta tensor grad theta.    (P23)

To check this, substitute grad q/q=l+i v and
grad conj(q)/conj(q)=l-i v, where l=grad log|q| and v=grad theta,
expand all four products, and collect
grad kappa_i symtensor grad kappa_j
-grad(kappa_i kappa_j) symtensor l
+kappa_i kappa_j(l tensor l-v tensor v).
This is exactly (P23). Vanishing lower diagonal jets make coordinate
and covariant Hessians agree.

With the native convention D=-i partial, the quadratic kernel
multiplier contracts with minus one half of the xi-Hessian of
-|xi|. Thus the remaining operator has principal order -1 symbol

    |xi|^-1 B_ij:(I-xihat tensor xihat).               (P24)

Lower symbols contribute order at most -2. For a quantitative
remainder, use the native finite-phase Fourier shift N dphi.
Taylor expansion on |eta|<=N|dphi|/2 bounds the third symbol
remainder by C N^-2 |eta|³. On its complement smooth compact
coefficient/amplitude Fourier decay bounds the integral by the
corresponding finite seminorms, for instance derivatives through
order 24 suffice after the cutoffs. Each kappa or its derivative
carries t from (P1), so the resulting finite constant can be written
C_K t². The full smooth-kernel correction is included.
The cosine diagonal average contributes 1/2. Every doubled and
mixed phase has nonzero gradient and one further integration by
parts costs another N^-1. The complete tensor sum is K, so

    N D_N=(1/2) integral K:B dS+O(C_K t²/N).

Take real parts to obtain (S21). This proof uses only the precise
calculus already proved in native91c, not an unaccepted uniform
retuned-map result. C_K is a fixed-body/profile finite constant;
no favorable cross-design bound is inferred.

Neither div(KJ)=0 nor integral div(KJ)=0 makes (P23) integrate to
zero. The exact entry (S20) is the appropriate test if an actual
numeric cancellation is proposed. We do not declare H(K) nonzero
at the unknown residual-selected K.

## 9. A paid real root branch at the frozen h

Use the original six ambient controls and their exact transport, with
the exposed and ordinary maps composed in a declared order. Write
Z(f,g,u_h+z) for the resulting complete Schur matrix. It is defined
from the complement before imposing any root equation. On a small
real/complex coefficient product ball the complement inverse exists
by (P4); inverse/determinant coefficients and this inverse are smooth.
Differentiating its complete defining equations bounds all finite
parameter derivatives. No full inverse occurs in these root derivatives.

Let L=D_u Re Z(0,0,u_h), ||L^-1||<=l0, as supplied by the accepted
same-root construction. Choose an actual available root radius r_u
and phase/ordinary radii such that:

  (i) all maps remain in the accepted root/geometry region;
 (ii) the complement estimate holds on the whole product ball;
 (iii) a bound C_L on second parameter derivatives satisfies
       C_L(a+b+r_u)<=1/(2l0);
 (iv) 2l0 d(a,b)<=r_u.

Here a,b are suprema on the product ball, and C_L is evaluated on
a preliminary fixed ball then retained when shrinking. Such finite
caps follow from (P3),(P4) and the actual control vector fields.
At z=0, the two-sided identity and (P5) give

    ||Re Z(f,g,u_h)-Re Z_0||
                   <= C_rP t² a+C_rG b = d(a,b).       (P25)

For example take C_rP=C_P (L0+delta_*)L0 and enlarge C_rG to
C_G W_*W0, while initially enforcing (S4). To define the whole
root product ball before (S4) on retuned states, first use the
complement estimate and the same finite global caps; shrink the
ball as needed. This ordering avoids assuming the desired root.

For each (f,g), the map

    z -> z-L^-1[Re Z(f,g,u_h+z)-t² A_m]

has Lipschitz constant at most 1/2 and sends the radius-r_u ball
into itself. Its unique fixed point is real and satisfies
|z|<=2l0 d(a,b). The reference moments and the ORIGINAL six
controls are unchanged; their numerical values have changed.

To apply the Gram theorem to this branch, let C_tune,1 bound its
ambient extension and set b_total=b+C_tune,1|z|. Sufficient joint
conditions are explicitly

    q0[C_P a+C_G{b+2 C_tune,1 l0 d(a,b)}]<=1/2,
    D_P a + D_G{b+2 C_tune,1 l0 d(a,b)}/t <=delta_*,
    2l0 d(a,b)<=r_u,                                  (P26)

in addition to the geometry and derivative conditions above.
They have a positive neighborhood for THIS t; locally a can have
a nonvanishing explicit t^0 allowance, and b a t allowance, provided
the independent root-region margins are paid. No new h is selected.

The implicit equation differentiated along the path gives

    dot z=-(D_u Re Z)^-1 Re(Z_f dot f+Z_g dot g).

On (P26), the local lift factors give
||Z_f dot f||<=C t² ||dot V_P||_C¹ and the global factors give
||Z_g dot g||<=C ||dot V_G||_C¹. Product-map derivative corrections
are included in these constants; the local map stays separated from
the source/tuning region. This proves (S23) and its geometric C^j
extension debit. Root supports have their actual available control
margin; |z|=O(t²a+b) is not silently compared to ch² without (i).

Retuning also changes the forward variation ledger in a useful but
nonfree way. On the root branch M=A_m-ik G/t², so its derivative
has no real-root part. From the lift equation and (S23),

    ||dot w||_V <= C(t dot a+dot b),
    ||partial_tau(F/t)|| + |partial_tau(beta/t)|
                            <= C(dot a+dot b/t).

Here dot a,dot b mean the nonnegative velocity norm bounds.
If c=M^-1(beta/t), differentiate the full matrix equation:

    dot c=M^-1[partial_tau(beta/t)-dot M c].

Full Gram differentiation retains dot F^* F+F^* dot F.
Thus |dot c|<=C(dot a+dot b/t), and the complete pulled field satisfies
the sufficient bound

    ||dot u||_V <= C[(1+t^-1)dot a+(1+t^-2)dot b].      (P27)

This can improve the generic ordinary debit in (P12), but it belongs
to the retuned physical map. Its conormal version still has the
complete collar constants and higher derivative prices of §5.

## 10. Exact root jets and the response which retuning changes

For the actual finite path set A=sigma h_N and
C=sigma² g_N+2epsilon f_D, so rho(tau)=tau A+tau² C/2.
For simplicity the following partial derivatives use one declared
normal-graph chart; for overlapping ambient compositions the same
chain rule applies to their exact coefficient chart. Let

    eta=dot u_knob(0)=-L^-1 Re Z_f[A],
    zeta=ddot u_knob(0)
       =-L^-1 Re{Z_f[C]+Z_ff[A,A]
                    +2Z_fu[A,eta]+Z_uu[eta,eta]}.      (P28)

For complete-wall ordinary C, use its actual full coefficient
derivative, not the exposed boundary formula (P21).
The full original-plane derivatives are

    U_1=U_f[A]+U_u eta,
    U_2=U_f[C]+U_ff[A,A]+2U_fu[A,eta]
                                +U_uu[eta,eta]+U_u zeta.         (P29)

Every term has its complement/load/receiver/Gram derivative from
(S15); no term is dropped because controls have disjoint supports.
Partial FORM mixed derivatives may vanish for disjoint supports,
but mixed Schur and field derivatives generally do not.

For pure exposed phase, let eta_N=-L^-1 Re Z_f[h_N].
Noncritical integration by parts in (P21), with kappa_i kappa_j
having the t² factor, gives |eta_N|<=C_L t² N^-L for every fixed L.
By (S20)-(S21), the second root contribution without its mixed
eta_N terms is

    -(sigma²/2)L^-1 Re D_N
                  =-(epsilon/4)L^-1 H(K)
                              +O(epsilon C t²/N).     (P30)

The mixed terms are bounded by their actual finite derivative caps
times N-polynomial factors and |eta_N|. They are not identically
zero. Combining native N37's second field jet with (P29),(P30)
gives the effective observed expression (S24).

This limit requires paying the FIRST retuned jet as well as the
nonlinear remainder. One explicit finite error ledger is:

    sigma ||Obs(U_f[h_N]+U_u eta_N)|| / epsilon;
    C_K/N;
    (sigma²/epsilon)
       [C_mix,1 ||h_N||_C² |eta_N|+C_mix,2 |eta_N|²];
    C_3 ||rho||_C²³/epsilon;
    C_2 [sigma³ ||h_N||_C² ||g_N||_C²
                       +sigma^4 ||g_N||_C²²]/epsilon.  (P31)

One can take C_mix,1 to bound
2||Obs U_fu||+2||Obs U_u|| l0 ||Re Z_fu|| and C_mix,2 to bound
||Obs U_uu||+||Obs U_u|| l0 ||Re Z_uu|| on the stated ball.
The second-line constant also includes the product
||Obs U_u|| l0 C_K t² from (P30).
The C_2,C_3 are for the entire actual retuned map and therefore
include the implicit-control chain rule. Its inverse/geometry ball
must also hold. These are finite frozen-body constants obtained
from §9 and the complete differentiated weak equation. If ordinary
motion is present, expand C in (P28)-(P29); its derivatives and all
mixed products add with their actual norms.

One must NOT reuse the old unretuned m_N to assert the first line of
(P31). A newly chosen retuned sequence can use the norm of its full
first jet, which is superalgebraically small; this is a changed
amplitude selection, not a property proved for the frozen proposed
epsilon. For the question here, (P28)-(P31) are the actual tests.
At an endpoint where they hold, the drift in (S24) has order epsilon,
the same order as the intended phase response. Scaling the whole
carrier does not eliminate it.

For two signs K^+=lambda K0+L_r and K^-=lambda K0-L_r, linearity
of H gives the same common term -(lambda/4)Obs U_u L^-1H(K0)
and opposite r-dependent terms. Positivity/mean balance alone
does not set the common term to zero. This is why an unchanged
N37 target map cannot simply be attached to the retuned budget.
We neither prove nor assume infeasibility of the additional
positive-tensor equations H(K^+)=H(K^-)=0.

## 11. Physical parameter order and final audit

The order used throughout is:

1. inherit the actual ac6 output, n,h,u_h, unit incident p, all original
   rows/routes/mouths, complete Gram and master X/Yplus;
2. choose exposed support/collar within its EXISTING chart and extract
   the actual baseline/extension constants (S1)-(S3);
3. declare actual ordinary profiles and their full-wall extensions;
   no normalized actual-target profile bound is presumed;
4. compute r_P,r_G and the separate geometry/full-wall reserves;
   if roots are required, first pay the actual product ball and (P26);
5. use one actual balanced profile and its entire positive carrier
   tensor; choose N and epsilon satisfying (S13), geometry, and the
   appropriate approximation/Taylor tests;
6. evaluate the exact moving modal vector in (S15) when a small
   COMPLETE response is required; if moments are projected or roots
   retuned, use that altered map in the target problem;
7. charge all fixed C^j, inverse-map, area, scalar-normal, inner,
   outer, root, background and cumulative-prefix costs.

No subsequent line returns to step 1 to choose a different h or pair.
There is a positive small path neighborhood for the inverse and for
the optional root branch. This is concrete forward progress at the
frozen body. It does not prove the actual residual e0 lies in that
neighborhood after its true profile price and useful damping are paid.

Stress tests passed at author level: arbitrary Re Z variation is
allowed, but complex paths cannot use real flux positivity; global
ordinary motion uses its own b/t debit; every Gram cross term and
third mode survives; the full inverse and global cavity response
remain resonant; area balance has an actual physical countertest;
moving moments include source transport; retuning changes numerical
roots and the physical response; all observation bounds use master
H² norms. No high-frequency numerical experiment is needed.

The target theorem and same-state nonlinear/cumulative affordability
remain OPEN. The precise new deliverable is the whole complete
inverse certificate plus its actual source and root ledgers.
