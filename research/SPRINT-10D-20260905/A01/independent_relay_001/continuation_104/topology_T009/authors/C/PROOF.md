# Radiation rigidity and the remaining joint correction gap

AUTHOR_RESEARCH; independent review and service verification NOT_SUBMITTED.
This is a bounded C104 Author C derivation, not a proof of CB or SC.

## 1. Definitions and actual state boundary

Normalize y=k O^T x, Oe3=d, without changing the original k or d.
The normalized plane is p(y)=exp(i y3). A and B are bounded smooth
axisymmetric materials with closure(A) strictly inside B, connected
exteriors, and connected shell Omega=B minus closure(A). For the C104
route both are ball-like, have no shared wall, and A has true barycenter
zero. The conclusions below do not require reflection symmetry, a finite
wall expansion, or analyticity of a selected family of roots.

P_D denotes the actual full outgoing exterior Dirichlet solver. Put

    U_D[f]=f+P_D[-f|boundary D],
    M f=U_A[f]|boundary B,
    q_B[f]=partial_nuB U_B[f]|boundary B.

All normals point out of their own material. B's wall lies in A's fluid;
no field is evaluated in another material. Only the P_D term is outgoing.
All incident fields in this proof are entire. All source and boundary
spaces are complex unless a real restriction is stated explicitly.

Let E be the COMPLETE axial Dirichlet shell eigenspace at eigenvalue 1.
The principal claim assumes dim_C E=2, not merely a two-dimensional
chosen subspace. Choose a real L2(Omega) orthonormal basis phi1,phi2;
write alpha_j=partial_nuA phi_j and beta_j=partial_nuB phi_j. The true
surface Gram matrix Gamma_ij=integral_B beta_i beta_j is positive definite
by boundary Cauchy uniqueness. Its physical projection is

    T c=sum c_j beta_j, Pi=T Gamma^-1 T*, R(f)=(I-Pi)q_B[f].

At a shell with H=I on this complete cluster, R(f)=0 iff M f=0. The
forward direction glues the unique shell eigenfunction with normal q_B[f]
to U_B[f], with no interface source, then applies exterior uniqueness.
The reverse uses the actual U_A[f] and its full two Cauchy datasets.
This is the correctly sourced old membership equivalence; it is not a
new result of this lane. In particular q_B is NEVER replaced pre-collision
by partial_nuB U_A[f]. The exact transfer of the latter is

    partial_nuB U_A[f]-q_B[f]=Lambda_B^out M f.

Fix an ACTUAL complete zero state M g=0, g=(1-t)q_z+t p, t>0, with
c1=c2=0. No candidate numerical state is substituted for this assumption.
The already declared old selected small-positive-t states are the only
positive-t state origin available in the task; their existence retains
the entire C095 hypotheses. This proof is conditional on a state actually
having those full properties and does not re-certify the old section,
produce a selected C2 path, or claim an attained half/plane state.

For fixed seed constants a and H_l(a), write zeta=u+i v and

    q_z(y)=e^(i chi-iz) int_S2 exp(i y.omega) exp(iz mu)
                  [C0+C3 zeta P3(mu)] d omega/(4pi),
    C0=-i H0(a), C3=H3(a), mu=omega3.

Both C0 and C3 are nonzero by the real radial Wronskian. This is exactly
the task's translated regular source, not a choice of shell coefficients.
For the source-coordinate statements assume zeta !=0. Every prescribed
v>0 satisfies this, but no new positive-v state interval is proved.

## 2. Lemma: decay, uniqueness, and the two real plane phases

An entire Herglotz wave with C-infinity density on S2 is O(1/r) on real
space. The same holds for every fixed spatial derivative. To see this,
rotate the pole to x/|x| and integrate first around the azimuthal circle.
The circle average of a smooth density is a smooth function of the pole
coordinate s in [-1,1], including its endpoints. One integration by parts
in int_-1^1 exp(i r s)A(s)ds gives the bound. The bounds are uniform in
the pole rotation, by compactness of SO(3). Equivalently smooth local
coordinates at the two poles show that the circle average has an even
Taylor expansion in the transverse radius, hence is smooth in s.
For fixed q_z and its parameter derivatives these facts apply directly
to the displayed smooth exponential-polynomial density. Uniformity for
unbounded z is not asserted.

