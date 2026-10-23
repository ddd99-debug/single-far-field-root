# R51 whole AUTHOR evidence — direct source on the frozen first output

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Plan 5adb4089295a8162.
No native submission. Common-kernel source cancellation remains OPEN.

<!-- BEGIN S.md -->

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

<!-- END S.md -->

<!-- BEGIN P.md -->

# R51 complete author derivation and failed closure tests

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This is one whole proof attempt on the fixed actual first output.
Its conclusion is the source balance and the precise remaining term,
not the requested zero-source theorem.

## 1. Accepted inputs and actual master pullback

Native fact_id ac6edaca56e3ddfa supplies exactly (D*,B_af), the complete
original physics and master X, positive separation, unchanged actual
inner transverse q charts, and nonzero first-output residual. Its
proof §§6–7 gives these properties at the executed state. We do not
invoke a generic perturbation, an invariant next return, or a new
qualification of n,h,delta.

Native fact_id 9c6765dbbdd8695f, proof Part I §§0–2, gives the complete
outgoing exterior inverse, fixed-wall smooth regularity, outgoing
sphere DtN with all harmonics, symmetric Dirichlet Green function,
physical-area Poisson formula and its differentiated FF4 expansion.
Its real-frequency inverse is on the complete exterior truncated by
an exact outgoing sphere map. It is not an inverse of Omega.

Native fact_id edce6d1507222d53, proof §0 and §2, gives the original
unit-plane source convention and complete Green/FF4 identities.
Only its one-obstacle scopes are used. No equal-data pair is assumed.
The strict one-obstacle current identity in native edce statement
part 3 is additionally used only for the optical scope check in P4.

For a complex-linear functional lambda_C obtained from a bounded real
lambda, its norm equals ||lambda||: rotate any complex vector to make
lambda_C of it real. The smooth separated Poisson observations give

 ||a_E||C^j <= M_E,j ||lambda||,                             (1.1)

where M_E,j is the supremum of the full X norms of derivatives of the
Poisson columns in a fixed finite wall atlas. This keeps every annular
and spherical derivative in X. The same physical-area representation
gives lambda(O_Eg)=Re integral g conjugate(a_E).

Exterior uniqueness gives O_D=O_B T_DB, hence a_D=T_DB*eta. In full,

 a_D(y)=integral_Sigma conjugate(P_D,y(x)) eta(x) dS_x.        (1.2)

The ordinary real tests on the two walls are independent, so the real
fundamental lemma gives exactly D_D=D_B=0. Nothing is divided at a
zero. The master criterion (S2) is necessary by rotating arbitrary
complex g in this pairing. Conversely, the functional
O_Bg -> integral g conjugate(eta) is bounded precisely under (S2);
O_B is injective, and bounded extension to its closed range followed
by complex Hahn–Banach gives a full master lift. Its real part is the
required real functional. This is only a criterion, not a way to
declare that a chosen phase density passes it.

The source integral (S3) is the free outgoing single layer minus
its complete zero-Gamma exterior correction. Smooth separated
kernels give its inner conormal conjugate(a_D). At Sigma, the free
layer is continuous and has derivative jump -conjugate(eta), while
the correction is smooth there. The source equation therefore is

 (Delta+k²)z=-conjugate(eta) delta_Sigma.                     (1.3)

Local H¹ and continuity also follow directly from the integrable
surface Newton kernel: its gradient at distance t is bounded by a
constant times 1+|log|t||, which is square integrable in normal t.
The complete density is smooth; piecewise boundary regularity gives
smooth one-sided traces. Thus z is bounded on the closed finite K.
More explicitly, M_layer=sup_(x in K) integral_Sigma |G_D^+(x,y)|dS_y
is finite: its surface 1/|x-y| singularity is uniformly integrable
and the separated D-wall correction is smooth. Hence
||z||Linfinity(K)<=M_layer M_B,0 ||lambda||. This includes the
whole fixed inverse through the actual Green kernel.

On G_B, U_B-U=-E_B^+tau, so lambda(R)=-Re integral tau conjugate(eta).
Native9c's reciprocal Green far-field kernel at direction -d is
U_D(y;d), the SAME prescribed unit plane response. Applying it under
the separated complete layer integral gives (S4). No extra physical
data is used. This reconstructs the needed R50 source convention
internally; the R50 author packet is credited, not cited as a fact.

