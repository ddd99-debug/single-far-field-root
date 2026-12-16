# N251. Logarithmic flux and simultaneous near sign probabilities

Use the physical one-axis-puncture alternative of N243 with the two signed meridians $\Gamma_1,\Gamma_2$ surrounding zero, in order of inclusion. Take $q,v$ uniform independent in $[n,2n]$ on the common blocks of N245 and NHP38-half. Put
\[
 b=\frac{v-\tfrac12\log n}{q+v-\log n},\qquad
 K=K(q,v),\quad d=\operatorname{cap}K,\quad Z=\Phi^{-1}.
\]
These are the joint filled **short** compactum and exterior parameter of NLG37-low. On its angle circle put $a(\zeta)=1$ if the first short sign is $+$ and $0$ otherwise, with the fixed tie rule. A hit from any fixed exterior point uses the Poisson law of its disk coordinate. Write $\widehat a_m=\int a(e^{it})e^{-imt}dt/(2\pi)$. Set $D_n=1+\log(1/\ell_{3n})=o(\log n)$ for the common sign compacta.

There is a fixed $c_0>0$ such that
\[
 \left\langle|\widehat a_0-b|+
      \max_{1\le m\le c_0\log n/D_n}|\widehat a_m|\right\rangle
                                     =O(n^{-1/6}).                    \tag{1}
\]
Brackets mean the level average. In particular along these blocks the near fraction converges to the linear strip fraction, even for the nonsymmetric ratios $q=sn,\ v=tn$ uniformly on compact subsets of $1<s,t<2$. The thresholds can depend on $n$ there. We explain the uniform conclusion and the loss in rate below.

## Real and transverse tests

Let $h$ be the probability of a positive combined winner for one planar coordinate. It is bounded harmonic in the open region of the strip between the horizontal gates containing the two meridians, outside $K$. For a regular analytic joint chart $u\mapsto(X(u),Y(u))$ in a fixed neighborhood of the physical meridians,
\[
 \left\langle\int |h(X(u))-h(Y(u))|\,dA(u)\right\rangle
                               =O(n^{-1/4}(1+\log n)).                \tag{2}
\]
Here and below shrink charts as necessary, using a fixed finite collection with compact closures on the normalization. The bound follows by the true joint coupling. A mismatch with first short decision and partner of modulus $\le1$ is counted in N249, in either orientation and either sign. The integrated $\log^-$ of the initial separation is bounded since the two holomorphic projections do not coincide identically. For a short decision with partner above 1 use N245 §2 with the cost $C\min(1,(u_j-p_j(y))_+/n)$, where $u_+=q,u_-=v$. This contributes $o(n^{-0.503})$ by NHP38-half. For a first distant decision, the fall to $n/2$ and the safety cutoff cost $o(1/n)$ by N245 §§1–2. Any other mismatch entails an opposite short hit with deficit at least $c n$ at $S$, again covered by NHP38-half. These estimates are from compact starts, using only the Green bounds in those proofs and the true unit plane at distant actual labels.

For the chart assertion use analyticity in the punctured real meridian plane on the physical determination. A smooth regular real meridian in a nontrivial analytic zero set is analytic. Indeed take real analytic Cartesian coordinates tangent and normal to it. Remove a power of the tangential variable if necessary to make the restriction to the transverse axis nontrivial. The resulting function still vanishes on the graph. Weierstrass preparation in the normal variable and the convergent Puiseux expansion of the roots give on each side one convergent series in fractional powers, since the distinct branches are disjoint sufficiently near the point off the transverse axis. Smoothness excludes nonintegral powers and matches all coefficients on the two sides. At a real-axis pole the smooth signed graph is obtained by ordinary reflection of the smooth rotating surface. Thus one has holomorphic parametrizations $X(u)=\gamma(u)$, $Y(u)=\overline{\gamma(\bar u)}$ with real parameter on the oval and nonzero derivatives. Both actual entries vanish along this branch by analytic continuation. At a crossing use this smooth branch on the normalization.

