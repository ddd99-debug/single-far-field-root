# R50 whole author evidence — frozen ac6 first output

AUTHOR_UNVERIFIED. execution_backend: PHAROS. No fact_submit.
Plan 64e3542d6d39c197. Native sources and exact limits are recorded below.

<!-- BEGIN S.md -->

# R50 — The actual adjoint nodal trace behind the weighted phase energy

execution_backend: PHAROS. Worker stage11r2b, 2026-10-23 UTC.
AUTHOR_UNVERIFIED. One whole bounded candidate/diagnosis, no fact_submit.
Plan 64e3542d6d39c197. The ordinary kernel is not classified.

## Fixed physical state, domains, and admissible duals

Fix the actual FIRST OUTPUT (D,B)=(D*,B_af) supplied by accepted
ac6edaca56e3ddfa. All its finite rows, routes, six roots, positive h,
original load, complete Gram matrix, background and three coefficients
are frozen. D is unchanged during that executed first step. B is the
actual moved outer body, not the initial axisymmetric torus.

The prescribed k>0 and d in S² were fixed before either material, and
the only physical incident field is p(x)=exp(ik d·x), coefficient one.
Both materials are nonempty, bounded and path connected, with connected
complete smooth embedded one-sided boundaries and connected own
exteriors. Write Gamma=boundary D, Sigma=boundary B,
Omega=B\closure D, G_D=R³\closure D. Retain every cavity and channel.
The strict wall separation is positive. All geometry lies in |x|<44/k.
The material normals nu on Gamma and N on Sigma point into their own
fluids. Surface measures are physical area.

U=U_D=p+s_D, U_B=p+s_B are their actual complete sound-soft fields.
For any outgoing field w, FF4 means
w(r omega)=exp(ikr)F_w(omega)/(4 pi r)+O(r^-2).
Put q=partial_nu U, q_B=partial_N U_B,
tau=U|Sigma, Q=partial_N U|Sigma, and gamma=k/(16 pi²).
The unchanged real Hilbert observation space is

 X=H²({50/k<|x|<52/k};C) direct-sum H²(S²;C),

with exactly ac6's Cartesian/covariant derivative norms and full FF4.
Obs w=(w on the annulus,F_w), and R=Obs(U_B-U).

E_E^+ and E_E^- denote the complete outgoing and incoming exterior
Dirichlet solvers for E=D,B. G_D^+(x,y) is the outgoing Dirichlet Green
kernel, with (Delta+k²)G_D^+(.,y)=-delta_y; G_D^-=conjugate(G_D^+).
P_E,y=partial_nu_y G_E^+(.,y) is its physical-area Poisson column.
O_E g=Obs E_E^+g and T_DB g=(E_D^+g)|Sigma.

Take a bounded real lambda in X*, complexify it by
lambda_C(w)=lambda(w)-i lambda(iw), and define the full pullbacks

 a_E(y)=conjugate(lambda_C(Obs P_E,y)), eta=a_B.

They are smooth. Work modulo functionals zero on all outgoing
observations. A common ordinary annihilator means precisely

 Re(q conjugate(a_D))=0 on ALL Gamma,
 Re(q_B conjugate(eta))=0 on ALL Sigma.                         (A1)

The ordinary derivative is O_D(q f_D)-O_B(q_B f_B), with both f real.
No phase actuator is added. The two pullbacks obey a_D=T_DB* eta.
A candidate specified by eta alone must, separately, satisfy the
complete master bound

 |integral_Sigma g conjugate(eta)| <= C_lambda ||O_B g||_X
                   for every smooth complex g.                (A2)

No globally smooth multiplier eta/(i q_B) is imposed. At all other
inner zeros and at every actual moved-outer zero, (A1) is undivided.

## Whole author proposition

**1. Incoming transmission and the original residual.** Define

 v(x)=integral_Sigma G_D^-(x,y)eta(y)dS_y,  z=conjugate(v),
 zeta=z|Sigma,  S_eta=integral_Sigma eta zeta.

Here S_Sigma^-eta(x)=integral_Sigma
exp(-ik|x-y|)eta(y)/(4 pi |x-y|)dS_y is the free incoming layer.
Equivalently v=S_Sigma^-eta-E_D^-(Tr_Gamma S_Sigma^-eta).
This is the complete incoming problem, not an inverse on Omega.
The outgoing field z is H¹ locally, zero on Gamma, continuous across
Sigma, and

 (Delta+k²)z=-conjugate(eta) delta_Sigma,
 partial_nu z|Gamma=conjugate(a_D),
 [partial_N z]_out-in=-conjugate(eta).                          (A3)

Its exact physical identities are

 lambda(R)=-Re F_z(-d)
           =-Re integral_Sigma tau conjugate(eta)
           =-Re integral_Sigma q_B zeta,
 Im S_eta=gamma ||F_z||²_L2(S²).                               (A4)

They use the original p. A radiating z is a separating witness only
if (A1),(A2) hold and Re F_z(-d) is nonzero.

**2. A finite global energy with the full radiation boundary.** Set
R_s=45/k, K=G_D intersect {|x|<R_s}, S_s={|x|=R_s},
V={w in H¹(K;C):Tr_Gamma w=0}, and let T_s^+ be the COMPLETE
outgoing sphere DtN, with radial normal. For epsilon>0 put

 A_epsilon=|U|²+epsilon², rho_epsilon=sqrt(A_epsilon),
 J=Im(conjugate(U)grad U),
 V_epsilon=k² epsilon²/A_epsilon
       +(|J|²+epsilon²|grad U|²)/A_epsilon².

All these coefficients are actual fields on K; V_epsilon>=0.
Let m_epsilon=partial_r log(rho_epsilon)|S_s. For every w in V,
with phi=Tr_S_s w, the EXACT complex identity is

 Q_epsilon(w):=
 integral_K {A_epsilon|grad(w/rho_epsilon)|²
                         -V_epsilon|w|²}
 +integral_S_s m_epsilon |phi|²
 -integral_S_s conjugate(phi) T_s^+phi
 =
 integral_K (|grad w|²-k²|w|²)
 -integral_S_s conjugate(phi)T_s^+phi.                          (A5)

For H¹ tests, the integrals with T_s^+ mean the continuous
H^(-1/2),H^(1/2) sesquilinear trace pairing.

Thus the finite weighted form is independent of epsilon, with all
zeros and all outgoing harmonics retained. Applied to the actual
transmission field,

 Q_epsilon(z)=conjugate(S_eta),  for EVERY epsilon>0.            (A6)