## 2. A complete Green identity for differentiated original U

For any smooth homogeneous Helmholtz field W on G_D whose incident
part is c p, with c complex constant and W-cp outgoing, Green's
second identity on the complete K gives

 integral_Sigma W conjugate(eta)
   -integral_Gamma W conjugate(a_D)=c F_z(-d).               (2.1)

To check every sign, the distributional left side of Green applied
as W Lz-z LW is -integral_Sigma W conjugate(eta). The Gamma boundary
term is -integral_Gamma W conjugate(a_D), because the outward fluid
normal there is -nu and z=0. The sphere term is

 integral_S_s [W partial_r z-z partial_r W]=-c F_z(-d).

Indeed the outgoing-outgoing bilinear flux is zero on every enclosing
sphere: its limit at infinity is zero, and the shell Green identity
makes it independent of radius. The remaining plane contribution is
minus the FF4 value at -d by the original-plane representation.
This proves (2.1). The calculation can equivalently be made separately
in Omega and K\closure B. The two internal fluxes sum to
integral_Sigma W conjugate(eta); no internal fluid is discarded.

Now take W=partial_i partial_j U. The differentiated Helmholtz
equation holds throughout the actual G_D, all boundary derivatives
exist, and its incident part is -k² d_i d_j p. Derivatives of s_D are
outgoing by the full smooth compact-surface Green representation in
native edce §0/§2. Equation (2.1) therefore yields

 integral_Sigma conjugate(eta) Hess U
    -integral_Gamma conjugate(a_D) Hess U
       =-k² F_z(-d) d tensor d.                             (2.2)

This identity is bilinear before taking its real part. In particular
the sign in (S8) follows from lambda(R)=-Re F_z(-d).

Taking only one derivative instead produces ik d_i F_z(-d).
For a REAL transpose equation its real part therefore controls an
imaginary source component. Multiplying that real annihilation
condition by i is invalid. Passing to the second derivative removes
this elementary obstruction, but introduces the currents below.

## 3. Full wall Hessians and the residual DtN

Let u be any smooth Helmholtz field on one side of a smooth complete
surface with material normal n, surface value t and normal value h.
Differentiating u along two tangent directions gives

 (Hess u)_TT=Hess_surface t+h S.

The sign is fixed by S(v)=D_v n: a sphere with outward normal has
positive S, and the tangential Hessian of a radial u is h S.
Differentiating n·grad u=h tangentially gives

 (Hess u)_(n,T)=grad_surface h-S grad_surface t.

Finally the normal decomposition of the Laplacian gives

 (Hess u)_(n,n)=-H h-Delta_surface t-k²t.                    (3.1)

These three identities determine the ambient symmetric tensor.
For a zero-wall total field t=0 and h=q_E, they reduce to

 Hess U_E=q_E C_E+Sym(n_E,grad q_E).                         (3.2)

Multiplying by conjugate(a_E) and taking real parts gives precisely
C_E D_E+Sym(n_E,J_E). This uses the scalar physical conormal, not a
density with transported area.

On the complete actual outer wall U=U_B+w, and w is already defined
on its entire own exterior G_B. No continuation through the material
B is needed. Its traces are t=tau and h=Lambda_B^+tau. Substitution
in (3.1) is (S6), including its mixed curvature term, full normal
second derivative, and -k²tau term. Taking a tensor trace gives
(S7); deleting the mass or curvature terms would spoil that check.

Substitute (3.2) on both walls and (S6) on Sigma into (2.2), then
take real parts. This proves (S8). Contraction with d tensor d
proves (S9)–(S10). The curvature tensors are real, so Holder's
inequality gives (S11).

The same contraction and (1.1) give (S12), since |d|=1 and
|n_E·d|, |Pi_E d|<=1. The actual g and Hcal_B tau are smooth by
the complete exterior regularity theorem. Thus the displayed
constant is finite on this fixed instance. No observation-to-deep-
trace inequality, much less a uniform inverse across h or moving
states, has been inserted.

This supplies the desired explicit source balance with the two
transpose defects. It does not supply a defect-only estimate:
C_lambda is a further signed LINEAR functional of the same master
dual, not an error known to tend to zero.

## 4. The attempted cancellation and its exact failure

