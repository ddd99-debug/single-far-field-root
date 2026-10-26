# Continuation: an exact adapted-weight cancellation and its matching limit

Author-only continuation of the W7 actual-collar probe. No review, fact,
useful-amplitude response estimate, new endpoint, or physical impossibility
is claimed. This file is separate from the previously signalled review-ready
packet; it does not change that packet's statement or checksums. Main decides
whether to include it before the single complete review.

The bounded question is whether adapting the exponential weight to the actual
transported metric removes the previous old-weight debit without introducing
another unpaid full-field estimate. The answer obtained here is local: the
axial and shear terms can be removed exactly from the weight penalty. A
specific signed-distance-only shortcut cannot simultaneously retain a
constant weight on the moving housing and on a fixed inner fluid cut. Neither
conclusion bounds the complete paired response at the frozen amplitude a.

## 1. Actual geometry, conventions, and scope

Keep the original k, delta, n, h, a, incident plane, E1=D_src(1), and B_a.
The original torus Sigma has major radius 32/k and minor radius 8/k. Write
x=X(y,r)=y+r N(y), where N is its outward material normal. Its parallel
housing is Gamma_0={r=-delta}. Let f be the original nonzero real finite
trigonometric polynomial, odd under T(x1,x2,x3)=(-x1,-x2,x3). These properties
are part of AC6 (S5); no new profile is selected. The cutoff and actual flow
are

    W(X(y,r))=chi(r) f(y) N(y),
    Xi_lambda(X(y,r))=X(y,R_lambda(y,r)),
    d_lambda R_lambda=chi(R_lambda) f(y), R_0=r.

Here supp chi is compactly contained in (-3delta/2,-delta/2), and chi=1
when |r+delta|<=delta/8. The retained inequality a||f||_infty<delta/256
proves, by uniqueness of this scalar flow equation, that

    Gamma_lambda=Xi_lambda(Gamma_0)
                ={X(y,-delta+lambda f(y))}.

Gamma_lambda denotes the smooth *macroscopic housing surface*, including its
imaginary aperture caps. It is not being substituted for the complete
material boundary: the actual body remains E_lambda=Xi_lambda(E1), with all
channels, mouths, rounding, and hidden fluid retained.

Let K=D N restricted to the tangent space of Sigma. Set

    A=(I+R_lambda K)(I+rK)^(-1),
    g=(I+rK)^(-1) grad_Sigma R_lambda,
    c=partial_r R_lambda>0,
    F=D Xi_lambda=[[A,0],[g^T,c]],
    j=det F, C=j F^(-1)F^(-T).

These are expressed in the parallel principal orthonormal frame. They follow
by differentiating X; no waveguide approximation is involved. In particular,
for any scalar psi in reference Cartesian coordinates,

    j^(-1) grad psi . C grad psi
      =|A^(-1)(grad_T psi-g partial_r psi/c)|^2
         +|partial_r psi/c|^2.                         (CW1)

The following calculations concern the full scalar Helmholtz field and all
of its transverse and spherical modes. A scalar *weight* is a test-function
choice, not a scalar replacement of the field or a new physical control.

## 2. Full weighted identity and exact local cancellation

On the complete pulled fluid inside the unchanged sphere |x|=45/k use the
form

    B_lambda(u,v)=integral(C grad u.grad v-k^2 j u v)
                   -<Lambda_45^+ Tr u,Tr v>.

It retains the complete sphere operator. For a real Lipschitz weight psi
constant near that sphere, put z=e^psi u. Expansion of
grad u=e^(-psi)(grad z-z grad psi) and cancellation of the real cross terms
give

    Re B_lambda(u,e^(2psi) conjugate(u))
      = integral[C grad z.grad conjugate(z)
            -(k^2 j+grad psi.C grad psi)|z|^2]
          -Re<Lambda_45^+ Tr z,conjugate(Tr z)>.         (CW2)

If u is forced, the left side equals its *actual* weak forcing applied to
e^(2psi) conjugate(u). It is not zero by the homogeneous receiver theorem.
Continuity of the weight across artificial cuts is needed for this to be
one admissible full-domain test. No artificial cut term has been suppressed.