Every smooth outgoing scattered field of a bounded obstacle is O(1/r):
its Green representation on a fixed enclosing sphere has smooth Cauchy
data and outgoing kernels with this bound. Complete spherical expansion
also proves that zero far field forces an outgoing solution to vanish.
An entire outgoing Helmholtz solution is zero: imaginary Green flux on
each ball is zero, while at infinity it is the nonnegative squared full
far-field norm. The complete outgoing expansion and unique continuation
then imply vanishing. No finite mode test is used here.

Finally Re U_g and Im U_g are linearly independent over R in Omega.
Any real linear relation propagates to the entire connected exterior
of A. Since U_g=t exp(i y3)+O(1/r), evaluation along (R,0,s), R to
infinity, gives t(a cos s+b sin s)=0 for every fixed s. Use s=0,pi/2.
Unique continuation is legitimate entirely in fluid: exp(w) times a
Helmholtz solution in y is harmonic in (y,w), giving local analyticity
and propagation of a zero on a connected domain. Therefore these two
real fields form a basis of the real E when its complex dimension is 2.

## 3. Lemma: no matched decaying entire incidence in the rank-two case

Let h be an entire smooth axial Herglotz wave. If M h=0, then h=0.
Indeed U_A[h]|Omega lies in E, so for complex a,b,

    U_A[h]=a Re U_g+b Im U_g

on Omega. Unique continuation gives this equality throughout A's true
connected exterior. The left side is O(1/r). Its limits along the same
transverse rays give a=b=0. Thus U_A[h]=0 and h=-P_A[-h|A] is outgoing
outside A. Since h is entire it is zero by section 2. This argument
does not impose an outgoing condition on Re U_g or Im U_g.

More generally, if the complete axial eigenspace has dimension m, the
complex space of matched smooth axial Herglotz incidences has dimension
at most m-2 at a positive-t matching state. Its injection h to U_A[h]
has image in E. That image intersects the complex span of Re U_g and
Im U_g only at zero by the ray argument, proving the dimension bound.
This is an upper bound, not an assertion that m-2 modes are attainable.
In particular the rank-two zero-kernel conclusion MUST NOT be continued
past a cluster crossing with m>2, or applied to the full three-dimensional
seed kernel of dimension eight. At t=0 its plane-phase argument fails.

## 4. Lemma: uniqueness of the task incidence on one fixed pair

For a fixed pair obeying the hypotheses and matching a positive-t g,
any matched field f=tau p+h with h smooth axial Herglotz satisfies

    f=(tau/t)g.

Subtract that multiple of g. The difference is a matched smooth Herglotz
wave and vanishes by section 3. Tau may be complex in this diagnostic
statement; this does not authorize complex controls in the task.

Consequently a fixed pair can match at most ONE task parameter tuple
(t,u,v,chi,z) with 0<t<1, zeta !=0, modulo chi by 2pi. To prove the
nonlinear assertion, suppose it matches two such tuples. Then

    q_(z2)(zeta2,chi2)=rho q_(z1)(zeta1,chi1),
    rho=t2(1-t1)/(t1(1-t2))>0.

Equality of Herglotz fields implies equality of their axial densities.
For completeness, differentiating their restrictions to y=s e3 at s=0
shows equality of every polynomial moment on [-1,1]. Polynomials uniformly
approximate continuous functions there (the Bernstein-polynomial variance
bound proves this directly); testing the continuous density difference
against its conjugate gives zero L2 norm. Thus the densities agree.

After removing the nonzero common factors, exp(i(z2-z1)mu) times one
nonzero polynomial of degree three is another polynomial of degree at
most three. Four differentiations give (D+i(z2-z1))^4 P=0. If z2-z1
is nonzero, this operator on degree-at-most-three polynomials is triangular
with nonzero diagonal (i(z2-z1))^4, a contradiction. Hence z2=z1.
The nonzero constant coefficient C0 then forces rho=1 and chi2=chi1
modulo 2pi. The P3 coefficient forces zeta2=zeta1, and rho=1 gives
t2=t1. No source-normal coefficient was freely chosen.