On a regular conormal chart, D_E=0 means a_E=i b_E q_E with b_E real.
Then conjugate(a_E)=-i b_E conjugate(q_E), and taking a real part
in (S5) gives (S13). There is no implication that this is zero.

At a certified transverse zero, q=x+iy can be used as two real
surface coordinates. Writing a=u+iv, the equation xu+yv=0 gives
u=yh and v=-xh with h smooth, hence a=i(-h)q. This local argument
does not provide any additional cancellation of b grad(q).
It is not applied to other inner zeros or to the moved outer zeros.
The global undivided J_E in (S5) makes all cases well-defined.

The tensor trace test is exact rather than heuristic:
trace C_E=H_E-H_E=0, and n_E·J_E=0. Therefore the trace of (S8)
is solely trace of the residual Hessian term and is (S4) again.
In particular one cannot set the trace of the residual term to
zero under the label "outgoing": its exact value is -k²tau.
The traceless components of (S8) constrain a combination of the
two currents and the nonlocal residual Hessian; they have not
been proved to force its remaining d,d component to vanish.

A concrete, already available physical countercheck prevents
overstating what a single phase equation or nonsingular source form
does. Define the bounded optical functional

 ell_D(w,F_w)=Im F_w(d)
      -2 gamma Re integral_S² F_w conjugate(F_D),
 gamma=k/(16pi²).                                          (4.1)

Point evaluation is continuous in H²(S²), and the second term is
bounded by Cauchy--Schwarz. Native edce part 1/proof §2 gives
O_D*ell_D=i q_D. Its inner defect is zero and its current is the
actual Im(conjugate(q_D)grad q_D). The same native original optical
law Im F_E(d)=gamma||F_E||² gives

 ell_D(R)=gamma||F_B-F_D||²>0.                              (4.2)

Strict positivity follows from ac6's nonzero residual and complete
outgoing Rellich uniqueness. Its outer defect is NOT assumed zero.
This is a reused actual single-wall scope check, not a common
annihilator and not a new counterexample to the requested theorem.

There is also a precise current check on this same test. Native edce
part 3, applied to the complete single obstacle D with origin zero,
states

 -(1/k) integral_Gamma (d·nu)
     Im(conjugate(q_D)t_D·grad q_D)
   =gamma k integral_S² [1-(d·omega)²]|F_D(omega)|²>0.

Since J_D is exactly this optical current, multiplication by 2k
proves (S13a). Thus the inner current contribution is strictly
positive although the inner defect vanishes. The outer current and
full residual Hessian must be retained even on this elementary paid
test. Neither the strict identity nor (4.2) establishes its second
phase equation.

Indeed the shell field of ell_D is -i conjugate(U), by zero Cauchy
data on Gamma and continuation through the connected shell. It
vanishes on all its U-zero arcs. Thus even the strongest nodal
cancellation displayed by this paid test does not imply the target
value is zero without the actual second wall equation.

The shell connectedness used here follows from the retained topology:
a path in the connected G_D from any shell component to infinity
first reaches the connected inner collar of Sigma before leaving B.
That collar is disjoint from closure(D) by positive separation.

The other R50 paid point-dual test likewise fails the inner equation
explicitly. It cannot be repaired by freely prescribing a phase
multiplier, since (1.2) and (S2) are still independent obligations.
No genuine common-kernel counterexample was found in this round.

## 5. The linear source form, without a quadratic-energy assumption

The source weak equation (1.3), tested bilinearly against U on K,
gives

 integral_K (grad U·grad z-k²Uz)
   -integral_S_s U T_s^+z
     =integral_Sigma tau conjugate(eta)=F.                  (5.1)

It is legitimate to test by U on this finite domain: U is smooth,
vanishes on Gamma, and no radiation condition is imposed on the
test. The outgoing condition remains exactly on z through T_s^+.

Since U is homogeneous on K, integration in the other direction
and the bilinear transpose symmetry of the complete sphere DtN
give

 F=integral_S_s z(partial_r U-T_s^+U)
  =integral_S_s z(partial_r p-T_s^+p).                      (5.2)

This is the retained source flux at the outer sphere, not zero.

The regularized expression in (S14) is only a source specialization
of the R50 identity; the general ground-state transform is not being
claimed again as a new result. For completeness, its needed local
bilinear expansion is

 A grad(U/rho)·grad(z/rho)-V Uz
   =grad U·grad z-k²Uz-div(Uz grad log rho),                 (5.3)

