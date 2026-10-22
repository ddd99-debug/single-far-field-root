# Full spatial response of the canonical source

Stage 20261014T075449Z, author N, round01. AUTHOR_UNVERIFIED.
This is one continuing author manuscript. No native verification is
authorized in this author round. No result here is a fact-graph predecessor.
General N/X/CB/SC remain OPEN.

The purpose is to compute spatial information discarded by the earlier
phase/level projection. The first new object is the explicit complete-wall
conormal defect for a transverse change of a mathematical test direction.
The second is its full variable-vector stress extension. The original
source is never changed to a convenient test source.

## 1. Original geometry, conventions, and accepted scope

Fix k>0 and d in S^2, and p(x)=exp(ik d.x), with coefficient one. Let
closure(D_-) be compactly contained in D_+. Each original material is
nonempty, bounded and path connected, each complete boundary Gamma_-,
Gamma_+ is connected, C-infinity, embedded and one-sided, and each own
exterior G_j=R^3 minus closure(D_j) is connected. Assume equality of
the original complete complex far fields in the convention

    s_j(R omega)=exp(ikR) P_far(omega)/(4pi R)+O(R^-2).

Let Omega=D_+ minus closure(D_-), L=Delta+k^2, and U=U_-=p+s_-.
The accepted original-pair conclusions of fact ccec61f8b1a236b2 give
U=U_+ on G_+, U=0 on BOTH complete walls, and smoothness on the closed
shell. Put q=partial_nu- U and r=partial_nu+ U. Both nu_j point out
of the corresponding material; the shell normals are -nu_- and nu_+.
Fact a47c11bc04d476f2 gives the exact source and amplitude formulas

    U=p-S_-q,
    S_-q(x)=integral_Gamma- Phi_k(x-y)q(y)dS_y,
    Phi_k(z)=exp(ik|z|)/(4pi|z|), L Phi_k=-delta_0,       (1.1)

    L rho_tilde=a dx+mu_0,
    rho=|U|, beta=Im(dU/U), a=rho|beta|^2 off Z={U=0},
    mu_0=2|a_R|H^2|R+|q|dS_Gamma-+|r|dS_Gamma+,
    integral a+mu_0(R^3)=k^2 integral_Omega rho,
    integral a>0.                                      (1.2)

Here a=0 on Z, rho_tilde is the Lipschitz zero extension, R is the
complete regular interior nodal-sheet locus, a_R is either oriented
normal derivative there, and all exceptional/critical sets carry zero
additional amplitude measure. The phase theta=arg U is circle valued
off Z, never a chosen global real argument. On a regular sheet the two
phases are arg(a_R), arg(a_R)+pi. The inward shell wall phases are
alpha_-=arg q and alpha_+=arg(-r), where the density is nonzero.

The same accepted facts and the analytic addendum of
2abf707933a28273 provide the complete outgoing Dirichlet operators
K_j:H^(1/2)(Gamma_j)->H^1_loc(G_j), their material-normal maps
Lambda_j, the trace/lift framework, interior continuation, smooth
homogeneous boundary regularity, and the full Dirichlet eigenbasis.
No real-frequency interior operator is assumed invertible. The source
registers inside these accepted proofs were read; no new external
theorem is imported here. Their operator limitations are retained.

Boundary pairings in displayed formulas without conjugates are bilinear
extensions of integral h z. The sesquilinear convention is linear first:

    Q(v,z)=integral_Omega(grad v.grad conjugate(z)-k^2 v conjugate(z)),
    F(z)=integral_Omega f conjugate(z).

All unverified N07 statements used for navigation are reconstructed
below where needed. Its projected Wronskian dependence is not used as
a mathematical predecessor or restated as a reverse estimate.

## 2. The full canonical source, with the needed regularity

Let E={e in H^1_0(Omega;C):Le=0}, the ENTIRE complex eigenspace.
It is finite dimensional and smooth on both closed walls. Define T to
be the closed subspace of L^2(a dx) consisting of functions of theta,
and P_T its conditional orthogonal projection. For a bounded smooth
v, the coarea description is

    P_T v(t)=a_T(t)^(-1) integral_(theta=t) v rho|beta| dH^2,
    a_T(t)=integral_(theta=t) rho|beta| dH^2.             (2.1)

The formulas mean an a.e. disintegration; zero-beta points carry no
a dx. Existence can equivalently be obtained by the orthogonal
projection onto the isometric image of L^2(theta_*(a dx)).

Here are the regularity facts needed for the literal source. For a
smooth circle function h, V_h=rho h(theta), extended by zero, is
Lipschitz, belongs to H^1_0(Omega), and has the COMPLETE distributional
formula

 L V_h_tilde=(h+h'')(theta)a dx
  +|a_R|[h(arg a_R)+h(arg a_R+pi)]H^2|R
  +|q|h(alpha_-)dS_Gamma-+|r|h(alpha_+)dS_Gamma+.         (2.2)

To verify it, the map z -> |z|h(arg z) is Lipschitz and its off-zero
gradient is h grad rho+rho h' beta. Use Lrho=a and
div(rho^2 beta)=0 away from Z. At U=s A near a regular nodal sheet,
the two normal limits give precisely the two displayed sheet phases.
The one-sided physical-wall limit gives the two wall terms. For the
remaining interior sets the H^2-null conclusion used and proved into
the amplitude classification in fact a47c applies: ball cutoffs with
arbitrarily small sum of squared radii, together with
|grad V_h|<=C_h|grad U|, remove the residual. At a wall-critical set
|grad U| is arbitrarily small on a neighborhood; finite smooth wall
charts give cutoffs with bounded gradient integral and vanishing
volume. The residual is at most C_h times that small gradient bound.
This proves (2.2) without imposing a size hypothesis on a critical set.

Let W be the positive circle measure formed from all the sheet and
wall terms in (2.2). Testing against 1 and a homogeneous smooth g
with trace p on both walls gives, respectively,

    A''+A=k^2 M-W,
    N_g''+N_g=-W_g,
    A=theta_*(a dx), M=theta_*(rho dx),
    N_g=theta_*(a g dx).                                (2.3)

W_g has g on the sheet terms and p on both physical walls; no wall
is deleted. The modes +1,-1 are compatibility equations, not inverted
denominators. The other Fourier coefficients of A,N_g are O(m^-2).
Thus these measures have continuous densities a_T,n_g. Their second
distributional derivatives are finite measures, so their first
derivatives have BV representatives and the densities are Lipschitz.

For clarity the strict lower bound for a_T is also paid. On regular
levels of rho, divergence of grad rho gives

 integral_(rho=lambda)|grad rho|=integral_(rho>lambda)(k^2 rho-a)
                              <=k^2 integral rho.

