# Radial zero counts or almost linear escape on every pencil of meridians

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k,d\) and an attainable column, in coordinates centred at a real point \(o\) and with the constant phase normalized. Assume that its scattered germ at infinity has single-valued Helmholtz continuation on real space minus \(o\). There is **no assumption of rotational symmetry or growth order**. Use the radial continuation in Appendix II of the total and its physical conjugate (conjugate first and then continue) on
\[
      (t,\omega)\in\mathbb C^*\times\mathcal Q,\qquad
                \mathcal Q=\{\omega\in\mathbb C^3:\omega^2=1\}.
\]
Take any irreducible common hypersurface component \(D\), reduced. Such components exist as explained in Appendix II. Write \(K(\omega)\) for the multiset of nonzero fiber radii in \(D\), with vertical intersection multiplicities. The count tests concern complex radii even when \(\omega\) is real.

For any real unit vector \(e\), use the pencil of great circles containing \(e\), indexed by unit \(p\perp e\). Put
\[
 \omega_p(y)=\tfrac12(y+y^{-1})e+\tfrac i2(y-y^{-1})p,\qquad
 T_p(W)=\sup\{|t|:\ W^{-1}\le|y|\le W,\ t\in K(\omega_p(y))\},
\]
with empty supremum zero. The parameter \(e\) is unrelated to the incident wave and can be chosen after the column.

**Theorem.** If the material is not a ball centred at \(o\), then for each \(D\) at least one of the following must hold.

1. At surface-almost every real direction \(\omega\), \(\sum_{t\in K(\omega)}|t|^q=\infty\) for every \(q>0\).
2. For **every** \(e\), at length-almost every \(p\) in its pencil one has
\[
       T_p(W)=o(W),\qquad
             \lim_{W\to\infty}\frac{\log T_p(W)}{\log W}=1 .
\]

Equivalently, a positive-area set with some finite power sum of absolute values and a positive-length family in one pencil with some power saving \(T_p(W)=O(W^b),\ b<1\), on the same component, force the centred ball. The exponents and constants need not be uniform. In that case the single datum identifies the body against all original competitors by Appendix I. The sum hypothesis permits infinitely many roots in almost every fiber. For example polynomial growth of the number above cutoff \(\epsilon\) in \(1/\epsilon\) suffices there. These tests are not known consequences of a pair of original realizations.

## Proof

### Propagating both weak tests

Use Appendix II for local boundedness of fibers, discreteness in the punctured plane and the uniform \(o(|\omega|)\) root bound. For \(n\ge1\) set
\[
         H_n(\omega)=\frac1n\log\max\prod_{j=1}^n |t_j|
\]
over choices without replacement from the multiset, taking value minus infinity for insufficient count. These are plurisubharmonic, allowing the identically minus infinite case. Indeed compactness away from zero, with local conservation of multiplicity by Weierstrass preparation, gives upper semicontinuity and attainment of each positive maximum. To test the submean on a disk lift the selected entries on a common finite power cover of its parameter by the local Weierstrass polynomials. Repeated branches are taken with multiplicity. The harmonic mean of the log product near the point gives the submean inequality downstairs. This also shows measurability of the ordered moduli, using ratios of successive maxima where nonzero and the convention zero for missing entries. For any fixed \(p\) the pullback of \(H_1\) to \(y\) is subharmonic or identically minus infinity. In the former case its circular maximum is finite and convex in \(\log |y|\). The maximum over the log annulus is the larger of the two endpoint values. Thus the logarithmic limit in 2 exists in this case and is at most one. Failure of 2 implies the indicated positive-length power-saving test, allowing empty pencils of fibers for individual \(p\). The tests are measurable, also by the local fiber property and taking maxima on compact circles. In either test we may restrict to positive measure with fixed constants and exponents by countable exhaustion.

