Run_id: 20261021T061334Z_982b7f567516. Statement: # Exact C157 statement

Author state: FULL_BOX_AUTHOR_CANDIDATE_PENDING_INDEPENDENT_REVIEW. Independent review: NONE. Updated 2026-10-21T06:09:11.079511+00:00.

Let K={x in R^3:sum_j(x_j^4+x_j^2)<1}, Sigma=partial K, and D=rho K. For B=K,D let U_B=exp(i*k*x1)+u_B^s be the unique outgoing sound-soft total field, with incidence coefficient exactly one and direction e1. Set r_*^2=(sqrt(5)-1)/2 and x0=r_*e2.

**Author candidate theorem.** For EVERY rho in[19/25,77/100] and EVERY k in[16,65/4],

    Re U_(rho K)(x0;k,e1) > 701/1000 >0.

Thus the actual full residual U_(rho K)|Sigma is nonzero and the complete complex far fields of K and rho K for that SAME plane wave are unequal. The observation family is exactly{x0}, frozen before certification. Every frequency, resonance and multiplicity in the closed box is retained.

Separately retained author subbox candidate: rho in[764999/1000000,765001/1000000], k in[1612499/100000,1612501/100000]; its strict advertised margin is 469/1000. Both widths are positive.

The overall CB/homothetic-family problem remains open. No independent acceptance or verified blueprint is asserted.
. Proof:
# Complete C157 author proof package

Author state: FULL_BOX_AUTHOR_CANDIDATE_PENDING_INDEPENDENT_REVIEW. Independent review: NONE. Updated 2026-10-21T06:09:11.079511+00:00.

Earlier live-status passages in the preserved carrying bodies describe their drafting state. The actual executed assembly, when present, is stated at the end. The prior C152 body is attributed prior work; the external paper is cited and applied, not republished as an original proof.


<!-- BEGIN COMPLETE CARRYING BODY: C152_PHYSICAL_FOUNDATION_CARRYING.md; sha256 bcfd71f4b03c0b8b403a054d76612721a9d8feb0e140a0ccc44d8b365ec6be31 -->

# Prior C152 carrying proof, reproduced with attribution

Source: data/c157.refs/c152_proof.md. This unchanged mathematical body is prior work, not a new C157 result.

# BEGIN COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md
Role: carrying_derivation

# Fixed-obstacle physical and analytic foundation

AUTHOR_RESEARCH. This reconstructs the real physical inputs used below;
it imports no C150/C151 complex field domain. The obstacle in this file
is any fixed bounded C-infinity obstacle B with connected exterior in R^3;
the application is B=K or a fixed positive dilate of K. k is positive
real unless a local complex neighborhood is explicitly mentioned.

## 1. Conventions, uniqueness, and all radiation modes

Let Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|), so
(Delta_x+k^2)Phi_k=-delta_y. The normal nu points out of B.
The total field is U_B=exp(ik delta.x)+u_B^s, with zero Dirichlet trace
and outgoing scattered field. The far-field normalization is

    u_B^s(r theta)=exp(ikr) A_B(theta;k,delta)/r+O(r^-2),
    partial_r u_B^s=ik exp(ikr) A_B/r+O(r^-2).

These expansions and their differentiated versions follow from the
outgoing Green representation on any enclosing sphere: expand its
smooth kernel for large r, uniformly with all angular derivatives.
No physical field is truncated in this argument.

For completeness the outgoing uniqueness input retains all spherical
harmonics. Outside an enclosing sphere every outgoing Helmholtz solution
has a complete expansion in h_l^(1)(kr)Y_lm(theta), obtained by projecting
the equation onto the orthonormal spherical harmonics and using the
radiation condition in each radial ODE. On spheres outside that initial
sphere the series and its derivatives converge in the required Sobolev
spaces. The nonzero outgoing leading coefficient of h_l^(1) shows that
zero complete far field forces every coefficient to be zero. Interior
analytic continuation on the connected exterior then makes the solution
zero everywhere. This is the version of Rellich's implication used here.

For zero exterior Dirichlet data Green's identity on a truncated exterior
has real volume terms. Its imaginary part, followed by the far-field
expansion, gives k||A||^2=0. The preceding all-mode argument proves
uniqueness at EVERY positive k, with no interior eigenvalue exclusion.

Interior analyticity/UCP can be seen without a boundary continuation
theorem: if (Delta+k^2)u=0, then exp(kt)u(x) is harmonic in (x,t).
Local harmonic derivative estimates give factorial bounds and hence real
analyticity. Zero Dirichlet and normal traces on a smooth surface allow
weak zero extension across that surface: integration by parts has neither
a value nor a derivative jump distribution. Interior elliptic regularity
and the same analyticity then give boundary Cauchy uniqueness.

## 2. Fixed-boundary combined-field construction