where V=k²+Delta rho/rho. The coefficient agrees with (S14) because
Delta|U|²=2|grad U|²-2k²|U|² and
|U|²|grad U|²-|Re(conjugate(U)grad U)|²=|J_U|².
Equation (5.3) follows by expanding the two gradients and using
Delta log rho=Delta rho/rho-|grad log rho|².

At Gamma the divergence flux vanishes since U=z=0. At Sigma,
U, grad U and z have matching values, so B_epsilon has matching
normal flux; internal terms cancel without deleting the source
jump of z. At S_s its flux is m_epsilon Uz. Integrating (5.3)
and applying (5.1) gives (S14) for each epsilon.

Most importantly for this round, this B_epsilon has the bound

 |Uz Re(conjugate(U)grad U)/A|
  <= |z||grad U| |U|²/(|U|²+epsilon²)
  <= |z||grad U|.                                         (5.4)

The dominating function is bounded on the finite K. Pointwise
convergence, including the stipulated zero value at U=0, therefore
gives Lp convergence for every finite p. Passing in (5.3) in the
sense of distributions proves (S16). The divergence is retained;
the argument does not replace a critical nodal set by zero work.
The sphere flux can also be passed by dominated convergence in its
finite surface measure. This is enough for the full regularized
source equality, without claiming separate global integrability
of every term at all possible critical zeros.
The distributional limit is tested compactly inside K. At the outer
boundary we retain the finite-epsilon terms in (S14); in particular
we do not identify their limit with an unproved classical normal
trace of B_0. Any boundary-layer contribution in the volume
expression remains paid by that exact finite-epsilon identity.

## 6. Why the actual regular nodal arcs carry no linear logarithm

First verify occupancy without using R50 as a predecessor.
At any certified transverse q_D zero y0, write physical Fermi
coordinates (y,r), r>=0. Since U(y,0)=0,

 U(y,r)/r=integral_0^1 partial_r U(y,tr) dt

extends smoothly to r=0 with value q_D(y). Its real tangential
Jacobian at (y0,0) is invertible. The implicit function theorem
therefore gives a curve y(r) for all sufficiently small positive
r with U(y(r),r)=0. Its tangential real Jacobian equals r times
an invertible matrix, so each positive-r point is a regular
rank-two zero of U. Positive wall separation places a sufficiently
short curve inside Omega. Fix a compact segment with r>0 and a
slightly larger segment before selecting a tube. No limit of the
physical h or wall separation has occurred.

In a fixed tubular chart X(s,y), y in R², the zero arc is y=0.
Uniform transversality gives constants c,C>0 such that

 c|y|<=|U(X(s,y))|<=C|y|,

and all first derivatives of U and first two chart derivatives are
bounded. The complete separated Green source (S3) gives

 ||z||C¹(tube)<=C_tube ||lambda||.                           (6.1)

Write r=|y| and rho=sqrt(|U|²+epsilon²). The elementary bounds

 |grad(U/rho)|<=2|grad U|/rho,
 |grad(z/rho)|<=|grad z|/rho+|z||grad U|/rho²

give

 |A grad(U/rho)·grad(z/rho)|
 <=2|grad U||grad z|+2|z||grad U|²/rho.                     (6.2)

The inequality |J_U|²<=|U|²|grad U|² similarly gives

 |V Uz|<=k²|Uz|+|z||grad U|²/rho.                           (6.3)

Since rho>=c r for r>0, both right sides are bounded by
C||lambda||(1+1/r). The tubular Jacobian is bounded above and
below, and transverse measure is r dr dtheta. Integrating from
0 to a proves (S17). This majorant is independent of epsilon
and integrable, so dominated convergence also proves L1
convergence of the individual terms on the fixed tube.

Finally (5.4) bounds B_epsilon on the tube boundary independently
of epsilon. Its lateral area is O(a), and its two end areas are
O(a²), proving the stated flux bound. If a cutoff is used, its
fixed derivatives are included in C_tube. Limits may be taken
first in epsilon and then in the analytic tube radius a; neither
is a geometric deformation.