Also q_z is nonzero, so M q_z !=0 at every such positive-t rank-two
state. Thus for 0<t<1,

    M p=-(1-t)M q_z/t !=0.

If the fixed pair matches the endpoint p, it matches no task incidence
with t<1. A smooth Herglotz source alone cannot match this same pair.
These are fixed-pair restrictions only. They do not rule out any changed
pair, do not exclude t=1 itself, and do not produce t=1/2.

## 5. Lemma: actual source differential and necessary wall cost

At a fixed attained interior state 0<t<1, let all rates be real and set
epsilon=1-t, delta zeta=delta u+i delta v. The COMPLETE incident rate is

    f=(p-q_z)delta t
          +epsilon[q_u delta u+q_v delta v+i q_z delta chi+Dq_z delta z],
    D=partial_3-i, q_v=i q_u.

If M f=0, then h=f-(delta t/t)g is a matched smooth Herglotz field, hence

    h=epsilon delta q_z-(delta t/t)q_z=0.

Its actual density, after its nonzero exponential factor is removed, is

    [i epsilon delta chi-delta t/t](C0+C3 zeta P3)
      +epsilon C3 delta zeta P3
      +i epsilon delta z (mu-1)(C0+C3 zeta P3).             (5.1)

The degree-four coefficient gives delta z=0 since epsilon C3 zeta is
nonzero. The constant coefficient then gives delta t=delta chi=0
because the rates are real. The degree-three coefficient gives
delta u=delta v=0. With fixed v simply omit delta v. Therefore the
true fixed-geometry full source differential has real rank five (four
for fixed v). This is NOT a two-row rank or a shape-quotient rank.

Let f_j denote these exact source columns and define their ACTUAL full
response Gram matrix

    G_ij=Re int_B conjugate(M f_i) M f_j dS.

It is positive definite by (5.1). Write m_S=sqrt(lambda_min(G))>0.
This notation records a mathematically positive state-specific number,
not a numerical evaluation, uniform bound, or computational certificate.
Let a=partial_nuA U_g, b=partial_nuB U_g and E_AB=Tr_B P_A. The genuine
normal derivative is

    L(h_A,h_B)=-E_AB(a h_A)+b h_B.

It maps real L2 normal speeds to L2(B), with finite bound

    ||L h|| <= K_S (||h_A||_L2(A)^2+||h_B||_L2(B)^2)^(1/2),
    K_S=[||E_AB M_a||^2+||b||_infinity^2]^(1/2).

The transfer is smoothing across the strictly separated actual surfaces
and includes the entire outgoing response. For any actual differentiable
joint zero path through this state, Lh+Mf=0 implies the NECESSARY cost

    ||h||_L2(A)oplusL2(B) >= (m_S/K_S)|delta(t,u,v,chi,z)|.       (5.2)

A zero K_S is impossible because b is not identically zero by Cauchy
uniqueness and t>0. Formula (5.2) applies also to centered legal tangents,
which additionally obey the true barycenter relation. It supplies no
upper bound, no tail inverse, and no nonintegrable cost. Positive m_S
alone is compatible with finite continuation cost.

There is also a local finite-difference version, with no assumed C2
selection of roots. Use normal C^(2,alpha) graphs h about THIS fixed
state and its exact outgoing solver, and a local real source chart
theta=(t,u,v,chi,z). Pull the outer trace isometrically using its true
area Jacobian. The full forward map F(h,theta) is C2 locally, so

    F(h,theta+eta)=Lh+J_S eta+O((||h||_C2alpha+|eta|)^2).

