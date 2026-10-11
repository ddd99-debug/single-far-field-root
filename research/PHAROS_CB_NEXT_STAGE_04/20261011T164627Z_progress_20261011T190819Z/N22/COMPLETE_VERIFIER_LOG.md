started_at_utc: 2026-10-11T18:55:01.284766+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a12c51-8488-7b50-b63e-16b461907c5c
--------
user
Run_id: 20261011T185501Z_33110f51af90. Statement: # Actual-source cap cancellation and the complete bottom/rim obstruction

Fix arbitrary k>0 and d in the unit sphere S^2 before choosing obstacles.
Let D_- and D_+ be nonempty bounded open subsets of R^3 with complete,
one-sided embedded C-infinity boundaries Gamma_- and Gamma_+. Each
material is path connected, its entire boundary is connected, and its
own exterior G_±=R^3 minus closure(D_±) is connected. Assume
closure(D_-) is compactly contained in D_+. For the sole unit incident
plane p(X)=exp(ik d.X), let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_± and U_±=0 on Gamma_±, with s_± outgoing.
Assume their complete complex far fields agree for every theta in S^2,
in the normalization

    s_±(R theta)=exp(ikR)F_far,±(theta)/(4pi R)+O(R^-2).

Use the common actual field U=U_- furnished by fact ccec61f8b1a236b2:
U=U_+ in G_+, U=0 on both complete walls, and U=p+s with s outgoing.
Write L=Delta+k^2, q=partial_nu- U on Gamma_-, and
r=partial_nu+ U on Gamma_+, where each nu_± points out of its material.
All statements below concern these unchanged complete physical q,r.

Write X=y+t d with y in d-perp, identified isometrically with R^2, and
let h_±=max{d.X:X in closure(D_±)}. One has h_-<h_+, and regular values
of the restriction of t to Gamma_+ exist in (h_-,h_+). Fix ANY such
regular value t0. Define

    z=t-t0, delta=t0-h_->0, c=exp(ik t0),
    K=D_+ intersect {z>0}, Sigma=Gamma_+ intersect {z>0},
    E={y:y+t0 d is in D_+}, C=partial E,
    f(y)=U(y+t0 d), g(y)=partial_t U(y+t0 d), u=1_E f.

The set E is nonempty with compact smooth boundary C, and K is the
complete cap with its piecewise smooth boundary. All components of
K, Sigma, E and C are retained. On C put
nu_y=nu_+-(nu_+.d)d and n=nu_y/|nu_y|, the planar outward normal.
The regular-value condition ensures nu_y!=0 there. Surface measure is
dS, planar Lebesgue measure is dy, and rim arclength is ds. For a planar
integrable function or finite measure a use
hat a(xi)=integral exp(-i xi.y)a(dy), with inverse factor (2pi)^-2.
Let S^1 be the unit circle in d-perp with its usual arclength measure de.
For tau>k, e in S^1, put alpha=sqrt(tau^2-k^2) and

    A_±(tau,e)=integral_Sigma exp(-i tau e.y ± alpha z) r dS,
    S(tau,e)=(A_+(tau,e)-A_-(tau,e))/(2alpha).

Let Phi_k(X)=exp(ik|X|)/(4pi|X|), normalized by L Phi_k=-delta_0.
For a surface Sigma or curve C, delta_Sigma or delta_C denotes its
induced measure as a distribution. In expressions involving z,
delta_0(z) is the one-dimensional Dirac mass and delta'_0(z) its
distributional derivative. Let W=1_K U, extended by zero to R^3.

Then the following four linked conclusions hold.

1. Complete cap distribution and cancellation of the actual sources.

The complete source formula, with no inverse of a boundary layer
operator, is

    U(X)=p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y,   X in G_-,
    r(X)=partial_nu+ p(X)
              -integral_Gamma- partial_nu+(X)Phi_k(X-Y)q(Y)dS_Y,
                                                        X in Gamma_+.

The planar trace f is analytic on the whole real plane, has
f(y)=c+O(|y|^-1) at infinity, and vanishes on C. The compact zero
extension u is nonzero and belongs to H^1(R^2). In distributions,

    L W=-r delta_Sigma+(1_E g)delta_0(z)+u delta'_0(z),
    A_±(tau,e)=hat(1_E g)(tau e) ∓ alpha hat u(tau e),
    S(tau,e)=-hat u(tau e).

There is no additional codimension-two rim mass in L W; both bottom
terms displayed here are present. These formulas also hold on each
complete cap component with all of its own bottom pieces.

More explicitly, for
v(X)=exp(-i tau e.y)sinh(alpha z)/alpha and any smooth homogeneous
Helmholtz field w near the entire closed cap,

    integral_Sigma v partial_nu+ w
       =integral_Sigma w partial_nu+ v
                          -integral_E w(y+t0 d)exp(-i tau e.y)dy.

Applying this to p and to each separated kernel Phi_k(X-Y), for every
Y in Gamma_-, makes the difference of their outer value terms exactly

    integral_Sigma [p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y]
                    partial_nu+ v(X)dS_X
       =integral_Sigma U partial_nu+ v=0.

This is cancellation of the entire outer trace, before asymptotics.
It retains every phase of q and r and the coefficient-one plane.
The three-dimensional Fourier transform of L W at a complex frequency
zeta is (k^2-zeta.zeta)hat W(zeta), where the dot product is bilinear.
At zeta=(tau e,i alpha), the growing test lies on zeta.zeta=k^2,
so that transform vanishes exactly.

2. The actual bottom/rim source hierarchy and its quantitative bound.

Define b=partial_n f on C and the full remainder

    R0(xi)=hat(1_E partial_t^2 U|t=t0)(xi)
                       +integral_C b(y)exp(-i xi.y)ds.

Their exact physical source contents and their distributional identity are

    b=r|nu_y|
       =-integral_Gamma- partial_n(y)Phi_k(y+t0 d-Y)q(Y)dS_Y,
    partial_t^2 U(y+t0 d)
       =-k^2 c-integral_Gamma- partial_t^2 Phi_k(y+t0 d-Y)q(Y)dS_Y,
    (Delta_y+k^2)u=-1_E partial_t^2 U|t=t0-b delta_C,
    S(tau,e)=-R0(tau e)/(tau^2-k^2).

Put Q1=integral_Gamma- |q|dS, A_E=area(E), L_C=length(C), and

    C1=(k/delta+1/delta^2)/(4pi),
    C2=(k^2/delta+2k/delta^2+2/delta^3)/(4pi).

Uniformly for every tau>k and e in S^1,

    |S(tau,e)|
       <=[A_E(k^2+C2 Q1)+L_C C1 Q1]/(tau^2-k^2).

In addition A_±(tau,e)=O(tau^-1) as tau tends to infinity, uniformly
in e, with constants depending on this fixed physical pair and slice.

For every integer j>=0 and xi in R^2 define

    w_j(y)=partial_t^(2j)U(y+t0 d)
           =(ik)^(2j)c
                -integral_Gamma- partial_t^(2j)Phi_k(y+t0 d-Y)q(Y)dS_Y,
    F_j(xi)=integral_E w_j(y)exp(-i xi.y)dy,
    B_j(xi)=integral_C [partial_n w_j+i(xi.n)w_j]exp(-i xi.y)ds.

For every integer N>=1 there is the finite exact identity

    hat u(tau e)
       =sum_(j=0)^(N-1)alpha^(-2j-2)B_j(tau e)
                                      +alpha^(-2N)F_N(tau e).

Here B_0 is the full b-rim transform. All higher rim values, including
the i(xi.n)w_j terms and the plane in them, remain. No convergence of
an infinite series in N or derivative bound uniform in N is asserted.

3. Source-gap damping before restriction, non-exponential angular-mean
spectrum after restriction, and the exact Sobolev rim threshold.

For eta in R^2 off |eta|=k let beta(eta)=sqrt(k^2-|eta|^2), positive real
inside the disk and positive imaginary outside it, and set

    a_sc(eta)=-i/(2beta(eta))
         integral_Gamma- q(Y)
           exp[-i eta.Y_y+i beta(eta)(t0-Y_t)]dS_Y,

where Y_y=Y-(d.Y)d and Y_t=d.Y. This is an L1 spectral density, with
its grazing-circle values immaterial to the integral. In tempered
distributions and by ordinary absolutely convergent convolution,

    hat f=(2pi)^2 c delta_0+a_sc,
    hat u(xi)=c hat(1_E)(xi)
                 +(2pi)^-2 integral_R2 hat(1_E)(xi-eta)a_sc(eta)deta.

For |eta|>k put a_eta=sqrt(|eta|^2-k^2). The genuine source-gap estimate is

    |a_sc(eta)|<=Q1 exp(-delta a_eta)/(2a_eta).

The propagating disk, locally integrable grazing singularity, evanescent
spectrum and plane mass are all retained. This estimate is on the uncut
scattered spectrum; it does not pass through the actual multiplication
by 1_E as the same exponential bound.

Precisely, put M(tau)=(integral_S1 |S(tau,e)|^2 de)^(1/2). For every
epsilon>0,

    integral_k^infinity exp(2epsilon tau)M(tau)^2 tau dtau=infinity,
    limsup_(tau->infinity) tau^-1 log M(tau)=0,

with log 0=-infinity. This is an angular-mean statement; it supplies
no pointwise lower bound for each e and no polynomial asymptotic
equivalence.

In planar normal coordinates y=s+v n(s), s in C, let m be the least
integer j>=1 such that partial_v^j f(s+v n(s))|v=0 is not identically
zero on the whole C. Such an integer exists and is finite. For each
real a>=0 define H^a(R^2) by the Fourier condition
integral_R2 (1+|xi|^2)^a |hat u(xi)|^2 dxi<infinity. Then

    u belongs to H^a(R^2) if and only if a<m+1/2.

Equivalently integral_k^infinity (1+tau^2)^a M(tau)^2 tau dtau is
finite exactly when a<m+1/2. The endpoint a=m+1/2 fails. No m=1
assumption or nonzero-r assumption on the whole rim is imposed; all
higher rim multiplicities and critical conormal zeros remain.

4. Exact scope of the method obstruction.

For rho=alpha/tau, phi=rho z-i e.y and
P_T=I-nu_+ tensor nu_+ on Sigma, the surface gradient satisfies

    |grad_Sigma phi|^2
       =rho^2[1-(nu_+.d)^2]+[1-(nu_+.e)^2]>=rho^2>0,

where the norm is Hermitian. With
V=conjugate(grad_Sigma phi)/|grad_Sigma phi|^2 and mu the outward
conormal of closure(Sigma) on its complete rim, each smooth amplitude
a on closure(Sigma) satisfies

    integral_Sigma a exp(tau phi)dS
       =tau^-1 integral_C a(V.mu)exp(-i tau e.y)ds
          -tau^-1 integral_Sigma div_Sigma(aV)exp(tau phi)dS.

For tau>=sqrt(2)k, any fixed finite number N of iterations leaves
the full finite rim sum and a surface remainder bounded by
C_N tau^-N exp(alpha H), where H=h_+-t0 and C_N may depend on
the fixed amplitude, wall and N, but is uniform in e and tau.
This is an upper estimate and does not provide a nonzero leading
complex coefficient or a lower bound from a positive support height.

The elementary identity

    integral_R exp(-tau x^2/2-i tau x)dx
                       =sqrt(2pi/tau)exp(-tau/2),  tau>0,

is only a calculus check that a real nondegenerate height maximum need
not control a complex oscillatory lower bound. It is not a scattering
field or an obstacle construction.

The first surviving original-source pairing is exactly R0, with the
complete physical representations in part 2, followed by its finite
rim-jet successors B_j,F_N. The O(tau^-2) sine-moment estimate is an
UPPER bound. The zero angular-mean exponential rate and the threshold
m+1/2 provide no contradictory physical sign. This proposition supplies
no incompatible lower bound, constructs no matching pair, excludes no
fixed original pair, and proves no general N, X, CB or SC uniqueness
theorem. It screens out the inference that uncut source-gap decay
survives sharp restriction, and the height-alone lower-bound inference.
It does not rule out a different physical estimate exploiting additional
properties of the same actual sources.

The sole established predecessor is ccec61f8b1a236b2. All cap/source,
Fourier, critical-value and regularity calculations are contained in the
proof. Historical references to other author notes or facts in the
preserved proof are comparisons of scope and are not dependencies.

. Proof:
# Actual-source cap cancellation and the rim that loses exponential decay

Worker max, controlled round21, stage20261011T164627Z.
Execution backend: PHAROS. AUTHOR DERIVATION — UNVERIFIED.
Final author v2: explicit original-field and distribution definitions added
in the statement; the mathematical conclusions and proofs are unchanged.
No fact_submit call is authorized or made. This is a complete method-limit
candidate, not a proof of N, CB or SC uniqueness. It rederives the needed
identities internally; N19 and MAIN_07 are exposed motivation, not premises.

## 1. Original physical inputs and statement

Fix k>0 and d in S^2 before choosing an original strictly nested CB pair
D_-,D_+. Each D_± is a nonempty bounded open subset of R^3 with a complete
one-sided embedded C-infinity boundary Gamma_±. Each material is path
connected; Gamma_± and G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+. For the sole unit incident
plane p(X)=exp(ik d.X), let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_±,
vanish on Gamma_±, and have outgoing scattered parts s_±. Define their
complete complex far fields by

    s_±(R theta)=exp(ikR) F_far,±(theta)/(4pi R)+O(R^-2),
    theta in S^2.

Assume F_far,-(theta)=F_far,+(theta) for every theta. Accepted fact
**ccec61f8b1a236b2** supplies the actual common field U=U_-, with

    L U=0 in G_-,  L=Delta+k^2,
    U=0 on both complete original walls,
    U=p+s with s outgoing,
    q=partial_nu- U,  r=partial_nu+ U.

Both normals point out of material. These q,r are kept unchanged throughout.
No shape path, extra incident field, removed eigenmode, or chosen density
is introduced. The complete source representation is proved in Section 2.

Write X=y+t d, y in d-perp=R^2. Let h_± be the maximum t on closure(D_±).
Fix any regular value t0 of t|Gamma_+ with h_-<t0<h_+. Set

    z=t-t0, delta=t0-h_->0, c=exp(ik t0),
    K=D_+ intersect {z>0}, Sigma=Gamma_+ intersect {z>0},
    E={y:(y,t0) in D_+}, C=partial E,
    f(y)=U(y,t0), g(y)=partial_t U(y,t0), u=1_E f.

Here C is the full planar rim, not a nodal component in the full shell.
All components of K,E,Sigma,C remain. The regular-level hypothesis gives
a smooth compact planar boundary C and a compact piecewise smooth cap.
In particular nu_y=nu_+-(nu_+.d)d is nonzero at the rim. Write n=nu_y/|nu_y|
for the planar outward unit normal of E there. Surface measure on Sigma is
dS and arclength on C is ds. All Fourier transforms in y use
hat a(xi)=integral exp(-i xi.y)a(y)dy, inverse factor (2pi)^-2.

For a horizontal unit vector e and tau>k put alpha=sqrt(tau^2-k^2) and

    A_±(tau,e)=integral_Sigma exp(-i tau e.y ± alpha z) r dS,
    S(tau,e)=(A_+(tau,e)-A_-(tau,e))/(2alpha).

These are mathematical tests of the fixed field, not new physical data.

The proposed single result has the following conclusions.

**Complete cancellation and its distribution.** Define W=U on K and W=0
off K. Let delta_Sigma denote surface measure on Sigma, delta_C denote
arclength measure on C, and delta_0(z) denote the one-dimensional Dirac
mass at z=0; its prime denotes the distributional z derivative. Then

    L W=-r delta_Sigma+(1_E g)delta_0(z)+u delta'_0(z),       (1.1)
    A_±=hat(1_E g) ∓ alpha hat u,
    S(tau,e)=-hat u(tau e).                                 (1.2)

There is no additional rim delta in (1.1). The bottom dipole and monopole
are both retained. The same statement applies to each complete cap
component with all of its bottom pieces, but no component is deleted here.
Inserting the physical q/r representation in S cancels the whole outer
trace, exactly as in MAIN_07, with the signs proved below.

**Actual rim remainder and an explicit quantitative upper bound.** Put

    b=partial_n f=r|nu_y| on C,
    R0(xi)=hat(1_E partial_t^2 U|t0)(xi)
                         +integral_C b(y)exp(-i xi.y)ds.

Then, for xi=tau e,

    S(tau,e)=-R0(tau e)/(tau^2-k^2).                         (1.3)

Let Q1=integral_Gamma- |q| dS, A_E=area(E), L_C=length(C), and

    C1=(k/delta+1/delta^2)/(4pi),
    C2=(k^2/delta+2k/delta^2+2/delta^3)/(4pi).

Uniformly over the WHOLE family tau>k and e in S^1,

    |S(tau,e)| <= [A_E(k^2+C2 Q1)+L_C C1 Q1]/(tau^2-k^2).  (1.4)

This upper bound is consistent with cancellation; it is not the desired
opposite lower bound. Moreover A_±=O(tau^-1), uniformly in e, as tau grows.
Thus even the growing exponential cap integral A_+ loses every positive
exponential rate, without a support-point assumption.

**All finite orders of the same remainder.** For j>=0 define

    w_j(y)=partial_t^(2j) U(y,t0),
    F_j(xi)=integral_E w_j(y)exp(-i xi.y)dy,
    B_j(xi)=integral_C [partial_n w_j+i(xi.n)w_j]
                                      exp(-i xi.y)ds.

For every integer N>=1,

    hat u(tau e)=sum_(j=0)^(N-1) alpha^(-2j-2) B_j(tau e)
                                      +alpha^(-2N) F_N(tau e). (1.5)

In particular B_0 is the full b-rim transform, because f=0 on C.
Every w_j and every rim derivative comes from the SAME complete q and
the coefficient-one plane. Equation (1.5) is a finite identity, not an
assertion that its series converges as N tends to infinity.