Here is an elementary propagation observation. For real angles in \([0,2\pi]\) let a subharmonic function on the complex disk of radius 100 be bounded above by \(M\), and on a real subset of length at least \(\delta>0\) by \(M-D_0\) with \(D_0\ge0\). On the complex disk of radius 10 it is bounded above by \(M-c_\delta D_0\) for some \(c_\delta>0\). Use a compact subset of length at least \(\delta/2\) and its normalized length measure in the logarithmic potential with kernel \(\log(60/|z-s|)\). The potential is continuous, uniformly bounded above depending on \(\delta\), nonpositive at the outer circle and uniformly positive on the smaller disk. Subtract its appropriate multiple from \(M\) and compare on the complement of the compact subset. This proves the observation, including the variant with any subset of the indicated interval.

Apply this to the pullback of \(H_1\) in the complex azimuth of \(p\) in the plane perpendicular to \(e\), using sine and cosine, for \(y\) fixed. The global upper bound on the disk is \(\log W+C\) for \(W=\max(|y|,|y|^{-1})\) by the uniform angular bound. On the positive-length family it is \(b\log W+C\), with \(0\le b<1\) uniform. We obtain a power saving throughout the complex azimuth disk of radius 10. This gives a bound
\[
               H_1(\omega)\le b_1\log|\omega|+C,\qquad b_1<1,
                                                                     \tag{O1}
\]
at least for \(|\omega\cdot e|\ge |\omega|/4\) and large \(|\omega|\). Indeed solve \((y+1/y)/2=\omega\cdot e\) taking the larger root in modulus. Its modulus is comparable to \(|\omega|\); division of the transverse vector by \(i(y-1/y)/2\) gives a complex unit \(p\) of norm at most 5 for large \(|\omega|\). The two circular combinations of its components are reciprocal and of moduli at most \(5\sqrt2\), giving an azimuth in the disk of radius 10.

For the other large \(\omega\), some real unit basis vector transverse to \(e\) has contraction of modulus at least \(|\omega|/2\). Rotate in that plane with \(e\) by a complex variable angle. On a fixed real interval about \(\pi/2\) the previous estimate applies since real rotation preserves Hermitian norm and gives \(e\)-component of modulus at least \(|\omega|/4\). On the full complex angle disk we have again the unrestricted bound \(\log|\omega|+C\). Propagating to zero angle proves (O1) globally with a possibly larger \(0\le b_1<1\). Write \(b=b_1\) henceforth.

Suppose \(H_n\) is nontrivial. Then \(M_n=\sup_{S^2} H_n\) is finite by the totally real uniqueness test of Appendix II. In fact
\[
                 H_n(\omega)\le M_n+b\log(2|\omega|) .                \tag{O2}
\]
Write \(\omega\) on a complexified real great circle with perpendicular real axes along its real and imaginary parts, using the displayed \(y\)-formula for that circle. One can take \(1\le |y|\le2|\omega|\). On this circle \(H_n\le H_1\) has upper growth \(b\log|y|+C\) for \(|y|\ge1\), and is at most \(M_n\) on the unit circle. Comparison on expanding annuli gives \(M_n+b\log|y|\), proving (O2).

