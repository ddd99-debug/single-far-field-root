# Actual states and exact countertests

## Inspected actual seed

The explicit state is k=1, d=e3, t=0, z=0, A=B_a, B=B_b with

    T*=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+T*), b=a+2pi,
    phi_l=j_l(r)y_l(a)-y_l(r)j_l(a),
    U0=exp(i chi)(phi0+zeta phi3 P3), zeta=u+i/10,
    q0=exp(i chi)(-iH0(a)j0-i zeta H3(a)j3 P3),
    s0=exp(i chi)(i j0(a)H0+i zeta j3(a)H3 P3).

Both materials are balls, strictly separated and nested; both exteriors are connected. The common accessible exterior is R3 minus the closed outer ball, and the intervening shell is fluid for the smaller obstacle. The outgoing s0 is defined throughout the smaller exterior; it is never evaluated in an opponent solid as if that were its physical fluid. U0 has both complete zero walls. This is auxiliary incidence.

The identities phi0(b)=phi3(b)=0 follow by the exact recurrences in infinite_inverse.tex, using b-a=2pi and 2T*^2+15T*+75-20pi^2=0. The inner normal is exp(i chi)gamma(1+zeta P3), gamma=-a^-2; the outer one is exp(i chi)(alpha+beta zeta P3), alpha=-(ab)^-1, beta=-(b^2 E3)^-1. No finite certificate is required for these identities.

The previously absent arithmetic payload was staged during this role. Its existence and small-t section implications are recorded in DEPENDENCY_SCOPE.md. No particular positive-t numerical geometry, simple zero or differentiable lambda selection was supplied or invented here. The later statewise expansions are explicitly conditional on actual states and forward bounds.

## Exact exclusion of a purported positive-t concentric-sphere state

Statement: for any fixed finite real z and any positive t, the affine source epsilon q_z+t p cannot have two concentric spherical complete zero walls of arbitrary radii 0<r1<r2 for its actual outgoing inner-sphere solution. The centre of the spheres may be arbitrary. This excludes that proposed subclass, not general ball-like shapes.

Proof: expand the entire incidence about the common sphere centre in ALL regular harmonics j_l(r)Y_lm. If its coefficient is g_lm, outgoing inner-sphere scattering makes the outer trace coefficient

    g_lm [j_l(r2)-H_l(r2)j_l(r1)/H_l(r1)].

The bracket cannot vanish for l(l+1)>r2^2: otherwise the nonzero radial solution phi_l with inner zero would also have outer zero, contradicting the positive energy identity in CHECKPOINT01. Thus a complete outer zero forces g_lm=0 for all sufficiently large l, for every m. The entire incidence is then a finite regular spherical-mode sum about that centre and is O(1/r) on real infinity. But at every fixed finite z, q_z=O(1/r), whereas epsilon q_z+t exp(ix3) has modulus bounded below by t-O(1/r) along infinity. Contradiction.

Every coefficient and every shell radial degree is retained; no simple-eigenvalue assumption occurs. This is also why the exact translated auxiliary balls at t=0 cannot be reused as a positive-t affine state.

## Near-round chart exclusion, including arbitrary real source centre

Fix a harmonic degree N>4 with N(N+1)>b^2. At the round seed the coefficient f_N of Mp is nonzero by the same energy proof. Let F_N(Phi) be this full actual plane-response coefficient after a continuous fixed outer pullback in a sufficiently small analytic geometry neighborhood. Continuity of the actual forward Dirichlet solution gives a neighborhood with |F_N(Phi)|>=|f_N|/2. Suppose the full response to q_z is bounded there by C/(1+|z|), uniformly in u,chi; this follows from the explicit source bound and the bounded full forward map in that old neighborhood.

At every actual zero-control state in this neighborhood,

    t |f_N|/2 <= epsilon C/(1+|z|).                          (D1)

Consequently no actual sequence can remain in that fixed neighborhood and approach t=1. A larger real centre does not help (D1). This is a local geometry-chart exclusion with a nonzero actual forcing coefficient. It neither excludes leaving the chart nor estimates the full cost after leaving it. The neighborhood's size and C are not newly numerically certified here.

## Original normalization

For original fixed k>0 and d, take an orthogonal O with O e3=d and y=k O^T x. The above formulas are in y; physical lengths and normal velocities scale by k^-1. No change of k or of the coefficient-one incident plane is used as a control. No conclusion here constructs an original-plane pair.

First open arrow: complete source-specific geometric solvability and cost on an actual positive-t family beyond the old local chart.
