started_at_utc: 2026-10-21T13:41:08.763856+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a15eb1-c06c-70a1-85a1-f0feda498018
--------
user
Run_id: 20261021T134108Z_e926e5db522f. Statement: Let m>=1 be an integer, and let B_1,...,B_m be a finite collection of
nonempty bounded strictly convex open subsets of R^2 whose complete
boundaries are real-analytic embedded
Jordan curves with everywhere positive curvature. Fix 0<s_0<=s_1<infinity
and 0<=Z<infinity. Let calC be the collection of all bodies

    B=s R B_j+z,
    1<=j<=m, s_0<=s<=s_1, R in SO(2), |z|<=Z.

For B in calC, K>0, and alpha in S^1, let u_(B,K,alpha) be the actual total
sound-soft field for the coefficient-one incident wave exp(iK alpha.x):
it solves (Delta+K^2)u=0 in R^2\closure(B), has zero trace on the entire
boundary, and u-exp(iK alpha.x) satisfies the outgoing Sommerfeld condition.
Let nu_B be the material-to-fluid normal and put

    w_(B,K,alpha)=K^(-1) partial_nu_B u_(B,K,alpha),
    W_(B,K,alpha)=(Re w_(B,K,alpha), Im w_(B,K,alpha))^T,
    h_B(a)=max_(x in closure(B)) a.x,
    Gamma_B(a,r)={x in boundary(B): h_B(a)-a.x<=r}.

All matrix inequalities below are inequalities of real symmetric quadratic
forms. The identity matrix of order two is I_2.

For every fixed r>0 there are constants c,C,M,K_0>0, depending only on the
finite reference list, s_0,s_1,Z and r, such that, for every B in calC,
K>=K_0 and alpha,a in S^1,

    integral_Gamma_B(a,r) W_(B,K,alpha) W_(B,K,alpha)^T ds
        >= c exp(-C K) I_2,                                      (1)
    integral_boundary(B) |w_(B,K,alpha)|^2 ds <= M.                 (2)

Moreover, fix a separation delta>0. For each reference boundary let
kappa_j(x)>0 denote its curvature, and define

    rho_* = s_0 min_(1<=j<=m) min_(x in boundary(B_j)) 1/kappa_j(x),
    r_delta=min(delta/4,rho_*/16).

Use the constants c,C,M,K_0 from (1)--(2) with r=r_delta, and set

    K_1=max(K_0,1),
    A=[C+1+max(0,log(8M/c))]/(6r_delta).

These constants depend only on the reference list, s_0,s_1,Z and delta.
Fix any original k>0 and d in S^1, any L>0 with kL>=K_1, and any
B_-,B_+ in calC satisfying

    h_(B_+)(a)-h_(B_-)(a)>=delta for every a in S^1.               (3)

Set D_L=L B_- and Omega_L=L B_+. For j in {D_L,Omega_L}, let
U_j(x)=exp(ik d.x)+s_j(x) be its independently solved total field:
(Delta+k^2)U_j=0 in R^2\closure(j), U_j=0 on boundary(j), and s_j
satisfies the outgoing two-dimensional Sommerfeld condition. Let nu_j
point from j into its exterior, and define

    q_j=partial_nu_j U_j, Q_j=(Re q_j,Im q_j)^T,
    P_j(tau,a)=integral_boundary(j)
                    exp(2tau a.x)(a.nu_j) Q_j Q_j^T ds.

Then

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L
           exp(2L tau(h_(B_+)(a)-r_delta)-CkL) I_2>0
       for every tau>=A k and every a in S^1.                    (4)

In (4), >0 means positive definite, simultaneously for every nonzero real
phase vector. The constants are independent of k,L, of the chosen members
of calC, of d, and of tau in this entire tail. No zero-weight equality is
assumed. No equality of full far fields is asserted. The additional
analyticity and convexity here restrict this auxiliary result only; they
are not added to the project's original target.. Proof:
### 1. Exact scope of the external input

We use the following two local/physical estimates, with their meanings
expanded here. Neither is a theorem about an arbitrary assigned density.

**Physical convex-current estimate.** On one fixed C-infinity strictly
convex planar body B with positive curvature, write its actual normal
derivative as

    partial_nu u_(B,K,alpha)(x)
      =K exp(iK alpha.x) V_B(K,alpha,x).

For K sufficiently large, uniformly in alpha and x,

    |V_B(K,alpha,x)|<=C_B.                                      (5)

For every eta>0, on alpha.nu_B(x)<=-eta one has

    V_B(K,alpha,x)=2i alpha.nu_B(x)+O_eta(K^(-1)),                 (6)

uniformly in alpha and x. The normal is outward from the obstacle. V is
the demodulated total-field normal derivative, not an arbitrary potential
density. Here and below an illuminated margin eta can be restricted to
0<eta<1; larger margins either reduce to this case or give an empty set.

Sources: Ecevit--Reitich, *Analysis of multiple scattering iterations for
high-frequency scattering problems. I: The two-dimensional case*, MPI-MiS
preprint 137/2006, Theorem 2.1 and (2.12), with incidence alpha explicit;
published Numer. Math. 114 (2009), 271--354, DOI
10.1007/s00211-009-0249-z, Theorem 2.1, Corollary 2.1, and Theorem 3.3
(3.43). Dominguez--Graham--Smyshlyaev, *A hybrid numerical-asymptotic
boundary integral method for high-frequency acoustic scattering*, Numer.
Math. 106 (2007), 471--510, DOI 10.1007/s00211-007-0071-4, Section 5:
Theorem 5.4 with n=0 gives (5); (5.13)--(5.15), with their proof, identify
the leading illuminated coefficient in (6). All these source sections have
been read. In DGS07 (1.1) and (5.1), their v is partial_nu of the TOTAL
field and their V is exactly the V defined here. In ER09 (2.5)--(2.7),
their eta is the same normal derivative and eta^slow=K V. Thus (3.43)
is precisely an O(K^(-1)) remainder after our normalization. The
nonuniqueness at interior resonances of ER09's integral equation (2.4)
does not change the actual exterior current. ER09 pp.277--278 gives the
combined-field equation (2.6) and states that the expansions do not depend
on invertibility of (2.4). No nonresonance hypothesis is imported.

The incident-direction uniformity is contained in the parameter-explicit
ER06 Theorem 2.1 (2.12). In its notation the coefficient functions
b_(p,q)(alpha,x) and Z(alpha,x) are smooth, Z is positive on the
illuminated side and has a simple zero at each tangency, and its remainder
bounds have constants independent of alpha. In particular the P=Q=0
case is

    K V=K^(2/3)b_(0,0)(alpha,x) Psi(K^(1/3)Z(alpha,x))+R_(0,0),
    |R_(0,0)|<=C_B.