In particular the imaginary part is -gamma||F_z||². Neither the
regularizer nor the positive potential supplies a new positive form.
The real part of this form is actually negative on a nonzero test
in the SAME physical K: the first Dirichlet eigenfunction of the
fluid ball {|x|<4/k}, extended by zero, has value
k²(pi²/16-1)||w||²<0. This ball lies in the original torus hole and
is disjoint from the unchanged D*. This test is not an annihilator.

**3. Actual nodal arcs and the first phase-multiplier obstruction.**
Choose ANY certified transverse zero y0 of q on the unchanged Gamma.
Such charts are occupied in ac6. In a sufficiently small Fermi chart
X_F(y,r)=Y(y)+r nu(Y(y)), r>=0, there is a unique smooth curve y=y(r),
y(0)=y0, such that for small r>0

 xi(r)=X_F(y(r),r) belongs to Omega, U(xi(r))=0,
 rank D(Re U,Im U)(xi(r))=2.                                  (A7)

In any fixed tangential coordinates, with Dq the real coordinate
Jacobian at y0 and Delta_Gamma the physical surface Laplacian,

 y(r)=y0+(r²/6)(Dq)^(-1)Delta_Gamma q(y0)+O(r³).               (A8)

For every common annihilator, the first UNDIVIDED equation of (A1)
implies a unique smooth real b near y0 with a_D=i b q.
Define the complex number

 c_lambda=grad_Gamma b(y0) dot grad_Gamma conjugate(q)(y0).

Then the SAME complete z of (A3), with no extra shell solution, satisfies

 z(xi(r))=(i r³/3)c_lambda+O(r^4 ||lambda||_X*).                (A9)

The implicit remainder constant depends on the frozen physical pair
and chosen chart, not on lambda. Since D_Gamma q(y0) has rank two,
c_lambda=0 if and only if grad_Gamma b(y0)=0.

For any compact subarc C of (A7) separated from Gamma and Sigma,
take a nonnegative smooth cutoff chi supported in a sufficiently
small tubular chart, whose longitudinal support is inside C and
with no other zero of U in its support. Define

 W_U= (|grad Re U|²+|grad Im U|²)
             /|grad Re U cross grad Im U|  on C,
 D_chi(lambda)=pi integral_C chi W_U |z|² d length.             (A10)

The actual local energy comparison in native 84ae5203b092dee7,
proof section 6, applies at its explicitly general local scope and gives

 integral chi A_epsilon|grad(z/rho_epsilon)|²
      =D_chi(lambda) log(1/epsilon)+O(||lambda||²),
 integral chi V_epsilon|z|²
      =D_chi(lambda) log(1/epsilon)+O(||lambda||²).             (A11)

Constants may depend on the fixed tube. No matching-pair hypothesis
from the canonical-source theorem of that fact is imported here.
The equality of the two logarithmic coefficients is not new; (A7)–(A9)
identify its previously unpaid physical value on this frozen adjoint.

More precisely let vartheta be a fixed nonzero nonnegative smooth
function compactly supported in (1,2), and choose chi_a_c supported in
a tube around xi((a_c,2a_c)) with chi_a_c(xi(r))=vartheta(r/a_c).
For small positive a_c, fixed BEFORE epsilon is varied, put

 W_0=(|grad_Gamma Re q(y0)|²+|grad_Gamma Im q(y0)|²)
                     /|det D_Gamma(Re q,Im q)(y0)|.

The determinant uses oriented orthonormal tangent coordinates; its
absolute value is coordinate independent. Then

 D_chi_a_c(lambda)
   =(pi W_0/9)|c_lambda|² a_c^7
                         integral_1^2 vartheta(t)t^6 dt
       +O(a_c^8 ||lambda||²).                               (A12)

If c_lambda is nonzero, some such actual tube has D_chi_a_c>0 and
both regularized energies diverge logarithmically. If a cutoff is
strictly positive along a compact regular arc, finite unregularized
local quotient energy requires z to vanish on that arc. Conversely,
if z vanishes along a slightly larger nodal arc containing the active
segment, smoothness makes that local energy finite.
Consequently a finite-energy entrance on each such collar
tube would force grad_Gamma b(y0)=0 at each certified zero.
It does not force b to be constant away from those points.

**4. Original-source expression, price, and an occupied failed shortcut.**
The coefficient in (A10) is exactly

 D_chi(lambda)=pi integral_C chi W_U
       |integral_Sigma G_D^+(xi,y)conjugate(eta(y))dS_y|²
          d length(xi),                                    (A13)

and 0<=D_chi(lambda)<=C_chi ||lambda||² with finite fixed-state
constant. Every kernel, wall density, and hidden-fluid contribution
is the original one. This is a quadratic nonnegative nodal source
moment; it is different from the signed forward value in (A4).

Bounded master-X representability alone does NOT force this moment
to vanish. There is an actual point x* in the observation annulus
and a unit complex c* such that the paid real dual

 lambda_*(w,F)=Re(c* w(x*))

has D_chi(lambda_*)>0 on an actual tube from (A7). Its norm is at
most the fixed local H² point-evaluation constant. Its full fields are

 eta_*(y)=conjugate(c* P_B,y(x*)),
 z_*(x)=c*G_D^+(x,x*) in Omega,
 z_*(x)=c*[G_D^+(x,x*)-G_B^+(x,x*)] in G_B.                   (A14)

The two observation-source poles cancel in the second line, so
(A3) and complete radiation are genuine. One can choose x*,c* so
that this dual VIOLATES the inner equation of (A1) at a regular
wall point. It is an explicit counterexample ONLY to the inference
"bounded master dual implies finite quotient energy", not a
common annihilator or a residual-separating witness.

## Exact unresolved physical term and scope

The new term is (A13), with its actual collar value (A9),(A12).
The common-kernel hypotheses have not been shown to force it to vanish,
nor has an admissible common-kernel lambda with nonzero value been
constructed. Even its vanishing on the displayed arcs would leave
the complete interface work S_eta and the forward value F_z(-d).
The weighted identity is exactly the original outgoing Helmholtz
form (A5); canceling equal logarithms gives no additional restriction.

Both (A1) equations and the original master bound (A2) remain mandatory.
No division at any moved-outer zero, initial-torus factorization, new
incident field, shell inverse, physical scale refinement, or R49
radial qualification has been introduced. No optical-only theorem,
additional common radiating witness, ordinary controllability theorem,
control price, invariant renewal, or exact CB pair is claimed.

