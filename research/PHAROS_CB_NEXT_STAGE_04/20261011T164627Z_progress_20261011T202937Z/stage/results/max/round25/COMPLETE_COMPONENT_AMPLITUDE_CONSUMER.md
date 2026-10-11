# Complete-component amplitude and actual-source consumer

Worker max, round25, stage20261011T164627Z. Execution backend: PHAROS.
AUTHOR PROOF ATTEMPT — UNVERIFIED. No native fact submission is authorized
or made in this round. This is one integrated candidate, not a fact graph
node. MAIN14, MAIN17, MAIN18 and the older phase notes are author material,
not premises. Their carrying arguments are checked below.

## 1. Fixed setting, notation and complete candidate statement

Fix k>0 and d in S^2 before choosing two nonempty bounded open obstacles
D_- and D_+ with closure(D_-) compactly contained in D_+. Their complete
boundaries Gamma_- and Gamma_+ are smooth, embedded and one-sided. Each
material is path connected, and each complete boundary and own exterior
G_±=R^3 minus closure(D_±) is connected. Use only the coefficient-one plane
p(x)=exp(ik d.x). Suppose the sound-soft outgoing total fields U_±=p+s_±
have equal complete complex far fields, with
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).

By fact ccec61f8b1a236b2 the SAME original U=U_- is smooth on the complete
closed shell Omega=D_+ minus closure(D_-), solves (Delta+k^2)U=0, and is
zero on both walls. Put q=partial_nu- U and r=partial_nu+ U, where nu_±
point out of the respective material. Thus the shell outward normals
are -nu_- and nu_+. Set L=Delta+k^2,

    rho=|U|, J=Im(conjugate(U)grad U), Z={x in Omega:U(x)=0},
    w=|J|^2/rho^3 on Omega minus Z, and w=0 on Z.

Let R be the regular real analytic hypersurface locus of Z with grad U
nonzero, and E=Z minus R. Fact184062570f94c998 supplies ONLY the interior
geometry: E is locally H^2-null, R is locally a smooth sheet and Z has
zero volume. R may be empty. No estimate from that fact is passed to a
physical wall. All area integrals below are Euclidean H^2 integrals.

Let C range over EVERY complete connected component of Omega minus Z,
including any component touching neither physical wall. Define rho_C=1_C rho
and V_C=1_C U, both zero on all of R^3 outside C. On an oriented sheet
patch let t be signed distance, n_R point toward t>0, and
a_R=partial_nR U on the sheet. Each connected local side belongs to one
component. Let i_C^+,i_C^- in {0,1} indicate its membership in C. Both may
be one. Write m_C=i_C^++i_C^- and j_C=i_C^+-i_C^- on that patch.

At a noncritical physical-wall point, its inward shell collar has U!=0
and belongs to a unique C. Let b_C^- indicate that C on {q!=0} in Gamma_-,
and b_C^+ on {r!=0} in Gamma_+. Assign both indicators zero on their
critical sets. These are Borel functions, locally constant wherever
the corresponding conormal is nonzero. Define the positive boundary measure

    beta_C=m_C |a_R| H^2|R
               +b_C^- |q| dS|Gamma_-+b_C^+ |r| dS|Gamma_+,
    M_C=beta_C(R^3),
    I_C=integral_C w,           E_C=integral_C rho w.

Here R sheet formulas are orientation independent after the indicated
side changes. I_C and E_C are DIFFERENT phase energies. No global argument
of U is chosen in these definitions.

The candidate necessary-condition and consumer statement is as follows.

(a) Each rho_C is globally Lipschitz and belongs to H_0^1(C) by restriction,
with weak gradient 1_C grad rho after extension. There is a finite positive
measure, obtained along a full amplitude-cutoff limit,

    nu_C=L rho_C=1_C w dx+beta_C,
    nu_C(R^3)=k^2 integral_C rho.                         (1.1)

It gives zero mass to E and to all critical points on either physical
wall. The complete sheet multiplicities are precisely 0,1,2. All displayed
weighted integrals are finite. The independent component-period conclusion
of fact e1a550f65eb9c368 gives

    I_C>0, E_C>0,       M_C<k^2 integral_C rho.           (1.2)

There are initially at most countably many C, and without assuming a finite
count one has

    sum_C rho_C=rho,
    sum_C nu_C=nu,
    sum_C beta_C=2|a_R|H^2|R+|q|dS|Gamma_-+|r|dS|Gamma_+,(1.3)

where nu is EXACTLY the accepted full-shell measure of a47c11bc04d476f2.
Each nu_C is dominated by nu. The sum at a sheet is two regardless of
whether its two sides have the same component label.