Thus these arcs contribute no logarithm to the LINEAR source
formula even if z|arc is nonzero. For comparison, the quadratic
quantity in R50 has a term comparable to |z|²/r², whose normal
integral is logarithmic. Here the U factor changes it to at most
|z|/r. This comparison explains why the two questions differ;
we neither reuse the quadratic logarithmic coefficient as a
linear numerator nor assert that its common-kernel value vanishes.

## 7. Two closure attempts and the stopping point

Attempt A was to obtain a real source from original-plane
differential symmetries. One derivative has the wrong scalar
phase for a real transpose; two derivatives give (S8) exactly.
The surviving signed currents and Hcal_B tau are the obstruction.
Their tensor trace reproduces the original source equation.
Neither a defect-only bound on C_lambda nor an actual nonzero
common-kernel C_lambda was obtained.

Attempt B was to use a source-polarized identity to pay for the
nodal truncation. The linear pairing is now justified locally
without a quadratic-energy hypothesis, and all other strata
remain in the distributional divergence. Its exact value is
still the nonzero-in-general incident work (5.2). The optical
test (4.1)–(4.2) confirms that nodal regularity alone cannot
remove that term. The missing second wall information cannot
be replaced by this limit operation.

A targeted external search was used only to check for a ready
ordinary-real density theorem. The primary paper read is Cheng,
Dong and Zhao, arXiv:2607.02180v1, §2.1 and §3, especially
Theorem 4 and its proof. Its equivalent-data operator holds a
regularized density on an auxiliary homothetic surface and uses
a complex adjoint/full vector field condition plus an interior
Neumann nonresonance hypothesis. That is not the two scalar real
phase equations above. No conclusion from that theorem is used.
The source ledger records the primary read and failed PDF
download; no claim about the absence of other literature follows.

The precise next mathematical obligation is to prove a signed
cancellation or a defect-controlled bound for the full C_lambda
in (S9) on the actual bounded-lift domain, OR to exhibit one
actual bounded lift satisfying both phase equations with nonzero
C_lambda. The new identity by itself is not an independent
cancellation estimate. Repeating its trace, taking more weighted
energy limits, or using an arbitrary b_E will not supply that
obligation. The direct source route remains uncertain.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# R51 result — direct source identity; cancellation remains unresolved

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No native submission.

The full S.md/P.md packet works on the SAME actual ac6 first output,
with both ordinary real phase equations, the forced two-wall transfer
and the original bounded master-X lift.

The source-specific calculation is the complete tensor identity (S8).
Its d,d contraction says

 k² lambda(R) =
   integral_Sigma (d·C_B d)D_B
  -integral_Gamma (d·C_D d)D_D + C_lambda,

where D_D and D_B are the two exact transpose defects. C_lambda is
the signed sum of the two undivided conormal-current integrals and
the complete moved-outer residual Hessian/DtN pairing in (S9).
All its fixed-state constants are explicit and finite, with no
claim that they are small or source-relative.

On the common kernel this is k²lambda(R)=C_lambda. We did NOT prove
C_lambda=0 or bound it solely by the defects. Its tensor trace
returns the original source identity, so trace-taking is not a new
compatibility theorem. No actual common dual with nonzero source
was constructed.

There is a useful source-specific nodal distinction. On every actual
regular interior nodal arc, the LINEAR bilinear source form has
uniformly integrable terms and no logarithmic defect: its tubular
mass is O(a||lambda||). This requires no vanishing of z on the arc
and no finite quadratic quotient energy. The full finite-sphere
source identity retains both the original incident work and Sigma
jump. All other nodal strata remain in an explicit distributional
divergence, not a deleted-set argument.

The paid inner optical dual is an occupied scope check:
D_D=0, its inner directional current contribution is strictly
positive by native edce, and ell_D(R)=gamma||F_R||²>0. Its outer
phase equation is not granted. This is neither a new common
annihilator nor an obstruction to the original target.

Route worth continuing: uncertain. The direct-source question is
still sharper than a global phase classification, but the present
differential identities and nodal limiting argument have reached
their exact limit. The next step needs an independent SIGNED estimate
for the complete C_lambda on the actual nonlocal bounded-lift domain,
or an admissible common dual for which that value is nonzero.
Repeating the tensor trace or the quadratic Picone argument adds no
constraint.

All new conclusions are author work. No fact_submit, new actor, Goal
operation, mathematical computation, source/geometry change, private
memory write, external message or automatic successor occurred.