On the real line Psi(t)=O(1+|t|); this follows from its positive-side
expansion and its negative-side decay in ER06 (2.13), with boundedness on
a compact t-interval. Compactness of S^1 times boundary(B) then gives (5).
On {alpha.nu<=-eta}, the continuous positive function Z has a positive
minimum. There Psi(t)=a_0 t+O(t^(-2)), so the preceding formula gives
V=a_0 b_(0,0)Z+O_eta(K^(-1)) uniformly in alpha. The illuminated
coefficient identification in DGS07 (5.13)--(5.15), or equivalently
ER09 (3.43), is a_0 b_(0,0)Z=2i alpha.nu. This proves the stated uniform
form of (6). Only these two consequences of the full current expansion
are used; no relative shadow asymptotics or lower creeping estimate is used.

**Local analytic homogeneous-boundary estimate.** The local analytic
elliptic boundary estimate used here has the following precise form.
Fix the dimension and an analytic uniformly elliptic second-order operator
L on a coordinate half-box. Impose homogeneous Dirichlet trace on its flat
face; this is a complementing elliptic boundary condition. On a smaller
box around an interior point of that face, every smooth solution of
Lv=0 with that trace extends real-analytically through the face. The
extension radius and its supremum bound depend only
on the fixed coordinate boxes, ellipticity constants, and analytic
coefficient bounds, not on the solution. Specializing to the Laplacian
and zero Dirichlet trace on a fixed analytic hypersurface patch gives:
a harmonic function v on a one-sided real collar, smooth to the patch and
zero there, extends harmonically through a smaller fixed patch/collar, and

    ||v_extended||_(L-infinity, smaller collar)
       <= C ||v||_(L-infinity, original one-sided collar).        (7)

Here the norm on the right is taken over a larger fixed one-sided
neighborhood of the patch on the left. The estimate is local: no boundary
condition is required on the artificial remaining collar boundary. The
extended analytic function is harmonic because its Laplacian is analytic
and zero on the original open side. Subsequent interior harmonic
derivative estimates give a holomorphic extension to a still smaller
fixed complex neighborhood, also controlling any one fixed derivative.

We use the parameter-free analytic boundary regularity step as explicitly
implemented in Lin--Zhu, *Upper bounds of nodal sets for eigenfunctions of
eigenvalue problems*, arXiv:2005.04079v3, proof of Proposition 1,
(2.3)--(2.7), pp.5--6, particularly the local estimate (2.6), and Remark 1
on p.7. That proof
flattens the analytic boundary, applies analytic elliptic boundary
regularity to the parameter-free equation, and obtains a fixed extension
radius and a norm bound. Here the operator is the Laplacian and the
boundary operator is its homogeneous Dirichlet trace, rather than the
fourth-order operator used in their application. Remark 1 expressly
includes Laplace Dirichlet problems in this continuation mechanism. The
adaptation needed here is local and can be checked in coordinates, as
follows; it does not identify an exterior scattering solution with a
bounded-domain eigenfunction.

Let s be arclength on an analytic planar curve X(s), with outward normal
nu(s), positive curvature kappa(s), and nu'(s)=kappa(s)X'(s). In the
three-dimensional cylindrical chart

    (s,r,t) -> (X(s)+r nu(s),t),

