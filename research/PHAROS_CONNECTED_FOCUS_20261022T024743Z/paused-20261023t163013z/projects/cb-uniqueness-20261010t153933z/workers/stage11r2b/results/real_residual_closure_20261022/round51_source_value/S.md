# R51 — Direct original-source balance on the ordinary two-wall annihilator

execution_backend: PHAROS. Worker stage11r2b.
AUTHOR_UNVERIFIED. One bounded source-identity/obstruction packet.
Plan 5adb4089295a8162. No fact_submit or native gate is authorized.
The implication "common ordinary annihilator => lambda(R)=0" remains OPEN.

## Frozen state and complete operators

Fix exactly the FIRST OUTPUT (D,B)=(D*,B_af) of accepted
fact_id ac6edaca56e3ddfa. The prescribed k>0, d in S², coefficient-one
p(x)=exp(ik d·x), finite design, positive h, complete physical source,
all three coefficients, load, Gram matrix, background and six roots
are unchanged. B is the actual moved outer body. Every wall, cavity,
mouth and channel is retained. Both materials are legal CB bodies,
closure(D) is compactly contained in B, and the full geometry lies
inside |x|<44/k.

Write Gamma=boundary D, Sigma=boundary B, G_E=R³\closure(E),
Omega=B\closure(D), and let nu on Gamma and N on Sigma point from
material into its own exterior. U=U_D=p+s_D and U_B=p+s_B are the
actual sound-soft total fields. Set q_D=partial_nu U, q_B=partial_N U_B,
tau=U|Sigma and w=U-U_B on G_B. Thus w=E_B^+tau is outgoing and

 R=Obs(U_B-U)=-Obs w,    F_R=F_B-F_D.

For an outgoing field f, FF4 is
f(r omega)=exp(ikr)F_f(omega)/(4 pi r)+O(r^-2).
Keep the exact real Hilbert master norm of ac6:

 X=H²({50/k<|x|<52/k};C) direct-sum H²(S²;C),

with all specified Cartesian derivatives and covariant sphere derivatives.
The outgoing/incoming exterior Dirichlet solvers E_E^± and the Green
kernel G_D^+ are the complete operators of native 9c6765dbbdd8695f;
(Delta+k²)G_D^+(.,y)=-delta_y. No bounded-shell inverse is used.
P_E,y=partial_nu_y G_E^+(.,y), O_Eg=Obs E_E^+g and
T_DB g=(E_D^+g)|Sigma.

For any bounded real lambda in X*, let
lambda_C(f)=lambda(f)-i lambda(if) and

 a_E(y)=conjugate(lambda_C(Obs P_E,y)),   eta=a_B,
 D_D=Re(q_D conjugate(a_D)),  D_B=Re(q_B conjugate(eta)).       (S1)

The complete ordinary derivative is
L(f_D,f_B)=O_D(q_D f_D)-O_B(q_B f_B), with f_D,f_B real smooth.
Thus lambda is a common ordinary annihilator exactly when D_D=D_B=0
on the entire respective walls. The full relation a_D=T_DB*eta is
mandatory. If eta is proposed separately it must also obey

 |integral_Sigma g conjugate(eta)|
       <= C ||O_Bg||_X for every smooth COMPLEX g.             (S2)

A free smooth phase density is not a substitute for this bound.

Define the actual outgoing transmission field

 z(x)=integral_Sigma G_D^+(x,y)conjugate(eta(y)) dS_y.          (S3)

It is zero on Gamma, continuous and locally H¹ across Sigma, with
partial_nu z=conjugate(a_D) and same-normal derivative jump
[partial_N z]_out-in=-conjugate(eta). Put F=F_z(-d). Then

 lambda(R)=-Re F,       F=integral_Sigma tau conjugate(eta).   (S4)

## Direct source tensor and the two transpose defects

For E=D or B let n_E be its material normal and Pi_E=I-n_E tensor n_E.
Let S_E be the shape operator D_t n_E on tangential vectors, extended
by zero on n_E, let H_E=trace(S_E), and define the REAL symmetric
ambient tensor

 C_E=S_E-H_E n_E tensor n_E.
 J_E(lambda)=Re(conjugate(a_E) grad_boundary E q_E).          (S5)