Let $e=e(q,v)$ be a fixed sufficiently large multiple of the sum of the chart integrals in (2). Interior estimates for the harmonic difference there bound its absolute value and its gradient on the real arcs by $e$. Split $h=h_e+h_o$ into the parts even and odd under reflection in the real axis. The real arcs give $|h_o|\le C e$ on both boundaries of the annulus between them. The derivative in the imaginary chart direction, using $i\gamma'$ and $i\bar\gamma'$ on the two projections, gives $|\partial_\nu h_e|\le C e$ there. Thus on a fixed intermediate smooth circuit surrounding the puncture
\[
                               |\nabla h|\le C e.                     \tag{3}
\]
For the odd part use the maximum principle and the interior gradient estimate. For the even part subtract the annular mean, integrate by parts, and apply the trace bound and Poincaré inequality to bound the $L^2$ gradient by $C e$. Interior harmonic estimates give (3). In particular the logarithmic coefficient of $h$ is $O(e)$, by integrating the normal derivative on that circuit. This step uses both real walls and the complex transverse motion. On the real arcs alone every even function would be invisible.

## The flux of the two distant gates

Let $P$ be the probability of reaching either distant line before $K$. Its logarithmic coefficient on the fixed annulus is bounded below by $c/\log n$. For details let $g=-\log|Z|$ and use in the strip the harmonic function
\[
                 J(z)=g(z)-\tfrac12\log|1+z^2/(C n)^2|
\]
with $C$ fixed large so the two zeros lie well outside the strip. On $K$ its absolute value is $O(\ell^2/n^2)$, $\ell$ the outer radius of $K$. On the lines it is $\log(n/d)+O(1)$ uniformly even for unbounded real part by the exterior expansion. Hence $P\ge (J-C_1\ell^2/n^2)/(\log(n/d)+C_1)$ by bounded harmonic comparison. Its mean on $g=1$ in the conformal angle is consequently at least $c/\log n$. In $0<g<2$ that mean is linear in $g$ with zero boundary value at zero, by the disk annulus equation and bounded convergence for first hits. Its slope is the logarithmic coefficient by conformal invariance of the integrated flux, proving the claim.

The linear probability without the short gate is $l(z)=b-k\Im z/(2(q+v-\log n))$. Denote by $H$ the bounded exterior harmonic extension of $a$ at $K$, regular at infinity. The Markov property or boundary data now give
\[
            h=l+H-b-(\widehat a_0-b)P+O(\ell/n) .                     \tag{4}
\]
Indeed on a short exit $l-b=O(\ell/n)$, on a distant exit $H-\widehat a_0=O(d/n)$ by the disk Poisson kernel, and the exit definitions give the boundary laws directly. The error is harmonic with the displayed uniform bound, hence has gradient $O(\ell/n)$ on the intermediate circuit. The logarithmic coefficient of $l+H-b$ vanishes. By (3) and the lower flux estimate
\[
           |\widehat a_0-b|\le C(e+1/n)\log n,\qquad
           \sup_{\rm circuit}|\nabla H|\le C(e+1/n)\log n             \tag{5}
\]
using also the bounded interior gradient of $P$.

Integrate $\partial_z H(z)Z(z)^{-m}\,dz$ on the intermediate circuit. By the analytic and conjugate-analytic Poisson series of $H$ in the disk parameter the integral, up to orientation, is $2\pi i m\widehat a_m$. On this circuit $|Z|\ge c d$. Since $1+\log(1/d)\le C D_n$, taking $c_0$ small enough and averaging (5) proves (1).

Finally $\widehat a_0$ is nonincreasing in $q$ and nondecreasing in $v$, by following a single planar motion from infinity (or taking limits of such comparisons from large fixed starts). In the scaled coordinates $s,t$, a deviation $\delta$ from the strip value on an interior compact subset forces a deviation $\ge\delta/2$ in a one-sided square of side $c\delta$ by the uniform Lipschitz bound on $b$ and the monotonicity. Thus (1) gives uniform $O(n^{-1/18})$ there.

This is a constraint on an actual near race. A pair of ideal opposite harmonic heights with short tests $\max(0,\pm\Re F)$ for a holomorphic $F$ vanishing at the initial pole obeys exact linear gambler probabilities whenever the two gates are reached almost surely. Thus the leading ratio by itself is not a contradiction. The estimates of the high terms in (2) require the specified pure plane and its two genuine continuations. This argument provides no extension of an arbitrary N configuration to the one-puncture alternative, nor a full contradiction even in that alternative.