Direct native carrying inputs are ac6edaca56e3ddfa,
9c6765dbbdd8695f, edce6d1507222d53, and the explicitly local comparison
in 84ae5203b092dee7 proof section 6. be009316fe50f7a8 is read for the
original seed provenance, not to change the ac6 frozen state.
All new claims in this packet remain AUTHOR_UNVERIFIED.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Complete R50 author proof and the precise stopping point

execution_backend: PHAROS. AUTHOR_UNVERIFIED, no gate authorized.
All steps below form one candidate. Helper72 and helper76 are credited
as advice, not cited as accepted premises. In particular this packet
does not assume the existence of a non-optical common annihilator.

## 1. Native scope and the fixed physical source

Use the first output in ac6edaca56e3ddfa, not an arbitrarily chosen
member of the same source family. Its statement (S11) leaves D* fixed
and moves the complete outer boundary. Proof sections 6–8 retain
the actual transverse inner q charts, all source rows, physical
aperture errors, all three coefficients, full Gram/load/background
and six roots. Section 7.1 also keeps the first-output residual
nonzero. The class is not asserted invariant at any later step.
None of these parameters is reselected here.

We use native 9c6765dbbdd8695f, proof Part I sections 0–3, at the
following precise scope. For each fixed smooth legal obstacle,
the complete outgoing sphere form is invertible on the actual
zero-wall H¹ space. All spherical harmonics occur; for every ell,

 (T_s^+)_ell=k (h_ell^(1))'(kR_s)/h_ell^(1)(kR_s),
 Im (T_s^+)_ell=1/[k R_s² |h_ell^(1)(kR_s)|²]>0.

The full exterior inverse, fixed-wall regularity, symmetric Green
kernel, physical-area Poisson representation and its differentiated
FF4 expansion are available. There is no inverse of an interior
or bounded-shell Dirichlet problem in this input. The native generic
transversality theorem is not applied to this specific D. Its actual
marked zeros are instead those retained by ac6.

Native edce6d1507222d53 part 1/proof section 2 supplies the original
source identity U_E=p-S_E q_E, the complete outgoing Green identities
and their FF4 normalization. Its exterior regularity, analyticity,
unique continuation and zero-far-field argument in proof section 0
apply to these complete connected exteriors. No matched-pair
hypothesis or translation-rotation conclusion from that fact is used.

We later use the general local comparison proved inside section 6 of
84ae5203b092dee7. It is explicitly stated there for a bounded
continuous H¹ function w with transverse modulus
O(t(1+|log t|)) near a regular rank-two zero arc of a smooth Helmholtz
field. It does not use the canonical source, matching, a shell
eigenspace or projection normal equations. Those global hypotheses
and conclusions of 84ae are not transported to the present pair.
Section 5 below checks the actual local inputs and equivalent potential.

## 2. Complete dual pullback and incoming transmission

The norm of the complexification lambda_C equals the real norm of
lambda: for a complex vector x,
|lambda_C(x)| is the supremum of |lambda(exp(i theta)x)| over theta.
Hence all differentiated Poisson observations give

 ||a_E||C^j <= M_E,j ||lambda||,                               (2.1)

where M_E,j is the supremum of the corresponding full X norms of
Poisson-column derivatives in a fixed finite wall atlas. They are
finite because the physical wall and master annulus are separated
and the whole FF4 kernel is smooth. This includes the angular H²
derivatives; it is not an L²-only dual formula.

For smooth complex g,

 lambda(O_Eg)=Re integral_boundary E g conjugate(a_E).        (2.2)

Exterior uniqueness gives O_D=O_B T_DB. Pairing (2.2) for every g
therefore proves a_D=T_DB*eta, specifically

 a_D(y)=integral_Sigma conjugate(P_D,y(x))eta(x)dS_x.          (2.3)

Ordinary real f_D and f_B are independently arbitrary smooth complete
wall velocities at this fixed state. The real fundamental lemma on
each compact wall makes their annihilation equivalent to (A1).
No point with q=0 or q_B=0 is removed.

If eta is proposed without lambda, (A2) is necessary. Conversely,
define a complex functional on Ran O_B by O_Bg mapped to
integral g conjugate(eta). O_B is injective by exterior uniqueness.
(A2) makes the definition continuous; extend to its closure and
then to the full complex Hilbert space X without increasing its
norm, and take its real part. This produces a bounded real lift
with the prescribed full density. Complex tests, not merely q_B
times real tests, are essential in this criterion.

For the eta actually obtained from lambda, the Green source

 v(x)=integral_Sigma conjugate(G_D^+(x,y))eta(y)dS_y           (2.4)

is the complete incoming layer. The Green construction in native9c
identifies (2.4) with S_Sigma^-eta minus the incoming D-exterior
correction of its whole Gamma trace. Thus it is defined on all G_D,
zero on Gamma and incoming outside a large sphere. Its source is
-eta delta_Sigma. The smooth-density layer is continuous and H¹
locally: in a flattened Sigma chart its near free-kernel integral
is bounded by C delta on a surface disk of radius delta, while
the absolute gradient integral at distance t from the surface is
at most C(1+|log |t||). The latter is locally square integrable.
The D-wall correction is smooth there by separation. These bounds,
and splitting off the small disk, prove continuity and H¹ directly.
Away from Sigma it is smooth by its homogeneous equation.
Distributional integration
across a wall gives the same-normal jump -eta. Differentiation at
the separated inner wall, followed by (2.3), gives partial_nu v=a_D.
Conjugating proves all of (A3).

In particular z is not a formally chosen solution on the shell.
There is no choice of a homogeneous shell eigenfunction added to it.
Any such ambiguity in an interior trace problem is removed by this
complete transmission construction. It does not remove a possible
shell eigenspace from the mathematics.

On G_B the actual difference U_B-U is outgoing, with trace -tau.
Equation (2.2) yields lambda(R)=-Re integral tau conjugate(eta).
The Green FF4 expansion at observation direction -d uses exactly
the original total field U_D(.;d):

 F_z(-d)=integral_Sigma U_D(y;d)conjugate(eta(y))dS_y
        =integral_Sigma tau conjugate(eta).                   (2.5)

There is no additional incident experiment. For the remaining
bilinear formula, z is outgoing on G_B. Write g=partial_N z there.
Its exterior representation gives

 F_z(-d)=integral_Sigma [partial_N p zeta-p g].