For the logarithmic cutoff chi_epsilon which rises from zero to one
between rho=epsilon^2 and rho=epsilon,
integral rho|grad chi_epsilon|^2<=k^2 integral rho/log(1/epsilon).
Applying div(rho^2 beta)=0 with chi_epsilon h(theta) and using
Cauchy--Schwarz proves

    theta_*(rho a dx)=kappa dt,
    kappa=(2pi)^(-1) integral rho a>0,
    a_T>=kappa/||rho||_infinity.                         (2.4)

The current-cutoff error is bounded by
C_h (integral rho|grad chi_epsilon|^2)^(1/2)
    (integral rho^3|beta|^2)^(1/2), which tends to zero.
All integrals are finite by (1.2) and bounded rho. The coarea uses can
be localized to phase submersion charts and exhausted; critical points
give zero to the corresponding coarea density.
For the amplitude-level use, almost every positive level is regular.
A direct smooth critical-value argument suffices: on a compact n-dimensional
coordinate box, cubes of side ell meeting points where derivatives of
orders1 through n vanish have oscillation O(ell^(n+1)), so their image
has total length O(ell). The remaining critical points lie in countably
many hypersurface charts on which a derivative of their first nonzero
higher order has nonzero differential. Restriction to each hypersurface
and induction on dimension removes their image too. Exhaust {rho>0}.
On the noncritical region the coarea formula is the ordinary change
of variables in these submersion charts; zero-gradient points contribute
zero to the gradient-square integral in the cutoff estimate.

Choose e_* in E minimizing ||(I-P_T)(p-e)||_(L^2(a dx)), and put

    g=p-e_*, phi=P_Tg, psi=g-phi(theta),
    f=a psi, delta^2=integral a|psi|^2.                  (2.5)

Existence follows from closedness of the finite-dimensional image
(I-P_T)E. Conditional averaging makes phi and psi bounded. By (2.3)
and (2.4), phi=n_g/a_T is Lipschitz and phi' is BV. The normal
equations and the phase projection give exactly

    F(E)=0, theta_*(a psi dx)=0,
    F(p)=F(g)=delta^2.                                  (2.6)

The strict inequality delta^2>0 is a source statement, not an assumption
on a chosen mode. Here is its reconstruction. On a nonzero inner wall
patch the conormal phase cannot be constant, by ccec61f8b1a236b2:
a constant-phase real projection would have zero wall Cauchy data,
continue to the own exterior, and contradict the unit plane at infinity.
There is consequently a smaller patch where a tangential phase
derivative is nonzero. The coordinates (theta,y_2,n) form an inward
box and a>0 inside it. If p-e=h(theta) a.e. in L^2(a dx), averaging
the smooth left side on a fixed (y_2,n) rectangle supplies a smooth
representative of h on a phase interval. Fubini and continuity give
the equality in that box and on its wall. The wall value is p, so
|p-e|=1 in the whole box.

The shell is connected: a path from any of its points to infinity in
G_- meets Gamma_+ for the first time through the shell; the outer
collar is connected because Gamma_+ is connected. Real analyticity
therefore propagates |p-e|=1 throughout Omega. A local argument eta
of p-e satisfies Delta eta=0, |grad eta|^2=k^2. Differentiating gives
Delta|grad eta|^2=2|Hess eta|^2, so p-e=c exp(i xi.x), with a fixed
real xi of length k and |c|=1. Its complete outer trace equals p.
If xi!=kd the connected compact embedded outer wall would lie in
one affine plane, impossible because its local surface charts would
make it open and closed in that plane. Hence xi=kd,c=1,e=0.

Now p=h(theta) on the box implies beta cross d=0 there. The analytic
current J=Im(conjugate(U)grad U) has J cross d=0 throughout G_-.
For x=td+y, y perpendicular d and |y| large, U/p is uniformly within
1/2 of 1. Its principal phase has zero transverse gradient and tends
to zero as |y| tends to infinity, so U/p is real on that region.
Analyticity makes it real on G_-. Its demodulated equation gives
Delta(U/p)=0 and partial_d(U/p)=0. Outgoing decay along a high
forward half-space gives U/p=1, which by continuation contradicts
the nonempty zero wall. Thus delta^2>0. The same phase-box argument
with e=h(theta) and zero wall trace proves E intersect T={0} in
L^2(a dx), making the minimizing e_* unique.

In particular all its coefficients have an explicit fixed convention.
Choose a real L^2 orthonormal basis e_1,...,e_m of E's real form, put
z_j=(I-P_T)e_j, G_ij=integral a z_i z_j, and
b_i=integral a[(I-P_T)p]z_i. The real Gram matrix G is positive
definite by E intersect T={0}. Then

    e_*=sum_j c_j e_j, c=G^-1 b,
    q_e*=sum_j c_j q_ej, r_e*=sum_j c_j r_ej.            (2.7)

No coefficient c_j or resonance has been set to zero. These are the
coefficients used in every source and wall term in the later formulas.

Finally f is the SAME literal volume functional on all H^1(Omega),
not only on H^1_0. Indeed nu=Lrho_tilde from (1.2) is positive and
belongs to ambient H^-1. Testing it against smooth approximations
of |z| bounds integral |z|dnu by C||z||_H1. A bounded shell extension
and bounded psi give |F(z)|<=C||z||_H1. Fatou's lemma on the absolutely
continuous part a dx identifies this bound with the literal volume
integral for the H^1 representative. Thus f_tilde in ambient H^-1
has compact support in closure(Omega). No surface mass is added to f.

## 3. Actual outgoing response and complete resonant bookkeeping

Define

    W=Phi_k*f_tilde,
    v=W-K_-(trace_- W) on G_-.                          (3.1)

Then Lv=-f_tilde in G_- and v=0 on Gamma_-. It is the unique outgoing
response. To justify local H^1 regularity, cut off Phi_k on a ball
containing every relevant difference x-y. Its Helmholtz derivative
is -delta plus a smooth compact function. Its Fourier multiplier
is bounded by C(1+|xi|^2)^(-1) outside a fixed ball and is bounded
on that ball. It maps compact H^-1 to H^1 locally. The complete
outgoing correction in (3.1) then uses the accepted trace and exterior
operators. This construction uses no arbitrary zero-wall shell inverse.

Write A(omega) for the FF4 far field of v, t=trace_+ v, and
q_v=partial_nu- v, r_v=partial_nu+ v. The complete weak conormals use
the fixed extension in Section 2:

 <r_v,trace_+z>-<q_v,trace_-z>=Q(v,z)-F(z), z in H^1(Omega). (3.2)

The right side vanishes for zero-trace z by the weak equation, so it
descends to the full two-wall trace space. Since the global source has
no outer-wall delta, the shell conormal agrees with the exterior one:

    r_v=Lambda_+ t.                                    (3.3)