put J(s,r)=1+r kappa(s). Choose the chart so that 1/2<J<3/2. The
three-dimensional Euclidean Laplacian becomes exactly

    L=partial_r^2 + (kappa/J) partial_r + J^(-2) partial_s^2
         -(r kappa'/J^3) partial_s + partial_t^2.

Its coefficients are analytic on a fixed neighborhood of r=0 and its
principal matrix is diag(1,J^(-2),1). It is uniformly elliptic. These
coefficients and their analytic radii are independent of the frequency
and of the function. The boundary operator is trace at r=0. Freezing
at r=0 and Fourier transforming the two tangential variables (s,t), a
decaying solution at a nonzero tangential covector xi has the form
c exp(-|xi|r). Its trace is c, so zero trace forces c=0. This is the
Dirichlet complementing condition. Thus the local analytic estimate
underlying Lin--Zhu (2.6) applies in real dimension THREE to this
second-order operator with precisely one boundary condition. Artificial
chart edges lie outside the smaller box. A fixed finite collection of
these charts gives constants depending only on the fixed analytic curve.

This uses the local analytic estimate as stated and implemented in the
inspected Lin--Zhu proof. Its global eigenfunction Proposition 1 is not
applied as a theorem about scattering. No independent assertion is
inferred from the unread Morrey--Nirenberg article cited by Lin--Zhu.

For comparison, Toth--Zelditch, arXiv:0710.0101v4, Section 6, Lemma 14
and Section 7, gives an exponential complex-growth estimate for analytic
boundary Cauchy data of interior eigenfunctions. Its closed-domain
eigenfunction statement is NOT applied to exterior scattering here.
The local lifting argument below supplies the appropriate exterior
version. This comparison source is not an extra premise.

### 2. Polynomial physical bounds and a global lower bound for every phase

First work with one fixed B_j, denoted B, and K large. Bounds are uniform
in alpha. Equations (5)--(6) imply

    |w|<=C,
    w(x)=2i(alpha.nu_B(x)) exp(iK alpha.x)+O_eta(K^(-1))
           on alpha.nu_B(x)<=-eta.                              (8)

For a real unit vector b=(b_1,b_2), let

    f_(K,alpha,b)(x)=b_1 Re w(x)+b_2 Im w(x).

We claim, with constants independent of K,alpha,b,

    integral_boundary(B) f_(K,alpha,b)^2 ds >= c_0>0.             (9)

Parametrize the boundary by its normal angle theta. Its radius of
curvature rho(theta)>0 is smooth; ds=rho(theta)dtheta. If alpha has angle
phi, choose a fixed small interval about theta=phi+2pi/3 and a smooth
cutoff 0<=chi_phi<=1 supported there. Its translated profile does not
depend on phi. Choose its width so that alpha.nu<=-1/4 and
|alpha.t|>=1/2 throughout the interval, where t is the unit tangent.
Also choose chi_phi equal to one on a smaller interval of fixed positive
width. There is psi with b_1=cos(psi), b_2=sin(psi). The leading term of
f from (8) is

    -2(alpha.nu) sin(K alpha.x-psi).

Its square equals

    2(alpha.nu)^2 [1-cos(2K alpha.x-2psi)].

The integral of the first term against chi_phi ds is uniformly bounded
below, because rho has a positive minimum. For the cosine term, integrate
by parts in arclength using |partial_s(alpha.x)|=|alpha.t|>=1/2.
The cutoff kills both endpoint terms. The amplitude, its first derivative,
the reciprocal phase derivative, and its derivative are uniformly bounded
in phi. The oscillatory integral is therefore O(K^(-1)), uniformly also
in psi. The O(K^(-1)) error in (8) changes the squared integral by
O(K^(-1)). This proves (9) after increasing K_0. In particular,

    sup_boundary(B) |f_(K,alpha,b)| >= c_1>0.                    (10)

To control the field in a real collar, use the actual exterior Green
representation, with Phi_K(x)=(i/4)H_0^(1)(K|x|):

    u(x)=exp(iK alpha.x)-integral_boundary(B) Phi_K(x-y) q(y)ds_y,
    q=partial_nu u.                                            (11)

The sign in (11) corresponds to the material-to-fluid normal. It is also
obtained by applying Green's identity to the outgoing scattered field and
using the entire incident wave to combine its two boundary terms.
For K>=1, in a fixed bounded real region,

    |Phi_K(x-y)|<=C(1+|log|x-y||) when |x-y|<=1,
    |Phi_K(x-y)|<=C when |x-y|>=1.

Indeed the small-argument Hankel bound is logarithmic and the
large-argument bound is O((K|x-y|)^(-1/2)). The logarithmic majorant is
uniformly integrable over the fixed smooth curve as x approaches it:
in a tubular chart distance dominates a constant times tangential
distance, and integral_0^epsilon |log s|ds is finite. Away from this
chart the kernel is uniformly bounded. Since |q|<=CK by (5), (11) gives

    ||u/K||_(L-infinity, fixed exterior collar)<=C.              (12)

Every real phase of u/K obeys the same estimate. This is an estimate for
the complete independently solved exterior field, not for frozen wall
data.

### 3. A fixed analytic strip for the normalized actual source

Let

    v(x)=b_1 Re(u(x)/K)+b_2 Im(u(x)/K),
    H(x,t)=exp(K t) v(x).

In the three real variables (x_1,x_2,t),

    (Delta_x+partial_t^2)H=0,
    H=0 on boundary(B) times a fixed t-interval.                 (13)

On the fixed exterior collar times |t|<t_0, (12) gives

    |H|<=C exp(K t_0).                                         (14)

The surface boundary(B) times the t-interval is analytic. Apply (7) on
a finite cover near t=0. Its local coefficients and Dirichlet condition
are independent of K,alpha,b. This extends H harmonically to fixed real
balls through the wall, bounded there by C exp(CK).

For completeness, the next complexification step needs no boundary
theorem. On any smaller ball, the Poisson formula for a harmonic function
gives derivative bounds of the form

    |D^beta H|<=C_2^(|beta|+1) |beta|! exp(C_3 K).

Taylor series therefore extend H holomorphically to fixed smaller complex
balls, with norm at most C_4 exp(C_3 K). The same conclusion holds for its
first derivatives after reducing the ball radius once more.

Let X(theta) be the real-analytic 2pi-periodic parametrization of
boundary(B) by normal angle, and nu(theta)=(cos theta,sin theta).
Positive curvature makes the normal-angle inverse analytic, so X and nu
extend holomorphically to a strip of fixed positive width. Compose the
complex extensions just obtained at t=0 with X(theta), and form
nu(theta).grad_x H(X(theta),0). On the real axis this is precisely f.
The local holomorphic expressions agree on overlaps by their equality
on real intervals. A finite cover, followed by a fixed shrinking of the
strip, gives constants eta,C_5,C_6>0 such that f extends to a
2pi-periodic holomorphic function on |Im theta|<eta and

    sup_(|Im theta|<eta) |f(theta)| <= M_K:=C_5 exp(C_6 K).        (15)

Enlarge C_5 so that M_K>=1. This bound is uniform in the REAL phase b,
including phases that vary with K. This is the step missing from an
argument based only on a shadow amplitude upper bound.

### 4. Quantitative propagation from the complete wall to any fixed arc

We give the scalar holomorphic argument explicitly. Let f be any
2pi-periodic holomorphic function satisfying (15) and (10). Fix a short
real interval I of length 2ell, where 0<ell<pi/8, on the periodic real
axis. Its center is
arbitrary. Take a wider interval J with the same center and length 4ell.
We will later put J inside a support cap.

On the finite cylinder |Im theta|<eta/2 with the closed slit I removed,
let omega be harmonic measure of the slit: omega=1 on its two sides and
omega=0 on the two horizontal boundary circles. The slit endpoints are
regular boundary points, as may be checked using a square-root local
barrier. The strong maximum principle gives omega>0 in the domain, and
omega tends to one at the slit endpoints. Consequently

    omega(theta)>=omega_0>0

on the entire real axis outside I. The constant depends only on eta and
ell, and is independent of the center of I, since translations of the
cylinder preserve this boundary problem.

Put m_I=max_I |f|. It cannot be zero: the identity theorem and (10)
would otherwise contradict one another. Apply the maximum principle to
the subharmonic function log|f|, using its boundary bounds log m_I on
the slit and log M_K on the horizontal circles. Zeros of f are harmless,
or one can first truncate the logarithm from below. At a real point
outside I,

    |f(theta)| <= m_I^(omega(theta)) M_K^(1-omega(theta))
               <= m_I^omega_0 M_K^(1-omega_0).                  (16)

If a point realizing (10) belongs to I, m_I>=c_1 already. Otherwise (16)
gives, after reducing c_1 to at most one,

    m_I>=c_2 M_K^(-(1-omega_0)/omega_0).                         (17)

Cauchy's estimate from the original strip gives |f'|<=C_eta M_K on the
real axis. Let theta_* be a point of I where |f|=m_I. Inside J there is
an interval of length at least c_3 m_I/M_K adjacent to theta_* on which
|f|>=m_I/2. To see this, take its radius to be the smaller of ell and
m_I/(2C_eta M_K); since m_I/M_K<=1 this radius is at least a fixed
positive multiple of m_I/M_K. Thus

    integral_J |f(theta)|^2 dtheta
      >= c_4 m_I^3/M_K
      >= c_5 M_K^(-(3/omega_0-2))
      >= c_6 exp(-C_7 K).                                     (18)

On the real axis f is real, so |f|^2 is its real-phase square.

For a fixed r>0, every cap Gamma_B(a,r) contains such a J of uniform
normal-angle length. In fact X'(theta)=rho(theta)t(theta), with
t(theta)=(-sin(theta),cos(theta)). If a=nu(theta_a), integration gives,
for 0<=phi<=pi,

    h_B(a)-a.X(theta_a+phi)
       =integral_0^phi rho(theta_a+t) sin(t)dt
       <=rho_max(1-cos(phi))<=rho_max phi^2/2,

where rho_max=max_theta rho(theta). For -pi<=phi<=0, changing variable
to -t gives the same upper bound. Choose

    0<ell<=min(pi/16,sqrt(r/(2rho_max))).

Then J={theta:|theta-theta_a|<=2ell} lies in the cap. The positive
minimum of rho converts (18) into

    integral_Gamma_B(a,r) (b.W)^2 ds >= c exp(-CK)

for every unit b, uniformly in a and alpha. This proves (1) for each
fixed reference body. Estimate (2) follows immediately from (5).

### 5. Exact transformations and uniformity over calC

If B=s R B_j+z, put alpha'=R^(-1)alpha and K'=Ks. Direct substitution
in the outgoing boundary problem gives

    u_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) u_(B_j,K',alpha')(y),
    w_(B,K,alpha)(sR y+z)
       =exp(iK alpha.z) w_(B_j,K',alpha')(y).                    (19)