This follows by pulling the full exterior equation to fixed collars,
retaining transformed energy/mass and the FULL spherical outgoing DtN,
then a local operator inverse and separated observation regularity.
It is the C069 full physical forward argument, not an inverse for the
matching equation. At the base F=0, the area derivative multiplies zero;
it is retained in the second-order remainder. Hence for sufficiently
small h,eta, F=0 implies ||h||_C2alpha >= c_S |eta| for some c_S>0.
Indeed choose the neighborhood so the remainder is at most
(m_S/2)(||h||+|eta|), and absorb the eta term in m_S|eta|<=||Lh||+error.
No value or extension range of c_S is asserted.

At t=1 the four auxiliary columns disappear identically. The only
effective displayed column is p-q_z, with M(p-q_z)=-M q_z !=0.
Thus a hypothetical attained endpoint has a positive necessary wall
cost for a nonzero t rate and finite differentiable auxiliary parameters.
No endpoint is postulated as an actual available base for estimates.
At t=1/2 the interior formulas apply IF such a state is supplied; none
is supplied or constructed here.

## 6. Joint feedback test and the first failed inference

Direct Green reconstruction confirms the lead author identity, with
actual measures and the material normals above:

    T*(Lh+Mf)=-D(h)c,
    D_ij=int_A h_A alpha_i alpha_j-int_B h_B beta_i beta_j,
    T*Mf=0.

If Lh+Mf=0 then D(h)=0, since [Re c,Im c] is invertible. Conversely
D=0 supplies only the entire beta moments, not the whole complex trace.
The finite source rank in section 5 measures ||Mf|| BEFORE allowing Lh;
it gives no positive lower bound for distance(-Mf,ran_R L restricted to
the full spectral tangent), nor for the old two-row compatibility after
the complete high solve. This is the FIRST FAILED INFERENCE of the
radiation-rigidity attempt to become a joint obstruction.

There is a physical check of this distinction. The actual source-center
column epsilon M Dq_z is NONZERO by section 5, but the exact differentiated
translated field gives L tau=+epsilon M Dq_z, tau_i=e3.nu_i. Thus h=-tau
cancels the z-rate-one full response in uncentered coordinates. Returning
to the true barycenter gauge exchanges this translation for the source
center; it yields no new permitted centered control and no obstruction.
This is the corrected C103 sign, not an arbitrary operator example.
It is included only as a stress test of the false inference, not as a new
translation construction. More general centered shape cancellation is
still undecided; no assertion that it is possible or impossible is made.

In the old full high system the same loss of information is explicit:
high rows are solved, but the physical remaining scalar residual is

    d=d1(P1-omega1 P0)+d2(P2-omega2 P0),
    omega_j=int_B (true pulled weight) Pj / int_B (true pulled weight).

The full complex residual is reconstructed using the actual normal and
phase projection. Its generally nonzero weighted constant row cannot
be absorbed into a quadratic remainder. Source-to-tail and tail-to-core
terms determine d1,d2. No lower bound for these rows follows from m_S.
Adding a spectral normal correction changes the high rows again; the
new complete high correction can cancel that added direction. Neither
source rank nor three spectral directions estimates this feedback.

## 7. Main conditional proposition and scope

For every actual smooth strictly nested axial complete zero state for
the exact task incidence with t>0 and complete axial shell dimension two,
the only matched smooth axial Herglotz incident is zero. Consequently
the same fixed pair determines its legal interior source parameters
uniquely and has the state-local necessary geometry costs of section 5.
At a complete axial dimension m crossing the valid kernel bound is only
m-2. Full three-dimensional multiplicities are retained separately.

Proof: sections 2-5. This proposition is a complete author derivation
under its explicit hypotheses. It is not independently accepted and is
not offered as the C104 carrying result: it neither supplies a new actual
zero-control state region nor excludes the joint geometry/source route.

The first open JOINT arrow is a source-specific estimate for the full
real spectral-tangent correction of the actual affine/phase source load,
including all radiation, high/low/weighted-constant rows and nonlinear
analytic/geometric budgets, on an attained state set beyond old SECTION.

Reproduction is by the full PDE identities and exact polynomial (5.1).
No floating computation, finite angular solver, model probe, numerical
near-root, external paper theorem, reviewer, or verification service is
used. All claims of positivity are qualitative unless explicitly given
as formulas; no missing numerical margin is implied to have been computed.