**The precise loss of source-gap decay.** The compact u is nonzero. For

    M(tau)=[integral_S1 |S(tau,e)|^2 de]^(1/2)

one has, for every epsilon>0,

    integral_k^infinity exp(2epsilon tau) M(tau)^2 tau dtau
                                                        =infinity,
    limsup_(tau->infinity) tau^-1 log M(tau)=0.               (1.6)

The convention is log(0)=-infinity. No pointwise-in-direction lower bound
is claimed. The source gap exponentially damps the uncut scattered plane
spectrum; (1.6) proves that this decay cannot simply be transferred through
the actual compact slice restriction.

There is also an exact finite-order description of the rim loss. In planar
normal coordinates y=s+v n(s), let m be the least integer j>=1 for which
partial_v^j f(s+v n(s))|v=0 is not identically zero on the WHOLE C. Such a
finite m exists. For every real a>=0,

    u belongs to H^a(R^2)  iff  a<m+1/2.                     (1.7)

Equivalently, the integral

    integral_k^infinity (1+tau^2)^a M(tau)^2 tau dtau

is finite exactly in this range. This statement retains higher-order and
critical conormal zeros; m=1 is not assumed. The spectral loss has an
explicit rim source and is not caused by grazing or an omitted plane.

## 2. Complete source formula and regularity of the actual trace

The regular support level is a choice, not a shape restriction. If the
distance from closure(D_-) to the complement of D_+ is a0>0, moving an
inner support point by (a0/2)d stays in D_+. Hence h_+>h_-.
For clarity, the needed critical-value assertion has a short direct
surface-chart proof. For a smooth height function H in two coordinates,
split its critical points into those where some Hessian entry is
nonzero and those where the Hessian is zero. Near the former, one
gradient equation defines a smooth curve by the implicit function
theorem; the actual critical points are critical points of the
one-dimensional height restriction. A C1 function sends its
zero-derivative set to a null set: cover by intervals where the
derivative is smaller than epsilon and bound the sum of image lengths.
Countably many curve charts suffice. For the latter set, squares of
side a meeting it have height-image length O(omega(a)a^2), omega(a)->0,
by uniform Taylor remainder at a critical point with zero Hessian.
There are O(a^-2) such squares in each compact chart. Their total image
length tends to zero. A finite compact chart cover proves that regular
values exist in (h_-,h_+). Transversality then gives the stated complete
smooth rim and piecewise smooth cap; nothing is assumed about their
convexity or number beyond compact-manifold finiteness.

Let Phi_k(X)=exp(ik|X|)/(4pi|X|), with L Phi_k=-delta_0.
Apply Green's second identity to U and Phi_k(X-.) on a large ball minus
closure(D_-). The fluid-side boundary normal on Gamma_- is -nu_-. The
zero value trace leaves the term -integral_Gamma- Phi_k(X-Y)q(Y)dS_Y in
the representation of U. The large-sphere term for the plane is p(X):
apply the same identity to the entire plane wave on the full ball. For
the outgoing s and outgoing Phi_k the leading radial Wronskian cancels;
the differentiated outgoing expansions leave a sphere integral tending
to zero. Therefore, at every point of G_-,

    U(X)=p(X)-integral_Gamma- Phi_k(X-Y)q(Y)dS_Y.              (2.1)

No boundary integral operator is inverted. Differentiate only at points
a positive distance from the source. In particular

    r(X)=partial_nu+ p(X)
             -integral_Gamma- partial_nu+(X) Phi_k(X-Y)q(Y)dS_Y. (2.2)

Every point of the closed cap and its bottom is at distance at least
delta from Gamma_-. Thus all derivatives in this note are legitimate.
At fixed height, f=c+O(|y|^-1) as |y| tends to infinity.

The trace f is analytic on the entire connected real plane. One can see
this directly from (2.1): for y replaced by y+i eta with |eta|<delta,
the real part of the squared complex distance to any Y in Gamma_- is

    |y-Y_y|^2+(t0-Y_t)^2-|eta|^2 >0.

The square root with positive real part, and hence Phi_k, is holomorphic
on this tube. Integrating over the compact source preserves local
holomorphy. If f vanished on the nonempty open E, analytic continuation
would make it zero on the whole plane, contradicting its limit c!=0.
Consequently u is nonzero. The material path connection shows E is
nonempty: a path in D_+ from above t0 to D_- crosses that level.

On C the actual outer-wall condition gives f=0. Since f is smooth,
|f(y)|<=C dist(y,C) near the rim. A cutoff in a rim strip of width h,
with derivative O(h^-1), then shows that the zero extension u is H^1.
Indeed the H^1 error is bounded and supported in a strip of area O(h),
and its function error tends to zero. This also proves
grad_y u=1_E grad_y f in distributions. Neither f nor the plane is
assumed to be in unweighted L2(R^2).

## 3. Signs, full-source insertion, and the complex characteristic set

For a smooth compact test phi on R^3, Green's identity on the full
piecewise smooth K gives

    <L W,phi>=integral_partialK (U partial_nu phi-phi partial_nu U).

On Sigma, U=0 and the outward cap normal is nu_+. On the bottom it is
-d. Hence the right side is

    -integral_Sigma r phi + integral_E [g phi-f partial_z phi].

This is exactly (1.1), since <delta'_0,phi>=-partial_z phi|0.
The rim has boundary area zero; the displayed integration formula has
no derivative along the rim and generates no extra codimension-two term.

Both v_±=exp(-i tau e.y ± alpha z) solve L v_±=0. Pairing (1.1)
with v_±, or using the same finite-domain Green identity, gives

    0=-A_±+hat(1_E g) ∓ alpha hat u.

These pairings are valid despite the growing tests: W and its distribution
are compactly supported, so a cutoff equal to one on that support reduces
to a compact test. Subtraction proves (1.2).

For the prescribed sinh test v=exp(-i tau e.y)sinh(alpha z)/alpha,
v=0 on the bottom and partial_nu v=-exp(-i tau e.y) there. For ANY
smooth homogeneous w near the entire closed cap, the same formula yields

    integral_Sigma v partial_nu w
       =integral_Sigma w partial_nu v
                         -integral_E w(y,t0)exp(-i tau e.y)dy. (3.1)

Apply (3.1) to p and separately to every w(X)=Phi_k(X-Y), Y in the
complete Gamma_-. The positive gap permits source Fubini for each fixed
tau. Inserting (2.2), the difference of the two surface terms is exactly

    integral_Sigma [p-integral_Gamma- Phi_k q] partial_nu v
                                =integral_Sigma U partial_nu v=0. (3.2)

This is pointwise cancellation of the outer value trace, before any
large-tau expansion. It removes all terms carried by that trace, not
merely one leading support coefficient. The remaining bottom term is
the complete f from (2.1), with its unit plane and every source phase.

The whole-space distribution also explains a limitation of support
indicators here. With z measured from t0, the growing test has complex
Fourier frequency zeta=(tau e,i alpha), satisfying zeta.zeta=k^2.
The entire Fourier transform of L W is
(k^2-zeta.zeta) hat W(zeta), which vanishes on this complex characteristic
set. Thus the upper surface source and the bottom monopole/dipole are
tested on an exact PDE cancellation set. A support upper bound for an
unrestricted Fourier-Laplace transform supplies no lower bound on this
restriction. No general support-recovery theorem is being invoked here.

## 4. The first remaining source is on the rim

Because f=0 on C, a second planar integration by parts gives

    (Delta_y+k^2)u
       =-1_E partial_t^2 U|t0 - b delta_C.                  (4.1)

To check its sign, for a smooth test psi integrate integral_E f Delta psi
twice. The boundary term is -integral_C (partial_n f)psi; the term
f partial_n psi is zero. The PDE gives (Delta_y+k^2)f=-partial_t^2 U.
Fourier transforming (4.1) gives alpha^2 hat u=R0, proving (1.3).

The tangential derivatives of U vanish on the smooth outer wall, so
grad U=r nu_+ there. Projection onto the bottom plane yields

    b=r|nu_y|=-integral_Gamma- partial_n(y) Phi_k((y,t0)-Y)q(Y)dS_Y. (4.2)

The plane has no horizontal derivative. In addition

    partial_t^2 U(y,t0)
           =-k^2 c-integral_Gamma- partial_t^2 Phi_k((y,t0)-Y)q(Y)dS_Y. (4.3)

Equations (4.2)-(4.3) are the complete original-source content of R0.
The rim is not a chosen new load. It is the boundary of the actual slice,
and both of its complex source phases and its full geometry remain.

For a real radial distance R>=delta,

    |Phi'_k(R)| <= (k/R+1/R^2)/(4pi),
    |Phi''_k(R)| <= (k^2/R+2k/R^2+2/R^3)/(4pi).