The two outgoing fields s_B and z have zero bilinear Wronskian
integral at infinity. On Sigma, s_B=-p and
partial_N s_B=q_B-partial_N p, so that

 integral_Sigma zeta(q_B-partial_N p)+p g=0.

It follows that F_z(-d)=integral q_B zeta. These are (A4)'s target
identities, with every physical wall/source retained.

Integrating the equation for z on K, or summing the shell and
outer-fluid equations with the jump from (A3), gives the full weak
source law

 a(z,w)=integral_Sigma conjugate(eta)conjugate(w)
       for every w in V,                                   (2.6)

where
a(z,w)=integral_K(grad z·grad conjugate(w)-k²z conjugate(w))
       -integral_S_s conjugate(w)T_s^+(z|S_s).
Taking w=z gives a(z,z)=conjugate(S_eta).
The outgoing sphere flux equals
Im integral_S_s conjugate(z)T_s^+z=gamma||F_z||²,
as follows either from the full harmonic series or from Green
between S_s and a distant sphere with the complete FF4 expansion.
The imaginary part of (2.6) is therefore Im S_eta=gamma||F_z||².

## 3. The strengthened finite global energy and its actual negative test

Let A=|U|²+epsilon² and rho=sqrt(A). The physical equation for U
gives

 Delta |U|²=2|grad U|²-2k²|U|²,
 |U|²|grad U|²-|Re(conjugate(U)grad U)|²=|J|².

Differentiating rho, and substituting these two identities, yields

 k²+Delta rho/rho
  =k²epsilon²/A+(|J|²+epsilon²|grad U|²)/A²=V_epsilon.        (3.1)

For smooth w vanishing on Gamma, direct expansion, without assuming
that w solves Helmholtz, gives

 A|grad(w/rho)|²-V_epsilon|w|²
 =|grad w|²-k²|w|²-div(|w|²grad log rho).                    (3.2)

All coefficients are smooth and bounded for each fixed epsilon>0
on the closure of the finite domain K. Integrate (3.2). Its inner
wall term is zero, its sphere term is
-integral_S_s |w|² m_epsilon. There is no Sigma term: U is smooth
across Sigma in its own exterior, and w has a single H¹ trace.
Smooth approximation in V proves the same identity for all w in V.
Adding the complete outgoing sphere form proves (A5) exactly.
Taking w=z and using (2.6) proves (A6).

This replaces the infinite-radius subtraction in helper72's
equation (13) with an exact finite-domain expression. It retains
every zero for epsilon>0 and also the full complex radiation term.
The same expansion with w conjugate(v) proves the corresponding
sesquilinear identity. The transformation is an exact rewrite of
the original outgoing form, not a newly coercive estimate.

There is a concrete actual-state test of its sign. The original
outer torus B0 has inner radial distance 24/k from the origin,
and D* is strictly inside B0 and remains unchanged. Hence
the complete ball H={|x|<4/k} is in G_D and inside K. Put r0=4/k
and w(x)=sin(pi |x|/r0)/|x| on H, with its smooth value pi/r0
at zero, and w=0 outside H. This lies in H_0¹(H), hence in V,
and has zero sphere trace. In H its real Helmholtz eigenvalue
is pi²/r0². Integration there gives

 Re Q_epsilon(w)
   =k²(pi²/16-1)||w||²<0,                                  (3.3)

since pi<4. The derivative jump at boundary H does not invalidate
the H¹ test. It does mean w is not a global homogeneous adjoint.
Thus (3.3) disproves full-space positivity for this actual geometry;
it does not disprove a separate estimate restricted to common
annihilators.

## 4. Actual nodal curve and cubic adjoint trace at a certified q zero

Fix one of the actual transverse zeros guaranteed in ac6 proof
sections 6 and 8. Its D, physical q and entire own exterior are
unchanged at the first output. Shrink a physical Fermi chart once
so its positive-r side lies in Omega and the tangential derivative
of q stays invertible near y0. Positive wall separation and the
fixed inner reach allow this, without changing either body.

For a zero-Dirichlet Helmholtz field u with conormal h, write the
Fermi Laplacian as
partial_r²+H(y,r)partial_r+Delta_Gamma_r.
At r=0, u=0, u_r=h and u_rr=-H_0 h.
Differentiate its equation once. The derivative of the tangential
operator applied to the zero trace is zero; the other terms give

 u_rrr=(H_0²-H_1-k²)h-Delta_Gamma h.

Consequently, in fixed tangential coordinates with bounded
differentiated remainders,

 u(y,r)=r h-(r²/2)H_0 h
     +(r³/6)[(H_0²-H_1-k²)h-Delta_Gamma h]+O(r^4).            (4.1)

All required derivatives are finite by the native fixed-body
regularity. This is a local equality for actual solutions.

Define Q_0(y,r)=U(X_F(y,r))/r for r>0 and extend it smoothly to r=0
by Q_0(y,r)=integral_0^1 partial_r U(X_F(y,tr))dt.
Then Q_0(y,0)=q(y). The real y derivative at (y0,0) is invertible.
The implicit function theorem, or the contraction using that fixed
inverse on a smaller disk, gives a unique smooth y(r) with
Q_0(y(r),r)=0 for small r>=0.
Expansion (4.1) gives y'(0)=0 and

 Dq(y0)y''(0)=Delta_Gamma q(y0)/3.

This proves (A8). At each positive r, the tangential derivative
of U is r D_y Q_0, of real rank two. Thus the curve is a regular
rank-two interior zero set, not an assumed nodal model. Its
normal-distance parameter is r, so it is embedded and does not
return to Gamma for r>0. On any compact positive-r segment there
is a tubular neighborhood having no other zero. We use only such
segments and make no claim on other global nodal strata.

We next obtain b WITHOUT dividing by a function that vanishes.
Use the local real coordinates (x,y)=(Re q,Im q).
Write a_D=u+i v_0. The first phase equation is xu+yv_0=0.
On y=0 it forces u(x,0)=0, including x=0 by continuity. Hence

 u(x,y)=y h(x,y),
 h(x,y)=integral_0^1 partial_y u(x,ty)dt.

Substitution and continuity give v_0=-x h. Therefore
a_D=i b q with b=-h real smooth. On the punctured chart it is
the unique real multiplier, which also proves uniqueness at zero.
The formula bounds every finite derivative of b by derivatives
of a_D and the fixed q-coordinate diffeomorphism. Thus for each j,

 ||b||C^j <= C_j ||lambda||.                                (4.2)