(b) The full complex source of V_C is the finite complex measure

    S_C=L V_C=j_C a_R H^2|R
                     +b_C^- q dS|Gamma_- -b_C^+ r dS|Gamma_+.
                                                               (1.4)

It has no exceptional or critical-wall remainder and satisfies

    0<||S_C||_TV<=M_C<k^2 integral_C rho,
    sum_C S_C=q dS|Gamma_- -r dS|Gamma_+.                (1.5)

The equalities in (1.4) must retain the two INTERNAL side sources. When
both sides belong to C they cancel as complex sources, while their
amplitude masses add. In particular beta_C need not equal |S_C|.
If C has no nonzero physical-wall source portion, then it necessarily has
a singly owned regular sheet portion of positive |a_R|-weighted area.
This does not promote C to an admissible physical obstacle.

Let Phi_k(z)=exp(ik|z|)/(4pi|z|) and K_k(z)=cos(k|z|)/(4pi|z|).
With the Fourier convention hat f(xi)=integral exp(-i xi.x)f(x)dx,

    Phi_k*nu_C=K_k*nu_C=-rho_C,
    Phi_k*S_C=K_k*S_C=-V_C,
    hat nu_C(k theta)=hat S_C(k theta)=0, theta in S^2.  (1.6)

These are continuous pointwise potential identities, not outgoing
estimates for separately truncated physical wall loads.

For x in C put psi(x)=U(x)/rho(x). Define sigma_C with S_C=sigma_C beta_C:
on a sheet with m_C>0 it is (j_C/m_C)a_R/|a_R|, on a selected inner wall
it is q/|q|, and on a selected outer wall it is -r/|r|. Values elsewhere
do not matter. In particular sigma_C=0 on a doubly owned sheet, and
|sigma_C|<=1. The complete localized comparison is

    (K_k*(1_C w dx))(x)
       +integral K_k(x-y)[1-Re(conjugate(psi(x))sigma_C(y))]
                                                    d beta_C(y)=0. (1.7)

All terms are finite. The bracket is nonnegative; the kernel has both
signs. The retained source is the original one:

    U(x)=p(x)-integral_Gamma_- Phi_k(x-y)q(y)dS_y,
    grad U(x)=ik d p(x)-integral_Gamma_- grad_x Phi_k(x-y)q(y)dS_y,
    r(x)=ik(d.nu_+(x))p(x)
               -integral_Gamma_- partial_nu+(x)Phi_k(x-y)q(y)dS_y,
    a_R(x)=ik(d.n_R(x))p(x)
               -integral_Gamma_- partial_nR(x)Phi_k(x-y)q(y)dS_y.
                                                               (1.8)

The last two formulas are evaluated on the outer wall and the interior
sheet respectively; the full incident terms remain. There is no free
choice of q,r,a_R,C or sigma_C.

(c) Let lambda_j be the complete Dirichlet Laplace spectrum of the smooth
bounded shell, repeated with all multiplicities and ordered increasingly.
Let N_le and N_lt count its eigenvalues respectively <=k^2 and <k^2.
For ANY finite collection of M distinct components,

    3M<=N_le,                 M<=N_lt.                  (1.9)

Consequently the actual number of components is finite, and at most
min(floor(N_le/3),N_lt). This conclusion is proved after (a), not assumed
in constructing or classifying its measures. No resonant eigenspace is
removed. In particular lambda_3(Omega)<=k^2 and, by zero extension,
lambda_3(D_+)<=k^2. These statements impose no uniform bound over CB
geometries.

(d) For real smooth 2pi-periodic F,G define u_F=rho F(arg U) on C,
zero elsewhere, with periodic functions evaluated through U/rho. Then
u_F belongs to H_0^1(C). With

    b_C(v,z)=integral_C (grad v.grad z-k^2 vz),

the whole phase form and its energy pushforward are

    (U/rho)_*(1_C rho w dx)=E_C dtheta/(2pi),
    b_C(u_F,u_G)=(E_C/(2pi)) integral_0^(2pi)(F'G'-FG)dtheta. (1.10)

The map F->u_F is injective. On real phase polynomials the negative index
is one and the radical has dimension two, generated respectively by
1 and by cos(theta),sin(theta). Thus the largest nonpositive form
subspace in this family has dimension three. The same index conclusion
holds for smooth periodic F by the Fourier argument below. In contrast,
(u_F,u_G)=integral_C rho^2 FG has no established uniform phase pushforward;
the higher harmonics are not asserted to be eigenfunctions.