Failure of 1 gives on a positive area subset \(H_n\le C-q^{-1}\log n\) for fixed \(q>0\), by the arithmetic-geometric mean inequality on the \(q\)-powers. Use ordinary spherical coordinates with angles in \([0,2\pi]\), where a positive measure set of latitudes have azimuthal subsets of uniformly positive length satisfying this bound. By (O2), complexifying either variable separately in the disk of radius 100 with the other real gives the bound \(M_n+C_0\) independent of \(n\) apart from \(M_n\). Apply the propagation observation first in azimuth for those latitudes, then in latitude for every real azimuth. Taking the real maximum proves \(M_n\le C'-q^{-1}\log n\); explicitly, when the deficit \(M_n+C_0-C+q^{-1}\log n\) is positive a fixed fraction cannot exceed \(C_0\). Therefore for every integer \(l>q\) the \(l\)-powers are absolutely summable with locally uniform tails, and
\[
               \sum_{t\in K(\omega)}|t|^l\le C_l |\omega|^{bl}.         \tag{O3}
\]
Indeed the \(n\)-th largest modulus is at most \(\exp H_n\), with zero if that function is minus infinity.

### Finding a large root even when the frame moves

We recall the needed part of the transform in Appendix I, specifying why its proof applies here **without** assuming (1) of that transform. Use \(V(w)=(w_1^2-w_2^2,i(w_1^2+w_2^2),2w_1w_2)\) and null vectors \(v,u\) with \(2v\cdot u=1\). Set
\[
    \omega(y)=yv+u/y,\qquad
    Y(X)=\{y\ne0:(y/X,\omega(y))\in D\},\quad X\ne0 .
\]
Take an integer \(p>q+2\), now using \(p\) as an index. With multiplicity put \(S_l=\sum t^l\) for \(l\ge p\). By (O3) these are holomorphic on the quadric and polynomial of degree \(h_l\le bl\), with degree minus infinity for zero. Indeed the proof under “Vertical traces and the inverse-radius product” in Appendix I from the subharmonic cutoff onward needs only a lower summable power with locally uniform tails, and the displayed growth for polynomiality. More explicitly, take powers \(q<s<l\), available from the same ordered bound also for nonintegral \(s\), use the cutoff there on \(\pm\Re(c\,t^l)+\eta |t|^s\), and split the resulting holomorphic \(S_l\) under coordinate reflection for the degree bound.

Form the canonical product with factors \((1-wt)\exp(\sum_{i=1}^{p-1}(wt)^i/i)\). Its log-plus is at most \(C|w|^p|\omega|^{bp}\) by (O3). Its local divisor and holomorphy follow as in Appendix I by separating finite clusters and summing the logarithmic series on the tail. On substituting \((w,\omega)=(X/y,\omega(y))\), (O1) gives \(|y|\le C(1+|X|)^{1/(1-b)}\) for all zeros, uniformly on compact families of frames. At \(|y|\le1\) the bound for log-plus is \(C|X|^p |y|^{-2p}\), and at infinity the full logarithm tends to zero, since every \(|wt|\) tends uniformly to zero and \(bp<p\). These are precisely the inputs of “Change of projection” in Appendix I. Thus by the Jensen mean and annulus integration there, for integer \(j>2p\),
\[
 \begin{split}
       P_j(X;v,u)&=\sum_{y\in Y(X)} y^j
          =\sum_{l\ge p}\frac{j}{l}X^l
               [y^{l-j}]S_l(yv+u/y),\\
       \sum_{y\in Y(X),\ |y|\le T}|y|^j&\le C_j R^p T^j
                   \qquad (|X|=R\ge2,\ T\ge1).                      \tag{O4}
 \end{split}
\]
Here \(Y\) uses the zero multiplicity on that slice. The right side in the first identity is polynomial, since \(l-j\le h_l\) is required. The entire proof of the quoted identities is included below. Bounds on the forward coefficients in the original proof of the transform were used to obtain the estimates now replaced by (O1) and (O3).

Infinitely many \(S_l\) are nonzero by the poles of \(\sum_t t^p/(1-z t)\) on any nonempty fiber, with absolute tail convergence and no cancellation at a repeated radius. Among nonzero \(S_l\), the integers \(l-h_l\) tend to infinity. Choose \(l\) large at a **strict minimum relative to all subsequent indices**, so
\[
                  j=l-h_l> 2p,\qquad l'-h_{l'}>j\quad(l'>l).
\]
Such indices are arbitrarily large by taking the last minimizer on successive tails. The coefficient of \(X^l\) in (O4) is \(j/l\) times the highest homogeneous part of a minimum-degree representative of \(S_l\) at \(v\). It is independent of \(u\), and no higher power occurs. That homogeneous part cannot vanish identically on the null cone, by minimality and division by the quadratic form. Thus on a closed small projective disk of spinors avoiding its zeros, with \(v\) bounded and bounded away from zero, and \(u\) bounded, we have
\[
                |P_j(X;v,u)|\ge c R^l
\]
for large \(R\), uniformly on those frames. Since \(l\ge j>2p\), the second estimate of (O4) ensures a root
\[
                      R^{1/4}\le |y|\le R^P,\qquad
                        P>1+1/(1-b),                                \tag{O5}
\]
for every \(|X|=R\) sufficiently large and any such frame. This holds even for a complementary spinor chosen only after maximizing the null series.

### A band estimate without a growth order

The expansion and null restriction are as in Appendix I. Write
\[
             A(w,X)=\sum_{\ell\ge0} X^\ell H_\ell(V(w)).
\]
It is entire from the single real puncture, as in Appendix II. Choose two independent spinors \(w_0,w_1\) so the projective disk represented by \(w_0+s w_1\), \(|s|\le1\), is in the preceding good disk. Define
\[
       h(s)=1-|s|^2,\quad w_s=h(s)(w_0+s w_1),\quad
       L(\tau)=\log\max\{e,\ |A(w_s,X)|: |s|\le1,\ |X|=e^\tau\}.
\]
The function \(L\) is convex nondecreasing by the three-circles inequality. If \(L(\tau)\le C e^{g\tau}\) for some finite \(g>1\) and all large \(\tau\), Cauchy gives \(\sup_s |H_\ell(V(w_s))|\le C_1^{\ell+1}\ell^{-\ell/g}\). The same estimate with changed constants holds on any compact subset of spatial arguments. Indeed on \(|s|\le1/2\) drop \(h(s)^{2\ell}\) at an exponential cost, apply Cauchy to the degree \(2\ell\) binary form in the chosen basis, then use (A) of the integer growth proof in Appendix I. Its centred relation to the far field gives (*) of Appendix I. This proves the required centred ball in that case.

Suppose instead \(L\) exceeds every such bound. Choose \(\tau\to\infty\) so \(R=e^\tau\), \(L=L(\tau)\) obey \(L/R^m\to\infty\) for every fixed \(m\), and, with \(n=L'_+(\tau)\), also
\[
          L'_+(\tau-n^{-1/2})\ge n/2,\qquad
          L'_+(\tau+n^{-1/2})\le 2n.                                 \tag{O6}
\]
To see this, start at a sequence with superpolynomial values. In the following unit interval the value is at least that large, and the right derivative is superpolynomial by convexity using the secant from zero. Where \(2^j\le n<2^{j+1}\) (using \(j\) locally), failure of (O6) requires being within \(2^{-j/2}\) of an endpoint of this monotonicity interval, since the neighboring value is then outside the dyadic bin. The sum of those lengths for the large bins tends to zero. Thus the asserted choice is possible. In particular \(n\) is larger than every fixed power of \(R\).

Set \(N_\ell=\max_s |H_\ell(V(w_s))|\). By Cauchy at the two neighboring log radii in (O6),
\[
 \begin{split}
 N_\ell R^\ell &\le \exp(L-\sqrt n/4) &&(\ell<n/4),\\
 N_\ell R^\ell &\le \exp(L-\ell/(2\sqrt n)) &&(\ell>4n).
 \end{split}                                                         \tag{O7}
\]
We can concentrate on the polynomial band \(n/4\le\ell\le4n\). Its norm on \(|X|\le R\) for all \(w_s\) is at most \(2e^L\). At a maximizing pair \(s,X\), necessarily \(|s|\le b_0<1\) independently of the sequence. For outside such a smaller disk the degree \(2\ell\) polynomial bound from radius \(1/2\) to 1, and \(h\ge3/4\) on the smaller radius, give \(|H_\ell(V(w_s))|\le2^{-\ell}N_\ell\) for \(b_0\) sufficiently close to one. The band would then contribute \(o(e^L)\) by \(N_\ell R^\ell\le e^L\), and the tails do too by (O7).

### Angular and radial perturbations at the selected maximum

Use \(v=V(w_s)\) at this maximum. Write \(B=2\partial_s\log h(s)\), and take
\[
       q_*=h(s)\lambda\big[B(w_0+s w_1)+w_1\big],\qquad u=V(q_*),
\]
where \(\lambda\) is chosen so \(-4\det(w_s,q_*)^2=1\), giving \(2v\cdot u=1\). These frames are uniformly bounded with \(v\) away from zero. For small complex \(z\),
\[
                w_s+zq_*=\alpha(z)w_{s'},\qquad
                s'=s+\frac{\lambda z}{1+\lambda B z},\qquad
                \log|\alpha(z)|\le C |z|^2 .                         \tag{O8}
\]
In fact the linear term in \(\log|1+\lambda Bz|+\log h(s)-\log h(s')\) cancels by the choice of \(B\). The functions on the right of the representation need not be holomorphic in \(z\); the binary forms of the left side are polynomials in \(z\). Choose the root of (O5) in this frame.

The identity (B) proved in Appendix I for the harmonic coefficients reads
\[
       [a^j] H_\ell(v+a u)=
             \frac{\binom\ell j}{\binom{2\ell}{2j}}\,
                         [z^{2j}]H_\ell(V(w_s+z q_*)).
\]
Here \(j\) is a local index. For individual degrees the extracted binary coefficient has modulus at most
\(N_\ell (C\ell/j)^j\) for \(1\le j\le\ell\), by (O8) and Cauchy at radius \(c\sqrt{j/\ell}\). The ratio of binomials is \(\le (Cj/\ell)^j\), by \(\binom{2\ell}{2j}\ge\binom\ell j^2\). Thus for large \(|y|\)
\[
                      |H_\ell(v+u/y^2)|\le 2N_\ell .
\]
Combining (O7) with \(|Z_\ell(k y/X)|\le e^{2k R^P}\) disposes of both tails even after perturbation, because \(\sqrt n\) dominates every power of \(R\).

On the band let \(N=\lceil n/4\rceil,\ J=\lfloor4n\rfloor\). For the whole band polynomial with argument \(w_s+zq_*\) the disk norm in the series variable on radius \(R\) is at most \(2e^L e^{C J |z|^2}\). Indeed use (O8) to rescale that variable by \(\alpha(z)^2\) and the exterior maximum inequality for degree \(J\) polynomials. Hence its \(z^{2j}\)-coefficient has disk norm at most \(2e^L(CJ/j)^j\). For \(1\le j\le N/2\) use the ratio as a multiplier on the band:
\[
       \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
        = \frac{(2j)!}{4^j j!}\prod_{a=0}^{j-1}(\ell-a-1/2)^{-1}.
\]
The norm is at most \((Cj/N)^j\) by the inverse-degree integral in Appendix I (integrate a polynomial vanishing to order \(N\) at the scaled argument \(tX\) against \(t^{-c-1}dt\) for the multiplier \(1/(\ell-c)\)). Thus the total correction in these terms is at most \(2e^L\sum_{j\ge1}(C J/(N |y|^2))^j=o(e^L)\). For larger \(j\) sum the individual bound \(N_\ell (C/|y|^2)^j\) from above, times \(R^\ell\le e^L/N_\ell\) for nonzero terms. This too costs \(o(e^L)\).

With the perturbed band now bounded by \(3e^L\), multiply degreewise by \(Z_\ell(k y/X)\), freezing its argument \(z_0=k y/X\) at the point of evaluation. This costs a further difference \(o(e^L)\) in the disk norm. Indeed, as in Appendix I, the Taylor polynomial through degree \(2\lfloor N/4\rfloor\) has constant coefficient one, no odd terms, and terms
\[
      \frac{z_0^{2a}}{2^a a! \prod_{h=1}^a(2\ell-2h+1)} .
\]
The nonconstant terms have total multiplier norm at most \(\exp(C|z_0|^2/N)-1=o(1)\). By Cauchy at radius \(N\) the tail is at most \(2e^{2N}(|z_0|/N)^{2\lfloor N/4\rfloor+1}\) per degree, still negligible times \(J+1\). Here \(|z_0|\le k R^P\) and \(N\) is superpolynomial. No disk variation in the frozen \(z_0\) is being estimated.

Consequently at the chosen \(X,y\),
\[
 \sum_{\ell\ge0}X^\ell Z_\ell(k y/X) H_\ell(v+u/y^2)
                               = A(w_s,X)+o(e^L).
\]
But the root condition for the first total, by the exact expansion in Appendix I and homogeneity at \(t=y/X\), says that this sum equals
\[
              -\frac yX
                      \exp\left(ik\frac{(d\cdot v)y^2+d\cdot u}{X}\right).
\]
Its modulus is at most \(\exp(O(1+R^{2P}))=\exp(o(L))\), whereas \(|A(w_s,X)|=e^L\). This contradiction proves finite order and hence the theorem.

## Appendix I. Order theorem, coefficient estimates and power sum transform

