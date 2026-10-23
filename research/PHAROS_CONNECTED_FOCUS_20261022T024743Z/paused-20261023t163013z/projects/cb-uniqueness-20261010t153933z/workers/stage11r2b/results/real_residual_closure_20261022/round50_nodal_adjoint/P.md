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