The material-to-fluid normal transforms by R and arclength by s.
Multiplication by exp(iK alpha.z) is an orthogonal rotation of the
two real phase coordinates, preserving all eigenvalue bounds. A cap of
depth r on B corresponds to a cap of depth r/s on B_j, which contains
one of depth r/s_1. Also K'=Ks is between s_0K and s_1K. Applying the
fixed-body result with depth r/s_1 and using finiteness of the list
proves (1)--(2) uniformly throughout calC. More explicitly, if its
constants for B_j are c_j,C_j,M_j,K_(0,j), take

    c=s_0 min_j c_j,  C=s_1 max_j C_j,
    M=s_1 max_j M_j,  K_0=max(1,(max_j K_(0,j))/s_0).

No arbitrary variation of analytic
norms or unproved uniformity over an infinite-dimensional shape class is
being used.

### 6. Complete comparison estimate in the physical variables

Let rho_min=rho_*>0 be the lower bound in the statement for curvature
radii of members of calC. For a support normal a, use the principal normal-angle difference
phi in [-pi,pi]. The supporting height deficit satisfies

    h_B(a)-a.X(theta_a+phi)
       >=rho_min(1-cos phi).                                  (20)

For phi>=0 this follows by integrating rho(theta_a+t) sin t from 0 to
phi; for phi<=0 use the integral in the opposite direction. In
particular a.nu<=1/2 implies a height deficit of at least rho_min/2.

Choose r=r_delta=min(delta/4,rho_min/16), as in the statement.

Then every outer point in Gamma_(B_+)(a,r) has a.nu>1/2, every outer
point with a.nu<=0 has height at most h_(B_+)(a)-4r, and every inner
point has height at most h_(B_+)(a)-4r by (3). We do not compare the
two sources pointwise.

Set K=kL, sigma=L tau, h=h_(B_+)(a), and use W_+,W_- for the two
normalized sources at frequency K and incidence d. Exact physical
scaling yields

    [P_Omega_L(tau,a)-P_D_L(tau,a)]/(k^2 L)
      = integral_boundary(B_+) exp(2sigma a.x)(a.nu_+)W_+W_+^T ds
        -integral_boundary(B_-) exp(2sigma a.x)(a.nu_-)W_-W_-^T ds.

Keep the outer cap, discard the other nonnegative outer terms, bound
the negative outer terms using (20), and bound the subtracted inner
integral in absolute quadratic-form value. By (1)--(2), for each unit b,

    b^T [P_Omega_L-P_D_L] b/(k^2 L)
       >=(c/2) exp(2sigma(h-r)-CK)
                    -2M exp(2sigma(h-4r)).                    (21)

Every actual phase and every negative boundary contribution has been
retained in this estimate. In particular no outer trace mismatch has
been set to zero, and no incident or scattered part of q has been deleted.

For the fixed r just chosen, set K_1=max(K_0,1) and choose

    A=[C+1+max(0,log(8M/c))]/(6r).

For sigma>=AK, one has 6r sigma-CK>=log(8M/c), so (21) gives the
strict bound

    P_Omega_L(tau,a)-P_D_L(tau,a)
      >=(c/4) k^2 L exp(2L tau(h-r)-CkL) I_2>0.                 (22)

The condition sigma>=AK is exactly tau>=Ak. This proves (4).

Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json.
codex
I’ll use the required verification skills to check the proof in order, verify the external estimates and their hypotheses, and write the verdict to the specified JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证、human-closed物理构造限制与共享计算限额不变。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal、不重开物理反例构造仍有效；原不增加角色限制已由12:02UTC新指令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 以原维数下一般唯一性证明为主线，允许反检验候选引理并诚实保留错误/开放桥梁。既有human-closed物理反例构造不因工人空闲重开；旧二维TERMINAL_DUAL_TRACK不自动成为本次目标。不能预先认定主命题必真。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 原human-closed数学路线的准确禁令保留，原历史证据与失败不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Ecevit Reitich "Analysis of multiple scattering iterations" "2.12" ...
codex
The two main external inputs are the high-frequency estimate for the actual boundary current and the analytic continuation estimate across the boundary. I’m checking their exact statements, including uniformity in the incident direction.
web search: 
web search: "A hybrid numerical-asymptotic boundary integral method for high-frequency acoustic scattering" pdf ...
web search: 
web search: site.mis.mpg.de "137/2006" ...
web search: 
web search: 
web search: 
web search: "Dominguez" "Graham" "Smyshlyaev" "hybrid" filetype:pdf ...
web search: 
exec
/bin/bash -lc "curl -fsSL 'https://www.mis.mpg.de/de/publications/preprint-repository/article/2006/issue-137' | rg -o 'href=\"["'^"]*'"\\.pdf["'^"]*"'"'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1755ms:
href="https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf"

web search: https://people.bath.ac.uk/masigg/publications/preprints/DoGrSm06.pdf
web search: 
web search: https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf
web search: 
exec
/bin/bash -lc "curl -fsSL --max-time 30 'https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf' | pdftotext -f 1 -l 7 -layout - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 2082ms:
        Max-Plan k-Institut
         für Mathematik
   in den Naturwissenschaften
              Leipzig




  Analysis of Multiple Scattering Iterations for
     High-frequency Scattering Problems.
         I: The Two-dimensional Case


                               by

                Fatih Ecevit, and Fernando Reitich

