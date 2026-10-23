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