For every e in E, Green's identity with e zero on both walls gives

    F(e)=Q(v,e)=integral_Gamma+ t conjugate(r_e)=0.       (3.4)

Conjugation preserves E, hence the bilinear version integral t r_e=0
holds for every e in E too. This is a finite-dimensional compatibility
condition on the actual outer trace, not the assertion t=0.

All complementary and resonant coefficients can be displayed. Choose
a complete real L^2 Dirichlet basis e_j with eigenvalues lambda_j.
Put f_j=F(e_j). The zero-trace reduced solution is

    w_0=sum_(lambda_j!=k^2) f_j/(lambda_j-k^2) e_j.       (3.5)

It converges in H^1_0 because f is H^-1 and the fixed nonzero spectral
gap controls the finitely many small denominators; no sign for those
denominators is asserted. It has zero E component and Lw_0=-f.
For any lift of (0,t), condition (3.4) is exactly its resonant
compatibility. Correcting its forcing by the same reduced inverse
and subtracting its E projection produces a homogeneous z_t with
trace (0,t) and zero E component. Consequently

    v|Omega=w_0+z_t+e_v, e_v in the ENTIRE E,
    r_w0+r_zt+r_ev=Lambda_+t.                           (3.6)

The outgoing response determines t and e_v through the last equation;
they are not prescribed as zero. If A=0, exterior uniqueness gives
t=r_v=0 and z_t=0, but the generally nonzero e_v remains determined
by r_w0+r_ev=0. The map e->r_e is injective by zero-Cauchy continuation
through the outer wall. Thus this equation selects at most one e_v.
Compatibility F(E)=0 alone has not supplied that outer cancellation.
Explicitly, if R_D denotes the inverse in (3.5), ell is a bounded
H^1 lift of (0,t), and H_ell is the H^-1 functional Q(ell,.) on
H^1_0, then z_t=ell-R_D H_ell-Pi_E ell. The compatibility in (3.4)
is exactly H_ell(E)=0. This fixes the correction's sign and includes
the lift's complete resonant projection.

## 4. Full spatial adjoint, every direction, and both physical walls

For every eta in S^2 define the MATHEMATICAL distorted plane

    u_eta(x)=exp(ik eta.x)-K_-(exp(ik eta.x)|Gamma_-), x in G_-.

Only u_d=U is an observed original response. The other u_eta are
well-defined test solutions of the same outgoing boundary problem.
They do not express additional measured equality for the two obstacles.
Let G_-(x,y)=Phi_k(x-y) minus its inner-wall outgoing correction.
It has zero inner trace, L_x G_-=-delta_y, and is bilinearly symmetric.
Symmetry follows by Green's formula outside small pole balls and a
large sphere: the outgoing-outgoing sphere flux tends to zero, and
the pole coefficients give equality. The far-field expansion is

    G_-(R omega,y)=exp(ikR)/(4pi R) u_(-omega)(y)+O(R^-2), (4.1)

uniformly in H^1 on fixed source neighborhoods. This follows first
for Phi_k, whose leading term is exp(-ik omega.y), and then for its
bounded outgoing correction. Pairing the expansion with f gives

    A(omega)=integral_Omega f(x) u_(-omega)(x)dx
            =F(conjugate(u_(-omega))).                 (4.2)

This is the actual all-direction adjoint kernel. For h smooth on S^2,
the linear-first Hilbert pairing has the full form

 integral_S2 A conjugate(h)=F(V_h),
 V_h(x)=integral_S2 h(omega) conjugate(u_(-omega)(x))dS_omega. (4.3)

V_h is the incoming adjoint test. The conjugation in (4.3) cannot be
silently replaced by an outgoing field with the same incident column.

Here is the complete wall formula before any cancellation. Put
p_omega^-=exp(-ik omega.x). The source equation and zero inner trace
give the global representation v=Phi_k*f_tilde-S_-q_v, hence

 A(omega)=integral_Omega f p_omega^-
                  -<q_v,p_omega^->_bilinear.            (4.4)

On G_+ the field is homogeneous outgoing with trace t and conormal
r_v. Its exterior Green representation therefore gives

 A(omega)=integral_Gamma+ p_omega^-
                         [-ik(omega.nu_+)t-r_v].        (4.5)

Equating (4.4) and (4.5) retains the complete source and BOTH walls:

 integral_Omega a[p-e_*-phi(theta)]p_omega^-
  =<q_v,p_omega^->_bilinear
     +integral_Gamma+ p_omega^-[-ik(omega.nu_+)t-r_v].    (4.6)

The original q occurs throughout a,theta,phi,e_* via (1.1),(2.5), and
r is its same-field outer derivative. None is replaced by a test
density. Formula (4.6) holds even at shell and material resonances.

For a second useful exact form, put b_eta=u_eta|Gamma_+ and
c_eta=partial_nu+u_eta. Green's identity on the FULL shell reads

 integral_Omega f u_eta
    =integral_Gamma+ (t c_eta-b_eta r_v)
       +integral_Gamma-[(u_eta)q_v-v partial_(nu_-)u_eta]. (4.7)

The two inner traces in this particular test both equal zero; this
is why its complete inner term vanishes. Let u_eta^+ be the mathematical
outer total field for the same eta, and r_eta^+=partial_nu+u_eta^+.
Then c_eta=r_eta^++Lambda_+b_eta. The outgoing normal map is bilinearly
symmetric, by the outgoing-outgoing Green identity. Using (3.3),

    A(-eta)=integral_Gamma+ t r_eta^+.                  (4.8)

For eta=d, (3.4) gives A(-d)=integral t r=0. This is the known
incident-direction cancellation. It is not A identically zero.

There is also a distinct incoming-conjugate calibration. Green against
conjugate(U) on the full inner exterior, with f retained, gives

    F(U)=A(d)-i alpha integral_S2 A conjugate(P_far)=0,
    alpha=k/(8pi^2).                                   (4.9)

The constant is the outgoing/incoming spherical Wronskian, 2ik times
the product of the two FF4 leading coefficients. This is an optical
cross relation of the SAME original column, not equality of another
measured incidence. Against conjugate(p), (4.4) gives

    <q_v,p>_-=delta^2-A(d).                             (4.10)

For comparison, the genuine nonnegative outgoing power is only

    k||A||_2^2/(16pi^2)=-Im F(v).                       (4.11)

It follows by the weak energy identity on a large truncation, since
the inner trace of v is zero. It does not control Re F(v), the cross
pairing in (4.9), or the real return in (4.10). In the nonradiating
branch alone, (4.10) becomes <q_v,p>=delta^2>0.