Preprint no.: 137                                    2006
  ANALYSIS OF MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY
        SCATTERING PROBLEMS. I: THE TWO-DIMENSIONAL CASE

                                      FATIH ECEVIT AND FERNANDO REITICH


        Abstract. We present an analysis of a recently proposed integral-equation method for the solution of
        high-frequency electromagnetic and acoustic scattering problems that delivers error-controllable solutions in
        frequency-independent computational times. Within single scattering configurations the method is based on
        the use of an appropriate ansatz for the unknown surface densities and on suitable extensions of the method
        of stationary phase. The extension to multiple-scattering configurations, in turn, is attained through consid-
        eration of an iterative (Neumann) series that successively accounts for further geometrical wave reflections.
        As we show, for a collection of two-dimensional (cylindrical) convex obstacles, this series can be rearranged
        into a sum of periodic orbits (of increasing period), each corresponding to contributions arising from waves
        that reflect off a fixed subset of scatterers when these are transversed sequentially in a periodic manner.
        Here, we analyze the properties of these periodic orbits in the high-frequency regime, by deriving precise
        asymptotic expansions for the “currents” (i.e. the normal derivative of the fields) that they induce on the
        surface of the obstacles. As we demonstrate these expansions can be used to provide accurate estimates of
        the rate at which their magnitude decreases with increasing number of reflections, which defines the over-
        all rate of convergence of the multiple-scattering series. Moreover, we show that the detailed asymptotic
        knowledge of these currents can be used to accelerate this convergence and, thus, to reduce the number of
        iterations necessary to attain a prescribed accuracy.




                                                   1. Introduction
   The problem of simulating the behavior of wave-like processes has provided a particularly sustained,
demanding and motivating challenge for the development of efficient and accurate numerical methods since
the advent of computers. The classical issues present in most other applications, such as those related to
the environmental and/or geometrical intricacies of the media in which quantities of interest are defined, are
augmented in the context of wave propagation by the intrinsic complexities (i.e. oscillations) of the quantities
themselves. In the realm of acoustic or electromagnetic waves, which concerns the present paper, very efficient
methodologies have been devised, particularly in the last twenty years, to simulate their propagation in rather
complicated settings. These techniques can be based, for instance, on finite elements (see e.g. [17, 16, 28]
and the references therein), finite differences [25, 29] or boundary integral equations [8, 3, 10, 4], and they
can, today, effectively address these problems, with a high degree of accuracy, in domains that can span
tens or perhaps even a few hundred wavelengths. The very nature of these classical approaches, however,
limits their applicability at higher frequencies since the numerical resolution of field oscillations translates
in a commensurately higher number of degrees of freedom and this, in turn, can easily lead to impractical
computational times. Recently, a new approach that bypasses these limitations was proposed in [6] to deal
with single-scattering configurations, which was shown to deliver error-controllable solutions with a number
of operations that is frequency independent. The method was extended in [7] to iteratively include multiple
scattering effects and, again, each iteration (corresponding to a geometrical reflection in the limit of infinite
frequency) was shown to be attainable to within any prescribed accuracy with a computational cost that
does not increase with increasing frequency. Although every numerical experiment in [7] suggests that the
iterative procedure does converge spectrally (with varying rates), this issue was not explicitly addressed
and, perhaps more importantly, the dependence of the rate of convergence on the specific configuration
remains unknown. Here, we take on this very question as we develop a framework for the analysis of the
multiple-scattering iterations in the context of a set of smooth (convex) interacting scatterers.

  1991 Mathematics Subject Classification. Primary 65N38; Secondary 45M05, 65B99.
  Key words and phrases. Multiple scattering, high-frequency, integral equations, asymptotic expansions.
                                                              1
2                                          F. ECEVIT AND F. REITICH


    As we mentioned, our work is based on the recent developments of [6] which rely on a combination of a few
ideas to efficiently resolve the integral equation formulation of the scattering problem. First, as in previous
attempts (see e.g. [21, 20, 2, 13, 26]), the method resorts to high-frequency asymptotics (geometrical optics)
to pre-determine the phase of the unknown field variables, which reduces the problem to one of evaluating
slowly varying modulations. In contrast with prior work, however, the scheme rigorously accounts for the
sharp transitions that may be present in these slow envelopes (e.g. across shadow boundaries) and it further
uses novel quadrature formulas that result in frequency independent evaluations. More precisely, a second
element in the procedure consists of the use of appropriately refined grids to capture boundary layers, with
increasing densities in their vicinity but with a fixed, frequncy-independent overall number of nodes. The
integration scheme, finally, is based on the realization that the extraction of the phase from the unknown
fields has the additional implication of allowing for a complete determination of the phase of the integrands.
Indeed, as shown in [6], this characteristic enables the design of a method of “localized integration” around
critical points (i.e. singular and stationary points) which provides a mechanism for the evauation of the
integrals to any desired accuracy using a number of quadrature points that remians constant for arbitrarily
high wavenumbers k. Within single-scattering configurations (i.e. those wherein reflected rays do not return
to the scatterer) the results in [6] show that these prescriptions lead to a most efficient scattering     solver.
An actual proof that provides a rigorous upper bound for the operation count (of O k 1/9 ) to maintain
                                                                                                  
a prescribed accuracy with increasing frequency in the case of circular/spherical boundaries was recently
established in [14] for a p-version of a boundary element implementation of this approach. Also, the design
and implementation of a related methodology (also based on an appropriate “ansatz” and on suitably refined
discretizations) that is applicable to the treatment of convex polygons has been presented in [9]; in this
case, the main theoretical result guarantees that, within the framework proposed therein, the error in best
approximation of the surface current grows at most logarithmically in k.
    Work on the rigorous incorporation of multiple-scattering effects, on the other hand, reduces to that in [7].
A basic observation that is exploited in this work concerns a relation between an iterative solution procedure
for the integral equation and successive geometrical wave reflections in the limit of infinite frequency. More
precisely, the m-th term in the Neumann series solution of a suitable re-formulation of the integral equation
(cf. Sect. 2.3 below) can be shown to correspond to the contributions to the overall solution that arise from
waves that have, in the infinite-frequency limit, reflected precisely m times. As demonstrated in [7], the
relevance of this interpretation lies in the fact that it allows for the reduction of the full problem to the
iterated solution of single-scattering problems, to which the methods described above can be readily applied.
These guarantee that each successive reflection can be accounted for to any desired accuracy in times that do
not increase with increasing wavenumber, but they do not elucidate the relative size of these contributions
or their dependence on the geometrical configuration. Here we shed some light on precisely these issues. To
this end, we begin by showing that the aforementioned series can be rearranged into a sum of periodic orbits
(of increasing period), each corresponding to contributions arising from waves that reflect off a fixed subset
of scatterers when these are transversed sequentially in a periodic manner. Thus, these orbits constitute a
fundamental building block for the multiple-scattering effects, and we proceed to analyze their properties in
the high-frequency regime. Our approach is based on a derivation of precise asymptotic expansions for the
“currents” (i.e. the normal derivative of the total fields) that they induce on the surface of the obstacles.
As we demonstrate these expansions can be used to provide accurate estimates of the rate at which their
magnitude decreases with increasing number of reflections, which impacts the overall rate of convergence of
the multiple-scattering series. Moreover, we show that the detailed asymptotic knowledge of these currents
can be used to accelerate this convergence and, thus, to reduce the number of iterations necessary to attain
a prescribed accuracy. Finally, our theoretical developments are complemented by a variety of numerical
results that confirm the accuracy of the high-frequency expansions as well as the benefits of the proposed
acceleration strategies.
    The rest of the paper is organized as follows. In Sect. 2 we introduce the scattering problem and its integral