This is a scoped necessary-condition theorem at AUTHOR status. Part (1.10)
reuses the OLD stage03 MAIN28/max14 mechanism, and (1.9) reuses the classical
real-eigenfield/min-max mechanism recorded in C029. Neither is advertised
as a new uniqueness bridge. The actual-source comparison (1.7) supplies
no independently opposing estimate. The exact missing input is discussed
in Sections 7 and 9.

## 2. Direct construction and countable reconstruction

Choose smooth nondecreasing H:R->[0,1], zero on (-infinity,1] and one
on [2,infinity). For epsilon>0 put

    beta_epsilon(t)=integral_0^t H(s/epsilon)ds, t>=0,
    T_epsilon=1_C beta_epsilon(rho), extended by zero.

Every relative boundary point of C inside Omega is a zero of U: a small
ball at a nonzero point lies in the open nonzero set and in one connected
component. At physical walls U is zero. Therefore the closure of
{x in C:rho(x)>=epsilon} is a compact subset of C. At any point outside C
on which rho=0 the cutoff vanishes in a neighborhood. On the nonzero set
rho is smooth and component membership is locally constant. These facts
prove T_epsilon belongs to C_c^infinity(C), hence also to C_c^infinity(Omega)
after extension. No regular level, perimeter or boundary trace theorem
for C is needed.

