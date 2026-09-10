# Complete proof of the boundary finite-order interface

The proof uses real coordinates, real coefficient matrices, and real
quadratic energies. Its final application permits complex-valued u.
All coordinate neighborhoods below are shrunk finitely many times.

## 1. Nonzero component, locality, and harmonic lifting

Write u=a+ib. Because k is real, both a and b solve
(Delta+k^2)f=0 and have zero Dirichlet trace on the whole patch. At least
one has a nonzero germ at p. Indeed, if each vanished identically in some
one-sided neighborhood, their intersection would be a neighborhood where
u vanished identically. Fix a component a with nonzero germ.

This germ assumption is automatic from nontriviality on the incident
connected solution component. To see this without boundary unique
continuation, form w(x,t)=exp(k t)a(x) in the product with a small open
interval. Direct differentiation gives

    (Delta_x + partial_t^2)w
       = exp(k t)(Delta_x a+k^2 a)=0.                  (1.1)

Harmonic functions are real analytic in the interior: on any strictly
interior ball, the Poisson formula on a larger concentric ball has a
kernel real analytic in the inner variable, whose power series and
derivatives converge uniformly on smaller compact balls. Integration
therefore gives the convergent local Taylor series. Analytic identity
propagates along a finite chain of overlapping interior balls in a
connected open set. Consequently a component that vanishes on a
nonempty interior open subset vanishes on the whole connected component.
Apply this to both a and b if necessary. This is an interior argument,
and does not assume the boundary conclusion being proved.

The product boundary Gamma times the t interval is smooth and one-sided
in R^4. The real harmonic w is smooth up to it and zero there. The sign
in (1.1) matters: exp(k t), rather than exp(i k t), removes the positive
k^2 in the stated Helmholtz convention. No spectral condition on a
bounded domain is involved.

## 2. Actual boundary normal coordinates

Translate p to the origin and choose a smooth local parametrization
gamma(y), y in R^2, of Gamma. Choose its tangent vectors at y=0 to be
orthonormal. Let nu(y) be the unit normal pointing into D. Set

    F(y,s)=gamma(y)+s nu(y),
    mathcal F(y,t,s)=(F(y,s),t),                 s>=0.  (2.1)

The differential at (0,0) is invertible, so the inverse function theorem
and the one-sided boundary description give, on a small full coordinate
box, a smooth diffeomorphism whose s>0 part lies in D times the t
interval. The map itself is defined for signed s, although the solution
is used only for s>=0. Write z=(y,t,s) and

    v(z)=w(mathcal F(z)),       s>=0.

Differentiate F. Since nu is unit and orthogonal to the surface tangents,

    partial_alpha F dot partial_s F
       = (partial_alpha gamma+s partial_alpha nu) dot nu=0,
    partial_s F dot partial_s F=1.                     (2.2)

The added t coordinate is orthogonal to all the spatial coordinates.
Thus the pullback Euclidean metric G is exactly block diagonal with
respect to the tangential coordinates (y,t) and the normal coordinate s:

    G(z)=diag(G_T(y,s),1),
    G_T(y,s)=diag(gamma_s(y),1),
    (gamma_s)_{alpha beta}=partial_alpha F dot partial_beta F.

Let J=sqrt(det G)>0. The weak change-of-variables formula for the
Euclidean Laplacian is

    div_z(A_+(z) grad_z v)=0,
    A_+(z)=J(z)G(z)^(-1).                              (2.3)

For completeness, if phi is a test function in the coordinate domain,
then grad_(x,t) w=Dmathcal F^(-T) grad_z v, the volume element is J dz,
and their Dirichlet form is

    integral grad_(x,t) w dot grad_(x,t)(phi o mathcal F^(-1)) dx dt
      = integral J grad_z v dot
          [Dmathcal F^(-1)Dmathcal F^(-T)] grad_z phi dz.

The bracket is G^(-1), proving (2.3). There is no lower-order term.
A_+ is smooth on the closed half-box, real symmetric and uniformly
positive definite after shrinking; A_+(0)=I. Most importantly,

    (A_+)_{alpha s}=(A_+)_{s alpha}=0,
    (A_+)_{ss}=J,                                    (2.4)

where alpha now ranges over all three tangential coordinates. A generic
vertical graph-flattening map does not have property (2.4). The normal
coordinate choice is what makes the simple even coefficient reflection
valid.