Let phi(y,rho) be a real scalar function of current physical normal
coordinates and let psi(y,r)=phi(y,R_lambda(y,r)). The chain rule in (CW1)
gives the exact identity

    j^(-1) grad psi.C grad psi
      =|(I+R_lambda K)^(-1) grad_Sigma phi|^2
          +|partial_rho phi|^2.                       (CW3)

Indeed grad_T psi=(I+rK)^(-1)grad_Sigma phi+g partial_rho phi
and partial_r psi=c partial_rho phi. The g terms cancel inside the first
square in (CW1), and c cancels inside the second. Equivalently this is
j^(-1) grad psi.C grad psi=|grad phi|^2 composed with Xi_lambda.

In particular, for a positive inverse physical length zeta and a real
constant B_w, the physical radial weight

    phi_rad(y,rho)=B_w+zeta(rho+delta)

has exactly grad psi_rad.C grad psi_rad=j zeta^2. Thus neither c nor g
creates a separate axial/shear weight penalty in this family. The full
gradient energy C grad z.grad conjugate(z), volume j, deformed side walls,
transverse spectral threshold, and the actual forcing are still present.
Removing this one term does not remove their deformation.

On the actual moving housing, however,

    phi_rad|Gamma_lambda=B_w+zeta lambda f(y).         (CW4)

It is not a constant receiver value. This is an exact trace formula on the
given graph, not a tunnelling transmission law. No assertion is made that
mouth-centre samples of f have an h-independent spread.

## 3. Two local repairs, and a countertest to an overstrong inference

First require the physical radial derivative to remain zeta and require
the trace on Gamma_lambda to equal B_w. Integrating along each normal
fibre forces the unique local weight

    phi_graph(y,rho)=B_w+zeta(rho+delta-lambda f(y)).

Formula (CW3) now gives

    grad psi_graph.C grad psi_graph
      =j zeta^2[1+lambda^2
          |(I+R_lambda K)^(-1)grad_Sigma f|^2].        (CW5)

This displays the exact price for this *fixed radial slope* family. It is
quadratic in lambda in the ratio to j zeta^2, rather than the unstructured
linear coefficient estimate. It does not control the transverse energy or
the solution-weighted integral of this price.

It would be false to infer that every weight constant on Gamma_lambda must
pay the extra term in (CW5). Here is a countertest on the actual geometry.
On a tubular neighbourhood of Gamma_lambda let d_lambda be its signed
Euclidean distance, positive outside the macroscopic housing. Its nearest
normal coordinates give |grad d_lambda|=1 and d_lambda=0 on Gamma_lambda.
Consequently

    phi_dist=B_w+zeta d_lambda,
    psi_dist=phi_dist composed with Xi_lambda

has constant housing trace and exactly

    grad psi_dist.C grad psi_dist=j zeta^2.            (CW6)

The tubular neighbourhood exists locally for each smooth embedded housing.
On compact subsets of the original normal tube it also exists for all
sufficiently small lambda: the normal-coordinate Jacobian is invertible
at lambda=0, its inverse persists on a finite cover, and compact separation
excludes a second distant nearest footpoint. No claim that a particular
distance chart covers the full required interval [0,a] is needed or made.

The physical normal to the graph is

    nu_Gamma_lambda
       =[N-lambda (I+(-delta+lambda f)K)^(-1)grad_Sigma f]
          /sqrt(1+lambda^2
             |(I+(-delta+lambda f)K)^(-1)grad_Sigma f|^2).

Thus the radial derivative of d_lambda on the graph equals
N.nu_Gamma_lambda, and is generally not one. This explains why (CW6)
does not contradict uniqueness of the fixed-slope family leading to (CW5).
It also refutes an unavoidable-loss inference from that family without
replacing the original field by a one-mode model.

## 4. An actual fixed fluid cut detects the remaining normalization issue

The signed-distance repair has a precise local matching limitation. Set

    r_-=-3delta/2, Sigma_-={X(y,r_-)},
    P=Sigma_- intersect G_E1.

Sigma_- is a diagnostic interface in the actual fluid, not BE009's chosen
planar end cuts. Requiring a constant trace here is the particular matching
shortcut being tested, not a necessary condition for every valid weight or
for the physical correction.

