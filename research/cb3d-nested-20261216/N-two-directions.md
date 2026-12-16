# N339. The genuine two-direction profile has no gapped annular parametrization

Use the setting and notation of N333 and N335. We prove that **every** limiting trace $\mathcal F$ in N333 is constant. Thus in the fixed finite-ratio situation in that note, on the axial ray
\[
     x F_B'(x)\to0,\qquad \sqrt{x}f(x)\to0,
 \qquad \sup_{\lambda\in I}|F_B(\lambda x)-F_B(x)|\to0
\]
for any compact $I\subset(0,\infty)$. This is a slow variation assertion in the additive sense. It does not assert convergence to one terminal value.

The argument works more generally for a common nonconstant curve germ of a Laurent pair of N335 and a profile on a connected Riemann surface having the two actual signed planes and the remainder bounds of N323 (1) on a double exterior. In comparing the two maps first undo all fixed changes of origin and common normalizing factors. Their nonaffineness and the gaps are unchanged. We write $F$ for the annular pair in this proof.

## 1. A bridge in the exterior of the profile

On a sector covering the upper half of the far exterior, use
\[
 P_\pm(t)=s\sqrt{t-a_*}\exp(\pm h(t+a_*)),\qquad
 \Gamma_\pm(t)=P_\pm(t)+f_\pm(t),\qquad
 \log^+|f_\pm(t)|=O(\sqrt{|t|}).
\]
The errors extend on the double exterior with the same bounds. Fix any $M>0$. There is a path in $|\Gamma|>M$ from the far positive to the far negative sector on this determination. On the right and left sectors $|\arg(\pm t)|<\pi/4$ the norm tends uniformly to infinity and the projective derivative tends to the first and second coordinate lines respectively. This follows by Cauchy on the errors and differentiation of the planes.

To see the path assertion, take a large $R$ and a horizontal strip of fixed length in the vertical direction near $\Im t=R$. We need only control $|\Re t|\le K\sqrt R$ there, for a sufficiently large fixed $K$, since outside, up to $|\Re t|=2R$, one exponential dominates. We may choose a closed interval of heights of any prescribed fixed length inside $[.97R,1.03R]$ on which
\[
        |f_\pm'/f_\pm|=o(1)\quad (|\Re t|\le K\sqrt R)                \tag{1}
\]
for the nonidentically zero errors, with no zeros in the indicated boxes. Here and below $R$ can tend to infinity.

Here are the estimates. Each nonzero error has some point within $R/40$ of $iR$ where $\log|f|\ge-C\sqrt R$, with possibly different centers for the two errors. Otherwise the two constants argument on a scaled annulus on the double cover as in N335 §1 makes the circular log mean at radius $R$ less than $-\sqrt R$ for $C$ sufficiently large, contradicting the lower affine bound in log radius. Center a disk of radius $R/2$ at that point. Jensen gives $O(\sqrt R)$ zeros up to radius $R/3$. Use a disk of radius between $R/4$ and $R/3$ avoiding zeros on its boundary. Divide by its finite Blaschke product. The resulting logarithmic modulus is harmonic, bounded above by $O(\sqrt R)$ and below at the center by $-O(\sqrt R)$. The gradient bound by Harnack in the half disk is $O(R^{-1/2})$. The reflected poles in the logarithmic derivatives of the factors have the same total bound there. Hence one need only bound $\sum_j 1/|t-t_j|$ for the two zero lists. The integral in the height interval of $\sum_j(1+|y-\Im t_j|)^{-1}$ is $O(\sqrt R\log R)$. Choose a height in its middle half with this sum $o(1)$, so all distances in the height coordinate tend to infinity there and (1) holds also on each fixed-length interval centered there. The boxes in question are inside both half disks for large $R$.

