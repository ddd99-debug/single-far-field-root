# Exact physical countertest to angular-density regularization

AUTHOR_RESEARCH. AUXILIARY INCIDENCE ONLY. Original fixed single-plane problem remains UNRESOLVED.

## Attempted bridge and why this test is relevant

An actual distinct equal-data pair, at fixed geometry, maps every ambiguous entire incidence injectively into a finite-dimensional bounded Dirichlet eigenspace. A tempting repair is to assert that this finite-dimensional ambiguity space necessarily has smooth or L2 angular densities, excluding the original plane's Dirac angular density. Finite dimensionality alone does not imply that. The following exact physical construction shows that the unrestricted regularization assertion is false even for bounded one-sided real-analytic obstacles with connected exteriors. It does not refute a lemma specifically using one unit traveling plane.

## Completely specified auxiliary incidence

Let n=1000000, mu_j=-1+(2j-1)/n for 1<=j<=n, and phi_l=(2l-1)pi/n for 1<=l<=n. Put

    theta_jl=(sqrt(1-mu_j^2)cos(phi_l),
              sqrt(1-mu_j^2)sin(phi_l),mu_j),
    h(x)=n^(-2) sum_(j,l=1)^n cos(k theta_jl.x).

This is an EXACT finite sum (n^2 cosine terms), not a truncated approximation asserted equal to a plane or to a scattering solution. Every theta_jl has length one; h is real analytic, real valued and solves (Delta+k^2)h=0 on all R3. Its angular distribution is the finite atomic measure (2n^2)^(-1)sum(delta_theta_jl+delta_-theta_jl). It is not an L2 density: it has nonzero atoms. Repetitions of a direction add positive mass and cannot cancel. Also h(0)=1, so h is not zero.

Nor can the SAME h have an alternative L2-density representation: equality of two sphere-supported finite-measure representations gives, by differentiating at x=0, equality of all polynomial moments. Polynomials restricted to the compact sphere are uniformly dense in continuous functions (they contain constants, separate points, and form a conjugation-closed algebra). Hence the measures agree. A nonzero positive atomic measure cannot equal an absolutely continuous L2 density times area measure.

The comparison j0(k|x|)=sin(k|x|)/(k|x|) is the uniform spherical average of these cosines. It is used only to prove exact zero-wall existence for h.

## Uniform exact quadrature estimates

Parametrize S2 by theta(mu,phi)=(sqrt(1-mu^2)cos(phi),sqrt(1-mu^2)sin(phi),mu), with area element dmu dphi. On a midpoint rectangle, |mu-mu_j|<=1/n and |phi-phi_l|<=pi/n. The elementary inequality |sqrt(a)-sqrt(b)|<=sqrt(|a-b|) gives

    |theta(mu,phi)-theta_jl| <= sqrt(2/n)+(1+pi)/n = delta_n.

For |x|<=R,

    |cos(k theta.x)-cos(k theta_jl.x)|<=kR delta_n,
    |grad cos(k theta.x)-grad cos(k theta_jl.x)|
         <=k(1+kR)delta_n.

Integrating each rectangle and averaging proves these same bounds for h-j0 and its gradient. The exact rational checks in atomic_incidence_exact_bounds.py establish delta_n<1/500, using 3<pi<22/7. Take kR=2pi+1/10<13/2. Then

    sup |h-j0| <13/1000,
    sup |grad h-grad j0| <(3/200)k.                              (1)

The script uses fractions only; it neither sums the large exact finite expression nor solves a numerical scattering problem.

## Two exact complete analytic zero walls

For m=1,2 consider the closed radial strip |kr-mpi|<=1/10. At its two endpoints j0 has opposite signs and absolute value at least

    (1/10-(1/10)^3/6)/(2pi+1/10) >13/1000.                     (2)

Throughout each strip, j0' with respect to kr has constant sign (-1)^m and absolute value >1/8. Indeed writing kr=mpi+t, |t|<=1/10, its numerator kr cos(kr)-sin(kr), after multiplying by (-1)^m, is at least

    (3m-1/10)(1-(1/10)^2/2)-1/10,

and its denominator is at most (22m/7+1/10)^2. Both rational ratios exceed 1/8, as the exact script checks. From (1), every function r -> h(r omega) has the same strict derivative sign in its strip. From (1)-(2) it has opposite endpoint signs. Therefore it has exactly one root rho_m(omega) in the open strip.

The radial derivative at every root is nonzero. The real-analytic implicit-function theorem gives a real-analytic rho_m locally on S2; uniqueness on each ray glues these local functions globally. Thus

    Sigma_m={rho_m(omega)omega : omega in S2}

is an embedded, complete, regular real-analytic surface. Its positive radial function defines the bounded one-sided real-analytic open obstacle

    D_m={r omega:0<=r<rho_m(omega)}.

This notation includes the origin. It is open there because rho_m is bounded below by (mpi-1/10)/k. Each exterior is connected, since every exterior point can move outward along its ray and then on a common large sphere. The two disjoint root strips imply closure(D_1) subset D_2 and D_1 != D_2. No contact, degeneracy or diagonal limit occurs.

## Exact physical scattering for the auxiliary incidence

For BOTH obstacles, take total field U_m=h on the actual exterior and scattered field s_m=0. This solves Helmholtz, vanishes on the ENTIRE respective wall by construction, and its scattered part satisfies the outgoing condition. Exterior Dirichlet uniqueness makes this the physical solution. Both complete complex far fields are exactly zero.

Consequently a genuine smooth physical ambiguity space can contain finite atomic angular measures, despite the finite-dimensional Dirichlet eigenspace reduction. Any claim that its members must all have L2 or smooth angular densities is false without a further hypothesis.

## Exact scope and failed terminal return

The constructed incidence is real and uses many antipodal plane directions. The original incidence is one complex traveling plane exp(ikd.x), nowhere zero. Replacing h by that plane destroys the two whole zero-wall equations; (1)-(2) establish no such replacement. This construction therefore is NOT alternative B and supplies no original equal-data pair. Its purpose is a physical hostile test of one proposed regularity bridge.

The additional hypothesis needed to separate the original plane from this countertest is a SINGLE-ATOM traveling-wave rigidity, not mere finite-dimensionality, smooth obstacle regularity, or a claim that singular angular densities are prohibited.

## Reproducibility and dependencies

Run atomic_incidence_exact_bounds.py with the permitted installed interpreter. The mathematical construction is given by the exact finite sum and unique root definitions above; rational output verifies the analytic majorants, not a finite-mode approximation to the original problem. Dependencies are the sphere integral, elementary trigonometric bounds, analytic implicit-function theorem, and the complete exterior uniqueness proof carried in C081 F3/C084 Part II. No imported theorem verdict is a premise.