The source side can be expanded further without introducing a second
source. This is useful for seeing the full nodal and BV terms. For
any smooth homogeneous test h on the closed shell, let n_h be the
continuous density of theta_*(a h dx), obtained from (2.3) with h
in place of g; here its actual wall values are retained, not set to p.
Put B_g=2 grad rho.grad g-k^2 rho g, an integrable volume function,
and define the complete spatial functional

 M_psi(h)=integral_R |a_R|
       [2g-phi(arg a_R)-phi(arg a_R+pi)]h dH^2
    +integral_Gamma- |q|[p-phi(alpha_-)]h dS
    +integral_Gamma+ |r|[p-phi(alpha_+)]h dS.             (4.12)

Let mu_phi=D_t^2 phi be the finite complex circle measure given by
the distributional derivative of the BV function phi'. The expression
integral n_h dmu_phi means its pairing with continuous n_h, not an
undefined pointwise pullback of a measure by theta.
The exact canonical source identity is

    integral_Omega f h
       =-integral_Omega B_g h+integral_S1 n_h dmu_phi
                                      -M_psi(h).        (4.13)

To prove it, choose smooth circle mollifications phi_j converging
uniformly to phi, with phi_j'' weak-* converging to phi''. The compact
zero extension of rho[g-phi_j(theta)] belongs to H^1 and has

 L{rho[g-phi_j(theta)]}_tilde
     =a[g-phi_j(theta)]+B_g-a phi_j''(theta)
                   +(the full sheet/wall terms M_(g-phi_j)).

The product rule for rho g uses Lg=0 and gives B_g with exactly the
-k^2 rho g term printed above. Test this distribution against a compact
C^2 extension of h. Since Lh=0 inside Omega, the resulting left side
is zero. The phase second derivative pairs with n_h, which is continuous
by its full scalar Green equation. Uniform convergence of phi_j and
the finite complete amplitude measure pay all other limits. This proves
(4.13), including all critical-level contributions, with no choice of
phase at a zero and no division by a or beta.
The extension just used is only a test: in finitely many smooth wall
charts match the value and first two normal jets by a polynomial in
the outward normal coordinate, then use a partition and an ambient
cutoff. It assigns no Helmholtz equation to a physical field in material.

For h=u_eta, the left side is A(-eta); its entire inner term in
M_psi is zero because this constructed test has zero inner trace.
The outer term is the actual |r|[p-phi(alpha_+)]b_eta. Thus (4.13)
is a full all-direction formula directly in the canonical source
variables, as well as the response/conormal formulas (4.6)--(4.8).
For a free plane h=exp(-ik omega.x), BOTH physical wall terms in
(4.12) remain. For h=U or conjugate(U), all sheet and wall values
of h are zero and n_h=kappa exp(plus/minus it); the original
incident-direction cancellations are recovered. No analogous deletion
is justified for a general spatial test.

## 5. A computed transverse incident-direction defect

Take a nonzero b perpendicular to d and the real skew matrix
K=b d^T-d b^T. Thus Kd=b. Put X(x)=Kx and d_s=exp(sK)d.
The source f is HELD FIXED while the mathematical test is differentiated.
Write dotu_b=(d/ds)u_(d_s)|0 and dotA_b=(d/ds)A(-d_s)|0.
The incident derivative is ik(b.x)p. Since [L,X.grad]=0 and
-X.grad p=ik(b.x)p, outgoing uniqueness gives the explicit field

    dotu_b=-X.grad U+K_-[(X.nu_-)q].                    (5.1)

The outgoing property of X.grad s follows from X being tangent to
centered spheres; its far field is the corresponding angular derivative.
The correction in (5.1) exactly cancels the inner boundary trace.
This is an actual constructed test, not an adjoint specified only by name.

For any smooth inner Dirichlet datum h, reciprocity of G_- gives

    integral_Omega f K_-h=integral_Gamma- h q_v.         (5.2)

For H^-1 f this also follows directly by the weak Green identity and
the vanishing outgoing-outgoing sphere flux; the boundary products
are legitimate H^(-1/2),H^(1/2) dualities. Substituting (5.1) yields

 dotA_b=integral_Gamma- (X.nu_-)q q_v
                    -integral_Omega f X.grad U.        (5.3)

The complete second-wall term in (5.3) can be evaluated. On a zero
wall with material normal nu and H=div_Gamma nu,

 partial_nu(X.grad U)=X_T.grad_Gamma r-H(X.nu)r,
 div_Gamma X_T=-H(X.nu).                               (5.4)

Indeed partial_nu^2 U=-H r, the tangential-normal Hessian is the
tangential derivative of r, and nu.Knu=0. Green's identity on Omega
and surface integration by parts on the WHOLE closed Gamma_+ give

 dotA_b=integral_Gamma+ r[(X.nu_+)r_v+X_T.grad_Gamma t]
        =integral_Gamma+ t D_X r,                      (5.5)

 D_X h=Lambda_+[(X.nu_+)h]-div_Gamma(h X_T)
      =Lambda_+[(X.nu_+)h]-X_T.grad_Gamma h+H(X.nu_+)h.  (5.6)

Every term is retained, including the curvature contribution and the
full exterior normal response. The derivative of t is a surface
distribution paired with smooth rX_T, so (5.5) is valid at the stated
weak regularity. No division by q or r occurs, including at their zeros.

For verification of the meaning of D_X, apply exactly (5.1) in G_+:

 dotu_b^+=-X.grad U+K_+[(X.nu_+)r],
    partial_nu+ dotu_b^+=D_Xr.                          (5.7)

The original equality U_-=U_+ on G_+ was used in (5.7) ONLY at d.
It gives no equality between dotu_b and dotu_b^+. Their actual boundary
mismatch is

 dotu_b|Gamma_+=K_-[(X.nu_-)q]|Gamma_+-(X.nu_+)r.         (5.8)

Thus a transverse rotation has a calculated complete two-wall defect.
Axial rotations Kd=0 instead have zero incident derivative and (5.1)
is zero, recovering the already accepted common axial-rotation direction.
That accepted symmetry is not extended to Kd!=0.

Let R_E={r_e:e in E}, a complex m-dimensional smooth conormal space,
where m=dim_C E. Injectivity of e->r_e was checked in Section 3. The
known condition is t orthogonal to its conjugate, equivalently
integral t r_e=0 for all e. If Pi_R is its L^2 orthogonal projection,
then conjugation preserves R_E and

    dotA_b=integral_Gamma+ t (I-Pi_R)D_Xr.              (5.9)

The projection retains all m modes. In a real basis r_j its Gram
matrix is G_ij=integral r_i r_j, positive definite, and
Pi_R h=sum_ij r_i(G^-1)_ij integral h r_j. This explicitly identifies
the complementary part of the first differentiated conormal; it does not
assert that its pairing with the PARTICULAR t is nonzero.

