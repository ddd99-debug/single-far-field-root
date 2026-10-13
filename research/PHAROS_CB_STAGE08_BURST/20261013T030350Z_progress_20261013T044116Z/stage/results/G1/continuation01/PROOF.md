# G1 continuation01 — finite contact and the complete complex cap

AUTHOR DERIVATION / UNVERIFIED. Same Stage08 and native helper home.
The direct human quota continuation cancels the original time cutoff.
No fact submission, descendant, computation, or publication is performed.

## 1. First actual formula

Assume the ORIGINAL equal-data pair has H=H_2(omega)>H_1(omega).
Use y in omega-perp and t=H-omega.x. On the actual upper wall write
t=g(y)>=0; put u(y,t)=U_1(y+(H-t)omega), so u(y,g(y))=0.
This u is analytic in genuine G_1 on BOTH sides of this wall portion.
Let a(y)=u_t(y,g(y)), J(y)^2=1+|grad g(y)|^2,
lambda=sqrt(tau^2+k^2), and Omega_delta={y:g(y)<delta}.
The exact material-outward conormal is

    q_2 dS = -J^2 a dy.                                      (C1)

For a sufficiently shallow FULL cap, retaining all its components,

    M_tau(H-delta)
      = integral_Omega_delta J^2 a exp(-tau g+i lambda eta.y)dy
      = exp(-tau delta) integral_Omega_delta
                      (tau u(y,delta)+u_t(y,delta))
                                      exp(i lambda eta.y)dy.  (C2)

Here eta is any real unit tangent direction. No division by q_2 or a
has been made. The right-hand side is the ENTIRE transition section.
This is the original sharp-cap identity in true graph coordinates,
not a positive-density Laplace approximation. It is being developed
below together with critical-source and finite-contact expansions.

Accepted entrances: 4cd51a75ed22d09d part 6, proof section 7 (complete
relative distribution, every hidden fluid retained), and the one-obstacle
source/analyticity scope of edce6d1507222d53, proof sections 0 and 2.
Both were freshly retrieved using native fact_get(with_proof=true).
The old G1 proof is advice and is rechecked where used, not a fact.

## 2. Actual cap geometry and an exact divisibility before integration

Take delta_0 smaller than the strict support gap. Compactness and the
supporting normal condition allow it also to satisfy nu_j.omega>0 on
EVERY original wall piece with omega.x>H-delta_0. An upward vertical
ray cannot enter material in this slab: an entrance requires the opposite
normal sign. Thus all common fluid in this slab belongs to the unbounded
common exterior E. There is no hidden fluid IN THIS SLAB, by this argument;
none has been removed from the full relative distribution below it.

The projection of the upper Gamma_2 to omega-perp is locally a
diffeomorphism and is injective: two successive vertical crossings with
the same exit orientation would require an intervening entrance. Hence
the WHOLE sufficiently shallow upper wall is one graph over its projected
open set, which may be disconnected. All cap components are retained.
The slab is in genuine G_1. Equality with U_2 on the exterior side and
analyticity of U_1 therefore give u(y,g(y))=0 and its actual conormal.
Differentiating this zero trace gives grad_y u=-a grad g on the graph,
which proves (C1). No material extension of U_1 is being asserted: every
point here, including material of D_2, already lies in G_1.

Choose a regular delta in (0,delta_0). The full planar section
Omega=Omega_delta has compact smooth boundary. Put

    W_tau(y)=integral_[g(y),delta] exp(-tau t) u(y,t) dt,
    C_tau(y)=(1+|grad g|^2)a(y) exp(-tau g(y)),
    T_tau(y)=exp(-tau delta)[u_t(y,delta)+tau u(y,delta)].

The following POINTWISE factorization is stronger than comparing two
already integrated versions of Green's formula:

    C_tau-T_tau=(Delta_y+lambda^2)W_tau,                 (C3)
    W_tau=partial_n W_tau=0 on partial Omega.           (C4)

To prove it, use u_tt+Delta_y u+k^2u=0 and lambda^2=tau^2+k^2:

    exp(-tau delta)(u_t+tau u)-exp(-tau g)a
       =-integral_g^delta exp(-tau t)(Delta_y+lambda^2)u dt.

The variable lower endpoint gives, with the sign fixed explicitly,

    Delta_y W_tau
       =integral_g^delta exp(-tau t)Delta_y u dt
                              +exp(-tau g)a|grad g|^2.