equation formulations (Sect. 2.1), and we review the basic ideas behind the methods of [6, 7] to resolve these in
the high-frequency regime (Sects. 2.2 and 2.3, respectively). Further, in Sect. 2.4, we derive a reformulation
of the multiple scattering series in the form of a sum of contributions arising from periodic orbits which
highlights the relevance of these paths. Periodic orbits are analyzed in Sects. 3 and 4, where we derive
asymptotic expansions for the currents induced on the surface of the obstacles and for the rate of decrease
                          MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                      3


of their amplitude as the number of reflections increases. The results of these analyses are exemplified in
Sect. 5. Sample evaluations of convergence rates and comparisons with the derived asymptotic formulas are
presented in Sect. 5.1. Finally, in Sect. 5.2 we introduce and illustrate a strategy to accelerate the evaluation
of the contribution of periodic orbits by incorporating the knowledge garnered from the considerations in
Sects. 3 and 4. These numerical results demonstrate the sharp characteristics of the analytical derivations,
and the practical consequences that they may have in evaluating high-frequency scattering returns.

                                                  2. Preliminaries
   In this section we collect some preliminary results that will provide the framework for the developments
that follow. We begin with a statement of the scattering problem and recall its integral equation formulation.
We then review some recently introduced methods for its solution at high frequencies that incorporate
multiple scattering effects; finally, we show that these effects can be fully accounted for through consideration
of periodic orbits.

2.1. The scattering problem and integral equations. We consider the problem of evaluating the scat-
tering of an incident (acoustic / electromagnetic) plane wave uinc (x) = eikα·x , |α| = 1, from a smooth
impenetrable obstacle K. Throughout this paper we concentrate on two-dimensional configurations for
which the relevant (frequency-domain) problem is modeled by the scalar Helmholtz equation
(2.1)                                 ∆u(x) + k 2 u(x) = 0,      x ∈ Ω = R2 \K,
where the scattered field u is required to satisfy the Sommerfeld radiation condition
                                                                   
                                                   x
(2.2)                               lim |x|1/2        , ∇u(x) − iku(x) = 0.
                                  |x|→∞           |x|
For definiteness, we assume Dirichlet conditions on the boundary of the scatterer K (TE polarization in
electromagnetics)
(2.3)                                 u(x) = −uinc (x) = −eikα·x ,       x ∈ ∂K.
As will be clear from the derivations that follow, extensions to other boundary conditions are rather straight-
forward. The treatment of fully three-dimensional geometries and vector scattering models (e.g. Maxwell’s
equations) can be carried over with a similar strategy. For these latter cases, however, the actual derivations
are significantly more involved and the results display some distinct characteristics; their detailed discussion
is therefore left for future work.
    The problem (2.1)–(2.3) can be recast in the form of an integral equation in a variety of ways (see e.g. [11]).
For our purposes, a most convenient form is that derived from the Green identities
                                       Z                                   
                                              ∂u(y)                ∂Φ(x, y)
(2.4)                         −u(x) =               Φ(x, y) − u(y)            ds(y)
                                        ∂K    ∂ν(y)                 ∂ν(y)
and
                                            ∂uinc (y)
                                                                                   
                                                                         ∂Φ(x, y)
                                  Z
(2.5)                        0=                       Φ(x, y) − uinc (y)                ds(y)
                                   ∂K        ∂ν(y)                        ∂ν(y)
valid for all x ∈ Ω, where ν(y) denotes the vector normal to ∂K and exterior to K, and
                                                  i (1)
                                              Φ(x, y) =
                                                    H (k|x − y|)
                                                  4 0
is the outgoing Green function. Adding (2.4) and (2.5), and using (2.3), it follows that
                                          Z
(2.6)                            u(x) = −     Φ(x, y)η(y) ds(y), x ∈ Ω,
                                                  ∂K
where
                                                     ∂ u(y) + uinc (y)
                                                                      
(2.7)                                         η(y) =
                                                          ∂ν(y)
4                                            F. ECEVIT AND F. REITICH



          1
                                      1000                                      1000

          0
                                       500                                       500

         −1

                                         0                                         0
         −2

                                      −500                                     −500
         −3


                                     −1000                                     −1000
         −4
              −2   −1   0   1   2        0      1    2     3    4     5    6       0   1   2   3   4   5   6



                                        30
                                                                                1000
                                        25

                                        20                                       500

                                        15
                                                                                   0
                                        10

                                         5                                     −500


                                         0
                                                                               −1000
                                       −5
                                         0      1    2     3    4     5    6       0   1   2   3   4   5   6




         Figure 1. A single-scattering configuration: the incidence is a plane wave aligned with the
         x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution η
         to (2.8); bottom row: real and imaginary parts of η slow as defined in (2.9).

represents the total induced current in the electromagnetic case. Using (2.6), (2.7) and the jump relations
for the derivatives of single-layer potentials [11] we obtain the second-kind integral equation
                                        ∂G(x, y)                 ∂uinc (x)
                                    Z
(2.8)                       η(x) −                η(y) ds(y) = 2           , x ∈ ∂K
                                     ∂K ∂ν(x)                      ∂ν(x)
for the unknown current η, where we have set G = −2Φ. The solution of the integral equation (2.8) is not
unique when the wavenumber k is an internal resonance and thus, in practical implementations, a “combined
field” integral equation (CFIE) formulation is traditionally used [11]. However, the ideas that follow clearly
extend to the CFIE formulation and thus, for the sake of simplicity in presentation, we shall assume that
the wave number k is not an internal resonance and work with the integral equation (2.8).
2.2. High-frequency integral-equation method: single scattering [6]. As recognized in [6, 7], the
advantages of (2.8) over alternative formulations (e.g. such as those based on the “indirect approach” [11])
in the numerical simulation of high-frequency applications stem from the physical nature of the unknown
density η. Indeed, in the absence of multiple scattering, physical considerations suggest that the actual
current should oscillate in-sync with the incident radiation, which allows for the pre-determination of its
phase. More precisely, in this case, the current admits a factorization
(2.9)                                         η(x) = η slow (x) eikα·x ,
where η slow is “slowly oscillatory”, that is, its variations do not accentuate with increasing frequency and,
therefore, its numerical approximation demands a significantly reduced number of degrees of freedom (see
Figure 1). In fact, in case K is convex, a very precise form of (2.9) has been shown to hold [23], which
provides accurate descriptions for the behavior of the slow envelope in the illuminated and shadow regions
(2.10)                                ∂K IL = {x ∈ ∂K : α · ν(x) < 0}
(2.11)                                ∂K SR = {x ∈ ∂K : α · ν(x) > 0}
(see Figure 2), and for the transition between these through the shadow boundaries
                                     ∂K SB = {x ∈ ∂K : α · ν(x) = 0}.
                                  MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                              5




                                                 Reflected                            Penumbra
                                                   Rays


                              Incident                                                Deep
                                Rays                                                 Shadow



                                                 Reflected
                                                   Rays                               Penumbra




              Figure 2. The regions outside a convex object determined by an incident field.