There is an exact meaning to the additional inclusion D_Xr in R_E.
It is equivalent to the original two obstacles matching also for
the mathematical incident derivative ik(b.x)p. If that derivative
matches, its common shell restriction is in E with outer conormal
D_Xr. Conversely, if e in E has r_e=D_Xr, glue e on Omega to
dotu_b^+ on G_+. The values and normal derivatives agree on the
whole outer wall, so the glued function is Helmholtz in G_-, is zero
on Gamma_-, and has the incident derivative plus an outgoing remainder.
Uniqueness identifies it with dotu_b. This gluing takes place entirely
in G_-; it is not a continuation of a physical field through material.
Equality for this derivative is an extra mathematical assertion,
not a consequence we are entitled to infer from one measured column.

There is now a second complete implementation of (5.5), directly from
the canonical source. Apply (4.13) to the CONSTRUCTED dotu_b of (5.1).
Writing b_b for its boundary mismatch (5.8), one obtains

 integral_Gamma+ t D_Xr
  =-integral_Omega [2 grad rho.grad g-k^2 rho g]dotu_b
       +integral_S1 n_dotu_b dmu_phi
       -integral_R |a_R|
          [2g-phi(arg a_R)-phi(arg a_R+pi)]dotu_b dH^2
       -integral_Gamma+ |r|[p-phi(alpha_+)]b_b dS.        (5.10)

The inner wall term vanished only because dotu_b has exactly zero
inner trace. Its original q is still inside the whole correction
K_-[(X.nu_-)q] in both dotu_b and b_b. The BV derivative, both sides
of each regular sheet, the original r, the canonical e_*, and the
outgoing test mismatch all remain. This computes the actual source
content of the complementary conormal pairing; it is not merely
an operator defined by an unknown response. The terms are complex
and have no proved common sign. In particular b_b is not assigned
zero from the original one-column equality.

## 6. The conormal orbit cannot be absorbed by a finite shell space

The failure of a possible invariant-subspace shortcut can be made exact.
For the same fixed nonzero Kd, put

    p_n=(d/ds)^n exp(ik d_s.x)|_(s=0)=(-X.grad)^n p,
    u_n^+=p_n-K_+(p_n|Gamma_+), r_n=partial_nu+u_n^+.

All are mathematical tests on the same obstacle. Their construction
and (5.4) give the complete recurrence

    u_(n+1)^+=-X.grad u_n^++K_+[(X.nu_+)r_n],
    r_(n+1)=D_Xr_n,
    r_n=D_X^n r.                                       (6.1)

The functions r_0,...,r_N are linearly independent for EVERY finite N.
To prove this, each p_n is p times a polynomial whose highest total
degree is n and whose degree-n part is (ik b.x)^n. These polynomials
are linearly independent, since b!=0 and their highest degrees differ.
If sum c_n r_n=0, the field sum c_n u_n^+ has zero complete Cauchy
data on Gamma_+. Zero extension through a patch followed by analytic
continuation makes it zero throughout G_+. Its entire incident
sum c_n p_n is then the negative of an outgoing field there. Thus
that entire Helmholtz function is outgoing, and the accepted entire
outgoing uniqueness makes it zero. Polynomial independence gives
every c_n=0, proving the claim.

Since R_E has dimension m and r_0=r belongs to it, at least one
n with 1<=n<=m satisfies

    (I-Pi_R)D_X^n r !=0.                                (6.2)

In particular no finite shell-conormal space containing r can be
invariant under the full transverse directional-test recurrence.
This is a precise obstruction to obtaining all-angle cancellation
merely by repeatedly placing its differentiated tests in the existing
shell space. It concerns the ORIGINAL r, the ORIGINAL outer normal
map, and the ENTIRE E. It is not a source prescription.

There are two essential limits. First, (6.2) is NOT a nonzero derivative
of A: it does not force integral t D_X^n r !=0 for this actual t.
Second, zero far field on one great circle would not imply zero far
field on S^2. For this great circle only the exact equality is

    (d/ds)^n A(-d_s)|0=integral_Gamma+ t D_X^n r.         (6.3)

The full family of directions in (4.8) is required to infer t=0.
Thus (6.2) demonstrates an independent spatial test left by finite
compatibility; it does not supply the missing canonical-source sign.

There is a FULL two-dimensional angular version, avoiding reliance
on a single great circle. Choose an orthonormal basis b_1,b_2 of d^perp,
put K_i=b_i d^T-d b_i^T, X_i=K_i x, and D_i=D_(X_i). Define the
local direction chart d_(s,t)=exp(sK_1)exp(tK_2)d. Its two derivatives
at (0,0) are b_1,b_2, so it is a chart on S^2 near d. Its incident
mixed derivatives and conormals are exactly

 p_(a,b)=(-X_1.grad)^a(-X_2.grad)^b p,
 r_(a,b)=D_1^a D_2^b r, a,b in {0,1,2,...}.             (6.4)

The order of the two operators is fixed as displayed; no commutation
of two noncommuting rotations has been assumed. The highest-degree
polynomial part of p_(a,b)/p is
(ik)^(a+b)(b_1.x)^a(b_2.x)^b. For a+b<=N these distinct monomials,
ordered first by total degree, prove independence of all
(N+1)(N+2)/2 incident fields. The Cauchy/outgoing argument above
proves the same independence of their conormals. In particular, if
N_m is the least integer N for which (N+1)(N+2)/2>m, at least one
mixed derivative with 1<=a+b<=N_m has

    (I-Pi_R)D_1^aD_2^b r !=0.                          (6.5)

These are derivatives of ONE complete original r, with the full
normal map at the same fixed k and original geometry. The assertion
does not replace any source by independently selected data.

The complete jet test for this particular outgoing v is

 A identically zero
   iff integral_Gamma+ t D_1^aD_2^b r=0 for EVERY a,b>=0. (6.6)

Indeed the integral is the corresponding mixed derivative of
A(-d_(s,t)), with f held fixed. The incident plane depends real
analytically on (s,t) into every fixed Sobolev norm on the bounded
shell and walls; the bounded outgoing inverse and pairing with f
preserve that analytic dependence. Thus zero full jet gives zero
A on a neighborhood and then on connected S^2. The converse is
immediate. Exterior uniqueness then equates A=0 with t=0. Formula
(6.6) is an exact criterion, not a proof of its infinitely many
conditions. In particular N_m bounds the first conormal outside E,
NOT the first nonzero radiation derivative of the canonical source.

## 7. Translations: the exact dependence and its radiation cross term

It is useful to separate the computed transverse rotation above from
the constant-translation test, which really does close on the old row.
For any real constant b, the complete outgoing translation field is

    z_b=partial_b U-ik(d.b)U=partial_b s_--ik(d.b)s_-,
    z_b|Gamma_j=(b.nu_j)(q or r),
    H_b(omega)=ik[b.(omega-d)]P_far(omega).              (7.1)

