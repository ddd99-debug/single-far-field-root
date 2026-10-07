# Source-specific equatorial sign and exclusion at K=40

Fix k>0 and a unit vector d in R3. Keep p(x)=exp(ik d.x) with coefficient
one and R=40/k. Let j_l,y_l be the spherical Bessel and Neumann functions,
h_l^(1)=j_l+i y_l, and P_l the Legendre polynomials with P_l(1)=1.
Define, for r=|x|>0 and mu=d.x/r, the complete punctured continuation

    U_R(r,mu)=sum_(l>=0)(2l+1)i^l
       [j_l(kr)-j_l(40)h_l^(1)(kr)/h_l^(1)(40)]P_l(mu).

This series and all derivatives converge on compact subsets of R3\{0}.
On r>R it is the actual sound-soft total field of B_R under p; inside
the ball it denotes only the separately constructed mathematical continuation.

For every 0<r<R,

    Im U_R(r,0)>0.

Consequently no bounded open E with0 in E and closure(E) compactly
contained in B_R can satisfy U_R=0 at every point of boundary(E).
In particular there is no smooth embedded ball interior satisfying the
fixed T003 inner-zero-wall target. No star-shapedness, nonsingularity
of axial zeros, or spherical shape of E is assumed.

For a smooth E with connected own exterior, the complete-zero-wall
condition is equivalent to equality of its actual full complex far field
with that of B_R under the same p, within the stated containment and
enclosure hypotheses. Hence that same-data inner competitor is excluded.

Scope: this is a fixed-source K=40 decision only. It is not uniqueness
for all SC/CB obstacles or for other kR, nor a claim of worldwide novelty.
Evidence: complete AUTHOR computer-assisted proof using exact integer
interval arithmetic and analytical infinite-tail/endpoint arguments.
Independent nonauthor review and the existing verifier have NOT been run
by this author. No previous acceptance is inherited.