This argument is used only at the certified transverse inner zero.
No division rule for a higher-order or moved-outer zero follows.

Let v_0=i z in this paragraph only. In the inner collar it is an
actual homogeneous field with zero wall trace and conormal
b conjugate(q). Apply (4.1) to v_0 and to conjugate(U), and
subtract b(y)conjugate(U). The result is

 i z-b conjugate(U)
 =-(r³/6)[(Delta_Gamma b)conjugate(q)
               +2 grad_Gamma b·grad_Gamma conjugate(q)]
        +O(r^4||lambda||).                                 (4.3)

The uniform linear bound follows from (2.1),(2.3),(4.2) and the
separated Green-kernel derivative bounds on this collar.
At y=y(r), U=0 and q(y(r))=O(r²), while y(r)-y0=O(r²).
Equation (4.3) consequently gives

 i z(xi(r))=-(r³/3)c_lambda+O(r^4||lambda||),

which is (A9), including its sign and coefficient. In an
orthonormal tangent basis the map
v mapped to v·grad_Gamma conjugate(q) is a real invertible
two-by-two map because D_Gamma q has rank two. This proves
the last assertion about c_lambda.

## 5. The native logarithmic comparison and its actual coefficient

For a compact regular arc C just constructed, choose a smooth
orthonormal normal frame and write X_C(s,y)=xi(s)+N(s)y,
where s is arclength and y in R². Let D_C(s) be the real derivative
of (Re U,Im U) in the normal coordinates and G_C=D_C^t D_C.
It is positive definite. Derivatives along C of U vanish. Hence

 tr G_C=|grad Re U|²+|grad Im U|²,
 sqrt(det G_C)=|grad Re U cross grad Im U|.                  (5.1)

The general local calculation in fact84ae proof section 6 gives
both coefficients pi tr G_C/sqrt(det G_C) times the squared
curve trace of w. Its assumptions hold here: U is smooth and
homogeneous in this tube, with an actual regular zero arc, and z
is smooth, so is H¹, continuous and has the stronger transverse
modulus O(|y|). Its coefficient in our notation is precisely
(A10).

To check the potential rather than identify symbols by name,
fact84ae uses rho_0=|U|, mu=|J|²/rho_0² away from the arc and

 mu/(rho_0²+epsilon²)
 +epsilon²|grad rho_0|²/(rho_0²+epsilon²)²
 +k²epsilon²/(rho_0²+epsilon²).

The identity
rho_0²|grad U|²-rho_0²|grad rho_0|²=|J|²
shows that this is exactly V_epsilon in (3.1) off the arc.
The latter is smooth through the arc for epsilon>0 and supplies
the same integral there. Thus the general local comparison applies,
not the matched-pair canonical-source conclusion of that fact.

For clarity on the filled nodal core, the logarithm in that
comparison is the integral of t³/(t²+epsilon²)², not a
deleted-tube flux. Angular integration gives pi tr G_C/sqrt(det G_C).
Terms with epsilon²t/(t²+epsilon²)² have uniformly bounded
integral; first-order variations of the metric, field and smooth
z cost uniformly bounded remainders. The resulting cutoff identity

 E_epsilon^chi-P_epsilon^chi
 =integral chi(|grad z|²-k²|z|²)
      +integral |z|²grad chi·grad log rho_epsilon             (5.2)

has bounded right-hand side. In a regular tube the potentially
singular coefficient has size at most C/|y|, integrable against
the two-dimensional normal volume. This also verifies that a
smooth nonnegative tubular cutoff, including the chi_a_c below,
has the same local comparison.

Uniform bounds on z and its derivatives are linear in ||lambda||,
so both remainders in (A11) are bounded by C_chi||lambda||².
No lower bound on D_chi is asserted from this estimate.

We now evaluate the coefficient near its actual point of origin.
At xi(r), the Fermi tangential derivatives of U are
r D_Gamma q(y0)+O(r²). The derivative in the normal direction is
O(r²), as follows by differentiating U=r Q_0 at the zero and
using (4.1),(A8). Physical Fermi metrics differ from their
wall metrics by O(r). Therefore

 W_U(xi(r))=W_0+O(r),  |xi'(r)|=1+O(r²).                    (5.3)

The denominator in W_0 is strictly positive. In particular this
estimate does not divide by U or by q. Formula (A9) gives

 |z(xi(r))|²=(r^6/9)|c_lambda|²
                         +O(r^7||lambda||²).               (5.4)

Here |c_lambda|<=C||lambda|| by (4.2).
Substitute (5.3),(5.4) and r=a_c t in (A10), with
chi_a_c(xi(r))=vartheta(r/a_c). This proves (A12).
The positive physical parameter a_c is a distance in the fixed
collar, not the channel h and not a new geometry choice.
If c_lambda is nonzero, choose a_c so that the finite remainder
is less than half the strictly positive leading coefficient.
This proves existence of an actual tube with D_chi_a_c>0 for
that lambda. No uniform choice independent of its small coefficient
is claimed.

Off the arc, the limiting quotient gradient is well defined.
For smooth z with nonzero curve trace, its leading normal
gradient contribution is the positive logarithmic term just
computed, so the unregularized local energy is infinite.
Equivalently one can integrate on normal annuli epsilon<|y|<r0
and use (5.1); this uses no assumption of a limit of finite
regularized integrals. If z vanishes along the whole active
arc, then |z|<=C|y| and |grad z|<=C. Uniform transverse
invertibility gives rho_0 comparable to |y|, and expanding
rho_0²|grad(z/rho_0)|² bounds its integrand by a constant.
It is locally integrable. These arguments establish the stated
finite-energy necessity and sufficient zero-trace condition.

This is stronger than the regular-chart leakage expansion:
it computes the adjoint trace on an ACTUAL zero of U, where
division by U is unavailable. It is still conditional on the
actual common-kernel lambda; no such nonconstant lambda has
been manufactured by choosing b.

## 6. Complete source readback, finite costs, and the paid diagnostic

Equation (A13) is (A10) with the exact source formula (A3)
substituted. On a collar tube separated from Sigma put

 M_B=sup_y in Sigma ||Obs P_B,y||_X,
 M_G,j=max_{|alpha|<=j} sup_(x,y) in tube x Sigma
                                  |partial_x^alpha G_D^+(x,y)|.