Write S_k phi=int_Gamma Phi_k phi and
D_k phi=int_Gamma partial_nu_y Phi_k phi. On Gamma the two traces are

    gamma_+ D=(1/2+K_k), gamma_- D=(-1/2+K_k),
    gamma_+ S=gamma_- S=S_k,
    partial_nu,+ S=(-1/2+K'_k),
    partial_nu,- S=(1/2+K'_k),
    partial_nu,+ D=partial_nu,- D.

Here + means the exterior side and all derivatives use the SAME nu.
The jump signs follow by comparison with the flat-plane Laplace kernel,
whose flux is -delta; the smooth Helmholtz remainder has no jump.
For a C-infinity compact surface the boundary S_k and K_k map H^s
continuously into H^(s+1), for each finite s. The specific reason is their
weak order-one singularity: in a smooth graph chart the single-layer
kernel has leading term a smooth coefficient times |t-t'|^-1 on a
two-dimensional tangent plane. The double-layer numerator
nu_y.(x-y)=O(|x-y|^2) gives the same order. Fourier transformation in
the tangent variables gives order -1 symbols; Taylor subtraction of
the smooth chart coefficients gives successively smoother remainders.
A finite partition of unity gives the stated Sobolev bound. In particular
they are compact on H^s by compact Sobolev embedding on Gamma.
These are local real layer-potential facts, not assumptions about a
continued complex density.

Fix any eta>0, independent of k, and seek

    u^s=(D_k-i eta S_k)phi,
    B(k)phi:=(1/2+K_k-i eta S_k)phi=-p|Gamma.             (F1)

B(k) is one half identity plus a compact operator on H^(1/2), hence
Fredholm of index zero. Its kernel is zero for every positive real k.
Indeed, if B(k)phi=0, compact-operator smoothing in this equation first
bootstraps phi to every Sobolev order, so the following traces are smooth.
The exterior potential v vanishes by section1. The jumps then give

    v_int=-phi, partial_nu v_int=-i eta phi=i eta v_int.

The imaginary part of the bounded-domain Green identity implies
eta int_Gamma |v_int|^2=0. Thus both Cauchy traces vanish, and UCP gives
v_int=0 and phi=0. This argument does not require invertibility of the
interior Dirichlet problem. Fredholm alternative proves invertibility
of B(k), and (F1) constructs the unique physical solution.
The same smoothing argument for smooth -p makes phi and the actual
normal derivative smooth. General H^(1/2) data give the usual local
H^1 solution and H^(-1/2) normal trace by the layer mapping bounds;
only smooth plane data are used in the subsequent derivations.

## 3. Analyticity in frequency of the COMPLETE far field

On the fixed compact Gamma, the power series for exp(ik|x-y|) and all
its k derivatives converge in the layer-operator norms just used, locally
uniformly in complex k. The leading singularity is independent of k,
and the compact source diameter bounds the remaining power-series
coefficients by C^n/n! with the corresponding finite derivative factors.
Consequently k->B(k) is operator-holomorphic. At any positive k0 its
inverse is locally holomorphic by the convergent Neumann series

    B(k)^-1 = [I+B(k0)^-1(B(k)-B(k0))]^-1 B(k0)^-1.

The boundary datum -exp(ik delta.y) is holomorphic in every H^s.
Formula (F1) therefore gives a locally holomorphic density in every
fixed Sobolev order. Its actual far field is

    A_B(theta;k,delta)
      =(1/(4pi)) int_Gamma
           [-ik theta.nu_y-i eta] exp(-ik theta.y) phi(k,y) dS_y. (F2)

This follows by expanding the same actual combined-field potential at
infinity. The map k->A_B(.;k,delta) is holomorphic into L^2(S^2), and
indeed into every fixed angular C^m space, near every positive real k0.
No assertion of one complex inverse neighborhood uniform in all k is
needed. The construction retains every observation angle and all modes.

## 4. Exact scale covariance with the original unit incident coefficient

Uniqueness applied after x=rho y gives

    U_{rho K}(x;k,delta)=U_K(x/rho;rho k,delta),
    A_{rho K}(theta;k,delta)=rho A_K(theta;rho k,delta).   (F3)

The incident plane on the right is exp(i rho k delta.(x/rho))=p(x).
The far-field factor rho comes from |x/rho|^-1 in dimension three.
This identity is valid at every positive k and each fixed rho>0.
An equality A_K(k)=rho A_K(rho k) at a single k is not an identity at
all k, nor can it be iterated with the same rho without additional data.

## Dependency boundary

Used foundational facts are the compact Sobolev embedding on a smooth
compact surface, the Fredholm alternative for identity plus compact,
Fourier characterization of local weakly singular kernels and standard
weak elliptic regularity. Their hypotheses and carrying layer arguments
are displayed here. No advanced external paper theorem or unread C151
ancestor is a premise. This file does not prove a high-frequency estimate.


# END COMPLETE BODY: results/c152/FIXED_PHYSICAL_FOUNDATION.md

<!-- END COMPLETE CARRYING BODY: C152_PHYSICAL_FOUNDATION_CARRYING.md -->

<!-- BEGIN COMPLETE CARRYING BODY: PHYSICAL_PREPARATION.md; sha256 a9546cb71bc67be1c2d996a05cfc9d03c867a3d65f2a3e62a2cf92301f87f8f4 -->

# Original physical problem and paid stability constants

Status: author derivation; independent review NONE. These lemmas prepare an
actual-trace certificate; coercivity alone is not a nonzero-response result.

## 1. Hypotheses and full physical equivalence

Let K={x in R^3:sum_j(x_j^4+x_j^2)<1}, D=rho K, 0<rho<1, k>0,
d in S^2, and p(x)=exp(ik d.x) with coefficient exactly one. For B=K,D,
U_B=p+u_B^s is the actual exterior sound-soft solution, with u_B^s outgoing.
The outgoing kernel is Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), satisfying
(Delta+k^2)Phi=-delta. All obstacle normals point into the exterior.

The polynomial defining K has positive definite Hessian
diag(12x_j^2+2), and nonzero gradient on its level set 1. Thus K is smooth,
strictly convex, radially parametrized and has connected exterior.
The exact real physical existence, uniqueness and full-mode Rellich
arguments are carried in C152 FIXED_PHYSICAL_FOUNDATION, read in full.
In particular no positive frequency or interior resonance is removed.

Define R_(rho,k,d)=U_D|Sigma, Sigma=partial K. Equality of the complete
complex far fields implies U_D=U_K outside K by full-mode Rellich and
unique continuation. Continuity across Sigma gives R=0. Conversely, if
R=0, U_D restricted to the K exterior satisfies the same Dirichlet problem,
same original plane wave and outgoing condition as U_K. Uniqueness gives
U_D=U_K there and equality of their full far fields. Hence

    R=0 if and only if F_D=F_K.                          (1.1)

This trace is computed from the same PDE experiment. It is not extra
observational data, a second incidence, or a modified incident field.

## 2. Actual density and scaling, with every factor retained

Write kappa=rho k and gamma_(kappa,d)=partial_nu U_K(.;kappa,d)|Sigma.
Uniqueness after x=rho y gives

    U_D(x;k,d)=U_K(x/rho;kappa,d).

For clarity the full source representation follows by extending U_K by
zero into K. Its Helmholtz distributional source is gamma delta_Sigma.
Consequently U_K^0-p+S gamma is an entire homogeneous outgoing solution,
and is zero. Equivalently, both terms of exterior Green applied to the
scattered field give -D p-S gamma+S partial_nu p; the incident entire
field satisfies D p-S partial_nu p=0 in the exterior. Therefore

    U_D(x;k,d)=exp(ik d.x)
       -integral_Sigma Phi_kappa(x/rho-y) gamma_(kappa,d)(y)dS_y. (2.1)

At rho y the physical density is rho^-1 gamma, the area element gains
rho^2, and Phi_k(x-rho y)=rho^-1 Phi_kappa(x/rho-y). The factors cancel.
There is no extra rho in (2.1). The separate far-field scaling does have
its familiar factor rho, due to the 1/|x/rho| asymptotic, and must not be
confused with this layer formula.

## 3. Exact quartic geometry

If t=|x|^2, then t^2/3<=sum x_j^4<=t^2. Hence

    B_(r_*) contained in K contained in B_R,
    r_*^2=(sqrt(5)-1)/2, R^2=(sqrt(21)-3)/2.

Equality in the inner radius is attained at coordinate axes and in the
outer radius at the eight diagonal directions. Convexity makes every
supporting plane at distance at least r_* from the origin. At axis
endpoints its distance is exactly r_*, so

    min_(y in Sigma) y.nu(y)=r_*.

For x,y in Sigma, supporting-plane separation at x gives

    |x/rho-y| >= (rho^-1-1) x.nu(x)
              >= delta_rho=(rho^-1-1)r_*>0.             (3.1)

The radial parametrization on S^2 is
R(theta)^2=2/[1+sqrt(1+4 sum theta_j^4)], positive and smooth. It
therefore satisfies the positive radial Lipschitz hypothesis below.

## 4. External theorem, definitions, assumptions and carrying argument

Source: E. A. Spence, S. N. Chandler-Wilde, I. G. Graham, V. P.
Smyshlyaev, A New Frequency-uniform Coercive Boundary Integral Equation
for Acoustic Scattering, CPAM 64 (2011), 1384–1415,
paper_id=DOI:10.1002/cpa.20378; arXiv_id=NONE identified.
Author version: https://people.bath.ac.uk/eas25/scom.pdf.
The downloaded 23-page version and extraction are bound by
`data/c157.refs/external/SOURCE_IDENTITY.json`; all of its extracted text
was read, including the complete proofs used here.

Theorem_id=Theorem1.1/4.4, Assumption4.3, equations(1.15)–(1.18).
The complete used statement is: if the boundary of a bounded obstacle in
R^d, d=2 or3, has the radial parametrization f(theta)theta with f positive
and Lipschitz on S^(d-1), use the obstacle outward normal n, the outgoing
Helmholtz kernel, and eta(x)=k|x|+i(d-1)/2. Define S as its boundary
single-layer operator, D' by the TARGET normal derivative, and grad_Gamma S
as the principal-value tangential derivative. The bounded operator

    A=(x.n)(1/2 I+D')+x.grad_Gamma S-i eta S

on physical L2(Gamma,dS) satisfies, for every phi in that whole space,

    Re <A phi,phi> >= (1/2 essinf_Gamma x.n) ||phi||_2^2 >0

with the last inequality understood for nonzero phi. The exact physical
normal derivative solves A partial_n u=x.grad u^I-i eta u^I.
Here and throughout our inner product is linear in its first slot.

The carrying proof in the paper applies the Morawetz–Ludwig identity to
S phi on the interior and exterior. Its normal traces are
(+1/2+D')phi and (-1/2+D')phi; its value and tangential gradient agree
across the surface. The difference of the boundary quadratic forms is
twice the real quadratic form of x.n D'+x.grad_Gamma S+(1-ik|x|)S
in dimension3. Their sum equals a nonnegative volume integral. The outer
flux tends to zero. For Lipschitz boundaries, radial dilations and the
nontangential maximal L2 bounds justify the limiting traces; in our smooth
case one may instead approximate smooth densities and use boundedness.
Adding (x.n)I/2 gives the coercivity constant. Section4.3 transfers the
tangential derivative to test functions for WEAK Galerkin assembly; that
does not give a strong continuous residual bound.

Instantiating the theorem on the exact K at kappa gives

    A_kappa=(y.nu)(1/2 I+D'_kappa)+y.grad_Sigma S_kappa
             -i(kappa|y|+i)S_kappa,
    Re <A_kappa v,v> >=(r_*/2)||v||_2^2,
    ||A_kappa^-1|| <=2/r_*.

For completeness, coercivity implies ||Av||>=r_*||v||/2 and closed
range. The adjoint has the same real quadratic form inequality, hence
zero kernel, so the range is dense and therefore all L2. This proves
the claimed inverse bound. There is no finite matrix or hidden spectral
cutoff in this argument.

The actual right side, including the imaginary part of eta, is

    f_(kappa,d)(y)=[1+i kappa(y.d-|y|)] exp(i kappa d.y). (4.1)

These constants do not pay a positive output margin. In particular the
order-zero principal-value tangential layer has not been replaced by a
weak 1/distance kernel. The finite-source variant below avoids evaluating
that operator by controlling an exact PDE approximation instead.

## 5. Continuous observation and primal-dual identity

For an L2 wall test w, let H=<R,w>, T gamma be the integral in (2.1),
v=T*w, and A*lambda=v. For completely specified approximations gamma_h,
lambda_h in physical L2, set r=f-A gamma_h, s=v-A*lambda_h. Then

    H_h=<p,w>-<gamma_h,v>-<r,lambda_h>,
    H-H_h=-<A^-1 r,s>,
    |H-H_h| <=(2/r_*) ||r||_2 ||s||_2.                  (5.1)

Indeed gamma-gamma_h=A^-1r and the adjoint identity moves A onto the
first argument. The correction sign is negative for this convention.

For a point x0 in Sigma, the density-space observation is
gamma -> integral Phi_kappa(x0/rho-y)gamma(y)dS_y.
Its representing vector is conjugate(Phi_kappa(x0/rho-.)), whose L2 norm
is at most sqrt(area)/(4pi delta_rho) by (3.1). Thus the point version of
(5.1) is legitimate on the SOURCE space; no delta distribution is being
called an L2 wall test. The actual field is smooth at x0. A near-field
lower bound here is not an identically sized far-field norm lower bound.

## 6. Exact outgoing-field stability replacing PV quadrature

Let u_h be the exact finite-source field defined in
SURFACE_CERTIFICATE_PROOF.md, and let g=u_h|Sigma. Set

    w=u_h-U_K(.;kappa,e1), q=partial_nu w,
    G=||g||_2, T=||grad_Sigma g||_2, X=||q||_2.

All sources lie inside K. Hence w is an outgoing homogeneous Helmholtz
solution in the entire K exterior, with smooth boundary datum g. The
smooth-boundary exterior existence argument and regularity from the
fully read C152 foundation give smooth traces. In particular Lemma2.5
of the same Spence paper applies on the truncated smooth exterior; no
unknown source-space lifting constant is required.

The precise external differential identity used, theorem_id=Lemma2.5,
with its carrying derivation Lemma2.2 and radiation Lemma2.4, is as
follows. For a smooth Helmholtz solution w on a bounded domain V in R3,
put Mw=w_r-i kappa w+w/r. Then

    integral_V [|w_r-i kappa w|^2+|grad w|^2-|w_r|^2]
      =integral_partialV [2 Re(conjugate(rMw) partial_n w)
                           +(kappa^2|w|^2-|grad w|^2)x.n].

This follows by adding the Rellich multiplier x.grad w, the multiplier
-i kappa r w, and w to the Helmholtz Green identity; direct product
differentiation gives the nonnegative displayed volume integrand. For
an outgoing solution outside a ball, w=e^(i kappa r)(F(theta)/r+O(r^-2))
with differentiated angular/radial expansions, and its outer-sphere
quadratic flux tends to zero. These are exactly the assumptions used.

On Sigma the exterior-domain normal is -nu. With h=y.nu and t=grad_Sigma g,
the boundary expression using nu is

    Q=h|q|^2+2 Re[(y_T.t+(1-i kappa|y|)g) conjugate(q)]
        +h(kappa^2|g|^2-|t|^2).

The nonnegative exterior volume integral and zero outer flux give
integral_Sigma Q<=0. Dropping the nonnegative kappa^2 term and applying
Cauchy-Schwarz therefore yields

    r_* X^2 <=2 B X+R T^2,
    B=R T+sqrt(1+(kappa R)^2)G,
    X <=[B+sqrt(B^2+r_*R T^2)]/r_*.                    (6.1)

Both terms of exterior Green are retained:

    w(z)=D_kappa g(z)-S_kappa q(z).

At distance at least delta from Sigma, direct kernel differentiation gives

    |w(z)| <=sqrt(area)/(4pi)
       [(kappa/delta+1/delta^2)G+X/delta].              (6.2)

These formulas are uniform in every angular mode and every resonance.
Only the finite APPROXIMATION is truncated; (6.1)–(6.2) control its
entire physical error through the continuous boundary H1 norm.

For the whole original B0, kappa<13, rho<=77/100 and delta_rho>.234.
The exact geometric inequalities above imply the convenient weaker
but fully explicit estimates

    X <=(17/5)T+31G,
    |w(x0/rho)| <60G+5T.                               (6.3)

To check them, use sqrt(1+(13*.89)^2)<12,
X<=2B/.785+sqrt(.89/.785)T, sqrt(area)<17/5 and pi>3.
All comparisons reduce to rational inequalities after squaring a
positive side. No unnamed constant remains.

## 7. Closed subbox variation for the same frozen coefficients

The following bounds allow an honest positive-width subbox after the
centre boundary certificate is complete. They are valid throughout B0.
For real y in Sigma,

    |partial_kappa u_h(y)| <=R+sum|c_j|/(4pi)<138.

Differentiating the kernel gradient gives the exact cancellation

    partial_kappa grad_y Phi_kappa(y-z)
       =-kappa exp(i kappa r) grad_y r/(4pi).

Thus |partial_kappa grad_y u_h|<=1+13R+1640*13/12<1790.
The physical tangent projection is independent of kappa. Consequently

    G(kappa)<=G(kappa0)+470|kappa-kappa0|,
    T(kappa)<=T(kappa0)+6100|kappa-kappa0|.              (7.1)

At the frozen observation x0=r_*e2, the incident term is identically 1.
The approximant's kappa derivative has modulus less than137. Sources
belong to alpha K, so for rho in [.76,.77] their separation from x0/rho
is greater than .4 by its e2 coordinate. The spatial gradient bound and
|d(x0/rho)/d rho|<=.787/.76^2 give

    |partial_rho u_h(x0/rho;kappa)| <7500              (7.2)

when kappa is held fixed. Both source locations and coefficients remain
fixed in these derivatives. For a rho-k subbox of halfwidths dr,dk around
rho0=153/200,k0=129/8,

    |kappa-kappa0| <=k0 dr+rho0 dk+dr dk.               (7.3)

The rigorous point enclosure in FINITE_POINT_CERTIFICATE_002.json gives
Re u_h(x0/rho0;kappa0)>9/10. Its all-Fraction generating code, including
Machin pi, integer square-root brackets, Taylor remainder and outward
summation, has been read from data/c157.coordinator. Combining (7.1)–(7.3),
(6.3), and the paid centre G,T will give a strict actual-response margin
when their explicit rational difference is positive. No positive margin
is assumed in this lemma.

## 8. Scope

These are physical and numerical stability lemmas. The final subbox,
margin, source code binding and proof status will be frozen separately
after the complete surface computation. The full A157 box is not proved
by the displayed inequalities alone. No independent verifier, Horizon
or Lean has run in this author workspace.

<!-- END COMPLETE CARRYING BODY: PHYSICAL_PREPARATION.md -->

<!-- BEGIN COMPLETE CARRYING BODY: SURFACE_CERTIFICATE_PROOF.md; sha256 a257fe9005a1d97572d7b4d6e87b1e20b8d9b1a43c337f4d3f954512503b57c3 -->

# Whole-surface certificate for the frozen finite-source field

Status: author derivation; computation in progress; independent review NONE.
This document gives the error proof used by `certify_surface_002.py`.
It does not infer a continuous norm from a sampled maximum.

## 1. Exact finite input and the function being bounded

Let Sigma be the boundary of K={sum_j(x_j^4+x_j^2)<1}. Every source z_j and
complex coefficient c_j is the exact binary rational encoded by float.hex in
`FINITE_FIELD_EXACT_INPUT_001.json`. Define, for real kappa>0,

    u_h(y;kappa)=exp(i kappa y_1)
                +sum_(j=1)^2500 c_j exp(i kappa |y-z_j|)/(4 pi |y-z_j|).

The centre frequency is the exact rational kappa0=19737/1600. Floating
least-squares generation of these coefficients has no role in their proof:
they now define a particular exact finite function. Its PDE and radiation
condition are exact away from the sources. The exact rational checks prove

    z_j in alpha K, alpha=750001/1000000,
    sum |c_j| < 1640, sum(|Re c_j|+|Im c_j|)<2320.

For the first bound, evaluate the quartic at z_j/alpha using Fraction. For
the second, bound each square root of (Re c_j)^2+(Im c_j)^2 by the upper
endpoint of an integer-square-root dyadic bracket. All source positions
and coefficients, including tiny ones, are retained.

Write a_*=r_* and R=Rmax, with a_*^2=(sqrt(5)-1)/2 and
R^2=(sqrt(21)-3)/2. Elementary squared comparisons give

    .785<a_*<.787, .89>R, and R^2>.79.

Convexity and B_(a_*) contained in K imply
alpha K+(1-alpha)B_(a_*) contained in K. Hence every source has distance
at least (1-alpha)a_*>.196 from Sigma. This is a uniform, continuous
separation, proved before numerical evaluation.

## 2. Six exact faces, normals and physical measure

On the face where a selected coordinate has greatest absolute value and
sign epsilon, use a permutation of

    y(u,v)=s(u,v)(epsilon,u,v),  -1<=u,v<=1,
    a=1+u^4+v^4, b=1+u^2+v^2,
    s^2=2/(b+sqrt(b^2+4a)).

These are exact parametrizations of the original quartic. Six faces cover
Sigma; overlaps are seams of surface measure zero. The maps and their
derivatives extend smoothly across their closed parameter squares. The
physical normal is (4y_j^3+2y_j)_j normalized to unit length. If J is the
3-by-2 matrix (y_u,y_v), the surface element is sqrt(det(J^T J)) du dv
and the physical tangential gradient is J(J^T J)^(-1)(g_u,g_v)^T.
No unweighted spherical density or polygonal replacement is used.

For a real tangent vector h=(h1,h2), projection perpendicular to
(epsilon,u,v) gives

    |J h| >= s |h|/sqrt(b).

Since a<=3,b<=3, s^2>=2/(3+sqrt(21))=R^2/3. Thus the smallest singular
value of J is at least R/3, and

    |grad_Sigma g| <= (3/R) sqrt(|g_u|^2+|g_v|^2)
                   < (17/5) sqrt(|g_u|^2+|g_v|^2).          (2.1)

The physical area is bounded without a surface-area monotonicity theorem.
By the divergence theorem and y.nu>=a_*,

    a_* area(Sigma) <= integral_Sigma y.nu dS
                   =3 volume(K)<=4 pi R^3.

Using pi<22/7, a_*>.785 and R<.89 gives sqrt(area(Sigma))<17/5.
Consequently uniform bounds C0,Cu,Cv on a face's value and parameter
derivatives, valid on all six faces, imply

    ||g||_L2 <= (17/5) C0,
    ||grad_Sigma g||_L2 <= (17/5)^2 sqrt(Cu^2+Cv^2).       (2.2)

This pays the physical Jacobian and metric by analytic inequalities;
there is no quadrature or omitted geometric error.

## 3. Complex extension in one coordinate only

All estimates in this section vary ONE of u,v in a complex disc, holding
the other coordinate real in [-1,1]. They do not assert the same constants
on a simultaneous two-variable polydisc.

Fix real u0,v0 and s0=s(u0,v0). Put A=a0 s0^4 and B=b0 s0^2=1-A.
Cauchy-Schwarz gives 1/3<=a0/b0^2<=1, and solving
A/(1-A)^2=a0/b0^2 gives

    1/5 < A < 191/500.

For |u-u0|<=tau=1/20, v=v0, the perturbations satisfy

    |a-a0|s0^4 <= da=tau+(3/2)tau^2+(4/3)tau^3+tau^4,
    |b-b0|s0^2 <= db=tau+tau^2.                           (3.1)

Indeed s0^2<=1/(1+u0^2). For t=|u0|<=1, use
t^3/(1+t^2)^2<=1/4, t^2/(1+t^2)^2<=1/4,
t/(1+t^2)^2<=1/3, and 2t/(1+t^2)<=1, in the binomial
expansions. The same argument applies with u and v interchanged.

On |zeta|=7/100, write s=s0(1+zeta). The unperturbed polynomial
a0 s^4+b0 s^2-1 has absolute value at least

    (12/5)t-(1+5 Amax)t^2-4 Amax t^3-Amax t^4,
    t=7/100, Amax=191/500.

Its coefficient perturbation is at most
da(1+t)^4+db(1+t)^2. Exact rational subtraction is strictly positive
(more than .022). The unperturbed polynomial has exactly one zero in
this disc: its roots other than s0 are -s0 and the two purely imaginary
roots of a0 s^4+b0 s^2-1. Rouche's theorem therefore gives exactly one
simple root in this disc for every allowed complex parameter. This root
is a holomorphic continuation of the real positive root, with

    |s/s0-1|<.07,
    |y(u,v0)-y(u0,v0)| < .07*.89+1.07*.787*.05 < .105.     (3.2)

Uniqueness patches the local branches, including at face edges. The
strict inequalities allow slightly larger neighborhoods of the closed
discs, as required by the contour formula below.

To bound either parameter derivative at these slice points, use

    F_s=4as^3+2bs=(2/s)(1+as^4),
    s_u=-(4u^3s^4+2us^2)/F_s,
    s_v=-(4v^3s^4+2vs^2)/F_s.

The change in as^4 from A has modulus at most
Amax((1.07)^4-1)+da(1.07)^4. Exact rational arithmetic gives
1+1/5 minus this upper bound greater than 1. Thus |F_s|>2/.843,
|s|<.843, |s_u|,|s_v|<1.63, and

    |y_u|, |y_v| < 1.63*1.77+.843 <4.                   (3.3)

The derivative in the real-held coordinate is legitimate by the local
implicit function theorem; it is evaluated at points of the one-variable
complex slice. This does not require a two-variable .05 polydisc bound.

## 4. Complex source distances and analytic suprema

For a fixed source z, let d=y0-z be real, D=|d|>=.196, and write
y-y0=e=a+ib, |e|<epsilon=.105. For Q=(d+e).(d+e),

    Re Q=|d+a|^2-|b|^2
        >=D^2-2D|a|+2|a|^2-epsilon^2
        =2(|a|-D/2)^2+D^2/2-epsilon^2
        >=D^2/2-epsilon^2 > .09^2.                     (4.1)

The branch r=sqrt(Q) with positive real part is therefore holomorphic,
|r|>.09. Also |d+e|/|r| <=(D+epsilon)/sqrt(D^2/2-epsilon^2)<3.4.
The last expression decreases for D>=.196, so it suffices to check the
endpoint by squaring rational quantities. Finally |Im r|<=|Im y|<=epsilon:
if r=A+iB, compare A^2-B^2=|Re(y-z)|^2-|Im y|^2 and
AB=Re(y-z).Im y, or square and use Cauchy-Schwarz.

For 0<kappa<13, exp(kappa epsilon)<4; this is checked by a positive
Taylor series with geometric remainder. The frozen field and each of its
two chart derivatives obey, on every permitted slice,

    |g| <=4+1640*4/(4 pi*.09) < M0=7000,
    |g_u|,|g_v| <=13*4*4
       +1640*[4/(4 pi)]*(13/.09+1/.09^2)*(4*3.4)
       < M1=2100000.                                  (4.2)

Here r_u=(y-z).y_u/r, so |r_u|<4*3.4; similarly for v.
The exact checks replace 4pi below by 12, so no decimal approximation
to pi is needed for these analytic suprema.

## 5. Every point between the evaluation nodes is covered

Partition each face coordinate into 64 equal intervals, each of halfwidth
h=1/64. In each interval use n=16 Gauss-Chebyshev nodes, namely the
affine images of cos((2j+1)pi/(2n)), 0<=j<n. Denote the one-dimensional
interpolation operator by I. Its Lebesgue constant is less than 3.

For completeness, the latter bound is certified without a special
Lebesgue-constant theorem. Discrete cosine orthogonality gives

    l_j(t)=[1+2 sum_(k=1)^15 T_k(t)cos(k theta_j)]/16.

The elementary identity T'_k=k U_(k-1) and the geometric sum expression
for sin(k theta)/sin(theta) give |T'_k|<=k^2. Therefore
sum_j |l'_j|<=2 sum_(k=1)^15 k^2=2480. On the 10001-point uniform
mesh, the computed maximum of sum |l_j| is enclosed above by its exact
stored binary rational plus 1/10000. Every point is within 1/10000 of
a mesh node. Hence its supremum is below

    computed_mesh_max + 1/10000 + 2480/10000 <3.

`check_lebesgue_elementary_003.py` verifies this inequality in Fraction
arithmetic, including an explicit rounding bound for the cosine-polynomial
evaluation, including an explicit per-operation absolute underflow term.
Versions 001 and 002 are retained; 002 passed its assertions but exceeded
Python's decimal serialization limit, so 003 writes the large rational
in hexadecimal without changing any system setting.
The stronger Markov-based number in the running log is not
needed for this argument.

If f is holomorphic on the disc |z-c|<=tau, bounded by M there, the
interpolation contour formula on |z-c|=tau gives, for |x-c|<=h,

    |f(x)-If(x)|
       <= [2tau/(tau-h)] M [h/(2(tau-h))]^n.             (5.1)

Indeed the monic nodal polynomial is h^n 2^(1-n) T_n((z-c)/h);
on the real interval its modulus is at most h^n 2^(1-n), and on the
circle its product form has modulus at least (tau-h)^n. Bound also
|z-x|>=tau-h and use the contour length 2pi tau.

For tensor interpolation use the exact identity

    f-I_u I_v f=(f-I_u f)+I_u(f-I_v f).

The first error uses u complex, v real. In the second, u is one of the
real nodes, and v is complex. Thus only the one-coordinate slice bounds
already proved are used. The error is at most (1+3) times (5.1).
As h/(2(tau-h))=5/22, the whole-square error constants are exactly

    E0=4*(32/11)*7000*(5/22)^16,
    E1=4*(32/11)*2100000*(5/22)^16.                    (5.2)

If m0,mu,mv are upper bounds for the moduli at ALL 6*1024^2 nodes, then

    C0=9 m0+E0, Cu=9 mu+E1, Cv=9 mv+E1               (5.3)

are bounds everywhere on all six closed faces. This is the paid
continuous remainder; no infinite complement or inter-node region is
discarded.

## 6. Exact meaning of the machine computation

`certify_surface_002.py` uses explicit real binary64 additions,
subtractions, multiplications, divisions, and square roots. Integer
powers in the chart were replaced by explicit multiplications. Kernel
and derivative real and imaginary components are computed separately;
there is no reliance on complex division implementation. The numerical
premise is IEEE-754 round-to-nearest basic arithmetic and correctly
rounded square root. Arbitrary addition order in a reduction is covered
by a sequential worst-case gamma bound. Overflow is impossible from the
displayed bounded operands. Gradual underflow is included explicitly:
each rounded basic operation obeys |fl(z)-z|<=2^-53 |z|+2^-1074.
The second term is added to EVERY operation's error recurrence, including
square root, and then rounded UP in the 100-bit dyadic radius. Thus no
normal-operation assumption or neglect of a subnormal error is needed.

No numpy exp, sin, cos or generic power accuracy contract is assumed.
For |t|<=64, set m=rint(t/P), where P is the exact dyadic
float.hex `0x1.921fb54442d18p+0`. A Machin arctangent series certificate
proves |P-pi/2|<2^-52. Subtract mP and evaluate degree-17 sine and
degree-16 cosine Taylor polynomials by Horner arithmetic, then permute
their signs by m mod 4. The reduced argument is bounded by .787.
The alternating remainder, coefficient rounding and all arithmetic
give absolute sine/cosine error <2^-40. The chosen m need only be an
integer with the displayed reduced-argument bound; a delicate nearest-
integer correctness assertion is unnecessary.

The rounded node/affine-chart inputs differ from the exact Chebyshev
nodes by less than 2^-44. `audit_ieee_002.py` propagates ranges and
absolute errors using only Fraction arithmetic. For a multiplication,
the propagated input error is M_a e_b+M_b e_a+e_a e_b, followed by the
IEEE rounding term. For a quotient with denominator range [l,h], l>e_b,
it is (e_a+M_a e_b/l)/(l-e_b), followed by rounding. For square root
it is e/(sqrt(l)+sqrt(l-e)), followed by rounding. Square roots in this
audit are enclosed by integer-square-root rational brackets. Error
radii are rounded UP to 100-bit dyadics; this is conservative. The audit
evaluates the actual weighted-first graph separately for all 2500 exact
coefficient pairs: wr=vr*Re(c)-vi*Im(c), wi=vr*Im(c)+vi*Re(c), then
fr=(-wr/r-wi*kappa)/r and fi=(wr*kappa-wi/r)/r, then the chart dot product.
It does not identify this graph with an unweighted kernel graph. For each
of the four real output sums let M_j,e_j bound the exact term magnitude
and its computed error. With N=2500, arbitrary binary addition order is
covered by sum(e_j)+gamma_N sum(M_j+e_j)+N*2^-1074/(1-N*2^-53),
where gamma_N=N*2^-53/(1-N*2^-53). Every path in a binary addition tree
has depth at most N; this proves the displayed positive path-sum bound.
Final incident-field additions and the real-imaginary l1 sum are then
audited as their own rounded operations. The original 001 audit and its
output are preserved as superseded evidence, not silently overwritten.

For tighter true-real ranges, the chart satisfies |y_u|,|y_v|<=s<.787.
Indeed, writing x=u^2,z=v^2, b x<=2a because
2a-bx=2+x^2-x-xz+2z^2>=3/4. Put
c=(2u^2s^2+1)/(2as^2+b); then s_u=-suc and bc<=2, so
|y_u|^2=s^2[1+u^2c(bc-2)]<=s^2. The v argument is identical.
This real estimate does not replace the complex derivative bound 4.

The exact error audit bounds the computed value's complex l1 error by
less than 1.577e-7 and each parameter derivative's l1 error by less than
3.628e-5. These include the explicit absolute underflow allowance. The
original deliberately larger allowance is 1/10000 for
each of the three outputs. Every stored maximum is an exact binary
rational when interpreted via float.hex. Thus in (5.3) use

    m_j=exact stored maximum of (|Re computed f_j|+|Im computed f_j|)
        +1/10000.

The separate tighter combiner `combine_anchor_certificate_002.py` uses
1/5000000 for the value and 1/25000 for each derivative, checking the exact
rational audit002 errors against these bounds before use. These are new
allowances on the SAME computed node values, not new evaluations. The
original 1/10000 budget and the unexecuted first combiner source remain
preserved. The latter was prepared with 1/1000000 for the value; no result
from that unexecuted source is asserted.

The real-imaginary l1 norm dominates complex modulus. The finite source
definition uses exact kappa0, whereas the evaluator uses its binary64
rounding; the latter difference is included in the error audit.

## 7. Status and reproduction

The analytic and arithmetic lemmas above are author derivations awaiting
independent review. The final continuous numerical bound requires the
complete `SURFACE_ENCLOSURE_004.json`, the full 384-stripe merged log, exact
input and executable sources. Partial progress logs do not certify the
surface. Execute the scripts with the user-designated bundled Python;
no additional packages beyond the existing numpy are required.

The first83 stripes are preserved in `SURFACE_RUN_002.jsonl` (SHA-256
019c2c22e44d3cd0dba12afe3bf8463f7974b2e41f4a804d7dbfd50bd9448eb9).
After the separately recorded ProcessPool permission refusal, the user
explicitly authorized a SERIAL continuation. `resume_surface_serial_004.py`
imports the UNCHANGED `face_chart`, `sincos` and `evaluate_batch` from
`certify_surface_002.py`. It writes only remaining stripes to
`SURFACE_SERIAL_RUN_004.jsonl`. The final sorted `SURFACE_RUN_004.jsonl`
must contain every (axis,sign,stripe) in {0,1,2} x {-1,1} x {0,...,63}
exactly once. Earlier cumulative face maxima bound their individual
stripes and hence remain valid; new stripes carry their own maxima.
The merger and combiner check the raw log hashes, source input hash and
unchanged evaluation-code hash. No result from the refused parallel
operation is used; it produced zero stripe records.

First still-unpaid step in this document: completion of all six faces
and combination of their maxima with (5.2), (5.3), and (2.2).

<!-- END COMPLETE CARRYING BODY: SURFACE_CERTIFICATE_PROOF.md -->

<!-- BEGIN COMPLETE CARRYING BODY: WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md; sha256 b6891a9f9fff69e0e283013296d64db2b2b3f562211b8f51a2a67b7bfc660a53 -->

# Sharper norms for the same continuous certificate

Author derivation, independent review NONE. This incorporates the fully read
coordinator notes WEIGHTED_NODE_MAX_BOUND_005 and PHYSICAL_POINT_KERNEL_BOUND_006,
with their complete argument reconstructed below. It changes no node, source,
field, physical geometry, or observation. Earlier bounds remain valid.

## Exact weighted interpolation estimate

On a patch with coordinate halfwidth h, let P be the tensor interpolant of
one complex field component at n Gauss-Chebyshev nodes per coordinate.
Its separate degrees are at most n-1. The real polynomial |P|^2 has
separate degrees at most 2n-2. Product Gauss-Chebyshev quadrature is exact:

    integral |P(t,s)|^2 /sqrt((1-t^2)(1-s^2)) dt ds
      = (pi/n)^2 sum_ij |P(t_i,s_j)|^2.

One may prove the identity directly by expanding the polynomial in T_a(t)T_b(s):
cosine orthogonality makes both the integral and the nodal sum vanish for
every nonconstant basis term of separate degree at most 2n-1. The constant
term agrees. Since the weight is at least one, the unweighted integral is
no larger. The true physical Jacobian obeys |y_u cross y_v|<=smax^2,
smax=787/1000, by the real derivative bound in SURFACE_CERTIFICATE_PROOF.
For the existing atlas h=1/64, n=16, there are 6*64^2 patches. If every
exact nodal modulus is at most m, summing the scaled patch integrals yields

    ||P_piecewise||_L2(Sigma)^2 <=6*smax^2*pi^2*m^2,
    ||P_piecewise||_L2(Sigma) < (61/10)m.

Indeed sqrt(6)<49/20 and pi<22/7 give the last strict inequality by rational
comparison. There is no omission at seams, which have surface measure zero.
No derivative of a piecewise interpolant is taken.

Let m0,mu,mv be the three global nodal bounds INCLUDING their distinct
arithmetic allowances. Let E0,E1 be the separately proved uniform tensor
interpolation errors for g and for each of g_u,g_v. Minkowski's inequality,
sqrt(area)<17/5, and the pointwise metric inverse bound 3/R<17/5 give

    G <= (61/10)m0+(17/5)E0,
    T <= (17/5)[(61/10)sqrt(mu^2+mv^2)+(17/5)sqrt(2)E1].

For the second line, first apply the scalar L2 estimates to the pair of
derivative interpolants using the product Hilbert norm. Its interpolation
error has pointwise pair norm at most sqrt(2)E1. Then apply the metric bound.
The estimates require all 384 stripe records; partial maxima are insufficient.

For a later finite frequency polynomial, fix any real frequency in its
interval and apply this same argument to that frequency's interpolant. A
uniform bound on the nodal sums of the moduli of its Chebyshev coefficients
gives the same m, because |T_l(zeta)|<=1. This extension is uniform in the
frequency and does not assume absolute power coefficients are small.

## Uniform observation-kernel norms

Keep the original observation x0=r_*e2 and let z=x0/rho, Z=|z|. Write
y=r(theta)theta on the ORIGINAL quartic surface. Its radial area Jacobian
is r(theta)^3/(y.nu), by projecting its surface element onto the unit sphere.
The physical geometry gives .786<r_*<=r(theta)<.89 and y.nu>=r_*, so this
Jacobian is less than .9. Also Z>1.02 for rho<=.77. With mu=theta.e2,

    |z-y|^2=(Z-r)^2+2Zr(1-mu)
            > a+b(1-mu), a=169/10000, b=8/5.

Here Z-r>.13 and 2Zr>2*1.02*.786>1.6. Both are uniform over the entire
original box. Spherical angular integration therefore gives

    I2=integral_Sigma |z-y|^-2 dS
       < (2*pi*.9/b)log((a+2b)/a) <19,
    I4=integral_Sigma |z-y|^-4 dS
       < 4*pi*.9/[a(a+2b)] <210.

The logarithmic bound log((a+2b)/a)<53/10 follows because the first30
positive Taylor terms of exp(53/10) already exceed the argument.
All rational comparisons are executed in check_weighted_kernel_003.py.
This argument uses the complete smooth surface, without numerical quadrature.

For the outgoing kernel Phi=exp(i*kappa*r)/(4*pi*r), kappa<13,

    ||Phi(z-.)||_2 <sqrt(19)/(4*pi)<11/30,
    ||partial_nu_y Phi(z-.)||_2
       <=[kappa*sqrt(I2)+sqrt(I4)]/(4*pi)<6.

The normal projection is bounded in modulus by one. The second inequality
retains both the kappa/r and 1/r^2 differentiated-kernel terms. Use
sqrt(19)<22/5, sqrt(210)<29/2 and pi>3 for its rational comparison.

For the exact outgoing error w=u_h-U_K, full Green representation is
w=Dg-Sq. Hence the previously established exterior multiplier estimate
X=||q||_2<=31G+(17/5)T implies

    |w(x0/rho)| <6G+(11/30)X <(35/2)G+(5/4)T.

Every mode and resonance remains covered by the continuous PDE estimate.
The older 60G+5T is a valid superseded estimate, not a failed proof.

## Executable assembly and scope

combine_anchor_certificate_003.py uses these inequalities, exact integer
square-root upper bounds, and the same full-log and arithmetic-audit checks
as combiner002. Neither this method lemma nor its rational constant check
asserts a positive physical margin. The final positive inequality must be
executed only after the full unchanged anchor evaluation completes.

<!-- END COMPLETE CARRYING BODY: WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md -->

<!-- BEGIN COMPLETE CARRYING BODY: FREQUENCY_CERTIFICATE_PROOF_001.md; sha256 75240cd49f33e11104a0ac63f9849cd0200f301ca2d254c485b76598c7767d45 -->

# Continuous certificate for the fixed degree-five source family

Author proof, independent review NONE. The complete full-surface evaluation
is still required. This proof applies to the exact input
FREQUENCY_FIELD_EXACT_INPUT_005.json; earlier polynomial candidates are not
substituted into it. The physical foundation, full exterior multiplier
identity and both Green terms are PHYSICAL_PREPARATION.md. Exact chart
geometry and one-coordinate complex neighborhoods are in
SURFACE_CERTIFICATE_PROOF.md. The sharper physical L2 estimates are in
WEIGHTED_SURFACE_AND_KERNEL_PROOF_003.md. These are carrying proof bodies,
not merely tags or summaries.

## 1. Frozen exact family and unchanged experiment

Let kappa0=19737/1600, h=177/1000, zeta=(kappa-kappa0)/h. For every real
kappa in[304/25,1001/80], |zeta|<1. With the exact dyadic coefficients
a_sj and exact dyadic interior points z_s from the input, define

    u_h(y;kappa)=exp(i*kappa*y1)
       +sum_s [sum_(j=0)^5 a_sj*zeta^j] Phi_kappa(y-z_s).

There are2564 sources: the original2500 plus64 fixed half-scale points.
check_frequency_analytic_001.py recomputes every source inclusion in
alpha K, alpha=750001/1000000, and every coefficient norm using Fraction
and integer-square-root upper brackets. It proves

    A=sum_sj |a_sj| <1820.

The finite least-squares construction and rcond1e-9 do not enter any
physical inverse estimate. The original geometry, coefficient-one incident
plane wave, direction e1 and frozen observation x0=r_*e2 are unchanged.
For every real frequency the field satisfies the exact exterior PDE and
radiation condition. Only its boundary residual is approximated below.

## 2. Finite residual polynomial and exact exponential tail

Set Q=8, r_s=|y-z_s|, and

    B_sq=Phi_kappa0(y-z_s)*(i*h*r_s)^q/q!,
    I_q=exp(i*kappa0*y1)*(i*h*y1)^q/q!,
    H_l=1_(0<=l<=Q) I_l +sum_(j+q=l,0<=j<=5,0<=q<=Q) sum_s a_sj B_sq.

The polynomial sum_(l=0)^13 H_l zeta^l is not declared to be a PDE field.
It is a finite expression used to bound the boundary residual of the EXACT
PDE field u_h above. For t>=0, the exponential-series remainder after Q
is at most e^t t^(Q+1)/(Q+1)!, denoted L_Q(t). This follows termwise from
(Q+1+r)! >=(Q+1)!r!. Its derivative remainder is bounded by L_(Q-1).

On the real surface, source distance D=.196<r_s<L=1.56, |y1|<R=.89 and
|y_u|,|y_v|<smax=.787. Therefore the uniform value and individual chart
derivative tails are bounded by

    V=L_Q(hR)+A/(12D)*L_Q(hL),
    W=smax[kappa0*L_Q(hR)+h*L_(Q-1)(hR)
       +A/(12D)*((kappa0+1/D)*L_Q(hL)+h*L_(Q-1)(hL))].

This uses 4pi>12. Positive Taylor sums with a geometric remainder give
exact rational upper bounds for every exponential in these formulas.
The executed analytic checker obtains V<2.622e-8,W<4.788e-7; the actual
rationals, not those rounded displays, are used in the final combiner.

The evaluated derivative coefficient is exactly

    partial_u B_sq=B_sq*[i*kappa0+(q-1)/r_s]*((y-z_s).y_u)/r_s.

For the incident coefficient it is
partial_u I_q=i*kappa0*y1_u I_q+i*h*y1_u I_(q-1), with I_(-1)=0.
The v formula is identical. Thus the full derivative tail is paid; it is
not obtained by differentiating a numerical interpolation error.

## 3. Chebyshev conversion before absolute bounds

For n>=0, expand zeta^n as a sum of T_m(zeta), with m=n,n-2,...>=0.
For m>0 the weight is 2^(1-n) binom(n,(n-m)/2); for m=0 it is
2^(-n) binom(n,n/2). These identities follow by expanding
cos(theta)^n=(exp(i theta)+exp(-i theta))^n/2^n and pairing conjugate terms.
All weights are nonnegative dyadics and each row sums to one. At n<=13
they are represented exactly in binary64; the checker asserts both facts.

The evaluator first forms all H_l, then applies this conversion matrix.
Only AFTER conversion does it sum real-imaginary absolute values of the
resulting Chebyshev coefficients. This bounds the polynomial uniformly
for |zeta|<=1, retaining its computed cancellations. It is not the sum of
the moduli of the power coefficients. The conversion has l1 operator norm
one, so it does not enlarge analytic coefficient majorants.

## 4. Whole-surface interpolation, including the infinite complement

The existing quartic chart proof supplies one complex coordinate slice
radius tau=1/20, with the other coordinate real: |y-y_real|<.105,
|r_s|>.09, |Im r_s|<.105, |r_s|<1.665, |y1|<.995,
|y_u|,|y_v|<4 and |partial_u r_s|,|partial_v r_s|<13.6.
No simultaneous two-coordinate polydisc is assumed.

Sum the absolute coefficient majorants BEFORE using the positive conversion
matrix. Since exp(h*.995)<6/5 and exp(h*1.665)<27/20, their slice bounds are

    sum_l |H_l| <=4*(6/5)+A*4/(12*.09)*(27/20)<M0=9200,
    sum_l |partial_u H_l|
      <=4*4*(kappa0+h)*(6/5)
        +A*4/(12*.09)*13.6*(kappa0+1/.09+h)*(27/20)
      <M1=3000000.

The v bound is the same. Termwise differentiating the finite q-sum proves
these bounds; the factor involving q is summed using
sum_(q>=1) q t^q/q!=t exp(t). These are l1-vector analytic bounds and also
hold after Chebyshev conversion.

Use32 equal patches per chart coordinate, halfwidth hp=1/32, with24
Gauss-Chebyshev nodes each. The monic nodal polynomial is proportional
to T_24(z/hp). On the circle |z|=tau write z/hp=(w+w^-1)/2, |w|>1.
Then |w|>=lambda=tau/hp+sqrt((tau/hp)^2-1)>71/25 and

    |T_24(z/hp)| >=(lambda^24-lambda^-24)/2.

The contour remainder is consequently at most
2*tau*M/[(tau-hp)(lambda^24-lambda^-24)]. This argument also applies to
a finite l1-vector: sum the component contour estimates under the integral.

check_lebesgue24_001.py proves Lambda24<16/5. Discrete cosine orthogonality
gives l_j(x)=[1+2 sum_(k=1)^23 T_k(x)cos(k theta_j)]/24. Hence
sum_j|l'_j|<=2 sum_(k=1)^23 k^2=8648. The65537 dyadic mesh has nearest
distance1/65536. Explicit recurrence and dot-product error bounds, including
absolute underflow, give error<1/10000. The actual mesh maximum plus this
allowance plus8648/65536 is3.117869 or less, strictly below16/5.
Integer reduction of k(2j+1) modulo96 is performed before multiplying by
pi; all trigonometric arguments remain within the frozen Taylor routine's
proved domain. No generic numpy cosine accuracy is presumed.

Tensor telescoping uses one complex slice at a time and multiplies the
one-dimensional error by1+16/5. Define the exact rational bounds

    E_i=(1+16/5)*2*tau*M_i/
          [(tau-hp)((71/25)^24-(71/25)^(-24))], i=0,1.

The checker gives E0<2.719e-6,E1<.000886603. All inter-node regions and
frequency tails are covered. The total node count is6*(32*24)^2=3538944.

## 5. Arithmetic graph and complete coverage

frequency_surface_evaluator_001.py reuses the frozen real chart and
range-reduced Taylor sine/cosine. It evaluates one central kernel, its
powers through q8 and their exact derivative formula; real matrix products
sum against the six coefficient components. It then accumulates the power
coefficients, converts to Chebyshev coefficients, and computes the l1 sums.

audit_frequency_surface_001.py propagates Fraction error balls through this
ACTUAL graph. The chart-node allowance is2^-44; for24 nodes on halfwidth1/32
the sine/cosine error2^-40 is divided by32, with remaining affine arithmetic
below the allowance. Each real dot product of N=2564 terms has error bounded
by propagated input errors plus gamma_(2N) times the positive absolute term
sum and2N*2^-1074/(1-2N*u). Here u=2^-53. This covers arbitrary association
of binary64 products/additions and fused operations; its absolute operation
count includes N products and at most N-1 additions. Subsequent subtraction,
coefficient accumulation, conversion and l1 summation are separate audited
operations. The exact dyadic conversion is not treated as cost-free floating
summation. All arithmetic premises are the explicit IEEE basic-operation and
sqrt premises of the anchor audit, with gradual underflow and no overflow.

The executed audit bounds the global nodal l1 error by2.337e-7 for values
and4.980e-5 for either derivative. The final combiner uses conservative
allowances1e-6 and1e-4 respectively, checking the exact audit rationals.
The original benchmark covered one entire stripe, all72 batches. Its input
and evaluator hashes, complete batch indices and final exact maxima must
match before that stripe can be reused. The serial full driver must supply
every remaining stripe. All192 distinct (axis,sign,stripe) with stripe0..31
are mandatory. Nothing is inferred from a partial run.

If m0,mu,mv are the global Chebyshev-coefficient l1 maxima INCLUDING their
arithmetic allowances, the weighted-node proof gives, uniformly in kappa,

    G <=6.1*m0+3.4*(E0+V),
    T <=3.4*[6.1*sqrt(mu^2+mv^2)+3.4*sqrt(2)*(E1+W)].

This is an actual continuous physical H1 bound for the boundary of the
exact PDE field. It retains all physical modes and resonances.

## 6. Changed-family point certificate on the entire rectangle

This section does not reuse the anchor point enclosure. For real rho in
[.76,.77], kappa in[12.16,12.5125], the observation-source distance is
greater than.4 and less than1.704. The incident field at x0/rho is exactly1.
For a one-complex-rho slice radius.05, holding kappa real,
|z-z_real|<.787*.05/(.76*.71)<.073. Completing the square as in the surface
proof gives Re((z-source).(z-source))>.4^2/2-.073^2>.27^2.
The positive-real square root is holomorphic, |r|>.27, |Im r|<.073.
Since exp(13*.073)<3, the field modulus is below
1+2500*3/(12*.27)<2500.

For one complex kappa slice radius.05, holding rho real, |zeta|<1.3.
The total coefficient magnitude is below2500*1.3^5<9300, while
exp(.05*1.704)<1.1. The field modulus is below
1+9300*1.1/(12*.4)<2500. Thus the common slice bound10000 is safe.
The exact checker verifies all these inequalities on the actual family.

Interpolate rho over its single interval, halfwidth1/200, and kappa over32
intervals, each halfwidth141/25600, using16 nodes per coordinate. The
existing Lambda16<3 and the crude contour product bound give uniform error

    EP=E(141/25600)+3*E(1/200)<1e-13,
    E(h)=2*tau/(tau-h)*10000*[h/(2*(tau-h))]^16.

The actual exact upper is about1.593e-15. The real part is the real part of
the complex interpolant, so its error is no larger; no holomorphicity of
the real-part function is asserted. Compute its tensor DCT coefficients
c_mn=(a_m a_n/16^2) sum_ij f_ij cos(m theta_i)cos(n theta_j), where a0=1
and am=2 for m>0. Its range is bounded below by c00 minus the sum of all
other absolute coefficients. The l1 amplification of a uniform node error
is at most(1+2*15)^2=961.

audit_frequency_point_003.py covers the actual real Horner coefficients,
real weighted kernel and reduction, and supplies node error<1e-7. In the
weighted sum there are two products and one subtraction per source and
N-1 reduction additions. The corrected absolute count is4N+10, while the
relative path bound gamma_(2N+3) remains ample. Earlier audits001/002 and
certificate001 are retained as superseded. The DCT arithmetic bound is
separate: with computed node modulus<2, each exact transform entry has
modulus<=1/8 and error<2^-41. Two length16 dot-product bounds, all256
coefficient errors and the final absolute sum give total error<1e-7.

certify_frequency_point_001.py actually evaluated all8192 nodes and saved
every patch's DCT coefficients as float.hex. recombine_frequency_point_002.py
checks all32 patches and bindings and applies the CORRECTED audit003 to
the same stored data. FREQUENCY_POINT_CERTIFICATE_002.json gives

    Re u_h(x0/rho;kappa) >4/5

throughout the entire rectangle; its computed rigorous lower is greater
than.8807. This is a finite-approximant statement only, pending final review.

## 7. Final physical implication, conditional on completed data

The original parameter box maps into the rectangle by kappa=rho*k.
Once every surface stripe has been supplied and the displayed G,T bounds
assembled, the exact physical error obeys

    |u_h(x0/rho;kappa)-U_K(x0/rho;kappa,e1)| <(35/2)G+(5/4)T.

Thus the EXACT computed inequality
eta=4/5-(35/2)G-(5/4)T>0 would prove Re U_(rho K)(x0;k,e1)>eta uniformly
on the full original box, with the single frozen observation family{x0}.
Full far-field inequality then follows from the physical equivalence.
This last inequality is NOT assumed. Until the complete full-surface run
and exact combiner succeed, it is the first open arrow for this family.

<!-- END COMPLETE CARRYING BODY: FREQUENCY_CERTIFICATE_PROOF_001.md -->

# Actual final numerical assembly

All192 frequency stripes,3538944 exact-node evaluations, all8192 point nodes, and the complete384-stripe anchor are supplied. The exact combiner checked the frozen code/input/log hashes and every stripe index.

    G < 2967/1000000.
    T < 582/15625.

The exact full rationals, node maxima, arithmetic allowances, analytic interpolation and exponential-tail bounds are in FULL_BOX_CERTIFICATE_001.json. The point certificate002 proves Re u_h>4/5 for the changed J5 family over the whole rho-kappa rectangle. Hence full Green and the exterior multiplier estimate give

    Re U_(rho K)(x0;k,e1) > 4/5-(35/2)G-(5/4)T > 701/1000 >0.

Every strict comparison above was executed using Fraction arithmetic and integer-square-root upper brackets; it is not a floating sample claim. Scaling kappa=rho*k places the original box inside the certified rectangle. The physical equivalence in the first carrying body then excludes equality of the full far fields. This is the complete AUTHOR candidate and still requires separate actual independent review.


# Submission artifacts and review scope

This is a first independent native review; no prior C157 correct verdict exists. The original full closed rho-k box, d=e1 and coefficient-one plane wave are the target. Check the physical chain, every continuous geometry/error bound, all parameter and frequency tails, the actual executed completeness certificates and their arithmetic premises. Distinguish physical nonzero response from the auxiliary finite exact PDE field and discrete samples. All author artifacts, including preserved failed and superseded audits, are frozen at G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_157\activations\20261021T031027Z\native\verification\data\c157_frozen_packet_001. FILE_MANIFEST.json at G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_157\activations\20261021T031027Z\coordinator\review_packet_001 binds their exact bytes. Use the corrected frequency-point audit003 and point certificate002, and check their relation to the same saved node data. The metadata files describe runtime/library identity only, not a formal binary/hardware proof. Inspect the stated arithmetic assumptions independently. Do not rewrite frozen input files. If executable checks are needed, copy relevant files to your own scratch directory and retain exact bindings. Necessary independent reproduction is authorized, including a complete calculation if your correctness check requires it; record its actual scope, owned process identity and completion status rather than claiming unperformed reproduction. Do not perform unrelated fitting or parameter searches. No recursive model helpers or second native request are permitted. The original external paper is locally accessible under external/ and by its cited primary URL. Do not infer correctness from hashes, code exit status or the author confidence.

# Full dependency record

# C157 carrying dependencies and their exact scope

This is an author dependency record, not independent acceptance. The anchor
and full-box computations have now completed. The complete author snapshot
is bound by AUTHOR_FREEZE_READY_005.json and the subsequent final manifest.

1. **Physical foundation.** C152 FIXED_PHYSICAL_FOUNDATION and
   PHYSICAL_TRACE_MATCH, complete bodies read in c152_proof.md lines1-235.
   The attributed complete foundation is C152_PHYSICAL_FOUNDATION_CARRYING.md.
   This supplies the original sound-soft experiment, full outgoing uniqueness,
   smooth-boundary traces, jumps, scaling and complete far-field equivalence.
   No selected eigenvalue, simple eigenspace, missing multiplicity or truncated
   orbit is substituted. Its full-eigenspace/orbit results retain their scope;
   the present certificate does not need a located surviving spectral block.
2. **External continuous theorem.** Spence, Chandler-Wilde, Graham,
   Smyshlyaev, *A New Frequency-uniform Coercive Boundary Integral Equation
   for Acoustic Scattering*, CPAM64(2011),1384-1415,
   paper_id=DOI:10.1002/cpa.20378; arXiv_id=NONE identified;
   https://people.bath.ac.uk/eas25/scom.pdf. The actual23-page author paper
   and SOURCE_IDENTITY are supplied. Its complete carrying proofs were read.
   PHYSICAL_PREPARATION states the exact applied Theorem1.1/4.4 with
   Assumption4.3 and the exact Lemma2.5 identity with Lemmas2.2/2.4.
   Smooth strictly star-shaped quartic geometry, physical dS, outward normal,
   outgoing kernel and first-slot-linear product are checked explicitly.
   The coercivity is preparation. The multiplier identity plus both full
   Green terms carries the physical residual estimate.
3. **Exact geometry and interpolation.** SURFACE_CERTIFICATE_PROOF gives
   the exact six-face quartic charts, physical Jacobian/metric, real source
   inclusion/separation, one-complex-coordinate Rouche argument, complex
   source square-root separation, analytic suprema and continuous remainders.
   Its anchor count is384 stripes,6291456 nodes. The later full-frequency
   proof uses192 stripes,3538944 nodes on the SAME exact surface.
4. **Sharper physical estimates.** WEIGHTED_SURFACE_AND_KERNEL_PROOF_003,
   with executed Fraction check WEIGHTED_KERNEL_CHECK_003, proves weighted
   interpolation norms and the uniform physical point error17.5G+1.25T.
   The earlier60G+5T proof is valid but superseded. Both Green terms remain.
5. **Anchor exact inputs.** FINITE_FIELD_EXACT_INPUT_001 uses exact float.hex
   dyadics, checked source inclusion and coefficient budget. Its all-Fraction
   FINITE_POINT_CERTIFICATE_002 proves a finite-field centre value only.
   IEEE_ERROR_AUDIT_002, LEBESGUE_ELEMENTARY_003 and the full merged surface
   output are required for its continuous physical subbox assembly.
6. **Whole-frequency exact inputs.** FREQUENCY_FIELD_EXACT_INPUT_005 defines
   the NEW fixed degree-five finite-source family. FREQUENCY_ANALYTIC_001
   recomputes exact input bounds and pays Q8 exponential tails, spatial
   analytic remainders and point-domain interpolation. LEBESGUE24_001 and
   FREQUENCY_IEEE_AUDIT_001 pay its24-node interpolation and actual real
   kernel/matrix/conversion graph. These do not by themselves give global
   surface maxima; all192 stripe records remain necessary.
7. **Whole-rectangle finite point.** FREQUENCY_POINT_CERTIFICATE_002 uses
   the changed family, all8192 actual point nodes, full parameter interpolation,
   actual DCT rounding and corrected FREQUENCY_POINT_AUDIT_003. Audits001/002
   and certificate001 are retained as superseded; the corrected result
   recombines the SAME data and does not claim a second evaluation.
8. **Executable exact assembly.** combine_anchor_certificate_003 and
   combine_full_box_001 check complete coverage, source/code/log bindings,
   exact rational allowances, positive-width intervals and a strictly positive
   rational physical margin. Their outputs are meaningful only after actual
   successful execution. Every displayed decimal is secondary to the stored
   rational or float.hex value plus its proved error allowance.

The elementary analytic tools used internally are Green/divergence identities,
Cauchy-Schwarz, Rouche's theorem and the holomorphic implicit function theorem,
the Cauchy interpolation contour formula, finite cosine orthogonality,
Minkowski's inequality and the positive exponential series. Their applications
and constants are proved in the carrying bodies. Numerical premises are IEEE
binary64 round-to-nearest basic real arithmetic/sqrt, real dot products as
products/additions in arbitrary association, gradual underflow, and no overflow.
There is no assumed libm exp/sin/cos/power error contract in any certificate.

## History and comparisons, not physical carrying premises

C156's complete NEW body lines1-1517 was read: S1-S5, PE/BF/DC/CA/FT.1-9 and
dependencies/scope. Only S1-S5 were previously accepted, with no physical
exclusion. Neither C156's correct tag nor the fixed source hashes establish
a new C157 claim. No compressed radiation annihilator or unpaid Q transport
is reused as a nonzero-response proof.

C155's exact displayed ranges and endpoints are used only for scope comparison.
Its open condition rho*b0<r_c and closed conservative endpoints remain
unchanged. OLD_RANGE_COMPARISON_001 gives explicit Fraction comparisons:
r_c<16/25, b0>1691/2000, so rho_open<1280/1691<19/25. Its stated explicit
all-ratio low-frequency bound has square less than
143365157800/653893191<256. The old necessary curved-shell energy condition
holds throughout the new box with gap>6168426/648025>0. This is not an
enumeration of surviving events, a value for C153's unknown threshold, or a
new acceptance of the whole C155 proof.

SOURCE_USE_LEDGER_002.json records actual reads separately from byte restoration.
Coordinator inputs are coauthor material, not independent review. No verifier,
subagent, model helper, Horizon or Lean has been invoked by this author.

## Executed completion and implementation identities

The original384 anchor stripes and all192 full-frequency stripes completed.
FULL_BOX_CERTIFICATE_001.json binds the full3538944-node surface run,
corrected point certificate, arithmetic audits and analytic bounds, and its
executed Fraction comparison gives the strict physical author margin701/1000.
The exact finite-point lower bound used is4/5. The broader acceptance arrow
remains the separate nonauthor review and root adjudication.

FREQUENCY_ARITHMETIC_RUNTIME_014.json and
FREQUENCY_BLAS_SOURCE_REFERENCE_015.json are coordinator-provided runtime
identity and source-reference metadata. Their complete contents were read
at closeout and are included in the author manifest. No installed DLL was
read or modified by this author for this closeout. These records are not a
compiled-binary equivalence proof, a formal hardware proof, or mathematical
acceptance; the stated IEEE basic-operation/sqrt and real dot-product
arithmetic premises above retain their explicit scope. The referenced
OpenBLAS source bodies have not been read or used as additional mathematical
proof premises by this author.


Use AGENTS.md to verify the above proof for the statement.