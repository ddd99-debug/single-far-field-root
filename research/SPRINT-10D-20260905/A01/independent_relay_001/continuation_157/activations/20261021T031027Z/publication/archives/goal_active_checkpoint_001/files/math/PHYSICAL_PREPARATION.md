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
