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