Theorem 2.1 ([23]). If K is convex then, for all P, Q ≥ 0, the current η slow admits the representation
                                                         Q
                                                       P X
                                                       X
                 slow             slow
(2.12)       η          (x) = η          (x, k, α) =             k 2/3−2p/3−q bp,q (α, x)Ψ(p) (k 1/3 Z(α, x)) + RP,Q (k, α, x)
                                                       p=0 q=0

where the complex-valued functions bp,q and the real-valued function Z are smooth, and Ψ is entire in the
complex plane. Moreover, Z is positive in the illuminated region, negative in the shadow region, and vanishes
precisely to first order at the shadow boundary (see Figure 2). The function Ψ behaves asymptotically as
                                    ( P
                                         n        1−3p
                                         p=0 ap τ      + O(τ 1−3(n+1) ) as τ → ∞,
(2.13)                      Ψ(τ ) =          3
                                      c0 e−iτ /3−iτ β (1 + O(eτ c1 ))   as τ → −∞,

for some constants c0 and c1 > 0, where β = e−2πi/3 β1 and β1 is the right-most root of Ai. And the
remainder RP,Q satisfies
                              |Dxγ RP,Q (k, α, x)| ≤ CP,Q,γ (1 + k)− min{2P/3,Q+1/3}+1/3|γ|
for some constants CP,Q,γ .
   As was shown in [6], the representations (2.9), (2.12) can be used as the basis for an efficient (spectral)
numerical scheme for the solution of the scattering problem, which can deliver answers within any prescribed
accuracy in frequency-independent computational times. The procedure is based on the determination of
the slow envelope η slow which, from (2.8) and (2.9) clearly solves
                                  ∂G(x, y) ikα·(y−x) slow
                              Z
(2.14)           η slow (x) −              e         η    (y) ds(y) = 2ik α · ν(x), x ∈ ∂K.
                               ∂K ∂ν(x)

The method of [6] relies on the iterative solution of a discretized version of (2.14), which reduces the problem
to 1) the determination of an appropriate finite-dimensional representation of the unknown η slow and 2)
the design of an effective quadrature formula for the integral in the left-hand side. The expansion (2.12)
provides the theoretical grounds to resolve the first problem: the discretization is chosen to be equispaced,
and frequency-independent, in the illuminated region and it is refined in a neighborhood of the shadow
boundaries to capture the corresponding boundary layers. In accordance with (2.12), this neighborhood
covers a region of size proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (exponentially small) contributions arising from the
remaining, deep shadow region (cf. τ → −∞ in (2.13)). Moreover, equation (2.13) guarantees that a
fixed , frequency-independent number of points can be placed in these transition regions to obtain uniformly
accurate solutions.

web search: "DoGrSm06.pdf" ...
web search: 
exec
/bin/bash -lc "curl -fsSL --max-time 30 'https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf' | pdftotext -f 7 -l 8 -layout - -" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 1611ms:
                                  MULTIPLE SCATTERING ITERATIONS FOR HIGH-FREQUENCY                                              5




                                                 Reflected                            Penumbra
                                                   Rays


                              Incident                                                Deep
                                Rays                                                 Shadow



                                                 Reflected
                                                   Rays                               Penumbra




              Figure 2. The regions outside a convex object determined by an incident field.




Theorem 2.1 ([23]). If K is convex then, for all P, Q ≥ 0, the current η slow admits the representation
                                                         Q
                                                       P X
                                                       X
                 slow             slow
(2.12)       η          (x) = η          (x, k, α) =             k 2/3−2p/3−q bp,q (α, x)Ψ(p) (k 1/3 Z(α, x)) + RP,Q (k, α, x)
                                                       p=0 q=0

where the complex-valued functions bp,q and the real-valued function Z are smooth, and Ψ is entire in the
complex plane. Moreover, Z is positive in the illuminated region, negative in the shadow region, and vanishes
precisely to first order at the shadow boundary (see Figure 2). The function Ψ behaves asymptotically as
                                    ( P
                                         n        1−3p
                                         p=0 ap τ      + O(τ 1−3(n+1) ) as τ → ∞,
(2.13)                      Ψ(τ ) =          3
                                      c0 e−iτ /3−iτ β (1 + O(eτ c1 ))   as τ → −∞,

for some constants c0 and c1 > 0, where β = e−2πi/3 β1 and β1 is the right-most root of Ai. And the
remainder RP,Q satisfies
                              |Dxγ RP,Q (k, α, x)| ≤ CP,Q,γ (1 + k)− min{2P/3,Q+1/3}+1/3|γ|
for some constants CP,Q,γ .
   As was shown in [6], the representations (2.9), (2.12) can be used as the basis for an efficient (spectral)
numerical scheme for the solution of the scattering problem, which can deliver answers within any prescribed
accuracy in frequency-independent computational times. The procedure is based on the determination of
the slow envelope η slow which, from (2.8) and (2.9) clearly solves
                                  ∂G(x, y) ikα·(y−x) slow
                              Z
(2.14)           η slow (x) −              e         η    (y) ds(y) = 2ik α · ν(x), x ∈ ∂K.
                               ∂K ∂ν(x)

The method of [6] relies on the iterative solution of a discretized version of (2.14), which reduces the problem
to 1) the determination of an appropriate finite-dimensional representation of the unknown η slow and 2)
the design of an effective quadrature formula for the integral in the left-hand side. The expansion (2.12)
provides the theoretical grounds to resolve the first problem: the discretization is chosen to be equispaced,
and frequency-independent, in the illuminated region and it is refined in a neighborhood of the shadow
boundaries to capture the corresponding boundary layers. In accordance with (2.12), this neighborhood
covers a region of size proportional to k −1/3 , where the constant of proportionality is chosen so as to allow
for the neglect, to within a desired accuracy, of the (exponentially small) contributions arising from the
remaining, deep shadow region (cf. τ → −∞ in (2.13)). Moreover, equation (2.13) guarantees that a
fixed , frequency-independent number of points can be placed in these transition regions to obtain uniformly
accurate solutions.
6                                             F. ECEVIT AND F. REITICH



          1
                                       1000                                      1000

          0
                                        500                                       500

         −1

                                          0                                         0
         −2

                                       −500                                     −500
         −3


                                      −1000                                     −1000
         −4
              −2   −1   0   1   2         0      1    2    3     4    5     6       0   1   2   3   4   5   6




                                       1000                                      1000



                                        500                                       500



                                          0                                         0



                                       −500                                     −500



                                      −1000                                     −1000

                                          0      1    2    3     4    5     6       0   1   2   3   4   5   6




         Figure 3. A multiple-scattering configuration: the incidence is a plane wave aligned with
         the x axis and with wavenumber k = 400. Top row: real and imaginary parts of the solution
         η to (2.8); bottom row: real and imaginary parts of η(x)e−ikα·x (cf. (2.9)).


   The integration scheme, on the other hand, is based on an error controllable extension of the Method of