These formulas prove (C3). The interval shrinks to zero at the rim;
u(y,g(y))=0 also removes its first derivative, proving (C4). In fact
W_tau=exp(-tau delta)a(delta-g)^2/2+O((delta-g)^3) near a regular rim.
Zero extension of W_tau to the full plane therefore creates no surface
delta in (Delta_y+lambda^2)W_tau. The complete Fourier multiplier of the
cap-minus-transition density is EXACTLY lambda^2-|xi|^2. Its value on
xi=lambda eta is zero. This is an explicit, actual-source divisibility,
not positivity and not a free choice of wall density. It includes every
critical zero of a and gives (C2) directly.

## 3. Actual finite conormal/contact polynomials, including q=0

Fix any exposed point, set y=0 there, and let m be the first nonzero
Taylor degree of g. It is finite: u(y,0) is analytic on the whole support
plane, cannot vanish identically because |p|=1 and s_1=O(1/|x|), and is
the product of g with a smooth function. Infinite flatness of g would
make this analytic trace flat and hence identically zero. Since g>=0,
m is even, m>=2, and its first polynomial G_m is nonnegative and nonzero.
G_m need NOT be coercive; no isolated exposure is inferred here.

Let N be the vanishing order of the actual analytic u at (0,0), and let
P_N(y,t) be its leading homogeneous polynomial. It is harmonic. Since
g=O(|y|^2) and u(y,g(y))=0, P_N(y,0)=0. Its normal Cauchy polynomial

    A_l(y)=partial_t P_N(y,0),       l=N-1,              (C5)

is NONZERO: a harmonic polynomial with both zero plane Cauchy data is
zero, as follows recursively by its powers of t. In detail,

    P_N(y,t)=sum_[j>=0] (-1)^j t^(2j+1)/(2j+1)!
                                      Delta_y^j A_l(y),         (C6)

where the finite sum ends when the polynomial derivatives vanish.
Consequently a(y)=A_l(y)+O(|y|^(l+1)). Thus critical conormal zeros
have finite order l, without division by a or any noncritical assumption.

Exact smooth division in the normal variable gives

    u(y,t)=(t-g(y)) A(y,t),
    A(y,t)=integral_0^1 u_t(y,g(y)+theta(t-g(y)))dtheta.

Its leading polynomial is P_N/t, whose value on t=0 is A_l. Therefore,
for the actual analytic plane trace f(y)=u(y,0),

    ord_0 f=m+l,
    f_[m+l](y)=-G_m(y)A_l(y),
    (q_2 pulled back to the graph)_[l]=-A_l(y).        (C7)

This is the precise leading contact divisibility. The equality of orders
uses that a product of two nonzero complex polynomials is nonzero. It
does not require a sign for the complex polynomial A_l.

The next normal terms can also be determined from the actual PDE. Write
r=t-g(y) and u(y,g(y)+r)=r a+r^2 b+r^3 c+O(r^4). Then

    2J^2 b=2 grad g.grad a+(Delta g)a,
    6J^2 c=4 grad g.grad b+2(Delta g)b-(Delta_y+k^2)a.  (C8)

More generally, for the coefficient v_n of r^n, v_0=0,v_1=a,

    (n+2)(n+1)J^2 v_(n+2)
      =2(n+1)grad g.grad v_(n+1)+(n+1)(Delta g)v_(n+1)
                                      -(Delta_y+k^2)v_n.       (C9)

This is obtained by transforming the Euclidean Laplacian, not by
prescribing an independent field. J^2>0 is geometric and never a source
division. The frequency first appears in the displayed cubic normal
coefficient; all critical source jets are retained.

In ordinary homogeneous degree, the first POSSIBLE correction to -ga is
at L=3m+l-2. Its complete degree-L polynomial is

    (f+ga)_[L]
       =G_m^2[grad G_m.grad A_l+(Delta G_m)A_l/2]
                                      +G_m^3 Delta A_l/6.      (C10)

It may itself vanish. Formula (C8) and the Taylor expansion from t=g
back to t=0 prove this: the quadratic normal term gives the first bracket,
the cubic normal term gives the last term, and every remaining term has
strictly larger degree. The k^2 part is two degrees higher than the
displayed Delta A_l term. No nonzero next coefficient is asserted when
the actual polynomial in (C10) cancels.

## 4. A finite-contact scale with a genuine nonzero coefficient

This section has an ADDITIONAL, EXPLICIT local geometry hypothesis:
G_m(z)>0 for every z!=0. It is not deduced for arbitrary exposure. It
isolates one actual cap component near this exposed point for sufficiently
small delta. Other components of the complete cap remain in (C2)-(C4);
their contributions cannot be deleted when comparing the global M.