A directional second derivative along d is
Phi''(d.Rhat)^2+(Phi'/R)(1-(d.Rhat)^2), so its absolute value is at most
C2. The first derivative is at most C1. Thus

    |b|<=C1 Q1,  |partial_t^2 U|<=k^2+C2 Q1,

and (1.4) follows by the triangle inequality over all E and all C.
These estimates control size, not a favorable complex sign.

For completeness, the allegedly growing A_+ is itself small. The function
g is smooth on closure(E); directional integration by parts gives, uniformly
in unit e,

    tau |hat(1_E g)(tau e)|
        <=integral_E |grad_y g|+integral_C |g|.

Combine this with alpha|hat u|=O(tau^-1) from (1.4) to get
A_±=O(tau^-1). This is a bound for the full cap integral; no favorable
patch, real height critical point, or density sign has been isolated.

For every j, L(partial_t^(2j)U)=0. Planar Green's identity, now retaining
the possibly nonzero trace w_j on C, says

    alpha^2 F_j=F_(j+1)+B_j.                                (4.4)

Iteration proves (1.5). Explicitly,

    w_j=(ik)^(2j)c
                -integral_Gamma- partial_t^(2j)Phi_k((y,t0)-Y)q(Y)dS_Y.

Normal differentiation in B_j stays under this same integral; the plane
term also remains in i(xi.n)w_j when j>=1. Source separation bounds every
fixed finite derivative order. It does not bound the infinite sequence of
constants independently of the order. Deleting B_j to retain only a
small high-order interior remainder would delete actual rim sources.

## 5. What the positive source height gap actually damps

This section derives the uncut spectrum only to identify the invalid
transfer step; it does not appeal to an unproved half-space theorem.
For horizontal frequency eta set beta=sqrt(k^2-|eta|^2), positive real
inside the disk and positive imaginary outside. For positive vertical
separation a, horizontal Fourier transformation of L Phi_k=-delta gives

    hat Phi_k(eta,a)=i exp(i beta a)/(2beta).                 (5.1)

One precise way to justify (5.1) is to replace k by k+i epsilon in the
kernel only. The one-dimensional Fourier ODE has the decaying solution
i exp(i beta_epsilon |a|)/(2beta_epsilon); its derivative jump is -1.
Let epsilon decrease to zero after integrating against the fixed q.
Near the grazing circle its absolute value is bounded by a constant
times ||eta|-k|^-1/2, which is integrable in two horizontal dimensions.
At high frequency the source gap supplies exp(-delta sqrt(|eta|^2-k^2)).
These bounds justify the source interchange and the limit in L1 of the
spectral density. The resulting exact decomposition is

    hat f=(2pi)^2 c delta_0+a_sc,
    a_sc(eta)=-i/(2beta) integral_Gamma- q(Y)
                exp[-i eta.Y_y+i beta(t0-Y_t)]dS_Y.           (5.2)

The density a_sc is L1; the full trace f need not be L2. In the evanescent
region, with a_eta=sqrt(|eta|^2-k^2),

    |a_sc(eta)|<=Q1 exp(-delta a_eta)/(2a_eta).               (5.3)

This is the true exponential estimate supplied by height separation.
It holds for the scattered spectrum BEFORE spatial restriction.

Since a_sc is L1 and E has finite area, ordinary Fubini gives

    hat u(xi)=c hat(1_E)(xi)
          +(2pi)^-2 integral_R2 hat(1_E)(xi-eta)a_sc(eta)deta. (5.4)

Large xi in (5.4) includes small eta from the propagating disk, as well
as the constant plane term. The factor exp(-delta a_eta) is not
exp(-delta sqrt(|xi|^2-k^2)). Moving it outside the convolution would
be an invalid replacement of eta by xi. The true f=0 rim condition
cancels some low regularity terms, as (4.1) shows. It leaves a finite-order
rim defect, proved next; it does not make the zero extension analytic.

Suppose the weighted integral in (1.6) were finite for some epsilon>0.
Using (1.2) and polar coordinates, and the bounded low-frequency
transform of u, this would mean

    exp(epsilon|xi|)hat u(xi) belongs to L2(R^2).

For each b<epsilon, Cauchy--Schwarz gives integrability of
|xi|^j exp(b|xi|)|hat u(xi)| for every fixed nonnegative integer j.
Consequently Fourier inversion defines a holomorphic function in the
tube |Im y|<epsilon: on every smaller tube the integral and all its
derivatives converge uniformly on compact sets. Its real restriction
equals u. But u=0 on the nonempty open complement of closure(E).
The identity principle, successively along real coordinate lines or by
the convergent local power series, makes that restriction identically
zero. This contradicts Section 2. The integral must therefore diverge.

The upper bound (1.4) implies limsup tau^-1 log M(tau)<=0. If this
limsup were strictly negative, M(tau) would be bounded by exp(-a tau)
for all sufficiently large tau and some a>0. The weighted integral
with any epsilon<a would be finite, including its bounded initial
interval. This contradiction proves the second assertion of (1.6).

This is an angular-mean growth rate of ZERO, not an assertion of a
uniform directional lower bound or of polynomial asymptotic equivalence.
It is compatible with zeros at individual frequencies or directions.

## 6. Sharp finite-order rim regularity, including critical r zeros

The additional claim (1.7) makes the obstruction more specific than
"cutoffs may cost derivatives." A compact smooth planar boundary has
a normal tubular chart y=s+v n(s), with v<0 inside E. Write
F(s,v)=f(s+v n(s)). Every component of C is included in this chartwise
notation. We have F(s,0)=0.

If partial_v^j F(s,0) vanished on all C for every j>=0, differentiating
these zero functions tangentially would make every mixed chart jet zero
at each rim point. The smooth change of coordinates is invertible, so
every ambient Taylor coefficient of f would vanish there. Analyticity
of f would then force f to be identically zero, contrary to Section 2.
Therefore the integer m in the statement is finite. By its definition,
all chart derivatives of order below m vanish on C, and Taylor's formula
gives

    F(s,v)=v^m a(s,v),
    a(s,0)=partial_v^m F(s,0)/m!,

with a smooth and a(.,0) not identically zero. This uses no analyticity
of the rim and no nonvanishing assumption on r at every rim point.

All ambient derivatives of f of order less than m consequently vanish
on C. Repeated distributional differentiation shows

    D^gamma u=1_E D^gamma f,  |gamma|<=m.                    (6.1)

At each differentiation up to order m the possible wall delta has a
coefficient equal to a lower-order zero trace. Thus u is in H^m.

Here is a direct fractional-regularity check. If w=1_E h with h smooth
near closure(E), the area of E symmetric-difference (E-z) is O(|z|)
for small z. On the overlap, the squared difference of the two smooth
values is O(|z|^2). It follows that

    ||w(.+z)-w(.)||_L2^2 <= C min(|z|,1).                   (6.2)

For 0<sigma<1, Plancherel followed by nonnegative Fubini gives

    integral_R2 ||w(.+z)-w||_L2^2 / |z|^(2+2sigma) dz
       =c_sigma integral_R2 |xi|^(2sigma)|hat w(xi)|^2 dxi,  (6.3)

where 0<c_sigma<infinity. To check the constant and the range without
an external theorem, insert |exp(i xi.z)-1|^2, rotate xi, and rescale z
by |xi|. Near zero its numerator is O(|z|^2); at infinity it is bounded.
Those estimates give finiteness precisely for 0<sigma<1. Formula (6.2)
makes the left side of (6.3) finite for sigma<1/2. Apply this to every
order-m derivative in (6.1) to get u in H^(m+sigma) for sigma<1/2.
Lower nonnegative orders follow by monotonicity of the Fourier weights.

For failure at the endpoint, choose a rim point where
a(s,0)!=0, and a fixed planar unit vector ell with ell.n!=0 there.
This local selection is ONLY a regularity test on the complete u; no
wall source is replaced by its restriction to this arc. At that point

    D_ell^m f =m! a(s,0)(ell.n)^m !=0.

It remains nonzero on a short rim arc and its sufficiently small inner
collar. The distribution D_ell^m u equals 1_E D_ell^m f by (6.1). It
has a nonzero jump from this inner value to zero outside E.

For inner and outer normal distances r,r'>0 and tangential displacement
l with |l|<r+r', the chart distance is bounded above by C(r+r'), while
the squared value difference is bounded below by a positive constant.
Restricting the sigma=1/2 double integral in (6.3) to these pairs and
integrating in l yields a lower bound which is a positive multiple of

    integral_0^a integral_0^a (r+r')^-2 dr dr'=infinity.

The tangential base point ranges over a shorter fixed arc; the Jacobians
are uniformly bounded above and below. Thus D_ell^m u is not H^(1/2),
and u is not H^(m+1/2). Larger orders are excluded by monotonicity. This
proves the complete equivalence (1.7).

The final spectral equivalence in the statement follows by Plancherel,
(1.2), and polar coordinates. The omitted disk |xi|<=k contributes a
finite quantity at every finite order because u is compact L1.
For m=1 the jump coefficient is exactly b=r|nu_y| in (4.2). If b
vanishes identically on the rim, the proof proceeds to the first
nonzero higher jet; it neither deletes nor divides by a zero of r.

## 7. The full tangential phase prevents a height-only lower bound

This is a separate audit of the attempted asymptotic mechanism. It is
not used as a premise in Sections 2-6. Let rho=alpha/tau and define on
the actual smooth cap wall

    phi=rho z-i e.y,  P_T=I-nu_+ tensor nu_+.

The squared Hermitian norm of its surface gradient is

    |grad_Sigma phi|^2
       =rho^2[1-(nu_+.d)^2]+[1-(nu_+.e)^2] >=rho^2.         (7.1)

Indeed d,e are orthonormal, so (nu_+.d)^2+(nu_+.e)^2<=1 and rho<=1.
For tau>=sqrt(2)k the lower bound is at least 1/2, uniformly on every
cap piece and every e. There is no real stationary point of the full
complex phase. At a real height maximum, grad_Sigma z=0 but the
horizontal oscillatory derivative is -i e, not zero.

Set V=conjugate(grad_Sigma phi)/|grad_Sigma phi|^2. In the bilinear
complex dot product V.grad_Sigma phi=1. If mu is the outward conormal
of closure(Sigma) along its whole rim, integration by parts gives for
every smooth amplitude a

    integral_Sigma a exp(tau phi)
       =tau^-1 integral_C a(V.mu) exp(-i tau e.y)ds
          -tau^-1 integral_Sigma div_Sigma(aV)exp(tau phi)dS. (7.2)

For each fixed N, iteration gives a finite sum of rim terms plus a
surface remainder bounded by C_N tau^-N exp(alpha H), H=h_+-t0.
The coefficients depend on full wall/amplitude derivatives. This is
an upper estimate. It supplies neither a positive leading coefficient
nor a lower bound of exp(alpha H) times a power of tau. Taking N
proportional to tau without controlling these constants would be an
additional unjustified step. Formula (7.2) itself is valid on the full
surface and does not assume it is a graph or has a nondegenerate top.
Even an additional analytic derivative bound would still be an upper
estimate; it would not prove that a nonzero leading complex coefficient
survives the actual cancellation.

For the actual amplitude r, Sections 3-6 do more than this general
integration by parts: the original zero trace gives A_+=O(tau^-1)
and S=O(tau^-2), and the exact residual is determined by the full rim
and bottom source jets. Thus a local height maximum cannot be substituted
for an analysis of the complete complex tangential phase.

One minimal calculus check of the faulty intermediate inference is

    integral_R exp(-tau x^2/2-i tau x)dx
                      =sqrt(2pi/tau)exp(-tau/2),  tau>0.     (7.3)

The real part of the exponent has its unique nondegenerate maximum at
zero, but the integral has an extra exponential loss. To verify (7.3),
let J(b)=integral exp(-tau x^2/2-i b x)dx for real b. Differentiation and real-line
integration by parts give J'(b)=-(b/tau)J(b); its value at zero is the
Gaussian integral sqrt(2pi/tau). Set b=tau. This check is not a field,
obstacle, changed source, or proposed physical counterpair. It only
refutes the unsupported real-maximum-to-complex-lower-bound inference.

## 8. Exact outcome and first quantity still lacking a physical estimate

The large terms in the inserted q/r formula are
integral_Sigma p partial_nu v and
integral_Gamma- q(Y) integral_Sigma Phi_k(X-Y)partial_nu v(X).
Their difference is zero pointwise in the outer trace for every tau,e.
The first surviving object is R0 in (1.3), with both terms written in
(4.2)-(4.3); its higher-order successors are B_j and F_N in (1.5).

Positive separation supplies (5.3) and finite derivative bounds for
these actual kernels. It supplies no lower bound on their complex
oscillatory pairings. The restriction (5.4) transfers low frequencies
and the plane into high frequencies, while (4.1) locates the first
new measure on the complete rim. Sections 5-6 establish that a finite
rim singularity really remains: exponential weighted control fails,
and the exact Sobolev threshold is m+1/2. This goes beyond reducing the
source insertion once again to S=-hat u.

The desired incompatible estimate has NOT been obtained. In particular
(1.4) is an upper bound and (1.6)-(1.7) are regularity necessities, not
growth that contradicts boundedness of hat u. A new result exploiting
further fixed-source information could still supply an incompatible
estimate and thereby exclude the hypothetical pair. Nothing here
constructs such a pair or proves that every physical separation estimate
must fail. The narrowly rejected step is transferring uncut spectral
decay through a sharp spatial restriction or inferring a lower bound
from positive height alone.

The N19 mixed-flux quantity M_E and its required strict opposite bound
remain unpaid; the whole-component phase consumer from e1a550f65eb9c368
is a different domain and receives no new sign here. No use of its
proof or of compact-interior fact184062570f94c998 is needed for the
present result. General N/X/CB/SC remain OPEN.

The specific enclosure-method source check is recorded separately in
SOURCE_READING_LEDGER.md. No external theorem is a premise of this
author derivation. No native acceptance is claimed.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json.
codex
I’ll use the sequential-verification, reference-checking, and report-synthesis skills to check the proof in order, verify the cited predecessor, and write the verdict to the requested JSON file.
exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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
/bin/bash -lc 'rg --files -g AGENTS.md -g GUIDANCE.md -g SKILL.md .agents ../expert_guidance . 2>/dev/null' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
../expert_guidance/GUIDANCE.md

exec
/bin/bash -lc 'cat ../fact_graph/facts/ccec61f8b1a236b2.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.

The two original walls are compact, disjoint, smooth, and positively
separated. Every bounded truncation used below is a smooth open set with
finitely many boundary components. The exterior is connected. All
constants may depend on the fixed geometry and fixed positive k; no
uniform geometric, spectral, or frequency bound is asserted.

### 0.1 Trace, lifting, weak Green formula, and compactness

Source CWGLS2012 is S. N. Chandler-Wilde, I. G. Graham, S. Langdon, and
E. A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89--305,
DOI 10.1017/S0962492912000037. The actual carrying original is the
published author/repository PDF at
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf
(also archived in the project). Its definition of a Lipschitz open set
is Appendix A.2, pp.273--274; unlike its word "domain", that phrase does
not require connectedness. The normal points from the bounded material
into its complement.

The used trace statement is in Appendix A.4, p.279, following (A.24):
on a Lipschitz open set O, the map gamma:H^1(O)->H^{1/2}(boundary O)
is bounded and has a bounded linear right inverse. The kernel of gamma
is H_0^1(O), the closure of compactly supported smooth functions, as
stated on p.280 before (A.27). Equation (A.24), p.279, identifies
H^{-1/2} with the continuous anti-dual of H^{1/2} using the extension
of integral a conjugate(b). Thus for a smooth interior surface Sigma
and sigma in L2(Sigma),

    |integral_Sigma sigma conjugate(gamma z)|
          <= C ||sigma||_L2 ||z||_H1.

The trace on such an interior surface is obtained on either side in a
smooth bounded collar. The two traces agree for a single H^1 function.
Consequently every surface forcing used here is an H^1 dual functional.
We do not make that assertion for arbitrary distributions.

CWGLS2012 (A.27)--(A.29), pp.280--281, gives the used weak normal trace:
if z in H^1(O) and Delta z in L2(O), then partial_n z in H^{-1/2}
is determined by

    <partial_n z,phi> = integral_O
              [grad z dot grad conjugate(L phi)+(Delta z)conjugate(L phi)],

where L is a bounded trace lift. It obeys the bound
C(||z||_H1+||Delta z||_L2), and replacing L phi by any H^1 function with
trace phi gives the same value. These statements apply to the shell,
each truncated exterior, and separate collars. No regularity through a
surface source is inferred. The source's own references to McLean are
not claimed as separately inspected book passages. The introductory
line on p.280 literally prints the inconsistent equality H^2(D)=W_2^1(D);
this was checked in the rendered original, not silently corrected OCR.
Our space is explicitly {z in H^1(O): Delta z in L2(O)}. The displayed
normal-trace formula proves the claimed mapping on that space directly:
two lifts differ by an H_0^1 function, on which the weak equation and
density give zero difference; Cauchy--Schwarz and the bounded lift give
the stated norm estimate. Nothing relies on the misprinted exponent.

For compactness, the exact used theorem is John K. Hunter, *Notes on
Partial Differential Equations*, author's revision 18 June 2014,
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf,
Theorem 3.45 and proof, pp.73--74, and Theorem 3.49(1), p.76.
Specialized to n=3,p=q=2, these give compact H_0^1(O)->L2(O) for
bounded open O, and compact H^1(O)->L2(O) when O is bounded with C^1
boundary. Section 3.11, p.75, explains the finite-chart extension.
These hypotheses hold for the shell and the enclosing truncation.
The theorem is used componentwise for complex functions. The compact
surface embeddings H^t(Sigma)->H^s(Sigma), -1<=s<t<=1, are explicitly
stated and used in CWGLS2012, proof of Theorem 2.27, p.126.

For clarity, the smooth-domain trace construction can also be seen
directly in a flat chart. Put a=(1+|xi|^2)^{1/2}. For a compactly supported
smooth function on t>=0, integration of the derivative of its squared
tangential Fourier transform gives

    a |u_hat(xi,0)|^2 <= integral_0^infinity
                           (|partial_t u_hat|^2+a^2|u_hat|^2)dt.

Integration in xi proves the trace estimate. Conversely
u_hat(xi,t)=exp(-at)g_hat(xi) has that H^1 energy exactly
integral a|g_hat|^2 dxi. Multiplying by cutoffs and summing in smooth
boundary charts gives the bounded lift. The chart definitions of the
fractional norms and duality are precisely those in CWGLS2012 (A.23)--(A.24).
Smooth prescribed data have a smooth lift by constant normal extension
times a collar cutoff. These lifts do not require solving Helmholtz.

### 0.2 Boundary regularity and distributional continuation

Hunter's original Chapter 4 was opened at equations (4.34)--(4.37),
pp.110--111, the difference-quotient proof of Theorem 4.27, pp.112--114,
and Theorems 4.30--4.31 with their preceding change-of-variables argument
and proof, pp.114--116. The precise used boundary assertion is this:
for a bounded C^{j+2} open set O, a real symmetric uniformly positive
matrix a with C^{j+1} coefficients, F in H^j(O), and
z in H_0^1(O) satisfying -div(a grad z)=F weakly, one has

    z in H^{j+2}(O),
    ||z||_{H^{j+2}} <= C (||F||_{H^j}+||z||_L2),  j=0,1,2,... .

The source's j=0 proof estimates tangential difference quotients first;
uniform positivity of the normal coefficient then recovers the second
normal derivative from the equation. Its higher-order statement follows
by iteration. We apply the real theorem separately to real and imaginary
parts. For a fixed Helmholtz field the leading matrix is the identity,
and F=k^2 z; bootstrapping gives every finite order. For the pulled-back
equation the leading matrix is real, smooth and uniformly positive for
small real t. The mass term k^2 n_t z is put on the right-hand side.

Here is the actual localization, so this theorem is never applied to a
nonzero artificial boundary trace. Near a physical wall subtract its
smooth collar lift and multiply by a cutoff that is one near that wall
and vanishes near an enclosing sphere lying in the fluid. The resulting
function has zero trace on every boundary of the bounded truncation.
The cutoff commutators are supported away from the physical wall, where
interior regularity supplies all required orders. Apply the theorem at
j=0 and then at successive j. For shell eigenfunctions no lift is needed:
their full Dirichlet trace is zero. Resonance affects solvability, not
these a priori regularity estimates; no eigenfield is projected out.

The distributional regularity used for zero extension can be proved in
the needed constant-coefficient case. A compactly supported distribution
has finite order, so testing it on exponentials shows that its Fourier
transform grows at most polynomially. It therefore belongs to H^{-N}
for some integer N. The Fourier transform is an L2 isomorphism with the Parseval identity
of Hunter Theorem 5.71, p.171 (normalization constants can be absorbed
in the Sobolev norm). The Fourier definition, including negative
orders, is Hunter, Section 5.C, Definition 5.74 and discussion,
pp.172--173.
If (Delta+k^2)z=0 distributionally, then for a compact interior cutoff chi,

    (1-Delta)(chi z)=(1+k^2)chi z
                         -2 grad chi dot grad z-(Delta chi)z.

When z is locally H^s on a slightly larger set, the right side is
H^{s-1}; multiplication in Fourier space by (1+|xi|^2)^{-1} puts chi z
in H^{s+1}. Repeating on nested cutoffs starts at s=-N and proves every
finite Sobolev order. For s>|alpha|+n/2, the integrability of
|xi|^{2|alpha|}(1+|xi|^2)^{-s} and Fourier Cauchy--Schwarz bound
the sup norm of partial^alpha z. Thus z is smooth. The same argument
starting at H^1 gives bounded higher interior norms on smaller sets.

For analyticity the exact imported statement is Hunter Theorem 2.10,
pp.24--25: a C^2 harmonic function on an open subset of R^n is real
analytic. Its factorial derivative estimate and Taylor-remainder proof
were read, together with Corollary 2.11 and its connectedness proof,
p.25. Apply this to exp(kt)z(x) on a product with an interval in R^4;
its four-dimensional Laplacian is zero. Real and imaginary parts are
treated separately. An analytic function vanishing on an open set is
zero on its connected domain, by the open-and-closed set of points with
zero full jet. Hence a zero value and zero normal trace on a smooth
wall patch imply local zero extension and then continuation: Green's
weak formula above shows that the zero extension has no interface
source. This argument requires no analytic wall.

### 0.3 Hilbert inversion and range closure: proofs of the limited inputs

The following arguments supply the functional-analytic steps instead of
leaving "Fredholm alternative" or "orthogonal closure" as unexpanded
premises. They apply to real or complex Hilbert spaces.

A closed subspace M has an orthogonal projection: the parallelogram law
shows that any sequence in M minimizing distance to a given x is Cauchy;
its limit m lies in M. Varying m by real, and in the complex case
imaginary, multiples of elements of M proves x-m perpendicular to M.
This proves (M^perp)^perp=M. It also proves Riesz representation.
For a nonzero continuous linear functional ell, take u perpendicular to
ker ell with ell(u)!=0. Every x minus ell(x)u/ell(u) lies in ker ell,
so ell(x)=(x,conjugate(ell(u))u/||u||^2) with a linear-first complex
inner product. The anti-linear version follows by conjugation. Thus
the bounded Hilbert adjoints and the isomorphism associated with a
positive form that defines an equivalent Hilbert norm both exist.

Let K be compact on a Hilbert space. Cover the image of its unit ball
by finitely many epsilon-balls and project onto the span of their
centers. This gives a finite-rank F with ||K-F||<1. Consequently

    I+K = (I+K-F)[I+(I+K-F)^{-1}F].

The first factor has a bounded inverse by its norm-convergent Neumann
series. Write J=(I+K-F)^{-1}F and E=range J, a finite-dimensional
subspace invariant under I+J. If I+J is injective, its restriction to
E is invertible. For each y solve (I+J)e=J y in E and put x=y-e;
then (I+J)x=y. This formula gives a bounded inverse. Thus an injective
compact perturbation of an isomorphism between the Hilbert space and
its anti-dual is an isomorphism, after the positive-form identification.
This is exactly the Fredholm implication used below. The printed
standard statement is also visible in CWGLS2012, Appendix introduction,
p.269, but the limited result here has been proved.

For any bounded real Hilbert operator T, y perpendicular to range T
is equivalent to T*y=0 by the defining adjoint equality. The projection
argument then gives closure(range T)=(ker T*)^perp, with closure in the
specified Hilbert norm. In particular this applies to complex L2
regarded as a real Hilbert space, not its complex-linear adjoint.

### 0.4 Smooth range closure: the precise separation argument

Let X be a real locally convex space and M a closed linear subspace.
If x is not in M, choose a continuous seminorm p (the maximum of a
finite number of defining seminorms, with positive weights) for which
delta=inf_{m in M}p(x-m)>0. Such a p exists because an open neighborhood
of x is disjoint from M. On X/M the quotient seminorm
p_bar([z])=inf_{m in M}p(z-m) has p_bar([x])=delta. The functional
ell(t[x])=t delta on the one-dimensional span is dominated by p_bar.

For completeness, the dominated real-linear extension step is as
follows. If ell<=p on a subspace Y and z is not in Y, choose a real c
between

    sup_{y in Y}(ell(y)-p(y-z))
          and inf_{y in Y}(p(y+z)-ell(y)).

The first quantity is no larger than the second: for any y1,y2 use
ell(y1+y2)<=p(y1+y2)<=p(y1-z)+p(y2+z). The bounds obtained at y=0
also show the displayed interval has finite endpoints. Setting
ell(y+t z)=ell(y)+t c gives an extension dominated by p for positive
and negative t, by rescaling these same inequalities. A maximal
extension obtained by the union of a chain (Zorn's lemma) has the whole
space as domain, since this step extends any proper subspace. Applying
it to p_bar and pulling back gives a functional L on X with L(M)=0,
L(x)=delta, and |L(z)|<=p(z). It is continuous. This proves the exact
locally convex separation needed below.

For a compact smooth wall, a distribution is, by definition, a
continuous linear functional on its smooth functions with their usual
seminorms. Every real continuous functional on complex smooth functions
has the form Re<conjugate(lambda),w>: if w=u+iv, set
T(u)=L(u), S(u)=L(iu), and lambda=T+iS. This also proves uniqueness.
Taking X to be the real or complex smooth target regarded as real,
the preceding separation argument proves the distributional transpose
criterion. No closed range, finite energy for a distribution, or
divisibility by a vanishing coefficient follows from it.

### 0.5 Outgoing foundation and the exact shape-derivative convention

For the exterior problem, CWGLS2012 defines the complete exterior and
Sommerfeld condition in (2.9), p.104, and (2.12), p.105. Theorem 2.10,
p.106, gives existence and uniqueness for each f in H^{1/2}(Gamma)
and every real k>0 on a bounded Lipschitz obstacle with connected
exterior. The proof uses Corollary 2.28 and Theorem 2.27, pp.126--127,
with a combined-potential parameter of nonzero real part; no real
interior Dirichlet inverse or nonresonance hypothesis is used.
Theorem 2.31, p.129, gives the bounded exterior normal map
H^{1/2}->H^{-1/2}. Theorem 2.21, (2.48), p.117, gives
w=D_k f-S_k partial_n w. Theorem 2.15 at s=0, p.110, bounds compactly
cutoff single layers H^{-1/2}->H^1(R^3) and double layers
H^{1/2}->H^1 on each side. Here
S_k sigma(x)=integral exp(ik|x-y|)sigma(y)/(4pi|x-y|),
and D_k uses its material-normal y derivative. These maps prove
bounded dependence into H^1 of each fixed exterior truncation, including
its wall collar. Differentiation on separated sets, and Section 0.2
at the wall for smooth data, give the higher norms used below.

The fixed-domain inverse in Section 1 is also proved directly. Its exact
spherical outgoing normal map and the zero-frequency comparison occur
in Kirsch1993, equation (2.7) and the following paragraph, p.84.
Source Kirsch1993 is Andreas Kirsch, *The domain derivative and two
applications in inverse scattering theory*, Inverse Problems 9 (1993),
81--96, DOI 10.1088/0266-5611/9/1/005; the opened publisher scan is
https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf.
It gives the entries k h_ell'(kR)/h_ell(kR), and boundedness
H^{1/2}(S_R)->H^{-1/2}(S_R) with compact difference from
-(ell+1)/R. Thus the spherical expansion is on all angular modes.
Section 1 additionally checks the relevant fixed-argument asymptotic
and sign of its imaginary part.

CWGLS2012 Lemmas 2.5--2.6, p.105, give a smooth far field and its
limiting flux, with uniform
asymptotic w=e^{ikr}F_CW/r+O(r^{-2}) in three dimensions. Our convention
is F=4pi F_CW. Lemmas 2.7--2.8, p.106, give zero far-field/zero-flux
uniqueness on the connected exterior. All far-field limits below use
this conversion. For smooth traces on a separated sphere, (2.48)
also differentiates in angle, giving a bounded map from its H^{1/2}
trace to every fixed angular smooth norm, since the normal trace is
bounded in H^{-1/2}. These estimates justify differentiating the
complete far field after an H^1 shape differentiation.

Kirsch1993 Theorem 2.1 and (2.5), p.83, states, for a bounded connected
C^2 obstacle in dimension two or three, fixed incident plane and k,
and a real C^2 vector perturbation a, that the derivative of the far
field is the far field of the outgoing homogeneous solution with
trace -(a dot nu)partial_nu U. The defining derivative (2.4) is uniform
in observation direction. Its proof, pp.83--87, and Remark (a), p.88,
were read, including the pullback and material/Eulerian distinction;
the displayed trace in the p.83 scan was visually checked. Our two
original connected smooth obstacles and real smooth normal speeds
satisfy exactly these hypotheses. Section 1 retains the fixed-domain
derivation too; it also works for the single-obstacle statement when
the material has more than one component, since it uses only the
connected exterior and smooth compact walls. No topology or interior
nonresonance from a different range theorem is imported. The FF4
normalization simply multiplies this derivative by 4pi.

Finally, the integral Green potentials with L2 density have the claimed
finite-energy meaning without a hidden singular-kernel assumption.
For sigma in L2(Gamma_+), take the free single layer S_{Gamma_+}sigma.
Theorem 2.15 makes it H^1 locally across Gamma_+, because
L2 embeds continuously in H^{-1/2}. Its trace near Gamma_- is smooth,
by the positive gap. Add the outgoing correction with the negative of
that inner trace. The resulting field has zero inner trace, source
-sigma delta_{Gamma_+}, and is H^1 on bounded truncations; uniqueness
identifies it with integral G(z,x)sigma(x)dS_x. It has one common
H^{1/2} trace across Gamma_+, and its normal jump, exterior minus
shell, is -sigma in H^{-1/2}, as follows by applying the weak Green
formula on both sides. The L2-to-H^1 bound, trace bound, and separated
sphere far-field bound justify all L2 limits and products in Section 6.
They make no finite-energy assertion for the distributional multipliers
used only in Section 2.


## 1. Outgoing foundation and the limited shape derivative

We record the needed fixed-domain argument, with the analytic inputs
proved or precisely sourced in Section 0. It also reconstructs the
limited real shape derivative carried by Kirsch1993 Theorem 2.1.
No resonant interior Dirichlet operator is inverted. The historical
C054 fixed outgoing construction and fact 2abf707933a28273 were inspected
as provenance and overlap checks; their conclusions are not premises.

Choose R with closure(D_+) compactly inside B_R, and first consider any
one fixed obstacle D among the originals. Set X=B_R minus closure(D)
and V={w in H^1(X): w=0 on the complete inner wall}. The exact outgoing
Dirichlet-to-Neumann operator on S_R is diagonal on all spherical
harmonics of degree ell, orthonormal for surface measure on S_R, with entry

    T_ell=k h_ell'(kR)/h_ell(kR).

Here h_ell is the outgoing spherical Hankel function. Its real/imaginary
Wronskian gives

    Im T_ell=1/(k R^2 |h_ell(kR)|^2)>0.

There is no exceptional real k in its denominator. The fixed-argument
formula

    h_ell(z)=-i(2ell-1)!! z^(-ell-1) exp(iz) B_ell(z),
    B_ell(z)=sum_(j=0)^ell (-iz)^j/j!
                   product_(a=0)^(j-1) 2(ell-a)/(2ell-a)

shows T_ell=-(ell+1)/R+O(1/(ell+1)). For completeness, at fixed |z|<=M
each product is in [0,1]; its difference from 1 is bounded by
j(j-1)/(2ell) for j<=ell. The omitted tail of exp(-iz) has the same
O_M(1/ell) bound after bounding it by the sum of j^2 M^j/(ell j!).
Thus B_ell=exp(-iz)+O_M(1/ell), and Cauchy's formula on a slightly
larger disk gives the derivative estimate. Finitely many small ell
are bounded separately. Consequently T maps H^(1/2) to H^(-1/2), and
its difference from the diagonal map -(ell+1)/R is compact between
these spaces.

The form

    a(w,z)=integral_X(grad w dot grad conjugate(z)-k^2 w conjugate(z))
                  -<T gamma w,gamma z>

is a compact perturbation of the positive form
integral_X |grad w|^2+sum_(ell,m)(ell+1)|gamma w_(ell,m)|^2/R.
This positive form controls the H^1 norm: otherwise an H^1-normalized
sequence with gradient and outer trace tending to zero would have,
by compactness into L2, a limit constant on each component and with
zero outer trace. The truncated exterior X is connected. Indeed a path
in the connected full exterior can have each excursion outside B_R
replaced by a path in an obstacle-free spherical collar. The constant
limit is therefore zero, contradicting normalization. Compactness into
L2 follows in smooth boundary charts by a bounded extension and Fourier
tail truncation on a containing cube, or by Hunter Theorem 3.49(1) as
specialized in Section 0.1. The trace bound there supplies the upper
bound for the form.

The kernel of a is zero. A homogeneous solution is extended by its exact
outgoing spherical expansion. Its imaginary Green identity is
Im<T gamma w,gamma w>=0. The positive entries above force every outer
trace coefficient to be zero. The outgoing expansion is then zero
outside the sphere, and analytic continuation gives zero in the full
connected exterior. Interior analyticity can be reduced to that of
harmonic functions: exp(kt)w(x) is harmonic in (x,t) in four dimensions.
The finite-rank proof of the compact-perturbation implication in
Section 0.3 now makes a invertible as a map from V to its anti-dual.
This argument uses no inverse for a real interior Dirichlet operator.

Smooth boundary data are handled by a smooth collar lift; H^(1/2) data
by the bounded lift obtained in flattened charts from the Fourier
extension exp(-t sqrt(1+|xi|^2)). A compact volume or surface source is
a continuous functional on V in the cases used here. In particular a
density in L2(Gamma_+) defines a bounded H^1 dual functional by the trace
bound, so the same inverse gives a unique outgoing H^1 solution across
that surface. Smooth data give smooth solutions up to each separate
wall, using tangential difference quotients in flattened charts and the
equation to recover the second normal derivative, followed by iteration.
The same estimates give all fixed higher norms away from the source.

Here is the shape derivative actually required. Extend a real smooth h
to a smooth compactly supported vector field V_0 with V_0=h nu on the
wall, and with V_0=0 near S_R. For small real t, T_t=Id+t V_0 is a
diffeomorphism. Its pullback of the total field on T_t(D) has zero inner
trace and the same exterior forcing on S_R. The pulled-back coefficients
are

    A_t=det(DT_t)(DT_t)^(-1)(DT_t)^(-T),   n_t=det(DT_t).

They depend differentiably in t in the bounded form norm. The same
outgoing operator T occurs on S_R. Explicitly the pulled-back total
field solves a_t(u_t,z)=integral_(S_R)(partial_R p-Tp)conjugate(z);
this forcing is independent of t because V_0 vanishes near S_R. The inverse exists for small t by a
Neumann series about the fixed inverse, and differentiating that inverse
gives a derivative in H^1(X). The boundary estimates in Section 0.2 apply with bounds uniform for
small t: the pulled-back coefficients are uniformly positive and
bounded in each fixed smooth norm. In the equation for the difference
quotient, coefficient differences divided by t converge in every fixed
smooth norm. Starting with its H^1 convergence, the localized
Dirichlet estimates, successively at each derivative order, give
convergence in every fixed local smooth norm for the pulled-back
difference quotient. Outside the support of V_0 the equation has fixed
coefficients. In particular the bounded far-field map in Section 0.5
sends the differentiated outer trace to the uniform derivative of the
entire complex far field.
If dot u is the material derivative, the Eulerian derivative is

    v=dot u-V_0 dot grad U.

On compact fluid sets it satisfies Lv=0, by differentiating the fixed
physical equation. Outside the support of V_0 it is outgoing because
the incident p is fixed and the exact outer radiation condition was
differentiated. Its boundary trace is -h q: dot u has zero trace and
the tangential gradient of U on its zero wall is zero. Outgoing
uniqueness therefore identifies it with v_h in the statement. This
establishes the derivative for each needed real smooth direction; it
does not assume or construct a same-data deformation.

The hypothetical far-field equality has its usual precise consequence:
U_--U_+ is outgoing with zero complete far field on the connected G_+.
The spherical expansion and continuation just used make it zero there.
Since Gamma_+ is a positive distance inside G_-, its zero trace and
normal derivative are therefore those of the same smooth U on both
sides of Gamma_+. This proves the initial identification of r with
the actual outer-obstacle derivative, rather than an unrelated trace.

## 2. Green representation and the two adjoints

Define G(z,x)=Phi_k(z-x)+H(z,x), where Phi_k=exp(ik|z-x|)/(4pi|z-x|)
and H is the outgoing homogeneous correction with trace -Phi_k on the
complete inner boundary. The fixed inverse above proves its smoothness
up to a wall away from its pole. Applying Green's identity with two
small spheres about distinct poles and a large outer sphere gives
G(z,x)=G(x,z). At infinity the leading outgoing products cancel; the
remaining surface integral tends to zero. At each small sphere the
coefficient of the fundamental singularity fixes the sign.

For a smooth exterior Dirichlet solution v, the same identity between
G(x,.) and v gives

    v(x)=integral_(Gamma_-) v(y) partial_(nu_y)G(x,y) dS_y.

The normal of the fluid domain at its inner boundary is -nu_-, which
explains the positive sign with the material normal in this expression.
Taking v=-h q on that boundary proves (1). The two walls have a positive
gap, so P and every derivative needed here are smooth on their compact
product. All exchange of integrals and differentiation between those
walls is consequently justified, including distributional pairings.

The map h->v_h|Gamma_+ is injective on the full smooth real control
space: zero outer trace gives v_h=0 in G_+ by outgoing uniqueness,
then in G_- by continuation, hence hq=0 on Gamma_-. The nonzero set
of q is dense as proved in Section 3, so h=0. Its rank is infinite.
This does not imply infinite rank, or even nonzero rank, after taking
the phase projection that defines A.

For real h,f, substitution gives

    integral f A h
       =-integral_(Gamma_-) h(y)
          Im(q(y) integral_(Gamma_+) f(x) conjugate(r(x)) P(x,y) dS_x)dS_y.

Green symmetry identifies the inner integral with partial_(nu_-)W_f.
This is (2). A smooth kernel maps L2 boundedly into every fixed Sobolev
order; the compact surface embedding in Section 0.1 proves compactness
of A. More explicitly, Cauchy--Schwarz applied to each x derivative
of q(y)P(x,y) bounds the corresponding smooth target seminorm by
C times ||h||_L2. Thus S h=v_h|Gamma_+ extends to L2 controls and
||B(h,g)||_L2 <= ||S|| ||h||_L2+||r||_infinity ||g||_L2.
The target of B is complex L2 regarded as real. This bounded extension
uses the integral for v_h away from Gamma_-; it makes no H^1 trace
assertion at Gamma_- for an arbitrary L2 control h. Smooth controls
are dense in each source L2 space, so the original smooth ranges and
the extended ranges have identical L2 closures.

Likewise, for the real pairing of B(h,g) with lambda,

    Re integral B(h,g) conjugate(lambda)
      =-integral_(Gamma_-) h Re(q partial_(nu_-)Z_lambda)
          +integral_(Gamma_+) g Re(r conjugate(lambda)),

which proves (3). In particular the complex conjugation belongs on the
density in Z_lambda; replacing G by an unrecorded incoming inverse would
change this displayed convention.

An element is orthogonal to a Hilbert-space range exactly when its
adjoint is zero. Taking orthogonal complements a second time gives the
closure of that range. For the smooth spaces, a real continuous linear
functional on complex-valued smooth functions is uniquely represented
as Re<conjugate(lambda),w> with a complex distribution lambda. Applying
the same calculation gives the distributional transpose. The explicit locally convex separation proof in Section 0.4 gives
the smooth closure characterization. This says nothing about membership in a
nonclosed exact range.

On any patch r!=0, Re(r conjugate(lambda))=0 is equivalent locally to
lambda=i r f with f real, for functions or distributions. If this
representation holds globally with f in the stated scalar domain,
substitution gives Z_lambda=-i W_f and
-Re(-i q partial_nu W_f)=-Im(q partial_nu W_f). Thus B*(i r f)=(A*f,0).
This is not a reduction of the general B* kernel by local division:
f obtained from an L2 lambda may fail to be L2 near a zero of r, and
distributional pieces at such zeros remain in the full adjoint (3).
For example, a point distribution at r=0 automatically annihilates
multiplication by r in (3), but its first component still imposes the
point-control phase condition. In contrast A h at that point vanishes
for every h. The full operator has therefore kept a constraint that the
scalar projection alone loses.

## 3. Critical zeros and exact smooth matching

Neither q nor r vanishes identically on a nonempty open wall patch.
To justify the Cauchy statement used here and below, a Helmholtz field
with zero value and zero material-normal derivative on a smooth patch
extends by zero through that patch as a distributional homogeneous
solution. The interface terms in Green's identity vanish. The distributional regularity and harmonic-lift analyticity proved
and sourced in Section 0.2 make the extension analytic, and it is zero on an open side. Unique continuation therefore
makes the original field zero throughout its connected fluid domain.
Applied to U, this contradicts U=p+O(1/|x|) at infinity. At the outer
wall U is already an analytic fluid field on both sides, so the same
argument applies there. Thus the nonzero sets of q and r are open dense.

At a point r!=0, the equation A h=0 says conjugate(r)v_h is real. The
equation v_h+g r=0 then has exactly the real solution (4). If that
solution extends smoothly, the equality extends by continuity from the
dense nonzero set to every critical zero. Conversely any smooth global
matching pair necessarily gives that extension. This proves all parts
of the criterion, including uniqueness.

The complete first-order far-field interpretation is also exact. Let
v_g^+ be the actual outer-obstacle shape derivative, whose trace is
-g r on Gamma_+. If B(h,g)=0, then v_h and v_g^+ have the same trace
there, are both outgoing and homogeneous in G_+, and are equal by
exterior uniqueness. Their full far fields agree. Conversely equality
of these complete derivative far fields implies equality of the
fields on G_+ by Rellich and continuation, and hence B(h,g)=0 on the
whole outer wall. All paths used to define each separate derivative
are small ambient diffeomorphisms; there is no assertion that their
far fields agree at any nonzero parameter.

The distinction between vanishing and divisibility is not technical
wordplay: for smooth scalar functions of one coordinate, r(t)=t^2 and
v(t)=t satisfy Im(conjugate(r)v)=0 and v=0 wherever r=0, while -v/r=-1/t
does not extend smoothly. This is solely a test of the division
inference, not a proposed Helmholtz trace or physical counterpair.

Continuity of B between the smooth Frechet spaces makes ker B a closed
graph in the product. A projection of a closed graph need not be closed;
we do not infer that it is. The full real domain includes every h,
regardless of the zeros of q, and only the displayed matching criterion
restricts which h admits an outer velocity.

There is a useful precise special case at critical zeros. If r has real
rank two at a zero, (x,y)=(Re r,Im r) are smooth coordinates on the wall.
Write v_h=a+ib. The phase constraint is xb-ya=0. Setting x=0 shows
a(0,y)=0, including at y=0 by continuity. The integral form of the
one-variable Hadamard lemma gives a=x A with real smooth
A(x,y)=integral_0^1 partial_x a(tx,y)dt. The constraint then gives
b=y A first for x!=0 and then everywhere by continuity. Hence
v_h=(x+iy)A=r A, proving smooth real division. If every zero is
transverse these local quotients and the quotient on r!=0 agree on
overlaps and yield the global g=-A. This proves the explicitly
conditional refinement; it does not bypass any degenerate zero.

## 4. Complete-wall Green identities and common translations

Let V equal conjugate(U) on Omega and zero outside closure(D_+), as a
function on G_-. Since U has zero outer trace, this extension is H^1
locally and its only interior source in G_- is

    L V=-conjugate(r) delta_(Gamma_+).

Its complete inner Dirichlet trace is zero, and it is outgoing because
it vanishes near infinity. The Green potential W_1 has exactly the same
source and boundary trace, so uniqueness gives W_1=V. Its inner normal
derivative is conjugate(q). This proves A*1=0, including at all zeros.

Equation (3) with lambda=i r also gives B*(i r)=0. This is a nonzero
annihilator because r cannot vanish identically.

Independently, Green's identity between v_h and conjugate(U) on the
whole shell, with shell normals nu_+ and -nu_-, gives

    0=integral_(Gamma_+) v_h conjugate(r)
                    -integral_(Gamma_-) v_h conjugate(q).

Using the complete inner trace gives (5). Inserting v_h=-g r on the
complete outer wall gives (6). No sign was assigned to h or g and no
resonant eigenfield was projected away.

There is an optical-theorem calibration of this forced mode. Write F
for the common physical far field and F_v for that of any smooth outgoing
v with outer trace f_0. Green's identity on the complete outer exterior,
first with the plane conjugate(p) and then with the incoming field
conjugate(s_+), gives

    integral_(Gamma_+) f_0 conjugate(r)
        =F_v(d)-i k/(8pi^2) integral_(S^2) F_v conjugate(F).  (17)

To check the constant, the outgoing/incoming spherical Wronskian is
-2ik times the product of their leading coefficients, each normalized
by 4pi. The plane term is F_v(d), by the exterior Green representation
v=D f_0-S partial_nu v. For a shape derivative the left side is real,
so (17) is precisely the first variation of
Im F(d)=k||F||^2/(16pi^2). Thus the physical annihilator is an expected
source/flux constraint, not a newly obtained positivity contradiction.

For a common translation by t b, the physical total field is exactly

    U_t(x)=exp(ik t d dot b) U(x-tb).

Its incident part remains p. Differentiation yields
ik(d dot b)U-b dot grad U. Because U vanishes on each complete wall,
its gradient there is the corresponding normal derivative times the
normal. This proves the asserted traces on both walls, including zero
values at critical outer points. Its outgoing far field obtains the
factor exp(ik t(d-theta) dot b), from the radial asymptotic of x-tb.
Equation (7) follows by putting these velocities into (6) for every b.
These exact directions cannot be discarded by a putative injectivity
argument for B. They do not keep the common far field fixed.

For the axial rotations stated in part 3, R_t is orthogonal and fixes d.
The exact total field for the rotated obstacle is U_t(x)=U(R_t^{-1}x):
the Laplacian is rotation invariant, its complete boundary value is zero,
the incident part is exp(ik d dot R_t^{-1}x)=p(x), and its scattered
part is outgoing. Outgoing uniqueness identifies it with the physical
response. Differentiating at zero gives v=-(Kx) dot grad U and boundary
value -((Kx) dot nu_j)partial_nu_j U on each original wall. The two
traces therefore form a pair in ker B, including all critical points.
The large-radius expression has |R_t^{-1}x|=|x|, so its far field is
exactly F(R_t^{-1}theta). A compactly supported ambient extension equal
to Kx near both obstacles has the same normal velocities and derivative.
Rotations about an axis parallel to d through a point a have velocity
K(x-a), the sum of this axial velocity and the already retained constant
translation -Ka. No claim that this group orbit is the entire kernel,
or that its velocities are independent at a symmetric geometry, is made.

## 5. Boundary rank from the actual unit-plane source

First, q cannot have a constant complex phase on any nonempty open
patch where it is nonzero. If exp(-i beta)q is real there, then
Im(exp(-i beta)U) has zero value and zero normal derivative there.
The Cauchy argument in Section 3 makes that real Helmholtz field zero
on G_-. But along x=R d,

    Im(exp(-i beta)U(Rd))=sin(kR-beta)+O(1/R),

which is nonzero along arbitrarily large suitable R. This uses the
coefficient-one plane, not a freely adjustable incident field.

The same Cauchy and far-source argument applies to r on the outer
zero wall: it too has no constant complex phase on any nonempty
open patch where it is nonzero.

It follows that q(y)^2, y in any nonempty open Sigma, spans C over R.
Indeed, if a nonzero c made Im(c q^2)=0 throughout Sigma, choose a
connected smaller patch where q!=0. The phase q/|q| would belong to a
finite set of four values determined by c, and hence be constant on
that patch by continuity. This contradicts the preceding paragraph.
Thus two points have real-linearly-independent q^2 values. Smooth real
nonnegative bump functions of integral one in sufficiently small
neighborhoods of the two points have integrals against q^2 still
real-linearly independent. Fix such h_1,h_2, supported inside Sigma.

Only one Green asymptotic is required. For y in any fixed bounded part
of G_-, including smooth boundary derivatives,

    G(y,-R d)=exp(ikR)/(4pi R) [U(y)+O(1/R)].                 (15)

To derive it, expand the free pole Phi_k(y+Rd): its leading plane is
exp(ik d dot y). Its boundary correction, under the fixed bounded
outgoing inverse, has leading term s_-[p]. The boundary remainder is
O(1/R) in each fixed smooth norm after removal of exp(ikR)/(4pi R).
The inverse and boundary estimates preserve that bound. Green symmetry
then also gives (15) with the distant variable first. Differentiating
at y in Gamma_- supplies q(y) as the leading coefficient of P(-Rd,y).
Substitution into (1) proves (8), with no extra 4pi in FF4.

The two chosen controls have independent far-field coefficients at -d.
Therefore, as R tends to infinity,

    Im(v_(h_1)(-Rd) conjugate(v_(h_2)(-Rd)))
       =Im(F_(v_(h_1))(-d) conjugate(F_(v_(h_2))(-d)))
                                     /(16pi^2 R^2)+O(R^-3).

The leading constant is nonzero. Each v_h is analytic in G_-, and so
J is a nonzero real analytic function there. Its nonzero set is open
and dense, proving the rank-two assertion. This proof propagates in
the target fluid variable after fixing two real controls; it does not
assert rank two on every prescribed surface in that fluid.

There is also no rank-zero target point. Otherwise q(y)P(x,y)=0 for
all y in Sigma by testing against real smooth h. Since q!=0 on a
nonempty smaller patch, both the zero trace of G(x,.) and its normal
derivative vanish there. The Cauchy argument makes G(x,.) zero in
G_- minus {x}. This punctured domain is connected: paths avoiding one
point are obtained by a small-ball detour in three dimensions. Zero
throughout contradicts the nonzero fundamental singularity at x.
This proves rank at least one, even for controls in Sigma.

For the full control space, at a regular outer point translations
supply v_b(x)=-r(x)(b dot nu_+(x)), so its real span includes R r(x).
Consequently rank one there is exactly the phase-locking line stated.
At r=0, rank at least one still provides a control with v_h(x)!=0;
this prevents a matching g at that point, although the scalar A has
no pointwise information there. Neither diagnostic excludes the fixed
pair itself: it concerns a changed obstacle.

## 6. Radiation, unweighted cancellations, and the full shell sector

By Section 0.5, W_f is H^1 on bounded truncations, has one common
H^{1/2} trace across Gamma_+, is zero on Gamma_-, and solves
L W_f=-sigma delta_(Gamma_+) for sigma=f conjugate(r). Its normal
jump, exterior minus shell with nu_+, is -sigma in H^{-1/2}.
Apply the weak energy identity on G_- truncated by S_R, with W_f
as the test function and the surface source retained. The inner
trace is zero, so its imaginary part is

    Im integral_(S_R) conjugate(W_f) partial_R W_f
                    =-Im integral_(Gamma_+) sigma conjugate(w_f)
                    = Im integral_(Gamma_+) f r w_f.

The outgoing expansion makes the limit of the left side
k ||mathcal F_f||^2/(16pi^2). This proves (9). Smooth approximation of
L2 f proves the same formula there: the outgoing variational inverse
gives H^1 convergence on the truncation, the trace bound gives L2
convergence on Gamma_+, and the far-field expansion on a separated
sphere is a bounded map. Products on the right therefore converge.

Applying (15) with source x in Gamma_+ gives

    mathcal F_f(-d)=integral_(Gamma_+) f(x) conjugate(r(x)) U(x) dS_x=0.

This proves (10). It does not give any angular derivatives or other
columns. In particular a smooth angular function with one zero need
not vanish identically.

Within the shell, W_f is homogeneous and has zero inner trace. Green's
identity against U and, separately, conjugate(U), both zero on both
walls, gives

    integral_(Gamma_+) r w_f=0,
    integral_(Gamma_+) conjugate(r) w_f=0.                    (16)

All inner terms are zero because both factors there have zero value.
These are complete-wall identities, not local approximations. They
do not cancel the factor f in (9). Since W_1 is the compact shell
field, its outer trace and far field vanish and A*1=0. Thus replacing
f by f+c, with c real, leaves A*f, w_f and mathcal F_f unchanged;
(16) also verifies directly that the pairing in (9) is unchanged.

Now suppose f is in K_0. Zero far field and outgoing uniqueness give
W_f=0 on the whole connected G_+. Its trace on Gamma_+ is zero, while
its trace on Gamma_- already is zero. Hence e=W_f|Omega belongs to
E_C. Homogeneous smooth-boundary Dirichlet regularity makes e smooth
up to each complete wall, including at a resonant k. The normal jump
with zero exterior field says

    r_e=f conjugate(r).

The inner adjoint equation is Im(q q_e)=0. Thus e lies in E_U.
If e=0 then W_f=0 everywhere, and the jump gives f conjugate(r)=0;
this is exactly Z_r. Conversely every f in Z_r has W_f=0 and is
in K_0.

Conversely let e in E_U with the stated real L2 f. Extend e by zero
from the shell into G_+. It is H^1, has zero inner trace, and has
source -r_e delta_(Gamma_+)=-f conjugate(r) delta_(Gamma_+). The
unique outgoing solution is W_f. It is zero outside D_+, so its
far field is zero; its inner phase condition says A*f=0. This proves
the isomorphism (11), including surjectivity and the exact critical-zero
kernel Z_r. The density f is not divided by r at any zero.

The eigenspace E_R is finite dimensional. If it contained infinitely
many orthonormal L2 eigenfunctions, their H^1 norms would be bounded
because their Dirichlet energies are k^2; compactness H_0^1->L2 on
the bounded smooth shell would contradict orthonormality. Let m be
its dimension. The real subspace E_U of E_C has no nonzero vector
whose multiple by i is also in E_U. Indeed if r_e=f conjugate(r)
and i r_e=g conjugate(r) for real f,g, then r_e=0 on the open dense
set r!=0, hence everywhere by smoothness. The zero extension of e
through the outer wall now has zero Cauchy interface data and is a
homogeneous solution in G_-, zero near infinity, hence zero. Thus
E_U intersect i E_U={0}. It follows that 2 dim_R E_U<=2m, proving
the preliminary dimension bound. A smooth f in Z_r vanishes on the dense set
r!=0 and is therefore zero. For smooth f the remaining divisibility
condition is exactly smooth multiplication, with no replacement by
a measurable or formal quotient.

This classification has not assumed that every annihilator radiates
zero. The unproved implication is precisely that (2) would force the
right side of (9) to vanish. Neither (10) nor (16) supplies it.

The same argument gives an undivided statement for the FULL B* domain.
For arbitrary complex lambda in L2, Z_lambda has density
sigma=conjugate(lambda). The preceding energy calculation gives

    k||mathcal Z_lambda||^2/(16pi^2)=Im integral lambda z_lambda,

and (15) gives mathcal Z_lambda(-d)=0 because U=0 on Gamma_+.
Suppose B*lambda=0 and this radiation norm is zero. Exterior uniqueness
makes Z_lambda zero outside D_+, and e=Z_lambda|Omega lies in E_C.
The jump gives r_e=conjugate(lambda). The two adjoint equations become
Re(q q_e)=0 and Re(r r_e)=0. Conversely an e in E_B with these two
conditions, extended by zero outward, is Z_lambda for
lambda=conjugate(r_e) and belongs to the nonradiating kernel of B*.
The map is injective because a zero e gives zero whole Z_lambda and
then zero source density. It is surjective by this construction.

If both e and i e belong to E_B, the two real outer conditions imply
r r_e=0. Since r!=0 on an open dense set and r_e is smooth, r_e=0
on the entire outer wall. Its zero Cauchy extension again gives e=0.
Thus E_B has zero intersection with i E_B and real dimension at most m.
Every nonradiating L2 multiplier lambda is consequently smooth, being
conjugate(r_e). This conclusion did not divide lambda by r, so it also
keeps multipliers for which the putative f=lambda/(i r) is not L2.
General distributional multipliers in the smooth transpose are not
being assigned an unproved finite-energy interpretation.

The actual unit-plane source makes both dimension bounds strict.
We give the finite-dimensional argument without a multiplicity
restriction. Let V stand for E_U or E_B and suppose dim_R V=m.
Its zero intersection with iV implies that a real basis e_1,...,e_m
of V is a complex basis of the FULL E_C: separating real and imaginary
coefficients in a complex linear relation proves independence. Since
the shell equation and boundary conditions are real, there is a fixed
complex matrix C with

    conjugate(e_j)=sum_l C_(lj) e_l.

On an open patch r!=0, write r_(e_j)=a conjugate(r) f_j, where each
f_j is real smooth. Here a=1 for E_U and a=i for E_B. For E_U the
initial L2 quotient agrees on this patch with the smooth quotient of
the two normal derivatives, so this assertion loses no domain.
Let f be the column vector of the f_j. Taking outer normal derivatives
of the fixed conjugation matrix identity gives

    C^T f=(conjugate(a)/a)(r/conjugate(r)) f.                 (19)

This vector f is nonzero at every point of the patch. In E_U, the
field conjugate(U) belongs to V and has outer derivative conjugate(r),
so its real basis combination has f equal to the constant 1. In E_B,
-i conjugate(U) belongs to V and its coefficient is the constant -1
when a=i. Thus not all f_j can vanish where r!=0.

It follows from (19) that (conjugate(a)/a)(r/conjugate(r)) belongs to
the finite spectrum of the single fixed matrix C^T at every point of
the patch. Continuity makes it constant on any connected smaller
patch. Hence r has constant phase there: after choosing a continuous
local phase, a constant value of exp(2i phase) leaves only a discrete
choice for that phase. This contradicts the actual-plane argument
at the start of Section 5. Therefore dim_R E_U and dim_R E_B are
both at most m-1, as stated. If m=2, their respective nonzero physical
modes fill these spaces, proving the conditional one-dimensional
corollaries. This uses conjugation of the real COMPLETE shell
eigenspace, not any unproved conjugation closure of its incident image.

If one could prove the vanishing of this energy for every full B*
annihilator, the Hilbert range-closure theorem from Section 2 would
give codimension at most m-1 for closure range(B). The scalar A*
question is its restriction lambda=i r f. Neither implication is
proved by the unweighted identities or the single backward zero.

## 7. Collar reconstruction and its complete-wall limit

Let t be the material-normal distance into G_- and write the Laplacian
in Fermi coordinates as partial_t^2+b(y,t)partial_t+Delta_(Gamma_t).
Set b_0=b(y,0), b_1=partial_t b(y,0). For any smooth homogeneous
Dirichlet field Z with normal derivative s, the equation at t=0 and
its first t derivative give

    Z=t s-(b_0/2)t^2 s
       +(t^3/6)[(b_0^2-b_1-k^2)s-Delta_Gamma s]+O(t^4).

The identical formula holds for U with s replaced by q. There is no
term from partial_t Delta_(Gamma_t) applied to the zero trace: all
of its tangential derivatives are zero. Multiplying the two formulas,

    U Z=t^2 q s-b_0 t^3 q s
      +t^4[(7b_0^2/12-b_1/3-k^2/3)q s
                        -(q Delta s+s Delta q)/6]+O(t^5).

If Im(c q s)=0 on the patch, the t^2 and t^3 imaginary coefficients
vanish. Applying Delta_Gamma to that same real identity gives

    Im(c(q Delta s+s Delta q))
                  =-2 Im(c grad q dot grad s),

which proves (12). All expansions are finite Taylor formulas for
actual smooth fields, uniform on compact subpatches. No analytic wall
or convergent infinite jet series is used.

For A*f=0 and q!=0, s=partial_nu W_f satisfies q s real, so
mu=s/conjugate(q) is real smooth there. Then

    Im(grad q dot grad(mu conjugate(q)))
       =Im(conjugate(q) grad q) dot grad mu=j_q dot grad mu,

because mu grad q dot grad conjugate(q) is real. This proves (13).
If this real mu extends smoothly across the complete closed wall,
surface integration by parts proves (14). Multiplication by the
parallel-surface Jacobian does not change this leading imaginary
coefficient, since the lower imaginary coefficients already vanish.

The source does not supply div_Gamma j_q=0. In fact direct use of the
same expansion for U gives the normal phase current

    Im(conjugate(U)partial_t U)
           =-(t^3/3) div_Gamma j_q+O(t^4).

Its divergence cancels the leading tangential phase current
t^2 j_q in the ordinary conservation law div Im(conjugate(U)grad U)=0.
Thus that conservation law retains, rather than deletes, the weighted
divergence in (14). If division by q fails at a critical zero, even
the global rewrite (14) is unavailable; the undivided (12) remains valid.

A minimal exact local test makes the loss in the proposed C054 transfer
explicit. In flat coordinates (y_1,y_2,t), choose a,b>0 with a+b<k and
put kappa_0^2=k^2-a^2, kappa_1^2=k^2-(b-a)^2,
kappa_2^2=k^2-(a+b)^2. The local fields

    U_0=exp(i a y_1) sin(kappa_0 t)/kappa_0,
    Z_0=( exp(i(b-a)y_1) sin(kappa_1 t)/kappa_1
                 +exp(-i(b+a)y_1) sin(kappa_2 t)/kappa_2 )/2

solve Helmholtz and vanish on t=0. Their normal derivatives satisfy
q_0 s_0=cos(b y_1), which is real. Nevertheless

    Im(U_0 Z_0)=-(ab/3)t^4 sin(b y_1)+O(t^6),

which is nonzero on appropriate collar points. This is only a local
logical countertest to boundary-phase-locking implying collar-phase-
locking. These fields are not claimed to be the original outgoing
plane response, a complete closed-wall example, or a physical pair.
No global counterexample-construction direction is opened.

## 8. What transfers and what is still missing

For historical comparison only, the source-control mechanism of C054
concerns the product U(z)G(x,z) with z in an open fluid source set: a real analytic identity there continues to infinity and
the unit-plane outgoing phase contradicts a fixed real line. Boundary
control instead samples q(y)partial_(nu_y)G(x,y) with y constrained to
the wall. Equation (12) shows exactly why the leading normal trace
does not carry that fluid identity. The genuine conclusion proved in
Section 5 uses a different argument: the backwards outgoing expansion
produces q^2, whose phase is controlled by the original incident plane.

The full cross-wall map A imposes yet another question. Its physical
constant annihilator is present even before any rank calculation, and
its full matching domain contains the smooth divisibility and critical
zeros of Section 3. An open dense rank-two subset of the fluid does
not force a specified complete two-dimensional zero wall to meet that
subset; a proper analytic zero set can contain a hypersurface. We have
not proved that the exceptional set does, or does not, contain the
actual Gamma_+ in a hypothetical pair.

For a radiating adjoint candidate, the first unsolved complete physical
pairing is the weighted expression in (9). The available complete-wall
Green identities give (16), with no factor f, and the actual plane
gives the single radiation zero (10). The collar equation gives a
signed transport term, not a nonnegative quantity forcing (9) to zero.
These are precise failed transfers, not a proof that a different
source argument cannot control that pairing.

Even a proof that A has only the expected finite cokernel, or that
real controls break equality at every outer point, would still be
infinitesimal control information. It would not eliminate an isolated
equal-data original pair. No same-data path is supplied by finite
fibers, the shape derivative, or the common translations. General
N, X, CB and SC uniqueness remain open.

## intuition
A single fixed physical incident plane forces a constant adjoint mode and full patch backscatter rank, while the complete real adjoint retains smooth divisibility, all shell resonances, and a still-unresolved weighted radiation pairing. This is an intermediate boundary-control result, not a uniqueness theorem.

exec
/bin/bash -lc "rg -n -C 3 '\"(CB|SC|N|X)\"|CB uniqueness|SC uniqueness|N uniqueness|X uniqueness' ../fact_graph/glossary.json" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 2 in 0ms:
rg: ../fact_graph/glossary.json: IO error for operation on ../fact_graph/glossary.json: No such file or directory (os error 2)

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Current human-authorized STAGE04 — 20261011T164627Z

The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

exec
/bin/bash -lc "sed -n '1,325p' ../fact_graph/facts/ccec61f8b1a236b2.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: ccec61f8b1a236b2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["S. N. Chandler-Wilde", "I. G. Graham", "S. Langdon", "E. A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Precisely specialized in proof Section 0: exterior/Sommerfeld definitions (2.9), (2.12), pp.104–105; far-field, flux and Rellich Lemmas 2.5–2.8, pp.105–106; exterior Dirichlet existence/uniqueness Theorem 2.10, p.106; layer bounds Theorem 2.15, p.110; representation Theorem 2.21/(2.48), p.117; compact surface embeddings and combined-potential invertibility Theorem 2.27/Corollary 2.28, pp.126–127; bounded exterior normal map Theorem 2.31, p.129; Lipschitz-open-set conventions pp.273–275; trace/lift, duality, zero-trace kernel and weak Green formula Appendix A.4/(A.24), (A.27)–(A.29), pp.279–281. The p.280 printed H^2=W_2^1 typo is explicitly disclosed; the needed weak-normal map on H^1 with L2 Laplacian is directly proved. No separately uninspected McLean passage is claimed. FF4 conversion is computed in the proof.", "journal": "Acta Numerica 21, 89–305", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Precisely specialized in proof Section 0: harmonic analyticity Theorem 2.10 and connected continuation Corollary 2.11, pp.24–25; compact embeddings Theorem 3.45/proof pp.73–74 and Theorem 3.49(1) p.76, with smooth-domain extension discussion p.75; real symmetric uniformly elliptic divergence-form setup (4.34)–(4.37), pp.110–111, difference-quotient proof Theorem 4.27 pp.112–114, boundary flattening and zero-Dirichlet regularity Theorems 4.30–4.31 pp.114–116; Fourier/Parseval Theorem 5.71 p.171 and Fourier Sobolev definition including negative orders, Definition 5.74/discussion pp.172–173. Real and imaginary parts, localized zero traces, smooth pullback coefficients and the Helmholtz mass term are checked explicitly. Original online passages were opened; a full local PDF archive is not claimed.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Author revision 18 June 2014"}, {"key": "Kirsch1993", "authors": ["Andreas Kirsch"], "title": "The domain derivative and two applications in inverse scattering theory", "year": 1993, "doi": "10.1088/0266-5611/9/1/005", "cited_for": "Bounded connected C2 obstacle, fixed incident plane and k, real C2 vector perturbation: Theorem 2.1 and (2.4)–(2.5), p.83, with full proof pp.83–87, give the uniform far-field derivative as the outgoing field with trace -(a dot nu)partial_nu U. Exact spherical outgoing normal map (2.7) and compact zero-frequency comparison, p.84. The original setup p.82 and remarks p.88 were inspected; Lemma 2.2's finite-zero wording and complex dense-range assertions are not imported. Proof Section 1 additionally reconstructs the fixed-domain derivative and inverse.", "journal": "Inverse Problems 9, 81–96", "url": "https://people.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf"}]
---