## 3. Odd solution reflection and Lipschitz coefficients

In a small full coordinate ball define

    A(y,t,s)=A_+(y,t,|s|),
    V(y,t,s)=v(y,t,s) for s>=0,
    V(y,t,s)=-v(y,t,-s) for s<0.                       (3.1)

Set V=0 at s=0. Each entry of A is a smooth function composed with the
Lipschitz map (y,t,s) -> (y,t,|s|). Hence A is Lipschitz, still real
symmetric and uniformly elliptic, with A(0)=I. In particular there are
finite constants lambda>0 and L such that

    lambda |xi|^2 <= xi dot A(z)xi <= lambda^(-1)|xi|^2,
    |A(z)-I|<=L|z|,        |grad A(z)|<=L a.e.          (3.2)

Even reflection normally introduces a jump in the normal derivative
of A. We require Lipschitz regularity, not C^1 regularity. The reflected
metric and coefficient need not equal the natural metric of (2.1) at
negative signed s. In particular V is not asserted to be a Euclidean
harmonic extension through the original curved boundary.

Because v(y,t,0)=0 identically, all its tangential first derivatives
on s=0 are zero. Its odd extension has continuous tangential first
derivatives (both traces zero) and continuous normal first derivative
(both traces v_s(y,t,0)). Thus V is C^1 across s=0. The one-sided second
derivatives are bounded on smaller closed boxes; continuity of the
first derivatives shows that V is locally W^{2,infinity}, in particular
H^1, across the interface. No all-jets assumption was used for this
regularity assertion.

Here is also a weak verification that the reflection creates no source
supported on s=0. Let S(y,t,s)=(y,t,-s). Property (2.4) implies
A(Sz)=S A(z) S, identifying S with its diagonal orthogonal matrix.
For a compactly supported smooth test function phi in the full ball,
change variables by S in the lower half-ball to get

    integral_full A grad V dot grad phi
      = integral_{s>0} A_+ grad v dot grad[phi-phi o S]=0.  (3.3)

The bracket has zero trace on s=0 and vanishes at the remaining boundary
of its support, so it is an admissible Dirichlet test for (2.3). Equivalently,
the upper and lower normal fluxes, expressed with the same coordinate
orientation, both equal J v_s on the interface. This proves

    div(A grad V)=0                                   (3.4)

in distributions throughout a full ball, with no interface delta term.
V has nonzero germ because its upper restriction does.

## 4. Complete frequency estimate for this reflected solution

The following argument is in R^m, with m=4 in our application. It uses
only (3.2), (3.4), and the C^1, piecewise smooth, W^{2,infinity}
regularity just proved. Thus integrations below can either be carried
out on the two half-balls and added, or interpreted in weak form.
Interface fluxes cancel by continuity. This avoids importing a regularity
or approximation theorem for arbitrary rough weak solutions.

For z!=0 put r=|z|, eta=z/r, and define

    mu=eta dot A eta,           Z=A z/mu,
    Q=grad V dot A grad V,
    q=A grad V dot eta,
    H(r)=integral_{partial B_r} mu V^2,
    D(r)=integral_{B_r} Q.                           (4.1)

The ellipticity bounds give lambda<=mu<=lambda^(-1). From (3.2),
using |grad eta|<=C/r, we get, almost everywhere off the origin,

    mu=1+O(r),       |grad mu|<=C,
    Z=z+O(r^2),      DZ=I+O(r),      div Z=m+O(r).    (4.2)

For example, differentiate mu=1+eta dot(A-I)eta. Derivatives of eta
are multiplied by A-I=O(r), so no 1/r singularity remains. The same
calculation gives (4.2) for Z. All constants in this section depend only
on the finite local coefficient bounds, dimension and ellipticity.

First, H(r)>0 for all sufficiently small r. Otherwise continuity and
mu>0 imply V=0 on partial B_r. Testing (3.4) by V in B_r then gives
D(r)=0 and hence V=0 in B_r, contrary to its nonzero germ. This uses
the elementary zero-Dirichlet energy identity, not unique continuation.
Similarly D(r)>0: if its gradient vanished in B_r, V would be constant,
and its oddness and zero interface trace force that constant to be zero.
The same Dirichlet identity, without a zero sphere trace, gives

    D(r)=integral_{partial B_r} V q.                 (4.3)

### 4.1. Differentiating the height