Use fixed coordinate derivative norms up to Gamma when necessary.
These constants are finite by native9c. Direct integration gives

 ||eta||C0<=M_B||lambda||,
 ||z||C^j(tube)<=area(Sigma) M_G,j M_B||lambda||.             (6.1)

Multiplying the j=0 bound by the finite measure
pi chi W_U d length gives the claimed quadratic upper bound
on D_chi. Formula (4.2) adds the finite q-coordinate inverse
and its derivatives when a bound on c_lambda is needed.
These are fixed first-output constants. The potentially huge
inner inverse and small channel width are not dropped or declared
uniform; their effect is contained in the actual complete kernels.

There is also an undivided source-jet evaluation of c_lambda,
so b is not a freely assigned multiplier in (A9). Take an
orthonormal tangent basis e_1,e_2 at y0 and put
q_i=Dq(e_i), a_i=Da_D(e_i). Transversality gives q_i nonzero.
With covariant surface Hessians, the product a_D=i b q gives

 b_0=Im(sum_i conjugate(q_i)a_i)/sum_i |q_i|²,
 b_i=Re[(-i Hess a_D(e_i,e_i)
                   -b_0 Hess q(e_i,e_i))conjugate(q_i)]
                                      /(2|q_i|²),
 c_lambda=sum_i b_i conjugate(q_i).                         (6.1a)

The first formula follows from a_i=i b_0 q_i. For the second,
differentiate twice at q(y0)=0 to obtain
-i Hess a_D-b_0 Hess q=db tensor dq+dq tensor db.
All derivatives of a_D here are obtained by differentiating
the SAME separated integral (2.3). Thus (6.1a) evaluates the
first nodal coefficient directly from actual q jets and the
full eta source. Only the nonzero derivative vectors q_i,
not a vanishing conormal or a chosen phase branch, are divided.

To test the proposed automatic finite-energy entrance, fix an
interior point xi0 of one of the actual arcs. As a function of x
in G_D minus {xi0}, G_D^+(xi0,x) is analytic and not identically
zero on the observation annulus A. Otherwise analyticity and
connectedness of G_D minus one point in three dimensions would
force it to vanish up to its point singularity, contradicting
the fundamental-solution term of native9c's Green construction.
Removing a point does not disconnect this three-dimensional
open connected domain: any path may be rerouted in a small
ball around that point.

Choose also a regular wall point y1 with q(y1) nonzero. Such a
point exists, since identically zero Dirichlet and Neumann data
on the complete wall would force U=0 in G_D, contrary to its
unit incident plane and outgoing scattered part. The Poisson
column P_D,y1 is not zero on an open annulus: native9c Part I
section 3 proves nonvanishing of the column for every y1, and
its homogeneous continuation makes vanishing on A impossible.
Thus the two analytic functions

 G_D^+(xi0,x),  P_D,y1(x)

are simultaneously nonzero for some x* in A. Each nonzero set
is open and dense there. Choose |c*|=1 so that
Re(c* q(y1) P_D,y1(x*)) is strictly positive.

Evaluation w mapped to w(x*) is continuous on H²(A): take a
fixed ball compactly inside A about x*, apply a smooth cutoff,
extend to R³, and use the Fourier estimate
integral_R3 (1+|xi|²)^(-2)d xi<infinity.
It gives a finite constant C_ev,x* and hence
||lambda_*||<=C_ev,x*. This uses an existing master component,
not additional near-field data.

The pullbacks of this particular lambda_* are exactly
conjugate(c* P_E,y(x*)). The piecewise field in (A14) has zero
Gamma trace, continuous Sigma trace and jump
-c* P_B,y(x*)=-conjugate(eta_*).
In G_B its two identical fundamental poles at x* cancel.
It is otherwise outgoing and homogeneous, and therefore is
the unique complete field from (A3). On Omega,
z_*(xi0)=c*G_D^+(xi0,x*) is nonzero. Continuity gives a compact
subarc and cutoff with D_chi(lambda_*)>0, so (A11) diverges.

At y1,
Re(q(y1)conjugate(a_D,*(y1)))
  =Re(c* q(y1)P_D,y1(x*))>0.                                (6.2)

This proves explicitly that the diagnostic is OUTSIDE the
common annihilator class. It refutes only the shortcut from
bounded observational price to finite weighted energy, even
on this same physical pair. It neither refutes a possible
common-kernel cancellation nor supplies a physical separator.
The Green pole is a mathematical observation dual source; no
new physical incident field has entered any direct problem.

## 7. Two direct attempts and their exact limits

First attempt: use the complete real weighted form to obtain
positivity and force optical form. Equations (A5),(A6) show that
the form is exactly the original outgoing Helmholtz form for
every regulator. The actual central-hole test (3.3) excludes
positivity on its full H¹ domain. This leaves a potentially
different theorem on the restricted common-kernel domain;
no such coercivity or phase continuation estimate was proved.

Second attempt: justify epsilon to zero by master-dual
regularity, then use a finite quotient energy to remove the
phase current. Equations (A9)–(A13) show the exact extra nodal
source moment that has to vanish. The paid diagnostic (A14),
with explicit failed phase test (6.2), disproves regularity
alone as a justification. On the COMMON kernel its value is
still undetermined. Failure of a proof step is not evidence
that a common-kernel witness exists.

The two undivided boundary conditions do not turn S_eta into
the original residual pairing. On a regular outer chart one
may write eta=i b_B q_B with real b_B, obtaining locally

 Im integral eta zeta=Re integral b_B q_B zeta,
 lambda(R)'s contribution=-Re integral q_B zeta.

The multiplier b_B is not removable and need not have a fixed
sign. At actual outer zeros we retain the original expressions,
not these divided local coordinates. The finite global formula
uses S_eta on the ENTIRE Sigma. Its shell-only real boundary
term is exactly

 Re integral_Sigma conjugate(zeta)
                  (Lambda_B^+zeta+conjugate(eta))
  -integral_Sigma |zeta|²
              Re(conjugate(tau)Q)/(|tau|²+epsilon²),

where Q=q_B+Lambda_B^+tau. Replacing Q by q_B or specifying
zeta freely would change the physical problem.

The optical candidate with a_D=i c q on an open patch has
z=-i c conjugate(U) throughout the connected shell by zero
Cauchy data and unique continuation. Thus its actual nodal
moment is zero, consistent with (A9), but it passes the outer
equation only when its actual outer pullback does so. No R49
qualified radial moment test has been applied to the frozen
ac6 pair. Vanishing of c_lambda at the finitely many marked
zeros alone also does not make b constant on a patch.