## statement
# Real boundary controls at an original nested matching pair

This is an intermediate real boundary-control proposition. It does not
assert exclusion of a fixed matching pair or general CB uniqueness.

Fix k>0 and d in S^2 before choosing the obstacles, and set
p(x)=exp(ik d dot x), with coefficient one. Let D_- and D_+ be nonempty
bounded open subsets of R^3 with complete one-sided embedded C-infinity
boundaries Gamma_- and Gamma_+. Each material, its entire boundary, and
its own exterior G_±=R^3 minus closure(D_±) are connected. Assume
closure(D_-) is compactly contained in D_+; these are the original CB
obstacles. Let U_±=p+s_± solve (Delta+k^2)U_±=0 in G_± and U_±=0 on
Gamma_±, with s_± outgoing. Suppose their complete complex far fields
agree at every theta in S^2 in the convention
s(R theta)=exp(ikR) F(theta)/(4 pi R)+O(R^-2).
Let U=U_-[p]. Thus U=0 on both complete walls and U=U_+[p] outside D_+.
Put Omega=D_+ minus closure(D_-), L=Delta+k^2, and

    q=partial_(nu_-)U on Gamma_-,    r=partial_(nu_+)U on Gamma_+,

where both normals point from the respective material into its own fluid.
Let G(z,x) be the outgoing Dirichlet Green function for G_-, normalized
by L_z G(z,x)=-delta_x, and set

    P(x,y)=partial_(nu_y)G(x,y),  x in Gamma_+, y in Gamma_-.