Stationary Phase [5]. More precisely, the non-oscillatory nature of η slow and the asymptotic behavior [15]
                                                            s
                                    i (1)                 i       2
(2.15)     G(x, y) = −2Φ(x, y) = − H0 (k|x − y|) ∼ −                     eik|x−y|−iπ/4 as k → ∞, x 6= y,
                                    2                     2 πk|x − y|

allows for the complete determination of the phase of the integrand in (2.14) for each fixed value of the “target
point” x. And, as shown in [6], this can be used to suitably localize the integral around critical points (i.e.
singular points of the integrand, and stationary points of the phase), thereby enabling its evaluation in a
fixed number of operations independently of k.

2.3. High-frequency integral-equation method: multiple scattering [7]. As is clear from the pre-
ceding discussion, a factorization of the form (2.9) is crucial in allowing for an efficient numerical solution
of the integral equation (2.8) in the high-frequency regime. Evidently, in the presence of multiple-scattering
the relation (2.9) is no longer valid (see Figure 3). However, as suggested in [7], this relation possesses a
natural extension to this case in the form
(2.16)                                        η(x) = η slow (x) eikϕ(x) ,
where ϕ corresponds to the solution of the asymptotic geometrical optics (GO) model, that is, to the solution
of the eikonal equation.
   Still, an additional problem arises in this case, as the solution ϕ(x) will generally be multi-valued. On
the other hand, these multiple values correspond precisely to successive wave reflections which suggests that
they may be amenable to a sequential treatment. As was shown in [7], this is indeed possible if the integral
equation (2.8) is suitably reformulated. To review this (with a view to our analysis of the iterations in
Sects. 3 and
           S 4), let us assume that the scatterer K is decomposed into a collection of finitely many disjoint
sets K = σ∈I Kσ . Then, the integral equation (2.8) can be written as
(2.17)                                               (I − R)η = f

web search: 
codex
I confirmed that the Ecevit–Reitich expansion treats the actual total-field normal derivative and includes the incident-direction parameter. Lin–Zhu’s local estimate also supports the continuation step used here. I’m checking the remaining citation and the subsequent phase and comparison arguments.
web search: 
web search: "A hybrid numerical-asymptotic" "5.13" ...
web search: 
web search: https://api.newton.ac.uk/website/v0/events/preprints/NI07004
web search: 
web search: 'Theorem 5.4'
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

web search: 
web search: 
codex
The sequential check found no mathematical errors or gaps. The analytic propagation gives a lower bound for every real phase, and the final comparison accounts for both boundaries’ signed contributions. The stated choice of \(A\) is sufficient throughout the claimed tail. I’m preparing the verification JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ec806223d5caacaeb9169def79414244b4625453
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ec806223d5caacaeb9169def79414244b4625453
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ec806223d5caacaeb9169def79414244b4625453
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..ec806223d5caacaeb9169def79414244b4625453
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261021T134108Z_e926e5db522f/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
164,014
{
  "verification_report": {
    "summary": "The proof is correct. All six sections were checked sequentially, including the external inputs, their normalizations and hypotheses, and the uniformity of the constants. The statement is self-contained, and no hard-prohibition violation was found. External theorem search was performed first, followed by retrieval of the cited papers. Section 1: Ecevit–Reitich's parameter-explicit Theorem 2.1 and (2.12) support the uniform current expansion; the published-paper formulation identifies the density as the actual total-field normal derivative and explains why integral-equation resonances do not restrict the expansion. See [ER06](https://files-www.mis.mpg.de/mpi-typo3/preprints/2006/preprint2006_137.pdf) and [Ecevit–Reitich, author manuscript](https://www.researchgate.net/publication/225156275_Analysis_of_multiple_scattering_iterations_for_high-frequency_scattering_problems_I_The_two-dimensional_case). The normalization, boundedness, and illuminated leading coefficient also match Section 5, Theorem 5.4 and (5.13)–(5.15) of [Dominguez–Graham–Smyshlyaev](https://api.newton.ac.uk/website/v0/events/preprints/NI07004). The local analytic continuation input is supported by the parameter-free boundary argument and estimate (2.6) in [Lin–Zhu, arXiv:2005.04079v3](https://arxiv.org/pdf/2005.04079v3), with Remark 1 including Laplace Dirichlet problems. The proof correctly checks the analytic coefficients, uniform ellipticity and Dirichlet complementing condition for its three-dimensional lifted operator. The [Toth–Zelditch comparison](https://arxiv.org/pdf/0710.0101v4) is not used as an exterior-scattering premise. Section 2: the illuminated cutoff and nonstationary integration by parts give a uniform global lower bound for every real phase; the Green representation and integrable logarithmic kernel give the claimed real-collar bound. Section 3: harmonic lifting, local continuation, interior derivative estimates and analytic normal-angle parametrization yield a fixed holomorphic strip with exponential frequency growth, uniformly in incidence and real phase. Section 4: harmonic measure on the slit cylinder has the required positive lower bound along the complementary real arc. The two-constants inequality and Cauchy derivative estimate correctly yield the exponential local squared-integral bound, and the curvature-radius estimate places the required arc inside every fixed-depth support cap. Section 5: dilation, rotation and translation give exactly (19); the phase factor acts orthogonally on the real coordinates, and the listed constants give uniform bounds over the finite similarity family. Section 6: the support-height estimate separates the retained positive outer cap from all adverse terms. Physical scaling gives the factor k^2 L, and (21) retains valid bounds for both negative outer contributions and the entire subtracted inner integral. For K=kL>=1 and sigma=L tau>=AK, the stated A ensures 6r_delta sigma-CK>=log(8M/c), proving (4) simultaneously for every real phase and throughout the entire stated tail. The translation bound Z is harmlessly redundant for these estimates. No critical errors or gaps remain.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