The nodal and residual quantities can also be distinguished
on a paid actual test. Define the usual inner optical functional
ell_D(w,F)=Im F(d)-2gamma Re integral F conjugate(F_D).
Point evaluation on the unchanged H²(S²) and Cauchy--Schwarz
give ||ell_D||<=C_ev+2gamma||F_D||L2. Native edce's Green
identity gives a_D=i q and hence the zero nodal trace just
described. Its same original-source optical law gives

 ell_D(R)=gamma||F_B-F_D||²>0.                               (7.1)

Strict positivity follows from ac6's nonzero first-output
residual and complete outgoing Rellich uniqueness. Its outer
annihilator test is not asserted. Thus even zero nodal moment
plus a paid inner-phase dual is not, by itself, a target
compatibility theorem; the remaining full outer equation is
essential on this exact state.

## 8. Exact output of this round

The author theorem supplies an occupied actual nodal geometry,
the complete cubic phase-to-nodal-trace identity, and its
explicit complete-source logarithmic energy coefficient on
the same frozen first output. It also retains the finite
global DtN identity and the original residual/radiation laws.
The concrete unresolved physical term is (A13), equivalently
the actual trace of the complete adjoint on those nodal arcs,
with (A9) giving its first wall jet.

Neither all-common-kernel cancellation of that term nor a
non-optical admissible lambda with Re F_z(-d) nonzero has been
proved. If the nodal moment vanished, further current/interface
information would still be required for a classification.
The original ordinary controllability and exact CB problems
therefore remain open. No fact_submit, mathematical computation,
new actor, Goal operation, geometry mutation or successor round
was performed.

<!-- END P.md -->

<!-- BEGIN SOURCE_PARAMETER_COST_LEDGER.md -->

# R50 source, parameter, domain and cost ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

## Direction and exact reading scope

TASK.md was read at entry and again after the main derivation. The
specific R50 prohibition of fact_submit, actors, Goal actions,
mathematical computation and automatic successor controls this round.
The assignment is the SAME ac6 actual first output. R49's new
radial qualification is not transferred to it.

Read completely: project PROBLEM.md; activation PARALLEL24_COMMON.md;
activation INTERFACE.md; the pinned PHAROS_LONG_TERM_TASK.md, lines
1–140 and 141–251; its READING_LEDGER.json. Read OPERATOR.md lines
1–40 and expert_guidance/GUIDANCE.md current controlling opening
through line 70. Historical bulk is not credited as newly read.
SOURCE_INDEX.md lines 1–75 were read for provenance and scope;
the inventory is not a claim of reading all listed facts.

All three supplied activation advice files were read completely:
NONCONSTANT_PHASE_ADJOINT_ADVICE.md, ORDINARY_ANNIHILATOR_CLASSIFICATION_ADVICE.md,
MASTER_DUAL_LIFT_ADVICE.md. Their exact full bodies were copied into
sources/. They are ADVICE, not predecessors. Helper72's global identity,
local phase leakage and explicit boundary/radiation terms are credited.
Helper76's master-lift criterion is reconstructed in P2.
Linked private helper snapshots/ledgers were not read; no inherited
personal-reading credit is claimed.

Own local notes/events and R49 S/source ledger were recalled.
Indexed GM search/get recovered R49 5fb96e13946b0efa, its obstacle
ddec1ae40b22e54c, main receipts 6a761be6dc8cd123 and
4d6961b1be32dea0. These are orientation, not mathematical bricks.

Fact search preceded the new subgoal and located native84ae's
already established regular-vortex logarithm. It is explicitly
credited and used at its independently stated local scope.
The new mathematical point is the frozen physical boundary-zero
arc and cubic adjoint trace, not rediscovery of that logarithm.
Other search hits with matched-pair or critical-divisor hypotheses
were not adopted.

## Native inputs personally read

| Native fact | Fresh reading in this round | Exact use and excluded upgrade |
|---|---|---|
| ac6edaca56e3ddfa | Entire statement; proof sections 6–8, lines 558–833, with the immediately preceding cost paragraph | Actual first-output (D*,B_af), unchanged D/roots/source, marked transverse q charts, positive separation, original observer, nonzero residual. No later invariant return or refinements. |
| 9c6765dbbdd8695f | Entire statement; complete proof Part I sections 0–3, lines 163–499 | Complete outgoing/incoming inverse, sphere DtN with all modes, smooth kernels, correct physical-area Poisson, reciprocal FF4 source, nonzero Poisson column. No generic perturbation of this seed. |
| edce6d1507222d53 | Statement part 1 and original definitions; proof section 0 in full and section 2 in full | Original unit-p source, Green/FF4 identities, complete uniqueness and source conventions. Rotation results and matched-pair exclusions unused. |
| 84ae5203b092dee7 | Statement recovered in the indexed search; proof section 6 in full, lines 377–448 | Its explicitly general LOCAL comparison for a regular nodal arc and an H¹ continuous field with the stated transverse modulus. Current z is smooth; potential equality checked in P5. No canonical source, eigenspace, matched pair, or normal-equation consequence imported. |
| be009316fe50f7a8 | Entire statement, full proof retrieved but not newly read | Source provenance and consistency only. Occupancy of the frozen marked zero is read directly from ac6. No radial rerouting or new h choice. |

Full native fact_get objects for 9c/edce/ac6/be009 were saved as JSON
and separate S/P text. The complete native84ae S/P were also saved.
Fresh retrieval does not imply personal review of every proof line.
Native fact status, not historical AUTHOR headers inside accepted
manuscripts, establishes their acceptance.

No new external theorem is cited as a black box. Literature embedded
in the accepted proofs was not freshly read or relabeled as a direct
external premise. The differentiations, implicit-curve calculation,
source-jet formulas and point-dual test are internal to this author
proof. external_refs.json is empty.

## Quantifier and parameter order

1. Freeze precisely the ac6 first output, its k,d,p, finite even n,
   positive h, all channels/rows/roots, both complete physical fields,
   X, and every actual source operator. No initial source choice occurs.
2. Fix R_s=45/k. This encloses the unchanged entire geometry and lies
   strictly inside the observation annulus. Its exact DtN is not a new
   measurement or boundary condition on an interior shell.