<!-- END RESULT.md -->

<!-- BEGIN SOURCE_PARAMETER_COST_LEDGER.md -->

# R51 source, domain, cost, quantifier and reading ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

## Current direction and recall

Read TASK.md at entry. It assigns one bounded direct-source probe on
the same ac6 first output and explicitly prohibits a gate, actors,
Goal operations, automatic successor and private memory. Those
specific restrictions control this round. The ordinary kernel is
not replaced by the augmented scalar compatibility.

Freshly read: current project PROBLEM.md; current activation
PARALLEL24_COMMON.md including its 12:58 acceptance/single-gate
correction; complete current INTERFACE.md; OPERATOR.md controlling
opening (displayed through line 100); expert_guidance/GUIDANCE.md
current controlling opening through line 100 and do-not-cite section
392–425. Historical readings are not inherited as personal review.

The pinned PHAROS_LONG_TERM_TASK.md was retrieved in full. Its first
display was collectively truncated around §§3.3–4.1; the relevant
111–170 segment was separately read and 90–115 is recorded as a
supplementary read before publication. SOURCE_INDEX.md 1–75 and
the entire READING_LEDGER.json were read for provenance. This does
not claim review of every listed fact or paper.

R50 S.md/P.md, RESULT.md, source/parameter ledger, SELF_AUDIT.md and
ROUND_REPORT.md were read. The initially truncated P3–P5 passage
was subsequently displayed completely in bounded reads. R50
WHOLE_EVIDENCE repeats those bodies; no reading credit for private
helper files or every archived JSON receipt is claimed.

The R50 copies of ORDINARY_ANNIHILATOR_CLASSIFICATION_ADVICE.md
and MASTER_DUAL_LIFT_ADVICE.md were read fully. They are advice.
In particular the former's initial-axisymmetric outer-zero formula
is not transferred to the actual moved B in this round. R50's
NONCONSTANT_PHASE_ADJOINT_ADVICE is credited through its whole
consumer; it is not a newly read or accepted source this round.

Indexed GM search/get recovered R50 whole b70513fe265f81dd,
obstacle a38b752767d63462, natural a96638ca85a9038b and the main
control direction 6cfbeecefe018eb2. Additional indexed searches
located related ordinary, critical-support and augmented-current
failures. Their summaries were orientation, not mathematical bricks.
No private memory or shared jsonl scan was used.

## Native facts and exact scope

Fresh fact_get(with_proof=true) returned complete native objects for
ac6edaca56e3ddfa, 9c6765dbbdd8695f, edce6d1507222d53. Native objects
and full separate S/P strings are saved under sources/. This fresh
native retrieval, not historical AUTHOR headings in their accepted
manuscripts, establishes input membership.

| Native fact | Personally read this round | Mathematical use |
|---|---|---|
| ac6edaca56e3ddfa | Complete S; P §§6–7, lines 558–709 | Exactly the frozen first output, unchanged inner source/charts, full original X, nonzero residual and full physical state. No invariant next return or radial reselection. |
| 9c6765dbbdd8695f | P Part I §§0–2, lines 163–414, and opening §3 through 445 | Complete exterior inverse, all-mode sphere DtN, fixed-wall smoothness, differentiated physical-area Poisson and Green/FF4 reciprocity. No generic perturbation or bounded-shell inverse. The S was refreshed but not separately credited as a complete fresh personal read. |
| edce6d1507222d53 | S lines 1–125 (parts 1–4); P §0 lines 1–110 and §2 lines 240–366 | Original one-obstacle source and optical identities, differentiated Green expansions, complete outgoing uniqueness, and strict directional current identity at statement part 3. No matching-pair conclusion. |

R50's actual nodal-arc occupancy is reconstructed briefly from ac6's
transverse zero and native regularity inside the present proof.
Its cubic adjoint trace is not needed or reproved. Native84ae's
quadratic logarithmic coefficient is credited as prior context;
it is not a direct premise of the new linear L1 estimate. No
external theorem is used as a black box; external_refs.json is [].

## External search and exact failure to transfer

The search-math-results workflow was used after indexed recall.
Matlas first returned unrelated quad-curl/Green/shape-perturbation
hits; an exact-title follow-up returned an unrelated tomography
result. No applicability or absence-of-literature inference is
drawn from these weak searches.