Set epsilon=1/lambda, r_tau=tau/lambda=sqrt(1-k^2 epsilon^2),
alpha=epsilon^(m-1), delta=rho epsilon^m for fixed rho>0, and

    G(z)=epsilon^(-m)g(epsilon z),
    A(z)=epsilon^(-l)a(epsilon z),
    V(z,v)=epsilon^(-m-l)u(epsilon z,epsilon^m v),
    Omega_epsilon={G<rho},        h(z)=rho-G(z),
    K_epsilon=Delta_z+k^2 epsilon^2.

Here G,A,V retain their ACTUAL epsilon dependence. It is never legitimate
to omit their higher Taylor coefficients from an ordinary epsilon series.
The scaled functions and every fixed finite number of derivatives are
uniformly bounded on the bounded region in use. For V this follows by
Taylor expansion of the analytic u, using ord f=m+l and (C5)-(C7).
Coercivity of G_m bounds Omega_epsilon uniformly, and its boundary tends
smoothly to {G_m=rho}; Euler's identity gives z.grad G_m=m rho there.

After removing the harmless carrier phase of the chosen exposed point,
the two COMPLETE contributions of this component are exactly

    M_component = epsilon^(l+2) C_epsilon
                = epsilon^(l+2) T_epsilon,

    C_epsilon=integral_Omega_epsilon
       (1+alpha^2|grad G|^2) A exp(-r_tau alpha G+i eta.z)dz,

    T_epsilon=exp(-r_tau alpha rho) integral_Omega_epsilon
                [V_v(z,rho)+r_tau alpha V(z,rho)]exp(i eta.z)dz.
                                                               (C11)

The actual scaled PDE and Cauchy data are

    V_vv+alpha^2 K_epsilon V=0,
    V(z,G(z))=0,       V_v(z,G(z))=A(z).               (C12)

Thus BOTH sides have the leading term

    epsilon^(l+2) I_0(rho,eta),
    I_0=integral_[G_m<rho] A_l(z)exp(i eta.z)dz,        (C13)

with remainder O(epsilon^(l+3)) for fixed rho and eta. The exponential
factor exp(-tau delta)=exp(-r_tau rho epsilon^(m-1)) tends to one.
There is no exponential advantage of the cap over the full transition.

The coefficient I_0 is not forced to vanish for every rho,eta, even at
a critical source zero. Here is a signed-complex argument, not a positive
Laplace-density argument. On {G_m<1}, a nonzero polynomial A_l has
integral |A_l|^2>0. Therefore its moments against homogeneous polynomials
of degree l cannot all be zero. Powers (eta.z)^l, for real eta, span
that finite-dimensional polynomial space (equivalently compare
coefficients in eta). Choose a real unit eta for which the degree-l
moment is nonzero. The convergent series

    integral_[G_m<1] A_l(z)exp(i R eta.z)dz
      =sum_[n>=0] (iR)^n/n! integral A_l(z)(eta.z)^n dz

has a first nonzero term of degree nu<=l. Homogeneity with R=rho^(1/m)
then shows I_0(rho,eta) is nonzero for every sufficiently small positive
rho and has first rho power (l+2+nu)/m. A preselected eta,rho may still
annihilate I_0. This proves genuine local noncancellation for some lawful
tests, while (C11) shows it is paid by the SAME transition coefficient.

No conclusion about the whole M follows if other actual components
cancel this component. They retain their own carrier phases and their
whole transition sections in (C2). The global factorization (C3) remains
valid without this section's coercivity hypothesis.

## 5. The first, next, and following contact cancellations explicitly

Keep the exact scaled G,A from Section 4 and put

    B=2 grad G.grad A+(Delta G)A.

Integrating (C12) twice from the actual graph gives the exact Volterra
formula

    V(z,v)=(v-G)A-alpha^2 integral_G^v(v-s)K_epsilon V(z,s)ds.

A finite iteration (using the uniform derivative bounds just established)
gives, with H=v-G,

    V=H A+alpha^2[H^2 B/2-H^3 K_epsilon A/6]+O_C^j(alpha^4)
                                                               (C14)

for every fixed j needed below. This is a controlled finite expansion;
no convergence of a formal infinite Cauchy series is assumed.

The common first normal correction on the two sides of (C11) is
-r_tau alpha G A. At the NEXT order alpha^2 the cap density is

    A+r_tau(-alpha G)A
       +alpha^2[|grad G|^2 A+r_tau^2 G^2 A/2],

whereas the transition density is

    A-r_tau alpha G A
       +alpha^2[h B-h^2 K_epsilon A/2
                         +r_tau^2(rho G-rho^2/2)A].

Their alpha^2 difference is exactly

    (Delta_z+1)[h^2 A/2],                              (C15)