Here J_E is a real tangent vector; all expressions are undivided,
including at every conormal zero. Define
Sym(u,v)=u tensor v+v tensor u (with NO factor 1/2).
Vector norms are Euclidean and tensor norms are Frobenius; surface
L1 norms use the entire physical area measure.

Let Lambda_B^+ be the complete outgoing exterior DtN on Sigma and
g=Lambda_B^+tau. The ambient Hessian trace of the ACTUAL residual
field w is the tensor

 Hcal_B tau =
   Hess_Sigma tau + g S_B
   +Sym(N,grad_Sigma g-S_B grad_Sigma tau)
   -(H_B g+Delta_Sigma tau+k² tau) N tensor N.                (S6)

Tangential Hessians are extended by zero on N. Every DtN mode and
the actual physical area measure are retained. In particular

 trace(Hcal_B tau)=-k² tau.                                  (S7)

For EVERY bounded real lambda, not only an annihilator, one has

 k² lambda(R) d tensor d
 = integral_Sigma [C_B D_B+Sym(N,J_B)]
   -integral_Gamma [C_D D_D+Sym(nu,J_D)]
   +Re integral_Sigma conjugate(eta) Hcal_B tau.              (S8)

Each integral is an ambient tensor integral. The incident term in
this identity is precisely partial_i partial_j p=-k² d_i d_j p.
No other physical illumination, frequency or angular data is used.

Let t_D=d-(d·nu)nu and t_B=d-(d·N)N, and define the signed linear
source remainder

 C_lambda =
   2 integral_Sigma (d·N) t_B·J_B
   -2 integral_Gamma (d·nu) t_D·J_D
   +Re integral_Sigma conjugate(eta) d·(Hcal_B tau)d.          (S9)

Then the direct source-to-defect identity and estimate are

 k² lambda(R)
   =integral_Sigma (d·C_B d)D_B
    -integral_Gamma (d·C_D d)D_D+C_lambda,                    (S10)

 |lambda(R)-C_lambda/k²|
 <=k^-2 [||C_B||infinity ||D_B||L1(Sigma)
          +||C_D||infinity ||D_D||L1(Gamma)].                 (S11)

Consequently the requested common-kernel source cancellation is
EXACTLY the remaining signed assertion C_lambda=0 on D_D=D_B=0.
This packet does not establish that assertion. It does not estimate
C_lambda by the two transpose defects.

All three terms of C_lambda have finite fixed-state master bounds.
For example, if M_E,0=sup_y ||Obs P_E,y||_X, then

 |C_lambda| <= [
   2 M_B,0 ||grad_Sigma q_B||L1
  +2 M_D,0 ||grad_Gamma q_D||L1
  +M_B,0 ||Hcal_B tau||L1
 ] ||lambda||_X*.                                          (S12)

These are actual complete-source constants. They are not asserted
small, uniform in h, or controlled relatively by ||R||_X.
In particular no inward-continuation estimate for tau is inferred
from the exterior master observation norm.

## What survives the common phase equations

On any regular chart q_E!=0, D_E=0 implies locally
a_E=i b_E q_E with real b_E, and

 J_E=b_E Im(conjugate(q_E)grad q_E).                          (S13)

The phase condition does not set this current to zero. Formula (S5),
rather than a quotient, is used globally; no smooth b_B at the actual
moved-outer zeros is assumed.

There is an exact obstruction to turning (S8) into an extra scalar
conservation law by taking its trace. Both C_E and Sym(n_E,J_E) have
zero trace, whereas (S7) makes that trace just

 k² lambda(R)=-k² Re integral_Sigma tau conjugate(eta),

which is (S4) again. The five remaining tensor components constrain
the current/interface expression but supply no sign for its d,d
component. No assertion that they can never be useful is made.

There is an occupied check against discarding the currents even under
one phase equation. The paid inner optical dual ell_D, defined in P4,
has D_D=0 and J_D=Im(conjugate(q_D)grad q_D). Native edce part 3 gives

 -2 integral_Gamma (d·nu)t_D·J_D
   =2 gamma k² integral_S² [1-(d·omega)²]|F_D(omega)|²>0,     (S13a)