A web fallback led to the primary paper:
Zhiyong Cheng, Heping Dong and Lu Zhao, "A highly efficient iterative
approach for inverse acoustic obstacle scattering problems in three
dimensions", arXiv:2607.02180v1, 2026.
Primary: https://arxiv.org/html/2607.02180v1
Version check: https://arxiv.org/abs/2607.02180
Read §2.1 definitions and §3 Theorems 3–4/proofs, especially HTML
lines 109–158 and 248–313. Its fixed-density homothetic equivalent
operator, full complex-vector adjoint and interior Neumann
nonresonance do not provide the two real phase conditions here.

The primary abstract page lists only v1 and a journal reference.
No journal correction was relied upon. Known exact PDF/text paths
were checked in shared literature and this worker downloads.
Direct PDF download attempts from arxiv.org and export.arxiv.org
both failed with curl SSL_ERROR_SYSCALL (exit 35). The primary
HTML was successfully read; no local full PDF or text copy is
claimed. This retrieval limit has no effect on the native-only
mathematical proof. No outside theorem is cited as a premise.

## Quantifier order

1. Freeze the exact ac6 output, all physical parameters, roots,
   operators, source coefficients and original observation norm.
2. Fix complete physical charts and normals. Define C_E from the
   actual walls and Hcal_B from the actual full exterior DtN.
3. Let lambda range over bounded real X*; define BOTH densities
   through its full Poisson pullbacks. Nothing is chosen separately.
4. Derive the source tensor for every such lambda. Only then impose
   both undivided D_E=0 to identify the missing C_lambda cancellation.
5. For the source form choose the already permitted sphere 45/k.
   Epsilon is an analytic regulator, not a physical scale.
6. For the local L1 assertion, select an actual positive-distance
   regular nodal segment and a larger segment, then fix the tube.
   Constants depend on its transversality/clearances and charts.
   Epsilon tends to zero before any optional shrinking of its tube
   radius a. Neither operation moves a body or changes h.
7. The optical dual is a separate occupied single-wall scope check.
   It is never substituted for a common-kernel witness.

## Costs and domains

| Quantity | Actual finite bound or definition | Excluded inference |
|---|---|---|
| a_E and derivatives | M_E,j times the dual norm, from full differentiated Poisson X norms | No boundary-only lift or L2 observer replacement |
| z near an interior nodal tube | area(Sigma) times separated Green C¹ norm times M_B,0 times the dual norm | No uniform-in-h propagation |
| z on all finite K | M_layer M_B,0 times the dual norm, M_layer=sup_x integral_Sigma abs(G_D^+(x,y))dS_y, finite by surface-kernel integrability | No omitted singular layer or inverse dependence |
| eta proposed independently | Supremum in (S2) over all complex traces | Smoothness or a prescribed real phase alone is insufficient |
| C_E | Actual shape operator minus mean-curvature normal tensor | No old-torus value at moved B |
| Hcal_B tau | Complete exterior Hessian trace of E_B^+tau, formula (S6) | No free boundary value; tau is actual U_D trace |
| C_lambda | Explicit (S12) with q gradients and actual Hcal_B tau | No smallness, useful relative target bound or defect-only control |
| Source bilinear nodal terms | C(a+a²) times the dual norm, for a fixed regular arc | No claim of finite quadratic quotient energy |
| Global epsilon limit | Lp bounded B_epsilon and distributional divergence | No global removal of critical nodal strata |
| Optical dual | norm(ell_D)<=C_ev+2gamma norm_L2(F_D) | Its outer phase equation remains unproved |

All fixed inverse/channel/geometry dependence remains in the actual
complete kernels and DtN. In particular ||tau|| or ||Hcal_B tau||
cannot be bounded by ||R||_X by an unproved inward continuation.
The bound (S12) is an honest upper bound, not a lower obstruction.

## Execution and preservation

Native tools used: fact_search, fact_get, gm_search, gm_get, gm_add.
The available pharos CLI does not expose a version through
"pharos --version": it returned the command parser's required-cmd
error (exit 2). No version number is invented. The actual backend
throughout is PHAROS.