Its inner outgoing representation and (5.2), followed by F(conjugate(U))=0,
give

 integral_Omega f partial_b U
             =integral_Gamma- (b.nu_-)q q_v.            (7.2)

At the outer wall the whole normal equation for this same outgoing
field reads

 Lambda_+[(b.nu_+)r]
      =b_T.grad_Gamma r-H(b.nu_+)r-ik(d.b)r.             (7.3)

Thus its full outer defect is

 integral_Gamma+ r[(b.nu_+)r_v+b_T.grad_Gamma t]
             =-ik(d.b) integral_Gamma+ t r=0.           (7.4)

The translation calculation therefore repeats the already paid scalar
compatibility (3.4), with the tangential and curvature terms included.
Dropping either term would conceal this exact dependence.

The conjugated translation has a different radiation pairing. Green
between v and conjugate(z_b) on the whole G_- yields

 F(partial_b U)
   =integral_Gamma- (b.nu_-)q_v conjugate(q)
                  -i alpha integral_S2 A conjugate(H_b)
   =integral_Gamma- (b.nu_-)q_v conjugate(q)
       -alpha k integral_S2 [b.(omega-d)]A conjugate(P_far). (7.5)

Here F(z_b)=F(partial_b U), since F(U)=0; the outgoing/incoming
Wronskian supplies the term with alpha=k/(8pi^2). Its full outer
stress flux is the SAME correlation with the opposite placement:

 integral_Gamma+ conjugate(r)[(b.nu_+)r_v+b_T.grad_Gamma t]
     =alpha k integral_S2[b.(omega-d)]A conjugate(P_far). (7.6)

Neither (7.5) nor (7.6) is a radiation norm. A sign for its real part
has not been established. In the nonradiating branch it reduces to
the mixed inner conormal pairing, not to |q_v|^2 or |q|^2.

## 8. Full variable-vector stress, including a transverse bulk

Let Y be ANY real smooth vector field on a neighborhood of the closed
shell. It can be cut off outside a larger bounded set without changing
the identity. For H=U or conjugate(U), define the complex symmetric
mixed tensor

 S_H(v)=grad v tensor grad H+grad H tensor grad v
                       -(grad v.grad H-k^2 v H)I.

With DY denoting the derivative matrix, direct differentiation gives

    div S_H(v)=-f grad H,
    div(S_H(v)Y)=S_H(v):DY-f Y.grad H.                  (8.1)

The contractions use ordinary bilinear multiplication. To check the
first identity in components, the two mixed Hessian sums cancel the
derivative of grad v.grad H, leaving
(Delta v+k^2v)partial_jH+(Delta H+k^2H)partial_jv.
It is -f partial_jH. This distributional computation is legitimate
because H is smooth, v is H^1, and f is the fixed H^-1 functional.

If s_H=q or conjugate(q) at Gamma_- and R_H=r or conjugate(r) at
Gamma_+, then H=0 on both walls, and the normal contraction reduces
exactly to s_H Y.grad v or R_H Y.grad v. Consequently the complete
identity is

 integral_Omega f Y.grad H
   =integral_Omega S_H(v):DY
       +integral_Gamma- (Y.nu_-)s_H q_v
       -integral_Gamma+ R_H[(Y.nu_+)r_v+Y_T.grad_Gamma t]. (8.2)

This formula includes BOTH whole-wall terms and the FULL variable-vector
bulk. At the actual weak regularity its outer tangential term means
-<t,div_Gamma(R_H Y_T)> bilinearly, and its conormal products pair a
smooth function with H^(-1/2). It can also be proved without a tensor
normal-trace theorem: use (3.2) with the smooth test conjugate(Y.grad H),
expand L(Y.grad H)=(Delta Y).grad H+2 partial_iY_j partial_ij H,
and integrate the smooth coefficients against v once by parts. The
boundary terms are exactly those in (8.2). Thus no product of two
rough boundary distributions is asserted.

For constant Y the bulk is zero and (8.2) is precisely the preceding
translation identity. For skew-linear Y=Kx the symmetric tensor kills
DY and gives (5.5). The new variable-vector calculation has an actual
nonzero transverse symmetric derivative. Fix a unit b perpendicular d,
put ell=b.x and Y=ell b. Then

 S_H(v):DY=2 partial_b v partial_b H
                       -(grad v.grad H-k^2vH).          (8.3)

The integral of the last bracket is zero, but for a specified reason:
it is Q(v,conjugate(H))=F(conjugate(H))=0, since BOTH U and
conjugate(U) belong to the full E. It is not dropped pointwise.
Taking H=conjugate(U) gives the explicit transverse relation

 F(ell partial_b U)
   =2 integral_Omega partial_b v partial_b conjugate(U)
       +integral_Gamma- ell(b.nu_-)q_v conjugate(q)
       -integral_Gamma+ ell conjugate(r)
                    [(b.nu_+)Lambda_+t+b_T.grad_Gamma t]. (8.4)

All weights are fixed coordinate functions on the original geometry.
No artificial cap or partial wall has replaced an entire boundary.
The real part of the first term is a mixed derivative correlation,
not an energy square. The full complementary and resonant contents
of this term are those in (3.6); F(E)=0 does not set e_v=0.

For an arbitrary smooth scalar cutoff chi, Y=chi b gives a second
useful explicit form of the bulk without suppressing its commutator:

 S_H(v):DY
  =(b.grad H)(grad v.grad chi)+(b.grad v)(grad H.grad chi)
       -(b.grad chi)(grad v.grad H-k^2 v H).             (8.5)

Thus trying to localize the transverse test produces exactly these
three volume terms plus chi times BOTH wall fluxes from (8.2).
Neither the physical field nor the forcing is changed. In particular
one cannot select a favorable wall portion and omit the transition
bulk in (8.5).

For comparison with a test aimed directly at the original-plane return,
the same tensor with the homogeneous g=p-e_* is also available. Here
g has nonzero trace p, so its boundary expression is different. On a
wall, write a_v=partial_nu v and a_g=partial_nu conjugate(g). The full
material-normal flux is

 nu.S_gbar(v)Y
   =a_v(Y.grad conjugate(g))+a_g(Y.grad v)
            -(Y.nu)[grad v.grad conjugate(g)-k^2 v conjugate(g)]. (8.6)

At Gamma_- this reduces to q_v Y.grad conjugate(g), since v=0.
At Gamma_+ put v=t, grad v=nu_+ r_v+grad_Gamma t and
grad conjugate(g)=nu_+ a_g+grad_Gamma conjugate(p). Then (8.6) is

 r_v[Y.nu_+ a_g+Y_T.grad_Gamma conjugate(p)]
  +a_g Y_T.grad_Gamma t
  -(Y.nu_+)grad_Gamma t.grad_Gamma conjugate(p)
  +k^2(Y.nu_+)t conjugate(p).                           (8.7)