3. Choose a certified transverse inner q zero and a smaller physical
   collar contained in Omega. The q-coordinate inverse, finite C^j
   bounds and positive rank margin depend on this fixed state.
4. Consider a bounded master dual lambda. For the phase conclusion it
   must satisfy BOTH complete undivided equations. No existence or
   normalization of a non-optical one is assumed.
5. Construct its unique complete incoming v and outgoing z from its
   forced eta. The inner multiplier is obtained from the product
   equation; it is not selected independently.
6. The implicit nodal arc is determined by U alone, before lambda.
   Fix a compact positive-distance segment and tubular cutoff before
   sending the analytic regulator epsilon to zero.
7. The optional a_c tending to zero samples distances along this fixed
   arc, not the physical channel h or a geometric deformation. To
   certify a positive coefficient when c_lambda is nonzero, a_c may
   depend on that lambda's coefficient-to-norm ratio. No uniform
   lower bound or common a_c for all nonzero lambda is asserted.
8. The point-dual diagnostic chooses a separate x* and unit c* in the
   existing observation annulus. Its source is an observation adjoint,
   not a replacement physical incident field. It explicitly fails
   the inner annihilator test.

## Domains and operators retained

| Object | Paid domain | What is not assumed |
|---|---|---|
| Incoming layer v | Entire G_D, with incoming correction and full wall Gamma | No inverse or nonresonance of Omega |
| Outgoing z | Entire G_D, H¹ across Sigma, exact wall source and jump | No arbitrary Cauchy continuation or free shell mode |
| T_s^+ | H^(1/2)(S_s) to H^(-1/2)(S_s), all spherical harmonics | No angular cutoff or real replacement |
| Q_epsilon | Whole zero-Gamma H¹(K), epsilon>0 | No unproved division through U=0 |
| Local b | Only a certified transverse inner q zero chart | No global smooth outer multiplier; no higher-order zero division |
| D_chi | Actual regular interior zero arc and true G_D^+ source | No assumed value or sign of c_lambda |
| Master lift | Original annular H² plus full FF4 H² | No replacement by boundary dual continuity |

The outer interface always uses Q=q_B+Lambda_B^+tau and the actual
zeta. Both incoming/outgoing radiation signs and full original
forward evaluation -d in the z formula are retained.

## Costs

| Quantity | Fixed-state bound | Limitation |
|---|---|---|
| Pullbacks a_E | M_E,j ||lambda||, full differentiated Poisson X kernels | Constants depend on complete geometry/inverse |
| Collar z | area(Sigma) M_G,j M_B ||lambda|| | Collar separated from Sigma; no h uniformity |
| Inner b and c_lambda | Fixed q-coordinate inverse and finite derivative constants times ||lambda|| | Rank margin is physical; cannot divide by q itself |
| Nodal coefficient | D_chi<=C_chi||lambda||², exact formula (A13) | Upper bound only; its common-kernel value is unpaid |
| Local logarithm remainder | O_chi(||lambda||²), epsilon uniformly small | Cutoff fixed before epsilon; constants may grow as collar distance shrinks |
| Point diagnostic | ||lambda_*||<=C_ev,x* from H²(A) | It is explicitly not a common annihilator |
| Optical comparison | ||ell_D||<=C_ev+2gamma||F_D||L2 | Its actual outer test remains separate |
| Full weighted form | Exact equality to original outgoing form, all epsilon>0 | No new coercivity; full-domain negative test is not a kernel element |

No control inverse, physical motion cost, source renewal estimate,
cross-design bound or lower radiation price is claimed.

## Restrictions

No fact_submit, verifier retry, mathematical computation, new actor,
Goal operation, external message/publication, geometry change, frozen
packet change or automatic successor. Documentary copying, text
serialization, comparisons and SHA-256 hashing are not mathematical
computations. No other worker's private memory or unrelated project
was accessed.

<!-- END SOURCE_PARAMETER_COST_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# R50 author self-audit

AUTHOR_UNVERIFIED. This is not independent review or native acceptance.

- Frozen-state check: the statement is the ac6 FIRST OUTPUT, not the
  newly qualified R49 radial member. The inner material stays fixed.
- Actual source check: q, q_B, G_D, eta and a_D are the complete
  physical quantities. Original plane/load/Gram/background and all
  three source coefficients are not substituted.
- Master check: lambda is bounded in original X, a_D=T_DB*eta;
  a smooth candidate eta must separately meet (A2).
- Zero check: only certified rank-two inner zeros admit smooth b.
  All other zeros keep the undivided product equations. The moved
  outer wall is never treated as axisymmetric.
- Transmission check: source and derivative jump are
  -conjugate(eta); the conormal at Gamma is conjugate(a_D).
  No shell Dirichlet inverse or dropped resonant mode occurs.
- Radiation check: a(z,z)=conjugate(S_eta), Im S_eta is positive
  gamma||F_z||², and lambda(R)=-Re F_z(-d). No zero-forward
  value or nonradiation is assumed.
- Energy check: the finite-sphere correction in (A5) makes the
  weighted form EXACTLY the original form for each epsilon.
  The actual negative H¹ test is explicitly not an adjoint.
- Collar check: U/r has invertible real tangential derivative at
  the actual zero; y'(0)=0 and y''(0)=(Dq)^(-1)Delta q/3.
  Subtracting b conjugate(U) from i z yields the cubic coefficient
  with sign +i/3 in z. No quotient by U is evaluated on its zero.
- Logarithm check: native84ae's explicitly general local lemma is
  used at its read scope, with equivalent potential and smooth z.
  The known logarithmic coefficient is not claimed as new.
- Price check: local bounds are fixed-state and linear/quadratic
  in ||lambda||. There is no claimed h-uniform inverse or positive
  lower bound on the new nodal moment.
- Counterexample check: the paid point dual is constructed on the
  SAME state and fails the inner phase test at a specified regular
  point. It refutes regularity-to-finite-energy only.
- Optical check: ell_D has zero nodal moment and positive residual
  pairing, but its outer phase equation is not assumed or evaluated.
- Outcome check: no common non-optical radiating lambda has been
  produced; no optical-only or ordinary controllability theorem
  follows. The concrete unresolved term is (A13).

Two direct arguments were screened: global positivity fails on
the full physical form domain; automatic finite-energy entrance
fails even for a paid master dual. Neither diagnostic refutes a
future theorem restricted to the common ordinary kernel.

<!-- END SELF_AUDIT.md -->