because r_tau^2+k^2 epsilon^2=1. The double factor h^2 gives both
zero boundary traces, and exp(i eta.z) solves (Delta_z+1)v=0. Hence the
integrated coefficient is zero, for arbitrary complex A, including all
its zeros. This identifies the concrete divisibility of the first
nontrivial source/geometry correction.

The NEXT coefficient has been pursued, rather than inferred to be small.
At order alpha^3 the full difference is

    r_tau (Delta_z+1)[(h^3/6-rho h^2/2)A].             (C16)

It also has the double rim factor and integrates to zero. For example,
direct substitution of (C14) shows its coefficients of |grad G|^2 A,
B and (K_epsilon+r_tau^2)A are respectively
-r_tau G, r_tau(rho h-h^2/2), and
r_tau(h^3/6-rho h^2/2), exactly the product rule in (C16).

There is an exact generator for these cancellations, so pursuing ever
larger symbolic tables would give no new source constraint. Define

    W_epsilon(z)=integral_G^rho exp(-r_tau alpha v)V(z,v)dv.

The POINTWISE scaled identity is

    cap_density-transition_density
                         =alpha^2(Delta_z+1)W_epsilon.          (C17)

Its first three coefficients, retaining the first explicit frequency
term in the latter, are

    W_epsilon=W_0+alpha W_1+alpha^2 W_2+O_C^2(alpha^3),
    W_0=h^2 A/2,
    W_1=r_tau(h^3/6-rho h^2/2)A,
    W_2=r_tau^2(G^2 h^2/4+G h^3/3+h^4/8)A
                                      +h^3 B/6-h^4 K_epsilon A/24.
                                                               (C18)

Consequently the following alpha^4 difference is (Delta_z+1)W_2,
again with both zero rim traces. The k^2 epsilon^2 in K_epsilon has
NOT been dropped. Equations (C15)-(C18) use the actual epsilon-dependent
data on the same moving domain, so higher g/a Taylor terms and movement
of that domain do not escape the cancellation. The full fixed-frequency
relation in (C17) is exact, before any asymptotic expansion.

This settles the proposed coefficient comparison for this finite-contact
scale: a nonzero actual cap polynomial survives, and the full transition
has exactly its size and coefficient; their difference is a specified
characteristic multiple through the next terms and, by (C17), exactly.

## 6. What general finite contact does and does not give

The universal conclusions (C1)-(C10) and (C3)-(C4) require neither an
isolated exposed point nor coercive G_m. The power epsilon^(l+2) in
Section 4 DOES require its stated local scaling. A finite ordinary Taylor
order alone does not bound the diameter of the rescaled set {G<rho};
G_m can vanish in nonzero directions, or along a whole exposed curve.
No isotropic coefficient is asserted for those cases.

There is a corresponding exact anisotropic formula when the ACTUAL
geometry admits a compact weighted leading sublevel. To state its scope,
suppose in coordinates with carrier eta=e_1 that

    g(epsilon z_1,epsilon^w z_2)=epsilon^m G_epsilon(z),
    a(epsilon z_1,epsilon^w z_2)=epsilon^l A_epsilon(z),

with w>0, m>max(1,w), smooth bounded scaled data and compact regular
limiting sublevels. These are additional hypotheses, not consequences
claimed for every smooth finite-order contact. Put
alpha_1=epsilon^(m-1), alpha_2=epsilon^(m-w), beta=r_tau alpha_1.
The leading component power is epsilon^(l+1+w), and its exact
cap-minus-transition density is

    [alpha_1^2(Delta_1+1)+alpha_2^2 Delta_2] W_epsilon,
    W_epsilon=integral_G^rho exp(-beta v)V(z,v)dv.       (C19)

Here Delta_i means partial_(z_i)^2. To verify (C19), the scaled PDE is
V_vv+alpha_1^2 V_11+alpha_2^2 V_22+k^2 epsilon^(2m)V=0,
the conormal factor is 1+alpha_1^2 G_1^2+alpha_2^2 G_2^2, and
beta^2+k^2 epsilon^(2m)=alpha_1^2. The same variable-endpoint calculation
as (C3) proves the formula. Both traces of W_epsilon vanish on the full
rim, and exp(i z_1) annihilates the displayed operator. All coefficients
of each admitted weighted scaling thus have the same exact comparison.

For geometry not covered by a compact scaled sublevel, no tail is
silently discarded. For any smooth planar localization chi, the complete
additional contribution is, directly from (C3),

    integral chi(C_tau-T_tau) exp(i lambda eta.y)dy
      =integral W_tau[Delta chi+2i lambda eta.grad chi]
                                      exp(i lambda eta.y)dy.   (C20)

This includes any boundary or transition created by a shrinking chart.
It must accompany a local contact-polynomial estimate. It is not known
to be smaller merely because the exposed set has zero area.
