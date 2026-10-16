# A causal obstruction to a global mixed-problem shortcut

AUTHOR_RESEARCH. This checks a specific attempted globalization of packet005. It neither disproves T_QN nor obstructs analytic continuation along the escape curve. No fresh acceptance is claimed.

## Statement and exact role

In adapted real coordinates put

    W(x,s,T)=x^2+s^2-T^2+x^4+(s^4-6s^2T^2+T^4)/2-1,
    chi=|grad_(x,s) W|^2-W_T^2.

Let M={W=0}. On chi>0 this is a timelike wall for the Wick equation partial_T^2-Delta_(x,s)-kappa^2. At Y_M(Z)=(Z,b,b), b^4=(Z^4+Z^2-1)/2, packet005 gives chi>=12. If Z>=9/4, the backward cone of Y_M(Z) has its T=0 disk disjoint from the real K. Nevertheless a backward timelike path constrained to the wall cannot reach T=0 while remaining in chi>0. The canonical minimal-speed tangent path must approach chi=0 at a strictly positive time.

This tests the claim that the local wall construction of005 can be paid everywhere by one backward timelike wall evolution from the original real slice. That claim fails geometrically. The escape curve itself remains noncharacteristic, and is not asserted to encounter chi=0.

## Proof

The displayed wall derivatives are

    W_x=2x+4x^3,
    W_s=2s+2s^3-6sT^2,
    W_T=-2T-6s^2T+2T^3.

On chi>0 define a tangent evolution, parametrized by T, by

    dX/dT=-W_T grad_X W/|grad_X W|^2,       X=(x,s).       (G1)

The denominator is positive. Along a solution, dW/dT=0, and

    |dX/dT|=|W_T|/|grad_X W|<1.                         (G2)

Start at (X_1,T_1)=((Z,b),b). Take its maximal backward solution in chi>0 with T>=0. If its lower time is T_*, (G2) gives

    |X(T)-X_1|<=T_1-T.

In particular X(T) has a finite limit X_* as T decreases to T_*: the same bound between any two times makes it Lipschitz. If T_*=0, continuity gives W(X_*,0)=0, so X_* lies in the real section of Gamma_K and |X_*|<1. But

    |X_*|>=sqrt(Z^2+b^2)-b>4Z/9>=1,

using b/Z<89/100 and sqrt(1+(89/100)^2)+89/100<9/4. This is impossible. Therefore T_*>0. If chi(X_*,T_*)>0, the vector field in (G1) is smooth in a neighborhood of that point and its ordinary local solution extends the path further backwards, contrary to maximality. Since chi>0 on the path, continuity now gives chi(X_*,T_*)=0.

There is no singular point of M at which the whole gradient disappears. Indeed the original complex quartic has partial derivatives 2y_j(1+2y_j^2). At a critical point each y_j is 0 or satisfies y_j^2=-1/2; each y_j^4+y_j^2 is consequently 0 or -1/4. Their sum cannot equal 1. The invertible adapted/Wick coordinate changes preserve this fact. Thus the endpoint is characteristic wall geometry, not an algebraic singularity of the quartic.

Only the bounded-speed real ODE uses the compact cone in this proof. This proves the existence of a characteristic endpoint of that ODE; it supplies no analytic source arrival, source bound, or actual solution at that endpoint.

## Interpretation and first unsupported implication

The target may lie in the same connected timelike portion of M as the real starting wall, yet outside the causal reach of the real boundary section. Connectedness does not give a past-directed timelike path to the prescribed real data. Along the escape curve, ds/dT=1 and dx/dT=1/b', so its spatial speed is sqrt(1+(1/b')^2)>1 wherever b' is finite: it is a spacelike progression along a timelike wall.

Thus an attempt to identify the absolute actual correction with a single globally propagated zero-boundary Wick solution must still pay data/continuation at the characteristic horizon. It cannot use finite propagation alone to select the post005 holomorphic germ. This statement does not exclude a complex path, a different paid source transport, or a genuinely data-dependent cancellation at that horizon.

First unproved arrow remains the actual005 germ -> a paid full holomorphic successor source representation controlling the common absolute C correction. The present calculation diagnoses one proposed shortcut; it does not replace that arrow with a claim of impossibility.

## Dependencies and reproduction

Dependencies: explicit adapted quartic and escape curve of packet005; b/Z<89/100 from packet002; elementary differentiation and local ODE existence in a smooth vector field. No external theorem, floating-point optimization, arbitrary density, or independent source loading is used. Reproduce by substituting the displayed derivatives into dW/dT and the speed calculation, then applying the elementary endpoint argument above.