Text editing, source snapshots, comparisons and SHA-256 bindings
are documentary operations. No mathematical computation was needed
or run. No bare Python or pharos compute, credentials, new account,
actor, Goal mutation, gate, external message, geometry mutation,
protected-file edit or private memory write occurred. Old packets
remain intact; their selected original hashes are checked again
before natural return.

<!-- END SOURCE_PARAMETER_COST_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# R51 author self-audit

AUTHOR_UNVERIFIED. This is an author check, not independent review
or a verifier verdict.

- Same ac6 first output, full original source, fixed positive scale,
  actual moved outer B and full X retained.
- Lambda is real and bounded; lambda_C is its actual complexification.
  a_D=T_DB*eta and the complex-trace master bound are mandatory.
- Ordinary transpose signs are (D_D,-D_B); no augmented phase column.
- Green source is -conjugate(eta), inner conormal is conjugate(a_D),
  and lambda(R)=-Re F_z(-d).
- In (2.1) the fluid normal on Gamma is -nu and plane sphere flux
  is -c F_z(-d). This fixes the tensor sign.
- Hess U_E=q_E(S_E-H_E n_E n_E)+Sym(n_E,grad q_E).
  Curvature sign checked against a radial field on a sphere.
- Hcal_B tau retains tangent Hessian, curvature, mixed derivative,
  normal derivative, mass, and ALL outgoing DtN modes.
- Trace Hcal_B tau=-k²tau. The tensor trace gives the old source
  identity, so no new conservation law is claimed from it.
- D_E=0 leaves J_E=b_E Im(conjugate(q_E)grad q_E) on regular charts;
  all global formulas are undivided.
- The optical current check is an actual bounded master dual and
  uses the native strict current identity. Only its inner phase
  equation is imposed; it is not a common witness.
- The source form is bilinear, not a positive quadratic energy.
  Its U factor lowers the regular-nodal singular order to 1/r.
- B_epsilon has an epsilon-independent pointwise bound; the complete
  distributional divergence remains at other critical zero sets.
- Sigma jump and original outer sphere incident work are retained.
  No radiation term or internal fluid component is suppressed.
- Costs are fixed-state only. No target-relative inward trace
  estimate is assumed from X.
- The external density theorem is a failed applicability check,
  not a theorem used in this proof.
- No actual nonzero common annihilator and no zero-source theorem
  have been obtained. The signed C_lambda condition is still open.
- No fact_submit, mathematical compute, actors, Goal, geometry/source
  reselection, private memory or automatic successor.


<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "stage11r2b",
  "round": "R51",
  "status": "AUTHOR_UNVERIFIED_SOURCE_BALANCE_OPEN",
  "plan_id": "5adb4089295a8162",
  "fixed_state": "ac6edaca56e3ddfa FIRST OUTPUT (D*,B_af)",
  "new_author_results": [
    "complete original-source tensor balance and its undivided transpose-defect contraction",
    "explicit retained signed conormal-current/full residual-DtN remainder",
    "uniform local L1 linear source pairing at actual regular nodal arcs without finite quadratic energy"
  ],
  "question_settled": false,
  "common_kernel_zero_source": false,
  "admissible_nonzero_common_witness": false,
  "remaining": "C_lambda=0 on the actual simultaneous ordinary kernel with a bounded master-X lift, or a genuine witness violating it.",
  "route_worth_continuing": "uncertain",
  "native_predecessors": [
    "ac6edaca56e3ddfa",
    "9c6765dbbdd8695f",
    "edce6d1507222d53"
  ],
  "new_fact_ids": [],
  "fact_submit_called": false,
  "computation_used": false,
  "new_actors": false,
  "goal_actions": false,
  "private_memory": false,
  "automatic_successor": false
}


<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  AC6["Native ac6: exact frozen first output"] --> A["R51 whole AUTHOR source packet"]
  N9["Native 9c: full inverse / Poisson / Green"] --> A
  ED["Native edce: source / FF4 / strict current"] --> A
  R50["R50 AUTHOR: prior diagnosis, not predecessor"] -. recall .-> A
  A --> T["Complete source tensor + retained C_lambda"]
  A --> N["Linear nodal L1 limit; full source work retained"]
  T --> O["OPEN: C_lambda vanishes on actual common kernel?"]
  N --> O
  O --> Q["Original ordinary compatibility remains unresolved"]


<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN external_refs.json -->

[]


<!-- END external_refs.json -->