On C, the two real-coordinate chain rule and LU=0 give

    Delta rho=w-k^2 rho,
    Delta T_epsilon=lambda_epsilon
                       -k^2 1_C H(rho/epsilon)rho dx,
    lambda_epsilon=1_C[H(rho/epsilon)w
                  +epsilon^-1 H'(rho/epsilon)|grad rho|^2]dx>=0.
                                                               (2.1)

Testing with a smooth function equal to one near the complete closed
shell gives

    lambda_epsilon(R^3)
        =k^2 integral_C H(rho/epsilon)rho<=k^2 integral_C rho. (2.2)

The uniform difference |T_epsilon-rho_C|<=2epsilon tends to zero.
Its full-space gradient is 1_C H(rho/epsilon)grad rho, bounded by the
fixed global bound on |grad U|. A uniform limit of these globally
Lipschitz functions is Lipschitz. Dominated convergence of the gradients
and of the functions proves convergence in H^1(R^3), the gradient formula,
and rho|C in H_0^1(C).

The negative term in (2.1) converges in L^1. Consequently the positive
measures lambda_epsilon converge distributionally along the FULL limit to
L rho_C. Their common compact support and mass bound extend convergence
to continuous tests by uniform approximation. The positive-functional
measure construction is exactly the already-audited argument in
accepted a47c11bc04d476f2, proof Section 0.2: extend the bounded positive
functional from smooth tests to continuous tests on a common closed ball,
and use the finite positive measure representation. This constructs nu_C
and its exact mass; no subsequence is selected.

There are at most countably many C, since disjoint open components contain
distinct rational points. Positivity and the exact masses show that
sum_C nu_C is a finite measure of mass k^2 integral_Omega rho. Also
sum_C rho_C=rho pointwise and in L^1. For a smooth compact test phi,

    sum_C integral phi dnu_C
        =sum_C integral rho_C L phi=integral rho L phi.

The sum is justified by the finite total measure on the left and the
L^1 sum on the right. Thus sum_C nu_C=L rho, which is the accepted nu
of a47c11bc04d476f2. In particular 0<=nu_C<=nu for EVERY C. This
domination will remove exceptional mass without requiring a new estimate
at either physical wall.

## 3. Complete classification, exclusions and strictness

Off Z in Omega, membership in C is locally constant. Equation (2.1)
or direct differentiation gives the volume density 1_C w. The accepted
full-shell theorem gives no mass to E or to either wall-critical set.
Since nu_C<=nu, none of these sets carries nu_C mass. This uses the
FULL physical-wall conclusion of accepted a47, not a wall extrapolation
of the compact-interior result1840.

On a sufficiently small oriented regular sheet chart write

    U(s,t)=t A(s,t),
    A(s,t)=integral_0^1 partial_t U(s,ut)du,

and shrink it until A is nonzero. The two local sides are connected, so
their component indicators are constant. Then

    rho_C=[i_C^+ t_+ +i_C^-(-t)_+]|A(s,t)|.              (3.1)

Integration by parts on t>delta and t<-delta, followed by delta->0,
shows that the jump in the t derivative is
(i_C^++i_C^-)|A(s,0)|. The function-value boundary terms tend to zero
because the function itself vanishes at t=0. The smooth collar Jacobian
tends to the surface Jacobian; its derivatives contribute no delta.
Thus the singular measure is m_C|a_R|H^2 on this patch. A countable chart
cover gives the full orientation-independent formula.

At a noncritical inner wall use shell-inward t, so A(s,0)=q. At a
noncritical outer wall use shell-inward t, so A(s,0)=-r. There is exactly
one shell side in either chart. The same one-sided derivative jump gives
b_C^-|q| and b_C^+|r|. There is no contribution outside the closed shell.
Together with the preceding exclusions these exhaust the measure, proving
(1.1). Its finiteness supplies every weighted surface and volume bound;
no unweighted global sheet-area bound or finite component perimeter is
being asserted.

Fact e1a550f65eb9c368, its explicitly independent clause, supplies on
every C a closed piecewise smooth loop with nonzero integral of
Im(dU/U)=J.rho^-2 dx. Thus J is nonzero somewhere on that loop.
Continuity in C supplies a ball on which both w and rho w are positive.
Hence I_C>0 and E_C>0. Their finiteness follows respectively from nu_C
and rho w<=|grad U|^2. Taking the mass in (1.1) proves (1.2).

Summing the local sheet indicators counts both sides exactly once. The
sum of the wall indicators is one on each noncritical physical wall.
The critical sets have zero measure. This proves the last equality
in (1.3), including the case in which a single C owns both sheet sides.

## 4. Form domains and the complete complex boundary source

For U itself, the functions 1_C H(rho/epsilon)U are smooth with compact
support in C. Their gradients are bounded by a constant times |grad U|:
on the transition rho<=2epsilon, and the derivative term is
epsilon^-1 H'(rho/epsilon)U grad rho. They converge to U in H^1(C)
by dominated convergence. Thus Re U, Im U belong to H_0^1(C), and their
extensions have weak gradients 1_C Re grad U and 1_C Im grad U.
In particular V_C belongs to H_0^1(Omega;C), is globally Lipschitz, and

    <S_C,phi>=-integral_C grad U.grad phi+k^2 integral_C U phi. (4.1)

Complex distributions here pair linearly with the test; no conjugation
is inserted in (4.1).

The local formula at a regular sheet is now

    V_C=[i_C^+ t_+ -i_C^-(-t)_+]A(s,t).

The derivative jump is (i_C^+-i_C^-)a_R. At the two walls it is
b_C^- q and -b_C^+ r. The candidate right side B_C of (1.4) is a finite
complex measure because |j_C|<=m_C and hence |B_C|<=beta_C. It vanishes
on E and the critical walls. Local integration proves S_C=B_C off those
sets. The following removability argument proves that no further
distribution remains there; bounded first derivatives alone would not
justify deleting a distribution supported on an arbitrary surface.

Let Kcrit be the compact critical set on the two smooth walls, and
K=E union Kcrit inside the closed shell. This K is compact. Indeed E is
relatively closed in Omega by fact1840, and a noncritical wall chart has
a zero-free inner collar U=t A with A nonzero, so E cannot accumulate
at a noncritical physical-wall point. Also H^2(E)=0 globally in Omega by
a countable compact exhaustion.

There are smooth cutoffs eta_l, equal to one near K and supported in
shrinking neighborhoods of K, with 0<=eta_l<=1, such that

    |supp eta_l|->0,
    integral_Omega |grad U||grad eta_l|->0.              (4.2)

Here is an explicit construction of the needed weighted estimate.
Cover the compact smooth walls by finitely many graph charts. A grid
of size h in their coordinate planes uses at most A h^-2 squares.
Keeping squares that meet Kcrit and placing smooth radius-A_1 h cutoffs
at critical centers gives a cutoff chi_h equal to one near Kcrit with
support volume O(h) and integral |grad chi_h|<=A_2. Combine bumps by
1-product(1-bump), so its gradient is bounded by the sum of theirs.
Uniform continuity and grad U=0 on Kcrit make the supremum of |grad U|
on this support tend to zero. Its weighted gradient integral tends to
zero. Choose an open neighborhood of Kcrit on which chi_h=1.

The portion of K outside that neighborhood is a compact subset of E
strictly inside Omega. Since H^2(E)=0, it has a finite ball cover with
arbitrarily small sum of squared radii. Radius cutoffs on these balls
give xi with integral |grad xi| bounded by that sum; their volume is
bounded by the largest radius times that sum. Choose all radii tending
to zero. The fixed bound on |grad U| controls the weighted integral.
Combine eta=chi_h+(1-chi_h)xi. Its gradient is bounded by the two
gradients, its support shrinks to K, and it equals one near K. Taking
the two choices to zero proves (4.2).

For a fixed smooth compact test phi, (4.1) and (4.2) give
<S_C,phi eta_l>->0: the grad(phi) term and the zeroth-order term tend
to zero by the support volume, and the phi grad(eta_l) term by (4.2).
Because B_C is finite and |B_C|(K)=0, also
integral phi eta_l dB_C->0. The test phi(1-eta_l) is supported away
from K, where local integration already proves S_C=B_C. Passing to
the limit proves the COMPLETE (1.4), with no leftover distribution.

The total variation is explicitly

    ||S_C||_TV=integral_R |j_C||a_R|
                    +integral_Gamma_- b_C^-|q|
                    +integral_Gamma_+ b_C^+|r|<=M_C.     (4.3)

On a doubly owned sheet j_C=0 but m_C=2. There is cancellation of
opposite complex source phases at the same spatial point; deleting
either side from beta_C would be wrong.

This source cannot vanish identically. For the fundamental solution
L Phi_k=-delta_0, compact support permits distributional convolution
and commutation, giving Phi_k*(L V_C)=-V_C. If S_C=0 then V_C=0,
contrary to U!=0 on the nonempty open C. Thus ||S_C||_TV>0. This
proves (1.5)'s strict lower statement and its wall-free component
consequence. Finally sum_C |S_C|<=sum_C beta_C is finite. Summing
(4.1), or summing the side coefficients, gives its physical source
identity: internal sheet differences cancel, the complete q and -r
remain. No component has become a new exterior scattering problem.

## 5. Exact localized potentials and actual-source consumer

The same compact convolution identity gives Phi_k*nu_C=-rho_C.
All convolutions have finite continuous representatives. Indeed accepted
a47's positive measure nu obeys, from its Lipschitz amplitude and a ball
cutoff,

    nu(B_t(x))<=A t^2, 0<t<=1.

For precision, test L rho with a nonnegative cutoff equal to one on B_t,
supported in B_2t and with gradient O(1/t). The gradient contribution is
at most A||grad rho||_infinity t^2 and the mass term at most
A k^2||rho||_infinity t^3. Since nu_C and |S_C| are dominated by nu,
the same bound holds for them. Dyadic shells yield
integral_(|x-y|<t)|x-y|^-1 dnu(y)<=A' t. The omitted diagonal kernel
therefore tends uniformly to zero; the truncated kernels are continuous.
This proves finiteness and continuity, and absolute convergence of the
integrals in (1.7).

Fourier transformation of L rho_C and L V_C gives the two on-sphere
zeros in (1.6). Direct spherical integration gives

    sin(k|z|)/(4pi|z|)
        =k/(16pi^2) integral_S2 exp(ik theta.z)dS_theta.

Its convolution with either measure is zero by those Fourier zeros.
Subtracting this imaginary kernel proves the real-kernel identities
in (1.6). They retain ALL internal sources in (1.4). In particular,

    integral_R exp(-ik theta.x)j_C(x)a_R(x)dH^2_x
      +integral_Gamma_- exp(-ik theta.x)b_C^-(x)q(x)dS_x
      -integral_Gamma_+ exp(-ik theta.x)b_C^+(x)r(x)dS_x=0. (5.1)

This is the complete component cancellation. It does not say that
its restricted inner or outer physical source separately has zero far
field, or allow replacing (5.1) by the original global equality of the
two complete physical far fields with internal terms deleted.

At x in C multiply K_k*S_C=-V_C by conjugate(psi(x)) and take the real
part. Then subtract K_k*nu_C=-rho_C. This proves (1.7) with the exact
sigma_C in Section 1. If sides are kept separately, a positive sheet
side has phase a_R/|a_R| and a negative side has phase -a_R/|a_R|;
their weighted mean is precisely sigma_C. Thus its modulus can be zero,
and treating it as a unit phase on every boundary point is not valid.

The source representation (1.8) is accepted in a47; differentiating at
interior sheet points or the separated outer wall gives its two normal
formulas. Consequently (1.7), (5.1), w and every boundary weight are
functions of the SAME original complete q, unit incident plane and
physical geometry. The only immediate absolute estimate is, for example,

    integral_C rho <= |C|+integral_Gamma_- |q(y)|
                           integral_C (4pi|x-y|)^-1 dx dS_y. (5.2)

The inner volume kernel is finite even when y is on the actual inner
wall. This bounds the upper side of (1.2); it gives no opposing lower
bound for M_C. Outgoing nonnegative imaginary-kernel radiation does
not control the negative part of the real cosine kernel in (1.7).
Source cancellation in (5.1) is the localized version of the previously
recorded complete cancellation, now with every actual interior side.
It is not a new independent sign estimate.