Every point of Sigma_- and a neighbourhood of it is fixed by Xi_lambda,
because the cutoff support is compactly contained above r_-. The set P
contains a nonempty relatively open patch. To see this using the complete
geometry, choose the original cavity centre on the torus core and a distant
point in the exterior. The retained source has connected own fluid, so a
fluid path joins them. The continuous distance to the core circle starts
below 8/k-3delta/2 and ends above it. It therefore crosses Sigma_- in fluid;
openness of the fluid gives the claimed patch. This argument does not assume
that a whole terminal straight segment spans the cutoff support.

The original parallel housing has

    d_0(X(y,r_-))=-delta/2.

It has a unique nearest footpoint on Gamma_0 there. This can be checked
directly from the two concentric minor circles of the torus; delta<1/(2k)
keeps the entire level far from the core and the rotation axis. Hence
d_lambda is differentiable in lambda near zero on Sigma_-.

For a fixed physical x with nearest footpoint q_lambda on Gamma_lambda,
differentiate x=q_lambda+d_lambda(x)nu_Gamma_lambda(q_lambda) and take its
inner product with the normal. The derivative of the unit normal is
orthogonal to it, and the tangential footpoint drift drops out. The
normal velocity of the housing is f(y)N(y).nu_Gamma_lambda. Consequently

    partial_lambda d_lambda(x)
       =-f(y_lambda(x))N(y_lambda(x)).nu_Gamma_lambda(q_lambda),
    partial_lambda d_lambda(X(y,r_-)) at lambda=0=-f(y).  (CW7)

More generally, differentiating along the actual moving point Xi_lambda x
gives

    partial_lambda[d_lambda(Xi_lambda x)] at 0
           =(chi(r)-1)f(y).                           (CW8)

This calculation differentiates smooth geometry, never a C0 transfer error.
It is zero on the housing plateau and equals -f on the fixed inner level.

The finite trigonometric polynomial f is not constant on any nonempty
open patch of the torus. For completeness, a trigonometric polynomial
constant on an open coordinate rectangle is constant everywhere: fix one
coordinate, use the finite one-variable polynomial identity on an interval,
then apply the same identity to the other coordinate. T-oddness then forces
that constant to be zero, contradicting the original nonzero profile.

Choose two points x_i=X(y_i,r_-) in one open fluid patch of P with
Delta f=f(y_1)-f(y_2) nonzero. Equation (CW7) proves

    d_lambda(x_1)-d_lambda(x_2)
          =-lambda Delta f+o(lambda).                 (CW9)

Thus for every sufficiently small positive lambda these distances are
different, with absolute difference at least lambda|Delta f|/2.
For any differentiable scalar B_w(lambda) and positive scalar
zeta(lambda) with zeta(0)>0, the weight

    B_w(lambda)+zeta(lambda)d_lambda

cannot have a constant trace on this fixed fluid patch for all lambda in
any interval starting at zero. The additive constant cancels on subtracting
two values, and the derivative of zeta multiplies the zero initial distance
difference. The first derivative of the difference is -zeta(0)Delta f.

This is a narrowly scoped certificate obstruction: a signed-distance-only
collar weight cannot retain both constant moving-housing value and constant
fixed-inner-cut value. It does not rule out weights with transverse
corrections, changed artificial cuts, coupled full trace norms, or useful
cancellation in the loaded response. The actual |Delta f| may depend on h
and be small. No O(1) mouth spread, exp(c a/h) physical loss, or failure at
lambda=a follows from (CW9).

## 5. The two unpaid full-operator steps have not disappeared

One can interpolate the weights or change cuts. The exact full weighted
identity (CW2) then includes those interpolation gradients and the actual
inhomogeneous source. On a smooth part of the current physical receiver,
if (Delta+k^2)u=g_forced and z=e^Phi u, direct differentiation gives

    (Delta+k^2)z=e^Phi[g_forced+2 grad Phi.grad u
                         +(Delta Phi+|grad Phi|^2)u]. (CW10)

