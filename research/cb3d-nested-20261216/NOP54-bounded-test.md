# NOP54-7. Why bounded geometric models still pay the isolated real signatures

The contour and moment arguments NOP54-1,2,4 and the purely geometric part of NOP54-5 remain consistent even when the inverse ordinary marks are bounded, the corona has finite expansion, and two genuine analytic *geometric* ovals must be measured independently. The following check uses N68. It is not a scattering example.

Take two of the proper annuli there, with separated large $L_j$, and in each use
\[
 X=\exp(-f(\zeta)),\qquad Y=\exp(-f(-\zeta)),\qquad
                   \psi(X)=1/X
\]
after the indicated paired rotations of its coordinates. These give $Y=\bar X$ on the middle line. The ordinary angular supports can be chosen disjoint for the two annuli, because the data bumps are disjoint with a fixed margin and the angle at the left boundary is a small perturbation of the identity up to reversal. Both projections of each annulus are bounded away from zero by continuity of $f$ on its closed strip modulo periods. The middle ovals give disjoint nested regular curves, and the missing continuum of this disk chart is the closed unit disk.

Here are the precise expansion and count checks. Write $u(s,t)=\Re f(s+it)$, so $u$ is even in $t$. On the left open half strip $-L<s<0$,
\[
                   u(-s,-t)-u(s,t)>0 .
\]
Indeed this is harmonic, zero at $s=0$ and equal to $2Lg(t)\ge0$ at $s=-L$, with positive somewhere there. On $-L<s<-L/2$ it is bounded below by $c(s+L)$ by comparison to the positive minimum at $-L/2$ and the zero lower bound at $-L$. The input height $u(s,t)$ is at most $C(s+L)$ there by smoothness. Thus the strict expansion holds with a fixed factor greater than one over the outer input collar, including near the endpoints of ordinary arcs. On the right half it is the opposite projection that is active. There are no extra ties. The $X$ projection near the left boundary is single-valuedly invertible over a full outer input collar by its nonvanishing derivative and boundary diffeomorphism. In this case $f$ even extends through that boundary by its series. Compactness keeps the remaining portion of the left half away from the outer input collar. Hence exactly one active label per annulus occurs there and the total degree is two.

The formulas for the translated Green kernel and the fixed angular moments now apply geometrically, with bounded ordinary arguments and all inverse moments. One can take $H=1$ for the geometric exponential tests, since no physical position on these annuli is unbounded. Choose either oval, a regular ratio point beyond the omitted radial extent and its filter in NOP54-4. The ordinary terminal expression of NOP54-5 with $\epsilon=0$ has the same strictly positive leading coefficient for the selected radius. In fact (2) of NOP54-4 is a direct contour calculation on these annuli. Likewise (4) of NOP54-6 holds for any polynomials serving as holomorphic probes. No estimates of field singularities are needed in this bounded case.

This rules out deriving a contradiction just from bounded inverse-output moments, the symmetry and support of the contour law, or positivity of its isolated real values. The models do **not** supply true $W_\pm,S_\pm$, their fixed unit plane zeros or the derivative identities of NOP54-3. In the genuine case it is necessary to constrain their allowed ordinary values as functions of the same input, beyond the fact of analytic sampling on a prescribed graph.