On the sphere let T=A eta-mu eta. This is tangential. From (3.2),

    |T|<=Cr,       |div_{partial B_r} T|<=C.         (4.4)

To check the second bound, differentiate
T=(A-I)eta-[eta dot(A-I)eta]eta along the sphere. Derivatives of A
are bounded; derivatives of eta cost 1/r and are multiplied by A-I=O(r).
The tangential vector field is continuous and piecewise Lipschitz,
so its weak surface divergence has no additional interface measure.

Differentiate the sphere integral for H and use
mu V_r=q-T dot grad_{partial B_r}V. Surface integration by parts on
the full sphere, which has no boundary, yields

    H'(r)=(m-1)H(r)/r + 2 integral_{partial B_r} Vq
          + integral_{partial B_r}
              [partial_r mu+div_{partial B_r}T] V^2
         =(m-1)H(r)/r+2D(r)+E_H(r),
    |E_H(r)|<=C H(r).                               (4.5)

The derivative and identities hold for almost every r and H is locally
absolutely continuous for r>0. The lower ellipticity bound on mu was
used to absorb the unweighted integral of V^2 into H.

### 4.2. The Rellich identity in Euclidean coordinates

Use indices i,j,l and summation convention, write A=(a_ij), and let
V_i=partial_i V. Applying the product rule and (3.4) gives

    div[Q Z-2(Z dot grad V)A grad V]
      =(div Z)Q + Z_l (partial_l a_ij)V_i V_j
        -2(partial_i Z_l)V_l a_ij V_j.              (4.6)

The Hessian terms cancel by the symmetry of A: the term
2 Z_l a_ij V_i V_jl from Z dot grad Q cancels the differentiated
Hessian part of the second vector field. The remaining would-be term
-2(Z dot grad V) div(A grad V) is zero. Thus (4.6) is an identity,
not a quoted Rellich estimate.

By (4.2), its right side is

    (m-2)Q+E(z),          |E(z)|<=C|z| Q.            (4.7)

Indeed div Z contributes m Q+O(r)Q, DZ=I+O(r) contributes
-2Q+O(r)Q, and |Z||grad A||grad V|^2<=Cr Q by ellipticity.
On partial B_r, the definitions give exactly

    Z dot eta=r,        Z dot grad V=r q/mu.

Integrate (4.6) over B_r and use D'(r)=integral_{partial B_r}Q:

    r D'(r)-2r integral_{partial B_r} q^2/mu
       =(m-2)D(r)+integral_{B_r}E,

so

    D'(r)=(m-2)D(r)/r
           +2 integral_{partial B_r}q^2/mu+E_D(r),
    |E_D(r)|<=C D(r).                               (4.8)

There is no point mass at the origin: the vector fields in (4.6) are
locally Lipschitz, or one can remove B_epsilon and let epsilon decrease
to zero, using Z=O(|z|) and bounded first derivatives of V. At the
reflection interface, the vector field in (4.6) is continuous because
A, Z and grad V are continuous, so its interface contributions cancel.

### 4.3. Finite frequency and the polynomial lower bound

Set N(r)=rD(r)/H(r). It is positive, finite and locally absolutely
continuous on (0,R]. Combining (4.5) and (4.8) gives

    N'(r)= (2r/H(r))
             [integral_{partial B_r} q^2/mu-D(r)^2/H(r)]
            + E_N(r),
    |E_N(r)|<=C N(r).                               (4.9)

Weighted Cauchy--Schwarz and (4.3) imply

    D(r)^2 <= [integral mu V^2][integral q^2/mu].

Thus N'(r)>=-C N(r), and exp(Cr)N(r) is nondecreasing. In particular,
for any fixed sufficiently small R and every 0<r<=R,

    N(r)<=exp(CR)N(R)=:M<infinity.                  (4.10)

Divide (4.5) by H(r) and integrate its upper bound from r to R:

    log H(R)-log H(r)
       <=(m-1+2M)log(R/r)+C(R-r).

Exponentiation proves

    H(r)>=exp(-CR)H(R)(r/R)^(m-1+2M).              (4.11)

All steps are valid with almost-everywhere derivatives because the
functions involved are absolutely continuous on every [r,R], r>0.
The resulting inequalities extend to every such radius by continuity.
This proves the precise strong-unique-continuation estimate needed here
for the reflected class. It is not an assertion that every function with
a merely bounded measurable elliptic coefficient has this property.