For piecewise smooth weights this is a weak equation with the corresponding
interface terms; continuity of a weight is not permission to delete its
gradient jump. On the outer sphere a constant weight transforms its full
DtN and plane-load terms by their exact constant factors. It creates no
independently tunable incident or port load. For an outgoing difference,
recovering the physical observation from z divides by the same exterior
constant factor.

Thus nonconstant receiver multiplication does not preserve the homogeneous
receiver hypothesis used in BE009 (6.2). Even using (CW6) to avoid a local
eikonal penalty still requires (i) the actual deformed tube transverse and
cell estimate and (ii) a common receiver estimate for the complete forced
field, with matched weights and all input/output factors retained. The
first-order mismatch (CW7) specifies where a normalization change enters;
it does not evaluate that forced field.

This must not be summarized as 'the sources have no forced estimates'.
BE009 section 4 proves a complete W_h'-to-W_h complementary inverse at
the original fixed design, section 5 exploits an aperture-supported residual
to gain h^(3/2) in its dual norm, and section 7 has the full energy-dual
inverse of D_0+Lambda_H for the limiting mouth cell. The unpaid conversion
is from this actual transported, physically loaded defect to those useful
dual and trace norms, with the inverse ranges and the complete observed
comparison also controlled. That sharper distinction agrees with the new
forced-source audit; it does not adopt an unreviewed helper conclusion as
a mathematical premise.

For the actual complete paired field, write D_lambda=B_lambda-B_0 for the
pulled weak-form difference, u_0 for the full original plane-loaded field,
and O for the unchanged outgoing observation. Subtracting the two full
weak equations gives u_lambda-u_0=-B_lambda^(-1)D_lambda u_0. Therefore the
unchanged first useful-amplitude obligation is

    ||O B_a^(-1)D_a u_0-Q||_Y <= S/48.               (CW11)

Here B_a in the inverse is the *inner weak operator*, not the fixed outer
reference material B_a; Q=Obs(U_B0-U_Ba). This full equation includes the
background, all three physical loaded components, mouths, receiver,
complement, and every observation mode. A sharper earlier stopping point
would still have to use F_lambda-Q_tail(lambda). None has been certified.

## 6. Outcome, source reads, and review boundary

The continuation rules out treating the old C epsilon/h absorption debit
as an unavoidable local eikonal loss. It also rules out a specific shortcut
that repairs the eikonal by signed distance and silently retains unchanged
constant cut normalization. The actual collar remains unrefuted. There is
no new carrying estimate or endpoint reentry result; the previous proposed
NO_NEW_CARRYING_ESTIMATE classification is not upgraded by these local
calculations.

The most informative next calculation must match the complete deformed
transverse problem and its entrance/exit traces to one full forced receiver
while keeping the linked load, Gram, lift, and background. Simply searching
for another scalar weight does not discharge (CW11). A same-root correction
would still need its actual inverse, range, linked response, and costs.

Direct source reads in this continuation, all from supplied W7-local copies:

- AC6, corpus file 20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md:
  lines 21-120 (actual torus, nonzero real analytic T-odd profile), 671-789
  (full weak formulation and response conventions), 983-1110 (frozen n,h
  selector and its scope).
- BE009, materials/W5_FIXED_b9a22aff/project/literature/sources/be009316fe50f7a8.bound.md:
  lines 410-510 (actual routes, smoothing, root map and connected fluid),
  655-835 (linked full load/Gram/background, homogeneous receiver energy,
  old common weight and full curved-tube metric), 575-607 (complete
  complement and supported forcing), and 896-927 (full cell energy inverse).
- AFFC, corpus file 564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md:
  lines 45-100 (physical conventions and complete observation).

The complete results/forced_source_audit/REPORT.md was read as advice after
main's handoff. Its paper summaries are not personal paper reads and no
theorem from arXiv:2103.14700 is adopted here. The indicated BE009 forced
complement and cell passages were read directly before the distinction above
was recorded.

The source-prefix legality is the historical scoped W4 interface,
fact_id bd62f7fad5a34b2f, as supplied and delimited in DEPENDENCIES.md;
no W7 predecessor with that ID is fabricated. The calculation above is
written out as one author derivation and does not treat the earlier
unverified W7 formulas as accepted facts. No new external paper theorem,
mathematical computation, helper, review call, or fact_submit was used.