Here a_g=-ik(d.nu_+)conjugate(p)-conjugate(r_e*), and on the inner
wall Y.grad conjugate(g)=-ik(Y.d)conjugate(p)
                         -(Y.nu_-)conjugate(q_e*).
Using (8.1) with this homogeneous g therefore retains every canonical
e_* coefficient and every nonzero-plane wall term. In the nonradiating
branch its outer expression vanishes because t=r_v=0, but the inner
term is

 -ik integral_Gamma- (Y.d)q_v conjugate(p)
       -integral_Gamma- (Y.nu_-)q_v conjugate(q_e*).     (8.8)

Even Y=d leaves the second canonical conormal correlation. Declaring
the first term a multiple of delta^2 does not give a sign for the
remaining mixed bulk or the second term. For a transverse Y, the
first term is zero and supplies no opposite plane-return bound.

For a constant Y=b this apparent plane-return relation can be shown
to be EXACTLY dependent, rather than merely left with an unnamed
correlation. In the nonradiating branch Green against partial_b e_*
on the full shell gives

    F(partial_b e_*)=integral_Gamma- (b.nu_-)q_v conjugate(q_e*).

Since F is anti-linear in its test and partial_b p=ik(d.b)p, the left
side of the g test is

    F(partial_b g)=-ik(d.b)delta^2-F(partial_b e_*).

Its right side (8.8) is the same expression, using (9.1). Thus the
entire delta^2 term cancels upon the canonical component's proper
payment. This calculation gives no independent plane-return sign.

The dependence of the plane part itself holds for every variable Y.
Set a_Y=Y.d, a real smooth scalar. Green with a_Y conjugate(p) gives
the complete weighted-plane row

 F(a_Y p)=integral_Gamma- a_Y q_v conjugate(p)
   +integral_Gamma+ conjugate(p)
          [t(partial_nu+ a_Y-ik a_Y d.nu_+)-a_Y r_v]
   -integral_Omega v conjugate(p)[Delta a_Y-2ik partial_d a_Y]. (8.9)

The source term for the tensor with conjugate(p) is precisely
-ik F(a_Y p). Thus the whole plane component reduces to this scalar
weighted Green row, with the displayed full commutator and walls.
When a_Y is constant and v is nonradiating it gives only (9.1)
times that constant. When a_Y=0 it gives no plane-return quantity.
When a_Y varies it introduces the specified volume commutator in
(8.9); its sign has not been controlled. This does not rule out
obtaining an inequality from a suitable Y and actual source structure,
but it prevents treating a selected delta^2 term as a new equation.

## 9. Actual nonradiating branch and the retained phase complement

None of Sections 4--8 has proved A=0. If that branch is considered,
the ACTUAL v selected by (3.1) has t=r_v=0 and w=v|Omega in H^1_0.
Then (3.2) tested against g gives

    <q_v,p>_- - <r_v,p>_+=F(g)=delta^2,
    <q_v,p>_-=delta^2>0.                               (9.1)

To retain the complete earlier phase-response convention without
importing an unverified result, define

 c(t)=integral_(theta=t) rho psi rho|beta| dH^2,
 c_H=the half-turn-antisymmetric part of c,
 eta(t)=sum_(m odd, |m|>=3) c_hat_m exp(imt)/[kappa(m^2-1)]. (9.2)

By (2.4), |c|<=kappa||psi||_infinity. Its modes +1,-1 vanish because
F(U)=F(conjugate(U))=0; they are not inverted. The Fourier equation
gives eta in W^(2,infinity) and -kappa(eta''+eta)=c_H. Put

    w_H=rho eta(theta), w_T=w-w_H,
    F_H(z)=kappa^-1 integral a c_H(theta)conjugate(z).    (9.3)

Since eta(t+pi)=-eta(t), the two regular-sheet terms of (2.2) cancel.
Smooth approximation, its uniform second-derivative bound, and the
finite measure a dx give

 Lw_H=-a c_H(theta)/kappa in Omega,
 q_H=|q|eta(alpha_-), r_H=-|r|eta(alpha_+),
 Lw_T=-a[psi-c_H(theta)/kappa],
    r_T=|r|eta(alpha_+).                               (9.4)

The complete weak conormals follow from the same distributional
zero-extension identity (2.2), including wall-critical sets. For
half-turn-antisymmetric h,j the resulting form is
Q(rho h(theta),rho j(theta))=kappa integral(h' conjugate(j')-h conjugate(j)).
The H^1 extension in this circle sector follows from (2.4) and the
one-dimensional H^1 bound on h; density then gives Q(w_T,rho h)=0.
These are form and source decompositions, not deletion of the actual
outer return. All E freedom remains in w_T, and its L^2 coefficients
are those of w minus those of w_H, with no unchanged-coefficient claim.