For every h in C-infinity(Gamma_-;R), let v_h be the unique outgoing
solution with Lv_h=0 in G_- and complete trace v_h=-h q on Gamma_-.
Define the real linear maps

    A h=Im(conjugate(r) v_h|Gamma_+),
    B(h,g)=v_h|Gamma_+ + g r,  g in C-infinity(Gamma_+;R).

All integrals below use the induced surface area measure. C-infinity
spaces have their usual Frechet topology. A complex L2 space used as a
target of a real operator has the real inner product
Re integral a conjugate(b); a product of real L2 spaces has the sum
inner product. A real distribution on a compact wall is a continuous
real linear functional on its real smooth functions. Complex
distributions and their conjugates are defined by complexification.

## Proposition

1. **Exact adjoints and ranges.** The trace is

       v_h(x)=-integral_(Gamma_-) h(y) q(y) P(x,y) dS_y.       (1)

   Consequently A has a smooth real kernel and extends compactly from
   real L2(Gamma_-) to real L2(Gamma_+). The integral in (1), evaluated
   away from Gamma_-, extends the cross-wall trace to real L2 h.
   Multiplication g->g r is bounded on L2, so B extends boundedly as

       B:L2(Gamma_-;R) x L2(Gamma_+;R) -> L2(Gamma_+;C),

   with its target regarded as real. Compactness of B is not asserted.
   For real f in L2(Gamma_+), put

       W_f(z)=integral_(Gamma_+) G(z,x) f(x) conjugate(r(x)) dS_x.

   Its real L2 adjoint is

       A* f=-Im(q partial_(nu_-)W_f).                         (2)

   For complex lambda in L2(Gamma_+), put
   Z_lambda(z)=integral G(z,x) conjugate(lambda(x)) dS_x.
   Then the real Hilbert adjoint on the just specified product domain is

       B*lambda=(-Re(q partial_(nu_-)Z_lambda),
                         Re(r conjugate(lambda))).          (3)

   The L2 closures of the ranges are exactly the orthogonal complements
   of these kernels; the smooth ranges have the same L2 closures as
   the extended L2 ranges. For C-infinity range closure the same
   formulas hold with distributional transposes and all real/complex
   distributions on Gamma_+ as the dual variables. In this assertion
   W_f and Z_lambda near Gamma_- are distributional pairings with the
   smooth, separated Green kernel; Re and Im of distributions and
   multiplication by smooth q,r are taken distributionally. No trace
   on Gamma_+ or finite-energy potential is claimed for an arbitrary
   distributional multiplier. On the open set r!=0, the second
   equation in (3) locally means lambda=i r f with f real. If lambda=i r f
   holds globally with real f in the stated scalar domain, then
   B*(i r f)=(A*f,0). A local quotient need not extend in that domain;
   in particular a quotient of an L2 lambda need not be in L2 near a
   zero of r. No critical-zero distribution is deleted, and no local
   parametrization is substituted for the full adjoint (3). These
   closure statements do not assert exact solvability.