## 5. Contradiction with all boundary jets zero

Suppose every one-sided Cartesian derivative of u at p is zero. The same
holds for a. Derivatives of exp(kt)a and the chain rule in the smooth
coordinate map show that every one-sided derivative of v at z=0 is zero.
For each integer j, Taylor's theorem along the segment tau z, 0<=tau<=1,
inside the closed positive half-box gives

    |v(z)|<=C_j |z|^j  for s>=0 near zero.          (5.1)

This Taylor argument uses only smoothness up to the boundary and bounded
derivatives on a smaller closed half-box; it does not require an analytic
boundary or a smooth extension of the solution to its other side. Odd
reflection preserves the value bound, so |V(z)|<=C_j|z|^j on the full
ball. Boundedness of mu therefore yields

    H(r)<=C'_j r^(m-1+2j).                          (5.2)

Choose an integer j>M. Inequalities (4.11) and (5.2), divided by
r^(m-1+2M), give a fixed positive number bounded by a constant times
r^(2(j-M)), which tends to zero. This contradiction proves that some
finite jet of u is nonzero at p.

## 6. Exact standard-source interface, and what is not imported

The primary standard source checked is Carlos Kenig and Zihui Zhao,
*Boundary unique continuation on C^1-Dini domains and the size of the
singular set*, arXiv:2102.07281v1 (15 February 2021), printed pp. 10--18,
Section 3, Proposition 3.10 and Corollary 3.28.

The source works with a real symmetric elliptic A, A(0)=I,
|A(X)-I|<=theta(|X|), |grad A(X)|<=theta(|X|)/|X|, and a Dini
integral of theta(r)/r. At a boundary it also assumes
<A(X)X,n_Omega(X)> >= 0, along with zero boundary trace.
Here theta(r)=Cr suffices. If one applies that proposition directly to
v in the upper coordinate half-space, its boundary sign condition is
exactly zero because s=0 and A has no tangential-normal cross entries.
All coefficient and boundary hypotheses are therefore checked explicitly.

Their Euclidean height in (3.14) uses the same radial coefficient called
mu here (called tilde-eta there). Their (3.31) is the logarithmic height
identity; (3.30) bounds the ratio of normalized heights from above and
therefore bounds the smaller-radius height from below. This is the
direction needed to exclude infinite-order vanishing. An upper bound
on small-radius height alone would not do so. The finite reference
frequency is supplied here by H(R)>0 and smoothness, not posited as an
extra quantitative hypothesis.

The complete proof of Proposition 3.10, including the source's Rellich
identity derivation, and the complete proof of Corollary 3.28 were read.
Sections 2 and 4 were consulted for precise domain and reduction context.
The source's special metric construction cites Aronszajn--Krzywicki--Szarski;
its proof was not separately read here and is not an unexamined dependency
of Sections 2--5 above, which instead derive the needed Euclidean identity
directly. The source's rigidity Corollary 3.26 and its equality-case
claims are unnecessary and not used. No assertion about a nonzero normal
derivative at every boundary point is borrowed from them.

The more general Dini-boundary reduction of their Section 4 is likewise
unneeded for this C-infinity normal-coordinate argument. No theorem
about intersecting analytic planes or an inverse scattering uniqueness
result from Cao--Diao--Liu--Zou is used.

## 7. Exact limitations and simple checks on overstatements

First, a disconnected solution set can carry u=0 on one component and
a nonzero Helmholtz solution on another. Every jet at a boundary point
of the zero component is then zero. Thus nontriviality must refer to
the incident component or local germ, as in the statement.

Second, for k!=0 the explicit real solution

    u(x_1,x_2,x_3)=x_1 sin(k x_3),       x_3>0,

is smooth, nonzero, solves (Delta+k^2)u=0, and vanishes on the whole
plane x_3=0. At the origin its normal first derivative is zero but
partial_1 partial_3 u=k!=0. For k=0, x_1 x_3 has the same role.
Thus finite order is not order one, even on a flat boundary.

Finally, the reflected PDE has Lipschitz variable coefficients. It is
not a Euclidean continuation across an arbitrary smooth physical wall.
Nothing in this proof matches jets belonging to different solutions or
different domains, constrains an intersection angle, or upgrades a
restricted geometry argument to the original complete obstacle class.