In particular the original-plane work of w_T includes <r_T,p>, with
r_T given by (9.4). It cannot be omitted from (9.1). The surviving
canonical derivative correlation from the earlier energy formulation
is still the SAME quantity

 C_psi=integral_Omega conjugate(phi'(theta))rho beta.
                    [ik d p-grad e_*-phi'(theta)beta].  (9.5)

The spatial tests in this manuscript have retained their own complete
mixed correlations; none establishes a sign for (9.5) or for the
opposite side of (9.1).

There is a further full-space calculation that tests whether form
orthogonality could supply the missing sign. It cannot be silently
transferred to the actual outgoing responses. This assertion can be
made exact for the SAME canonical split, rather than tested on an
arbitrary source. Let

    Z_H^out(x)=integral_Gamma+ G_-(x,y)r_H(y)dS_y,
    z=Z_H^out|Gamma_+, B=its FF4 far field,
    v_H=the actual outgoing inner-Dirichlet response to f_H=a c_H/kappa,
    v_T=the actual outgoing inner-Dirichlet response to f-f_H.

The superscript on Z_H^out distinguishes this FIELD from a scalar
plane work; no new physical source or independent density is selected.
The density r_H=-|r|eta(alpha_+) is determined by the same canonical f.
It belongs to L^2 of the whole wall, since eta and r are bounded.
The trace bound makes r_H delta_Gamma+ a compact ambient H^-1
functional. The convolution argument of (3.1), followed by the
accepted inner outgoing correction, therefore gives an H^1 field
locally in G_- with zero inner trace, source -r_H delta_Gamma+, and jump

    r_Z^out-r_Z^in=-r_H.                               (9.6)

Extend w_H by zero from the shell into G_+. Its zero trace and
conormal r_H give, in the WHOLE G_-,

    L(w_H)_ext=-f_H-r_H delta_Gamma+.

Outgoing uniqueness now proves the explicit COMPLETE corrections

    v_H=(w_H)_ext-Z_H^out,
    v_T=v-(w_H)_ext+Z_H^out,
    A_H=-B, A_T=A+B.                                   (9.7)

Their inner conormals are q_H-q_Z and q_v-q_H+q_Z, respectively.
Their outer traces are -z and t+z. Formula (9.6) verifies the outer
conormals too: those of v_H agree with -r_Z^out, and those of v_T
with r_v+r_Z^out. Thus (9.7) retains the complement response on BOTH
whole walls; it is not obtained by assigning w_H or w_T an outgoing
homogeneous extension with a discarded normal jump.

In the nonradiating branch A=0, the radiation Gram matrix of these
two actual outgoing responses is EXACTLY

    gamma [[||A_H||^2, integral A_H conjugate(A_T)],
           [integral A_T conjugate(A_H), ||A_T||^2]]
          =E_Z [[1,-1],[-1,1]],
    gamma=k/(16pi^2), E_Z=gamma||B||^2>=0.              (9.8)

The two fields need not separately be nonradiating. Nor is E_Z>0
asserted: by the complete Green jump argument, B=0 is equivalent
to r_H=r_e for some e in the ENTIRE E. Indeed zero B makes Z_H^out
zero outside, its shell restriction is a zero-wall eigenfunction,
and its jump gives r_e=r_H; the converse is its compact extension.
All possible resonant cancellations are therefore retained.

One can locate the cross term in the literal source pairing as well.
The form orthogonality already proved gives F_H(w_T)=0, and
F_H(w_H)=Q(w_H,w_H) is real. Green with w_H and Z_H^out on the shell,
using zero traces for w_H and zero inner trace for Z_H^out, gives

    F_H(Z_H^out)=-integral_Gamma+ r_H conjugate(z),
    Im F_H(Z_H^out)=E_Z.                               (9.9)

The second equality is the complete surface-source outgoing energy
identity, with the sign from LZ_H^out=-r_H delta_Gamma+. In the
nonradiating branch w=v has zero trace and outer conormal, and Green
with Z_H^out gives F(Z_H^out)=0. Consequently

    F_H(v_T)=F_T(v_H)=F_H(Z_H^out),
    Im F_H(v_T)=Im F_T(v_H)=E_Z.                        (9.10)

Here F_T=F-F_H, and F_T(w_H)=0 follows from the same form orthogonality.
Thus even though Q(w_T,w_H)=0, the outgoing responses have the maximal
negative radiation correlation in (9.8); their source cross pairing
has the precise nonzero imaginary contribution (9.10) whenever B
radiates. This is the exact correction to the proposed orthogonality
transfer. Its vanishing requires the additional condition B=0, which
has not been proved or refuted for this canonical source. No physical
counterexample to such an additional condition is asserted.

For completeness its original-plane return also retains every term.
Put

 R_H^-=integral_Gamma- |q|eta(alpha_-)conjugate(p),
 R_H^+=integral_Gamma+ |r|eta(alpha_+)conjugate(p),
 C_H=F_H(p)=R_H^-+R_H^+.

The equality for C_H is (3.2) applied to the zero-wall w_H. Apply
the global plane row to the surface-source field Z_H^out. Since
integral_Gamma+ r_H conjugate(p)=-R_H^+, it gives

    <q_Z,p>_-=-R_H^+-B(d),
    <q_(v_H),p>_-=C_H+B(d),
    <q_(v_T),p>_-=delta^2-C_H-B(d)                     (9.11)

in the nonradiating branch. Their sum is exactly delta^2. Neither
the outer phase work R_H^+ nor the B(d) return may be set to zero.
The known U=0 on Gamma_+ gives B(-d)=0, not B(d)=0.
Equations (9.7)--(9.11) preserve the actual outgoing resolvents and
show exactly how radiation positivity and the complete phase split
remain consistent with the surviving positive original-plane return.

For a complete check on what positivity remains, put
C=Q(w_H,w_H), D=Q(w_T,w_T), and J_H=F_H(Z_H^out). These are
auxiliary scalars, not additional source choices. The entire two-piece
source/response matrix, with rows H,T and columns H,T, is

    [F_i(v_j)] = [[C-J_H, J_H], [J_H, D-J_H]],
    C=kappa integral_S1(|eta'|^2-|eta|^2)
       >=8 kappa integral_S1|eta|^2>=0,
    D real, Im J_H=E_Z.                               (9.12)

The lower bound for C uses exactly the retained odd modes |n|>=3.
The off-diagonal entries are (9.10); the diagonal entries follow
from F_H(w_H)=C, F_T(w_T)=D and F_T(Z_H^out)=-J_H. Thus the
Hermitian imaginary part (M-M*)/(2i) is precisely minus the radiation
matrix (9.8), where M denotes the displayed response matrix,
while the sum of all four entries is the real shell form C+D.
Moreover J_H=0 iff B=0 iff r_H is in R_E: one implication follows
from Im J_H=E_Z; the reverse follows from B=0 giving z=0 in (9.9).
Neither C>=0 nor this equivalence controls D or the real part of
J_H when B is nonzero. The positive phase-sector form has therefore
been preserved, without promoting it to an opposite bound on (9.1).

## 10. Scope and the first unpaid source control

The all-direction response (4.2), the two-wall source row (4.6), and
the explicit transverse defect (5.3)--(5.8) are complete calculations
for the SAME canonical f and the SAME original q,r. The translation
test is transparently dependent through (7.3)--(7.4). A transverse
direction has instead the computed normal-map commutator D_Xr.
Its full orbit cannot lie in the finite conormal space, by (6.2).
The independent variable-vector test retains a transverse bulk,
both whole-wall terms, and the nonzero-plane corrections in (8.4)--(8.8).
The actual outgoing phase responses have the explicit correction and
radiation cross matrix (9.7)--(9.11). Transferring shell form
orthogonality to outgoing radiation orthogonality requires B=0;
this additional condition has not been proved or refuted here.

The remaining specific question is whether the actual canonical
response t is orthogonal to the complements (I-Pi_R)D_X^n r and the
corresponding mixed transverse angular derivatives, or whether the
full real mixed quantities in (8.4),(8.8) give an opposite bound to
(9.1). Neither statement has been established. They cannot be replaced
by merely observing F(E)=0, the positive outgoing quantity (4.11), or
the algebraic noncontainment (6.2). Noncontainment does not ensure a
nonzero pairing with the actual t, and a positive imaginary power does
not control a real cross correlation.

There is no physical counterpair, source prescription, new geometry,
changed frequency, extra observed incidence, or nonresonance assumption.
All identities take place on the whole Omega, G_-, or G_+ and on their
complete physical walls. No hidden-fluid equality or physical PDE
inside either material has been used. This is a whole spatial author
probe and an exact boundary of the tested implication, not general N
closure or an accepted new fact.