2. **The full smooth matching domain.** B(h,g)=0 is equivalent to equality
   of the complete first shape derivatives of the two far fields, with
   the original k,d and coefficient-one p fixed. It does not assert an
   equal-data path. Precisely, for real compactly supported smooth
   ambient vector fields V_- and V_+ whose normal components on the
   respective walls are h and g, let D_j(t)=(Id+t V_j)(D_j) for small
   real t. Each full complex FF4 far field is differentiable at t=0
   uniformly in observation direction, its derivative depends only on
   that normal component, and the stated equality concerns these two
   derivatives at zero. The set r!=0 is dense in Gamma_+.
   A given real smooth h admits a real smooth g with B(h,g)=0 if and only
   if A h=0 and the real function

       g=-Re(conjugate(r)v_h)/|r|^2 on {r!=0}                (4)

   has a smooth extension to the whole Gamma_+. That extension is unique
   and the equality B(h,g)=0 holds also at every zero of r. In particular
   v_h=0 is necessary at these zeros; it alone does not certify (4).
   The graph ker B in the product C-infinity spaces is closed. No
   closedness of its projection to h, or of the smooth module
   r C-infinity(Gamma_+;R), is asserted.

   Under the additional explicit hypothesis that every zero of r is
   transverse as a map Gamma_+->C=R^2, A h=0 is sufficient for smooth
   matching. In that case the matching domain is exactly ker A. No
   transversality of the actual r is assumed in the general assertion.

3. **A forced physical annihilator and the retained translations.** One has

       W_1=conjugate(U) in Omega,       W_1=0 outside closure(D_+),
       A*1=0,                          B*(i r)=0,
       integral_(Gamma_+) conjugate(r) v_h
                      =-integral_(Gamma_-) h |q|^2 in R.      (5)

   Thus range(A) is contained in the mean-zero real functions. Every
   pair in ker B obeys

       integral_(Gamma_+) g |r|^2=integral_(Gamma_-) h |q|^2.  (6)

   For each constant real b in R^3, the pair
   (h,g)=(b dot nu_-,b dot nu_+) belongs to ker B, including at zeros of r.
   Its field is v_h=ik(d dot b)U-b dot grad U. This is the derivative of
   common translations, whose common far field changes by the factor
   exp(ik t(d-theta) dot b). Equality, rather than the common datum, is
   preserved. In particular

       integral_(Gamma_+) nu_+ |r|^2
                      =integral_(Gamma_-) nu_- |q|^2.         (7)

   Axial rotations are retained as well. For every real skew-symmetric
   3 by 3 matrix K with Kd=0, put R_t=exp(tK). The normal velocities
   h=(Kx) dot nu_- and g=(Kx) dot nu_+ belong to ker B and have
   field v_h=-(Kx) dot grad U. The common far field of the rotated
   pair R_t D_-,R_t D_+ is F(R_t^{-1}theta). This preserves equality
   of the two data. These rotations and translations are not asserted
   to exhaust ker B, nor to give independent nonzero normal velocities
   when a geometry has a stabilizer.

4. **An actual source-sensitive rank statement.** For any nonempty open
   patch Sigma of the complete Gamma_-, the real map

       h in C_c-infinity(Sigma;R) -> F_(v_h)(-d)
                          =-integral_Sigma h q^2             (8)

   is onto C. Here F_(v_h) is the FF4 far field of the mathematical
   shape derivative v_h, not an added measurement. There are two fixed
   real smooth controls h_1,h_2 supported in Sigma such that

       J(x)=Im(v_(h_1)(x) conjugate(v_(h_2)(x)))

   is a nonzero real analytic function on G_-. Therefore point evaluation
   h->v_h(x) has real rank two on an open dense subset of G_-, and its
   exceptional set is contained in the proper real analytic zero set of J.
   At every point of G_- this evaluation has rank at least one.
   This does NOT show that Gamma_+ meets the rank-two subset. For the FULL
   control space C-infinity(Gamma_-;R), at a regular outer point r(x)!=0,
   rank one means precisely range={real multiples
   of r(x)}, since common translations supply a nonzero such value.
   At r(x)=0, A h(x)=0 for all h, although some real h has v_h(x)!=0.

   More precisely, the patch/backscatter, generic-fluid and
   rank-at-least-one statements also hold with D_- replaced by any
   nonempty bounded open D in R^3 with complete one-sided embedded
   C-infinity boundary Gamma and connected exterior
   G=R^3 minus closure(D). Fix the same arbitrary k>0,d in S^2 and
   coefficient-one p; let U=p+s be its complete sound-soft outgoing
   response, q=partial_nu U, and v_h the outgoing field with trace
   -h q, where nu points out of D. For every nonempty open
   Sigma subset Gamma, real controls in C_c-infinity(Sigma) satisfy
   (8) and the two ensuing fluid-rank conclusions on G. This assertion
   requires no nested pair, no matching far fields, and no connectedness
   of the material or of its boundary beyond the stated connected
   exterior. It asserts none of the cross-wall conclusions without
   their pair hypotheses.

5. **The exact radiation pairing left by the adjoint.** Put
   w_f=W_f|Gamma_+ and let mathcal F_f be the FF4 far field of W_f. For
   all real f in L2(Gamma_+),

       (k/(16 pi^2)) ||mathcal F_f||_(L2(S^2))^2
                    =Im integral_(Gamma_+) f r w_f,          (9)
       mathcal F_f(-d)=0.                                   (10)

   Also integral r w_f=integral conjugate(r) w_f=0, both over Gamma_+.
   Thus the weighted pairing in (9), unlike these unweighted pairings,
   is the first unresolved physical quantity for an adjoint annihilator.
   Adding a real constant to f changes neither A*f nor mathcal F_f,
   w_f, or the pairing in (9).

   W_f has zero inner trace and satisfies
   L W_f=-f conjugate(r) delta_(Gamma_+) in G_-; its outer normal jump
   (exterior derivative minus shell derivative) is -f conjugate(r).
   Formula (10) uses only the specified incident plane and its outgoing
   Green reciprocity. It is a single angular zero, not zero far field.

   Here is the full finite-dimensional part of this obstruction. Let
   E_R={e in H_0^1(Omega;R): Le=0}, m=dim_R E_R, and E_C its complexification.
   For e in E_C put q_e=partial_(nu_-)e and r_e=partial_(nu_+)e. Define

       K_0={f in ker A*: mathcal F_f=0},
       Z_r={f in L2(Gamma_+;R): f conjugate(r)=0 a.e.},
       E_U={e in E_C: r_e=f conjugate(r) for some real L2 f,
                                   Im(q q_e)=0 on Gamma_-}.

   Then f -> W_f|Omega induces a real linear isomorphism

       K_0/Z_r  -> E_U,               dim_R E_U <= m-1.       (11)

   The entire eigenspace E_C is retained. With smooth f, division at
   zeros of r must be smooth in the condition r_e=f conjugate(r), and
   Z_r contains no nonzero smooth function. The mode f=1 corresponds
   to e=conjugate(U)|Omega. Thus the nonradiating annihilators are
   explicitly classified, whereas possible radiating annihilators are
   measured by the nonnegative expression in (9).

   The corresponding FULL operator statement requires no division by r.
   For complex lambda in L2, write z_lambda=Z_lambda|Gamma_+ and
   mathcal Z_lambda for its FF4 far field. Then

       k||mathcal Z_lambda||^2/(16pi^2)
                    =Im integral_(Gamma_+) lambda z_lambda,
       mathcal Z_lambda(-d)=0.                               (18)

   Put

       E_B={e in E_C: Re(q q_e)=0 on Gamma_-,
                            Re(r r_e)=0 on Gamma_+}.

   The nonradiating part of ker B* is real-linearly isomorphic to E_B
   by lambda->Z_lambda|Omega, with inverse lambda=conjugate(r_e).
   In particular its real dimension is at most m-1, with no zero-density
   quotient and no restriction at the zeros of r. Its mode lambda=i r
   corresponds to e=-i conjugate(U). This is an L2 statement; the
   distributional range criterion in part 1 remains in full force.

   The strict deficit in both bounds uses the actual plane: r cannot
   have constant complex phase on an open nonzero outer-wall patch.
   In the explicitly conditional case m=2, the nonradiating kernel of
   B* is exactly R(i r), and K_0/Z_r is exactly the constant mode. No
   multiplicity-two hypothesis is imposed in the general proposition.

