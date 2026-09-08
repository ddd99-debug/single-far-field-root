# A Frechet inverse countermodel with the actual canonical log-radius tangent

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
This is an exact method countermodel, not a Helmholtz boundary
equation. It shows why holomorphic all-growth composition, a
continuous even lossless right inverse, and realizability of all
finite jets do not by themselves imply a convergent exact family.

## 1. The model and its actual prescribed tangent

Use one of the two radii R=a,b and the exact canonical velocity
f_R of the complete first-order construction. Set

    g(theta)=f_R(theta)/R in O(Q), real on S^2.

The complete earlier proof establishes that K_R is nonzero entire
and gives the exact holomorphic expression

    g(theta)=-[Psi K_R(t)+Psi_minus K_R#(t)]/(R kappa_R),
    Psi=theta_x+i theta_y, Psi_minus=theta_x-i theta_y.

Choose real t_0 in (-1,1) with K_R(t_0)=K!=0, put
s_0^2=1-t_0^2, and use the explicit curve

    theta(z)=((z+s_0^2/z)/2,(z-s_0^2/z)/(2i),t_0), z in C*.

It belongs to Q and contains the real latitude |z|=s_0. On it,

    g(theta(z))=A z+B/z,
    A=-K/(R kappa_R), B=-s_0^2 bar(K)/(R kappa_R),
    C:=AB=s_0^2|K|^2/(R^2 kappa_R^2)>0.                (1.1)

In particular g is nonconstant and unbounded on Q. In the
coordinate w=A z the restriction is exactly w+C/w.

Consider the equation in the all-growth Frechet space O(Q),

    F(epsilon,u)=u-epsilon g exp(u)=0.                 (1.2)

This map is defined and continuous everywhere, and is holomorphic
on every finite-dimensional parameter family, with continuous
iterated differentials, by ordinary compact-open composition.
At (epsilon,u)=(0,0),

    D_u F=Id, partial_epsilon F=-g.                    (1.3)

Thus the linearization has a continuous right inverse with no
seminorm loss at all. Any local differentiable solution would
have u'(0)=g; the radial path R exp(u) would have derivative
R g=f_R, exactly the actual canonical first velocity. The model
has no cokernel that could be blamed for failure of inversion.

The assertion we prove is strong but precisely scoped: for
every sufficiently small nonzero real epsilon, (1.2) has no
solution in O(Q). This is a counterexample to a proposed general
Frechet inverse implication, not a proof of nonexistence for
the physical equation B=0 in the companion PROOF.md.

## 2. No global holomorphic solution, by a forced critical point

Assume first

    0<epsilon<1/(2e sqrt(C)), T=1/(e epsilon)>2sqrt(C).

Suppose u in O(Q) solved (1.2). Its restriction to the curve
(1.1), in the w coordinate, would be a holomorphic function
U on C* satisfying

    U(w) exp(-U(w))=epsilon(w+C/w).                    (2.1)

At w_0=i sqrt(C), the right side is zero, so necessarily U(w_0)=0.
There is no other finite solution of U exp(-U)=0.

For q>=0 choose the following continuous path in C*:

    w(q)=(q+i sqrt(4C-q^2))/2,       0<=q<=2sqrt(C),
    w(q)=(q+sqrt(q^2-4C))/2,         q>=2sqrt(C).        (2.2)

It satisfies w(q)+C/w(q)=q and begins at w_0. For 0<=q<T there
is a unique real r(q) in [0,1) with

    r(q) exp(-r(q))=epsilon q.

It depends continuously on q, starts at zero, and tends to one
as q increases to T. Because the derivative of z exp(-z) at
r(q) is exp(-r(q))(1-r(q))!=0, the local analytic inverse
at each such r(q) is unique. Starting at q=0, continuity and
local inverse uniqueness force

    U(w(q))=r(q), 0<=q<T.                              (2.3)

For detail, the set of q for which equality holds is nonempty,
closed in [0,T), and open there by the local inverse theorem.
At q=2sqrt(C), the inverse path w(q) has its elementary square-root
corner, but U(w(q)) remains continuous, and the same local inverse
uniqueness for U exp(-U) applies. No differentiability of w(q)
at that intermediate point is required.

Let

    w_*=(T+sqrt(T^2-4C))/2>sqrt(C).

Since U is holomorphic at this nonzero finite point, continuity
and (2.3) give U(w_*)=1. Differentiating the actual identity (2.1)
at w_* gives

    exp(-U(w_*))(1-U(w_*)) U'(w_*)
                    =epsilon(1-C/w_*^2).

The left side is zero, but the right side is nonzero. This is
a contradiction. It is a genuine critical-value obstruction
at a point of the domain, not a formal Taylor argument.

If epsilon<0, replace w by -w; the function w+C/w changes sign,
reducing (2.1) to the positive parameter -epsilon case.
Therefore no O(Q) solution exists for

    0<|epsilon|<1/(2e sqrt(C)).                        (2.4)

This proof also shows why choosing a different inverse branch
does not repair the model: the zeros of the actual canonical g
force U=0, which fixes the branch before the critical value is
reached.

## 3. Every finite jet nevertheless exists in the desired angular class

Near z=0 there is a unique analytic scalar solution phi(z) to

    phi=z exp(phi), phi(0)=0.

We derive its coefficients rather than appeal to a merely formal
inverse. Substitute z=w exp(-w) in a sufficiently small coefficient
contour. Then for n>=1,

    [z^n]phi(z)
       =Res_(w=0) w^(-n) exp(nw)(1-w)
       =n^(n-1)/n! =:a_n.                             (3.1)

For n=1 the residue is one. For n>=2, the difference is
n^(n-1)/(n-1)!-n^(n-2)/(n-2)!, which equals the displayed value.
All coefficients a_n are real and positive.

For every fixed N set

    u_N(epsilon,theta)=sum_(n=1)^N a_n epsilon^n g(theta)^n. (3.2)

Each coefficient is holomorphic on all Q and real on S^2.
Since the canonical g has finite azimuthal support and entire
finite-type angular amplitudes, every fixed power g^n also has
finite azimuthal support and A1 spherical coefficients.
Thus every finite jet is in the same kind of angular algebra
used by the actual finite-order construction.

Substitution gives

    F(epsilon,u_N)=O(epsilon^(N+1))                    (3.3)

in every compact-open seminorm. To justify the actual remainder,
F(epsilon,u_N) is a genuine finite-dimensional holomorphic
parameter family with values in O(Q). Its coefficients of
degrees zero through N vanish by (3.1), and scalar Cauchy/Taylor
estimates on each fixed compact subset of Q give (3.3).
No infinite series convergence in O(Q) is presumed.

On a neighborhood of the real sphere, for sufficiently small
real epsilon, phi(epsilon g(theta)) itself is real analytic
and real-valued. This follows by choosing
|epsilon| sup_(S^2)|g|<1/e and then a small complex neighborhood
of S^2 within the scalar inverse domain. Consequently the
model even has a local analytic real-sphere solution and a
positive real radius R exp(u); the obstruction is its demanded
global holomorphic extension, not local smooth solvability.

## 4. Exact failure of a common parameter radius

For the compact seminorm P_M and the coefficient in (3.2),

    P_M(a_n g^n)=a_n [P_M(g)]^n.                       (4.1)

The elementary logarithmic factorial estimate gives
a_n^(1/n)->e: indeed log(n!)/n=log n-1+o(1), obtainable
by bounding the sum of logarithms by its two adjacent integrals.
Therefore the radius of the coefficient series in this seminorm is

    1/(e P_M(g)).                                      (4.2)

Since g is unbounded on Q by (1.1), P_M(g) tends to infinity
along the compact exhaustion. The infimum of the radii (4.2)
is zero. For any fixed nonzero epsilon, some compact seminorm
already has terms that fail to tend to zero. Thus the formal
coefficient series has no nonzero common convergence radius
in O(Q), despite the identity right inverse (1.3) and all the
finite polynomial jets (3.2).

This is consistent with the stronger nonexistence (2.4).
It is not a counterexample to any valid Banach inverse theorem:
O(Q) with its compact-open topology is a Frechet space, and
the hypotheses of an appropriate stronger inverse theorem
have not been established.

## 5. Exact logical use and boundary of the countermodel

The model refutes the implication

    all-growth holomorphic nonlinear map
    + continuous even lossless linear right inverse
    + actual realizability of every finite jet
    => a convergent exact globally holomorphic family.

It uses the actual canonical first log-radius tangent, rather
than replacing that tangent by an unrelated direction.
Nevertheless its nonlinear equation is the explicit scalar
equation (1.2), not the physical Helmholtz boundary equation.
It contains no scattered far field and gives no obstacle-pair
nonexistence conclusion.

For the actual equation, the companion proof separately shows
well-defined all-growth composition, the explicit linear
geometric-scale inverse, exact nonlinear flux removal of the
real cokernel, and failure of the specified open-neighborhood
polynomial tame estimate. Together these are a concrete diagnosis
of the proposed inverse-method bridge. They leave other weighted
scales, a correlated exact solution manifold, and other convergent
constructions undecided. Neither this model nor those estimates
extend the obstacles to epsilon=1 or resolve the original plane
uniqueness Goal.

No numerical experiment, new native verification, installation,
Git/GitHub, Goal/B operation, or recursive worker was used.