If at some height and some $x=\Re t\ge0$ both entries are bounded by $M$, the right-hand error is nonzero and
\[
           \log|f_+/P_+|=O(R^{-1/2}),\qquad
           \arg(f_+/P_+)=\pi+O(R^{-1/2})\pmod {2\pi}.
\]
The exponent involving $a_*$ is fixed. Enlarge $K$ with a fixed margin for the confinement. By (1) the real logarithm has $x$ derivative $-h+o(1)$ and $y$ derivative $o(1)$. Thus if the event occurs at all, its zero line $x=x_+(y)$ is defined throughout the chosen height interval (allow a bounded incursion to $x<0$), with slope $o(1)$, and the event lies within $O(R^{-1/2})$ of it. Along the zero line the argument has derivative $-h+o(1)$. Thus the exceptional heights have total length $O(R^{-1/2})$ in this fixed interval. If the error vanishes identically there is no such event. The negative side uses $f_-,P_-$ in exactly the same calculation, with derivative signs reversed. At some common good height the entire horizontal segment from $-2R$ to $2R$ therefore lies in $|\Gamma|>M$. This proves the path assertion. It uses the actual order gap between the incident exponential and the two scattered errors.

## 2. Continuing the germ towards both growing directions

Suppose $\mathcal F$ is nonconstant. Use N335. The inclusion in the compact profile curves gives an open coincidence germ
\[
                             \Gamma(t)=F(z).                         \tag{2}
\]
Indeed at a regular value of the profile arc away from the finitely many exceptional image points, the arc through a short nonconstant interval lies in one regular complex graph. Use the identity theorem there, and choose a regular parameter for that graph on the given profile. We use a fixed turn, allowing analytic continuation on the two-turn surface. Both projections of a nonconstant germ are nonconstant. Neither pair has an affine relation by N335.

From this germ $z$ can be continued along every path of ordinary profile parameters $t$ avoiding a countable set, starting at a generic nearby point. Exclude zeros of $\Gamma'$, points where its projective derivative equals either of the at most two rough-end lines in N337, and points whose images are critical values $F(z)$ of the annular map ($F'(z)=0$). These sets are countable by nonaffineness and the isolated-zero theorem. Interior regular continuation is just inversion of a noncritical coordinate and the identity theorem in the other. If at a putative first obstruction there is any subsequence with $z$ tending to an interior point, the local inverse through it supplies continuation. More explicitly, a whole small $t$ disk at the obstruction admits that local coordinate inverse. At a sufficiently late entrance of the path into its chart the other coordinate equality already holds as a germ, so holds on the disk. Uniqueness continues the whole remaining segment in this chart.

The only other possibility is escape in modulus to a single annular end. On a rough end the projective derivative $[F'(z)]$ along the path would tend to $[\Gamma'(t_*)]$ at that ordinary terminal $t_*$, forbidden by N337 and the exclusion list. On a nonrough end take a subsequence tending to one boundary point. By continuity there $F$ takes values in the domain of a regular defining function for the curve $\Gamma$ near $t_*$. This defining function of $F$ vanishes on a nonempty open part of the inner neighborhood, by (2) and regularity of both projections there. It vanishes throughout a smaller connected half-neighborhood by the identity theorem. N337 §§2–3 forbid it. This proves the continuation assertion, including when the path winds infinitely in the annular coordinate.

Take $M>\max_{|z|=1}|F(z)|$. Go first to the far positive sector, and from one and the same continued germ there run two paths, one to positive infinity in that sector and the other across the bridge in §1 to the negative sector and then to infinity there. After the common start both remain in $|\Gamma|>M$. All paths can avoid the countable exceptional set: connect by polygonal detours in coordinate disks in the specified open sets, and choose generic rays at infinity. Both $z$ paths must therefore remain on the **same** side of the unit circle. They must escape to that end since $|\Gamma|\to\infty$. A continuous finite end is excluded. At a rough end N337 would give one common limiting line. But $[F']=[\Gamma']$ on the regular lifts, and §1 gives two distinct limiting lines. This is the desired contradiction.

The stated consequences follow by taking arbitrary normal subsequences and using differentiation and (3) of N333. No hypothesis on the speed of movement of the compact companion on the real ray is needed. Mixed incidences need not have the two exponential directions and the sublinear error used in §1. This does not yet exclude a constant scaled trace, an infinite or variable scaling ratio, or a general collar without the stated compact companion.