6. **The first possible collar defect.** Let Z be any smooth Helmholtz
   field in an exterior collar of Gamma_-, zero on that wall, and put
   s=partial_(nu_-)Z. In Fermi coordinates z=y+t nu_-(y), suppose
   Im(c q s)=0 on a wall patch for a fixed nonzero c in C. Then

       Im(c U(y+t nu_-) Z(y+t nu_-))
           =(t^4/3) Im(c grad_Gamma q dot grad_Gamma s)+O(t^5). (12)

   The coefficient is the first possible nonzero defect, not a claim
   that it never vanishes. In particular for Z=W_f and A*f=0, on each
   open patch q!=0 one can write s=mu conjugate(q) with mu real smooth,
   and the coefficient is

       (1/3) j_q dot grad_Gamma mu,
       j_q=Im(conjugate(q) grad_Gamma q).                     (13)

   If such a real smooth mu exists over the whole closed inner wall,
   its integrated coefficient is

       -(1/3) integral_(Gamma_-) mu div_Gamma j_q.            (14)

   No such global division by q is assumed in (2) or (11).

## Exact scope and the next question

The proposition retains the actual fixed plane, outgoing inverse, both
original complete walls, every shell mode, all critical zeros, and the
full real control domain. It gives a forced cokernel mode and genuine
rank two at backscatter and at generic fluid points. It does not prove
rank two on the complete outer wall or density of range(A) in mean-zero
functions. A hypothetical isolated matching pair remains compatible
with every asserted conclusion.

The precise next source-sensitive question for the FULL L2 adjoint is
whether B*lambda=0 forces the radiation pairing in (18) to vanish.
Its scalar restriction lambda=i r f is whether A*f=0 forces (9) to
vanish. A positive answer to the full question would give codimension
at most m-1 for the closure of range(B); the scalar answer gives the
finite-dimensional statement modulo Z_r in (11). Neither would be a
fixed-pair exclusion. The present proof establishes neither implication
nor an alternative fixed-pair consumer. No same-data path is inferred
from finite fibers or derivatives.

## proof
# Proof of the real boundary-control proposition

This proof accompanies the submitted real boundary-control statement.
Its standard analytic inputs, exact sources, and hypothesis checks are
given in Section 0, followed by the complete control argument.

The argument is on the original complete domains. It does not prescribe
new physical sources or differentiate an unprovided incident column.
In particular every occurrence of the physical total field U uses the
one fixed coefficient-one incident plane p.

## 0. Analytic inputs, sources, and limited proofs

This proof uses standard analysis. It is not claimed to be independent of
all external theorems. The carrying sources below were opened at the
stated passages, with their definitions, before this submission. The
mathematical statements actually used and their specialization are given
here. Project fact 2abf707933a28273 was read for overlap and for its source
register; none of its operator conclusions is a premise of this proof.
There are consequently no fact-graph predecessors. Historical C054 and
the Kress/IKS discussions are provenance/comparison only.


codex
The cited predecessor supplies the common field under the stated hypotheses. The cap distribution signs and the exact outer-trace cancellation check out. I’m now checking the spectral limit and the sharp Sobolev endpoint, where the proof makes its strongest regularity claims.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: "extension by zero" "normal derivatives" "Sobolev" "1/2" ...
web search: 
web search: https://arxiv.org/abs/1104.4345
web search: 
web search: 'Proposition 3.4.'
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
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

codex
The spectral and rim arguments check out: the grazing singularity is integrable, the nonzero compact slice rules out exponential weighted Fourier decay, and the first nonzero rim jet gives the claimed Sobolev threshold, including endpoint failure. I found no errors or gaps and am preparing the verification JSON.
exec
/bin/bash -lc "sed -n '/"'^## statement/,/''^## proof/p'"' ../fact_graph/facts/e1a550f65eb9c368.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
exec
/bin/bash -lc "sed -n '/"'^## statement/,/''^## proof/p'"' ../fact_graph/facts/184062570f94c998.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
## statement
# Actual critical imaginary source energy, signed current, and component phase necessity

Fix k>0 and d in S² before choosing the original strictly nested CB pair
D_- compactly contained in D_+. Each material, complete smooth embedded
one-sided boundary Gamma_±, and own exterior G_± is connected. Suppose
the outgoing sound-soft total fields for p(x)=exp(ik d.x), coefficient one,
have equal complete complex FF4 far fields. Let U=U_- and
Omega=D_+ minus closure(D_-). The accepted facts give LU=0,
L=Delta+k², on G_-, and U=0 on BOTH complete original walls.

The normals nu_± point out of their respective materials. Put
q=partial_nu- U, r=partial_nu+ U. Let G_out be the actual outgoing
inner-exterior Dirichlet Green function, L_x G_out(x,y)=-delta_y,
and P(x,y)=partial_nu_y G_out(x,y) for y in the complete Gamma_-.
For real h in L²(Gamma_-) set, away from that wall,

 v_h(x)=-integral_Gamma- h(y)q(y)P(x,y)dS_y,
 w_h=v_h|Gamma+, A h=Im(bar r w_h),
 Hcal=ker A, Hcal_0=closure_L²(Hcal intersect C-infinity_R).       (1.1)

For smooth h, v_h is the actual outgoing shape derivative with complete
inner trace -hq. We never identify Hcal_0 with Hcal. A general L² h
is used only in separated collars, where (1.1) is smooth and analytic.

Use an analytic chart x=x(s,t) of the ACTUAL outer wall. The inward
Fermi coordinates are

 X(s,t,n)=x(s,t)-n nu_+(x(s,t)), 0<=n<n_0.

Write the Euclidean metric as dn²+g_ab(s,t,n)dy^a dy^b, y=(s,t);
g^{ab} is its inverse and j=sqrt(det g_ab). Put
H_geom=partial_n log j. Subscript 0 on a geometric coefficient below
means its value at (s,0,0). The actual inward wall derivative is
a=partial_n U|n=0=-r. Assume on a neighborhood of a compact rectangle

 a(s,t)=e(s,t)t r_0(s,t),                                  (1.2)

where e is real analytic and nowhere zero and r_0 is complex valued,
real analytic and nowhere zero. This is a SIMPLE REGULAR DIVISOR
hypothesis on the actual field, not a description of every zero.
Let b_0=e r_0 and define, using the actual wall metric,

 gamma(s)=-(1/3) Im[(grad_Gamma b_0/b_0).grad_Gamma t]_(t=0)
         =-(1/3)(grad_Gamma arg r_0.grad_Gamma t)_(t=0).   (1.3)

The expression is independent of a local choice of argument. Work on
a fixed compact s interval I where |gamma|>=gamma_*>0. This is an
additional LOCAL assumption, not supplied by CB or by simple division.

Let psi(s,t,n) be a fixed real smooth cutoff with compact tangential
support in this rectangle, zero near n=n_0, and possibly nonzero at
the original wall. Extend it by zero off this outer collar. All patches
may be decreased once depending on the fixed field and geometry,
independently of h and of the regulator. Put psi_0(s)=psi(s,0,0).

For every h in Hcal, phase compatibility makes
w_h=r_0 c_h with c_h real analytic. Define the ACTUAL real moment

 c_0(s)=c_h(s,0)=-integral_Gamma- h(y)M_0(s,y)dS_y,
 M_0(s,y)=Re[q(y)P(x(s,0),y)/r_0(s,0)].                    (1.4)

The same full phase equation annihilates the imaginary kernel
N_0(s,y)=Im[qP/r_0](s,0,y); it does not annihilate M_0.

On the complete shell put S=|U|², J=Im(bar U grad U), and for tau>0,

 D_tau=S+tau²,
 F_tau=v_h bar U/D_tau=A_tau+iB_tau,
 R_tau=2tau²[grad bar U.grad(v_h/D_tau)-k²F_tau].          (1.5)

The localized imaginary energy, signed current, forcing pairing and
cutoff term are

 E_tau=integral psi² D_tau |grad B_tau|²,
 C_tau=2integral psi² B_tau J.grad A_tau,
 P_tau=integral psi² B_tau Im R_tau,
 L_tau=-2integral psi D_tau B_tau grad B_tau.grad psi.    (1.6)

Integrals in (1.6) use the actual volume and metric. Define

 G_0(s)=|e(s,0)r_0(s,0)|²,  C_0(s)=c_0(s)/e(s,0),
 K_*=(pi/2) integral_0^infinity u^7/(1+u^6)^(3/2)du
    =(pi/12) Beta(4/3,1/6),

 Q_psi(h)=K_* integral_I psi_0² j_0 g_0^{tt}
               G_0^(7/6) |gamma|^(-2/3) C_0² ds.        (1.7)

Here Beta(a,b) is defined by
integral_0^infinity z^(a-1)/(1+z)^(a+b)dz; no special-function theorem
is needed. The integral in K_* is finite and strictly positive.

The following proposition holds, with constants
depending on the fixed patch, cutoffs, field and geometry only.

* There is an exact analytic transverse factorization
  U=n b(s,t,n)(t-zeta(s,n)), with b nonzero,
  Re zeta=mu(s)n²+O(n³), Im zeta=-gamma(s)n²+O(n³), and

  mu=(Delta_Gamma t)/6+
                (grad_Gamma log|e r_0|.grad_Gamma t)/3 at t=0.       (1.8)

  All derivatives of the remainders used below are uniform on I.
  In particular U has no real zero for 0<n<n_0 in this patch.

* For B=Im(v_h/U), which is defined for n>0 in this patch, let

  E(n)=integral_I integral psi² j S
       [(partial_n B)²+g^{ss}(partial_s B)²
         +2g^{st}(partial_s B)(partial_t B)
         +g^{tt}(partial_t B)²]dt ds.

  Then, uniformly on the L² unit ball of Hcal,

  n² E(n) =
    integral_I [pi psi_0² j_0 g_0^{tt}|r_0(s,0)|²/(2|gamma|)]
                                                  c_0(s)²ds + O(n). (1.9)

* Uniformly on that same source ball, as tau decreases to zero,

  E_tau=tau^(-1/3) Q_psi(h)+O(tau^(-1/6))||h||²,
  C_tau=tau^(-1/3) Q_psi(h)+O(1+|log tau|)||h||²,
  L_tau=O(tau^(-1/6))||h||²,
  P_tau=O(tau^(-1/6))||h||².                              (1.10)

  These are SIGNED estimates for C_tau, L_tau and P_tau. In particular
  tau^(1/3)P_tau tends uniformly to zero; no assertion about the
  corresponding absolute forcing integral is inserted.

* If c_0 vanishes throughout a fixed neighborhood of the tangential
  support, E_tau<=C||h||² uniformly, and the local unregularized energy
  integral_0^{n_0}E(n)dn is finite. If Q_psi(h)>0, E_tau instead diverges
  with the positive coefficient in (1.10), and (1.9) gives infinite
  unregularized local energy. Every matched translation and axial
  rotation has c_0=0 on this SAME geometry and passes the boundedness
  test, with its actual normal trace retained.

* For smooth h in Hcal the exact full-shell identity is
  E_tau=L_tau+C_tau-P_tau, and E_tau=C_tau-P_tau for psi=1.
  The localized collar identity extends to all L² h in Hcal. The leading real
  source quadratic in (1.7) therefore occurs on BOTH sides. The
  calculation does not prove c_0=0 on Hcal_0, does not produce an
  actual nonzero c_0 there, and does not establish automatic lifting.

The first two bullets do not import a zero-free hypothesis into the
whole shell. The finite-tau identity covers all other wall regions,
interior zeros, multiple divisors, gamma=0 and singular strata.



## Complete source, boundary and global clauses

The FF4 convention used here is
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2), with the same complete
complex F on S². All source norms are real L²(Gamma_-) norms with surface
area; volume integrals use Euclidean volume in the indicated coordinates.
Every occurrence of O(||h||² times a regulator rate) is uniform on Hcal.
The slice O(n) in (1.9) is O(n)||h||². Regulators satisfy 0<tau<=1/2.
The full-shell formulas below require smooth h; the separated outer-collar
formulas and estimates apply to all h in Hcal in L².

The analytic factor in (1.8) also satisfies
b(s,t,0)=e(s,t)r_0(s,t) and b_n(s,t,0)=-(H_geom(s,t,0)/2)b(s,t,0).
Define x_c=Re zeta, eta=-Im zeta, T=t-x_c, and G_b=|b|². Thus
eta=gamma n²+O(n³), x_c=mu n²+O(n³), and |eta| is comparable to n².
For each h in Hcal there are real analytic C_h,H_h with

 v_h/b=C_h+i n H_h, C_h(s,t,0)=c_h(s,t)/e(s,t),
 z_h(s,t)=partial_n v_h(X(s,t,0))
          =-integral_Gamma- h(y)q(y)partial_n P(X(s,t,0),y)dS_y,
 H_h(s,t,0)=Im[z_h/(e r_0)],
 (C_h)_n(s,t,0)=Re[z_h/(e r_0)]+(H_geom/2)c_h/e.

For each nonnegative integer m their C^m norms on a fixed smaller collar
are at most C_m||h||. In particular the actual inward normal source z_h
is retained. With Q=T²+eta²+tau²/(G_b n²), for n>0 the exact quotients are

 D_tau=G_b n²Q,
 B_tau=(H_h T-C_h eta/n)/Q,
 A_tau=(C_h T/n+H_h eta)/Q.

Here are the full finite-tau kernels, on a separated fluid compact or the
outer collar. For spatial point X and source y in the complete Gamma_- put

 k_B(X,y)=Im[q(y)P(X,y)bar U(X)]/D_tau(X),
 k_A(X,y)=Re[q(y)P(X,y)bar U(X)]/D_tau(X),
 k_R(X,y)=2tau²q(y)[grad bar U(X).grad_X(P(X,y)/D_tau(X))
                         -k²P(X,y)bar U(X)/D_tau(X)].

Then B_tau=-integral h k_B, A_tau=-integral h k_A and R_tau=-integral h k_R.
In each following double-source integral y,z range over all Gamma_-:

 E_tau=integral h(y)h(z) integral psi²D_tau
                  grad k_B(X,y).grad k_B(X,z)dV_X dS_y dS_z,
 C_tau=2integral h(y)h(z) integral psi²k_B(X,y)
                  J.grad k_A(X,z)dV_X dS_y dS_z,
 P_tau=integral h(y)h(z) integral psi²k_B(X,y)
                  Im k_R(X,z)dV_X dS_y dS_z,
 L_tau=-2integral h(y)h(z) integral psi D_tau k_B(X,y)
                  grad k_B(X,z).grad psi dV_X dS_y dS_z.

All reciprocal-unit, metric and normal derivatives in these expressions
are included; Re and Im act on real variables before complexification.
These separated Fubini formulas do not claim differentiated diagonal
Green traces at the inner wall. The limiting quadratic (1.7) equals
integral h(y)h(z)K_crit(y,z)dS_y dS_z, where

 K_crit(y,z)=K_* integral_I psi_0² j_0 g_0^{tt}
  G_0^(7/6)|gamma|^(-2/3)e(s,0)^(-2)M_0(s,y)M_0(s,z)ds.

For smooth h in Hcal, with grad and div the Euclidean operators, the exact
equations on the complete closed shell at each positive tau are

 div J=0,
 div(D_tau grad F_tau)+2iJ.grad F_tau=R_tau,
 div(D_tau grad B_tau)+2J.grad A_tau=Im R_tau.

F_tau vanishes on both complete original walls. If nu_Omega is the shell
outward normal, its complete boundary fluxes are

 D_tau partial_nuOmega F_tau=h|q|² on Gamma_-,
 D_tau partial_nuOmega F_tau=w_h bar r on Gamma_+.

Their imaginary parts vanish, while their real integrals sum to zero by
the accepted Green identity. Multiplication by psi²B_tau gives exactly
E_tau=L_tau+C_tau-P_tau. The same definitions with psi=1 give the global
formula E_tau=C_tau-P_tau. All interior zeros and all unanalysed wall
strata occur in these positive-tau equations. No classification of them
is claimed by the additional simple-divisor, |gamma|>0 local hypotheses.

On any compact noncritical patch of either original wall, let n denote
inward distance and a its nonzero inward derivative of U. Write
U=n a-(H_geom/2)n²a+O(n³), v_h=w+n z+O(n²). Then
S=n²alpha and Im(v_h bar U)=n²beta with alpha>=c>0 and smooth real
alpha,beta. The unregularized B=Im(v_h/U)=beta/alpha extends smoothly,
and B_tau=(1-tau²/(n²alpha+tau²))B satisfies, on a fixed such collar,

 ||B_tau-B||²_L²<=C tau,
 integral D_tau|grad(B_tau-B)|²<=C tau,
 ||Im R_tau||_L¹<=C tau, |J.grad A_tau|<=C n.

These constants may depend on the fixed smooth h and patch. They are
not uniform as a tends to zero and do not remove any other stratum.

For each constant real vector b and each real skew-symmetric matrix K
with Kd=0, the actual matched controls from fact ccec61f8b1a236b2 are

 (h_b,g_b)=(b.nu_-,b.nu_+), v_b=ik(d.b)U-b.grad U,
 (h_K,g_K)=((KX).nu_-,(KX).nu_+), v_K=-(KX).grad U.

