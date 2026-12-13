---
fact_id: d3f5f9ce49d040a2
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [ccec61f8b1a236b2]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual-source cap cancellation and the complete bottom/rim obstruction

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

## proof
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