where gamma=k/(16pi²). Yet ell_D(R)=gamma||F_R||². Its outer
phase condition is not asserted. This actual single-wall check shows
why signed cancellation must be retained; it is not a common witness.

## Linear source pairing at nodal sets

This part concerns the original LINEAR source value; it does not
assert finite quadratic quotient energy for z.

Put R_s=45/k, K=G_D intersect {|x|<R_s}, S_s={|x|=R_s}, and let
T_s^+ be the complete outgoing sphere DtN. For epsilon>0 define

 A_epsilon=|U|²+epsilon², rho_epsilon=sqrt(A_epsilon),
 J_U=Im(conjugate(U)grad U),
 V_epsilon=k² epsilon²/A_epsilon
    +(|J_U|²+epsilon²|grad U|²)/A_epsilon²,
 m_epsilon=partial_r log(rho_epsilon)|S_s.

All products below are BILINEAR, without complex conjugation:

 F = integral_K [
      A_epsilon grad(U/rho_epsilon)·grad(z/rho_epsilon)
      -V_epsilon U z]
     +integral_S_s m_epsilon U z
     -integral_S_s U T_s^+(z|S_s)
   = integral_S_s z [partial_r p-T_s^+(p|S_s)].              (S14)

This holds for every epsilon>0. The last term includes the entire
original incident work. U is smooth through Sigma; z has one trace,
so the regularizer contributes no jump there. The physical jump in
(S3), and therefore the complete Sigma source in (S4), is retained.

There is no need to assume any quotient-energy entrance. The
regularizing divergence vector is

 B_epsilon=U z grad log rho_epsilon,
 |B_epsilon|<=|z||grad U|.                                  (S15)

It converges in every finite Lp(K) to B_0, defined off U=0 by
Uz Re(conjugate(U)grad U)/|U|² and assigned zero on U=0.
The source-density limit is retained distributionally as

 grad U·grad z-k²Uz-div B_0.                                 (S16)

No critical nodal stratum is dropped, and no global claim of separate
absolute integrability of the two unregularized weighted terms at
every critical zero is made.
The distribution statement uses compactly supported tests inside K.
The outer boundary terms remain in the finite-epsilon identity (S14);
no unproved exchange with a classical unregularized boundary flux
of B_0 is asserted.

On any compact regular rank-two zero arc of U separated from the
walls, both individual bilinear integrands in (S14) are, however,
uniformly locally integrable. In a fixed tubular chart of radius a
with its longitudinal support fixed, their absolute integrals over
transverse distance <a are each at most

 C (a+a²) ||lambda||_X*, uniformly for epsilon>0 sufficiently small. (S17)

The two terms converge in L1 on that tube as epsilon tends to zero.
The tubular flux of B_epsilon is O(a||lambda||), uniformly in epsilon.
Thus the LINEAR source calculation has no logarithmic coefficient on
these arcs, even when z has nonzero curve trace and the quadratic
energies of R50 diverge logarithmically. This is not cancellation
of a positive quadratic defect: the factor U changes the local order.

Such arcs are occupied in the present frozen state. Each certified
transverse zero of the unchanged q_D yields one by applying the
implicit function theorem to U(y,r)/r in its physical inner collar.
The argument is included in P; no R50 author result is a predecessor.

## Outcome and scope

The source value has been tied to the two complete transpose defects
by (S8)–(S11), with its remaining signed current/DtN term explicit.
Neither C_lambda=0 on the common kernel nor a legitimate common
lambda with C_lambda!=0 has been proved or constructed.

The local bilinear nodal calculation removes a need to prove
quadratic finite energy BEFORE posing the source question. It does
not remove the actual outer interface work, the original incident
work, or the nonlocal common-kernel equations.

No positivity on a full form domain, free phase, truncated operator,
scalar augmented-control compatibility, source reselection, or
R49 radial qualification is imported. Direct mathematical inputs are
native ac6edaca56e3ddfa, 9c6765dbbdd8695f and edce6d1507222d53 at the
scopes stated in P and the source ledger. All new claims remain AUTHOR.