They have c_h=e t g and hence c_0=0 on this whole divisor chart. Their
bounded local imaginary energy assertion in (1.10) retains the actual
normal trace: at t=n=0, z_h/(e r_0)=-X_T.grad_Gamma t for X=b or KX,
where X_T is its tangential component at the wall. This is real and may
be nonzero for a suitable translation.

For smooth h in Hcal, the globally smooth vector field

 W_h=Im(bar U grad v_h-v_h grad bar U)

satisfies div W_h=0 and W_h=0 on both walls. Off {U=0} it equals
S grad Im(v_h/U)+2Re(v_h/U)J. Its curl is
2Im(grad bar U cross grad v_h); no zero-curl assumption is made.
For translations W_(h_b)=-(b.grad)J. These identities do not remove the
signed current from (1.10).

The inherited full transpose remains, for any complex outer distribution
lambda with Z_lambda(z)=<bar lambda(X),G_out(z,X)>,

 B_match^*lambda=(-Re(q partial_nu- Z_lambda), Re(r bar lambda)),
 B_match(h,g)=w_h+rg.

The point test <bar lambda_s,f>=f(x(s,0))/r_0(s,0) has outer component
zero and inner component -M_0(s,.). The phase equation instead
annihilates N_0. Both transpose conditions and the distinction between
Hcal_0 and Hcal are retained. The additional real source condition
M_0(s,.) perpendicular to Hcal_0 for the entire s interval is not proved.
Every other factor, multiplicity and singular stratum keeps the full
primitive-divisor endpoint of fact 9777c4cd61c4e2fd. The leading exact
identity here is Q_psi(h)=Q_psi(h), not a vanishing assertion.

Finally, independently of the extra LOCAL divisor assumptions, there
is the following necessary original-pair conclusion. For EVERY connected
component C of {X in Omega:U(X)!=0}, the closed phase one-form
alpha_ph=Im(dU/U) has a nonzero period: some closed piecewise smooth
curve ell in C satisfies integral_ell alpha_ph=2pi m for an integer
m!=0. In particular no such component admits one continuous real
argument of U. The proof uses a |U| cutoff with error bounded by
C integral_{epsilon<=|U|<=2epsilon}|grad U|² ->0; no smooth nodal
boundary, capacity, simple-connectedness or rank-two stratum is assumed.
A putative smooth global theta with J=S grad theta is also excluded by
the complete two-wall arctangent test with O(sigma³) wall error.
Constant phase on a nonempty component would propagate in the connected
actual exterior G_- and contradict U=exp(ikd.X)+O(|X|^-1) at infinity.

For ANY real h in L²(Gamma_-), without Ah=0, on every fixed closed
piecewise smooth loop ell contained in {U!=0}, the pointwise field
differential is

 beta_h=Im[(U dv_h-v_h dU)/U²]=d Im(v_h/U)
       =-integral_Gamma- h(y)d_X Im[q(y)P(X,y)/U(X)]dS_y,
 integral_ell beta_h=0.

Every kernel period in the last display is separately zero. Hence this
fixed-loop linearization imposes no additional real divisor moment.
No assertion that U+epsilon v_h stays double-Dirichlet, that nodal
components stay fixed, or that a matching derivative integrates to an
equal-data path is made. The result is a local source/current theorem
with a separate global necessary-condition and limitation audit; it
does not exclude an isolated original matching pair or prove general
N/X/CB/SC uniqueness.

## proof

 succeeded in 0ms:
## statement
# Actual interior nodal-flux classification

Fix k>0 and d in S^2 before choosing two nonempty bounded open sets
D_-,D_+ in R^3 with closure(D_-) compactly contained in D_+.
Their complete boundaries Gamma_± are smooth, embedded and one-sided;
each material, each complete boundary, and each own exterior
G_±=R^3 minus closure(D_±) is connected, with the materials path connected.
These are the original CB obstacles. Use only the incident plane
p(X)=exp(ik d.X), with coefficient one. Let U_±=p+s_± solve
(Delta+k^2)U_±=0 in G_±, vanish on the respective complete wall, and
have outgoing scattered fields. Assume equality of the full complex
far fields in the convention
s_±(R theta)=exp(ikR)F(theta)/(4pi R)+O(R^-2).
Let Omega=D_+ minus closure(D_-), U=U_-[p], L=Delta+k^2, and
q=partial_nu- U on the complete inner wall Gamma_-.
The normals nu_± point out of the respective materials.
Accepted facts ccec61f8b1a236b2 and 9777c4cd61c4e2fd give the actual
outgoing Green kernel G_out, L_X G_out(X,y)=-delta_y, and
P(X,y)=partial_nu_y G_out(X,y) for y in Gamma_-.
For every real h in L^2(Gamma_-) put, strictly away from that wall,

 v_h(X)=-integral_Gamma- h(y)q(y)P(X,y)dS_y.                 (1.1)

This is the accepted extension of the actual shape response; for smooth
h its complete inner trace is -hq. On each fixed compact interior set
and a neighborhood of it, Lv_h=0 and

 ||v_h||_C^j <= C_j ||h||_L2,  j=0,1,2,... .              (1.2)

Indeed the separated complete kernel and all its indicated derivatives
are smooth on that compact set times Gamma_-; differentiation of (1.1)
and Cauchy--Schwarz give (1.2). Neither these bounds nor the arguments
below are asserted uniformly when the compact set approaches Gamma_-.
The actual field U is real analytic on Omega (in fact on G_-), solves
LU=0, and is not identically zero on any nonempty open subset. The latter
follows from analytic continuation in connected G_- and
U(X)=exp(ik d.X)+O(|X|^-1) at infinity.

Let Z={X in Omega:U(X)=0}. Off Z write

 S=|U|^2, omega=U/|U|, J=Im(bar U grad U),
 W_h=Im(bar U grad v_h-v_h grad bar U),
 A_h=Re(v_h/U), B_h=Im(v_h/U), e=|J|^2/S.

Take an arbitrary real smooth 2pi-periodic function f. Expressions
f(theta), f'(theta), f''(theta) mean the well-defined functions of omega
obtained from any local argument theta. Define off Z

 V_(h,f)=f(theta)W_h+f'(theta)B_h J,
 ell_(h,f)=f''(theta)B_h e
              +f'(theta)(2A_h e+2J.grad B_h).             (1.3)

Values on Z may be set to zero. That convention does not affect volume
integrals or distributions, because Z has Lebesgue measure zero as
proved below.

Define R intrinsically as the set of points X of Z having a neighborhood
in which Z is an embedded real analytic hypersurface and grad U(X)!=0.
It is a relatively open subset of Z. No existence, connectedness, or
global orientability of R is asserted. On any of its oriented local
patches choose a unit normal n, let a=partial_n U, choose a local
argument theta_a of the nonzero complex function a, and put

 c_h=-Im(v_h bar a)
     =integral_Gamma- h(y)Im[q(y)P(X,y)bar a(X)]dS_y.       (1.4)

All surface integrals below use Euclidean area H^2.

The proposed actual-interior conclusion is the following.

**Interior distribution and cutoff limit.** The set E=Z minus R is
relatively closed in Omega, H^2(E)=0 locally, and H^2(Z cap K)<infinity
for every compact K contained in Omega. Moreover

 V_(h,f) belongs to L^infinity_loc(Omega),
 ell_(h,f) belongs to L^1_loc(Omega),
 div V_(h,f)=ell_(h,f) dX + mu_(h,f)                     (1.5)

as distributions on Omega, where the locally finite signed measure is

 dmu_(h,f)|R=[f(theta_a)-f(theta_a+pi)]c_h dH^2,
 mu_(h,f)(E)=0.                                          (1.6)

The displayed density is independent of the local orientation. The
measure is carried by R; its topological support can include points of
E that are limit points of R. In particular (1.6) asserts no mass on
any rank-deficient exceptional stratum, not that its closed support
must avoid every such point.

For each fixed compact K strictly inside Omega, there is an integrable
function G_K depending only on U, K and the chosen larger interior
neighborhood, such that, off Z in K,

 |V_(h,f)|<=C_(K,f)||h||,
 |ell_(h,f)|<=C_(K,f)||h|| G_K,
 ||mu_(h,f)||_(TV,K)<=C_(K,f)||h||.                       (1.7)

Here and throughout, ||h|| denotes its real L^2(Gamma_-) norm. No
phase-compatibility equation Ah=0 is used in (1.5)--(1.7).

Let chi be smooth on [0,infinity), zero on [0,1], one on [4,infinity),
with 0<=chi<=1; monotonicity is unnecessary. Set
chi_epsilon=chi(S/epsilon^2). Then the signed measures

 nu_(epsilon,h,f)=V_(h,f).grad chi_epsilon dX             (1.8)

have uniformly bounded total variation on every compact interior set
for ||h||<=1, and converge locally weakly as measures to mu_(h,f).
For each fixed smooth compactly supported psi, the convergence

 integral psi V_(h,f).grad chi_epsilon
       -> integral_R psi[f(theta_a)-f(theta_a+pi)]c_h dH^2 (1.9)

is uniform on the entire actual L^2 source unit ball. It holds along
the full epsilon limit, not merely a selected sequence of regular
levels. The same uniform weak convergence holds for each fixed
continuous compactly supported test.

**Individual components.** For any connected component C of Omega minus
Z, the same assertions hold with V and ell replaced by 1_C V and
1_C ell. At a local oriented sheet, let iota_C^+ and iota_C^- indicate
whether its respective positive and negative local sides belong to C.
Each indicator is locally constant along a sufficiently small connected
sheet patch. The corresponding measure is

 dmu_(C,h,f)|R=
    [iota_C^+ f(theta_a)-iota_C^- f(theta_a+pi)]c_h dH^2.   (1.10)

It charges no point of E. Thus

 div(1_C V)=1_C ell dX+mu_(C,h,f),
 integral_C psi V.grad chi_epsilon -> integral psi dmu_(C,h,f).
                                                               (1.11)

The bounds and convergence estimates below are independent of C. No
global finiteness of components, smooth component boundary or global
phase is assumed. If both local sides belong to the same C, both terms
in (1.10) remain; if only one belongs to C, its one-sided flux remains.


**Complete source kernels, retained rigid controls, and strict scope.**

For a fixed compactly supported smooth or continuous psi, the surviving
source functional is entirely explicit. Set

 K_(psi,f)(y)=integral_R psi(X)[f(theta_a(X))-f(theta_a(X)+pi)]
                         Im[q(y)P(X,y)bar a(X)]dH^2_X.    (8.3)

Only R in the support of psi contributes. It has finite area; the
integrand is bounded and orientation independent. Consequently Fubini
and Cauchy--Schwarz justify

 integral psi dmu_(h,f)=integral_Gamma- h(y)K_(psi,f)(y)dS_y,
 |integral psi dmu_(h,f)|<=C_(psi,f)||h||.                 (8.4)

The kernel is real and C^infinity in y on the complete Gamma_-: each
y derivative of qP is uniformly bounded on the separated compact
set times Gamma_-, and differentiation under the finite-area integral
is valid. No factor q is moved outside an imaginary part. For a
component replace the phase bracket in(8.3) by the bracket in(1.10).
It remains bounded and orientation independent; the same smooth-kernel
and source-ball statements follow. This also defines the functional
for every real L^2 source, not just smooth controls.

## 9. Parity, retained rigid controls, and exact non-conclusions

For the two-sided full-interior formula, a pi-periodic f makes(1.6)
zero for every actual source, before imposing any wall phase equation.
An antiperiodic f, f(theta+pi)=-f(theta), gives density2f(theta_a)c_h.
An arbitrary periodic f gives exactly its displayed difference; no
test class has been replaced. For a single component the pi-periodic
cancellation is available only when both adjacent sides belong to
that component. Its general formula remains(1.10).

The accepted actual rigid controls from ccec61f8b1a236b2 are

 v_b=ik(d.b)U-b.grad U, h_b=b.nu_-,
 v_K=-(KX).grad U, h_K=(KX).nu_-, K^T=-K, Kd=0.

At every regular interior sheet they have respectively
v_b=-(b.n)a and v_K=-((KX).n)a. Thus c_h=0 there; by the complete
classification above their entire interior singular measure vanishes.
This uses real physical displacements, not freely chosen traces.
It does not assert that these controls span a phase-compatible domain.

For comparison with the existing control problem, let
r=partial_nu+ U, A h=Im(bar r v_h|Gamma_+),
Hcal=ker A in real L^2, and
Hcal_0=closure_L2(Hcal cap C^infinity(Gamma_-;R)).
The present theorem is valid on all actual real L^2 sources and hence
on either of these spaces, but it proves neither that(8.3) annihilates
Hcal_0 nor that its value is nonzero for some admissible source.
It does not identify Hcal_0 with Hcal. The original outer primitive
divisor conditions of accepted9777c4cd61c4e2fd remain separate.

There is a precise simplification of the remaining INTERIOR condition.
For any one actual source h, the following are equivalent:

 (i) mu_(h,f)=0 on Omega for every smooth periodic f;
 (ii) mu_(h,cos)=mu_(h,sin)=0 on Omega;
 (iii) c_h(X)=-Im[v_h(X)bar(partial_n U(X))]=0 for every X in R.

The implication(i)->(ii) is immediate. For(ii)->(iii), the two
densities in(1.6) are2cos(theta_a)c_h and2sin(theta_a)c_h.
Their vanishing as measures forces c_h=0 almost everywhere on
each sheet patch, since cos^2(theta_a)+sin^2(theta_a)=1.
Continuity of the actual traces on that patch makes it zero at
every point: any nonzero value would persist on a patch of positive
surface area. Formula(1.6) proves(iii)->(i). No sign or positivity
argument is used. If R is empty, all three conditions are vacuous.

Accordingly, simultaneous vanishing of all these interior defects
for all h in Hcal_0 is equivalent to the still-unproved exact
source condition

 Im[q(.)P(X,.)bar(partial_n U(X))] belongs to Hcal_0^perp
                         for every X in R.               (9.1)

The normal orientation changes the kernel's sign and not the
condition. Each point kernel is a smooth real L^2 source function
by compact interior separation. By the definition of Hcal_0 and
continuity of these point functionals, testing every smooth h in
ker A is equivalent to testing Hcal_0. This does not replace Hcal_0
by the full L^2 kernel Hcal. Equation(9.1) is an INTERIOR phase
condition; it is not the original outer real-divisor M_j condition.
The distribution identity proves neither(9.1) nor its failure.

All statements are local on arbitrary compact subsets of the ACTUAL
shell interior. They are not uniform at the physical walls and do not
justify taking psi=1 on the whole shell or reversing the wall-distance
and zero-cutoff limits. Critical inner-wall strata, higher outer
multiplicities and other wall degeneracies retain their existing
unpaid estimates. The regular and conditional simple-outer-wall
calculations of round14 are not enlarged by this interior theorem.

MAIN29's parameter-dependent measure cusp is not a premise, and no
exchange between differentiation in a field parameter and an
unregularized phase measure is asserted. The result is the complete
interior distribution identity and its source-functional defect. It
does not preserve an equal-data deformation, force any real outer
divisor moment, or exclude an isolated original equal-data pair.
General N, X, CB and SC uniqueness remain OPEN.

## proof

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..8278f3ac11390a172c322845162acd777562cf32
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..8278f3ac11390a172c322845162acd777562cf32
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..8278f3ac11390a172c322845162acd777562cf32
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..8278f3ac11390a172c322845162acd777562cf32
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261011T185501Z_33110f51af90/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
86,813
{
  "verification_report": {
    "summary": "The proof was checked sequentially through Sections 1-8. All four conclusions follow under the stated matching-pair hypotheses. No critical errors, gaps, or hard-prohibition violations were found.\n\nSections 1-2: Fact ccec61f8b1a236b2 was read and its hypotheses and common-field conclusion match this application. Its statement contains no prohibited unproved residual narrowing. Strict nesting gives the positive height gap; the critical-value argument and material path connection justify the regular slice and its nonempty smooth planar domain. The source representation has the correct sign and preserves the coefficient-one plane. Source separation establishes analyticity, and the nonzero limit at infinity proves that the compact slice is nonzero. Its zero boundary trace justifies the H^1 extension.\n\nSections 3-4: Green's identity gives the stated surface source, bottom monopole and bottom dipole with their displayed signs, without an additional rim mass. It proves the cancellation and S=-hat u, including on complete cap components. The complex Fourier restriction is characteristic. The planar distribution identity, b=r|nu_y|, original-source formulas, constants C1 and C2, uniform upper bounds and finite recurrence alpha^2 F_j=F_(j+1)+B_j are correct.\n\nSections 5-6: The outgoing Fourier kernel has the stated normalization. The grazing singularity is locally integrable, and the positive source gap provides an integrable dominating tail for the limiting spectral density. The convolution retains the plane mass and propagating spectrum. Exponential weighted Fourier control would make the nonzero compact extension analytic, yielding the required contradiction and angular-mean limsup. Analyticity ensures finite rim order m; zero lower jets give the integer derivatives, translation estimates give every order below m+1/2, and the nonzero jump in an order-m derivative proves logarithmic divergence at the endpoint. The fractional Fourier identity also agrees, after normalization, with [Di Nezza, Palatucci and Valdinoci, Proposition 3.4, arXiv:1104.4345v3](https://arxiv.org/pdf/1104.4345v3). This is an additional literature check; the submitted proof derives the identity directly.\n\nSections 7-8: The Hermitian gradient bound, complete-rim integration by parts, uniform finite-order remainder estimate and Gaussian identity are valid. The conclusions remain upper estimates and regularity obstructions; they neither exclude a matching pair nor establish uniqueness. Historical fact references are comparisons, not premises. The submitted derivation has no external-paper dependency requiring an additional cited theorem. The retained connectedness assumptions are consistent with the predecessor and geometry; any stronger-than-needed assumptions create no missing step.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
