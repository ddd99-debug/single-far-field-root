# MAIN15 — an actual modulus of continuity for the original source response

2026-10-14. Main AUTHOR_UNVERIFIED. This is a positive regularity step
for the ORIGINAL a-weighted canonical source, not another source choice
or an assumed C1 improvement. Search of native facts/shared findings and
the complete N01/N02 carrying text found no carrying version of this
specific estimate; that search is not a novelty certification. All
original fields, both walls, resonances and source corrections remain.

## 1. The full positive amplitude measure has a uniform small-ball bound

Keep accepted a47's exact zero-extended amplitude rho and

 nu=(Delta+k^2)rho=a dx+sigma >=0,
 sigma=2|a_R|H2|R+|q|dS_-+|r|dS_+.

Both rho and its weak gradient are bounded and compactly supported.
Let M0=||rho||_infinity, M1=||grad rho||_infinity. Fix a nonnegative
smooth cutoff chi, equal1 on the unit ball and zero outside the ball
of radius2. At every x in R3 and 0<s<=1, test the FULL distributional
identity with chi((.-x)/s). Positivity and integration by parts give

 nu(B_s(x)) <= int chi((y-x)/s)dnu(y)
 =-int grad rho.grad[chi((.-x)/s)]+k^2 int rho chi((.-x)/s)
 <=C_chi(M1 s^2+k^2 M0 s^3) <=C0 s^2.              (1)

The sign of the first integral is not prescribed; its absolute bound
is used. This is uniform in the center, including all wall/critical
points. No regular-sheet parametrization or deletion of sigma occurs.
The positive submeasure a dx therefore satisfies the SAME bound.

For the actual canonical construction take the entire E, the a-weighted
conditional expectation P_a onto phase functions, and a minimizing
e_a in E. Its residual psi=(I-P_a)(p-e_a) is bounded by twice
||p-e_a||_infinity because conditional expectation is an L-infinity
contraction. The finite-dimensional image minimization exists without
assuming uniqueness of its representative. Keep f=a psi exactly.
Writing B=||psi||_infinity, its variation measure obeys

 |f|dx <= B a dx <= B nu,   int_Bs(x)|f|<=BC0 s^2.   (2)

This is stronger than mere L1/H^-1 entrance, but it does not make f
bounded. It uses positivity of the FULL amplitude distribution, not
a pointwise comparison a<=C which was never justified.

## 2. Direct small-scale potential bound

For the positive measure |f|dx, integration by shells gives

 int_(|x-y|<s) |f(y)|/|x-y| dy
 = |f|(B_s(x))/s+int_0^s |f|(B_t(x))/t^2 dt
 <=2BC0 s,  0<s<=1.                                (3)

There is no atom at x by(2); the integration formula follows first on
epsilon<|x-y|<s and then monotonically. Thus the Newton singularity
has a UNIFORM small contribution tending to zero. This explicit bound
is sometimes called a Kato small-scale bound; no external Kato theorem
or semigroup result is used here.

Let W=Phi_k*f with the actual outgoing fundamental kernel
Phi_k(z)=exp(ik|z|)/(4pi|z|). The integral is absolutely finite at
EVERY point. Its near part is controlled by(3); its far part by the
finite total mass and compact support. Thus W is bounded, with a
constant depending on the fixed original field, k and its support.

For points x,x' with h=|x-x'| sufficiently small, split into the union
of radius3h balls about the two points and its complement. The near
integral of either kernel is O(h) by(3). On the complement the ordinary
mean-value estimate gives

 |Phi_k(x-y)-Phi_k(x'-y)|
 <=C h (|x-y|^-2+k|x-y|^-1).                        (4)

Use dyadic shells 2^j h<|x-y|<=2^(j+1)h up to a fixed unit radius.
By(2), each shell contributes at most C h to the inverse-square term;
there are O(1+|log h|) shells. The inverse-distance term contributes
at most C h sum_j 2^j h=O(h). Beyond that radius the bounded kernel
derivative and total source mass contribute O(h). These bounds are
uniform in x and x' (the source is compact). Therefore

 |W(x)-W(x')| <=C h(1+|log h|).                     (5)

In particular W is C^(0,alpha) for every fixed 0<alpha<1. Equation(5)
does NOT bound its gradient: the absolute inverse-square gradient
integral is at the logarithmic threshold under(2). No C1 assertion is
made or restored.

## 3. The ACTUAL outgoing response, not the free potential alone

The original inner-zero outgoing response is

 v_a=W-K_-(Tr_- W),                                (6)

where K_- is the complete outgoing own-exterior Dirichlet solution
operator. Its H1 entrance follows from the already written weak source
construction (or the direct compact-kernel H^-1-to-H1 argument in the
whole sub47 audit); the correction in(6) is NOT removed. It solves the
homogeneous Helmholtz equation at every interior point of G_- and is
smooth on each compact subset of that open fluid by interior elliptic
regularity. Thus for every fixed K compactly contained in G_-,

 |v_a(x)-v_a(x')|<=C_K h(1+|log h|), x,x' in K.      (7)

The smooth correction's Lipschitz bound on a slightly larger compact
set is absorbed in C_K. This proves local continuity of the ORIGINAL
response throughout its lawful fluid, including all interior nodal
strata of U and a full neighborhood of Gamma_+: strict nesting puts
that complete outer wall a positive distance from Gamma_-.

Consequently its actual outer trace t is bounded and log-Lipschitz in
the inherited Euclidean wall distance. The ordinary continuous value
and the H1/2 trace agree. Its values on every compact interior regular
nodal patch likewise agree with the weak sigma trace from MAIN09.
No C1 bound near any node or any regularity through inner material is
claimed. This argument does not require a Schauder theorem at Gamma_-;
the actual zero inner trace remains the H1 trace in(6).

## 4. What this pays and what it does not

This pays pointwise interpretation of the SAME canonical Green moment
T_a(z)=v_a(z) on the complete outer wall without replacing f_a by f_mu.
It also pays continuity at actual interior nodes, which is useful when
testing full nodal/adjoint source identities. For example, if a separate
argument proved int_Gamma+|r||t|^2=0, then t=0 on the dense open set
r!=0 and continuity would extend it to all of Gamma_+. The integral's
vanishing is STILL unpaid. The estimate itself supplies only a fixed
upper norm, not zero, small-o regulator energy, or an opposite inner
plane return. It is compatible with either radiating or nonradiating
canonical response.

The entire sigma and both original q/r were essential to the positive
majorant(1); they were not discarded. Full E is used in the residual's
actual definition and retains all its compatibility conditions. The
physical source, unit plane, original geometry and outgoing correction
are unchanged. General N/X/CB/SC remain separately OPEN.
