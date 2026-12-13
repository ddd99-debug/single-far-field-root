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



# An order gap for scattering by a smooth sound-soft body with one prescribed plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any \(k>0\) and any \(d\in S^2\). Write \(F\) for the scattered FF4, \(I=F F^\#\) for the analytic continuation of its measured intensity to the complex unit quadric \(\mathcal Q\), \(F^\#(z)=\overline{F(\bar z)}\). Put
\[
     \rho(I)=\limsup_{R\to\infty}
       \frac{\log(1+\log^+\max_{\omega\in\mathcal Q,\ |\omega|\le R}
                       |I(\omega)|)}{\log R}.
\]
Then the only possible orders are \(1/2\) for a ball and \(1\) for every other body. In particular, if the order is less than one, the single **complex** column determines the entire body against all the original competitors. This is not a uniqueness assertion for order one. The intensity test alone does not supply position.

Equivalently, if there is any centre at which the degree-\(\ell\) spherical harmonic projections of the centred column satisfy
\[
                \|f_\ell\|_\infty\le C B^\ell/(\ell!)^{1+\eta}
                       \qquad(\ell\ge0)                              \tag{*}
\]
for some \(\eta>0\), the physical body must be a ball centred there.

## Proof

The three underlying results are stated below with their proofs. Their notation is local to each result. We spell out especially the changes of growth order and phase convention. By Result I, the complex angular order of the intensity is at most one, a ball gives exactly \(1/2\), and if the order is less than one there is a real centre \(o\) at which the amplitude after multiplication by \(e^{ik(\omega-d)\cdot o}\) has order less than one. This is exactly the change of origin to \(o\) and normalization of the incident phase to one. In that frame (3) of Result I gives (*) for some \(\eta>0\).

Now take any centre satisfying (*), without knowing the intensity order. Write \(f_\ell\) also for its homogeneous solid extension when evaluating off the sphere. The scattered field in coordinates about that centre, multiplied by positive radius \(t\), is given near real infinity by
\[
   \sum_{\ell\ge0} Z_\ell(kt)t^{-\ell} H_\ell(\omega),\qquad
   H_\ell=\frac{(2\ell-1)!!}{4\pi}\left(\frac{i}{k}\right)^\ell f_\ell .
\]
This follows by equating the highest inverse power in the finite outgoing Hankel formula in Result I with \(Z_\ell(0)=1\) as defined in Result II. The identity of the other coefficients follows by reversing that finite sum. In particular no \(\ell\)-dependent change to a different illumination has taken place. By homogeneity and real polarization (or (A) and the elementary sphere bound of Result II), one has
\[
            \sup_K |H_\ell|\le C_K^{\ell+1}/(\ell!)^\eta
\]
on each compact set of complex spatial arguments, since \((2\ell-1)!!\le 2^\ell\ell!\). The finite \(Z_\ell\) sum gives the bound \(e^{2k|t|}\), so the series converges normally on the entire punctured radial product. It therefore gives the required single-valued Helmholtz continuation in real space with the centre removed. Cutting this wave off near the centre produces equivalent compact smooth sources in arbitrarily small balls there.

In Result II's notation the order \(\gamma\) of the null series is finite since \(\sum_\ell B^\ell R^\ell/(\ell!)^\eta\le C e^{C R^{1/\eta}}\). If \(\gamma>1\), the physical wall must have a real algebraic patch by Result II. Result III then forces the ball by its uniform forbidden-ball theorem or by the point convex support conclusion.

If \(\gamma\le1\), Cauchy on the null series followed by (A) in the included integer growth argument gives \(\|H_\ell\|_\infty\le C_g^{\ell+1}\ell^{-\ell/g}\) for every \(g>1\), by using radius \(\ell^{1/g}\) and allowing \(\ell=0\) separately. Since \((2\ell-1)!!\ge\ell!\), this implies (*) for **each** \(\eta<1\) with \(0<\eta<1\). The angular amplitude then has order at most \(1/2\): evaluating \(f_\ell\) on the complex quadric of norm \(\le R\) costs at most \((C R)^\ell\) times its sphere sup norm by polarization, and summing gives order at most \(1/(1+\eta)\) for every such \(\eta\). The same bound holds for its reflected product. Translation phases cancel there. Result I at the endpoint gives the ball.

In either case the convex support is the centre in (*) since that centre admits sources in arbitrarily small balls and the support is nonempty. For the ball it equals its geometric centre by Result III. That result gives full complex uniqueness of the ball, without any a priori order, symmetry or topology constraint on rivals. This completes the proof.

## Result I

# A sharp lower bound on the complex angular order of one measured intensity

## Statement

Use a single coefficient-one plane \(e^{ikd\cdot x}\), with arbitrary fixed \(k>0\), \(d\in S^2\). A material is nonempty, bounded, connected and smooth, with compact connected embedded one-sided whole wall and connected own exterior. In the connected exterior the total solves \((\Delta+k^2)U=0\), has **zero Dirichlet trace on the entire boundary**, and \(U-e^{ikd\cdot x}\) satisfies the outgoing Sommerfeld radiation condition. Let \(F\) be its scattered amplitude in the convention \(e^{ikr}F/(4\pi r)\). The unique holomorphic continuation of the measured intensity to \(Q=\{n\in\mathbb C^3:n\cdot n=1\}\) is \(H=F F^\#\), \(F^\#(n)=\overline{F(\bar n)}\). Put
\[
 \rho(H)=\limsup_{R\to\infty}
   \frac{\log\!\big(1+\log^+\sup_{n\in Q, |n|\le R}|H(n)|\big)}{\log R}.
\]
A positive unknown common gain leaves this number invariant.

1. Every original material satisfies \(1/2\le \rho(H)\le1\). Equality at the lower endpoint holds exactly for balls. In particular \(\rho(H)\le1/2\) alone recognizes the ball among **all** smooth topologies, with no zonality hypothesis, no choice of center, no finite-type qualification at the endpoint, and no separate incidence data.
2. If a nonempty open patch of the wall is contained in the zero set of a nonzero real polynomial of degree \(m\ge1\), every nonspherical such material satisfies \(\rho(H)\ge (m+1)/(2m)\). The bound is asserted as an obstruction, without an optimality claim for finite \(m\).
3. More generally, whenever \(\rho(H)<1\) there is exactly one real center \(c\) such that the centered complex amplitude \(e^{ik(n-d)\cdot c} F(n)\) has complex angular order less than one. Its order equals \(\rho(H)\). If \(\log^+|H(n)|\le C(1+|n|^p)\) for some \(0<p<1\), the same bound with a new constant holds for the centered amplitude. The existence of this translation and the order of the intensity do not require inferring an angular axis.

## Proof

The compact-wall Fourier representation gives \(|F(n)|\le C\exp(C|n|)\) on \(Q\). The nonzero physical plane precludes \(F\equiv0\) by Rellich's theorem and the zero wall trace. The real sphere is totally real of maximal dimension in \(Q\), so real intensity determines \(H\). These facts also prove \(\rho(H)\le1\). We first remove a translation phase by a holomorphic factorization on the two-dimensional angular quadric.

Assume \(|H(n)|\le C\exp(C|n|^p)\) for some fixed \(0<p<1\). In complex coordinates \(u=n_1+i n_2,\ v=n_1-i n_2,\ w=n_3\) one has \(uv=1-w^2\). One family of affine lines on \(Q\) has the parameterization
\[
       u=t,\qquad v=-2a-a^2t,\qquad w=1+at,
                 \qquad n=b(a)+tV(a),\quad a,t\in\mathbb C.                  \tag{1}
\]
Here \(V=((1-a^2)/2,(1+a^2)/(2i),a)\); its three coordinates span the quadratics in \(a\). The other base chart of this *same* ruling family uses \(h=1/a,\ s=v\), giving \(u=-2h-h^2s,\ w=-1-hs\). At \(h=0\) it adds the missing line \(u=0,\ w=-1\). The two base charts cover \(Q\).

Write \(f_a(t)=F(b(a)+tV(a))\) and \(H_a(t)=H(b(a)+tV(a))\). The exceptional parameters with \(H_a\equiv0\) are discrete on the base and hence finite on the compact base sphere. This follows from holomorphic dependence of each Taylor coefficient and the identity theorem, since \(H\not\equiv0\). At any other parameter choose \(t_0\) with \(H_a(t_0)\ne0\). In a compact base neighborhood both \(H_a(t_0)\) and \(f_a(t_0)\) stay uniformly away from zero. Jensen's formula for \(H_a(t_0+x)\) on \(|x|\le2R\) bounds the number of zeros of \(f_a(t_0+x)\) in \(|x|\le R\), with multiplicity, by \(C(1+R^p)\). All constants here can be taken uniform in that neighborhood. The zeros also stay away from \(x=0\). Their normalized genus-zero product \(P_a(x)\), \(P_a(0)=1\), obeys \(\log^+|P_a(x)|\le C(1+|x|^p)\), by integrating the counting bound against \(R/[s(s+R)]\). Since \(f_a\) has exponential type, Hadamard's factorization gives
\[
              f_a(t_0+x)=f_a(t_0)e^{\beta(a)x}P_a(x).                       \tag{2}
\]
The coefficient \(\beta(a)\) is independent of \(t_0\), since a translate of a function of order at most \(p<1\) has the same order and its normalized genus-zero product differs only by a constant. For the same reason, under an affine change of parameter with slope \(\gamma\) the coefficient changes by multiplication by \(\gamma\).

We justify holomorphic dependence of \(\beta\) even in the presence of infinitely many moving zeros. Locally it is continuous: in the logarithmic derivative formula \(\beta=f'_a(t_0)/f_a(t_0)+\sum_\lambda1/\lambda\), the tail outside a large radius \(R\) is \(O(R^{p-1})\) uniformly by Jensen. Choose a circle avoiding the zeros for a fixed base point; nearby the finite interior sum is holomorphic by the argument principle. Taking such circles with radii tending to infinity proves continuity at each good parameter. On the product of the base neighborhood with a bounded \(z\)-disk, the plurisubharmonic functions
\[
             U_R(a,z)=R^{-1}\log|f_a(t_0+Rz)|
\]
converge in local \(L^1\) to \(\Re(\beta(a)z)\). In fact the uniform upper bound for \(\log|P_a(Rz)|\) is \(O(1+R^p)\) on this disk. Its mean on every circle centered at zero is nonnegative by Jensen and \(P_a(0)=1\); integrating in the radius gives the same \(O(1+R^p)\) bound on the disk integral of its absolute value. Equation (2) proves the claimed convergence. Consequently \(U=\Re(\beta(a)z)\) is plurisubharmonic, as follows distributionally by positivity of \(i\partial\bar\partial U\) and continuity of \(U\). The pullback under \(z\mapsto-z\) shows \(-U\) is plurisubharmonic too. Thus \(U\) is pluriharmonic and \(2\partial_zU=\beta(a)\) is holomorphic. The exponential bound for \(F\), applied before passing to this limit, gives \(\Re(\beta(a)z)\le C|V(a)|\,|z|\) and hence \(|\beta(a)|\le C|V(a)|\). This removes each exceptional finite parameter and bounds the entire function \(\beta\) by \(C'(1+|a|)^2\). Therefore \(\beta(a)=L\cdot V(a)\) for a unique \(L\in\mathbb C^3\).

Let \(G(n)=e^{-L\cdot n}F(n)\). Equations (1)–(2) give \(\log^+ |G(b(a)+tV(a))|\le C(1+|t|^p)\) on any compact set of good base parameters, uniformly for all \(t\). This estimate fills a disk about any exceptional base point by the ordinary maximum principle in \(a\) at fixed \(t\). In the \(h,s\) chart the exponential coefficient at \(h\ne0\) transforms by the slope \(-h^2\) and is still \(L\) dotted with that chart's direction vector. The same local product estimate holds there and the maximum principle fills \(h=0\) as well. A finite cover of the compact base, and \(|t|=|u|\le C|n|\) or \(|s|=|v|\le C|n|\) in the two charts, yield the global bound \(|G(n)|\le C'\exp(C'|n|^p)\). Now \(H=e^{(L+\bar L)\cdot n}G G^\#\). On every good line the two functions \(H_a,(G G^\#)_a\) have the same zeros and order at most \(p<1\), so their quotient is constant by genus-zero factorization. Hence \((L+\bar L)\cdot V(a)=0\) for all good \(a\), and \(L+\bar L=0\). The factor \(e^{-L\cdot n}\) is a real physical change of origin up to a constant unit phase. The same line argument shows that two real centers of order less than one must agree. For \(\rho(H)<1\) apply this construction for each \(p\in(\rho(H),1)\); uniqueness gives the same center. The reverse inequality for the order follows from \(H=G G^\#\) up to a fixed positive constant. This proves assertion 3.

In the centered coordinates write \(f_\ell=\Pi_\ell F\) for the spherical harmonic projection. If \(\log^+|F(n)|\le C(1+|n|^p)\), let \(s=1/p>1\). Then
\[
                    \|f_\ell\|_\infty\le C B^\ell/(\ell!)^s.                \tag{3}
\]
To see this, fix \(n_0\in S^2\) and average \(F(w n_0+\sqrt{1-w^2}\,v)\) over the real unit circle \(v\perp n_0\). This is entire in \(w\), since a half turn makes the square root removable, and its growth bound of order \(p\) is uniform in \(n_0\). Cauchy's inequality at radii \(n^{1/p}\) bounds its degree-\(n\) Taylor coefficient by \(C B^n/(n!)^{1/p}\). The zonal projection formula at \(n_0\) integrates the average against \((2\ell+1)P_\ell(w)/2\) on \([-1,1]\). Powers below \(\ell\) are orthogonal, and \(|P_\ell|\le1\). The resulting tail gives (3) on enlarging \(B\).

Here is the radial consequence of (3) for \(1<s<2\). In \(\mathbb C^*_r\times Q\) use the signed total fields
\[
 V_\pm=e^{\pm ikr d\cdot n}+e^{\pm ikr} A_\pm(1/r,n)/r,\quad
 A_+(z,n)=\frac1{4\pi}\sum_{\ell\ge0} f_\ell(n)
      \sum_{j=0}^{\ell}\frac{(\ell+j)!}{(\ell-j)!j!}\left(\frac{iz}{2k}\right)^j,
 \qquad A_-(z,n)=\overline{A_+(\bar z,\bar n)}.
\]
These are the exact outgoing Hankel expansion and its reflected conjugate. For \(E=1+|n|\),
\[
       \log^+|A_\pm(z,n)|\le C_s\{1+E^{1/s}+(E|z|)^{1/(s-1)}\}.             \tag{4}
\]
Indeed spherical reproduction with the Legendre kernel bounds \(|f_\ell(n)|\) by \((2\ell+1)(C E)^\ell\|f_\ell\|_\infty\); the complex bound on \(P_\ell\) follows from its Laplace integral. The inner polynomial is bounded by \((1+\ell |z|/k)^\ell\), comparing each coefficient with \(\binom\ell j(\ell/k)^j\). Use \((1+y)^\ell\le2^\ell(1+y^\ell)\) and \(\ell^\ell/\ell!\le e^\ell\). For each \(b>0\), \(\sum_{j\ge0}X^j/(j!)^b\le C_b\exp(C_b X^{1/b})\), by Stirling's lower bound up to \(2e X^{1/b}\) and a geometric tail. This proves (4) and joint normal convergence. On the real exterior the two fields agree with the physical total and its conjugate by continuation from infinity on the connected own exterior with at most its center removed. Both vanish on the wall away from the center.

Fix either complex null ruling \(n(t)=n_b+tv\) with \(\alpha=d\cdot v\ne0\), shifting the parameter so \(d\cdot n(t)-1=\alpha t\). A simultaneous root satisfies, with \(g=\alpha tr\),
\[
          k|\Im g|+\log|r|
           \le C_s\{1+(1+|t|)^{1/s}+((1+|t|)/|r|)^{1/(s-1)}\}.             \tag{5}
\]
This uses the two individual equations \(e^{\pm ikg}=-A_\pm(1/r,n(t))/r\). Their product bounds \(|r|\) on compact \(t\)-disks and excludes every vertical common curve. Put \(\lambda=2/s>1\). On \(|t|\le T,\ T\ge1\), common roots omit \(g\in i[K_s T^\lambda,\infty)\cup-i[K_s T^\lambda,\infty)\). For on those rays \(|r|\ge K_s T^{\lambda-1}/|\alpha|\), and \((2-\lambda)/(s-1)=\lambda\). Increasing \(K_s\) makes the right of (5) smaller than \(kK_s T^\lambda\), uniformly in \(T\).

Let \(Y\) be any irreducible complex curve component of the simultaneous zeros on this line, closed in \(\mathbb C_t\times\mathbb C_r^*\). Use the disk map \(\Phi(z)=z/(1+\sqrt{1+z^2})\) on the plane slit along the two unit imaginary rays (square root positive at zero). Its modulus is less than one, and \(\Phi(z)=z/2+O(z^3)\). The maximum principle on the normalization of \(Y\) gives
\[
              \left|\Phi(g/(K_sT^\lambda))/t\right|\le 1/T
                                  \qquad (|t|\le T).                         \tag{6}
\]
The left side is removable at \(t=0\); it has the stated bound at \(|t|=T\) and tends uniformly to zero as \(r\to0\) over the disk. The product equation has already bounded \(|r|\) there. An excess value would attain an interior maximum on a compact annulus and force constancy on the corresponding normalized region. At that strictly larger modulus the region could have no boundary end, giving a compact curve with nonconstant projection \(t\), which is impossible. Local properness of normalization on compact subsets accounts for singular points as well. On \(|t|\le T/2\) use \(z=2\Phi(z)/(1-\Phi(z)^2)\) in (6). This gives, including the removable case at zero,
\[
                         |r|\le C_s (1+|t|)^{\,2/s-1}                       \tag{7}
\]
on \(Y\) by taking \(T=2(1+|t|)\).

If \(\rho(H)\le1/2\), estimates (3)–(7) hold in the **same centered coordinates** for every \(1<s<2\). Put \(m_Y(t)=\sup_{(t,r)\in Y}|r|\), zero on empty fibers. Positive suprema are attained, and \(m_Y\) is upper semicontinuous by compact local upper bounds and closedness away from \(r=0\). For each \(\eta>0\) the function \(u_\eta(t)=\log^+(m_Y(t)/\eta)\) is subharmonic on the plane. Where it is positive, on a normalized local branch at a maximizing point use \(t=t_0+v^j\) and the submean bound for \(\log|r(v)|-\log\eta\). At zero the submean bound is automatic. Estimate (7), as \(s\uparrow2\), gives \(\max_{|t|\le T}u_\eta=o(\log T)\). A subharmonic function with that growth is constant: its radial maximum is convex as a function of \(\log T\) by comparison with harmonic logarithms on annuli, so cannot increase on any pair of radii, and the interior maximum principle applies. Take \(\eta\) below one attained nonzero radius. Then \(m_Y\) is constant and has a positive globally attained maximum. The holomorphic radius \(r\) is constant on the irreducible curve by the maximum principle. Every common curve carried by the chosen ruling is therefore horizontal.

For completeness we transfer this conclusion to the actual smooth real wall. The points with \(r>0,\ n\ne\pm d\), and radial projection of rank two are dense in that wall. Otherwise in an open patch off the axis the radial vector would be tangent everywhere, and its real flow would put a radial segment in the wall. The analytic radial total would vanish on the whole positive ray, contrary to its unit plane plus \(O(1/r)\) at infinity. At a rank-two point a smooth real radial graph gives simultaneous roots over an open real angular disk. Both radial germs have finite order in \(r-r_0\): neither can vanish identically at a real angle by its large-real-radius behavior. By Weierstrass preparation take two monic polynomials on a complex bidisk, with only \(r_0\) in the chosen radial disk over the base point. Their resultant vanishes on a real open set and hence identically. A common monic holomorphic factor exists, for example by Gauss' lemma for the factorial ring of convergent power series in the angular coordinates. It defines a common hypersurface finite and surjective over the bidisk. Restrict to each local ruling: the factor remains monic, and a germ of a common curve through each specified root persists on the ruling. It lies in a global curve component of the simultaneous zeros there. Both ruling vectors at a real \(n\ne\pm d\) pair nontrivially with \(d\), since they are \(v_1\pm i v_2\) for a real tangent orthonormal frame. The pairings persist in a neighborhood. First move along one ruling on the common factor at constant \(r_0\), then through each nearby point along the transverse ruling, again at \(r_0\). The factor vanishes at these points by its own restricted horizontal branches. The rulings supply transverse local coordinates, so \(V_+(r_0,n)\) vanishes on an angular open set and then on all of \(Q\) by analytic continuation. Fixing any real angle, its radial total has discrete positive zeros and is nonzero at large \(r\). The radial image of the whole connected wall is contained in this discrete set and possibly zero by density. It is one positive radius. A compact embedded boundary contained in a sphere of the same dimension is the whole sphere, and the material is the interior ball.

For the algebraic patch assertion suppose \(\rho(H)<(m+1)/(2m)\). Choose \(1<s<2\) with \(\rho(H)<1/s<(m+1)/(2m)\), so \(\delta=2/s-1<1/m\). We can work in the center already constructed. Substituting \(x=rn\) in the translated polynomial, restrict to a regular angular subpatch on which the radial wall is a graph. For generic such angles the specialized polynomial is not identically zero. Indeed vanishing of all its radial coefficients on an open angular set would give vanishing of the original polynomial on a real open cone. Take its square-free part as a polynomial in \(r\) over the meromorphic angular function field, first removing radial factors supported at zero. Off the lower-dimensional sets of poles, leading-coefficient zeros and zeros of its nonzero discriminant, the roots are holomorphic local graphs. Such sets cannot contain a real angular open disk. The given smooth real radial graph coincides locally with one of these separated holomorphic branches. Both signed totals vanish along this complex branch by the totally real identity theorem.

On either generic null ruling through any point of this angular neighborhood with \(d\cdot v\ne0\), the restricted curve also lies on the algebraic plane curve \(P(rn(t))=0\), nontrivial of radial degree at most \(m\). Its irreducible nonvertical algebraic component carrying the germ stays in the common zeros: its regular part away from \(r=0\) is connected after removing finitely many points, and the holomorphic identity theorem applies. Divide its defining polynomial over \(\mathbb C(t)\) by the leading coefficient to make it monic. At every generic \(t\), all its roots are on this component and obey (7). The elementary symmetric functions of the roots are rational in \(t\), have no finite poles by the compact local bounds, and grow at infinity by at most \(C(1+|t|)^{j\delta}\) at order \(j\le m\). Since \(m\delta<1\), each is constant. The carried branch therefore has constant radius. Applying the two transverse rulings gives a full nodal sphere as above. At this radius the exterior of that ball has the current incident plane and outgoing scattered field satisfying Dirichlet zero; exterior uniqueness identifies its far field with the actual ball column. Its intensity has order at most \(1/2\) by the computation below. The unrestricted smooth argument just proved identifies the *entire* original material, even if only a patch had been assumed algebraic.

Finally, for a centered ball of radius \(a>0\) its separation coefficients in \(P_\ell(n\cdot d)\) are \(A_\ell=(4\pi i/k)(2\ell+1)j_\ell(ka)/h_\ell^{(1)}(ka)\). Fixed-argument large-order Bessel asymptotics give \(|A_\ell|=4\pi^2 a\ell\,((ka)^2/4)^\ell/(\ell!)^2(1+O(1/\ell))\). The Legendre bound thus gives order at most \(1/2\) for the centered field and its intensity. If its intensity had order strictly less, assertion 3 would center its field at order \(p<1/2\); the ball's geometric center already has order less than one and is uniquely this center. Estimate (3) would give \(s>2\), contradicting the displayed coefficients. This proves both the strict order of the ball and the universal lower bound. ∎

Native Proposition 224 supplies the finite quadratic-factorial-type root equations. Native Proposition 225 also obtains the critical centered complex-amplitude endpoint directly; the unrestricted endpoint for the measured intensity requires the translation factorization above. The growth transformation (7), the endpoint of arbitrary type, the quantitative degree bound, and the translation factorization from the intensity on the whole quadric are proved above. Fixed-argument large-order formulas are given in [DLMF §10.19](https://dlmf.nist.gov/10.19).

## Result II

# Automatic algebraicity at a puncture of finite growth order above one

## Statement

Use the hypotheses of the integer growth theorem included below, with its notation for the physical total, centred harmonic coefficients, and one reduced irreducible simultaneous hypersurface component \(D\). For the one prescribed plane suppose that the scattered germ extends as a single-valued Helmholtz solution throughout real space except possibly at the chosen centre, and that the null growth order \(\gamma\) of the included theorem satisfies \(1<\gamma<\infty\).

Then \(D\) is algebraic in the punctured radial product. In particular any original physical realization has a relatively open nonempty wall patch on the smooth real locus of an irreducible complex polynomial surface defined over the reals. The argument requires no hypothesis on the count of complex radii, rotational symmetry or topology beyond the physical setting.

## Proof

The two included results below are used in full, including estimates in their proofs. We number their equations by their own local labels. We will compare the power sums at changing frames with a holomorphic phase. The issue is that the small-root bound for an arbitrary complementary spinor in (F) of the integer growth proof is much too large for the determinant argument. The last part of this proof improves it without changing the frame.

### Leading coefficients and the choice of point

By the integer growth proof, \(\gamma\) is an integer, \(L(R)=O(R^\gamma)\) and (1) of the transform holds with \(g=\gamma\). Write \(m=(\gamma-1)/2\), possibly a half integer, and \(b=(\gamma-1)/(\gamma+1)\). Use \(p\) sufficiently large as in the included transform and a single \(\delta=1/10\). Keep the sequence of maximizing points of the integer growth proof, including its choice of \(w_0,u_0\), the shrinking spinor disk, \(v=v_s=V(w_s)\), \(u=u_0/(2v\cdot u_0)\), \(|x|=R\) and the attained logarithm \(L\). Thus \(L/R^\gamma\) has a strictly positive finite limit along a subsequence. Pass also to limits \(w_s\to w_*,\ x/R\to\xi\), with \(w_*\) a positive multiple of \(w_0\). Denote the limiting frame by \(v_*,u_*\). There is a fixed number \(K\ge1\) of large roots for these ordinary frames after passage to a subsequence, and
\[
           \frac{ik(d\cdot v)y^2}{x L}\to1
\]
for each. For all sufficiently large \(j\) let
\[
           C_j(v,u)=[X^{(\gamma+1)j}]P_{2j}(X;v,u).
\]
These coefficients are nonzero polynomials on the frame variety. By (J) of the included proof,
\[
           C_j(v_*,u_*)=K\lambda_*^j,\qquad
            \lambda_*=\lim\frac{L}{ik(d\cdot v)x^\gamma}\ne0 .        \tag{1}
\]

We make the generic choice in that proof with the following additional countable exclusions, specified before the selection. Avoid the vanishing of every nonidentically zero polynomial of either of these types:
* leading coefficients in \(X\) of every nonzero shifted Hankel determinant as in (5) of the transform, in every size and shift;
* the polynomials testing \(C_j=K(C_{h+1}/C_h)^j\) after clearing denominators, for all positive integer \(K\) and all available large \(j,h\).
Here the exponent \(\gamma\) in the coefficient definitions is fixed by the data, independently of the sequence. Equivalently one can list all integer exponents. The exclusions persist when passing to the indicated limiting frame: under \(v\mapsto c v,\ u\mapsto u/c\), the coefficient of \(X^l\) in \(P_j\) scales by \(c^{l-j}\) by the transform. Thus \(C_j\) scales by \(c^{(\gamma-1)j}\); in a determinant every product contributing to a fixed power has the same scaling, since the sum of the row and column indices is fixed. The two types are therefore homogeneous under this change. Such a selection of the limiting frame is possible by the countable-exclusion argument in the integer growth proof. In (1) fix a sufficiently large \(h\) and put
\[
        \lambda(v,u)=C_{h+1}(v,u)/C_h(v,u).
\]
We now have the identities \(C_j=K\lambda^j\) for all sufficiently large \(j\) as rational functions, not just at the limiting frame, since any nonidentity would have been excluded at that frame.

In the rest of the proof for spinors \(w\) near \(w_*\) take \(v=V(w),\ u=u_0/(2v\cdot u_0)\), both holomorphic in \(w\). Use a local bounded holomorphic lift \(u=V(q)\) obtained by scaling the fixed spinor of \(u_0\). Write \(\lambda(w)=\lambda(v,u)\); it has no zeros or poles in a fixed small closed neighborhood and scales by \(c^{2(\gamma-1)}\) under \(w\mapsto c w\). In this neighborhood
\[
      \frac{P_{2j}(X;v,u)}{X^{(\gamma+1)j}}
                      = K\lambda(w)^j+O_j(R^{-1})                    \tag{2}
\]
uniformly when \(|X|\asymp R\) for every fixed large \(j\). With
\(\phi(w,X)=ik(d\cdot v)\lambda(w) X^\gamma\),
one has \(\Re\phi(w,x)\ge c R^\gamma\) on a sufficiently small such neighborhood for some fixed \(c>0\) by (1).

### Recovering the exponent from high moments

Call a sequence of evaluation points \(w,X\) in this compact chart with \(|X|\asymp R\) admissible for the following calculation if \(|A(v,X)|\ge e^{c'R^\gamma}\) for a fixed \(c'>0\), and
\[
      S(X,y)=A(v,X)(1+o(1))\quad
        (R^{\gamma/2+\delta}\le |y|\le C R^{(\gamma+1)/2})            \tag{3}
\]
uniformly. Here \(S\) is the scattered sum used in (E) of the integer growth proof with this ordinary \(u\). The constant \(C\) is taken large enough to include every root, possible by the transform's bound \(|y|=O((1+|X|)^{1/(1-b)})\). The original maximizing sequence is admissible by (F).

At such points put \(a_i=y_i^2/X^{\gamma+1}\) for the roots above this cutoff. These are bounded and lie asymptotically on a line avoiding zero:
\[
   \Re\{ik(d\cdot v)(X/R)^\gamma a_i\}
                   =R^{-\gamma}\log |A(v,X)|+o(1)\ \ge c'+o(1).     \tag{4}
\]
This follows by taking absolute values in (E). For any fixed large \(j\) the remaining roots contribute at most \(C_j'R^{p-(1-2\delta)j}\) to the normalized sum (2), by (3) of the transform.

It follows that eventually there are exactly \(K\) large roots and \(\max_i|a_i-\lambda(w)|\to0\). Here are details. Pass to converging subsequences of the chart coordinates, \(X/R\), and the logarithm in (4) after scaling, bounded by finite type. If the number tends to infinity, normalize the counting measures to probabilities, supported in a common compact disk. A weak limit is supported on the limiting line, away from zero, with all high moments zero by (2) and the small-root bound. Polynomial approximation on a segment as in the integer growth proof excludes that. If the number is bounded, pass to a fixed count and limits of all the large roots in the \(a_i\) coordinate. By (2) the sums of powers on the resulting finite multiset equal \(K\lambda_{\rm lim}^j\) for all sufficiently large \(j\), where \(\lambda_{\rm lim}\ne0\) is the corresponding limit. The Vandermonde determinant on distinct nonzero points forces equality of the multisets. This also excludes an empty group.

We need the sum of these roots in the \(a_i\) coordinate more accurately. For a fixed sufficiently large \(J\), the vector of sums of powers \(J,\ldots,J+K-1\) on \(K\) variables gives local holomorphic coordinates in their elementary symmetric functions at the repeated tuple \((\lambda,\ldots,\lambda)\), \(\lambda\ne0\). Indeed its Jacobian with respect to the variables is a nonzero constant times the Vandermonde times \(\prod a_i^{J-1}\); divide by the elementary-symmetric Jacobian and extend the resulting polynomial identity across collisions. Use the inverse function theorem uniformly near the limiting tuple after shrinking the chart. In particular there is a holomorphic function of these sums giving \(\sum a_i\). Choose \(J\) so large that \(p-(1-2\delta)J<-\gamma-2\). Apply the function to the vector on the left in (2) with \(j=J,\ldots,J+K-1\). This gives a holomorphic function \(T(w,X^{-1})\) near \(X^{-1}=0\) with \(T(w,0)=K\lambda(w)\), since those normalized expressions are polynomials in \(X^{-1}\). At admissible points
\[
             \sum_{i=1}^K a_i=T(w,X^{-1})+O(R^{-\gamma-2}).
\]
Define \(\Phi(w,X)\) to be the polynomial part, including the constant, of \(ik(d\cdot v) X^\gamma T(w,X^{-1})/K\). Its leading term is \(\phi(w,X)\). Multiplying (E) at all \(K\) large roots and using (3), or adding the real logarithms, gives
\[
    |A(v,X)|=(1+o(1))\,|X|^m\,|\lambda(w)|^{1/2}
                                      \exp(\Re\Phi(w,X)).              \tag{5}
\]
Indeed the correction \(ik(d\cdot u)/X\) is \(O(1/R)\); \(|y_i/X|=|X|^m|a_i|^{1/2}\). This procedure avoids labeling separate close roots or choosing square roots of their phases.

### A bound in a whole spinor neighborhood

Write \(A(w,X)\) in this part for \(A(V(w),X)\). We claim on a fixed small ball about \(w_*\) there is a constant \(C'\) such that
\[
           |A(w,x)|\le C' R^m e^{\Re\Phi(w,x)}.                       \tag{6}
\]
We give the estimates because the lower cutoff in (3) is smaller than the natural size of the large roots, and the argument for those estimates on a full projective disk need not apply to this restricted neighborhood.

Truncate the null sum to a band \(N\le\ell\le J_1\), where \(N=\lfloor c_0 R^\gamma\rfloor\), \(J_1=\lceil C_0 R^\gamma\rceil\), and denote it by \(A_B\). Choose a small fixed \(\epsilon>0\) with \(\Re\Phi(w,x)>10\epsilon R^\gamma\) on the original chart. The absolute sum on any of the fixed compacts used here for \(|X|\le R\) is \(\le e^{C R^\gamma}\) by the coefficient bound, also with any fixed polynomial in degree as a factor. The part below \(N\) is at most \(e^{\epsilon R^\gamma}\) and the part above \(J_1\) at most \(e^{-R^\gamma}\), choosing \(c_0\) small and \(C_0\) large. This follows by maximizing \(\ell\log(C R/\ell^{1/\gamma})\) and summing the geometric tail. These choices allow strict margins for factors polynomial in degree and \(e^{O(R^m)}\). Fix first \(s_0>0\) so small that all absolute sums at \(|X|\le s_0 R\) cost at most \(e^{\epsilon R^\gamma}\). Take \(c_0\) small enough that \(s_0^{-N}\le e^{\epsilon R^\gamma}\). Shrinking \(c_0\) further below causes no loss.

For each target \(w'\) in a smaller closed ball about \(w_*\) use a closed ball of fixed radius \(a\) about \(w'\) in the chart and set
\[
 W(w)=R^m\exp\big(\Re\Phi(w,x)+B|w-w'|^2R^\gamma\big),\qquad
 M=\max_{|w-w'|\le a,\ 0\le s\le1}
              \frac{|A_B(w,sx)|}{s^N W(w)} .
\]
At zero use the removable value. For \(s\le s_0\) the ratio is \(o(1)\) by the absolute sum at \(s_0\) with normalization, since \(s^{\ell-N}\) is increasing. On \(|w-w'|\ge a/2\) it is \(o(1)\) by taking \(B\) large, using the global estimate. If \(M\ge1\), take a maximizer. Then \(s\ge s_0\) and \(|A(w,sx)|\ge e^{7\epsilon R^\gamma}\) for large \(R\). We prove that any such sequence satisfies (3) with \(X=sx\).

Use the norm \(\sup_{0<s\le1}s^{-N}|f(sx)|\) on band polynomials in \(X\). The multiplier \(1/(\ell-h)\), \(h<N\), has norm at most \(1/(N-h)\) by the same integral as in the disk norm. For each fixed evaluation \(X=sx\) and parameter \(y\) as in (3), freeze the radial multiplier \(Z_\ell(ky/X)\). Its operator distance to identity is \(O(R^{-1})\) apart from a Taylor remainder bounded by \(e^{-c_1 N\log R}\) per coefficient, exactly as in the proof of (F) since \(|ky/X|^2/N=O(R^{-1})\). The remainder after summation is negligible by the global bounds with \(s^{\ell-N}\le1\).

For the angular change in \(S\) use (B) of that proof with \(w,q\) as above. The spinor change \(w\mapsto w+tq\) on \(|t|=\eta j/R^\gamma,\ 1\le j\le N/2\), with fixed small \(\eta\), stays in the ball at a maximizer and changes \(W\) by at most \(e^{C j}\) since \(\log W\) is Lipschitz with constant \(O(R^\gamma)\). By Cauchy estimation in \(t\) and the binomial multiplier bound \((C j/N)^j\) in segment norm, the \(y^{-2j}\) term then costs at most
\[
                       M W(w)\left(\frac{C R^{2\gamma}}
                                            {N j |y|^2}\right)^j .
\]
These sum to \(o(M W(w))\) in the range of (3). For \(j>N/2\), bound the angular coefficients individually by Cauchy on a fixed circle in the variable \(y^{-2}\), using the global absolute estimate; the tail is bounded by \(e^{C R^\gamma}\sum_{j>N/2}(C/|y|^2)^j=o(1)\) in segment norm. This proves the relative estimate at a maximizer after applying the frozen radial multiplier to the perturbed band and including the discarded degrees. Thus (3) holds.

Now (5) gives an upper bound by \(C R^m e^{\Re\Phi(w,sx)}\). On \(s_0\le s\le1\), the derivative in \(s\) of \(\Re\Phi(w,sx)\) is at least \(c_2 R^\gamma\) by the positive leading term of degree \(\gamma\). Taking \(c_0\) small enough that \(N/s_0<c_2 R^\gamma\), the function \(\Re\Phi(w,sx)-N\log s\) is increasing. Therefore \(M\le C\) at these maxima, uniformly in the target and sequence (any failure gives an unbounded sequence of such maxima). The same conclusion holds for \(M<1\). We have proved (6) and also
\[
              |A_B(w,sx)|\le C s^N R^m e^{\Re\Phi(w,x)}
                \quad(0\le s\le1)                                    \tag{7}
\]
on the smaller ball by using each \(w\) as target.

The holomorphic functions \(G_R(w)=R^{-m} A(w,x)e^{-\Phi(w,x)}\) are uniformly bounded on this ball. At the original maximizing points \(w_s\to w_*\), they are bounded away from zero by (5). By Cauchy's derivative estimate, there is a fixed ball about \(w_*\) on which they are bounded away from zero, with uniformly bounded derivatives on a slightly smaller ball. No inference that the maximum has a holomorphic parameter selection is needed.

### Recovering the scattered field for intermediate roots

We show at the maximizing points with their ordinary frames that
\[
               R^\delta\le |y|\le R^{\gamma/2+\delta}                \tag{8}
\]
is impossible for roots. In what follows \(X=x\), \(w=w_s\) and \(q\) is the bounded spinor of the ordinary complement at this point. For \(\ell\ge0\) put \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\), and for spinors \(z\) set
\[
  U(z)=\sum_{\ell\ge0} b_\ell^{-1} x^\ell Z_\ell(k y/x)H_\ell(V(z)).
\]
The parameter \(y\) in this function is fixed when integrating. The exact identity is
\[
         S(x,y)=\frac1\pi\int_{-\pi/2}^{\pi/2}
                      U(w\cos\theta+(q/y)\sin\theta)\,d\theta .       \tag{9}
\]
Indeed the mean of the homogeneous binary form of degree \(2\ell\) in (9) is \(b_\ell H_\ell(V(w)+V(q)/y^2)\) before division by \(b_\ell\). This follows by testing the spanning powers of null linear forms as in (B) of the included proof and averaging a power \((a\cos\theta+b'\sin\theta)^{2\ell}\). Uniform convergence on compact sets follows from the coefficient estimate.

Uniformly on a sufficiently small fixed complex neighborhood of \(w_*\), for the whole range (8), we have
\[
   U(z)=R^m e^{\Phi(z,x)}
          \sqrt{\pi\gamma\phi(z,x)}\big(G_R(z)+o(1)\big),             \tag{10}
\]
using the square root on the positive real half-plane. We provide the details of the multipliers. Use
\[
       b_\ell^{-1}=(\ell+1/2)\int_0^1 t^\ell (1-t)^{-1/2}\,dt,
\]
by the beta integral. On the band, multiplication by \(\ell+1/2\) is the differential operator \((z\cdot\partial_z)/2+1/2\) on the spinor argument. By (7), taking Cauchy radii comparable to \(R^{-\gamma}\) in this argument, the resulting sum at \(s x\) has bound \(C R^\gamma s^N R^m e^{\Re\Phi(z,x)}\). The weight changes by at most a constant factor. Integration at \(t s x\) therefore bounds the band with \(b_\ell^{-1}\) in segment norm by \(C R^{\gamma/2} R^m e^{\Re\Phi(z,x)}\), using \(\int_0^1 t^N(1-t)^{-1/2}dt=O(N^{-1/2})\). The radial multiplier differs from identity by \(O(|y/x|^2/N)=o(1)\) in that norm up to the same negligible Taylor error as above. The omitted bands are negligible also with the square-root growth of \(b_\ell^{-1}\) and the factor \(e^{2k|y/x|}\).

For the leading term at \(s=1\) without the radial multiplier, the part \(t\le1-\eta\) with small fixed \(\eta>0\) is exponentially smaller than the indicated scale by (7) and the derivative estimate. For \(t\) near one use \(A(z,tx)=A(\sqrt t z,x)\). On this smaller chart the representation by \(G_R\) and its differentiation apply; restoring the discarded bands there incurs exponentially small error. The homogeneous leading term satisfies \(\phi(\sqrt t z,x)=t^\gamma\phi(z,x)\). All lower polynomial coefficients of \(\Phi\) are holomorphic and bounded with bounded derivatives here. Thus
\[
 \Re\{\Phi(\sqrt t z,x)-\Phi(z,x)\}\le-c_3 R^\gamma(1-t),
\]
and for \(t=1-\rho/R^\gamma\) the exponent difference is \(-\gamma\rho\,\phi(z,x)/R^\gamma+o(1)\) uniformly at bounded \(\rho\). The Euler derivative of the exponent in the integrand has leading term \(\gamma t^\gamma\phi(z,x)\) and error \(O(R^{\gamma-1})\), while \(G_R\) has bounded derivatives. Dominated convergence with the integrable weight \(\rho^{-1/2}e^{-c_3\rho}\), equivalently on every convergent subsequence of the scaled leading coefficient, yields (10) by the complex Laplace integral of \(\rho^{-1/2}\). All error estimates in the bracket are absolute and uniform.

### A single Gaussian contribution

Write \(w_R=w_s\) for the maximizing spinor in (9). The phase on a fixed small complex disk about \(\theta=0\) is
\[
          f_R(\theta)=R^{-\gamma}
           \Phi(w_R\cos\theta+(q/y)\sin\theta,x).
\]
Uniformly for (8) this tends with all derivatives on smaller disks to
\[
             f_\infty(\theta)=\alpha\cos^{2\gamma}\theta,\qquad
                \alpha=ik(d\cdot v_*)\lambda_*\xi^\gamma>0 .
\]
Here \(\alpha\) equals the positive limit of \(L/R^\gamma\) by (1), and the homogeneity gives the displayed cosine power. The limiting second derivative at zero is \(-2\gamma\alpha\). Thus there is a unique critical point \(\theta_R=o(1)\) on a sufficiently small fixed disk for large \(R\), by Rouché's theorem for the derivative. Take a fixed sufficiently small \(\eta>0\); deform the segment \([-\eta,\eta]\) to \(\theta_R+[-\eta,\eta]\) with two short straight end connectors. The integrand is entire in \(\theta\). All these short pieces stay in the chart for (10). On the shifted segment the real part drops from the critical point by at least \(c_4|\theta-\theta_R|^2\), by the uniform second derivative bound. The connectors have a fixed strict deficit for large \(R\).

The rest of the real integration interval contributes exponentially less. We give the bound since global growth in other spinor directions need not be the local value. Choose a fixed \(a_0>0\) small. Where \(|\cos\theta|\ge a_0\) write the spinor as \(\cos\theta\,z'\), with
\[
                   z'=w_R+q\tan\theta/y=w_R+O(R^{-\delta}/a_0).
\]
On the band the sum equals the sum at \(z'\) evaluated at \(s x,\ s=\cos^2\theta\), with the original frozen argument \(ky/x\) in the radial multiplier. The segment bound in the proof of (10) after application of both multipliers is \(C R^{m+\gamma/2}s^N e^{\Re\Phi(z',x)}\) up to negligible absolute Taylor errors. Uniformly \(\Re\Phi(z',x)=(\alpha+o(1)) R^\gamma\); away from \((-\eta,\eta)\), \(s^N\le e^{-c_5 R^\gamma}\). The discarded bands cost at most \(e^{\epsilon R^\gamma}\) up to fixed factors with the earlier strict margins. Where \(|\cos\theta|<a_0\) the spinor has norm \(O(a_0)+o(1)\), hence by homogeneity the absolute sum is bounded by \(\exp((C a_0^{2\gamma}+o(1))R^\gamma)\) using the growth estimate and \(e^{2k |y/x|}\). Taking \(a_0\) small proves the strict deficit everywhere required.

Apply (10) on the shifted segment. After dividing by \(R^{m+\gamma/2}\) and the exponential, the amplitude there is
\[
                 \sqrt{\pi\gamma\,\phi(z,x)/R^\gamma}\,
                                 (G_R(z)+o(1)),
        \qquad z=w_R\cos\theta+(q/y)\sin\theta .
\]
Its leading term has uniformly bounded derivatives and modulus bounded below at the critical point. On setting \(\theta=\theta_R+R^{-\gamma/2}h\), the exponent after subtraction of its critical value tends to \(-\gamma\alpha h^2\) on bounded intervals of real \(h\), with the uniform Gaussian domination already proved. The integral consequently equals \(R^m e^{R^\gamma f_R(\theta_R)}\) times the leading amplitude at the critical point times \(\sqrt{\pi/(\gamma\alpha)}/\pi\), with an additive \(o(1)\) inside that final scaled factor. This is a single nonzero contribution, uniformly in (8). In particular
\[
                         \log |S(x,y)|=(\alpha+o(1))R^\gamma.
\]
On the other hand the logarithm of the modulus of the right side of (E) in (8) is bounded above by \(O(\log R+R^{\gamma+2\delta-1})=o(R^\gamma)\). Thus (8) contains no roots.

### Determinants and return to the wall

At these maximizing points there are now at most \(K\) roots with \(|y|>R^\delta\), by (8) and the upper-range analysis. Take \(n>K\) sufficiently large to meet (7) of the transform, possible since \(\delta<1/(1+b)\). The upper bound for the determinant in its proof holds at the moving frame, since (3) there and the root size bound are uniform on compact frame sets. Specifically for each sufficiently large fixed shift \(j\) the bound is
\[
                C_j R^{[K/(1-b)+(n-K)\delta]j+C_n}.
\]
The polynomial order of vanishing at \(X=0\) is at least \(n(j-1-b)/(1+b)\). If this determinant were a nonzero polynomial on the frame variety and \(X\), its leading coefficient would be nonzero at the limiting frame by our initial choice, and all lower coefficients remain bounded. Thus even on this moving sequence it must have growth of at least the indicated order of vanishing. This contradicts the strict exponent inequality for every sufficiently large \(j\). Therefore (5) of the power sum transform holds identically for all those shifts. The rank argument of the transform proves algebraicity of \(D\).

For each realization we may choose a component containing an open lifted wall patch as in the final angular appendix. Its image by \((t,\omega)\mapsto t\omega\) has irreducible Zariski closure of dimension two since the map is a two-sheeted algebraic cover over \(z\cdot z\ne0\). The singular locus cannot contain the real analytic patch by its complexification and the dimension bound. The closure agrees with its conjugate by the same identity on the smooth real patch, so its irreducible polynomial can be scaled to be real. This gives the claimed wall patch.

## Included proofs
# Integer growth order at a physical puncture

### Integer growth statement

Under the physical hypotheses of the Appendix, write \(V(w)=(w_1^2-w_2^2,i(w_1^2+w_2^2),2w_1w_2)\). Use its \(H_\ell\) and put
\[
 A(v,x)=\sum_{\ell\ge0} H_\ell(v)x^\ell,\quad
 L(R)=\log\max\{e,\ |A(V(w),x)|:\ |w|=1,\ |x|\le R\}.
\]
The maximum with \(e\) means the maximum of \(e\) and all the indicated moduli. Take \(D\) as in that Appendix. Suppose
\[
                1<\gamma=\limsup_{R\to\infty}\frac{\log L(R)}{\log R}
                           <\infty .
\]
Then \(\gamma\) is an integer and \(0<\limsup L(R)/R^\gamma<\infty\). In particular the scattered harmonic coefficients obey (1) of the Appendix with \(g=\gamma\). Furthermore, in the notation of that power sum transform, the degree in \(x\) of \(P_{2j}\) over the frame variety equals \((\gamma+1)j\) for every sufficiently large integer \(j\), and
\[
                       \limsup_{l\to\infty}h_l/l
                                      =(\gamma-1)/(\gamma+1).
\]
There is a sequence of frames and moduli at large positive growth with a nonempty bounded number of large transformed roots, all having the same leading square in the sense proved below. This is a restriction for one physical illumination, conditional on finite order greater than one. No hypothesis of algebraic dependence of the wall is made.

### Proof of integer growth

### Choosing a sequence and a generic direction

All constants in the proof are for fixed physical data. We use \(H_\ell\) also off the null cone. Put \(M_\ell=\max_{|w|=1}|H_\ell(V(w))|\). On each fixed compact set the estimate
\[
                        |H_\ell(z)|\le C^{\ell+1}M_\ell                 \tag{A}
\]
holds. Indeed for any spinors \(w,q\),
\[
 [Y^a]H_\ell(V(w)+Y V(q))
   =\frac{\binom{\ell}{a}}{\binom{2\ell}{2a}}
                      [s^{2a}] H_\ell(V(w+s q)).                       \tag{B}
\]
The identity follows on \((V(h)\cdot z)^\ell\) from \(V(h)\cdot V(w)=-2\det(h,w)^2\); they span the harmonic polynomials since the binary powers on restriction span the \(2\ell+1\) dimensional binary space and that is the dimension of the harmonic space. Real unit vectors are sums of two bounded null vectors by taking half of the vector plus or minus \(i/2\) times a real perpendicular unit vector. The parametrization is onto by taking square roots of the first two circular combinations, and bounded null vectors lift to bounded spinors. Apply (B) on \(|s|=1\) and sum to give the estimate on the sphere. Polarization costs at most \(\ell^\ell/\ell!\) on real unit inputs by the signed polarization formula and complexification then costs at most a fixed exponential on compacts. This proves (A). Cauchy gives \(M_\ell R^\ell\le\exp L(R)\); using \(R=\ell^{1/g}\) with any fixed \(g>\gamma\) proves (1) of the Appendix for that \(g\). We can thus use its conclusions for one fixed such \(g\) and an integer \(p>g\). These estimates also justify all entire sums. In the physical problem the expansion comes from separation on each positive sphere; the normalized outgoing Hankel multiplier is the one displayed in the Appendix. Its convergence to one at each fixed argument follows by dominated convergence in its finite sum, giving infinite radial convergence for the null series from separation at arbitrarily small real radii and polarization.

Use a sequence \(R\to\infty\) with
\[
       L(R)=R^{\gamma+o(1)},\qquad L(C_0 R)\le C_0^{\gamma+1} L(R),    \tag{C}
\]
where \(C_0\) is a sufficiently large fixed absolute constant as specified below. If \(L(R)/R^\gamma\) is unbounded, start on a sequence on which it tends to infinity. Otherwise start on any sequence realizing the order. From each starting point replace \(R\) by \(C_0 R\) while the second condition fails. The iteration stops by finite order, preserves the lower bound on the logarithmic exponent up to the starting error, and preserves the divergence of the type ratio in the first case.

Take maximizing unit spinors for \(L(R)\) with maximizing \(x_0,\ |x_0|=R\). Pass to a subsequence where the spinors tend to a unit spinor. We can choose a **fixed** spinor \(w_0\), \(1/2<|w_0|<2\), on a further subsequence, such that
\[
                       \log |A(V(w_0),x_0)|\ge L(R)/2 .
\]
Indeed in a fixed small real four-dimensional ball about each maximizing spinor, the mean of the log modulus is at least the centre value by subharmonicity, and the upper bound there is \(L(4R)\le C L(R)\). Thus the sets achieving half the value have measure bounded below inside a common bounded annulus, and their limsup has positive measure. We may in addition avoid any prescribed countable union of proper complex algebraic subsets. In particular \(d\cdot V(w_0)\ne0\), the exceptions for all the top derivatives in (4) of the Appendix are avoided, and we choose a complementary null vector \(u_0\), \(2V(w_0)\cdot u_0=1\), at which **every** nonzero leading coefficient of \(P_j\) in \(x\), \(j>2p\), is nonzero. For the last condition exclude first the projective directions where a coefficient vanishes for all complements, then avoid countably many exceptional values on the affine spinor parameter line of complements. These are proper exclusions by the same rational parametrization as in the Appendix.

Put \(r_0=1/\log R\), take a fixed unit spinor \(w_1\) independent of \(w_0\), and set
\[
 h(s)=1-|s|^2/r_0^2,\qquad w_s=h(s)(w_0+s w_1),\qquad v_s=V(w_s)
                          \quad (|s|\le r_0).
\]
Maximize \(|A(v_s,x)|\) over this disk and \(|x|=R\), calling its logarithm \(L\). Thus \(L(R)/2\le L\le C L(R)\). The maximizing \(s\) has \(|s|\le b_0 r_0\) for an absolute \(b_0<1\) for large \(R\). To see this, for each \(\ell\) let \(N_\ell=\sup_s |H_\ell(v_s)|\). The unweighted binary polynomial in \(s\) has degree at most \(2\ell\) so its maximum up to \(r_0\) is bounded by \(2^{2\ell}\) times its maximum up to \(r_0/2\), where \(h\ge3/4\). Thus outside \(b_0 r_0\) one has \(|H_\ell(v_s)|\le 2^{-\ell}N_\ell\) for \(b_0\) sufficiently near one. Also \(N_\ell R^\ell\le e^L\) by Cauchy. The sum of the first \(\lfloor L/\log^2 R\rfloor\) degrees is at most \(e^{o(L)}\) by bounded coefficients on fixed compacts. Summing the remaining geometric estimates proves the assertion.

Keep these maximizing \(s,x\) and write \(v=v_s\), passing to a subsequence on which \(v\to c V(w_0),\ c>0\), \(x/R\) converges. Use the ordinary complementary vector \(u=u_0/(2v\cdot u_0)\). All the nonvanishing chosen above persists at this limit by the scaling covariance in the Appendix. In differentiations in the variable \(X\) below, the frame is held fixed at its value for this \(R\).

### A uniform bound for all transformed roots

For this ordinary frame, and also for complementary spinors of size \(O(\log R)\), we claim for \(|X|\le2R\), \(X\ne0\), that
\[
                 y\in Y(X)\quad\Longrightarrow\quad
                           |y|\le C\sqrt{R L}.                         \tag{D}
\]
The constant in front of \(\log R\) can depend on the limiting frame. Here is a proof keeping track of the dilation in (C). Use the angular rotation annulus in the Appendix, with central norm \(W\). The rotations have uniformly bounded norm, and the boundary lower bound for \(|d\cdot\omega-1|\) is at least \(5W\). On it, for \(|t|\ge W/(B R)\) with a large fixed \(B\), one has
\[
                 \log^+ |A_\pm(1/t,\omega)|\le C_B L+C k |t|.
\]
Indeed bound the stripped finite multipliers by \(e^{k|t|}\) and sum the harmonic powers by (A) and the coefficient bound at \(C_0 R\). Take \(C_0\) large enough in terms of \(B\), the absolute norm bound in (A) on the complex unit ball and the rotation constants, so a geometric tail is available. On the locus of zeros use the two incident equations. For \(W\) large this bounds \(k|\Im(t(d\cdot\omega-1))|\) by \(C_B L+C k|t|\) when \(|t|\ge\max(1,W/(B R))\). Below that threshold the trivial bound is \(Ck(W+W^2/(B R))\). To bound the term depending on \(|t|\), use the full angular modulus estimate of the Appendix.

Set \(T(W)=\sup\{|t|:(t,\omega)\in D,\ |\omega|\le W\}\), taking zero for the empty set. The tangent argument of the Appendix with
\[
             M_W=C_B L+C k(T(C_1 W)+W+W^2/(B R))
\]
gives, at every centre of norm \(W\) above the fixed threshold,
\[
         |t|\le C_B' L/W + C_2(1+ W/(B R)+T(C_1 W)/W).
\]
Here \(C_1,C_2\) are absolute geometric constants independent of \(B\) and \(C_2\) in particular is independent of \(k\), by cancellation in the tangent inversion. The Appendix already gives \(T(C_1 W)=O(W^b)\), \(b<1\), so the last term is harmless. If \(|y|\ge\sqrt{RL}\), \(W=|yv+u/y|\) lies between absolute positive multiples of \(|y|\) since the chosen spinors are in fixed bounds and \(u=O(\log^2 R)\). Now \(|t|\ge |y|/(2R)\) gives (D) on choosing \(B\) sufficiently large absolutely, then \(C_0\) as specified. This uses \(L/R\to\infty\). All fixed coefficient estimates on bounded spinor sets of norm at most 10 below can also be accommodated by enlarging the initial \(C_0\) absolutely.

### The scattered sum near a maximum

Fix \(\delta=1/10\). With \(u'=V(q)\) complementary at \(v\), write
\[
 S(X,y)=\sum_{\ell\ge0} X^\ell Z_\ell(k y/X)
                          H_\ell(v+u'/y^2),\qquad
 \mathcal E(X,y)=ik\big((d\cdot v)y^2+d\cdot u'\big)/X .
\]
On \(Y(X)\) for that frame,
\[
                         S(X,y)=-(y/X)e^{\mathcal E(X,y)}.             \tag{E}
\]
For any fixed \(C_3\), uniformly for \(|X-x|\le c_* R/L\) with \(c_*\le1\) and \(|y|\le C_3\sqrt{R L}\),
\[
                         S(X,y)=A(v,X)+o(e^L)                         \tag{F}
\]
in the following two ranges:
* \(|q|=O(\log R),\quad |y|\ge R^{\gamma/2+\delta}\);
* \(|y|\ge R^\delta\), with \(q\) within \(R^{-A_0}\) along the complementary spinor line of the special choice below, for \(A_0=2\gamma+4\). More precisely this means \(q=q_*+z w_s,\ |z|\le R^{-A_0}\).

To define \(q_*\), normalize
\[
            h(s)\{B'(w_0+s w_1)+w_1\},\quad
            B'=2\partial_s\log h(s)
\]
by a scalar to give \(-4\det(w_s,q_*)^2=1\). This scalar is bounded above and below by positive constants in modulus since \(|s|\le b_0 r_0\) and \(w_0,w_1\) are independent. The spinor is \(O(\log R)\). If \(w_s+\tau q=a(\tau) w_{s'}\) with \(|s'|<r_0\), then in this second range
\[
          \log |a(\tau)|\le C\log^2 R\,|\tau|^2+C R^{-A_0}|\tau|
\]
for \(|\tau|\le c/\log R\). Indeed dividing by the first coordinate in the basis \(w_0,w_1\) gives \(s'=s+\lambda\tau/(1+(\lambda B'+z)\tau)\) for the normalizing scalar \(\lambda\). The linear term in \(\log|1+(\lambda B'+z)\tau|+\log h(s)-\log h(s')\) is \(\Re(z\tau)\). In the first range with arbitrary such \(q\), the same chart gives a bound \(C\log^2 R\,|\tau|\) for \(|\tau|\le c/\log^2 R\).

We prove (F). Truncate to \(N=\lfloor L/\log^2 R\rfloor\le\ell\le J=\lceil C_4 L\rceil\). Smaller degrees are bounded in absolute sum by \(e^{o(L)}\) since \(k |y/X|=O(\sqrt{L/R})\), \(|Z_\ell(b')|\le e^{2|b'|}\), and the angular argument is bounded. Larger degrees cost at most \(e^{-L}\) by (C), (A) and Cauchy at \(C_0 R\) for sufficiently large fixed \(C_4\). This also holds for the pure null sums on the full spinor disk. The null band polynomial on \(|X|\le R\) has norm at most \(2e^L\) for every \(s\) in the disk, and on \(|X|\le R(1+2/L)\) at most \(C e^L\) by the exterior polynomial inequality with degree \(J\).

For clarity about estimates on multipliers, on polynomials with degrees between \(N,J\), with a disk sup norm, multiplication of the \(\ell\)-th coefficient by \(1/(\ell-c')\) for real \(c'<N\) has norm at most \(1/(N-c')\). Integrate the polynomial at \(t X\) against \(t^{-c'-1}\) over \(0<t<1\), using the zero of order \(N\) at zero. With the parameter \(b'=ky/X\) frozen at the point of evaluation, \(Z_\ell(b')\) acts by the identity plus \(o(1)\) in this norm. Indeed use its Taylor expansion through degree \(2\lfloor N/4\rfloor\)
\[
         \sum_{a=0}^{\lfloor N/4\rfloor}
                  \frac{(b')^{2a}}{2^a a!\prod_{h=1}^a (2\ell-2h+1)} .
\]
The equation \(Z''-2\ell Z'/b'+Z=0\) obtained from the finite sum gives these coefficients and vanishing odd coefficients in this range. Cauchy's estimate at radius \(N\) with \(e^{2N}\) gives an error \(O(e^{-cN\log R})\) per degree by \(|b'|\le C\sqrt{L/R}\), absorbing even the cost \(J\) of summing individual coefficients. The nonconstant Taylor terms cost at most \(\exp(C|b'|^2/N)-1=o(1)\) by the multiplier bound.

Apply (B) to the band polynomial at \(w_s+\tau q\) on the same enlarged \(X\)-disk. Its norm there is bounded by \(C e^L\max(1,|a(\tau)|^{2J})\) by the spinor representation and the polynomial inequality. In the first range the coefficient of \(\tau^{2h}\), \(1\le h\le N/2\), therefore costs at most \(C e^L(C J\log^2 R/h)^{2h}\) by Cauchy. In the second range it costs at most \(C e^L(C J\log^2 R/h)^h\) by using radius \(c\sqrt{h/J}/\log R\). The extra linear error is harmless since \(J R^{-A_0}\to0\). Now
\[
       \binom{\ell}{h}/\binom{2\ell}{2h}
                  =\frac{(2h)!}{4^h h!}
                        \prod_{a=0}^{h-1}(\ell-a-1/2)^{-1}
\]
has multiplier norm \(\le(C h/N)^h\). After multiplying by \(|y|^{-2h}\), the sum over these \(h\ge1\) is \(o(e^L)\) since \(J^2\log^4 R/(N |y|^2)=o(1)\) in the first range, and \(J\log^2 R/(N |y|^2)=o(1)\) in the second. For \(N/2<h\le\ell\le J\) apply the first, arbitrary-complement Cauchy estimate to one degree with radius \(c h/(\ell\log^2 R)\), using \(N_\ell R^\ell\le e^L\). Even without the binomial improvement each term is bounded by \(C e^L (C J\log^2 R/(h|y|))^{2h}\), summable with negligible cost in both ranges. Thus the angular perturbation is \(o(e^L)\) in band norm. Applying the frozen radial multiplier finishes (F).

The null sum is \(O(e^L)\) on \(|X-x|\le R/L\) by the band norm, so for a small fixed \(c_*>0\), \(|A(v,X)|\ge e^L/2\) on \(|X-x|\le c_*R/L\) by Cauchy's estimate. Put \(\mu=x A_x(v,x)/A(v,x)\); then \(|\mu|=O(L)\). At \(X=x\) in the large annulus \(|y|\asymp\sqrt{RL}\), (F) and Cauchy in both variables give
\[
           X S_X/S=\mu+o(L),\qquad y S_y/S=o(1).                       \tag{G}
\]
Only large annuli of fixed relative widths are used for these derivatives. In particular \(\Re\mu=\mu\ge0\) by angular maximality and radial monotonicity at this point, though just its bounded ratio to \(L\) is needed.

### Nonempty large group and its first variation

By (D), (E), (F), for every \(X\) in the small disk about \(x\), each root above the respective lower cutoff in (F) must satisfy
\[
       \Re\!\left(ik(d\cdot v)y^2/(X L)\right)=1+o(1),\qquad
                    c_5\sqrt{R L}\le |y|\le C_5\sqrt{R L},            \tag{H}
\]
uniformly, taking real logarithms of moduli and using the polynomial bounds on all parameters. The upper constant can be chosen strictly larger than needed, and the lower one strictly smaller. The first range cutoff lies strictly below this annulus since \(\delta<1/2\). The number of such large roots is constant when \(X\) varies in this disk or \(q\) travels on a segment between any of the special choices and the ordinary one with fixed determinant. Indeed the two annulus boundaries are free of roots throughout, the segment is \(O(\log R)\), and the argument principle applies to the holomorphic product \(B_X(y)\) constructed in the Appendix. Either lift of the ordinary complement can be used to match determinant.

The number is positive for large \(R\). Otherwise at \(X=x\) for the entire small disk of special complements all roots have \(|y|< R^\delta\). To use (3) there note that its proof for the bound on unit and smaller circles needs just (11) in the Appendix and zero mean beyond all roots. With \(u'=O(\log^2 R)\) the right side in that estimate gains only a fixed power of \(\log R\) by (10). Consequently
\[
                 |P_j(x;v,u')|\le C_j R^{p+1+\delta j}
\]
for each fixed sufficiently large \(j\). In (4) of the Appendix use a bounded reference spinor for the ordinary complement, with centre on the parameter line of size \(O(\log R)\) at the special complement. The proof still works because all lower polynomial powers differentiated at that centre cost only fixed powers of \(\log R\), and the top derivative is independent of the centre. The limiting direction was chosen to avoid its zeros. Hence the maximum is at least \(c_j R^{L_j-A_0 d_j}\) for the sequence in that result. Since \(L_j/j\to 1/(1-\kappa)\ge1\) and \(d_j=o(j)\), a fixed large member contradicts the upper bound. This proves positivity.

Use the ordinary complement henceforth. At \(X=x\) every large root is a simple zero in \(y\) of the plus total by (E), (G), (H), since the logarithmic derivative of the right side in \(y\) multiplied by \(y\) is \(1+2ik(d\cdot v)y^2/x\) of size comparable to \(L\). Therefore it is simple also on the reduced divisor and varies holomorphically locally with \(X\), by local division. Define
\[
                    Z=ik(d\cdot v)y^2/(x L).
\]
For each such branch put \(D_y=x y'(x)/y(x)\). Differentiating (E), evaluated only on that branch, gives
\[
 \mu+o(L)+o(1)D_y=D_y-1+L Z(2D_y-1)-ik(d\cdot u)/x .
\]
Thus uniformly
\[
                   2D_y=1+\frac{\mu}{L Z}+o(1).                      \tag{I}
\]
There is no differentiated asymptotic identity at a moving maximum in this step.

### Limiting moments on a vertical line

Write \(N_R\) for the number of large roots. It is positive and polynomially bounded by (3) or the unit circle counting estimate in its proof. Pass to a subsequence so that
\[
          \log N_R/\log R\to s\ge0,\qquad \mu/L\to q\in[0,\infty)
\]
and the probability measures of the \(Z\)'s, with equal weights \(1/N_R\), converge weakly to \(\nu\). By (H) the support is on a compact vertical segment \(\Re Z=1\). Put \(m_j=\int Z^j\,d\nu\).

For every sufficiently large fixed integer \(j\), the small roots contribute \(o((R L)^j)\) to \(P_{2j}(x;v,u)\) and to \(x\,\partial_x P_{2j}\). Indeed on the whole disk \(|X-x|\le c_* R/L\) the contribution to the power sum is \(O_j(R^{p+(\gamma+2\delta)j})\) by (3) and the gap. It is holomorphic by subtracting the trace of the large group from \(P_{2j}\); this large trace is holomorphic by the fixed annulus contour integral with logarithmic derivative, including at collisions. Differentiating by Cauchy thus costs only \(O(L)\) after multiplication by \(x\), absorbed by the gap \(1-2\delta>0\) for large fixed \(j\). Consequently at the maximizing point, with \(E=x L/(ik(d\cdot v))\),
\[
 \frac{P_{2j}}{N_R E^j}\longrightarrow m_j,\qquad
 \frac{x\partial_x P_{2j}}{N_R E^j}
                \longrightarrow j(m_j+q m_{j-1})                     \tag{J}
\]
by (I). The normalization is taken after differentiation.

For a nonzero polynomial \(P_{2j}\), let \(D_{2j}\) denote its degree in \(x\). Our choice of frame gives a leading coefficient bounded away from zero along the subsequence and bounded lower coefficients. Thus \(x\partial_x P_{2j}/P_{2j}\to D_{2j}\), and whenever \(m_j\ne0\), comparison of powers in (J) gives
\[
                              D_{2j}=(\gamma+1)j+s.
\]
If \(m_j=0\) the derivative limit in (J) must be zero too, whether or not \(P_{2j}\) vanishes identically. Hence for all sufficiently large \(j\),
\[
                        (\gamma j+s)m_j=j q m_{j-1}.                 \tag{K}
\]

No tail of these moments can vanish. Indeed on the vertical segment the polynomials in \(Z\) are uniformly dense in continuous functions by real polynomial approximation in the imaginary coordinate, and \(Z\) never vanishes. Thus \(q>0\) and all sufficiently high moments are nonzero. We show that (K) requires \(s=0,\ q=\gamma,\ \nu=\delta_1\). For \(s>0\) set \(\alpha=s/\gamma,\ r=q/\gamma\), and let \(\tau\) be the law of \(r t\) for \(0<t<1\) with density \(\alpha(1-t)^{\alpha-1}dt\). For \(s=0\) use the point mass at \(r\). Its moments are positive and satisfy (K) by a single integration by parts or by evaluation of the point mass. Thus the moments of \(\nu\) on a tail are those of \(c\tau\) for a fixed \(c\ne0\). The difference multiplied by a sufficiently high power of \(Z\) annihilates every polynomial. It is zero: the union of the vertical segment and the real interval \([0,r]\) has connected complement and empty interior, so polynomial approximation applies. Alternatively, its Cauchy transform vanishes near infinity by expansion, then off the union by connectedness, then almost everywhere by planar measure zero; the distributional \(\partial_{\bar z}\) identity for the locally integrable Cauchy kernel gives zero measure. Since \(\nu\) and \(\tau\) have no mass at zero, \(\nu=c\tau\). Comparing supports and mass proves the assertion.

We conclude \(D_{2j}=(\gamma+1)j\) for every sufficiently large integer \(j\), and subtracting successive degrees proves integrality of \(\gamma\). In particular, at this stage we only use concentration in the weak sense. To get an actual bound on the number, (J) gives for two consecutive sufficiently large indices
\[
               \frac{P_{2j+2}}{P_{2j}}=(1+o(1))E .
\]
Their leading coefficients tend to nonzero limits, so taking moduli and comparing degrees gives \(L/R^\gamma\) tending to a finite strictly positive number on this subsequence. Then (J) for one of the indices gives bounded \(N_R\). Weak concentration now implies \(Z\to1\) uniformly over every large root on this sequence.

Since \(L\) and \(L(R)\) are comparable, the conclusion on this subsequence proves positive limsup type and rules out the unbounded type sequence permitted in (C). Hence \(L(R)=O(R^\gamma)\) globally. Cauchy and (A) give the coefficient bound with \(g=\gamma\). Finally the degree cutoff in (2) of the Appendix, for \(P_{2j}\) of degree \((\gamma+1)j\), requires \(h_{(\gamma+1)j}\ge(\gamma-1)j\). The degree estimate with \(g=\gamma\) gives the reverse limsup bound, completing the proof.

## Appendix. Power sum transform and angular estimate
# A power sum transform for a simultaneous divisor at a physical puncture

### Power sum hypotheses and conclusions

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the notation of the Appendix on the full complex unit quadric \(\mathcal Q\), and suppose the measured scattered wave continues to all real points off the centre \(o\). Take one irreducible hypersurface \(D\) of simultaneous zeros, reduced, for example one carrying an open piece of the physical wall. In centred coordinates with incident phase normalized to one, write the scattered part multiplied by \(t\) as
\[
 \sum_{\ell\ge0} Z_\ell(kt)t^{-\ell}H_\ell(\omega),\qquad
 Z_\ell(b)=e^{ib}\sum_{i=0}^\ell\frac{2^i(\ell)_i}{(2\ell)_i}\frac{(-ib)^i}{i!}.
\]
Here \(H_\ell\) are complex homogeneous harmonic polynomials and the factorials in parentheses are falling, with ratio one at \(i=0\). Assume for some \(g>1\)
\[
                 |H_\ell(z)|\le (C_K/\ell^{1/g})^\ell
                 \quad(\ell\ge1,\ z\in K)                            \tag{1}
\]
on every compact set. Write \(b=(g-1)/(g+1),\ a=1+b\). For integers \(l>g\) define
\[
                   S_l(\omega)=\sum_{(t,\omega)\in D}t^l .
\]
Use fibre intersection multiplicities throughout. Put \(h_l=\deg_{\mathcal Q}S_l\), the minimum polynomial degree, with \(-\infty\) for zero.

For any complex null pair \(v,u\) with \(2v\cdot u=1\), put \(\omega(y)=yv+u/y\) on \(\mathbb C^*\). For each \(x\ne0\) let \(Y(x)\) be the multiset of \(y\ne0\) such that
\[
                  (y/x,\omega(y))\in D.
\]
Fix an integer \(p>g\) and use integers \(j>2p\).

1. \(S_l\) is polynomial of degree \(\le b l+a\), with locally uniformly summable absolute powers. The multisets \(Y(x)\) are discrete with bounded modulus. For \(x\ne0\) their power sums are polynomials in \(x\) given exactly by
\[
       P_j(x;v,u)=\sum_{y\in Y(x)} y^j
          =\sum_{l\ge p}\frac{j}{l}\,x^l
                   [y^{l-j}]\,S_l(yv+u/y).                           \tag{2}
\]
Only \((j-a)/(1+b)\le l\le(j+a)/(1-b)\) can contribute. Moreover for \(R\ge2,\ R/2\le|x|\le2R\),
\[
       \sum_{y\in Y(x),\, |y|\le T}|y|^j
                 \le C_j R^{C_*} T^j\qquad(T\ge1),                  \tag{3}
\]
uniformly on compact families of frames. Here \(C_*\) is independent of \(j\).

2. Infinitely many \(S_l\) are nonzero. Put
\[
                 \kappa=\limsup_{l\to\infty} h_l/l \in[0,b].
\]
There are arbitrarily large \(j\) for which \(P_j\) has degree \(L_j\) in \(x\) over the frame variety, with \(L_j/j\to1/(1-\kappa)\) along this sequence. Its top coefficient has degree \(o(j)\) in the choice of complementary vector in the following sense. Put \(V(s_1,s_2)=(s_1^2-s_2^2,i(s_1^2+s_2^2),2s_1s_2)\). Write \(v=V(w)\) and \(u=V(q+z w)\) with \(-4\det(w,q)^2=1\). The top coefficient is polynomial in \(z\) of degree \(d_j=o(j)\). For fixed \(j\) in this sequence, off a finite set of projective directions of \(w\), every fixed \(A>0\) and \(|x|=R\) one has
\[
       \max_{|z-z_0|\le R^{-A}} |P_j(x;v,V(q+z w))|
                          \ge c_j R^{L_j-A d_j}                    \tag{4}
\]
for large \(R\), uniformly on compact frame sets avoiding these exceptions and for bounded \(z_0\). Constants can depend on that compact set. No uniformity in \(j\) is claimed.

3. A useful finite-rank test follows. Suppose on a nonempty open set of frames all sufficiently high shifted Hankel determinants of a fixed size \(n\) vanish identically in \(x\), meaning
\[
           \det(P_{j+i+k})_{0\le i,k<n}=0
                           \quad\text{for every }j\ge j_0>2p.         \tag{5}
\]
Then \(D\) is algebraic. It suffices for this that on those frames, for arbitrarily large \(R\) and some \(|x|=R\), at most \(n-1\) members of \(Y(x)\) have modulus above \(R^\delta\), counting multiplicity, where \(0<\delta<1/(1+b)\) and
\[
                 (n-1)/(1-b)+\delta < n/(1+b).                      \tag{6}
\]
A more flexible sufficient condition, useful at high order, is that at most \(K\) members are above \(R^\delta\), with
\[
                   K/(1-b)+(n-K)\delta < n/(1+b),\qquad K<n.         \tag{7}
\]
In this statement the frame is held fixed along its sequence. Existence of a frame-dependent sequence on a nonempty open set suffices.

### Proof of the transform

### Vertical traces and the inverse-radius product

The reflected expansion has the conjugated harmonic coefficients and \(Z_\ell(-kt)\) instead of \(Z_\ell(kt)\). The series converge normally on the punctured product by (1) and thus are the continuations, by identity from the real exterior. On pulling out the factors \(e^{\pm ikt}\), write the scattered parts times \(t\) as \(e^{\pm ikt} A_\pm(w,\omega)\), \(w=1/t\). The \(A_\pm\) are entire in \(w\), since each polynomial multiplier contains only nonnegative powers of \(w\) after combination with \(w^\ell\). With \(W=|\omega|\ge1\) one has
\[
       \log^+|A_\pm(w,\omega)|\le C(1+W^{g/(g+1)}+(W|w|)^g).           \tag{8}
\]
Indeed the absolute coefficient of degree \(i\) in the exponential-stripped \(Z_\ell\) is at most \(1/i!\). The homogeneous multiplier is bounded by \((|w|+e k/\ell)^\ell\), since \((\ell)_i\ge(\ell/e)^i\) from the geometric mean of the first \(i\) descending factors. Use (1), split the two powers with a loss of \(2^\ell\) and sum, using \(\sum_{\ell\ge1}(B/\ell^{1/s})^\ell\le C_s\exp(C_s B^s)\) for \(s>0\) by the geometric tail and the maximum term. This proves (8), including local normal convergence.

We claim the global bound \(|t|\le C W^b\) on \(D\). Use the fixed rotation annulus of the Appendix with central norm \(W\). Where \(|t|\ge W^b\), (8) and the two plane equalities give
\[
          k|\Im(t(d\cdot\omega-1))|+\log|t|\le C W^{1+b}.
\]
For \(|t|<W^b\) the imaginary part has that bound trivially. Thus one can use \(M_W=C W^{1+b}\) in the hyperbolic tangent argument there. The result follows at the centre of the annulus, and on bounded sets from the compact bound of the Appendix. In particular \(|y|\le C(1+|x|)^{1/(1-b)}\) for every frame on a compact family by applying this to \(|y|\ge1\).

For fixed \(\omega\), the zeros of \(1-w^2 A_+ A_-\) include all the inverse radii in \(D\), with at least their vertical multiplicities. This follows from local divisibility by the reduced equation of \(D\); the entire function is one at zero. Jensen's formula on radius \(2/r\) and (8) yield
\[
   \#\{|t|\ge r\}\le C(1+\log^+(1/r)+W^{g/(g+1)}+(W/r)^g).
\]
Integrating against \(l r^{l-1}dr\) up to \(C W^b\) gives
\[
                     \sum |t|^l\le C_l W^{b l+a}\qquad(l>g),         \tag{9}
\]
with locally uniform small-radius tails. For real \(s>g\) the absolute sums of order \(s\) are continuous, and so are the power sums at integral orders, by the tail and the local Weierstrass theorem on closed subannuli with no boundary roots at the direction under consideration.

Here are details ensuring that the power sums are holomorphic despite possible changes in the number of roots near zero. On any coordinate disk in the angular manifold with parameter \(\xi\), take \(c=1,i,\xi,i\xi\). For \(g<s<l,\ \eta>0\), the function
\[
               H=\pm\Re(c\,t^l)+\eta |t|^s
\]
is plurisubharmonic and strictly positive for sufficiently small \(|t|>0\) over compact subdisks. Cut it off by taking \(\max(H-\tau,0)\) inside a fixed small circle of such positivity and \(H-\tau\) outside, for \(\tau>0\) below the minimum on the circle. This is plurisubharmonic and zero near \(t=0\). Its trace over the fibres is subharmonic by local properness for the contributing clusters, summing along local branches with multiplicity and extending through collisions by continuity. This also holds if there are persistent multiplicities on the chosen disk by factoring the local Weierstrass polynomial over its meromorphic function field and using the generic multiplicities. As \(\tau\downarrow0\) the submean inequality passes to the limit by (9), or by monotone convergence with the bounded finite outer contributions. Then send \(\eta\downarrow0\). Both \(S_l\) and \(\xi S_l\) are harmonic on the disk and hence \(\partial_{\bar\xi} S_l=0\) by the Laplacian of the second function. This proves holomorphy in coordinates. The polynomial growth (9) gives degree at most \(\lfloor bl+a\rfloor\). For completeness, put \(D_0=\lfloor bl+a\rfloor+1\), so \(S_l=o(|\omega|^{D_0})\) at infinity. Split under \(\omega_3\mapsto-\omega_3\) as \(f(\omega')+\omega_3 g_0(\omega')\), \(\omega'=(\omega_1,\omega_2)\). Here the half sum and the half difference divided by \(\omega_3\) descend to entire functions. Away from the branch curve use either square root. At \(\omega_3=0\) the gradient in \(\omega'\) of \(1-(\omega')^2\) is nonzero. Take this as one base coordinate and a transverse parameter as the other. On the quadric they lift to \(\omega_3^2\) and the transverse parameter, so the even Taylor series in \(\omega_3\) and the odd series divided by \(\omega_3\) are convergent series in the two base coordinates. As \(|\omega|\le C(1+|\omega'|)\), Cauchy's estimate gives degree at most \(D_0-1\) for \(f\). On each line \(\omega'=s a'\) with \((a')^2\ne0\), \(|\omega_3|\asymp |s|\) at infinity, so \(g_0(s a')=o(|s|^{D_0-1})\). The homogeneous Taylor terms of \(g_0\) in degrees at least \(D_0-1\) vanish on that open set of directions, hence identically. This proves the asserted total degree. This proof of vertical holomorphy is the radial trace argument of the earlier critical angular order test.

Form the canonical product
\[
 B(w,\omega)=\prod_{t}\left[(1-wt)
            \exp\left(\sum_{s=1}^{p-1}(wt)^s/s\right)\right].
\]
It is holomorphic with the prescribed multiplicities of the inverse radii and has
\[
           \log^+|B(w,\omega)|\le C |w|^p W^{bp+a}.                  \tag{10}
\]
Indeed the elementary factor has log modulus bounded above by \(C |wt|^p\) by Taylor expansion near zero and directly outside. The convergence is locally uniform in the sense of finite clusters and small tails by (9). Near \(w=0\) the logarithm is the holomorphic series \(-\sum_{l\ge p}S_l w^l/l\). For joint holomorphy at arbitrary bounded \(w\), subtract the holomorphic traces of finitely many separated clusters from this series, leaving only radii so small that the remaining logarithm series converges uniformly on the desired \(w\)-disk. Multiply by the finite holomorphic factors from the clusters, using the symmetric functions of their roots. This also shows local equality of divisors, including where the fibre multiplicity exceeds one.

### Change of projection

Set \(B_x(y)=B(x/y,\omega(y))\). It is holomorphic for \(y\ne0\), including \(x=0\) where it is one. Its zeros are exactly \(Y(x)\) with multiplicity, so it cannot vanish identically by the modulus bound on \(y\). For \(0<r\le1\), (10) gives on \(|y|=r\)
\[
                   \log^+ |B_x(y)|\le C |x|^p r^{-2p},              \tag{11}
\]
since \(bp+a<p\) by \(p>g\). On \(|y|=T\ge1\) the bound is \(C|x|^p T^{bp+a-p}\), tending to zero. Jensen's circular mean
\(m_x(r)=\operatorname{avg}_{|y|=r}\log |B_x(y)|\)
is convex as a function of \(\log r\), with slope the winding number on zero-free circles and upward jumps at zeros by their multiplicities. The slope is zero beyond the last zero, since on a sufficiently large common circle we can deform \(x\) to zero using the uniform bound on \(y\)-roots. In fact \(m_x(r)=0\) there, by \(\log B_x\to0\) uniformly at infinity. For this last fact \(|x t/y|\) is uniformly small for every fibre root \(t\), by the angular modulus bound, and the Taylor estimate of the elementary factors together with (9) bounds the entire logarithm there by \(C |x|^p |y|^{bp+a-p}\). It follows that \(m_x(r)\ge0\) everywhere. Thus the mean absolute log is bounded by twice the mean positive part. Also the number of roots of modulus at least \(r\le1\) is at most \(m_x(r/2)/\log 2\). This proves absolute convergence in (2) and (3) by integration, with \(C_*=p\).

We justify the logarithmic differentiation at the missing end. On an outer circle traversed counterclockwise of sufficiently large radius \(T\) put
\[
             I=\frac1{2\pi i}\int_{|y|=T}y^j B_x'(y)/B_x(y)\,dy.
\]
For a zero-free inner circle \(|y|=r\) define \(I_r\) similarly, so \(I-I_r\) is the sum of \(y^j\) over the intervening roots. Consequently \(I_r\) has a limit at zero by absolute convergence. To compute it, take a smooth nonnegative density of integral one supported in \(1<\rho<2\), and average \(I_{\epsilon\rho}\) in \(\rho\) against this density. Use \(B'_x/B_x=2\partial_y\log|B_x|\), locally integrable even at the zeros. After passing to planar area measure the averaged integral is the pairing of this derivative with a smooth compactly supported function on the annulus, of size \(O(\epsilon^{j-1})\) and first derivative \(O(\epsilon^{j-2})\): the polar parametrization contributes \(y^{j+1}\) and the area conversion \(1/(\epsilon |y|)\). Integration by parts and (11) with the absolute-log estimate bound the average by \(C_x\epsilon^{j-2p}\), tending to zero. Hence \(I=\sum_{y\in Y(x)}y^j\). On the outer circle integrate by parts using the single-valued logarithm above and its convergent expansion in the \(S_l\). This gives exactly (2), with the coefficient \(l-j\) in that order. The Laurent support is in \([-h_l,h_l]\), proving both cutoffs and polynomiality.

### Extreme degrees

At a direction with a nonzero fibre, the meromorphic series
\(\sum_t t^p/(1-z t)\) has a pole at each reciprocal radius, since those residues add with equal sign at a fixed radius and the tails converge normally. Hence infinitely many \(S_l\) are nonzero. For the sequence realizing the limsup of \(h_l/l\), put \(j=l-h_l\), tending to infinity. The coefficient of \(x^l\) in (2) is nonzero as a function of the frame. Indeed the highest polynomial form of a minimal representative of \(S_l\) does not vanish identically on the null cone. Otherwise it would be divisible by the quadratic form, lowering the degree on \(\mathcal Q\). Evaluating that form at \(v\) gives the indicated extremal Laurent coefficient before the factor \(j/l\). Since \(l'-j\le h_{l'}\) for every contributing \(l'\), the limsup bound gives \(L_j/j\to 1/(1-\kappa)\).

Each monomial in the coefficient with \(l'=L_j\) uses at most \((h_{L_j}-L_j+j)/2\) factors of \(u\). Its degree in \(z\) is at most \(h_{L_j}-L_j+j=o(j)\). For a fixed \(j\) this is a polynomial family, with actual maximum degree \(d_j\). Its leading coefficient in \(z\) is independent of translations of the parameter, and the other choice of determinant changes it at most by a sign since \(V(-q)=V(q)\). Under \((v,u)\mapsto(c v,c^{-1}u)\) with \(c\ne0\), the coefficient of \(x^{L_j}\) in (2) scales by \(c^{L_j-j}\), with a corresponding nonzero rescaling of \(z\). Thus the exceptional set of projective directions is finite, by using rational local choices of \(q\) for the two affine projective charts. Off it the \(d_j\)-th derivative at a bounded \(z_0\) of \(P_j\) has modulus at least a constant times \(R^{L_j}\) for large \(R\), since all lower powers have uniformly bounded differentiated coefficients. Cauchy's estimate proves (4).

### Rank and algebraicity

Assume first the bound in (7), which includes (6) on setting \(K=n-1\). In the determinant in (5), multilinearity or the Vandermonde identity expresses it as the sum over unordered \(n\)-tuples of different indices of roots of the product of their \(j\)-th powers times the square of their Vandermonde. This identity passes from finite sums by absolute convergence. The Vandermonde costs at most \(C R^{n(n-1)/(1-b)}\) by the maximum root bound. There are at most \(K\) large entries. Summing the small entries by (3) and using the maximum bound on the large ones gives a bound
\[
       C_j R^{[K/(1-b)+(n-K)\delta]j+C_n}
\]
with \(C_n\) independent of \(j\). Each monomial in the determinant polynomial has degree at least \(n(j-a)/(1+b)\). For large \(j\), (7) implies that a nonzero determinant is impossible along even this sequence of moduli, since a nonzero polynomial has growth of its degree uniformly on large circles. This proves (5) on the open frame set and hence on all frames by polynomial identity. The frame variety is smooth irreducible, being isomorphic to the complex special orthogonal group in dimension three by completion using the cross product.

Work over the rational function field of the frames and \(x\), and let \(D_s(j)\) denote the shifted determinant of size \(s\), \(D_0=1\). Take the smallest positive size \(s\) with vanishing for all sufficiently large shifts. If \(s\ge2\), then the determinants of size \(s-1\) are eventually all nonzero, since
\[
       D_{s-1}(j+1)^2=D_{s-1}(j)D_{s-1}(j+2)-D_s(j)D_{s-2}(j+2)
\]
by the adjacent-minor identity, so any zero on the tail propagates forward. The last column of each size-\(s\) matrix on the tail is then a linear combination of the preceding columns with unique coefficients. Consecutive windows agree on the \(s-1\) common rows, where invertibility gives equality of these coefficients. Thus there is a single linear recurrence with constant-in-shift rational coefficients for the tail, also true for \(s=1\) with zero tail.

Clear denominators to give polynomial coefficients \(c_i(x,v,u)\), not all zero, \(0\le i<s\), with \(\sum_i c_i P_{j+i}=0\) at every parameter and every sufficiently large \(j\). For each fixed \(x\ne0\) and frame, the meromorphic series
\[
          \sum_{y\in Y(x)}
             \frac{y^{j_0'}\sum_i c_i y^i}{1-z y}
\]
for a sufficiently large fixed shift \(j_0'\) vanishes by all its Taylor coefficients. Its residues at \(1/y\) show that \(\sum_i c_i y^i=0\) for every actual root, including repeated ones. This is a nontrivial polynomial equation on the full parameter space of \(x,v,u,y\).

Finally the map
\[
           (x,v,u,y)\longmapsto (y/x, yv+u/y)
\]
is algebraic and onto the punctured product. No restriction of the free parameters was used in the residue argument. To see that the equation forces a proper algebraic constraint on the image divisor, on a dense Zariski open set of \(\omega\)'s choose a rational orthogonal transformation sending a fixed unit vector to \(\omega\), for example reflection in the plane normal to their difference when this difference has nonzero square. Then \(y v\) ranges exactly over \((\omega+i e)/2\) for unit vectors \(e\perp\omega\), a rational conic parametrized using the chosen transformation from a fixed perpendicular plane. The other summand is \((\omega-i e)/2\), and \(y\ne0\) is free with \(x=y/t\). In these coordinates the nontrivial equation becomes, after clearing denominators, a polynomial in the two free parameters with at least one coefficient nonzero as a regular function of \((t,\omega)\) on this open chart. All such coefficients vanish on \(D\) there. The projection of \(D\) contains an angular open set by local Weierstrass preparation, so the chart meets \(D\), and irreducibility extends the equation to all of \(D\). Thus \(D\) lies in a proper algebraic hypersurface and equals an irreducible component, by dimension and connectedness of the smooth locus of an irreducible complex algebraic variety. This proves the test.

## Appendix. The rotation estimate used in the proof
### Scope

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix an arbitrary real centre \(o\) and suppose the scattered wave of a measured column has single-valued Helmholtz continuation on \(\mathbb R^3\setminus\{o\}\). Use coordinates about \(o\) and the incident phase normalization there. On
\[
              (t,\omega)\in\mathbb C^*\times\mathcal Q,\qquad
                  \mathcal Q=\{\omega\in\mathbb C^3:\omega^2=1\},
\]
take the total germ and its real-space conjugate, continued from positive real radius \(t\) at spatial point \(t\omega\), with the conjugation performed before continuation. Squares are bilinear; norms are Hermitian. Let \(D\) be any irreducible complex hypersurface component of their common zero set. Such a component exists for a physical column, and any original realization has a nonempty open part of its lifted wall on one such component.

Uniformly over these hypersurfaces one has
\[
                    |t|=o(|\omega|)\qquad (|\omega|\to\infty),         \tag{1}
\]
with the radii also bounded over compact angular sets. This holds even at angular ends asymptotic to null directions perpendicular to \(d\). It only applies to the hypersurface part of the common set.


### Proof of the estimate


### Domain and elementary estimates

Translate and normalize so the plane is \(e^{ikd\cdot x}\). For every \(\epsilon>0\) the scattered germ admits a smooth source \(f_\epsilon\) supported in \(|x|<\epsilon\), by cutting the continued field off near zero and applying \(-\Delta-k^2\); the convolution with the outgoing fundamental solution agrees outside by uniqueness. On the lift in the statement the distance root for \(y\) in the support has the determination
\[
       r_y=t\left(1-2\omega\cdot y/t+y^2/t^2\right)^{1/2}
\]
by the expansion near 1 whenever \(|t|\ge C_0\epsilon|\omega|\) with sufficiently large absolute \(C_0\), using \(|\omega|\ge1\). Then \(|t/r_y|\le2\), \(|r_y-t|\le C_1\epsilon|\omega|\). The continued pair is
\[
           e^{\pm ikt\,d\cdot\omega}+ t^{-1} e^{\pm ikt} A_\pm,
                 \qquad |A_\pm|\le C_\epsilon e^{C_1 k\epsilon|\omega|},   \tag{3}
\]
by the Green formula for \(f_\epsilon,\bar f_\epsilon\) with opposite kernel signs. All the expressions agree on overlaps, by equality on the real end and holomorphic identity on the connected domains with strict radius inequality. Indeed the quadric is connected and paths in its base lift at sufficiently large radius; the radial fibres are exteriors of disks. Taking \(\epsilon\) arbitrarily small gives the full holomorphic continuation on the stated product.

Multiplication of the two zero equations gives \(|t|^2=|A_+ A_-|\) where (3) applies. This bounds all common radii over each compact set of directions. For any such direction the fibre in \(\mathbb C^*\) is discrete by holomorphy. The continued field agrees with each physical solution throughout its connected own exterior off the centre by continuation with one point removed. There are boundary points away from the centre with nonzero exterior normal derivative by Dirichlet data and Cauchy uniqueness (zero extension across a patch with vanishing derivative would solve the equation and vanish on an open set). Near such a point the complex field has smooth real and imaginary parts extended as real analytic functions to both sides; take a real linear combination with nonzero normal derivative. Its real analytic zero set contains the actual wall locally as an open patch by the implicit function theorem. Both total and conjugate therefore vanish on the complexification, by maximal total reality on that sheet. Lifting at positive real radius gives the asserted hypersurface and a patch in one irreducible component. Here we use the usual locally finite irreducible decomposition of complex analytic sets; a local full smooth sheet must belong to a component of the same dimension.

### A bounded angular annulus through every direction

For each \(\omega_*\) put \(W=|\omega_*|\). We claim that for \(W\) sufficiently large there is a complex rotation \(\omega(\xi)\) on a fixed closed annulus \(L^{-1}\le|\xi|\le L\), with \(\omega(1)=\omega_*\), satisfying
\[
       \sup|\omega(\xi)|\le C W,\qquad
       \min_{\text{two circles}} |d\cdot\omega(\xi)-1|\ge c W           \tag{4}
\]
with absolute constants. We give the construction allowing a complex rotation frame. Normalize \(\omega_*/W\). Its possible limit vectors as \(W\to\infty\) are Hermitian-unit null vectors \(v\). For each such \(v\), choose a real rotation axis \(e\) not parallel to \(d\) and with \(v\cdot e\ne0\). Rotate the components in the perpendicular plane through a complex angle with \(\xi=e^{i\phi}\). The angular scalar of the rotated \(v\) has form \(a\xi+b/\xi+c'\), where \(a,b\) are both nonzero. In fact the squared bilinear length of the transverse projection of \(v\) is \(-(v\cdot e)^2\ne0\), so both circular components are nonzero, as are those of the real transverse projection of \(d\). By compactness, finitely many axes suffice, with both moduli bounded below for the selected choice in a neighborhood of the entire compact set of limiting vectors. The normalized vectors for large W lie in this neighborhood. Taking one sufficiently large \(L\), the term \(a\xi\) dominates the bounded and inverse terms on the outer circle, and \(b/\xi\) dominates on the inner one, also after subtracting \(1/W\). This proves (4); the norm bound follows directly from the bounded rotation matrices on this annulus.

Now fix any point \((t_*,\omega_*)\) on a common hypersurface. Pull that hypersurface back to \((t,\xi)\) using the annulus above. Near each preimage point this is a zero set of a single holomorphic equation, not identically zero since the radial fibres are discrete. In particular no isolated point can result. Work on the closed annulus and write \(B(\xi)=d\cdot\omega(\xi)-1\). All radii at the preimage points are bounded for this fixed \(W\). By (3), applied at the two signs separately, there are constants independent of \(\epsilon,W\) in the first term of
\[
                 |\Im(k t B(\xi))|\le C_2\epsilon W^2+C_\epsilon' W
                                      =:M_W .                         \tag{5}
\]
Indeed for \(|t|\ge\max(1,C_0\epsilon |\omega|)\) use the two upper bounds in (3) after removing \(e^{\pm ikt}\). Otherwise use \(|B|\le C W\) and the trivial modulus bound. Increase the constants to make \(M_W\ge1\).

On the preimage curve use the holomorphic function
\[
            \frac1{B(\xi)}
                     \tanh\left(\frac{\pi k t B(\xi)}{8M_W}\right),
\]
removing the singularity at \(B=0\). By (5) it has no poles there and the hyperbolic tangent has modulus at most one. Its maximum is at most \(1/(cW)\) by (4). Indeed use the maximum principle on local curve branches: on approach to \(t=0\) the function tends uniformly to zero for this fixed annulus, and there are no other escape points away from the two boundary circles. An excess interior maximum can also be excluded by a small strictly subharmonic perturbation of the squared modulus by \(|t|^2+|\xi|^2\), on a compact truncated preimage. The equation is defined in a neighborhood of every point with \(t\ne0\), including over both circles.

For points where \(|B|\le cW/2\), inversion of \(\tanh\) on the strip \(|\Im z|\le\pi/8\) now gives \(|t|\le C M_W/W\), increasing constants for the fixed \(k\): use \(|\operatorname{artanh} z|\le2|z|\) for \(|z|\le1/2\), or the value at the removable point. To ensure this at the starting point we may and do take \(L\) still larger in (4) so that the lower bound \(c\) exceeds 4; the leading terms there grow linearly in \(L\), and \(|B(1)|\le W+1\). This \(L\) stays fixed independently of \(\epsilon,W\). Thus \(|t_*|\le C\epsilon W+C_\epsilon''\). Sending first W and then the inverse source radius to infinity proves (1).

## Result III

# A point convex support and one algebraic wall patch force a ball, in all degrees

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Write \(C_F\) for the convex scattering support, the intersection of the closed convex hulls of the supports of all compactly supported distribution sources whose outgoing Helmholtz waves have this scattered FF4. Work in dimension three. Suppose some relatively open nonempty portion of the wall lies in the regular real locus of an irreducible complex polynomial surface defined over the reals. There is no degree bound.

If the body is not a ball, **each** real centre \(o\) admits a positive radius \(\epsilon(H,o)\) depending on the geometry only, so that no compact distribution supported in \(B(o,\epsilon(H,o))\) can generate the measured scattered pattern, simultaneously for every \(k>0,d\in S^2\). In particular
\[
                         \inf_{k>0,\ d\in S^2}\operatorname{diam} C_F >0 .
\]
If \(C_F\) is a point, the body is the ball centred there. Conversely for a ball the support is its centre. In that case there is uniqueness against **all** original bodies at the one prescribed plane and frequency. No algebraic patch is imposed on a rival of the ball.

These conclusions are conditional on the stated patch or ball hypotheses. This is not general uniqueness.

## Proof

We include the source arguments below as modules with local notation. The only parts used from Modules I and II are their arbitrary-degree necessary tests and from Module III the quadratic-factorial characterization. Statements in the modules about the range of an individual test are local to that test.

Translate to the trial centre, so the incident plane has the constant prefactor \(p_c=e^{ikd\cdot o}\), \(|p_c|=1\). A smaller open patch avoiding the centre remains available. Suppose first that the body is not a ball. Modules I and II supply the leading-form, lower-weight and rational-square tests of Module IV for any degree. Module III supplies its angular type test. By IV, either there is already the asserted geometric forbidden ball, or we have a real lifted equation
\[
           F(z,r)=r^n+\sum r^p B_{ph}(z)=0,\qquad r^2=z\cdot z,
\]
on the positive lift of a patch. Here each \(B_{ph}\) present is a nonzero homogeneous harmonic of degree \(h\), \(m=\max h\ge1\), \(B_{0m}\ne0,\ B_{pm}=0\) for \(p>0\), and \(p+h\ge m,\ p+2h<n\). The factor in IV is prime on the cone. Indeed pullback to the vector pairs takes it to an irreducible polynomial, and its divisor has irreducible image closure. The order is one by the étale cover and the original smooth patch. In particular the lifted surface is reduced and irreducible, and has a regular point on the positive real patch, shrinking the patch if necessary. The lift of the defining polynomial factors into this factor and its distinct sign reversal. Over the regular locus off the branch set they cannot meet since the pulled back equation is regular there.

Use now the positive geometry-only radius of Module VI, including its growth estimate, for this lift. If there is an equivalent source inside this radius, then \(n=2m+1\), and the exterior scattered wave has single-valued continuation across all real points except possibly the centre. If \(m=1\), \(n=3\), the only lower terms possible are \(a r+b' r^2+L\cdot z\) with \(L\ne0\) real. On writing \(z=r\omega,\ e=-L/|L|\), division by \(r>0\) yields
\[
                e\cdot\omega=(r^2+b'r+a)/|L|.
\]
Module V directly excludes sources in a possibly smaller positive ball independent of the experiment.

For \(m\ge2\) check the analytic input to Modules VII and VIII. Take \(\gamma=n=2m+1\). The estimate in VI uses \(\beta=m/(n-2m)=m\), hence has exactly this \(\gamma=1+2\beta\). With \(H_\ell\) the scattered harmonic polynomials, the null disk norm in that proof obeys
\[
                         N_\ell R^\ell\le \exp(C R^\gamma)
\]
for all sufficiently large \(R\). For \(R=\ell^{1/\gamma}\), the reverse estimate on each compact set gives
\[
                 |H_\ell(z)|\le(C_K/\ell^{1/\gamma})^\ell,\qquad z\in K,\quad\ell\ge1 .
\]
Reflection in the real coordinates gives the same estimate with \(K\) replaced by its conjugate. The continuation from the patch in VI gives both actual equations (2) of the directional estimates on **every** punctured point of this lift. Reality of \(F\) and conjugation before evaluation are essential here. The symbols \(H=B_{0m}\) and \(H_\ell^\sigma\) in those estimates refer to different objects. The remaining hypotheses there are exactly the displayed weight and degree conditions. Module VII forces the polar alternative and Module VIII excludes that alternative. This contradiction requires no further decrease of the source radius. Thus for every centre we have the claimed radius, taking the minimum of the finitely many geometric restrictions actually used.

The true boundary layer provides a compact distributional source, so \(C_F\subset\operatorname{conv}\bar H\). The scattered FF4 is nonzero by Rellich and the plane trace. We recall why \(C_F\ne\varnothing\) and every open neighborhood of it admits an equivalent compact source. This is also the convex support property of Kusiak and Sylvester, *The Scattering Support*, Theorem 5, https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf. The two waves of any two compact convex supporting sets agree outside their union. That exterior is connected in three dimensions, since from any exterior point there is a ray avoiding both sets by strict separation from each and choosing a direction perpendicular to both separating normals. Rellich and continuation apply. Thus the waves glue to a Helmholtz wave outside the intersection. A smooth cutoff zero near the intersection and one off a prescribed neighborhood gives the source by application of the Helmholtz operator with the corresponding sign. An empty intersection would give an entire outgoing wave and hence zero pattern. Iterate for finitely many compact convex sets, using arbitrarily small closed convex neighborhoods of intermediate intersections. This suffices because a prescribed open neighborhood of a finite intersection contains the intersections of all sufficiently small closed enlargements of the sets, by compactness. Equivalently at each induction step first shrink the enlargement of the preceding intersection to make its intersection with the last set lie in the desired open set, then use the two-set argument. The finite intersection property inside the first compact set proves nonemptiness and the same compactness reduces any neighborhood of \(C_F\) to the finite case.

Cover \(\operatorname{conv}\bar H\) by finitely many balls of one quarter their forbidden radii. A diameter below the smallest such quarter radius would place \(C_F\) strictly inside a forbidden ball, giving a contradiction. Finally for a ball of radius \(a\) centred at \(o\), the separated series in III continues to every positive real radius (fixed argument Hankel growth cancels one of the two factorials), and cutoff gives sources in every ball about \(o\). Thus \(C_F=\{o\}\). By III any rival must be a ball centred there with radius determined by \(L_o=(ka)^2/4\). This completes the proof.

## Included proofs

Module numbers in this document are separate from equation labels in each proof. The final two modules have identical directional appendices, included once at the end. References to earlier independent checks in the source proofs do not replace arguments.



## Module I

# Nonisotropic algebraic ends and a frequency-independent size obstruction for equivalent sources

## Statement

Let one open patch of the actual complete smooth wall of an original three-dimensional CB obstacle \(A\) lie in the smooth real locus of an irreducible complex affine algebraic hypersurface \(X=\{P=0\}\) defined over the reals. Write \(P_m\) for its highest homogeneous part and \(Q(z)=z_1^2+z_2^2+z_3^2\). Assume that the projective closure of \(X\) has some point at infinity with \(Q(Z)\ne0\). Equivalently \(P_m\) is not a nonzero scalar multiple of a power of \(Q\). There is no smoothness or transverse-intersection requirement at infinity.

For every compact \(L\subset\mathbb R^3\) with \(\mathcal H^1(L)=0\) there is an \(\epsilon>0\) depending only on \(L\) and the reference geometry such that **no compactly supported distribution in the \(\epsilon\)-neighborhood of \(L\)** can generate the complete far field of \(A\), simultaneously for all prescribed \(k>0,\ d\in S^2\), with the incident coefficient-one plane \(e^{ikd\cdot x}\). Consequently there exists \(b_A>0\), independent of both frequency and direction, such that the diameter of the measured convex scattering support \(C_F\) is at least \(b_A\). The remaining wall may be nonalgebraic; all original connectivity conditions and arbitrary topology are retained. The conclusion also constrains the full wall carrier of any true competing body.

The project’s prior zero-\(\mathcal H^1\) incidence lemma (algebraic-wall-source-size.md) used an odd loop near a transverse intersection with the absolute conic. Here a meromorphic end with a nonisotropic projective direction forces a different obstruction. Root signs are allowed to be nonuniform across the source, and no physical field is replaced by its value on a different sheet.

## Proof

Use \(\Phi^+(x)=e^{ik|x|}/(4\pi|x|)\). The empty \(L\) case is immediate. In \(M=X_{\rm reg}\) delete the compact-parameter incidence locus
\[
 Z_L=\{z\in M:\ (z-y)\cdot(z-y)=0\ \hbox{for some }y\in L\}.
\]
It is closed in \(M\) and has vanishing \(\mathcal H^3\). Here are the details used from the previous incidence lemma. The full relation with real \(y\) is semialgebraic. For fixed \(y\) its fiber in \(M\) has complex dimension at most one: otherwise irreducibility would give \(Q(z-y)\equiv0\) on \(X\), impossible on a real surface patch. Stratify the relation semialgebraically into charts of constant projection rank to \(y\). On each such chart at most two real coordinates parameterize the fibers. The coordinate transformation on a relatively compact patch and the local inverse coordinates on the \(y\)-image are Lipschitz on a countable cover. A zero-\(\mathcal H^1\) set of base points times a bounded box of fiber dimension at most two has zero \(\mathcal H^3\): cover by base balls with summably small sum of radii and subdivide the box at the respective scales. Projecting to \(z\) preserves this nullity. The connected complex manifold \(M\) (irreducibility) remains path connected after deletion: within a coordinate ball, directions from any point off a closed zero-\(\mathcal H^3\) set to that set have three-dimensional spherical measure zero, by radial projection on countably many annuli. Connect two points by a broken line through a generic third point, then use chains of such balls.

At a chosen nonisotropic projective point of \(\bar X\) at infinity there exists a nonconstant algebraic curve germ approaching it through the affine regular locus. One construction is to intersect with a general projective hyperplane through the point. The finitely many curve components of the hyperplane-at-infinity section and of the projective singular locus can all be avoided as contained components by choosing a general hyperplane through that point. A hypersurface section through the point has an incident curve component there by dimension, no such component is confined to infinity or the singular locus; use one local branch and its normalized Puiseux parameter. Equivalently use algebraic curve selection in the dense smooth affine locus. In a projective chart its affine coordinates \(z=z(t)\) are meromorphic for \(0<|t|\ll1\); each is \(O(t^{-m_0})\) where \(m_0\ge1\) and \(t^{m_0}z(t)\to v\ne0,\ v\cdot v\ne0\). Choose the meromorphic square root \(r(t)=\sqrt{Q(z(t))}\) near the puncture by factoring out \(t^{-2m_0}\) and taking the holomorphic root of a unit. Then \(r(t)\) has a pole of order \(m_0\), \(w(t)=z(t)/r(t)\) is holomorphic and bounded up to zero and \(w\cdot w=1\).

For all \(y\) in a fixed bounded neighborhood of \(L\),
\[
 Q(z(t)-y)=r(t)^2[1-2w(t)\cdot y/r(t)+Q(y)/r(t)^2].
\]
On a small punctured disk the bracket lies uniformly near one. The natural root there is \(R_y(t)=r(t)-w(t)\cdot y+O(1/r(t))\), with \(R_y-r\) holomorphic to zero in \(t\), smoothly (indeed holomorphically locally) in bounded \(y\), and \(R_y^{-1}=r^{-1}(1+O(1/r))\). The whole end is free of the incidence \(Z_L\).

Choose a real smooth patch point \(x_*\) off \(L\), a small wall chart disjoint from \(L\), and a path in \(M\setminus Z_L\) from \(x_*\) to one point \(z(t_*)\) on the end. The true exterior side at \(x_*\) can also be joined to the far exterior through \(G_A\setminus L\); removing a closed zero-\(\mathcal H^2\) set from a connected open three-dimensional space preserves path connectivity by the same broken-line argument. Compact portions of these paths and the starting chart have positive real or incidence clearance. Hence one \(\epsilon>0\) can be chosen so all the continuations remain valid for all sources supported in the indicated neighborhood of \(L\); shrink it also for the uniform end expansion. This choice is independent of \(k,d\).

Suppose \(\sigma\) is such an equivalent compact distribution. Its outgoing potential agrees with the physical scattered wave on the exterior part of the initial chart by Rellich and the real path. Thus \(p+\Phi^+*\sigma\) vanishes on the open real wall patch there. Holomorphic restriction makes it zero as a germ on \(M\), because the real smooth algebraic patch is maximally totally real. Continue this germ along the chosen path by transporting all the characteristic square roots in the kernel. This applies to compact distributions of any finite order: locally away from the incidence one chooses analytic roots in \(z\) smooth in all real \(y\) near the support. Compactness of the path and the source permits finitely many such continuations and smooth cutoffs. Once at the end, the transported root at each \(y\) is either \(R_y\) or \(-R_y\). The sign is locally constant in \(y\); the two closed subsets of the compact support with opposite signs are disjoint compact sets, so a smooth partition supported near them is available. Both signs extend without monodromy in the small punctured \(t\)-disk, by the displayed meromorphic formulas. The continued vanishing identity there therefore reads
\[
 e^{ikd\cdot z(t)}+ r(t)^{-1} A_+(t)e^{ik r(t)}
                      +r(t)^{-1} A_-(t)e^{-ik r(t)}=0.                 \tag{1}
\]
Here \(A_\pm\) are holomorphic at zero: factor \(e^{\pm ikr}\) and \(1/r\) from the source kernels, including the sign of the denominator, and pair the remaining holomorphic functions of \(t\), smooth in \(y\) with locally uniform derivative bounds of every needed order, with the two source distributions. The exact factors \(4\pi\) are absorbed in \(A_\pm\). This argument allows one source part to be empty.

For any finite list of meromorphic phases at the puncture, exponentials of their distinct principal parts are linearly independent over the field of meromorphic scalar germs at zero. For a proof, on a ray of generic argument the real part of the leading polar coefficient of *each pairwise difference* times the corresponding power of the ray direction is nonzero. On that ray the real parts are strictly ordered near zero, each strict gap growing as a positive power of \(1/|t|\). Among nonzero meromorphic coefficients the largest exponential cannot cancel: its ratios with the smaller exponentials dominate every such quotient of meromorphic coefficients, which has at most power growth. Collect equal principal parts first, absorbing exponentials of holomorphic remainders in the coefficients. In (1) the grouped coefficient of the incident phase is nonzero at the puncture after this absorption, because the incident coefficient is one and each other coefficient carries \(1/r\), which vanishes there. The independence gives a contradiction. Nothing relies on the closure of one sign branch or on axial incidence.

For the diameter conclusion, \(C_F\) is a nonempty compact subset of \(K_A=\operatorname{conv}\bar A\); every neighborhood of \(C_F\) contains a compact smooth volume source with these data (Kusiak--Sylvester; an exterior continuation and cutoff proof is given in exact-convex-source-faces-nonanalytic-wall.md). For each \(c\in K_A\) use \(L=\{c\}\) to produce a forbidden source ball \(B(c,\epsilon_c)\) for all \(k,d\). Select a finite cover of \(K_A\) by \(B(c_i,\epsilon_i/4)\). If \(\operatorname{diam}C_F<\min_i\epsilon_i/4\), choose a point of \(C_F\), one of those smaller balls containing it, and deduce that \(C_F\) has a neighborhood inside the corresponding forbidden ball. The resulting exact compact source is impossible. The equivalence concerning \(P_m\) follows because the infinity section is \(P_m(Z)=0\) in the projective plane, and \(Q\) is irreducible over \(\mathbb C\) in three variables. A nonzero positive-degree homogeneous polynomial whose projective zero set lies in that conic must be a scalar power of it, by irreducible factorization and the dimension of each plane-curve component.


## Module II

# A single-point convex scattering support for a wall with an algebraic patch of degree at most five

## Statement (only the arbitrary degree tests used and proved here)

Let \(A\) be an original three-dimensional CB sound-soft obstacle. Every experiment keeps its prescribed \(k>0\), unit direction \(d\), coefficient-one plane \(p=e^{ikd\cdot x}\), and complete complex far field \(F\). Suppose an open real wall patch lies in the regular locus of an irreducible complex algebraic hypersurface defined over the reals. The defining polynomial has degree \(m\).

For arbitrary \(m\) there are two necessary algebraic conditions at a possible point \(c\). Translate \(c\) to zero and put \(Q=z\cdot z\), with bilinear dot. Write \(X=\{P=0\}\). After scalar normalization the leading form must be \(Q^\ell\), \(m=2\ell\). In the Fischer decomposition
\[
       P=Q^\ell+\sum_{2j+h<2\ell}Q^j H_{j,h}(z)
\]
into homogeneous harmonic \(H_{j,h}\) of degree \(h\), **each nonzero summand must have \(j+h<\ell\)**. Also \(Q|_X\) must be a square in the rational function field \(\mathbb C(X)\). Failure of either condition, including nonradial leading form, forbids **every equivalent compact distribution supported in a fixed ball about \(c\)** for every \(k,d\); the source need not be a finite multipole.

## Proof

The exact convex source support is contained in \(\operatorname{conv}\bar A\), is nonempty, and each open neighborhood of it contains a smooth compactly supported source of the measured scattered far field. We use the Kusiak–Sylvester convex scattering support theorem (The Scattering Support, Theorem 5, https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf), also derived for the present convention in exact-convex-source-faces-nonanalytic-wall.md. The nonisotropic-end theorem in nonisotropic-algebraic-ends-source-obstruction.md, independently checked in run 20261129T064535Z_e24c1c13c36e, forbids a source ball about every \(c\) when the leading form is not a scalar power of \(Q\). Translation preserves the leading form. Assume below it is \(Q^\ell\) and use coordinates centered at the trial \(c\). The translated incident plane has an extra constant phase of unit modulus, harmless in every argument. The homogeneous Fischer decomposition is unique (Axler–Ramey, Corollary 1.8, https://www.axler.net/HarmonicPolynomials.pdf, followed by complexification). In particular a nonzero homogeneous harmonic polynomial does not vanish identically on the irreducible conic \(Q=0\); by the Nullstellensatz vanishing would give divisibility by \(Q\), contrary to that decomposition.

**A branch of the wall at the isotropic conic.** Work near a generic point \([v]\) of the conic at infinity in \(\mathbb P^3\). In an affine projective chart normalize one coordinate of \(Z\in\mathbb C^3\) to one and let \(t\) be the homogenizing coordinate. Near \(v\) take \(u=Q(Z)\) and a linear tangential coordinate \(s\) along the conic as holomorphic coordinates of the \(Z\)-plane, with \(s\) nonconstant on the conic. Fix \(s=s(v)\); then \(Z=Z(u)\), \(Z(0)=v\). The plane section near infinity is
\[
               f(u,t)=t^{2\ell}P(Z(u)/t)=0,\qquad f(u,0)=u^\ell.
\]
For generic \(s(v)\) none of its branches lies in the affine singular locus. Indeed that locus has complex dimension at most one, its closure has only finitely many curve components, and each component either lies in one level of \(s\) or meets each level in finitely many points in this chart. The conic contains infinitely many nonexceptional values. Weierstrass preparation and the convergent Puiseux theorem factor \(f\) as a holomorphic unit, equal to one at the origin, times the product \(\prod_{i=1}^{\ell}(u-u_i(t))\), with multiplicities after a finite root substitution in \(t\). Each \(u_i\) tends to zero. If all of them are \(o(t)\) (including identically zero branches), then for each fixed \(\lambda\in\mathbb C\)
\[
                      t^{-\ell}f(\lambda t,t)\longrightarrow\lambda^\ell.
\]
On the other hand the exact left side is
\[
       \lambda^\ell+\sum_{2j+h<2\ell}
             t^{\ell-j-h}\lambda^j H_{j,h}(Z(\lambda t)).
\]
If the largest weight \(S=j+h\) of the nonleading terms exceeds \(\ell\), multiply by \(t^{S-\ell}\) and send \(t\to0\). The limit \(\sum_{j+h=S}\lambda^j H_{j,h}(v)\) cannot vanish identically in \(\lambda\) at a generic \(v\); distinct \(j\)'s give distinct powers and any nonzero listed harmonic is nonzero at a generic conic point. If \(S=\ell\), the same polynomial alters the predicted limit. Thus an offending weight produces, at every such generic \(v\), a regular affine end with \(u(t)\sim a t^\alpha\), \(a\ne0,\ 0<\alpha\le1\). Here and below the finite Puiseux reparametrization is understood.

On the end \(z(t)=Z(u(t))/t\), the Hermitian Euclidean norm satisfies \(|z|\asymp1/|t|\), and
\[
       |Q(z)|\asymp |t|^{-2+\alpha},\qquad
       |Q(z)|\gtrsim |z|,\qquad |Q(z)|=o(|z|^2).
\]
The leading moduli are bounded above and below uniformly in the argument of the Puiseux parameter near zero. For \(y\) in a fixed sufficiently small ball about zero, \(Q_y(z)=Q(z)-2y\cdot z+Q(y)\) is comparable in modulus to \(Q(z)\). This follows by taking the ball small compared with the positive lower bound for \(|Q(z)|/|z|\). Every determination of its square root then has size \(o(|z|)\) uniformly in \(y\) and has size bounded below by a constant times \(\sqrt{|z|}\).

Choose two such generic projective points \(v\) for which the two real lines orthogonal to \(\operatorname{span}_\mathbb R(\Re v,\Im v)\) are distinct. This is possible since an isotropic projective point specifies an oriented real two-plane (orthogonal real and imaginary parts of equal norm); a fixed unoriented two-plane gives only two projective points. At least one of the two choices has \(d\cdot v\ne0\) for any given real \(d\in S^2\). On its end take a ray of the Puiseux parameter for which \(-\Im(d\cdot z(t))\ge c_d |z(t)|\) for a positive \(c_d\) near zero: the first term is \(d\cdot v/t\), and all directions of the principal phase can be attained. The incident plane has modulus at least \(\exp(kc_d|z|)\) there.

To connect this calculation to the physical boundary, choose a regular real patch point \(x_*\ne0\). The manifold \(M=X_{\rm reg}\setminus\{Q=0\}\) is path connected: deleting a proper complex algebraic subset from the smooth locus of an irreducible variety leaves a connected smooth complex variety, also path connected in its complex topology. One can equivalently connect paths off that subset by its real codimension at least two. Each of the two ends can be reached from \(x_*\) by a compact path in \(M\). Also a fluid point adjacent to \(x_*\) can be joined to the far exterior within the original connected exterior with the single point \(0\) removed. Choose a source radius \(\epsilon>0\) so small that the real path, initial chart, both complex paths, and both punctured ends have clearance from the source and its characteristic cones as applicable. Compactness gives clearance on the paths and the explicit end estimates give clearance on the whole ends. These choices precede \(k,d\). A compact distribution \(\sigma\) in this ball with the physical scattered far field gives \(p+\Phi^+*\sigma=0\) on the real patch by Rellich, real continuation and the boundary condition. Here \(\Phi^+=e^{ikr}/(4\pi r)\). Its holomorphic germ on \(X\) vanishes by maximal total reality. Transport roots jointly on the chosen paths, and then on a circle and radial segment of the punctured end as necessary to reach the selected ray. On any continuation through these paths square roots vary smoothly in the source variables. All derivatives through the finite order of \(\sigma\) of the continued kernel on this ray are bounded by a polynomial in \(|z|\) times \(\exp(o(k|z|))\), for each fixed \(k\): differentiating \(Q_y\) costs at most \(O(1+|z|)\), division by its square root is controlled, and \(|\exp(\pm ik\sqrt{Q_y})|\le \exp(k|\sqrt{Q_y}|)\). Use a fixed smooth cutoff equal to one near the support. The incident growth contradicts the continued zero identity. This proves the weight requirement with a \(k,d\)-independent forbidden ball, without any requirement on source strength or order.

**Parity.** If \(Q\) is not a square in \(\mathbb C(X)\), the cover of \(M\) with coordinate \(r\) given by \(r^2=Q\) is irreducible by the generic-fiber quadratic and is smooth étale of degree two. Indeed its coordinate algebra on each affine open of \(M\) embeds in the quadratic function-field extension by monic division. The irreducible smooth cover is connected and path connected in the complex topology. A based loop in \(M\) therefore interchanges the two roots at \(x_*\), by projecting a path between its two lifts. For all \(y\) in a sufficiently small ball about zero the loop of \(Q_y\) has the same odd winding by homotopy through that ball with uniform clearance. The real fluid connector above can again be kept clear. The zero wall germ would return with the reverse square root for the **entire source**. Write \(\Phi^-=e^{-ikr}/(4\pi r)\) at the real chart. The two returned total fields are \(p+\Phi^+*\sigma\) and \(p-\Phi^-*\sigma\). Their sum is \(2p+(\Phi^+-\Phi^-)*\sigma\), an entire one-plane Herglotz field with a smooth angular density added to the plane. Indeed \(\Phi^+-\Phi^-=i\sin(kr)/(2\pi r)\), a constant times the sphere integral of plane waves, and the Fourier transform of a compact distribution is smooth on the real frequency sphere. Its vanishing on the same open real patch is impossible by the smooth-density one-atom trace lemma proved in physical-root-parity.md (the corresponding algebraic-patch assertion also follows from algebraic-wall-atomic-reflections.md). Thus a radius depending only on the loop and geometry is forbidden for all \(k,d\).




## Module III

# Proposition 224. The ball is characterized among all original walls by finite centered quadratic-factorial angular type

## Statement

Center the single measured FF4 at any real point \(c\), meaning use coordinates \(x=c+y\) and incident normalization \(p(c)^{-1}\). Let \(f_\ell\) be the degree-\(\ell\) spherical harmonic projection of the resulting pattern, and set
\[
 L_c=\limsup_{\ell\to\infty}
          \big((\ell!)^2\|f_\ell\|_{L^\infty(S^2)}\big)^{1/\ell}.
\]
For every original body, \(L_c<\infty\) if and only if that body is a ball centered at \(c\). For that ball of radius \(a\), \(L_c=(ka)^2/4\). Thus this condition, if satisfied by the data, identifies the entire original body against arbitrary smooth competitors. A general physical match is not known to satisfy it at any center.

## Proof

Translate and normalize to \(c=0\). Suppose \(L_c<\infty\), so \(\|f_\ell\|_\infty\le M B^\ell/(\ell!)^2\) for some finite \(M,B>0\). Write \(\mathcal Q=\{n\in\mathbb C^3:n\cdot n=1\}\). Using the genuine outgoing Hankel series, the radial/angular representation of the total and its reflected conjugate on \(\mathbb C^*\times\mathcal Q\) is
\[
 V_+(r,n)=e^{ikr d\cdot n}+\frac{e^{ikr}}{r}A_+(1/r,n),\qquad
 V_-(r,n)=e^{-ikr d\cdot n}+\frac{e^{-ikr}}{r}A_-(1/r,n).
\]
Here \(A_-(z,n)=\overline{A_+(\bar z,\bar n)}\) and
\[
 A_+(z,n)=\frac1{4\pi}\sum_{\ell\ge0} f_\ell(n)
 \sum_{j=0}^{\ell}\frac{(\ell+j)!}{(\ell-j)!\,j!}
                     \left(\frac{iz}{2k}\right)^j .
\]
Both sums are holomorphic on the entire inverse radial plane times \(\mathcal Q\). In fact for \(E=1+|n|\), with constants depending on \(M,B,k\), both functions satisfy
\[
 \log^+|A_\pm(z,n)|\le C(1+\sqrt E+E|z|).
 \tag{224.1}
\]
The sphere reproducing kernel gives \(|f_\ell(n)|\le(2\ell+1)(C E)^\ell\|f_\ell\|_\infty\). The inner Hankel polynomial is bounded by \((1+\ell |z|/k)^\ell\), since its absolute coefficients are bounded by \(\binom{\ell}{j}(\ell/k)^j\). Split the resulting bound using \((1+s)^\ell\le 2^\ell(1+s^\ell)\). The first series grows at most as \(\exp(C\sqrt E)\) by \((2\ell)!/(\ell!)^2\le4^\ell\); for the second use \(\ell^\ell/\ell!\le e^\ell\) and sum an exponential in \(E|z|\). Constants absorb the factors polynomial in \(\ell\). For real \(r>0,n\in S^2\) the expansion agrees with the true outgoing solution in the remote exterior, hence on the complete own exterior with at most the center deleted, by connectedness and unique continuation. Thus \(V_+\) and \(V_-\) vanish on every true real wall patch away from the center. Both signed fields have been retained.

Fix an affine complex null ruling \(n(t)=b+t v\) of \(\mathcal Q\), with \(v\cdot v=b\cdot v=0,\ b\cdot b=1\), and \(\alpha=d\cdot v\ne0\). Shift its affine parameter so \(d\cdot n(t)-1=\alpha t\). At any simultaneous root \(r\ne0\) of the two fields put \(g=\alpha t r\). The exact equations \(e^{\pm i k g}=-A_\pm(1/r,n(t))/r\) give
\[
 k|\Im g|+\log|r|
       \le C_0(1+\sqrt{1+|t|}+(1+|t|)/|r|).
 \tag{224.2}
\]
Here the constant can depend on the fixed line. Also \(|r|\) at any simultaneous root is bounded on every compact \(t\)-disk, since \(r^2=A_+(1/r,n(t))A_-(1/r,n(t))\) there. In particular a fiber cannot be an entire radial component.

There is a fixed \(K>0\) for this line such that for \(T\ge1,\ |t|\le T\), the common-root values \(g\) miss the two imaginary rays \(i[KT,\infty)\) and \(-i[KT,\infty)\). Indeed on either ray \(|r|\ge K/|\alpha|\). Take \(K>|\alpha|\) first. The right side of (224.2) is then at most \(C_0(1+\sqrt{1+T}+(1+T)|\alpha|/K)\), and it is smaller than \(kKT\) for all \(T\ge1\) once \(K\) is increased.

Take any positive-dimensional irreducible component \(Y\) of the simultaneous zero set in \(\mathbb C_t\times\mathbb C^*_r\). These curves are closed in this space, since they are components of the common zero set of two holomorphic functions. No such component is vertical. The holomorphic disk map
\[
 \Phi(w)=\frac{w}{1+\sqrt{1+w^2}},\qquad \Phi(0)=0,\quad\Phi'(0)=1/2
\]
uses the square root positive at zero on the plane slit along \(i[1,\infty)\) and \(-i[1,\infty)\). Its modulus is less than one there, as follows also from \(|\Phi(w)|^2=|(\sqrt{1+w^2}-1)/(\sqrt{1+w^2}+1)|\). On \(Y\) over \(|t|\le T\), apply the maximum principle to \(\Phi(g/(KT))/t\), with the removable value at \(t=0\). It has modulus at most \(1/T\) at \(|t|=T\), and tends to zero at every missing radial end \(r\to0\), uniformly even as \(t\to0\), by the factor \(g/t=\alpha r\). No end with \(|r|\to\infty\) exists over this compact disk. Thus its modulus is at most \(1/T\) throughout. For clarity, a value exceeding \(1/T\) would give a positive interior maximum on the curve by compactness away from \(r=0\) and \(|t|=T\). The maximum principle on a local normalized branch and analytic continuation give a constant on the corresponding connected part. Such a superlevel component cannot be a compact complex curve in this affine space, since its nonconstant projection \(t\) has no interior modulus maximum. This also handles ramification. At each fixed point of \(Y\), let \(T\to\infty\); the expansion of \(\Phi\) at zero gives
\[
                      |\alpha r|\le 2K .
 \tag{224.3}
\]

This uniform bound holds on the whole component with no radial-valence assumption. Set \(m(t)=\sup\{|r|:(t,r)\in Y\}\), taking zero at empty fibers. Positive suprema are attained, and \(m\) is upper semicontinuous: a sequence of near-maximizing radii with positive limiting modulus has a nonzero convergent subsequence by (224.3) and closedness of \(Y\). The function is subharmonic. At a positive maximum in a fiber, a local normalized branch is finite over a small \(t\)-disk and can be parametrized by \(t=t_0+w^j\). The submean inequality for its \(|r(w)|\), then averaging the upper bound \(m(t_0+w^j)\), gives the submean inequality for \(m\) at \(t_0\). At a zero of \(m\) this inequality follows from nonnegativity. The bounded-above subharmonic function on the entire plane is constant. Its positive value is attained at a point of \(Y\); hence \(|r|\) attains its global maximum there and the holomorphic \(r\) is constant on the irreducible curve. Every carried common-root curve on the chosen ruling is therefore horizontal.

We transfer this statement to a real original wall without any assumption that the wall itself is analytic. At a wall point \(x_0=r_0n_0\) with \(r_0>0\), with nonradial tangent plane in the sense that the radial projection has rank two, and with \(n_0\ne\pm d\), a real open angular patch has a smooth positive radial root near \(r_0\). In a small complex radial disk about \(r_0\) take Weierstrass polynomials for both fields over a complex angular bidisk. Neither radial function vanishes identically; the same follows directly from their form at \(1/r=0\). Their resultant vanishes on a relatively open totally real angular patch and hence identically. A local common analytic hypersurface through \((n_0,r_0)\) follows: the monic polynomials have a common irreducible factor over the field of meromorphic angular germs, and a common monic holomorphic factor by Weierstrass factorization (equivalently the factoriality of the convergent power-series ring). The disk may be taken to contain only \(r_0\) as a root at the base point. This hypersurface is locally finite and surjective over the angular bidisk. Its restriction to either angular ruling through the point contains a nonvertical curve through that point; the global simultaneous zero set on the ruling contains this germ in a curve of the kind just proved horizontal.

Both transverse complex ruling directions at \(n_0\) have nonzero pairing with \(d\): up to scalars they are \(e_1\pm i e_2\) for a real orthonormal tangent frame, and \(n_0\ne\pm d\). Along a short arc of the first ruling the common hypersurface thus contains the constant radius \(r_0\). Through each point of that arc use the second ruling, whose pairing remains nonzero on a smaller arc. Its common curve also has radius \(r_0\). Consequently \(V_+(r_0,n)=0\) for \(n\) in a complex angular open set, and on all of \(\mathcal Q\) by analytic continuation. One may equivalently use local coordinates given by the two rulings and apply the one-variable identity theorem successively in these coordinates.

The transverse wall points used above are dense. The incident axis and center have no relative interior in a smooth wall. If the radial vector were tangent throughout any other open patch, its real integral curves would put a radial segment in the wall; the radial analytic total would then vanish on a whole positive ray, contrary to the unit plane plus \(O(1/r)\) there. Fix any one real direction. Its radial total is nonzero at sufficiently large real radii and has discrete positive zeros. By density, the continuous radial image of the whole connected wall lies in that discrete set together with its possible accumulation at zero. Its image is connected and must therefore be a single positive radius. A compact embedded surface of the same dimension contained in this sphere is open and closed in it, hence is the entire sphere. The bounded material with this complete one-sided boundary is its interior ball.

Finally, for a centered ball of radius \(a\) separation on the sphere gives a degree-\(\ell\) FF4 proportional, in modulus, to \((2\ell+1)|j_\ell(ka)/h_\ell^{(1)}(ka)|\), with the same nonzero proportionality constant for all degrees and the zonal polynomial normalized to have supremum one. The fixed-argument asymptotics are \(j_\ell(z)=z^\ell/(2\ell+1)!!\,(1+O_z(1/\ell))\) and \(h_\ell^{(1)}(z)=-i(2\ell-1)!!/z^{\ell+1}\,(1+O_z(1/\ell))\). The power series for \(j_\ell\) gives the first estimate; the recurrence for spherical Neumann functions, or their power series of negative half-integer order, gives the second. Substitution and \(\lim_\ell\binom{2\ell}{\ell}^{1/\ell}=4\) yield \(L_c=(ka)^2/4\). This includes the high-degree nonvanishing needed to distinguish any two radii.


## Module IV

# Bounded radial branches at infinity and an algebraic normal form at an isolated source

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the one prescribed experiment at \(k>0,d\in S^2\). In coordinates centred at \(o\), suppose an open real wall patch lies on the regular real locus of an irreducible polynomial \(P(z)\) over \(\mathbb C\) with real coefficients. Put \(Q=z\cdot z\) bilinear and lift by \(r^2=Q\), with the positive real root on the patch off the centre. In the coordinate ring of this lift write polynomials uniquely as
\[
        F(z,r)=\sum_{p,h\ge0} r^p H_{ph}(z)
\]
with homogeneous harmonic \(H_{ph}\) of degree \(h\); only nonzero coefficients are counted. This is the Fischer decomposition after separating even and odd powers of \(r\).

Except in the following cases, a ball about \(o\) of positive radius, uniform over **all** the experiments \(k,d\), contains no compact distribution representing the outgoing scattered FF4 of the body:
* the body is a ball centred at \(o\);
* the degree is \(2n\), and there is a real equation \(F(z,r)=0\) of the lifted patch, away from the vertex, with \(F\) having leading term \(r^n\), and every other term satisfying \(p+2h<n\). Up to a nonzero scalar \(P=F(z,r)F(z,-r)\) reduced by \(r^2=Q\). In addition with \(m=\max h\), one has
\[
     m\ge1,\qquad H_{0m}\ne0,\qquad
     H_{pm}=0\ (p>0),\qquad p+h\ge m\ \hbox{on every term}.              \tag{A}
\]
In particular \(2m<n\). The equation is taken on a nonempty open subpatch if necessary.

This places restrictions on walls compatible with an isolated continuation centre and even with sources in arbitrarily small balls when frequency and direction vary. The second alternative is a necessary form, not a realization statement. In degree six it reduces to
\[
               r^3-c r^2+b r-B e\cdot z=0,\qquad B>0,\quad |e|=1.
\]
No claim of original general uniqueness follows here.

## Proof

We use two previous results as lemmas. Their hypotheses and the precise conclusions used here are as follows.

1. The weighted-degree and parity restrictions of “A single-point convex scattering support for a wall with an algebraic patch of degree at most five” (point-core-algebraic-wall-degree-five.md, independent review 20261129T065427Z_02fdc08368b5) apply in **arbitrary** degree. Under exactly the actual wall-patch and original data hypotheses above, failure of any of the following gives a forbidden ball about the trial centre independent of \(k,d\). The leading form must be, after scaling, \(Q^n\) in degree \(2n\). In the lower Fischer terms \(Q^j H_h(z)\) one must have \(j+h<n\). Finally \(Q\) must be a square in the rational function field of \(P=0\).
2. The centred angular criterion (centred quadratic factorial type, Proposition 224, independent review 20261210T194748Z_486c0c48fb06): if the centred degree-\(\ell\) harmonic of the one physical FF4, divided by the incident phase at the centre, has sup norm at most \(C^{\ell+1}/(\ell!)^2\) for some finite \(C\), the body is a round ball centred there. This uses only the original smooth class.

We prove the remaining steps, in particular (A).

### The equation on the positive lift

Assume the three necessary tests of lemma 1. On the cone \(r^2=Q(z)\) use the matrix
\[
 X=\begin{pmatrix}r+z_3&z_1-i z_2\\z_1+i z_2&r-z_3\end{pmatrix}=u v^t
\]
with \(u,v\in\mathbb C^2\). Off zero this is a locally trivial \(\mathbb C^*\)-bundle from pairs with both vectors nonzero to rank-one matrices: choose any nonzero entry to fix a factorization. The fibres scale by \((u,v)\mapsto(su,s^{-1}v)\). Real \(z,r\) correspond to Hermitian \(X\), with involution \((u,v)\mapsto(\bar v,\bar u)\).

On the nonempty open subset \(Q\ne0\) of \(P=0\) the cover with \(r^2=Q\) splits generically into two irreducible components by the square condition. Both have multiplicity one, since at a smooth point off \(Q=0\) the cover is étale. Neither \(P=0\) nor either component is supported in the branch set. There are no further divisorial components: the finite map to \(z\) has dimension at most one over \(P=Q=0\). Here \(P\) is not proportional to \(Q\), since there is a real wall patch. Lifting further to the pairs of vectors preserves irreducibility on each component by local triviality and irreducibility of the fibre. The omitted vector axes have complex codimension two. Consequently the polynomial \(P(z(uv^t))\) in four variables has exactly two distinct irreducible factors to power one, up to constants. The positive lifted wall patch determines one factor, say \(f\), after restricting off any exceptional locus. Its divisor is preserved by the Hermitian involution, by maximal total reality of the smooth real patch downstairs and the entire fibres above. The two factors are exchanged by the linear lift of \(X\mapsto-\operatorname{adj}X\), that is \(r\mapsto-r\) with \(z\) fixed. Indeed the latter sends \(uv^t\) to \(-(Jv)(Ju)^t\) for the standard two-dimensional skew matrix \(J\).

Scaling the fibre preserves the divisor of \(f\), hence multiplies \(f\) by a scalar depending on \(s\), so every monomial has the same degree difference in \(u,v\). The Hermitian involution reverses this difference and preserves the factor up to a scalar, so the difference is zero. It follows by pairing individual variables in each monomial that \(f\) is a polynomial in entries of \(X\), and thus gives \(F(z,r)\) on the cone. This representation is injective at the level of the cone's coordinate ring by surjectivity onto the rank-one cone. The two factors have the same ordinary top degree in \(u,v\), namely \(2n\), since the product has top degree \(4n\). Their leading forms multiply to a constant times \(r^{2n}\). Here \(r=(u_1v_1+u_2v_2)/2\) is irreducible by bilinear rank two. Thus scale the selected factor to have leading form \(r^n\). The Hermitian involution fixes the normalized factor, so it is real in \(r,z\) by uniqueness of the Fischer presentation. These arguments give the claimed factorization of \(P\), and \(F\) is not divisible by \(r\) since its factor in the four variables cannot equal \(r\).

Give \(r\) weight 1 and \(z\) weight 2. In the coordinate ring of the cone, reducing the trace \(Q(z)\) to \(r^2\) lowers weight. The highest-weight multiplication of harmonic representatives is therefore taken modulo \(Q(z)\), in the domain \(\mathbb C[z,r]/(Q(z))\). In detail, restrictions to \(Q(z)=0\) of the highest-weight terms do not vanish as polynomials in the independent \(r\), since each nonzero harmonic restricts nontrivially and each fixed \(p\) at that weight determines \(h\). Their product is nonzero there, so the weights add. On \(P\), lemma 1 leaves only \(r^{2n}\) at the highest weight. Thus \(F\) has weight \(n\) and its top-weight part \(F_*\) restricts to a polynomial with \(F_*(z,r)F_*(z,-r)=(-1)^n r^{2n}\) on \(Q(z)=0\). Over the fraction field of the null cone's ring this monic polynomial in \(r\) must equal \(r^n\). This proves the strict lower weight bounds. If \(m=0\), irreducibility in the four variables and the existence of a real patch force \(F=r-R\), \(R>0\). A sufficiently small equivalent-source ball then avoids the entire real sphere and a connector from an outside-fluid chart to infinity, as in the expansion argument below. Vanishing on the patch implies vanishing on the whole sphere by real analyticity. Exterior uniqueness gives the measured pattern of the sound-soft ball. Its centred coefficients obey the criterion in lemma 2 (equivalently use the ball direction of that lemma, or separation with \(j_\ell(kR)/h_\ell^{(1)}(kR)\)). Thus the body is that ball.

Suppose \(m>0\), and set
\[
           p_*=\max\{p:H_{pm}\ne0\},\qquad \nu=\min(p+h).
\]
One has \(\nu\le m+p_*\). Equality implies that every term has \(p\ge p_*\), so \(p_*=0\) by nondivisibility by \(r\), which gives (A). We will rule out \(\nu<m+p_*\) for all sufficiently small source balls.

**Expansion.** Use \(o=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot o}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. The separated expansion on spheres \(R>\epsilon\) is
\(\sum_{\ell,m} a_{\ell m} h_\ell^{(1)}(kR)Y_{\ell m}(\omega)\)
with area-orthonormal spherical harmonics. Set
\[
 H_\ell(z)=\frac{-i(2\ell-1)!!}{k^{\ell+1}}\sum_m a_{\ell m}\mathcal Y_{\ell m}(z),
 \quad
 Z_\ell(b)=\frac{i b^{\ell+1}h_\ell^{(1)}(b)}{(2\ell-1)!!},
\]
using their solid harmonic extensions and \((-1)!!=1\). The finite Hankel formula gives
\[
 Z_\ell(b)=e^{ib}\sum_{j=0}^{\ell}
            \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-ib)^j}{j!},
\]
with falling factorials and the empty product one. Thus \(Z_\ell(0)=1\) and \(Z_\ell\to1\) locally uniformly on \(\mathbb C\), by domination by the exponential series. Parseval at every \(R>\epsilon\) gives
\[
                  \limsup_\ell\|H_\ell\|_{L^2(S^2)}^{1/\ell}\le\epsilon.       \tag{1}
\]
On the lift \(r^2=Q(z)\), the product of \(r\) and the total field has expansion
\[
 D(z,r)= r p_c e^{ikd\cdot z}
          +\sum_{\ell=0}^\infty Z_\ell(kr)\,r^{-2\ell}H_\ell(z).             \tag{2}
\]
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. 

**Controlling a harmonic polynomial from a disk of null directions.** Choose a nonzero null vector \(z_0\) where every nonzero \(H_{ph}\) is nonzero, possible by irreducibility of the null cone and nondivisibility of harmonics. Identify the complex cone using
\[
              V(a,b)= (a^2-b^2,\ i(a^2+b^2),\ 2ab).
\]
One has \(V(p)\cdot V(q)=-2\det(p,q)^2\). This parametrizes the whole cone, as follows by taking square roots of the first two suitable linear combinations and using the third coordinate to choose the signs. Choose a fixed basis \(p_0,p_1\) of \(\mathbb C^2\) with \(V(p_0)=z_0\).

For a small fixed \(R>0\) and \(|s|<R\), put
\[
 h(s)=1-|s|^2/R^2,\quad p_s=h(s)(p_0+s p_1),\quad v_s=V(p_s),\quad
 N_\ell=\max_{|s|\le R}|H_\ell(v_s)|.
\]
The norm is definite: vanishing on an open null disk means vanishing on the cone by homogeneity, hence divisibility by \(Q\). A homogeneous harmonic polynomial divisible by \(Q\) is zero, by applying the Laplacian to \(Q^a B\) with \(a\ge1\) maximal (the coefficient of \(Q^{a-1}B\) is \(2a(2\deg B+2a+1)\)). By the evaluation estimate
\[
                       \limsup_\ell N_\ell^{1/\ell}\le C_0\epsilon            \tag{3}
\]
with a geometry-only constant. Moreover **all** these maxima may be taken on \(|s|\le bR\), with \(b<1\) independent of degree and polynomial. Indeed \(f(s)=H_\ell(V(p_0+s p_1))\) has degree at most \(2\ell\). Its maximum up to \(R\) is at most \(2^{2\ell}\) times its maximum up to \(R/2\), by the exterior maximum principle applied after dividing by \(s^{2\ell}\). On the smaller disk \(h\ge3/4\). Take \(2(1-b^2)<3/4\) and \(b>1/2\), since the weight in \(N_\ell\) is \(h^{2\ell}\).

For each \(|s|\le bR\) choose an independent spinor \(q_s\) so that, writing
\[
 p_s+tq_s=a(t)(p_0+\sigma(t)p_1),\qquad
 \log\frac{|a(t)|}{h(\sigma(t))}=O(|t|^2),                                 \tag{4}
\]
the estimate holds uniformly near zero. Explicitly let \(B=2\partial_s\log h(s)\) with the Wirtinger derivative, and take
\[
                       q_s=h(s)\{B(p_0+s p_1)+p_1\}.
\]
Then \(a(t)=h(s)(1+Bt)\), \(\sigma(t)=s+t/(1+Bt)\), and the linear terms cancel. There is a common positive disk for (4) with \(|\sigma(t)|<R\). Define \(u_s=\lambda_s V(q_s)\), where \(\lambda_s\) makes \(2v_s\cdot u_s=1\). It and all the frames are bounded on the smaller closed disk, since the determinants stay away from zero.

Write
\[
          H_\ell(v_s+y u_s)=\sum_{j=0}^\ell C_{\ell j}(s)y^j.
\]
We claim the uniform estimate
\[
                    |C_{\ell j}(s)|\le C_1^j N_\ell .                        \tag{5}
\]
For this, harmonicity gives the identity
\[
 C_{\ell j}(s)=\lambda_s^j
    \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
                  [t^{2j}]H_\ell(V(p_s+t q_s)).
\]
Indeed it holds for powers \((V(a,b)\cdot z)^\ell\) by the determinant formula. These span the harmonic space: restriction to the cone is injective as proved above, and the resulting powers of binary linear forms of degree \(2\ell\) span all binary forms of that degree by Vandermonde. By (4) the modulus inside the coefficient extraction is at most \(N_\ell\exp(C\ell |t|^2)\). For \(j\ge1\) use a Cauchy circle of radius \(\delta\sqrt{j/\ell}\) with fixed small \(\delta>0\). Its estimate costs at most \((C'\ell/j)^j\), cancelled to within a fixed exponential in \(j\) by \(\binom{2\ell}{2j}\ge\binom{\ell}{j}^2\) and \(\binom{\ell}{j}\ge(\ell/j)^j\). At \(j=0\) the claim is just the definition. This proves (5). The choice of the second null vector in (4) is what permits the use of one small disk instead of control at every projective null direction.

We will also need the reverse estimate
\[
                   \|H_\ell\|_{L^\infty(S^2)}\le C^{\ell+1}N_\ell .        \tag{6}
\]
Indeed the binary form \(H_\ell(V(p))\) is bounded on the chart \(p=p_0+s p_1\), \(|s|\le R/2\), by \((4/3)^{2\ell}N_\ell\), so Cauchy bounds and homogeneity give the required exponential bound for every bounded spinor \(p\). Every bounded vector in \(\mathbb C^3\) is a sum \(V(p)+V(q)\) of two null vectors with uniformly bounded spinors. For real unit vectors, which suffice, just take half the unit vector plus or minus \(i/2\) times a perpendicular real unit vector, and use the explicit quadratic parametrization. The coefficient identity used for (5), now for arbitrary \(p,q\) and with \(\lambda=1\), on the unit \(t\)-circle gives the same exponential bound for the sum evaluation after summing the \(\ell+1\) terms. This proves (6).

### A cluster of lifted intersections

Shrink \(R\) before fixing the disk estimate so that all the required \(H_{ph}(v_s)\) stay nonzero for \(|s|\le bR\). This is possible since \(v_s=h(s)^2 V(p_0+s p_1)\) and \(h\) is bounded below there. From now on all constants in (3)–(6) are fixed. Use
\[
         z=\frac{r^2}{w}v_s+w u_s,\qquad
                 Q(z)=r^2,\quad w\ne0.                                \tag{7}
\]
We claim there are roots of \(F=0\) with \(r\) **bounded** and \(|r/w|\) uniformly large as \(w\to0\), for every frame of this disk. More precisely there are constants \(D_0,D_1>0\) with \(D_0\) arbitrarily large after the other frame estimates have been fixed, such that on the punctured disk \(0<|w|\le2a\) for small enough \(a>0\) the number of roots counted with multiplicity in
\[
                             D_0 |w|<|r|<D_1                            \tag{8}
\]
is constant positive and none are on the circles. At fixed \(r\), multiply the equation by \(w^m\) and let \(w\to0\). The limiting polynomial
\[
                         \sum_p r^{2m+p}H_{pm}(v_s)
\]
has degree \(2m+p_*\) with leading coefficient bounded away from zero on the smaller closed disk. Thus a sufficiently large common circle of radius \(D_1\) contains that many roots for all small \(w\), by uniform convergence and Rouché. For \(r=w y\), divide by \(w^\nu\). The limit is
\[
                 \sum_{p+h=\nu} y^p H_{ph}(y^2 v_s+u_s).
\]
Its degree is \(\nu+h_0\) where \(h_0\) is the largest such \(h\). The top coefficient is nonzero uniformly, since the term with that \(h\) is unique. The same argument gives exactly \(\nu+h_0\le\nu+m<2m+p_*\) roots inside the smaller circle by taking \(D_0\) sufficiently large and then \(a\) small. In (8) we also have \(w/r\to0\) uniformly: the inner limiting polynomial has all roots strictly inside \(|y|<D_0\), so uniform convergence on bounded \(y\)-sets excludes even a bounded subsequence outside this circle, by compactness in the frame parameter.

Use averages over the roots in (8) with multiplicity. For fixed \(s\) they are holomorphic functions on the punctured disk for holomorphic integrands in \(w,r\) near this cluster. Indeed locally take fixed contours encircling the selected roots, integrate with the logarithmic derivative of the \(r\)-polynomial and divide by the count. This works at collisions too. We apply (2) at all selected roots on the circle \(|w|=a\). The targets form a compact subset on the irreducible positive lift \(F=0,\ r\ne0\) by (7) and (8). Irreducibility follows from the irreducible factor on the pairs of vectors and surjectivity onto the cone. Take the finite normalization of this punctured lifted surface. It is connected and locally irreducible, and the inverse image of the compact set is compact. These are the standard finiteness and connectedness facts for the normalization of an irreducible complex algebraic variety. Take a connected relatively compact open neighborhood there covering that inverse image and a small smooth starting patch on the positive lift, using finitely many relatively compact neighborhoods joined along paths. Its closed image from the compact closure stays in \(r\ne0\). Choose the ball radius \(\epsilon\) sufficiently small that (2) converges normally on a neighborhood of this image by (1). Also take it small enough to avoid the starting real chart and a fixed compact connector from its fluid side to the end in the actual exterior. Such a connector avoiding one point exists by open connectedness in three real dimensions. By real continuation and the actual trace, (2) then vanishes on the patch, hence on the complexification by maximal total reality, and throughout the indicated connected neighborhood in the normalization by holomorphic identity. In particular it vanishes at all the targets. These choices of \(\epsilon\) are independent of \(k,d\).

### The incident pole forces factorial decay

With brackets denoting the cluster average, homogeneity gives the identity on \(|w|=a\)
\[
        \sum_{\ell\ge0} w^{-\ell} E_\ell(s,w)=B(s,w),\qquad
        E_\ell=\left\langle Z_\ell(kr)
                    H_\ell(v_s+(w/r)^2 u_s)\right\rangle,
 \quad B=\left\langle-r p_c e^{ikd\cdot z}\right\rangle.                 \tag{9}
\]
Take \(C_1 D_0^{-2}\le1/2\). By (5) and boundedness of \(r\), the \(E_\ell\) extend holomorphically at zero, and for all sufficiently large \(\ell\) are bounded on the disk by \(4N_\ell\). More importantly,
\[
           |E_\ell(s,0)-H_\ell(v_s)|\le o_{\ell\to\infty}(1)N_\ell
\]
uniformly. Indeed \((w/r)^2\to0\) for the cluster and \(Z_\ell\) converges to 1 uniformly on the full bounded \(k r\)-disk. The incident term may have an essential singularity at zero. But (7) with bounded \(r\) gives \(|B(s,w)|\le C e^{C/|w|}\), uniformly in \(s\) for each experiment. Its coefficient of \(w^{-j}\), computed on radius \(1/j\) for large \(j\), is at most \(C^{j+1}/j!\) after enlargement of \(C\).

Take negative Laurent coefficients of (9), valid by the established convergence, and take the supremum on \(|s|\le bR\). The small error in \(E_j(s,0)\) is absorbed by the left side. For sufficiently large \(j\) we obtain
\[
              N_j\le C^{j+1}/j!+8\sum_{\ell>j} a^{j-\ell}N_\ell.       \tag{10}
\]
Choose \(\rho>0\) with \(8\sum_{u\ge1}(\rho/a)^u<1/2\), and shrink the geometric \(\epsilon\) to have \(C_0\epsilon<\rho\). For large \(j\), take the supremum of (10) with indices \(i\ge j\) after division by \(\rho^i\). It is finite by (3), and the supremum of the forcing is attained at \(i=j\) once \(j>C/\rho\). Thus \(N_j\le2 C^{j+1}/j!\). By (6) the physical centred harmonic of the outgoing FF4 has sup norm at most \(C'^{\,\ell+1}/(\ell!)^2\), since its coefficients are \(4\pi(-i)^{\ell+1}a_{\ell m}/k\), and \((2\ell-1)!!\ge\ell!\). Lemma 2 gives exactly the centred ball. This contradicts \(m>0\), because a polynomial vanishing on a sphere patch is divisible by the irreducible sphere equation by complexification, and then the lifted prime is \(r-R\). This proves the normal form. Finally in degree six \(n=3\), so \(m=1\), the constant term is absent and the weight bounds leave just the displayed linear, radial and leading terms.


## Module V

# The two complex ends of a quadratic latitude

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use coordinates centred at an arbitrary fixed point \(o\), with unit polar axis \(e\). Suppose a real open patch of the physical wall off this centre is on the surface
\[
             e\cdot(x-o)/t=w(t)=(t^2-ct+b)/B,\qquad t=|x-o|,
                 \qquad b,c\in\mathbb R,\quad B>0.                    \tag{1}
\]
For **every** actual body with this patch, a single ball about \(o\) of positive radius, chosen independently of the prescribed \(k,d\), cannot support any compact distribution whose outgoing field has the same complete complex scattered far field. There is no rotational assumption on the rest of the body, on the recovered column or on the illumination. In particular this excludes a single isolated centre of continuation at \(o\), even with an essential singularity. The conclusion concerns these source representations. It does not classify all possible comparison walls.

## Proof

Translate the centre to zero and divide the fields by the fixed incident phase there. Write \(a=d\cdot e\), \(D=\sqrt{1-a^2}\). At a fixed complex radius \(t\) the average of the plane on latitude \(w\) is
\[
          e^{ika t w} J_0(k D t\sqrt{1-w^2}).
\]
The square root is harmless by evenness. Use the abbreviation
\[
             p(t)=t e^{ika t w(t)} I_0(kD t\sqrt{w(t)^2-1}),           \tag{2}
\]
where \(I_0(\zeta)=J_0(i\zeta)\). This is entire in \(t\).

### From the actual wall to an entire generating function

Suppose a scattered field produced by an equivalent source in the ball of radius \(\epsilon\) exists. It agrees with the true scattered wave at the end by Rellich. Fix a real patch chart off the axis, where \(-1<w<1\). Such a chart exists since the axis cannot contain a surface patch. Here (1) has coordinates \(t\) and azimuth, since latitude on each sphere is a regular coordinate off the axis. A compact connector to the end in the true fluid avoiding the centre, starting just outside this chart, exists by connectedness with a point removed. Take \(\epsilon\) sufficiently small to miss the chart and connector. The total continued by the source is zero on the chart by continuation and the true Dirichlet trace. Real analyticity on each full latitude outside the ball gives zero average on an interval of \(t\).

The outgoing azimuthal mean has a series in \(h_\ell^{(1)}(kt)P_\ell(w)\), by spherical separation, with \(P_\ell(1)=1\). On multiplying by \(t\) and absorbing the nonzero constants, the identity reads
\[
        \sum_{\ell\ge0} d_\ell\,t^{-\ell} Z_\ell(kt) P_\ell(w(t))=-p(t),
        \qquad
        Z_\ell(u)=\frac{i u^{\ell+1}h_\ell^{(1)}(u)}{(2\ell-1)!!}.        \tag{3}
\]
The terminating spherical Hankel formula gives
\[
 Z_\ell(u)=e^{iu}\sum_{j=0}^{\ell}
          \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-iu)^j}{j!},
\]
with falling factorials and empty product one. Hence \(|Z_\ell(u)|\le e^{2|u|}\), and \(Z_\ell\to1\) locally uniformly by the exponential series. Parseval on each real sphere of radius \(t>\epsilon\), with the norm of \(P_\ell\) equal to \(\sqrt{4\pi/(2\ell+1)}\), gives \(\limsup |d_\ell|^{1/\ell}\le\epsilon\). In particular (3) continues analytically across any preassigned bounded closed annulus of positive radii containing the initial interval, for sufficiently small geometric \(\epsilon\). Indeed the Legendre generating function gives at most an exponential in \(\ell\) on compact \(w\)-sets. This choice is independent of \(k,d\).

Put
\[
 b_j=4^{-j}\binom{2j}{j},\quad A(x)=\sum_{\ell\ge0} A_\ell x^\ell,
 \qquad A_\ell=b_\ell d_\ell .
\]
Near \(t=\infty\) take the large root \(\lambda\) of \(\lambda+\lambda^{-1}=2w(t)\), and set \(x=\lambda/t\). This has an ordinary inverse \(T(x)\) near infinity, with \(T=Bx/2+c+O(1/x)\). More precisely \(T\) is the large root of
\[
                T^3-(c+Bx/2)T^2+bT-B/(2x)=0 .                       \tag{4}
\]
Indeed \(w(T)=(xT+1/(xT))/2\). Take a fixed sufficiently large \(R_0\) such that throughout \(|x|>R_0\), all these branches are analytic, \(T\ne0\), \(|xT|>2\). Choose the annulus for (3) to include the image of \(2R_0\le |x|\le 3R_0\), and choose \(\epsilon\) also with \(1/\epsilon>4R_0\). Then on that open annulus in \(x\),
\[
  \sum_{\ell\ge0} A_\ell x^\ell M_\ell(x)=-p(T(x)),\qquad
  M_\ell(x)= Z_\ell(kT)\sum_{j=0}^\ell
             b_j\frac{b_{\ell-j}}{b_\ell}(xT)^{-2j}.                  \tag{5}
\]
This is the factorization of the Legendre generating function into two square roots. Locally uniformly on the whole exterior disk,
\[
                       M_\ell(x)\longrightarrow
                    M(x)=(1-(xT)^{-2})^{-1/2}.
\]
For instance \(b_{\ell-j}/b_\ell\le C\sqrt{j+1}\) by the central binomial estimates. The limit is invertible there.

We prove that \(A\) is entire. If its radius \(R_*\) were finite, let \(E_\ell=M_\ell/M-1\). Divide (5) by \(M\) and take Laurent coefficients indexed by \(n\ge L\) to get
\[
                A_n+\sum_{\ell\ge L} [x^{n-\ell}]E_\ell\, A_\ell=f_n ,
\]
where \(f_n\) comes from a function holomorphic on the full exterior disk, including the finitely many terms moved to the right. Termwise extraction on the starting annulus is valid. Take radii \(R_0<r_1<r_2<R_*<r_3<r_4\). On the sequence space with norm \(\sup_{n\ge L}|A_n|r^n\) for \(r=r_2,r_3\), the sum operator has norm \(o(1)\) as \(L\to\infty\). Cauchy estimates on \(r_1,r_4\) bound its weighted entries by a uniformly vanishing factor times \((r_1/r)^{\ell-n}\) for \(\ell>n\), or \((r/r_4)^{n-\ell}\) otherwise. The right side belongs to both spaces. For large \(L\) the solutions coincide by uniqueness on the weaker space. This contradicts \(R_*<r_3\). As \(b_\ell^{1/\ell}\to1\), (3) now holds throughout \(t\ne0\) by normal convergence and identity. No small-source assumption is used below.

### Large radii and control on a ray

We give quantitative estimates, including the angular accuracy needed when two leading phases agree. Put
\[
                       K=k B^2/8 .
\]
For a large real scale \(R\), set \(N=\lfloor R^{29/10}\rfloor\), \(A^{[N]}(x)=\sum_{\ell\ge N}A_\ell x^\ell\), and
\[
              U_N(x)=\sup_{0<s\le1} s^{-N}|A^{[N]}(s x)|.
\]
For a sequence multiplier \(m_\ell\) on this tail, its norm on a ray refers to the same supremum applied after multiplying the coefficients. The multiplier \(1/(\ell-h)\) has norm at most \(1/(N-h)\) for real \(h<N\), by integrating \(A^{[N]}(u x)u^{-h-1}\) from zero to one, also at every subpoint. Products are bounded by the products of these norms. Parameters in multipliers are frozen at the evaluation point, not varied in the integrations.

Here are two approximations used below. All their constants may depend on the fixed experiment. For \(|u|\le C R\), \(\ell\ge N\), replace \(Z_\ell(u)\) by
\[
             Z^0_\ell(u)=\sum_{j=0}^{\lfloor N/4\rfloor}
             \frac{u^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)} .           \tag{6}
\]
This has ray norm \(1+O(R^2/N)\) as an upper bound and differs from the identity by \(O(R^2/N)\) in norm. The pointwise error in each multiplier is at most \(\exp(-c_0 N\log R)\) for some \(c_0>0\). In fact the Taylor coefficients to this order are those in (6): the spherical equation gives \(Z''-2\ell Z'/u+Z=0\), \(Z(0)=1\), with the first possible free odd coefficient at \(2\ell+1\). The bound \(e^{2|u|}\) on the circle of radius \(N\) proves the error by Taylor estimation. Secondly, for \(R/2\le |y|\le R\) truncate the sum in (5), evaluated at \(y\), at the same \(j=\lfloor N/4\rfloor\). It differs from the identity by \(O(R^{-4})\) in ray norm since
\[
              \frac{b_{\ell-j}}{b_\ell}
             =\prod_{h=0}^{j-1}\left(1+\frac{1/2}{\ell-h-1/2}\right)
\]
has uniformly bounded norm there and \(|yT(y)|\gtrsim R^2\). The omitted terms are again \(O(\exp(-c_0 N\log R))\) uniformly by the binomial estimate after decreasing \(c_0\). The product approximates \(M_\ell\) to this accuracy and has distance \(O(R^2/N)\) from the identity in ray norm. The factor \(e^{O(R)}\) is harmless.

For the pointwise errors to be summed over infinitely many \(\ell\), one needs summability or room in the radius. We provide this first at the full circle using a bound that decreases with \(\ell\). In these two truncations replace the cutoff by \(\lfloor\ell/4\rfloor\) for estimating the remainder at a single index. The preceding Taylor argument on the circle of radius \(\ell\) and the geometric bound give error \(O(e^{-c_0\ell\log R})\). Between the two cutoffs the omitted terms in (6) and the angular factor are bounded respectively by
\[
        \sum_{j>N/4}\frac{(C R^2/\ell)^j}{j!},
        \qquad
        C\sum_{j>N/4} (C/R^4)^j .
\]
The second bound does not decay in \(\ell\). Instead, in the large-radius angular factor separate its limiting scalar \(M(y)\). For \(j\le\ell/4\),
\[
                 \left|\frac{b_{\ell-j}}{b_\ell}-1\right|
                           \le C j/\ell .
\]
Keep, in addition to the angular truncation, the scalar tail \(\sum_{j>N/4} b_j(yT(y))^{-2j}\) as a multiple of the identity. This costs \(O(e^{-c_0N\log R})\) in ray norm. The remaining angular error is bounded by \(C e^{-c_0 N\log R}/\ell\) after decreasing \(c_0\), using the geometric estimate also beyond \(\ell/4\). The same bound holds for (6) by the first sum, extracting a factor \(1/\ell\). All exact and approximate multipliers here are uniformly bounded on \(\ell\ge N\). Thus, by Parseval and Cauchy–Schwarz with \(1/\ell\), the resulting total pointwise error at \(y\) is at most
\[
          C e^{-c_0 N\log R}
              \max_{|z|=|y|}|A^{[N]}(z)|.                             \tag{7}
\]

At all the radii under consideration the terms with \(\ell<N\) cost at most \(e^{C N\log R}\) by entireness of \(A\), the finite formula in (5) and the bound for \(Z_\ell\). On \(|x|=R\), the maximum of \(U_N(x)\) is precisely \(\max_{|z|=R}|A^{[N]}(z)|\), by the maximum principle after division by \(x^N\). Equation (5) therefore bounds this maximum by the maximum of \(|p(T)|\) plus the low terms and a vanishing fraction of itself. Since \(T w(T)=B^2 x^3/8+O(R^2)\), and \(T\sqrt{w(T)^2-1}\) with the large determination has the same leading term, (2) and the integral representation of \(I_0\) give
\[
                    \max_{|x|=R}|A(x)|\le e^{K R^3+C R^2}.           \tag{8}
\]
Indeed the two coefficients \(ia\pm D\) have modulus one.

For \(|x|=R\) put
\[
        P_*(x)=\sup_{1/2\le s\le1} s^{-N}|p(T(sx))|,\qquad
        L(R)=\exp(K R^3-c_1 R^{29/10}\log R)
\]
with sufficiently small fixed \(c_1>0\). Uniformly on this circle,
\[
 \begin{split}
 U_N(x)&\le 2P_*(x)+L(R),\\
 |A(x)+p(T(x))|&\le C(R^2/N)P_*(x)+L(R).                              \tag{9}
 \end{split}
\]
Indeed (8) at \(R/2\) controls \(s\le1/2\) by the maximum principle on the smaller disk with division by the power and factor \(2^N\). On \(1/2\le s\le1\), multiply (5) by \(s^{-N}\). The multiplier errors in ray norm cost \(O(R^2/N)U_N(x)\). The other errors in (7) are absorbed using (8), even with \(2^N\), and the finite part costs \(2^N e^{C N\log R}\). This proves (9) by absorption, decreasing \(c_1\) to allow fixed constants. The same argument works with \(N\) fixed at any integer between \(R^{29/10}/2\) and \(2R^{29/10}\), with uniform constants.

Let
\[
 S(x)=B^2 x^3/8+cB x^2/2+(c^2-2b)x/2,\qquad
             \mathcal A=\{ia+D,ia-D\}
\]
with repetitions removed. Dividing (4) by \(T^2\) gives \(T=Bx/2+c-b/T+B/(2xT^2)\). The last term is \(O(x^{-3})\). Substitution yields, with \(h=B/2\),
\[
 T=h x+c-b/(h x)+bc/(h^2 x^2)+O(x^{-3}),\qquad
 T w(T)=xT^2/2+1/(2x)=S(x)+O(1/x).
\]
Also \(T\sqrt{w(T)^2-1}=xT^2/2-1/(2x)=S(x)+O(1/x)\) with the indicated determination. We record two consequences of (9).
* If \(\max_{\gamma\in\mathcal A}\Re(\gamma e^{3i\arg x})\le1-\delta\) for fixed \(\delta>0\), then \(P_*(x)\le \exp((1-\delta')K R^3)\) for some \(\delta'>0\). This follows from the integral for \(I_0\), the cubic term at \(sx\), and \(2^N=\exp(o(R^3))\).
* Suppose \(\arg x\) is within \(O(R^{-1/10})\) of a maximizing direction \(\gamma e^{3i\phi}=1\) for some \(\gamma\in\mathcal A\). Then \(\gamma\) is unique at this direction. Write \(\gamma=ia+\sigma D\) with \(\sigma=\pm1\) when \(D>0\). Uniformly in these sectors
\[
 p(T(x))=(1+o(1))\,h x\, e^{k\gamma S(x)}
 \begin{cases}
  1,&D=0,\\
  (2\pi k\sigma D S(x))^{-1/2},& D>0 .
 \end{cases}                                                        \tag{10}
\]
The square root has positive real part. For \(D>0\) the argument of \(\sigma D S\) stays in a closed sector of the open right half-plane, since \(\sigma\cos(3\phi)=D>0\). The asymptotic \(I_0(z)\sim e^z/\sqrt{2\pi z}\) there follows from \(\pi^{-1}\int_0^\pi e^{z\cos u}du\) by scaling \(u\) by \(|z|^{-1/2}\) and the Gaussian integral, with domination by a fixed Gaussian after removing \(e^z\). Use evenness for the negative sign. The same estimates hold down to \(s=1/2\). The increasing real phase along this interval has derivative in \(s\) bounded below by a positive multiple of \(R^3\), dominating the \(s^{-N}\) factor. Thus \(P_*(x)\le C |p(T(x))|\), and
\[
       |p(T(x))|\ge\exp(K R^3-C R^{28/10}),\qquad
                      A(x)=-(1+o(1))p(T(x)).                         \tag{11}
\]
These estimates keep the lower terms in the phase rather than replacing the incident wave by its cubic rate.

### The two evaluations at the small end

Take now \(t\to0\) in (3). Put \(\lambda_\pm=w(t)\pm\sqrt{w(t)^2-1}\), \(x_\pm=\lambda_\pm/t\), \(R_j=|x_j|\) for \(j=+,-\), and \(R=\max R_j\). Both roots have nonzero finite limits along the branches considered below. First take \(|b|<B\), so \(b/B=\cos\theta\), \(0<\theta<\pi\), and label by \(\lambda_\pm(0)=e^{\pm i\theta}\). Also allow \(|b|=B\), taking paths for which
\[
 |1-\lambda_j^{-2}|\asymp |t|^\beta,\qquad
 |1-u\lambda_j^2|\ge C^{-1}|t|^\beta \quad(0\le u\le1),               \tag{12}
\]
where \(\beta=1/2\) if \(c\ne0\) and \(\beta=1\) if \(c=0\). For the interior case take \(\beta=0\) and (12) holds automatically. In the endpoint case we will also allow a loss of \(R^{1/10}\) in the lower bound in (12). These paths have \(\lambda_+/\lambda_-\notin[0,\infty)\). In all these cases \(R_j/R\to1\).

Use the following exact identity for Legendre polynomials.

\[
       P_\ell(w)=\sum_{j=+,-}\lambda_j^\ell
        \frac{1}{\pi}\int_0^1
               \frac{u^\ell C_j(u)}{\sqrt{1-u}}\,du,\qquad
        C_j(u)=\frac{\sqrt{1-\lambda_j^{-2}}^{-1}
                            \sqrt{1-\lambda_j^2}}{\sqrt{1-\lambda_j^2 u}}.
                                                                         \tag{13}
\]
The notation \(\sqrt{1-\lambda_j^{-2}}^{-1}\) means the reciprocal of the square root. All roots in (13) are principal. For a direct proof, integrate the binomial generating function, equivalently use
\[
        P_\ell(w)=\frac1\pi\int_{\lambda_-}^{\lambda_+}
               \frac{v^\ell\,dv}{\sqrt{(\lambda_+-v)(v-\lambda_-)}} .
\]
On the straight segment this is the arcsine average, with the branch giving total mass one. The formula follows by summing the geometric series in its generating function. Deform the segment to the two segments via zero, using the branch in the triangle, with integrable endpoint singularities. The coefficient of \(du/\sqrt{1-u}\) in the contribution at \(\lambda_j\), setting \(v=\lambda_j u\), has square \((1-\lambda_j^{-2})^{-1}(1-\lambda_j^2)/(1-\lambda_j^2u)\). At \(w=0\), \(\lambda_\pm=\pm i\), both contributions have the positive determination \(1/\sqrt{1+u}\). The formula continues from there for \(\lambda_+\) in either open half-plane with inverse \(\lambda_-\), by holomorphy (or continuity through opposite collinear rays). This proves (13).

Write \(C_j=C_j(1)=(1-\lambda_j^{-2})^{-1/2}\). For the \(\ell\)-th coefficient, the integral for the comparison amplitude \(C_j u^{-1/2}\), divided by \(b_\ell\), equals \(C_j\) by the beta integral. We show that replacing the normalized integral by \(C_j\) incurs ray norm error at most \(O(R^{(3/2)(\beta+1/10)}/N)\) for \(\ell\ge N=\lfloor R^{29/10}\rfloor\). For the difference integral set
\[
               G(u)=(1-u)^{-1/2}(C_j(u)-u^{-1/2}C_j).
\]
The prefactor of \(1/\sqrt{1-\lambda_j^2u}\) in (13) has bounded modulus. By (12) and the allowed loss,
\[
 |G(u)|+|uG'(u)|\le C R^{(3/2)(\beta+1/10)}u^{-1/2}(1-u)^{-1/2},\quad G(1)=0.
\]
Use \(1/b_\ell=(\ell+1/2)\int_0^1 v^\ell (1-v)^{-1/2}dv\), and integrate by parts in \(u\) to replace \((\ell+1/2)u^\ell G(u)\) under the integral by \(u^\ell[-uG'(u)-G(u)/2]\). Boundary terms vanish. The two integrals are now a multiplier with norm bounded by the absolute integrals weighted by \((uv)^N\). Each beta factor costs \(O(N^{-1/2})\), proving the assertion. This is \(o(1)\) even in the coalescing case.

The factor \(Z_\ell(kt)\) is treated by (6) and (7), now with \(|kt|=O(R^{-1})\). The norm cost of its difference from the identity after truncation is \(O(R^{-2}/N)\), harmless multiplied by \(O(R^{\beta/2})\). Its summable Taylor error is still bounded by \(C e^{-c_0N\log R}/\ell\), and the normalized integrals in (13) cost at most \(C R^{(\beta+1/10)/2}\) pointwise. Thus at each of the two evaluations the tail in (3) equals
\[
                C_j A(x_j)+o(1) U_N(x_j)+O(L(R_j))                   \tag{14}
\]
where the error notation denotes a bound in modulus, and \(c_1\) in \(L\) can be decreased. This uses (8), including subtraction of the finite part, and \(N\asymp R_j^{29/10}\) with ratio tending to one. All low terms, including those added back to form \(A\), cost at most \(e^{C N\log R}\) and are included in the indicated \(O(L)\) errors. In particular the right side \(-p(t)\) in (3) stays bounded.

### Incompatibility at zero

First dispose of \(|b|>B\). Take the analytic root \(\lambda\) of modulus greater than one near zero. The variable \(y=t/\lambda(t)\) is a local coordinate and
\[
 \sum_{\ell\ge0} A_\ell y^{-\ell}
       Z_\ell(kt)\sum_{j=0}^\ell b_j (b_{\ell-j}/b_\ell)\lambda^{-2j}=-p(t).
\]
On a small closed \(y\)-disk the multipliers here are uniformly bounded, by the binomial estimate. Their values at zero are at least 1, since \(\lambda(0)\) is real and the term at \(j=0\) is 1. At a circle of small fixed radius \(r_0\) the negative Laurent coefficients therefore imply
\[
            |A_n|\le C\sum_{\ell>n} r_0^{n-\ell}|A_\ell|,\qquad n\ge1.
\]
For sufficiently small \(\rho>0\) the finite supremum of \(|A_n|/\rho^n\) over \(n\ge1\) is bounded by a strict fraction of itself. Thus only the constant remains, which is zero by \(p(0)=0\). This contradicts \(p'(0)=1\).

For \(|b|\le B\), choose \(\arg t=\psi+|t|^{1/10}\) as \(t\to0\), where \(\psi\) makes \(x_+\) approach a maximizing direction in (10). There is such a \(\psi\) since \(\lambda_+(0)\) is a fixed unit number. If \(|b|=B\) the roots split by a nonzero multiple of \(t^\beta\) with higher Puiseux terms, using a local sector. The imaginary part of that leading term has magnitude at least a constant times \(|t|^{\beta+1/10}\), even when it would be real on the unperturbed ray. Thus (12) with the allowed loss holds: for \(u\) close to one use the imaginary part of \(u\lambda_j^2\), and away from one use the real limit. More generally on this chosen path the real part of any nonzero leading polar Puiseux term \(C t^{-q}\), \(q\ge1/2\) and denominator at most two, diverges in magnitude. If its unperturbed real part is zero the perturbation costs only the factor \(|t|^{1/10}\), dominating terms lower by at least half a power.

If the limiting direction for \(x_-\) is not maximizing, the two limits of \(\lambda_j\) are different, so \(|b|<B\), \(R_-=R_++O(1)\). The first consequence of (9), then (9) itself and (14), show that the minus contribution is negligible compared with the plus one. In fact the loss in its principal bound is of cubic order, while \(L(R_-)\) loses order \(R_-^{29/10}\log R_-\) from the radial maximum and (11) loses only \(O(R_+^{28/10})\). The plus contribution is asymptotic to \(-C_+ p(T(x_+))\) in the sense of ratio one, by (9)–(11) and (14). This contradicts boundedness of the sum.

There remain two maximizing directions, with coefficients \(\gamma_+,\gamma_-\) selected as in (10). Each contribution separately is asymptotic to \(-C_j p(T(x_j))\), also for the endpoints since \(|C_j|\asymp R^{\beta/2}\). Neither is bounded. A necessary condition for cancellation is that
\[
                       \gamma_+ S(x_+)-\gamma_- S(x_-)                 \tag{15}
\]
have no polar part at zero. Otherwise the path just chosen and (10) make one exponentially larger in modulus than the other, even after any polynomial factors. The expansions here are ordinary Laurent series, or Puiseux series with denominator two.

For the endpoints the coefficients are the same and
\[
           S(x_+)-S(x_-)=(\lambda_+-\lambda_-)
                    \left(\frac{b^2-B^2/4}{2t^3}+\frac t2\right).     \tag{16}
\]
This follows by using \(\lambda_++\lambda_-=2w(t)\) and \(\lambda_+\lambda_-=1\). The polar term is nonzero. For the interior case the same formula when \(\gamma_+=\gamma_-\) leaves only \(\cos\theta=\pm1/2\), and then \(S(x_+)-S(x_-)\to0\).

Suppose instead that \(|b|<B\) and the two coefficients differ. This requires \(D>0\). For no pole in (15), the leading cubic terms must agree, so the nonzero leading coefficients of \(S(x_\pm)\) are in a fixed ratio, and the ratios of the second to the leading coefficients must coincide. With \(\lambda=\lambda_\pm(0)\), this latter ratio is
\[
           3\frac{\lambda_\pm'(0)}{\lambda}+\frac{4c}{B\lambda}
           =-\frac{6c}{B(\lambda-\lambda^{-1})}+\frac{4c}{B\lambda}.
\]
If \(c\ne0\), equality requires \((\lambda-\lambda^{-1})^2=-3\), hence \(\cos\theta=\pm1/2\). But then the leading cubes are identical and the two \(\gamma\)'s must agree. If \(c=0\), use instead the ratios of the coefficients of \(t^{-1}\) to the leading coefficients, which are
\[
                 \frac{6}{B(\lambda-\lambda^{-1})}
                         -\frac{8b}{B^2\lambda^2}.
\]
Equality now requires
\[
      12/B+ (8b/B^2)(\lambda-\lambda^{-1})^2(\lambda+\lambda^{-1})=0,
                   \qquad 16\cos^2\theta\sin^2\theta=3 .
\]
To see the first equality, subtract the inverse-root ratio and multiply by \(\lambda-\lambda^{-1}\). Thus \(\cos^2\theta=1/4\) or \(3/4\). The former again requires equal \(\gamma\)'s. In the latter case the leading cubes are opposite, so \(\gamma_-=-\gamma_+\), \(a=0\), and \(D=1\). Directly, for \(c=0\),
\[
           S(x_+)+S(x_-)=(b^2-3B^2/4)\,w(t)/t^3+t w(t),
\]
which tends to zero in this last case.

Finally in all remaining cases (15) tends to zero. The square-root factors in (10) have ratio tending to 1 when present: the arguments are asymptotically equal in the same right half-plane sector, using the reversed sign of \(\sigma\) when the cubic terms are opposite. Thus the ratio of the plus and minus contributions tends to
\[
       \frac{e^{i\theta}}{e^{-i\theta}}\,
       \frac{(1-e^{-2i\theta})^{-1/2}}{(1-e^{2i\theta})^{-1/2}}
                            =e^{i(3\theta-\pi/2)} .
\]
For \(\theta=\pi/3,2\pi/3\) this is \(i\) or \(-i\). For \(\theta=\pi/6,5\pi/6\) it is 1. In no case is it \(-1\), contradicting the bounded sum. This finishes the proof of the geometric forbidden ball.

An isolated punctured continuation would give equivalent sources in every such ball by multiplying the scattered wave by a smooth cutoff equal to zero near the centre and one outside the ball, then applying \(-\Delta-k^2\). Outgoing uniqueness gives the same column. This establishes the last assertion as well.


## Module VI

# Only one large root for both phases of one plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the notation and assumptions on a lifted real wall patch in the estimate proved below in the Appendix, with the equation \(F\) real in \(z,r\) and reduced. Then the conclusion at a sufficiently small equivalent-source ball is stronger:
\[
                              n=2m+1.                               \tag{1}
\]
In fact suppose the one measured outgoing germ admits a single-valued continuation to all real points off \(o\), and consider **all** original realizers of that datum. Among the irreducible lifted surfaces of the type in the Appendix carrying such a patch of any of the realizers, there is at most one distinct surface. Here the patch must be on the positive lift. This includes patches on two different parts of the same boundary. We do not conclude that a fixed algebraic surface can have only one bounding real component.

The Appendix gives the full proof of the growth estimate used. The argument below uses two signs of the incident exponent, obtained by conjugating the actual field, without prescribing a second illumination.

## Proof

### Uniform estimates away from the roots

Fix first one surface in the statement, or two in the common continuation assertion. In the first case use the geometric radius in the Appendix, giving punctured real continuation and convergence of (2) there in the notation of the Appendix. In the second case the same convergence follows by expansion at all radii (set the bound in (1) of the Appendix equal to zero). In this case the data are the same at the end and therefore the total obtained by continuation in punctured space agrees on each true fluid off the centre by connectedness after removing a point. Thus in both cases the lifted total in the Appendix vanishes on the real patch of every surface considered. Holomorphic identity on the punctured irreducible lifts gives zero on every such surface for \(r\ne0\).

Use the field itself and the holomorphic reflection of its complex conjugate, meaning the functions \(U(z,r)\) and \(\overline{U(\bar z,\bar r)}\), respectively. Both vanish on those same surfaces. In their expansions for the product by \(r\), the incident terms are \(r p_\sigma e^{\sigma ikd\cdot z}\), \(\sigma=\pm1\), with \(p_+=p_c,p_-=\bar p_c\). Denote the scattered product at \(z=x r^2 v_s+x^{-1}u\) by \(S_\sigma(r)\), keeping the frame and \(x\) fixed. Thus
\[
 S_\sigma(r)=\sum_{\ell\ge0} x^\ell Z_\ell^\sigma(kr)
                       H_\ell^\sigma(v_s+x^{-2}r^{-2}u).
\]
Here \(H_\ell^+=H_\ell,\ H_\ell^-(z)=\overline{H_\ell(\bar z)}\),
\(Z_\ell^+(b)=Z_\ell(b),\ Z_\ell^-(b)=Z_\ell(-b)\), the last identity by the finite Hankel formula. All the estimates in the Appendix for the positive sign apply to the negative sign separately: the signs of \(k\) in the plane and in \(Z_\ell\) change, all coefficients still have zero root growth, and only the unit modulus of the constant incident factor, the possibility of selecting the exponential ray, and bounds using \(|k|\) enter the estimates. In particular no outgoing condition on the conjugate is needed in those estimates.

Use any sufficiently small weighted disk about an eligible null vector, excluding zeros of all finitely many required coefficients for both surfaces and \(d\cdot v=0\). On this same disk the exponential powers \(\gamma=1+2\beta\) in (8) of the Appendix must coincide if there are two surfaces, by the two-sided growth estimate for the same \(M_+(R)\). Thus \(\beta\) is common and a positive integer. The two signs have their own functions \(A_s^\sigma,M_\sigma(R)\) defined just before that estimate. We use \(R=|x|\) and, for each sign, the following estimates on any fixed scale annulus \(c R^\beta\le |r|\le C R^\beta\) with \(0<c<C\):
\[
  \begin{split}
        S_\sigma(r)-A_s^\sigma(x)&=o(M_\sigma(R)),\\
        \partial_r S_\sigma(r)&=o(M_\sigma(R)R^{-\beta}),\\
        S_\sigma(r)-S_\sigma(-r)&=O(M_\sigma(R)R^{-a})
                                      \quad\text{for every }a>0.       \tag{2}
  \end{split}
\]
All are uniform on the smaller disk and for bounded complementary null vectors, with \(2v_s\cdot u=1\). The first follows from the band comparison proving (10) of the Appendix, **before** replacing the scattered sum by minus the plane. Only the scale bounds were used for this comparison with \(A_s\), and the lower growth bound absorbs the low degrees. The second is Cauchy estimation in \(r\) on a slightly enlarged scale annulus, since \(A_s^\sigma\) is independent of \(r\). For the third, the angular argument is even. In the same bands \(N\le\ell\le L\), approximation (9) of the Appendix to the radial factor is even, and its pointwise error costs \(O(e^{-c' N\log R})\) times the band length times \(M_\sigma(R)+e^{o(R^\gamma)}\) by the band bounds. The low degrees are bounded by \(e^{O(N\log R+R^\beta)}\), the high tail by \(O(e^{-R^\gamma})\). These estimates give the last assertion of (2) since \(N=\lfloor R^{\gamma-1/2}\rfloor\) and \(M_\sigma(R)\ge e^{c'' R^\gamma}\).

### Algebraic labels and maximal directions

We give the algebraic details needed to compare even very close roots. Take the finite list of surfaces without repetitions, here of length one or two. For each surface its equation, as a function on the cone, may be taken to define the reduced hypersurface in the application below. As assumed in the statement we count reduced equations.

Over generic frames and \(x\), on \(r\ne0\), all the roots of reduced equations for these distinct surfaces are simple and disjoint. Indeed the map
\[
      (v,u,x,r)\longmapsto (xr^2 v+x^{-1}u,r)
\]
on the null frame variety times \((\mathbb C^*)^2\) is a submersion onto the cone off \(r=0\). At fixed \(r,x\) the complex orthogonal group of determinant one moves the resulting nonisotropic vector through its full two-dimensional quadric, and \(r\) supplies the remaining dimension. The frame variety is smooth irreducible, identified with the complex special orthogonal group by fixing a reference frame and completing using the cross product. Pullbacks of the reduced divisors are generically reduced by the submersion and distinct divisors have no common component. In detail, the inverse images of the singular and pairwise intersection loci have codimension at least two, and locally at every other point of the pullback the defining equation is a coordinate times a unit. Equivalently over the frame function field with \(x\) also generic, the polynomials in \(r\) stripped of powers of \(r\) are squarefree and mutually coprime, by localization and characteristic zero. This also applies to the distinct zero sets alone after taking reduction.

On a generic open set of frames the large roots can be written locally as convergent Laurent series in \(x^{-1/q}\), with \(q\) a common positive integer and with holomorphic coefficients in the frames. To see this directly, exclude zeros of the leading coefficients in \(x\) of the nonzero discriminants and resultants after reduction. On a small simply connected frame neighborhood the roots are then distinct on a full common exterior \(x\)-disk. On its power cover of degree the factorial of the total polynomial degree in \(r\), continuation around the puncture fixes all labels. Polynomial growth and the removable singularity theorem yield the Laurent expansions with locally uniform convergence. The finitely many powers of \(r=0\) do not enter the large labels. The exact change \((v,u)\mapsto(a v,a^{-1}u)\), \(a>0\), substitutes \(ax\) for \(x\), so label neighborhoods may be used all along the compact segment (11) of the Appendix by rescaling, allowing permutations of labels. Leading coefficients nonzero at the central frame remain so uniformly on this segment. We work locally at generic frames and may shrink to avoid zeros of finitely many nonidentically zero leading coefficients.

At a given sign choose the maximizing path in the last part of the Appendix, using the first surface to select the frame and \(x\) on each circle. At those parameters (8) there gives
\[
      |S_\sigma(r_j)|\asymp M_\sigma(R),\qquad
      \frac{r_i}{r_j}
          \exp\{\sigma ik\, d\cdot v_s\,x(r_i^2-r_j^2)\}\longrightarrow1   \tag{3}
\]
for every two large labels on the full list. This uses the common scale and the same \(A_s^\sigma\) for every root. One can include the other surface in the semialgebraic ordering of roots on the path without changing the maximization. The continuity and logarithm argument following (12) of the Appendix thus gives bounded \(x(r_i^2-r_j^2)\) on that path, including pairs from different surfaces.

In fact \(x(r_i^2-r_j^2)\) is bounded on the generic frame neighborhoods as \(x\to\infty\). If some Laurent expansion has a nonzero polar term generically, choose a central frame where its leading coefficient is nonzero. This persists uniformly near its rescaling segment, since the new function is \(a^{-1}\) times the old one at \(ax\). Use a sufficiently small weighted disk and the complement choice in the Appendix, so every smaller-disk frame pair is near that segment. Then for all large \(R\) at least one of the finitely many pairs has diverging modulus along the maximizing path, contrary to simultaneous boundedness. This proves the claim, and all ratios \(r_i/r_j\) approach \(1\) or \(-1\). If distinct labels are identically opposite then (3) already fails at the maximizing choice on such a disk. Identical labels have been excluded by reduction and the submersion argument. Hence for any remaining distinct labels the function
\[
                             D_{ij}=r_i^2/r_j^2-1
\]
is nonzero as a germ and tends to zero. Around a generic frame its absolute value is bounded below by a fixed inverse power of \(|x|\), uniformly when the leading coefficient stays nonzero. These observations about labels apply simultaneously after avoiding the zeros of the finitely many nonzero difference coefficients. A local label that is identically opposite to another remains so in a frame neighborhood by identity, enough for the same contradiction.

### The comparison at relative precision

At the maximizing parameters for sign \(\sigma\), define
\[
             T^\sigma_{ij}=\frac{r_i}{r_j}
                  \exp\{\sigma ik\,d\cdot v_s\,x(r_i^2-r_j^2)\}.
\]
Choose \(\varepsilon=1\) or \(-1\) so \(r_i/(\varepsilon r_j)\to1\). The segment from \(r_i\) to \(\varepsilon r_j\) stays in a fixed enlarged scale annulus for large \(R\), and has length \(O(R^\beta |D_{ij}|)\). By the last two estimates of (2),
\[
   |S_\sigma(r_i)-S_\sigma(r_j)|
              \le o(M_\sigma(R))\,|D_{ij}|+O_a(M_\sigma(R)R^{-a})
\]
for every fixed \(a>0\). Dividing by the second scattered value in modulus, using the exact zeros and (3), gives
\[
                       (T^\sigma_{ij}-1)/D_{ij}\longrightarrow0       \tag{4}
\]
at these maximizing parameters, since \(a\) can be taken larger than the inverse-power exponent for \(D_{ij}\).

The parameters maximizing the two signs need not agree. Nevertheless (4) holds on generic frame neighborhoods, in every argument of \(x\), for each sign. Indeed the exponent is bounded and holomorphic on the local power cover across its puncture by the preceding comparison. The quotient in (4) is meromorphic there. Any nonzero leading term of nonpositive degree in the small parameter, at generic frames, persists on a sufficiently small neighborhood of a rescaling segment: the quotient for the rescaled frame is exactly the quotient at \(ax\), since \(d\cdot v\) scales by \(a\). On a weighted disk sufficiently small for that segment the modulus for at least one pair then stays away from zero on the whole smaller disk at all large radii. This contradicts (4) along the corresponding maximizing path. This argument uses all the labels on the finite cover, so no prescribed choice of an argument for a fractional power is needed. It can be applied on a common neighborhood for the two signs: the finitely many holomorphic coefficients to be tested either vanish identically or are nonzero on a dense open subset. It follows that on a common generic frame the relation (4) holds for both signs along the **same** lifted ray and for the **same** pair of labels.

But then
\[
                   1+D_{ij}=T^+_{ij}T^-_{ij}
                              =(1+o(D_{ij}))(1+o(D_{ij}))
                              =1+o(D_{ij}),
\]
which is impossible. There is at most one distinct large label on the whole list. Each surface contributes at least one, and for a reduced equation contributes \(n-2m\) by the counts and simplicity. This proves the assertions.

## Appendix. Full growth and maximizing estimates

# Integral growth and phase comparison of the large complex roots of a wall

### Estimate

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use one full complex scattered FF4, in coordinates about a proposed centre \(o\). Write \(Q(z)=z\cdot z\) bilinear. Suppose an open part of the real wall off the centre, lifted by the positive root \(r^2=Q(z)\), is a smooth real patch on an irreducible complex algebraic surface in this threefold, given by the following equation in its coordinate ring:
\[
             F(z,r)=r^n+\sum r^p B_{ph}(z)=0.
\]
Here the \(B_{ph}\) are nonzero homogeneous harmonics of degrees \(h\), the indices are nonnegative, \(p+2h<n\), the largest \(h=m\) is positive and occurs only with \(p=0\), and every \(p+h\ge m\). Assume the real patch contains a point regular on the lifted surface. No rotational symmetry is imposed. For null \(v,u\) with \(2v\cdot u=1\) use the monic polynomial in \(r\)
\[
                    F(xr^2 v+x^{-1}u,r),\qquad |x|\to\infty .         \tag{I}
\]
Put \(d_0=n-2m\), \(\beta=m/d_0\).

There is a positive radius depending only on this geometry such that if a compact distribution inside that radius about \(o\) represents the scattered FF4 by its outgoing field, the following statements hold.
1. The outgoing field continues to all of real space off \(o\). One has
\[
      \beta\in\mathbb Z_{>0},\qquad h\le \beta(n-p-2h)
                         \quad\hbox{for every lower term}.             \tag{II}
\]
2. For a generic complex null frame in (I), exactly \(2m\) roots are \(O(|x|^{-1})\). For the others, after division by \(x^\beta\), the limiting roots are contained in one pair \(\{\lambda,-\lambda\}\), \(\lambda\ne0\). Moreover for any two large roots \(r_i,r_j\),
\[
                           r_i^2-r_j^2=O(1/|x|).                      \tag{III}
\]
The scaled offsets \(x(r_j^2-\overline{r^2})\), where the bar here means the arithmetic mean over **all large roots**, have limiting multisets within the two respective sign classes. If \(c_i,c_j\) are any two such limits at that frame and \(s_i,s_j\in\{1,-1\}\) are the respective signs relative to \(\lambda\), then
\[
                      \exp(ik\,d\cdot v\,(c_i-c_j))=s_i s_j.           \tag{IV}
\]
Generic here allows removal of proper algebraic subsets of the frame variety, in particular \(d\cdot v=0\). Limits are multiset limits over all complex directions to infinity.

These are necessary conditions, not a general solution of the inverse problem. The proof uses a local norm on binary forms and compares the actual incident phases at all roots of (I), including the two signs of a lifted radius. No availability of artificial incident columns is required.

### Proof of estimate

### Expansion and local norms

Assume an equivalent source in a ball of radius \(\epsilon\). The notation \(H_\ell\) below is for scattered harmonic coefficients, unrelated to \(B_{ph}\). We give the details of the local harmonic estimate used here.

**Expansion.** Use \(o=0\) in the coordinates and keep the incident factor \(p_c=e^{ikd\cdot o}\). The outgoing wave of a source supported in a ball of radius \(\epsilon\) is smooth outside its closure. With the same FF4, Rellich gives agreement there near infinity with the physical scattered wave. The separated expansion on spheres \(R>\epsilon\) is
\(\sum_{\ell,m} a_{\ell m} h_\ell^{(1)}(kR)Y_{\ell m}(\omega)\)
with area-orthonormal spherical harmonics. Set
\[
 H_\ell(z)=\frac{-i(2\ell-1)!!}{k^{\ell+1}}\sum_m a_{\ell m}\mathcal Y_{\ell m}(z),
 \quad
 Z_\ell(b)=\frac{i b^{\ell+1}h_\ell^{(1)}(b)}{(2\ell-1)!!},
\]
using their solid harmonic extensions and \((-1)!!=1\). The finite Hankel formula gives
\[
 Z_\ell(b)=e^{ib}\sum_{j=0}^{\ell}
            \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-ib)^j}{j!},
\]
with falling factorials and the empty product one. Thus \(Z_\ell(0)=1\) and \(Z_\ell\to1\) locally uniformly on \(\mathbb C\), by domination by the exponential series. Parseval at every \(R>\epsilon\) gives
\[
                  \limsup_\ell\|H_\ell\|_{L^2(S^2)}^{1/\ell}\le\epsilon.       \tag{1}
\]
On the lift \(r^2=Q(z)\), the product of \(r\) and the total field has expansion
\[
 D(z,r)= r p_c e^{ikd\cdot z}
          +\sum_{\ell=0}^\infty Z_\ell(kr)\,r^{-2\ell}H_\ell(z).             \tag{2}
\]
On any fixed compact in \(r\ne0\), this is normally convergent on a neighborhood for all sufficiently small \(\epsilon\) depending only on the compact. In fact, on \(|z|\le M\), harmonic polynomial evaluation costs at most \(C_M^{\ell+1}\) in sphere \(L^2\) norm. The real unit ball bound follows by homogeneity and the addition formula. Polarizing the real homogeneous polynomial costs at most \(\ell^\ell/\ell!\) for mixed unit vectors by the signed polarization formula, and complexification then costs at most \((2M)^\ell\) on the indicated ball. This suffices with (1). The series agrees with the real expansion at positive real radii in its domain, by homogeneity. 

**Controlling a harmonic polynomial from a disk of null directions.** Choose a nonzero null vector \(z_0\) where every nonzero \(B_{ph}\) is nonzero, possible by irreducibility of the null cone and nondivisibility of harmonics. Identify the complex cone using
\[
              V(a,b)= (a^2-b^2,\ i(a^2+b^2),\ 2ab).
\]
One has \(V(p)\cdot V(q)=-2\det(p,q)^2\). This parametrizes the whole cone, as follows by taking square roots of the first two suitable linear combinations and using the third coordinate to choose the signs. Choose a fixed basis \(p_0,p_1\) of \(\mathbb C^2\) with \(V(p_0)=z_0\).

For a small fixed \(R>0\) and \(|s|<R\), put
\[
 h(s)=1-|s|^2/R^2,\quad p_s=h(s)(p_0+s p_1),\quad v_s=V(p_s),\quad
 N_\ell=\max_{|s|\le R}|H_\ell(v_s)|.
\]
The norm is definite: vanishing on an open null disk means vanishing on the cone by homogeneity, hence divisibility by \(Q\). A homogeneous harmonic polynomial divisible by \(Q\) is zero, by applying the Laplacian to \(Q^a B\) with \(a\ge1\) maximal (the coefficient of \(Q^{a-1}B\) is \(2a(2\deg B+2a+1)\)). By the evaluation estimate
\[
                       \limsup_\ell N_\ell^{1/\ell}\le C_0\epsilon            \tag{3}
\]
with a geometry-only constant. Moreover **all** these maxima may be taken on \(|s|\le bR\), with \(b<1\) independent of degree and polynomial. Indeed \(f(s)=H_\ell(V(p_0+s p_1))\) has degree at most \(2\ell\). Its maximum up to \(R\) is at most \(2^{2\ell}\) times its maximum up to \(R/2\), by the exterior maximum principle applied after dividing by \(s^{2\ell}\). On the smaller disk \(h\ge3/4\). Take \(2(1-b^2)<3/4\) and \(b>1/2\), since the weight in \(N_\ell\) is \(h^{2\ell}\).

For each \(|s|\le bR\) choose an independent spinor \(q_s\) so that, writing
\[
 p_s+tq_s=a(t)(p_0+\sigma(t)p_1),\qquad
 \log\frac{|a(t)|}{h(\sigma(t))}=O(|t|^2),                                 \tag{4}
\]
the estimate holds uniformly near zero. Explicitly let \(B=2\partial_s\log h(s)\) with the Wirtinger derivative, and take
\[
                       q_s=h(s)\{B(p_0+s p_1)+p_1\}.
\]
Then \(a(t)=h(s)(1+Bt)\), \(\sigma(t)=s+t/(1+Bt)\), and the linear terms cancel. There is a common positive disk for (4) with \(|\sigma(t)|<R\). Define \(u_s=\lambda_s V(q_s)\), where \(\lambda_s\) makes \(2v_s\cdot u_s=1\). It and all the frames are bounded on the smaller closed disk, since the determinants stay away from zero.

Write
\[
          H_\ell(v_s+y u_s)=\sum_{j=0}^\ell C_{\ell j}(s)y^j.
\]
We claim the uniform estimate
\[
                    |C_{\ell j}(s)|\le C_1^j N_\ell .                        \tag{5}
\]
For this, harmonicity gives the identity
\[
 C_{\ell j}(s)=\lambda_s^j
    \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
                  [t^{2j}]H_\ell(V(p_s+t q_s)).
\]
Indeed it holds for powers \((V(a,b)\cdot z)^\ell\) by the determinant formula. These span the harmonic space: restriction to the cone is injective as proved above, and the resulting powers of binary linear forms of degree \(2\ell\) span all binary forms of that degree by Vandermonde. By (4) the modulus inside the coefficient extraction is at most \(N_\ell\exp(C\ell |t|^2)\). For \(j\ge1\) use a Cauchy circle of radius \(\delta\sqrt{j/\ell}\) with fixed small \(\delta>0\). Its estimate costs at most \((C'\ell/j)^j\), cancelled to within a fixed exponential in \(j\) by \(\binom{2\ell}{2j}\ge\binom{\ell}{j}^2\) and \(\binom{\ell}{j}\ge(\ell/j)^j\). At \(j=0\) the claim is just the definition. This proves (5). The choice of the second null vector in (4) is what permits the use of one small disk instead of control at every projective null direction.

The same proof shows that outside the smaller disk, \(|H_\ell(v_s)|\le q^\ell N_\ell\) for some \(q<1\). We need also \(\|H_\ell\|_{L^\infty(S^2)}\le C^{\ell+1}N_\ell\). Cauchy bounds on \(|s|\le R/2\), where \(h\ge3/4\), bound the coefficients of the binary form in the basis \(p_0,p_1\) by \(C^{\ell+1}N_\ell\). Every real unit vector is the sum of two bounded null vectors, obtained by taking half the vector plus or minus \(i/2\) times a perpendicular real unit vector. These are \(V(p),V(q')\) for bounded spinors by the explicit parametrization. The coefficient identity in (5) for arbitrary \(p,q'\) with multiplier \(\lambda=1\), applied on the unit \(t\)-circle and summed over \(j\), proves the claimed estimate.

Hereafter fix this disk small enough that \(B_{ph}(v_s)\ne0\) for all \(|s|\le bR\). For this choose \(z_0\) with all these evaluations nonzero, using the irreducible cone and nondivisibility by \(Q\). The scalar \(h(s)\) is bounded below on the smaller disk. The letter \(R\) for the fixed disk radius will from now on be replaced by \(R_{\rm disk}\). Below \(R\) tends to infinity and denotes the modulus of \(x\). We first obtain continuation using just one disk. When continuing has been proved we will be free to use arbitrarily small such disks and to require also \(d\cdot v_s\ne0\) on their smaller disks.

### The scales and the access annulus

In (I), use the frames \(v_s,u_s\) just constructed. At \(r=y/x\), multiplication by \(x^m\) gives the limiting polynomial
\[
                     \sum_{p+h=m} y^p B_{ph}(y^2 v_s+u_s)
\]
of degree \(2m\) with leading coefficient \(B_{0m}(v_s)\). Thus there are exactly \(2m\) roots in a disk of sufficiently large fixed radius times \(1/|x|\) by Rouché. The other roots have positive scales \(r\asymp |x|^\alpha\) in the following sense, always using moduli in scale estimates. Form the upper envelope of the lines
\[
                   h+\alpha(p+2h),\qquad n\alpha,\quad \alpha\ge0.
\]
At zero the winning line has slope \(2m\) and is unique, while eventually \(n\alpha\) wins. At each positive break \(\alpha\), if the extreme winning slopes there are \(a_1<a_2\), there are \(a_2-a_1\) roots of that scale. Indeed substitute \(r=x^\alpha y\), choosing any determination, and divide by \(x\) to the power of the envelope value. On bounded annuli of \(y\) the limit is the sum of the winning monomials \(B_{ph}(v_s)y^{p+2h}\), with \(y^n\) if applicable. The other terms from \(x^{-1}u_s\) are smaller by at least a factor \(O(|x|^{-2-2\alpha})\) there. Each winning slope occurs only once. Small and large circles in \(y\), by Rouché, give the count, and the total count exhausts \(n\). All statements are uniform on the smaller closed disk, by the nonvanishing of the extreme coefficients. They remain so for any bounded family of complementary null vectors satisfying \(2v_s\cdot u=1\).

Fix one positive scale \(\alpha\). In what follows use the entire group of that scale, specified by
\[
                     c|x|^\alpha<|r|<C |x|^\alpha
\]
with bounds strictly separated from its limiting roots and all others. An average over this group counting multiplicity of an integrand holomorphic around the individual roots is holomorphic in \(x\) on the large exterior disk if the integrand is, by locally integrating against the logarithmic derivative of (I) on fixed small contours around the selected clusters. Denote the average by brackets. Define
\[
 E_\ell(s,x)=\big\langle Z_\ell(kr) H_\ell(v_s+x^{-2}r^{-2}u_s)\big\rangle,\quad
 B(s,x)=\big\langle-r p_c e^{ikd\cdot (xr^2 v_s+x^{-1}u_s)}\big\rangle .
\]
By homogeneity (2) gives the desired relation
\[
                  \sum_{\ell\ge0} x^\ell E_\ell(s,x)=B(s,x).         \tag{6}
\]
Initially use this only on a fixed large circle and its immediate neighborhood. To justify it, take the targets on a closed annulus \(R_0\le|x|\le 2R_0\), for all the selected roots and frames of the smaller disk, with \(R_0\) sufficiently large in terms of geometry. They form a compact subset on the lifted irreducible surface with \(r\ne0\). In the finite normalization of that punctured algebraic surface take a connected relatively compact open neighborhood of the inverse image and a regular starting patch on the physical positive lift. This is possible by finiteness, connectedness and local irreducibility of the normalization, by joining finitely many relatively compact neighborhoods along paths. Its closure has compact image with \(r\ne0\). Take \(\epsilon\) small enough for normal convergence on a neighborhood of that image by (1). A fixed connector from the fluid side of a small true starting chart to the end avoiding the centre exists by open connectedness with one point removed. Also choose \(\epsilon\) to miss the chart and connector. The source continuation agrees with the physical scatter near the chart, by Rellich and real continuation. The trace of (2) there vanishes and so it vanishes on the complex chart by maximal total reality. Holomorphic identity on the connected normal neighborhood gives its vanishing on the targets. This proves (6) there. The annulus and radius constraints so far depend only on geometry.

### Infinite radius from the finite annulus

For each \(\ell\) with \(N_\ell>0\) put \(h_\ell(s)=H_\ell(v_s)/N_\ell\) and \(e_\ell(s,x)=E_\ell(s,x)/N_\ell-h_\ell(s)\). For zero norm set \(h_\ell=1,e_\ell=0\). On every fixed closed annulus sufficiently far out, uniformly in \(|s|\le bR_{\rm disk}\),
\[
             |e_\ell(s,x)|\le C |x|^{-2-2\alpha}+o(1)
                               \qquad(\ell\to\infty).                 \tag{7}
\]
This follows by (5) and \(Z_\ell\to1\) on compact disks. The constant on the power term can be taken independent of the annulus and experiment, and the tail index for the small error can depend on both. Write \(\mathcal R=1/\limsup N_\ell^{1/\ell}\). By (3) take \(\epsilon\) small enough that \(\mathcal R>8R_0\). Then (6) extends to \(R_0<|x|<\mathcal R\) by (7). Increase the original choice of \(R_0\), before fixing \(\epsilon\), so the first term of (7) on this exterior is below \(1/100\).

Suppose \(\mathcal R<\infty\). For each \(j\) choose \(s_j\) attaining \(|h_j(s_j)|=1\). On taking coefficient \(j\ge L\) in (6) with that frame and dividing by \(h_j(s_j)\), the unknown tail \(N_\ell\), \(\ell\ge L\), solves the linear system with matrix
\[
               I+\left(\frac{[x^{j-\ell}]e_\ell(s_j,x)}{h_j(s_j)}
                                                          \right)_{j,\ell\ge L}.
\]
Here these functions are now held fixed. The forcing consists of the coefficients of \(B\) and finitely many subtracted terms, uniformly bounded on any fixed circle in the exterior. On either space with norm \(\sup_{j\ge L} r^j|N_j|\), \(r=3\mathcal R/4,5\mathcal R/4\), the perturbation has norm below \(1/2\) for large \(L\). Indeed take Cauchy circles of radii \(\mathcal R/4,4\mathcal R\) in (7). After weighting, the entries are bounded by \(1/50\) times \((1/3)^{|j-\ell|}\). The forcing belongs to both spaces. The inverses there give the same tail by uniqueness on the weaker space, contradicting the finite radius. Thus \(N_\ell^{1/\ell}\to0\). By the reverse estimate and (2) the real continuation and the holomorphic continuation on all \(r\ne0\) follow. In particular (2) now vanishes on the entire punctured lifted surface by identity on the normalization, including **every** root under study. The initial \(\epsilon\) is now fixed and no further choice involving \(k,d\) affects it.


### Approximation on a whole circle for every complement

Use a disk as above with \(d\cdot v_s\ne0\) on its smaller disk. Recompute \(N_\ell\) using this disk, so still \(\limsup N_\ell^{1/\ell}=0\). Set
\[
       A_s(x)=\sum_{\ell\ge0} H_\ell(v_s)x^\ell,\qquad
       M(R)=\max_{s,\ |x|=R}|A_s(x)| ,
\]
where the maximum uses the full closed disk. For each positive scale \(\alpha\), put \(\gamma=1+2\alpha\). We prove
\[
 \begin{split}
                    &\exp(cR^\gamma)\le M(R)\le\exp(CR^\gamma),\\
       &A_s(x)+ r p_c e^{ikd\cdot(xr^2 v_s+x^{-1}u)}
                              =o(M(R))                               \tag{8}
 \end{split}
\]
uniformly on the smaller disk, \(|x|=R\), for every root of that scale and **any** bounded complementary null vectors \(u\) with the stated normalization. The constants here and below can depend on the experiment, disk and bound for the complementary vectors. The use of arbitrary \(u\) will be important at multiple roots.

We give estimates for this assertion. Use
\[
                 N=\lfloor R^{\gamma-1/2}\rfloor .
\]
For \(\ell\ge N\), \(|b'|\le C R^\alpha\), we have \(Z_\ell(b')=1+O(R^{2\alpha}/N)\) uniformly. More precisely the multiplier on Taylor coefficients of degrees \(\ell\ge N\) can be replaced by
\[
      \sum_{j=0}^{\lfloor N/4\rfloor}
         \frac{(b')^{2j}}{2^j j!\prod_{a=1}^j(2\ell-2a+1)}
                                                                    \tag{9}
\]
up to a pointwise error at most \(e^{-cN\log R}\). This is Taylor expansion, since \(Z''-2\ell Z'/b'+Z=0\) with \(Z(0)=1\) fixes all coefficients below order \(2\ell+1\), and the exponential bound on the circle of radius \(N\) controls the remainder. On polynomials supported in degrees \(\ge N\) with the sup norm for \(|x|\le R\), the multiplier \(1/(\ell-a)\), \(a<N\) real, has norm at most \(1/(N-a)\). Integrate the polynomial at \(t x\) against \(t^{-a-1}\) from 0 to 1 using the bound \(t^N\) times the norm by the maximum principle. Thus (9) differs from the identity in operator norm by \(O(R^{2\alpha}/N)=o(1)\). Parameters in multipliers are frozen while the operator is applied.

First, in the averaged identity (6) with the special \(u_s\), for \(R/2\le |x|\le 2R\), (5) and (9) give \(|e_\ell|\le C R^{-1/2}\) on the tail. The same Laurent coefficient comparison as in (7) with weight \(R\) therefore absorbs the tail perturbation, using the geometric factors \(2^{-|j-\ell|}\). Since the sequence is already entire, the weighted sup norm is finite. The forcing on \(|x|=R\) is bounded by \(e^{C R^\gamma}\), by the incident exponent and the estimate \(e^{O(N\log R+R^\alpha)}\) for the low degrees from (5), the bound on \(Z_\ell\), and boundedness of \(N_\ell\). It follows that
\[
                   \sup_\ell N_\ell R^\ell\le e^{C R^\gamma}.
\]
Use this also at \(2R\). Summation gives the upper bound in (8), and after choosing \(L=\lceil C_* R^\gamma\rceil\) sufficiently large we may discard \(\ell>L\) with error \(O(e^{-R^\gamma})\) in \(A_s\) and in the exact scattered sum of (2). For the latter with arbitrary \(u=V(q')\) bounded, a bound for the angular factor is needed. Cauchy estimation in the binary identity of (5) gives
\[
 \left|[y^j]H_\ell(v_s+y u)\right|
                  \le (C\ell/j)^j N_\ell\quad (1\le j\le\ell).
\]
Indeed \(|H_\ell(V(p_s+t q'))|\le e^{C\ell |t|}N_\ell\) for \(|t|\) small by the same coordinate chart as in (4), now just using the bounded first derivative of the logarithmic weight on a slightly bigger compact subdisk. Use \(|t|=\delta j/\ell\) and \(\binom{\ell}{j}/\binom{2\ell}{2j}\le (j/\ell)^j\). Take bounded spinors \(q'\) from the quadratic parametrization. Thus the angular factor is at most \(N_\ell e^{C\ell |y|}\), after enlarging constants, where \(y=x^{-2}/r^2=O(R^{-\gamma-1})\). This and the \(Z_\ell\) bound justify the discard using \(2R\), and the same low-degree estimate also holds for arbitrary \(u\).

We next compare the middle band \(N\le\ell\le L\) with its unperturbed polynomial, simultaneously in angle and radial multiplier. Put \(K_R=M(R)+e^{C(N\log R+R^\alpha)}\), taking \(C\) sufficiently large. For fixed \(s\) and a bounded \(q'\), the polynomial
\[
             \sum_{\ell=N}^L H_\ell(V(p_s+t q')) X^\ell
\]
has norm on \(|X|\le R\) at most \(K_R e^{C L|t|}\) for small \(|t|\). Indeed write \(p_s+t q'=a p_{s'}\), with \(|a|\le e^{C|t|}\), \(s'\) in the full disk. At \(s'\) the truncated polynomial has norm at most \(K_R\) by the low and high bounds. Replacing \(X\) by \(a^2 X\) costs at most \(\max(1,|a|^{2L})\) by the exterior polynomial bound. Cauchy's estimate on \(|t|=\delta j/L\) bounds the polynomial coefficient of \(t^{2j}\) by \(K_R(C L/j)^{2j}\). For \(1\le j\le N/2\), pass to the coefficient of \(y^j\) of the angular evaluation by the multiplier
\[
          \frac{\binom{\ell}{j}}{\binom{2\ell}{2j}}
         =\frac{(2j)!}{4^j j!}
                   \prod_{a=0}^{j-1}\frac{1}{\ell-a-1/2}.
\]
Its norm is bounded by \((Cj/N)^j\). Multiplying by \(|y|^j\) costs in total at most
\[
                  K_R (C L^2 |y|/(Nj))^j .
\]
These terms sum to \(o(K_R)\) since \(L^2 |y|/N=O(R^{-1/2})\). For \(j>N/2\) the single-degree angular estimate suffices, using \(N_\ell R^\ell\le M(R)\) by Cauchy estimation of \(A_s\). The sum is bounded by \(L^2 M(R)\max_{N/2<j\le L}(C L|y|/j)^j=o(M(R))\). For each fixed \(y\), (9) may now be applied to the resulting band polynomial. Its difference from the identity costs \(o(K_R)\), and the pointwise residual coefficients cost at most \(O(L e^{-cN\log R}K_R)\) by Cauchy estimation of that polynomial. Evaluate at \(X=x\) with the true \(y,r\). By the zeros in (2), uniformly on the stated set,
\[
       |A_s(x)+ r p_c e^{ikd\cdot(xr^2 v_s+x^{-1}u)}|
                     \le o(1) M(R)+e^{C(N\log R+R^\alpha)} .          \tag{10}
\]
At any fixed frame one can choose a ray and roots so the real part of the plane exponent is at least \(c R^\gamma\): take a nonzero limiting root \(\lambda\) of the winning polynomial and choose the lifted argument of \(x\) so \(ik\, d\cdot v_s\, \lambda^2 x^\gamma\) is positive real. The rescaled root approximation holds along this determination. Since \(N\log R+R^\alpha=o(R^\gamma)\), (10) proves the lower bound and hence (8). The maximum \(M(R)\) itself is attained on the smaller disk for large \(R\). Indeed outside it the low terms are negligible and the tail is bounded by \(M(R)\sum_{\ell\ge N} q^\ell\) by the strict weight margin.

There cannot be two distinct positive scales by (8) applied to both with the same \(M(R)\). Thus there is only one break, necessarily at \(\alpha=m/(n-2m)=\beta\). The envelope condition is exactly the inequalities of (II). Set \(\gamma=1+2\beta\) from now on.

### A continuous choice at maximum growth

Fix a null frame \(v_0,u_0\) with \(d\cdot v_0\) and all \(B_{ph}(v_0)\) nonzero. Use \(z_0=v_0\) for the weighted disk and choose, in (8), the arbitrary complement
\[
                            u(s)=u_0/(2v_s\cdot u_0).
\]
It is bounded on the smaller disk for small enough disk radius. As the disk radius shrinks to zero, **all** these frame pairs approach the compact set
\[
                 (a v_0,a^{-1}u_0),\qquad (1-b^2)^2\le a\le1 .        \tag{11}
\]
Here \(b\) is the fixed smaller-disk fraction. This use of arbitrary complements avoids differentiating a shrinking weight when comparing limiting directions.

On the smaller disk and \(|x|=R\), maximize the real part of the incident exponent among all large roots for this family of frames. The feasible set is compact, using closed radial inequalities at the fixed scale bounds strictly separated from the roots. All conditions and this real objective are semialgebraic in real and imaginary parts, including the rational powers of \(R\). Choose maximizing \(s(R),x(R),r_1(R)\) continuously for all sufficiently large \(R\), and list all other large roots \(r_j(R)\) at that frame and \(x\), with multiplicities, also continuously there. Indeed use all the polynomial roots as variables with elementary symmetric coefficient equations, fixing which are large and small by the uniform scale bounds. Lexicographic selection on the compact maximizing fibres is semialgebraic by quantifier elimination over the reals. A semialgebraic function of one real variable is piecewise continuous with finitely many pieces, and the bounded coordinates \(s(R),x(R)/R,r_j(R)/R^\beta\) have limits by monotonicity on a final interval. These are the usual Tarski–Seidenberg and one-variable monotonicity theorems (see e.g. Theorem 2.12 at https://www.math.ens.psl.eu/~odegaay/Freiburg.pdf for the latter).

At this maximizer the first incident term in (8) has modulus comparable to \(M(R)\). Indeed at an attaining point of \(M(R)\) all large roots give that modulus to relative error \(o(1)\), the exponential modulus was maximized, and the moduli of the prefactors are uniformly comparable on the one scale. The reverse bound follows directly from (8). Therefore (8) implies at the maximizing choice
\[
       \frac{r_j(R)}{r_1(R)}
              \exp\{ik\,d\cdot v_{s(R)}\,x(R)(r_j(R)^2-r_1(R)^2)\}
                          \longrightarrow 1.                           \tag{12}
\]
The prefactor has a finite nonzero limit. The exponent in braces must have a finite limit too: its exponential is eventually in a small disk avoiding zero and converges there, and a continuous logarithm differs from the exponent by a constant integral multiple of \(2\pi i\) on that final interval. Thus at these maximizing parameters each difference of squared radii is \(O(1/R)\), and every prefactor ratio tends to \(1\) or \(-1\). This last inference uses \(|r_j|\asymp R^\beta\).

### Passing from maximizing parameters to every generic frame

For clarity we give details of this passage. With a common denominator \(q\) for \(\beta\), let \(t=x^{-1/q}\), \(Y=t^{q\beta}r\). After multiplication by \(t^{q\beta n}\), (I) is monic in \(Y\) with coefficients polynomial in \(t,v,u\), by the envelope inequalities. Its polynomial at zero is
\[
                             Y^{2m} P_v(Y),
\]
where \(P_v\) is monic of degree \(d_0\) with nonzero constant \(B_{0m}(v)\). The nonzero root multiset varies continuously near any frame here. The frame change \((v,u)\mapsto(a v,a^{-1}u)\) is exactly \(x\mapsto ax\) in (I), so scales all nonzero limiting \(Y\)'s by \(a^\beta\) for \(a>0\), for compatible determinations.

All roots of \(P_v\) have the same square. If this fails at any eligible frame, the failure persists in a neighborhood of the compact set (11) by continuity and scaling. Use a disk small enough for all the selected frame pairs to be in this neighborhood, with a uniform separation of some two squared limiting roots by compactness. Take a converging subsequence of the maximizing frames and determinations of \(x/R\). The polynomial at \(t=0\) describes the whole limit multiset, contradicting (12). This proves the assertion. The winding \(t\mapsto e^{2\pi i/q}t\) rotates that limiting multiset by \(e^{2\pi i\beta}\), since \(x\) is unchanged. Hence \(2\beta\) is an integer. Denote the common nonzero square by \(\Lambda(v)\), a polynomial in the coefficients by Newton's identity for the sum of squares divided by \(d_0\). Locally choose \(\lambda=\sqrt{\Lambda(v)}\). The two groups near \(\lambda,-\lambda\) are separated from zero and each other, with constant counts locally, allowing one empty group.

Consider now
\[
   c_j(t)=t^{-q\gamma}(Y_j^2-\mu(t)),\qquad
              \mu(t)=d_0^{-1}\sum_{\text{large}} Y_j^2 .
\]
These numbers are precisely \(x(r_j^2-\overline{r^2})\). Their elementary symmetric functions over all large roots are meromorphic in \(t\) at zero with uniformly bounded possible pole orders, and with coefficients holomorphic locally in the frames. Indeed the symmetric functions in the unscaled roots of the separated group, here meaning the \(Y_j\)'s before division by the power of \(t\), are holomorphic by power-sum contour integrals with the logarithmic derivative. Subtracting the mean and dividing by the displayed powers gives the assertion. The same statements hold inside either sign group with the chosen local square root.

No symmetric function over the whole large group has a pole. Otherwise choose the highest pole order for that function over the eligible frames, at a frame where the corresponding coefficient does not vanish. Its nonvanishing persists along (11) by the exact change \(x\mapsto ax\): the offsets are then multiplied by \(a^{-1}\) after that substitution. It persists uniformly in a small neighborhood of (11), with all higher polar coefficients identically zero. Thus that function would diverge at every frame in the associated sufficiently small disk as \(t\to0\), contradicting bounded offsets at the maximizing choices by (12). The argument is uniform because the lower coefficients and analytic remainder are bounded near this compact set by the same fixed separating contours locally and a finite cover. Consequently all offsets are bounded locally uniformly by the monic root bound. This proves (III) and removes the possible poles inside either sign group as well. The two limiting multisets of offsets are therefore continuous in frames with the local labeling, since their monic polynomials have continuous limiting coefficients.

For each fixed determination of the limiting sign labels, (IV) must hold for every pair of limiting offsets. In fact the maximum absolute discrepancy in (IV) over the finite multiset is continuous locally, is unchanged by simultaneously switching the group labels, and is invariant under (11) by the inverse scaling of offsets. If it is positive at some eligible frame, it stays bounded below on a sufficiently small associated disk. Along the maximizing choices pass to a converging subsequence of frames and the finitely many labeled offsets. By (12) and division for two indices, all pairs in that limit satisfy (IV). Multiset continuity includes every pair, giving a contradiction.

Finally, if \(\beta\) is a nonintegral half-integer choose \(q=2\). Replacing \(t\) by \(-t\) leaves \(x\) fixed and sends \(Y\) to \(-Y\) for the identical physical roots. The offsets are unchanged, so the two limiting sign groups are both nonempty and have identical offset multisets. Taking an identical offset from each in (IV) gives \(1=-1\). This proves integrality. Now \(q=1\) suffices and all asserted multiset limits hold without any fractional cover. The proof is complete.


## Module VII

# Only the polar case can survive two stationary phases at the vertex of a wall

## Statement

Use the hypotheses, notation and two signs in the Appendix. Assume also that the \(B_{ph}\) are real. In particular \(H=B_{0m}\) is nonzero, \(\gamma=2m+1\), \(P(v)=(d\cdot v)H(v)^2\), and the two analytic sums meet their actual incident plane conditions on the lift. Consider the first angular equation of the lift at \(r=0\), namely
\[
        f_0(\omega)=\sum_{p+h=m} B_{ph}(\omega),\qquad
            \omega\cdot\omega=1 .
\]
Only the second of the following alternatives can hold as polynomial identities on this complex unit quadric:
\[
 \begin{array}{ll}
   f_0(\omega)=C\displaystyle\prod_{j=1}^m (e_j\cdot\omega),
         &e_j\in S^2,\ e_j\perp d,\\[4pt]
   f_0(\omega)=C (d\cdot\omega-1)^j(d\cdot\omega+1)^{m-j},
         &0\le j\le m .
 \end{array}                                                         \tag{1}
\]
Here \(C\) is nonzero real. In the first alternative the multiset of complex projective null zeros of \(P\) is preserved by reflection in each of the indicated real meridian planes. The second requires \(H(v)\) proportional to \((d\cdot v)^m\) on the null cone. In particular this is a condition on a homogeneous term of a lifted equation and does not assume the actual real wall contains planar patches.

## Proof

Use the directional and angular mean estimates in the Appendix. We give details of the angular geometry and the degenerate stationary case. Work in an orthonormal real frame with \(d=e_3\). The first angular equation is nonconstant because its degree-\(m\) spherical harmonic is nonzero. Consider any irreducible complex curve of its zeros on the smooth affine quadric. At each point \(\omega\) there is a convergent Puiseux arc \(\omega(t)\) with \(\omega(0)=\omega,\ F(t\omega(t),t)=0\). Indeed divide by \(t^m\) and restrict to a complex disk through \(\omega\) in the quadric on which \(f_0\) has an isolated zero there. Weierstrass preparation and the convergent plane curve parametrization theorem give the claim. One can choose bounded Puiseux lifts \(p(t),q(t)\) with \(\omega(t)=V(p(t))+V(q(t))\): decompose the unit vector into halves plus and minus \(i/2\) times a locally holomorphic perpendicular unit vector, then lift the two nonzero null vectors by local square roots. We reserve \(s\) for the projective coordinate on the spinor line.

### The angular rational function

Write
\[
       v(s)=V(1,s),\qquad A(s)=d\cdot v(s)=2s,\quad
       G(s)=A(s)H(v(s))^2,\qquad D(s)=2v(s)\cdot\omega.
\]
They stand for binary forms of degrees \(2,2\gamma,2\) for \(A,G,D\), respectively. At \(t=0\) in the angular integral use \(y=e^{2i\theta}\). The direction of the spinor \(p(0)\cos\theta+q(0)\sin\theta\) gives a Möbius map from \(y\) to \(s\), since \(p(0),q(0)\) are independent. If \(v_0(\theta)\) is the null vector in the Appendix, \(v_0(\theta)\cdot\omega=1/2\), so
\[
                v_0(\theta)=v(s)/D(s),\qquad
                f(y)=P(v_0(\theta))=G(s)/D(s)^\gamma .               \tag{2}
\]
The two zeros of \(D\) are distinct and correspond to zero and infinity of \(y\), as is also seen by taking the square of the first component of the spinor, equal to \(1/D(s)\) on the finite chart. Differentiating the projective coordinate gives \(ds/d\theta=c_0 D(s)\) with \(c_0\ne0\) fixed for a given frame.

Reality of the coefficients means that the zeros of the binary form \(G\) occur in equal-multiplicity pairs under \(s\mapsto-1/\bar s\), since these parameters describe conjugate projective null vectors. There is no fixed point. Thus each has multiplicity at most \(\gamma\), and equality implies \(G\) is proportional to \(A^\gamma\) because both polar roots occur. Hence \(f\) has poles at both ends in \(y\) except possibly when \(G\propto A^\gamma\) and \(D\) has a polar root. The latter condition is \(d\cdot\omega=\pm1\), by the unit equation.

Work temporarily on a nonconstant analytic arc of the angular curve on which there are two poles. At generic points, the nonzero finite critical values and their critical points can be labeled holomorphically with fixed multiplicities and fixed coincidences of values. One can take a local parameter on the regular locus of the algebraic curve, remove identically repeated factors of the rational derivative over its function field, and avoid zeros of the discriminants and relevant nonidentically zero differences on smaller charts. Only local arcs are needed. For a group with the same critical value choose a common \(\gamma\)-th root of that value and multiply \(D\) by it to obtain a quadratic \(Q_0(s)\). At each critical point choose the branch of \(g=G^{1/\gamma}\) agreeing with \(Q_0\) there. These points are finite nonzero \(s\), since \(A\) has its zeros at zero and infinity and neither can give a finite nonzero value in the two-pole case. If the critical order is \(j\), using order 2 for an ordinary stationary point, then \(g-Q_0\) has order \(j\) there. Differentiating with respect to the parameter of the arc, the quadratic \(\dot Q_0\) vanishes at this point to order at least \(j-1\). It is not identically zero for a regular parametrization, since \(\dot\omega\) cannot be proportional to \(\omega\) for a nonsingular parametrization on the unit quadric. The sum of the \(j-1\) in a group is therefore at most two. This leaves a single simple point, two simple points or a single cubic point.

### A separating contour

The rational function \(f\) with two poles has a positive finite level \(M\) at which the components about the two poles first join as the modulus level is lowered. In detail, every component of \(\{|f|>h\}\) on the projective sphere contains a pole by the maximum principle. At large positive \(h\) there are two components, at small \(h>0\) only one (join the poles by a path missing the zeros). Joinability is monotone in \(h\) and open at each finite value, by compactness of a joining path. At the threshold \(M\) the open superlevel still has two components and their closures intersect. Indeed \(\{|f|\ge M\}\) is connected by nested compact intersections from below and is the closure of the open superlevel by the open mapping theorem. A meeting point must be critical, since at a regular level point the high side is locally connected. Near a critical point at level \(M\), use an analytic coordinate \(u\) with
\[
                           f=f_j \exp(u^j)
\]
by taking a root of a local logarithm; here \(f_j\) is the value at the point. There are \(j=2\) or \(3\) high sectors, labeled by the component they belong to, and \(j\) intervening low sectors.

There is an oriented cycle homologous to the positive circle in \(\mathbb C^*\) lying in \(|f|<M\) except at the meeting points, with exactly one passage through each such point. We explain the construction to fix the local multiplicities. Start with the oriented boundary of the component about zero. Away from the finitely many critical points it consists of regular arcs and circles. There are finitely many by the local models and compactness after removing small coordinate disks about the critical points. Its oriented class is the positive circle: truncate the region about zero by deleting a little disk at zero and cut off the sectors in the small critical disks using the corresponding boundary arcs, then use the boundary of that region. Push the regular level curves slightly into the low side. In each critical disk there are two oriented ends per high sector of the chosen color. Join the ends bounding a low sector between two high sectors of this same color directly in that low sector. If all colors agree this uses all ends, or there were no such ends. If both colors occur there are exactly two color transitions because \(j\le3\). This leaves two ends, one in each of two distinct low sectors. Join them through the critical point along the two central descending rays there. These pairings respect orientation by the boundary orientation of the high sectors. They change no homology class, since the replacements with the same boundary are inside disks away from either pole. The construction permits a finite sum of closed contours; all the angular integral identities apply to that cycle by linearity and its homology. Regular joining arcs may be kept a positive distance below the threshold off any prescribed small neighborhoods of the meeting points.

Choose a meeting value \(f_j\) and rotate \(ik e^{i\gamma\phi} f_j\) to be positive real. On this contour the real maximum for the positive sign occurs exactly at the passages with this value. If these are simple, the straight descending rays give the regular strictly quadratic maximum required by the Appendix. The single simple case is excluded there, and a pair obeys (5) of the Appendix. We next exclude a cubic passage, for which there is only one passage with this value.

### A cubic passage

We supply the needed deformation argument since a splitting cubic need not have uniformly separated ordinary saddles. All integrals here are of the exact angular function, and the analytic relative estimates from the Appendix are used only where the leading real exponent is strictly positive. Outside the neighborhood of the selected point the upper bound (3) of the Appendix gives a strictly smaller exponential rate, also for small fixed perturbations of \(\phi\). For the negative sign use \(\phi+\pi/\gamma\) in place of \(\phi\), leaving the limiting exponent unchanged.

At the central direction write the holomorphic phase, with \(t=1/x\), as
\[
          h_t(\theta)=ik e^{i\gamma\phi} t^\gamma
                           \Psi(v_t(\theta),1/t).
\]
It depends holomorphically on a small Puiseux parameter and has a cubic stationary point at the limit with positive real value. In an analytic coordinate \(w\) depending holomorphically on that parameter it is
\[
                        h_t=C(t)+w^3/3-\nu(t)w,\qquad \nu(0)=0.       \tag{3}
\]
For justification first reduce the initial germ to \(C(0)+w^3/3\) by a local cube root. On a small closed coordinate disk use the Banach algebra of functions continuous there and holomorphic inside. The map taking a scalar constant, a scalar linear parameter, and a varying coordinate function to the right side of (3) has invertible differential at the initial values: the linearization sends \((c,a,b)\) to \(c-aw+w^2 b(w)\). Its inverse is bounded by Cauchy estimates at zero and the maximum principle after division by \(w^2\). The analytic implicit function theorem gives the assertion, shrinking the disk to keep a nonsingular coordinate. By cube-root rotation and choice of orientation arrange the two descent rays to have arguments \(-\pi/3,\pi/3\). At \(t=0\) the logarithmic coordinate construction of the contour gives these straight rays also in the new coordinate near zero, since the value difference there is real negative. At small \(t\) use those same rays in the moving coordinate and connect the outer ends by small arcs in the strict-loss region.

At \(\arg x=\phi\) for the positive sign or \(\arg x=\phi+\pi/\gamma\) for the negative sign, the exponential is \(e^{R^\gamma h_t}\). The local multiplier after taking out \(p_\sigma x^m R^{\gamma/2}\), including the angular differential in the coordinate \(w\), is holomorphic, uniformly bounded and tends locally uniformly to a function nonzero at zero. This follows from (4) of the Appendix, since \(P\ne0\) and \(H\ne0\) there. Use \(\lambda=R^\gamma\) and \(z=\lambda^{2/3}\nu(t)\).

If \(z\) is bounded, on scaling \(u=\lambda^{1/3}w\) the integral after removing \(e^{\lambda C(t)}\), the indicated prefactor and \(\lambda^{-1/3}\), tends to a fixed nonzero factor times
\[
             I(z_*)=\int_{\infty e^{-i\pi/3}}^{\infty e^{i\pi/3}}
                             e^{u^3/3-z_* u}\,du,
                  \qquad z_*=\lim z .
\]
Use the two rays via zero, dominated after scaling by \(C e^{-|u|^3/3+C|u|}\). Existence of the limit follows from the Puiseux expansion on the fixed ray. For the opposite sign the limit is either also zero argument or \(e^{-2\pi i/3}z_*\), since a nonzero limit requires the leading term of \(\nu\) to have power \(2\gamma/3\) in \(t\). Continue the same Puiseux parameter through this change of argument. These two integrals cannot both vanish. Indeed \(I''=z I\) by integration by parts, and \(I(0),I'(0)\) are nonzero by direct integration on the rays (the multipliers of the positive real integrals are \(2i\sin(\pi/3),-2i\sin(2\pi/3)\)). Thus \(I(z)\) and \(I(e^{-2\pi i/3}z)\) solve the same equation with nonzero constant Wronskian. For one sign there is an exponentially growing integral, contradicting the bounded exact right side in (11) of the Appendix.

If \(|z|\to\infty\), perturb \(\arg x=\phi+\delta\) by an arbitrarily small fixed amount for the positive sign. The phase in (3) gains the factor \(e^{i\gamma\delta}\); rotate \(w\) by \(e^{i\gamma\delta/3}\) to restore the cubic normalization. The effective \(\nu\) becomes \(e^{2i\gamma\delta/3}\nu(t)\) with \(t=R^{-1}e^{-i(\phi+\delta)}\). Its limiting argument has nonzero slope in \(\delta\), because the leading power of \(\nu\) is less than \(2\gamma/3\). Choose the perturbation so the effective \(\nu\) avoids the negative real ray by a fixed angle. Retain the same notation after this rotation, with the constant also rotated. Use \(b=\sqrt{\nu}\) of positive real part, so \(\Re b\gtrsim|b|\), \(\lambda |b|^3\to\infty\), \(b\to0\). Use the line \(w=b+i y\) for \(|y|\le r\), with \(r\) fixed small. The polynomial relative to its value at \(b\) there is exactly
\[
                              -b y^2-i y^3/3 .
\]
Here the two ends can be connected to the original outer descent rays keeping the real part below that saddle value by at least \(c|b| r^2\), with \(c>0\) fixed for small \(t\). Explicitly start at \(b\pm i r\) and turn on its circle toward the ray of angle \(\pm\pi/3\). At the start the angle lies inside the corresponding descent sector by at least \(c'|b|/r\); the real cubic is negative with magnitude at least \(c''|b| r^2\) throughout this turn. The linear term is \(O(|b|^2 r)\) and the saddle correction \(O(|b|^3)\). Join by short radial segments on the rays and in a fixed strictly descending sector at their outer ends, allowing for the small rotation. These deformations are in the holomorphic coordinate disk and can be made in the region where the leading real phase is positive. All connecting pieces are negligible since \(\lambda|b|r^2\) grows at least as fast as a fixed multiple of \(\lambda^{2/3}\) eventually. On the line scale \(y=(\lambda |b|)^{-1/2}Y\). The cubic term in the exponential tends to zero on bounded intervals, and the complex Gaussian, with coefficient \(b/|b|\) tending to a point of the open right half-plane, has a nonzero integral by Gaussian domination. The multiplier tends to a nonzero value on this scale. Thus the saddle contributes an exponential of strictly positive leading rate times a nonzero factor on this scale. All parts outside the chart have a fixed exponential loss. This contradicts (11) again, proving exclusion of a cubic passage.

### The paired critical points

On the generic parameter arc considered above we now have, at every angular point, a pair of distinct simple critical points \(s,t\) of the same value satisfying (5) of the Appendix. In the next computation \(t\) denotes a **second projective coordinate**, not the small radius. On a smaller arc choose one pair for which those identities hold identically. This is possible because there are finitely many holomorphic label pairs locally, and a finite union of discrete zero sets cannot cover an open parameter disk. Write \(g_1,g_2\) for the two branches of \(G^{1/\gamma}\) at \(s,t\) chosen above and \(Q_0\) for their common tangent quadratic. The second derivative relation of (5) becomes
\[
          A(s)(g_1''(s)-Q_0'')=A(t)(g_2''(t)-Q_0'').                  \tag{4}
\]
Indeed at either point the projective second derivative of \((g/D)^\gamma\) is \(\gamma (Q_0/D)^{\gamma-1}(g''-Q_0'')/D\). To change to \(\theta\) multiply by \(c_0^2 D^2\), since the first derivative vanishes. Also \(d\cdot v_0=A/D\). The remaining factors are common and nonzero.

The exact integral identity for a quadratic derivative gives
\[
              2(g_2(t)-g_1(s))=(t-s)(g_1'(s)+g_2'(t)).
\]
Since \((g_2'(t)-g_1'(s))/(t-s)=Q_0''\), differentiation along the parameter arc gives
\[
               (g_1''(s)-Q_0'')\,ds+(g_2''(t)-Q_0'')\,dt=0 .
\]
The coefficients are nonzero by simplicity. Using (4) gives \(ds/s+dt/t=0\), hence \(st=C_0\ne0\). Neither point can be constant, since then both would be and the two tangencies would fix \(Q_0\), contrary to variation of \(\omega\). Use \(s\) as parameter after shrinking. Set
\[
                   W(s)=g_1(s)-s^2 g_2(C_0/s)/C_0 .
\]
The quadratic identity just given yields \(W'=2sW/(s^2-C_0)\), so \(W=K(s^2-C_0)\) with a constant \(K\). We show \(K=0\). Otherwise continue the additive identity on paths avoiding the zeros and poles of both radicands. If either branch changes on a based loop, it changes by a constant root of unity. Subtracting the identities forces both changes nontrivial and forces the two summands to be proportional. The original nonzero polynomial difference then makes both single valued, a contradiction. Thus \(G\) is the \(\gamma\)-th power of a polynomial up to a constant: every zero multiplicity is divisible by \(\gamma\) by small loops, with the same true at infinity in the binary form. The two polar zeros then give \(G\propto A^\gamma\). Each branch is proportional to \(s\) in its own argument, so \(W\) is proportional to \(s\) and cannot equal the proposed nonzero quadratic. This proves \(K=0\).

Consequently the quadratic \(Q_0\) is itself invariant under \(Q_0(s)\mapsto s^2 Q_0(C_0/s)/C_0\): the two quadratics have identical values and first derivatives at the two points by the branch identity. In particular \(D\) has this same symmetry. The relation between its constant and quadratic coefficients reads
\[
                    \omega_1+i\omega_2=-C_0(\omega_1-i\omega_2).       \tag{5}
\]
The entire irreducible angular component is in this plane by identity. Raising the relation between the \(g_i\)'s to the power \(\gamma\) shows that the projective roots of \(G\) are preserved with multiplicities by \(s\mapsto C_0/s\).

If \(G\propto A^\gamma\), the equality \(W=0\) requires the two linear branches \(g_i\) to have identical coefficients. A quadratic tangent to this same linear polynomial at two distinct points coincides with it, which is impossible for a simple stationary pair. Thus this case admits no arc with two poles. Otherwise the zero multiset of \(G\) has a nonempty finite set of nonpolar roots. Composing the symmetry \(s\mapsto C_0/s\) with its conjugate by \(s\mapsto-1/\bar s\) gives a dilation with modulus \(|C_0|^2\) or its inverse, preserving that set. Hence \(|C_0|=1\). With \(C_0=-e^{2i\alpha}\) for real \(\alpha\), (5) is the complexification of the real meridian through the horizontal direction \((\cos\alpha,\sin\alpha)\). Reflection in this meridian acts on projective null directions by exactly \(s\mapsto C_0/s\), as is seen from \(v_1+i v_2=-2s^2,\ v_1-i v_2=2,\ v_3=2s\) for \(v=v(s)\).

### Factorization of the first angular equation

When \(G\) is not proportional to \(A^\gamma\) every component has the two-pole property. Each therefore lies in one of the real meridian planes just proved, and equals its intersection with the complex unit quadric since that intersection is an irreducible conic. The linear form of such a plane divides \(f_0\) in the quadric coordinate ring, as the plane ideal there is prime. Divide by these forms repeatedly. When \(G\propto A^\gamma\), necessarily \(H\) is proportional to \((d\cdot v)^m\) on the cone. Each component must lie on one of the two exceptional polar latitudes. Each latitude consists of two complex lines interchanged by real conjugation. Since \(f_0\) is real, presence of either forces both, so the latitude equation divides \(f_0\) in the coordinate ring: its quotient ring is reduced, given by \(\omega_1^2+\omega_2^2=0\) in the two remaining variables. Division by this real form leaves a real quotient.

For completeness the intrinsic polynomial degree on the affine quadric is additive on products because the leading relation is the irreducible quadratic \(Q\): reduce a top term divisible by \(Q\) using \(Q=1\), until the highest class is nonzero modulo \(Q\); those classes multiply in a domain. Hence the only units are constants. Any nonconstant remainder has zeros by the Nullstellensatz and has a curve of zeros by the hypersurface dimension theorem on the smooth affine quadric. Thus the divisions continue to a constant, removing exactly \(m\) linear factors since the top nonzero harmonic of \(f_0\) has degree \(m\). This proves the preliminary alternatives in (1).


### Removing the meridian alternative

Assume (1) of the meridian or polar proof in its meridian case with all its hypotheses, and retain the paired simple critical branches and polar agreement established in its proof and Appendix. Then this alternative is impossible.

Choose coordinates \(d=e_3\) and one of the meridians \(\omega_1=0\). On an open arc \(\omega=(0,b,c)\), \(b^2+c^2=1\), \(bc\ne0\), the two stationary directions are related by reflection across the meridian, as proved by the reciprocal relation \(st=C_0\). Use the open arc with the same two holomorphically labeled saddles at which polar agreement holds, or the infinite set with an interior accumulation of angular points for a fixed pair. In the latter case all meromorphic identities below follow by that accumulation. To select the small-radius germ at each such point use
\[
 \omega(w,b)=(w,b,c(w,b)),\qquad c(w,b)^2=1-b^2-w^2,\qquad c(0,b)=c,
 \quad f(t,\omega)=t^{-m}F(t\omega,t).
\]
The latitude coordinate here is \(c\). Weierstrass preparation gives a Puiseux root \(w(t)\to0\) of \(f(t,\omega(w,b))=0\), keeping \(b\) fixed: the first coefficient has a finite positive order along this transverse disk, even for a repeated meridian. The paired saddles and their phase match can be taken using these very arcs in the contour proof.

On the null cone \(H\) equals a nonzero constant times the product of the horizontal meridian factors, by retaining the highest spherical degree in (1) (a top difference vanishing on the unit quadric is divisible by \(Q\) at highest degree). Use projective vectors \(v_\pm=(\pm X,Y,1)\), \(X^2=-1-Y^2\), at the two directions. They have nonzero last coordinate since \(P\ne0\), and \(X\ne0\) since they are distinct. By reflection symmetry
\[
                g(Y)=P(v_+)=P(v_-)
\]
is a polynomial of degree \(2m\) with nonzero leading coefficient. Indeed the horizontal product squared is unchanged by reflection (the multiset is invariant by (1) and the null-zero reflection law), and no real horizontal factor vanishes at \((\pm i,1)\). The normalized leading phase is
\[
           \frac{g(Y)}{[2(\pm Xw+Y b+c(w,b))]^\gamma}.
\]
At \(w=0\) stationarity implies
\[
                   \frac cb=T(Y)=\gamma\, g(Y)/g'(Y)-Y .
\]
This is nonconstant with \(T(Y)\sim Y/(2m)\) at infinity. The chosen parameters therefore lie on a nonconstant algebraic curve finite over a generic \(Y\), using \(b^2=(1+T^2)^{-1},\ c=b T\) and the equation for \(X\). Pass to an irreducible component containing an accumulating set and use its smooth projective model. It has a point over \(Y=\infty\). At such a point \(b\to0,\ c\to\pm1,\ bY\to 2m c,\ b X\to\pm i\,2m c\).

Continue the full stationary values of the two phases
\[
         t^\gamma\Psi\left(\frac{v_\pm}{2(\pm Xw+Y b+c(w,b))},1/t\right)
\]
by solving the critical equations in the variable \(Y\) at fixed \(w,b,t\), one branch at each of the starting directions. At generic parameters the two Hessians are nonzero. Denote the difference of their stationary values by \(J(w,b,t)\). This is a local analytic function at \(w=t=0\) with algebraic Taylor coefficients meromorphic on the curve (use the implicit recurrence with nonzero Hessian and the rational recursion for the simple large root). In particular no choice of a varying contour is required for the algebraic continuation of each coefficient. The derivative \(J_w(0,b,0)\ne0\) because the two denominator derivatives are \(2X,-2X\), the stationary values are nonzero and the stationarity removes derivatives of \(Y\). The unique analytic root \(w_*(b,t)\) with zero constant term has meromorphic coefficients as well. Equality of polar parts on the chosen Puiseux arc gives \(J(w(t),b,t)=O(t^\gamma)\). Thus \(w(t)-w_*(b,t)=O(t^\gamma)\) by simple division. Consequently the coefficients of degrees less than \(\gamma\) in \(f(t,\omega(w_*(b,t),b))\) vanish identically on this curve, first by the accumulating set and then meromorphic identity. All these steps can start in an open arc of simple labels, with an accumulation point away from the poles of the fixed finite recurrences.

We evaluate this last identity at a point over \(Y=\infty\). Change the local stationary variables to \(y=bY,\ x'=bX\) with \(x'^2=-b^2-y^2\), and \(w=b u\). The normalized null vector is
\[
                  v=\frac{(\pm x',y,b)}{2b(\pm x'u+y+c(bu,b))}.
\]
Write \(\hat v=bv\), holomorphic near the limiting parameters and with \(H(\hat v)\ne0\) there. Its last coordinate vanishes to first order in \(b\), and \(d\cdot v\) stays finite nonzero. The phase multiplied by \(b^{2m}\) is holomorphic at \(b=0\). In detail, to compute \(t^\gamma\Psi\), put \(r=t^{-m}L\) on the outer branch and omit the complement in \(F\) as it affects no polynomial part. The determining equation, after multiplication by \(t^{m\gamma}\), is
\[
             L^\gamma+\sum t^{a_{ph}} L^{p+2h} B_{ph}(v)=0,
             \qquad a_{ph}=m(\gamma-p-2h)-h\ge0 .
\]
Writing \(L=b^{-m}\hat L\) and multiplying by \(b^{m\gamma}\) replaces \(v\) by \(\hat v\) and \(t\) by \(tb\) exactly. The nonzero root at \(tb=0\) is \(-H(\hat v)\) and is simple. The scaled phase is the Taylor truncation through degree \(\gamma\) in \(t\) of \(d\cdot v\,\hat L^2\); this proves holomorphy. At \(b=u=t=0\) the dependence on \(y\) is a nonzero constant times \(y^{2m}/(y+c)^\gamma\). It has a simple stationary point at \(y=2m c\). Both limiting values coincide there and the derivative of their difference in \(u\) is nonzero by the opposite nonzero \(x'\)'s. The two implicit recurrences are therefore regular in these coordinates through \(b=0\). By local uniqueness on the punctured overlap \(w_*(b,t)=b u_*(b,t)\) with \(u_*\) holomorphic near the limiting parameters. All its coefficients in \(w_*\) tend to zero.

It follows that \(f(t,(0,0,\pm1))\) has its coefficients of orders below \(\gamma\) all zero for the limiting sign. But \(f\) has coefficient one at \(t^{m+1}\), since \(p+h\le 2m\) for every lower term. As \(m+1<2m+1\), this is impossible. This concludes the meridian exclusion.





## Module VIII

# Excluding polar vertices by the first angular perturbation

## Statement

Assume the analytic hypotheses (1) and (2) of the directional estimates in the Appendix, with \(m\ge2\), the polynomial \(F\) real and all its terms as specified there. The polar alternative
\[
 f_0(\omega)=C (d\cdot\omega-1)^{J_+}(d\cdot\omega+1)^{J_-},
 \quad J_++J_-=m,\qquad C\ne0                                      \tag{1}
\]
on the unit quadric is impossible. Here \(f_0\) is the constant term in \(t\) of \(f(t,\omega)=t^{-m}F(t\omega,t)\). Thus the analytic hypotheses cannot hold in this polar case. The result uses the two signs of a fixed plane. No claim is made here about general walls with no such polynomial or point continuation.

## Proof

Take \(d=e_3\); write \(z=\omega_3\), \(\eta=(\omega_1,\omega_2)\), \(\eta\cdot\eta=1-z^2\). All angular polynomials are restricted to the complex unit quadric. The hypotheses give
\[
                f(t,\omega)=\sum_{j=0}^{m} t^j f_j(\omega)+t^{m+1},
        \qquad \deg f_j\le m-j ,
\]
because \(p+h=m+j,\ p+2h\le2m\) for each term contributing to \(f_j\). For each \(j\) there is at most one term in any harmonic degree, so \(f_j=0\) identically means that all those \(B_{ph}\) vanish. The top harmonics give \(H(v)=C(d\cdot v)^m\) on the null cone, by taking leading forms modulo \(Q\). In this proof we use the estimates (3), (4) and exact angular integral (11) of the Appendix.

### Small arcs at a pole

Write \(j_0\ge1\) for the first nonzero index after the constant term, counting the monic term as \(f_{m+1}=1\). Uniformly for \(H(v)\ne0\) on compact sets,
\[
   t^\gamma\Psi(v,1/t)=P(v)+O(t^{j_0}),\qquad
                P(v)=C^2(d\cdot v)^\gamma,\quad \gamma=2m+1.          \tag{2}
\]
Indeed put \(r=t^{-m}L\) in the large-root computation in the Appendix and ignore the complement to compute the polynomial part. The exponent for a lower term \(B_{ph}\) in the normalized equation is \(a=m(\gamma-p-2h)-h\). With \(j=p+h-m\), one has
\[
                    a-j=(m+1)(2m-p-2h)\ge0 .
\]
Thus for \(j=0\) the nonleading terms have exponent at least \(m+1\); the nonzero leading root is \(-H(v)\), simple. In particular if \(j_0=1\), the coefficient of \(t\) in (2) is exactly \(2(d\cdot v)H(v) B_{2,m-1}(v)\), interpreting a missing term as zero. This follows by dividing the equation at leading order by \(L^{2m}\), since the term with \(a=1\) must have \(p+2h=2m\).

Let \(\varepsilon=\pm1\) with \(J=J_\varepsilon>0\) and take the local branch \(z=\varepsilon\sqrt{1-\eta\cdot\eta}\). In the angular mean at \(\omega=(\eta,z)\) choose an analytic frame so that
\[
    v_\eta(\theta)|_{\eta=0}=(i e(\theta),\varepsilon)/2,
      \qquad d\cdot v_\eta(\theta)
           =\frac{\varepsilon}{2}(1-i\eta\cdot e(\theta))+O(|\eta|^2).
                                                                         \tag{3}
\]
Here \(e(\theta)\) runs around the horizontal unit circle once as \(\theta\) runs through a period \(\pi\). The notation \(v_\eta\) denotes the null vector in the integral, unrelated to a unit tangent on the real wall. To check the choice, at the pole decompose \(\omega\) as the sum of \((\pm i e_1,\varepsilon)/2\) and lift each by \(V\). The cross term in \(V(p\cos\theta+q\sin\theta)\) is perpendicular to both and has the required imaginary length by nullity. Changing a spinor sign chooses the orientation. Transport an orthonormal frame by an analytic complex orthogonal transformation taking the pole to \(\omega\), for instance by orthogonalization, and lift the two transformed null vectors continuously by local roots. This gives the same transported angular parametrization by the cross-term identity. The derivative of its vertical coordinate follows directly from \(2v_\eta\cdot\omega=1\) and \(z=\varepsilon+O(|\eta|^2)\). We use \(y=e^{2i\theta}\) with an orientation for which \(e=( (y+y^{-1})/2,(y-y^{-1})/(2i))\). All expansions hold on compact subsets of \(0<|y|<\infty\).

There cannot be a Puiseux solution of \(f=0\) at this pole with
\[
        \eta(t)=t^\alpha u+o(t^\alpha),\qquad
                  0<\alpha<j_0,\quad u\cdot u\ne0.                     \tag{4}
\]
Indeed the limiting phase in (2) is the nonzero real constant \(P_0=C^2(\varepsilon/2)^\gamma\). Its first variation is \(t^\alpha(-i\gamma P_0 u\cdot e(\theta))\). The Laurent polynomial in parentheses is \(a y+b/y\) with \(ab\ne0\). On the circle \(|y|=\sqrt{|b/a|}\) it is a nonzero complex constant times a real cosine. Select a fixed ray \(x=1/t=R e^{i\phi}\) and the positive sign such that \(\Re(ik e^{i\gamma\phi}P_0)>0\) and the real part of the rotating coefficient of the cosine after multiplication by \(ik e^{i(\gamma-\alpha)\phi}\) is nonzero. This is possible on every open interval of admissible angles, choosing a continuous Puiseux determination. After removing the common exponential \(\exp(ik P_0 x^\gamma)\), the integral has a single ordinary stationary maximum at scale \(R^{\gamma-\alpha}\). For precision, the normalized nonconstant phase
\[
       t^{-\alpha}\big(t^\gamma\Psi(v_\eta,1/t)-P_0\big)
\]
is holomorphic in a Puiseux parameter near the fixed circle and converges with derivatives to the indicated cosine. The maximum continues by the implicit function theorem. Move its short contour segment to the nearby saddle, keeping endpoints joined in the strict-loss region. The strict negative real second derivative persists; scale the real parameter by \(R^{-(\gamma-\alpha)/2}\) to get the nonzero Gaussian contribution as in (12) of the Appendix. After extracting \(p_\sigma x^m R^{\gamma/2}\), the multiplier in (4) of the Appendix tends to a nonzero **constant** over the circle and the nearby deformations, by (3) above. The full leading real exponent stays uniformly positive so the relative estimate applies on all these pieces. Outside the maximum chart one loses a fixed positive multiple of \(R^{\gamma-\alpha}\) in the real exponent, after extracting the common factor. This contradicts the \(O(|t|)\) right side of (11) in the Appendix.

At the pole the order of \(f_j\), for each \(1\le j\le m+1\), must consequently satisfy
\[
              \operatorname{ord}_{\eta=0} f_j\ \ge\
                             2J-j/j_0.                                \tag{5}
\]
Indeed restrict to \(\eta=s u\) on a generic line with \(u\cdot u\ne0\), preserving the orders of all nonzero coefficients. The equation has order \(2J\) in \(s\) at \(t=0\), hence by preparation a unit times the product of \(2J\) factors \(s-s_i(t)\), with convergent Puiseux roots. Each root has order at least \(j_0\) by (4), allowing identically zero roots. The coefficient of \(s^i\), \(i<2J\), therefore has order in \(t\) at least \(j_0(2J-i)\), also after multiplication by the unit. This proves (5). For \(J=0\) the inequality holds without an argument.

In particular \(f_{j_0}\) has orders at least \(2J_\varepsilon-1\) at the two poles. If \(j_0=m+1\) this is impossible at either pole of positive multiplicity. For the other indices, a polynomial \(f_j\) of degree at most \(m-j\) decomposes on the quadric into terms
\[
         (\omega_1\pm i\omega_2)^h p_h^\pm(z),
                   \qquad \deg p_h^\pm\le m-j-h,\qquad h\ge0,
\]
using \((\omega_1+i\omega_2)(\omega_1-i\omega_2)=1-z^2\) and counting \(h=0\) once. Distinct azimuths cannot cancel the lowest Taylor order at a pole by rotation of the horizontal coordinates. For any nonzero term at \(j=j_0\) the sum of the two orders is
\[
       2h+2\operatorname{ord}_{1}p_h^\pm
                   +2\operatorname{ord}_{-1}p_h^\pm\le 2(m-j_0).
\]
Its lower bound is \(2m-2\), even if one pole has multiplicity zero (in that case the true bound is stricter). Therefore \(j_0=1\), both multiplicities are positive, and equality is necessary. Each \(h\) occurring in \(f_1\) is odd and the polynomials \(p_h^\pm\) are constants times
\[
             (z-1)^{J_+-(h+1)/2}(z+1)^{J_--(h+1)/2}.                  \tag{6}
\]
Only nonnegative powers occur, and the constants for opposite azimuths are conjugate by reality.

### The first simultaneous perturbation

At either pole set \(\eta=t u\). By (5),
\[
                    Q_\varepsilon(u)=
            \left.t^{-2J} f(t,(tu,\varepsilon\sqrt{1-t^2u\cdot u}))
                                               \right|_{t=0}
\]
is a polynomial of degree \(2J\) in the two complex coordinates, with leading part a nonzero constant times \((u\cdot u)^J\). Every zero \(u\) of this polynomial is reached by a bounded Puiseux arc \(u(t)\to u\) giving an actual lifted zero for \(t\ne0\). Restrict the displayed holomorphic divided equation to a transverse disk on which \(Q_\varepsilon\) has an isolated zero there, and use preparation. Along any such arc
\[
           t^\gamma\Psi(v_{\eta(t)}(\theta),1/t)
                          =P_0+t\, L_u(y)+o(t),                       \tag{7}
\]
where the error is holomorphic in a Puiseux parameter after division by \(t\), and
\[
       \frac{L_u(y)}{P_0}=-i\gamma u\cdot e(\theta)
                +2 B_{2,m-1}(v_0(\theta))/H(v_0(\theta)).             \tag{8}
\]
In (8) \(v_0\) is the polar vector of (3). The last quotient is a Laurent polynomial with exactly the azimuths of \(f_1\). In fact \(B_{2,m-1}\) on the null cone is the homogeneous part of degree \(m-1\) obtained from (6) with the transverse factors, since subtracting traces does not change cone values. At \(v_0\) those factors give nonzero constants times \(y^{\pm h}\) and the vertical coordinate is nonzero.

We prove that no \(h\ge3\) can occur. Otherwise let \(h\) be the largest one. For all \(u\), \(L_u\) has poles at both ends of the cylinder of order \(h\), and has the form
\[
                       L_u(y)=a y+b/y+L_0^*(y),                     \tag{9}
\]
where \(a,b\) are invertible affine coordinates on the \(u\)-plane and \(L_0^*\) is fixed. Consider any irreducible component of \(Q_\varepsilon=0\) in these coordinates. We show it must be a line of finite nonzero slope, incompatible with the highest homogeneous part, proportional in these coordinates to \((ab)^J\).

### The critical values of (9)

On an open regular arc of the component label all critical points, orders and coincidences of critical values holomorphically, omitting exceptional parameter values. This is possible since we are factoring polynomial equations over an algebraic curve, using squarefree parts and local analytic branches. For each group with the same critical value \(c\), differentiate \(L_u-c\) with respect to a regular parameter of the component. At a critical point of order \(j\) the derivative has a zero of order at least \(j-1\). After multiplication by \(y\) this derivative is
\[
                        \dot a y^2-\dot c y+\dot b .
\]
It is nonzero as a polynomial because the parameter is regular. Thus each group contains only one ordinary stationary point, a pair of such points, or one cubic point. Orders are orders of vanishing of \(L_u-c\). Only critical points in \(\mathbb C^*\) are counted here.

There is a cycle homologous to the positive unit circle on which \(|L_u|\le M\) for some \(M>0\), with equality at one or more critical points. Each equality point is visited exactly once, via two distinct central descent rays in the local coordinate \(\log(L_u/c)=v^j\). Here is the construction. Lower the modulus threshold from infinity until the two superlevel components about zero and infinity first join. All components of the open superlevel have poles by the maximum principle, and for small positive levels a path between the poles misses the finitely many zeros. Thus the joining threshold \(M\) is positive and finite. At \(M\) the open superlevel still has two components by openness of joinability. Their closures meet since the closed superlevel is connected by nested intersection of connected compact superlevels from below and is the closure of the open one. Any such meeting is critical by the regular level theorem. Use the oriented boundary of the high component about zero, truncating the point zero and the sectors in small critical disks if necessary; its class about zero is one. Away from critical points push the finitely many regular level arcs slightly toward lower modulus. At a critical point the high sectors alternate with low sectors in the displayed logarithmic coordinate. Color a high sector by its high component. Join adjacent ends of the boundary of the zero component directly in the low sector between two high sectors of its own color. At a meeting of both colors there are exactly two transitions since \(j\le3\), hence two remaining ends, entering distinct low sectors. Join those once through the stationary point by the central descending rays there. At a nonmeeting all ends have already been joined. These replacements respect the boundary orientation and preserve homology since the disks contain no pole. The level graph off the small disks has finitely many arcs and circles by compactness and regularity. The resulting finite sum of contours has the stated properties, in particular single traversal of every maximum.

Pick a meeting value \(c\). Let \(N=2m=\gamma-1\). Choose \(\phi\) so that \(ik e^{iN\phi}c\) is positive real. Consider the following rays of \(x=R e^{i\phi_l}\) and signs:
\[
                 \phi_l=\phi+l\pi/N,\qquad \sigma_l=(-1)^l .
\]
Then \(\sigma_l e^{iN\phi_l}=e^{iN\phi}\), and
\(\sigma_l e^{i\gamma\phi_l}=e^{i\gamma\phi} e^{il\pi/N}\).
There are two consecutive \(l\)'s with \(\Re(\sigma_l ik e^{i\gamma\phi_l} P_0)>0\), since every open semicircle contains at least \(N-1\ge3\) consecutive grid points. For each of them (4) of the Appendix applies uniformly on the entire fixed contour and small deformations. After extracting
\[
         p_{\sigma_l} x^m R^{\gamma/2}
                         \exp(\sigma_l ik x^\gamma P_0),
\]
the remaining integrand, with angular differential \(d\theta=dy/(2iy)\), is
\[
                         D_l(t,y)\exp(R^N h_t(y)),
       \qquad h_t(y)=ik e^{iN\phi}
              \frac{t^\gamma\Psi(v_{\eta(t)}(\theta),1/t)-P_0}{t}.
\]
Here the subscript on \(D_l\) indexes the ray. This holomorphic multiplier tends uniformly on compact contour neighborhoods to a nonzero constant depending on the ray, independent of \(y\), by (3) and (4) of the Appendix and the constancy of \(H(v_0)\) and \(P_0\). The phase family \(h_t\) is holomorphic in a chosen Puiseux parameter at zero by (7), and has limit \(ik e^{iN\phi}L_u(y)\). Use the same Puiseux continuation for the two rays. The exact angular identity (11) of the Appendix requires this normalized integral to be exponentially small of order at most \(e^{-c' R^\gamma}\) for some \(c'>0\), since the original right side is \(O(|t|)\).

For ordinary stationary passages, the local Gaussian estimate is particularly simple. The stationary point moves holomorphically in the Puiseux parameter, so translate a small contour segment with it, joining in the strict-loss region. The strict quadratic maximum gives Gaussian domination on scale \(R^{-N/2}\), as in the proof of (12) of the Appendix. It contributes
\[
    (D_l^* K_j+o(1)) R^{-N/2}
                 \exp(R^N h_t(y_j(t))),\qquad
    K_j=\frac{\tau_j\sqrt{2\pi}}
                  {\sqrt{-ik e^{iN\phi} (L_u)''_{\theta,j}\tau_j^2}} ,   \tag{10}
\]
where \(D_l^*\ne0\) is common to the passages on the ray (including any normalization of the mean), \(\tau_j\) is the oriented tangent in \(\theta\) coordinates and the root is principal. The rest loses a fixed fraction in the real exponent at scale \(R^N\). Thus one simple passage with value \(c\) is impossible. For two simple passages the polar parts of the two stationary values of
\[
                    \Psi(v_{\eta(t)}(\theta),1/t)-P_0 t^{-\gamma}
\]
must agree. Otherwise perturb the ray by a small fixed angle to make the first differing polar term have nonzero real part after including the sign and \(ik\). This keeps positivity of the leading real constant and the strict quadratic maxima of the first modulation at the two passages. One exponentially dominates the other, which is impossible. The difference of the two constant terms is independent of continuation of the Puiseux parameter. The two consecutive rays therefore require \(K_1 e^{\sigma_l ik B}+K_2=0\) for both signs, where \(B\) is that constant difference. The tangents and the phases in (10) are identical on the two rays. Hence \(K_1^2=K_2^2\), giving
\[
                             (L_u)''_{\theta,1}=(L_u)''_{\theta,2}.   \tag{11}
\]

For clarity we exclude the cubic case in detail. At a cubic passage reduce \(h_t\) locally to
\[
                         C(t)+w^3/3-\nu(t)w,\qquad \nu(0)=0
\]
in an analytic coordinate depending holomorphically on the Puiseux parameter. First use the local cube root at zero parameter. On a small closed disk in this coordinate use the Banach space of continuous functions holomorphic inside, with sup norm. The map from the constant, the linear parameter and the coordinate function to this cubic expression has derivative \((c,a,b)\mapsto c-aw+w^2b(w)\) at the starting data. This is invertible with bounded inverse by Cauchy estimates and division after subtracting the first two Taylor coefficients. The analytic implicit function theorem and a smaller disk give the claim. Choose the cube-root rotation and orientation so the two descending rays are \(-\pi/3,\pi/3\), and in the moving coordinate use those rays with short outer connectors in the strict-loss region. The multiplier including the coordinate derivative is bounded on the chart with nonzero limiting value at zero.

Put \(\lambda=R^N,\ z_*=\lambda^{2/3}\nu(t)\). If bounded, \(z_*\) converges on each fixed ray. After scaling \(w=\lambda^{-1/3}v\) and extracting \(e^{\lambda C(t)}\lambda^{-1/3}\), the integral tends to a nonzero multiple of
\[
                 I(\lim z_*)=\int_{\infty e^{-i\pi/3}}^{\infty e^{i\pi/3}}
                                      e^{v^3/3-(\lim z_*)v}\,dv.
\]
Domination on the two rays through zero is by \(e^{-|v|^3/3+C|v|}\) times a constant. The two limits of \(z_*\) are related by the factor \(e^{-2\pi i/3}\), because a nonzero finite limit requires leading Puiseux power \(2N/3\) and the change in \(\arg t\) is \(-\pi/N\). But \(I(z)\) and \(I(e^{-2\pi i/3}z)\) have no common zero: integration by parts gives the equation \(I''=z I\) for both functions, and their constant Wronskian is nonzero by direct integration of \(I(0)\) and \(I'(0)\) on the two rays. Those integrals are positive real moments times \(2i\sin(\pi/3)\) and \(-2i\sin(2\pi/3)\), respectively. This contradicts the required smallness on at least one ray.

If \(|z_*|\to\infty\), perturb the selected argument by a small fixed angle \(\delta\). Rotate the cubic coordinate by \(e^{iN\delta/3}\), so the effective linear parameter is \(e^{2iN\delta/3}\nu(t)\) with the new \(t\). Its limiting argument changes with nonzero slope since the initial power is less than \(2N/3\). Avoid the negative real ray by a fixed angle. For the principal square root \(b_*\) of the effective parameter one has \(\Re b_*\gtrsim |b_*|,\ b_*\to0,\ \lambda |b_*|^3\to\infty\). Use the line \(w=b_*+i s,\ |s|\le r\) for fixed small \(r>0\), in the rotated coordinate. Relative to the stationary value the exact phase is \(-b_*s^2-is^3/3\). At both ends turn along the circle of the endpoint radius to the corresponding descending ray: the starting angle is inside that descent sector by at least \(c|b_*|/r\). The negative real cubic along the turn has magnitude at least \(c' |b_*|r^2\), the linear term is \(O(|b_*|^2r)\) and the stationary correction \(O(|b_*|^3)\). The outer ends can thus be rejoined within strict loss, including the small ray rotation. Connectors are negligible since \(\lambda |b_*| r^2\) grows faster than \(\lambda^{2/3}\) up to a fixed constant. Scaling the line by \(s=(\lambda |b_*|)^{-1/2}Y\) yields Gaussian domination and a nonzero complex Gaussian integral, since \(b_*/|b_*|\) tends to a point in the open right half-plane and the cubic tends to zero on bounded intervals. This gives a nonzero contribution with strictly positive limiting real exponent at scale \(\lambda\), again impossible.

We have proved (11) for some identically tied pair on a parameter subarc. Indeed there are only finitely many possible labeled pairs, and their critical equalities and (11) are holomorphic conditions. A finite union of discrete sets cannot cover an arc. Restrict to such a pair \(y_1,y_2\). Differentiate the equality of critical values:
\[
                    \dot a(y_1-y_2)+\dot b(1/y_1-1/y_2)=0 .
\]
Thus both derivatives are nonzero and \(y_1 y_2=\dot b/\dot a\). Differentiating stationarity in the logarithmic variable gives
\[
     \big((y\partial_y)^2 L_u\big)(y_j)\,\frac{\dot y_j}{y_j}
                         +\dot a y_j-\dot b/y_j=0 .
\]
The leading coefficients here are equal and nonzero by (11) since \(\partial_\theta=2i y\partial_y\). Adding the two equations yields \((y_1y_2)'=0\). Thus \(\dot b/\dot a\) is a nonzero constant, and the component is a line of finite nonzero slope. This is impossible since the highest homogeneous part of \(Q_\varepsilon\) in \(a,b\) is proportional to \((ab)^J\). This contradiction disposes of every \(h\ge3\) in (6).

### The linear shift

Only \(h=1\) remains. There is a nonzero real horizontal vector \(A\) with
\[
            f_1=C(A\cdot\eta)(z-1)^{J_+-1}(z+1)^{J_--1}.
\]
On the null cone \(B_{2,m-1}(v)=C(A\cdot v_\perp)(d\cdot v)^{m-2}\). Thus (8) becomes
\[
                  L_u(y)/P_0=-i(\gamma u-4A)\cdot e(\theta).
\]
If \((u-4A/\gamma)\cdot(u-4A/\gamma)\ne0\) this is a nondegenerate cosine on an appropriate circle. Exactly the single ordinary maximum argument for (4), now with \(\alpha=1\), gives a contradiction for each such zero of \(Q_\varepsilon\). Hence every zero is on the two isotropic lines centred at \(4A/\gamma\). Factorization over \(\mathbb C\) and the top part of \(Q_\varepsilon\) imply it is a nonzero constant times
\[
                    ((u-4A/\gamma)\cdot(u-4A/\gamma))^J .
\]
Indeed any irreducible factor must define one of those lines, and each multiplicity is \(J\) by the top term.

The term of degree \(2J-1\) of \(Q_\varepsilon\) can come only from \(f_1\). Relative to the top term, the ratio is \(-A\cdot u/(u\cdot u)\), by the exact identity \(f_1/f_0=(A\cdot\eta)/(z^2-1)\) at \(\eta=t u\). The translated power instead has ratio \(-8J A\cdot u/(\gamma\,u\cdot u)\). Since \(A\ne0\), this requires \(\gamma=8J\), impossible for the odd integer \(2m+1\). This concludes the proof.

## Appendix. Directional estimates and the exact angular integral

# Directional null asymptotics and a two-sign test at the vertex of a wall

### Estimates

Use the following analytic hypotheses. They are written to isolate the asymptotic step from any inverse-problem reduction. Use the bilinear dot product and put \(Q(z)=z\cdot z\),
\[
                      V(a,b)=(a^2-b^2,i(a^2+b^2),2ab).
\]
Let \(m\ge1,\ \gamma=2m+1,\ k>0,\ d\in S^2\). Let the lifted equation on \(r^2=Q(z)\) be
\[
           F(z,r)=r^\gamma+\sum_{p,h}r^p B_{ph}(z)=0,
\]
where \(B_{ph}\) are nonzero homogeneous harmonic polynomials of degrees \(h\), \(p+2h<\gamma,\ p+h\ge m\), \(h\le m\), with \(H=B_{0m}\ne0\). The index \(p\) in this sum is a nonnegative integer; below \(p\in\mathbb C^2\) outside sums denotes a spinor. Put
\[
                  P(v)=(d\cdot v)H(v)^2 .
\]
For \(\sigma=\pm1\) suppose harmonic homogeneous polynomials \(H_\ell^\sigma\) of degrees \(\ell\) satisfy on each compact set
\[
             |H_\ell^\sigma(z)|\le (C/\ell^{1/\gamma})^\ell
                          \quad(\ell\ge1)                              \tag{1}
\]
and for every \(F(z,r)=0,\ Q(z)=r^2\ne0\),
\[
 \sum_{\ell\ge0} Z_\ell^\sigma(kr) H_\ell^\sigma(z/r^2)
             =-p_\sigma r e^{\sigma ikd\cdot z},\qquad |p_\sigma|=1,
 \quad Z_\ell^\sigma(y)= e^{\sigma i y}\sum_{j=0}^{\ell}
       \frac{2^j(\ell)_j}{(2\ell)_j}\frac{(-\sigma i y)^j}{j!}.         \tag{2}
\]
Use falling factorials and empty product one. In the application these signs come from an actual scattered wave and reflection of its conjugate, with the incident plane of coefficient one. They require no second illumination.

For \(v=V(p)\), \(H(v)\ne0\), take any local bounded holomorphic null \(u\) with \(2v\cdot u=1\), and let \(r_*(p,x)\) be the large branch of
\[
                 F(xr^2 v+x^{-1}u,r)=0,\qquad
                        r_*=-x^m H(v)(1+O(1/x)).
\]
Define \(\Psi(v,x)\) to be the polynomial part at infinity, including the constant term, of \(d\cdot v\, x r_*^2\). It is independent of the choice of \(u\) and has leading term \(P(v)x^\gamma\). Set \(b_\ell=4^{-\ell}\binom{2\ell}{\ell}\). Define two sums for \(x\ne0\), holomorphic in \(p,x\) there, by
\[
 \begin{split}
 A_\sigma(p,x)&=\sum_{\ell\ge0} H_\ell^\sigma(v)x^\ell,\\
 L_\sigma(p,x)&=\sum_{\ell\ge0} b_\ell^{-1}
                     Z_\ell^\sigma(k/x) H_\ell^\sigma(v)x^\ell.
 \end{split}
\]
For \(R=|x|\to\infty\), locally uniformly in the spinor, these satisfy
\[
 \begin{split}
 \log(1+|A_\sigma|+|L_\sigma|)
            &\le \max(0,\Re(\sigma ikP(v)x^\gamma))+o(R^\gamma),        \tag{3}\\
 A_\sigma(p,x)&\sim p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)},\\
 L_\sigma(p,x)&\sim
   \sqrt{\pi\gamma\,\sigma ikP(v)x^\gamma}\,
                      p_\sigma x^m H(v)e^{\sigma ik\Psi(v,x)} .          \tag{4}
 \end{split}
\]
The ratios in (4) tend to one uniformly on compacts with \(\Re(\sigma ikP(v)x^\gamma)\ge\epsilon_0 R^\gamma\) for fixed \(\epsilon_0>0\), using the principal root.

Here is a consequence for complex directions at small radius. Let \(\omega(t)=V(p(t))+V(q(t))\), \(Q(\omega)=1\), with bounded convergent Puiseux germs in \(t\) and
\[
                         F(t\omega(t),t)=0 .
\]
Let \(v_t(\theta)=V(p(t)\cos\theta+q(t)\sin\theta)\), with \(\theta\) on the cylinder of period \(\pi\). On a closed piecewise smooth contour (or a finite sum of such contours of total class homologous to the real circle), with total homology class that of the positively oriented real circle, suppose that, for some real \(\phi\), the function
\[
              \Re\{ik e^{i\gamma\phi}P(v_0(\theta))\}
\]
has positive maximum attained at only one or two distinct points. Assume each maximizing point is traversed exactly once in the whole cycle, with precisely one parameter preimage counting parameters modulo their respective periods, in the interior of a smooth regular arc. Assume each is a critical point of the complex polynomial composition \(P(v_0(\theta))\), has nonzero complex second derivative there and lies on a smooth regular contour arc with strictly negative second derivative of that real part in a regular real parameter. Then there must be two. At the two points \(\theta_j\), write \(v_j=v_0(\theta_j)\), \(P''_j=(d/d\theta)^2 P(v_0(\theta_j))\). One has
\[
       P(v_1)=P(v_2),\qquad
              (d\cdot v_1)P''_1=(d\cdot v_2)P''_2.                      \tag{5}
\]
Moreover the two stationary values of \(\Psi(v_t(\theta),1/t)\) continued from these points have identical polar parts in the Puiseux parameter. This is a necessary test. No saddle configuration is assumed to exist in the general inverse problem.

### Proof of estimates

### The large lifted branch

The map \(V\) parametrizes the null cone and \(V(p)\cdot V(q)=-2\det(p,q)^2\). Thus bounded holomorphic complements exist locally at every nonzero \(p\). In the branch equation put \(r=x^m y\) and divide by \(x^{m\gamma}\). The leading equation is \(y^{2m}(y+H(v))=0\). Indeed \(m(p+2h)+h\le m(2m)+m\) in the sum, with equality only at \(p=0,h=m\). The terms from the complement occur with an extra factor \(x^{-2m-2}=x^{-\gamma-1}\) or smaller near the nonzero root. Holomorphic implicit solution in \(1/x\) gives the claimed large branch with locally uniform estimates. Complement changes alter \(y\) by \(O(R^{-\gamma-1})\), proving independence of \(\Psi\). Substituting in the plane also gives
\[
       d\cdot(xr_*^2v+x^{-1}u)=\Psi(v,x)+O(1/R).
\]
The construction applies with \(v\) as variable on the nonzero null cone, so \(\Psi\) is holomorphic in \(v\) there wherever \(H(v)\ne0\).

### A weighted estimate on a segment

Fix a compact set of target spinors with \(H(V(p))\ne0\), and use closed spinor balls of common small radius \(a>0\) about each target \(p_0\), retaining this nonvanishing and uniform constants on slightly larger balls. We omit the sign in sums and write
\[
                  \Phi(p,x)=\sigma ik\Psi(V(p),x),\qquad
             W(p)=R^m\exp\{\max(\Re\Phi(p,x),\epsilon R^\gamma)
                                  +K|p-p_0|^2 R^\gamma\}.             \tag{6}
\]
Here \(0<\epsilon<1\) is arbitrary but fixed. Choose \(K\) large as specified below. The logarithm of \(W\) is Lipschitz on these balls with constant \(O(R^\gamma)\).

From (1), on any such fixed larger compact set, sums with factors \(x^\ell\) cost at most \(e^{C R^\gamma}\) for \(R\ge1\): maximize \(\ell\log(CR/\ell^{1/\gamma})\) and sum the geometric tail beyond a sufficiently large constant times \(R^\gamma\). The same holds with fixed polynomial factors in degree. Truncate at
\[
                    N=\lfloor c R^\gamma\rfloor,\qquad
                    J=\lceil C_1 R^\gamma\rceil
\]
keeping \(N\le\ell\le J\) in a sum denoted by a subscript \(B\). Use small \(c>0\), large \(C_1\). We detail the choices. First take \(0<s_0<1/2\) so small that the global estimate at \(|s_0 x|\) costs at most \(e^{\epsilon R^\gamma/8}\) on the larger compact sets. Then take \(c\) small so \(s_0^{-N}\le e^{\epsilon R^\gamma/8}\) and the absolute sums below \(N\) at radius \(R\) are bounded by \(e^{\epsilon R^\gamma/8}\) for large \(R\), using \(c\log(C/c^{1/\gamma})\to0\). Shrink \(c\) further as needed for the phase comparison below. Choose \(C_1\) so tails beyond \(J\) are bounded by \(e^{-2 R^\gamma}\), uniformly on the enlarged compact sets, and \(c\) with \(c\log(1/s_0)<1/2\). Bounds with a slightly enlarged exponent allow any fixed polynomial factors and \(e^{O(R^m)}\). In particular they permit factors \(Z_\ell^\sigma(kr_*)\) for \(s_0\le s\le1\) on the branch at \(s x\), since the defining sum gives \(|Z_\ell^\sigma(y)|\le e^{2|y|}\). They permit the change of evaluation to \(v+u/((sx)^2 r_*^2)\), using (1) on the corresponding fixed compact set of \(z\)'s. For \(s\le s_0\) the normalized segment bound for the band follows directly from absolute values at \(s_0\), since \(s^{-N}s^\ell\) increases there.

Use the finite norm
\[
      M=\max_{|p-p_0|\le a,\ 0\le s\le1}
                  \frac{|A_B(p,sx)|}{s^N W(p)}
\]
with the removable value at zero. The portion \(s\le s_0\) is \(o(1)\), and the portion \(|p-p_0|\ge a/2\) is \(o(1)\) by taking \(K\) large enough using the global bound. Constants for the following estimates may depend on these fixed choices.

On a band polynomial in \(X\) at a fixed \(p\), use the norm \(\sup_{0<s\le1}s^{-N}|f(sx)|\). A coefficient multiplier \(1/(\ell-h)\) with real \(h<N\) has norm at most \(1/(N-h)\) by integrating \(f(uX)u^{-h-1}\) for \(0<u<1\). For \(|y|\le C R^m\), the multiplier \(Z_\ell^\sigma(y)\) equals
\[
             \sum_{j=0}^{\lfloor N/4\rfloor}
                  \frac{y^{2j}}{2^j j!\prod_{h=1}^j(2\ell-2h+1)}        \tag{7}
\]
up to pointwise errors \(O(e^{-c_2 N\log R})\), with \(c_2>0\). Indeed its equation \(Z''-2\ell Z'/y+Z=0\), obtained from the finite formula or spherical Hankel equation, fixes the Taylor coefficients below degree \(2\ell+1\). Use the exponential bound on \(|y|=N\) for the remainder. The displayed multiplier differs from identity by \(O(R^{2m}/N)=O(R^{-1})\) in segment norm. In what follows, pointwise multiplier errors of this size \(O(e^{-c_2 N\log R})\) before summation are negligible even against the global \(e^{O(R^\gamma)}\) and the factor \(s_0^{-N}\).

For \(|p-p_0|\le a/2\) and \(s\ge s_0\), set \(v=V(p)\), \(r=r_*(p,sx)\), \(u=V(q)\) a bounded complement, and \(y=(s x r)^{-2}=O(R^{-\gamma-1})\). We freeze these parameters in multipliers. For homogeneous harmonic polynomials the exact angular identity is
\[
 [y^j]H_\ell^\sigma(v+yu)=
 \frac{\binom{\ell}j}{\binom{2\ell}{2j}}
                   [t^{2j}]H_\ell^\sigma(V(p+tq)).                    \tag{8}
\]
For proof it suffices to test \((V(w)\cdot z)^\ell\) by the determinant identity. These powers span: the restriction of homogeneous harmonics to the null cone is injective by Fischer decomposition, and the powers of the binary linear forms after restriction span all homogeneous binary forms of degree \(2\ell\) by Vandermonde. For \(1\le j\le N/2\), the prefactor in (8) is the multiplier
\[
          \frac{(2j)!}{4^j j!}\prod_{h=0}^{j-1}\frac1{\ell-h-1/2}
\]
of norm at most \((Cj/N)^j\). On the circle \(|t|=\delta j/R^\gamma\) with a fixed sufficiently small \(\delta>0\), \(W(p+tq)\le e^{Cj} W(p)\) by (6). Cauchy on that circle in (8) gives segment norm, after multiplying by \(y^j\), at most
\[
          M W(p)\left(\frac{C R^{2\gamma}|y|}{Nj}\right)^j .
\]
The sum over positive \(j\le N/2\) costs \(O(R^{-1}) M W(p)\). For \(j>N/2\), Cauchy in the \(y\)-variable itself on a fixed circle using (1) gives a bound \(e^{C R^\gamma}\sum_{j>N/2} (C|y|)^j\) for the summed evaluations in segment norm, since \(s^{\ell-N}\le1\). This is negligible. Applying (7) next to the modified band polynomial and evaluating at \(sx\) gives
\[
 \frac{\left|A_B(p,sx)+p_\sigma r
           \exp\{\sigma ikd\cdot(sx r^2 v+(sx)^{-1}u)\}\right|}
                  {s^N W(p)}
                 \le C R^{-1}M+o(1).                                  \tag{9}
\]
All finite-part and tail errors here decrease exponentially in \(R^\gamma\).

The second term in the numerator divided by \(s^N W(p)\) is uniformly bounded. To see this, if the leading real exponent \(\Re(\sigma ik P(v)x^\gamma)\) is below \(\epsilon R^\gamma/2\), its value at \(sx\) is at most \(\epsilon R^\gamma/2\) and \(O(R^{\gamma-1})\) corrections and \(s_0^{-N}\) fit within the cutoff. Otherwise the derivative of \(\Re\Phi(p,sx)\) in \(s\in[s_0,1]\) is at least \(c_3 R^\gamma\) for fixed \(c_3>0\), using the leading power. Take \(c\) so small that \(N/s_0<c_3R^\gamma\); division by \(s^N\) still leaves the maximum at 1. This proves the bound. By (9) and the outer portions of the supremum, \(M\le C\) for large \(R\). Now use \(p=p_0,s=1\), so the spatial penalty is zero. This proves (3) for \(A\) on the nonvanishing charts, with an arbitrarily small cutoff, and proves (4) there for \(A\) on strictly positive sectors by choosing \(\epsilon<\epsilon_0/2\). In fact its relative error is \(O(R^{-1})\).

### Circle weights and the upper bound near zeros

To pass to \(L_\sigma\), use the exact multiplier
\[
      b_\ell^{-1}=(\ell+1/2)\int_0^1 u^\ell(1-u)^{-1/2}\,du.           \tag{10}
\]
First discard \(Z_\ell^\sigma(k/x)\) from the band, temporarily. Thus the band sum with multiplier (10) is the integral of
\((X\partial_X+1/2)A_B(p_0,X)\) at \(X=u x\) against \((1-u)^{-1/2}du\). Its norm on the segment \(X=s x\), with the normalization \(s^{-N}\), is bounded by \(C R^\gamma W(p_0)/\sqrt N\). Indeed the weighted band estimate just proved applies also with base point \(x'\) satisfying \(|x'/x-1|\le R^{-\gamma}\), with the **same** band limits. All the choices of small and large cutoffs can be made with strict margins, so the estimates are uniform for this relative change of radius. The weights at the target differ by at most a fixed factor by the polynomial derivative bound. Thus on the circle \(X=s u x'\) the sum is bounded by \(C(su)^N W(p_0)\); Cauchy differentiation in \(X\) costs \(C R^\gamma\) for the Euler derivative, and \(\int_0^1 u^N(1-u)^{-1/2}du=O(N^{-1/2})\). Reinsert \(Z_\ell^\sigma(k/x)\) with (7), using its distance \(O(R^{-2}/N)\) to identity in norm and the negligible Taylor error. This proves the upper estimate for \(L\) on these charts. Low degrees and the high tail also cost negligibly by (1), since \(b_\ell^{-1}=O(\sqrt{1+\ell})\).

On the positive sectors the leading term of (10) can be found more precisely. Use \(p=p_0\) and \(\phi_0=\sigma ik P(v)x^\gamma\). The integrated part with \(u\le1-\eta\), for any fixed small \(\eta>0\), is negligible by the \(u^N\) bound, with cutoff chosen below \(\epsilon_0/2\). For \(u\ge1-\eta\) the estimate (4) for \(A\) applies at \(X=u x\) with a slightly smaller positive constant. Differentiating the relative asymptotic by Cauchy on a relative circle of radius \(R^{-\gamma}\), with the exponential varying by at most a constant factor and the omitted bands still negligible, gives
\[
 (X\partial_X+1/2)A_B(p,X)
   =(1+O(R^{-1}))\,\gamma u^\gamma \phi_0\,
                    p_\sigma (ux)^m H(v)e^{\Phi(p,ux)} .
\]
After factoring off \(e^{\Phi(p,x)}\), the exponent has real part bounded above by \(-c_4(1-u)R^\gamma\) for a fixed \(c_4>0\). With \(s=R^\gamma(1-u)\) the exponent difference is \(-s\gamma\phi_0/R^\gamma+o(1)\) uniformly for bounded \(s\). The dominating kernel is \(s^{-1/2}e^{-c_4 s}\). Its complex Laplace counterpart has integral \(\sqrt\pi(\gamma\phi_0/R^\gamma)^{-1/2}\) on the positive half-line, with principal root. This yields exactly the factor \(\sqrt{\pi\gamma\phi_0}\) in (4) with uniform relative error tending to zero. The reinstatement of \(Z_\ell^\sigma(k/x)\) above is negligible at this scale.

For \(H(V(p))=0\) the upper estimate with an arbitrarily small positive cutoff follows by the maximum principle in a complex line of spinors. At each such point choose a line on which the polynomial is not identically zero, and a small circle around the point avoiding its zeros and with \(|kP(V(p))|\) arbitrarily small. The same holds in a compact thin family of parallel translated circles. The upper bounds already proved on that family imply the same bound near the point. A finite cover of a compact spinor set using these neighborhoods and the nonvanishing charts proves (3). Normal convergence throughout the domains of the sums follows from (1).

### Exact angular mean and stationary values

For any homogeneous harmonic \(H_\ell^\sigma\) one has
\[
     \frac1\pi\int_0^\pi H_\ell^\sigma(V(p\cos\theta+q\sin\theta))\,d\theta
                       = b_\ell H_\ell^\sigma(V(p)+V(q)).
\]
For a power of a null form this is the elementary moment of \((A\cos\theta+B\sin\theta)^{2\ell}\), by the determinant identity; use the same spanning argument as in (8). By holomorphy and periodicity any indicated contour can be used. Put \(x=1/t\). Applying (2) at \(r=t\), \(z=t\omega(t)\), yields
\[
 \frac1\pi\int L_\sigma(p(t)\cos\theta+q(t)\sin\theta,x)\,d\theta
                         =-p_\sigma t e^{\sigma ik t d\cdot\omega(t)}. \tag{11}
\]
The right side is \(O(|t|)\) in modulus.

For \(\sigma=+1\), first use \(\arg x=\phi\). Near the indicated maxima (4) holds with a uniform sector constant. Away from small neighborhoods of the maxima (3) gives a strict exponential loss relative to the maximal leading real exponent, since that exponent is strictly positive. The stationary points of
\[
               x^{-\gamma}\Psi(v_t(\theta),x),\qquad x=1/t,
\]
continue as convergent Puiseux series \(\theta_j(t)\) by the implicit function theorem at the nondegenerate critical points. In taking these series fix an arbitrary local determination of the Puiseux parameter, continuing it when changing the argument of \(t\). The limiting polynomial composition and the limiting contour are the same on all determinations. Write \(\Psi_j(t)=\Psi(v_t(\theta_j(t)),1/t)\).

We detail the local asymptotic in (11). Move each small contour segment to the translated segment through its continued saddle, joining endpoints by small arcs in the strict-loss region. The exponent is holomorphic near the segment and the amplitude before approximation is holomorphic as well. For a regular real parametrization with tangent \(\tau_j\) at the limiting point, the real part of the exponent relative to the continued value is bounded by \(-c R^\gamma s^2\) in a fixed small interval of the centered real parameter \(s\). This follows by Taylor expansion and the strict negative second derivative, also after a small change of \(\arg x\). On scaling \(s=R^{-\gamma/2}y\), the exponential quotient tends on bounded intervals to the Gaussian with exponent \(\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2 y^2/2\); here the argument is fixed. The rest is dominated by a fixed Gaussian times a bounded factor after removing the common powers of \(R,x\). Formula (4) is uniform on this segment; hence its relative error contributes \(o(1)\) on that scale. Consequently the contribution, including the factor \(1/\pi\), is
\[
      (D_{j,\sigma}+o(1))\,p_\sigma x^m e^{\sigma ik\Psi_j(t)},
\qquad
 D_{j,\sigma}
   =\frac{\tau_j H(v_j)}{\pi}\,
       \frac{\sqrt{\pi\gamma\,\sigma ik e^{i\gamma\arg x}P(v_j)}
                          \sqrt{2\pi}}
            {\sqrt{-\sigma ik e^{i\gamma\arg x}P''_j\tau_j^2}}.        \tag{12}
\]
Both square roots of complex numbers use the right half-plane determination. The coefficient is nonzero and its square is
\[
                          -2\gamma H(v_j)^2 P(v_j)/P''_j.            \tag{13}
\]

A single maximum is impossible by (11). If two complex values of \(P\) differ at the two maxima, rotate the argument of \(x\) slightly to make one real maximum strictly dominant. Both leading critical points stay stationary, the curvature inequalities persist and the rest of the contour stays strictly lower by compactness away from their neighborhoods. This is again impossible. When the two leading values agree, any nonzero polar term in \(\Psi_1-\Psi_2\) would also produce exponential dominance, by choosing the nearby fixed ray so the highest polar coefficient after multiplication by \(ik\) has nonzero real part there. A power \(t^{-a}\), \(a>0\) rational, permits such a choice on every open interval of angles. This proves equality of polar parts.

Let \(B\) be the constant term of \(\Psi_1-\Psi_2\) on this cover. To use \(\sigma=-1\) change \(\arg x\) to \(\phi+\pi/\gamma\). The leading real parts, curvature inequalities and constants in (12) are then identical to those for \(\sigma=+1,\arg x=\phi\), since \(\sigma e^{i\gamma\arg x}\) is unchanged. Both constant terms of the Puiseux expansions are unchanged by continuation, and the polar equality persists. Formula (11), divided by either diverging stationary contribution, implies for both signs
\[
                          D_{1,+} e^{\sigma ik B}+D_{2,+}=0 .
\]
Thus \(D_{1,+}^2=D_{2,+}^2\). By (13), \(P(v_1)=P(v_2)\ne0\), and \(P(v_j)=(d\cdot v_j)H(v_j)^2\), this is precisely (5). This proves the test.



## Appendix II. Uniform radial escape and finite valence

# Uniform radial escape on the full quadric and the algebraic alternative

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix an arbitrary real centre \(o\) and suppose the scattered wave of a measured column has single-valued Helmholtz continuation on \(\mathbb R^3\setminus\{o\}\). Use coordinates about \(o\) and the incident phase normalization there. On
\[
              (t,\omega)\in\mathbb C^*\times\mathcal Q,\qquad
                  \mathcal Q=\{\omega\in\mathbb C^3:\omega^2=1\},
\]
take the total germ and its real-space conjugate, continued from positive real radius \(t\) at spatial point \(t\omega\), with the conjugation performed before continuation. Squares are bilinear; norms are Hermitian. Let \(D\) be any irreducible complex hypersurface component of their common zero set. Such a component exists for a physical column, and any original realization has a nonempty open part of its lifted wall on one such component.

Uniformly over these hypersurfaces one has
\[
                    |t|=o(|\omega|)\qquad (|\omega|\to\infty),         \tag{1}
\]
with the radii also bounded over compact angular sets. This holds even at angular ends asymptotic to null directions perpendicular to \(d\). It only applies to the hypersurface part of the common set.

For each such \(D\), exactly one of the following is true.
* The number of its distinct radii per direction is bounded by a finite integer \(N\) on the whole quadric, and \(D\) is algebraic. More precisely in \(t\ne0\) its equation can be taken to be
\[
                  t^N+\sum_{j=1}^N a_j(\omega)t^{N-j}=0,\qquad
                         \deg a_j\le j-1,                             \tag{2}
\]
where \(N\) is the maximal count.
* For all directions outside a countable union of pluripolar sets on the complex quadric there are infinitely many distinct nonzero complex radii in that component, accumulating at zero. In particular the count is infinite at area-almost every real direction on the unit sphere.

Thus if even on a set of positive spherical area the pair of continued fields has only finitely many common complex radii per direction, every original realizer has an open patch on the regular real locus of a real irreducible complex polynomial surface. The conclusion requires neither a finite singularity order nor a specified upper bound for the finite counts. A finite count of real radii alone is not assumed to give it.

## Proof

### Domain and elementary estimates

Translate and normalize so the plane is \(e^{ikd\cdot x}\). For every \(\epsilon>0\) the scattered germ admits a smooth source \(f_\epsilon\) supported in \(|x|<\epsilon\), by cutting the continued field off near zero and applying \(-\Delta-k^2\); the convolution with the outgoing fundamental solution agrees outside by uniqueness. On the lift in the statement the distance root for \(y\) in the support has the determination
\[
       r_y=t\left(1-2\omega\cdot y/t+y^2/t^2\right)^{1/2}
\]
by the expansion near 1 whenever \(|t|\ge C_0\epsilon|\omega|\) with sufficiently large absolute \(C_0\), using \(|\omega|\ge1\). Then \(|t/r_y|\le2\), \(|r_y-t|\le C_1\epsilon|\omega|\). The continued pair is
\[
           e^{\pm ikt\,d\cdot\omega}+ t^{-1} e^{\pm ikt} A_\pm,
                 \qquad |A_\pm|\le C_\epsilon e^{C_1 k\epsilon|\omega|},   \tag{3}
\]
by the Green formula for \(f_\epsilon,\bar f_\epsilon\) with opposite kernel signs. All the expressions agree on overlaps, by equality on the real end and holomorphic identity on the connected domains with strict radius inequality. Indeed the quadric is connected and paths in its base lift at sufficiently large radius; the radial fibres are exteriors of disks. Taking \(\epsilon\) arbitrarily small gives the full holomorphic continuation on the stated product.

Multiplication of the two zero equations gives \(|t|^2=|A_+ A_-|\) where (3) applies. This bounds all common radii over each compact set of directions. For any such direction the fibre in \(\mathbb C^*\) is discrete by holomorphy. The continued field agrees with each physical solution throughout its connected own exterior off the centre by continuation with one point removed. There are boundary points away from the centre with nonzero exterior normal derivative by Dirichlet data and Cauchy uniqueness (zero extension across a patch with vanishing derivative would solve the equation and vanish on an open set). Near such a point the complex field has smooth real and imaginary parts extended as real analytic functions to both sides; take a real linear combination with nonzero normal derivative. Its real analytic zero set contains the actual wall locally as an open patch by the implicit function theorem. Both total and conjugate therefore vanish on the complexification, by maximal total reality on that sheet. Lifting at positive real radius gives the asserted hypersurface and a patch in one irreducible component. Here we use the usual locally finite irreducible decomposition of complex analytic sets; a local full smooth sheet must belong to a component of the same dimension.

### A bounded angular annulus through every direction

For each \(\omega_*\) put \(W=|\omega_*|\). We claim that for \(W\) sufficiently large there is a complex rotation \(\omega(\xi)\) on a fixed closed annulus \(L^{-1}\le|\xi|\le L\), with \(\omega(1)=\omega_*\), satisfying
\[
       \sup|\omega(\xi)|\le C W,\qquad
       \min_{\text{two circles}} |d\cdot\omega(\xi)-1|\ge c W           \tag{4}
\]
with absolute constants. We give the construction allowing a complex rotation frame. Normalize \(\omega_*/W\). Its possible limit vectors as \(W\to\infty\) are Hermitian-unit null vectors \(v\). For each such \(v\), choose a real rotation axis \(e\) not parallel to \(d\) and with \(v\cdot e\ne0\). Rotate the components in the perpendicular plane through a complex angle with \(\xi=e^{i\phi}\). The angular scalar of the rotated \(v\) has form \(a\xi+b/\xi+c'\), where \(a,b\) are both nonzero. In fact the squared bilinear length of the transverse projection of \(v\) is \(-(v\cdot e)^2\ne0\), so both circular components are nonzero, as are those of the real transverse projection of \(d\). By compactness, finitely many axes suffice, with both moduli bounded below for the selected choice in a neighborhood of the entire compact set of limiting vectors. The normalized vectors for large W lie in this neighborhood. Taking one sufficiently large \(L\), the term \(a\xi\) dominates the bounded and inverse terms on the outer circle, and \(b/\xi\) dominates on the inner one, also after subtracting \(1/W\). This proves (4); the norm bound follows directly from the bounded rotation matrices on this annulus.

Now fix any point \((t_*,\omega_*)\) on a common hypersurface. Pull that hypersurface back to \((t,\xi)\) using the annulus above. Near each preimage point this is a zero set of a single holomorphic equation, not identically zero since the radial fibres are discrete. In particular no isolated point can result. Work on the closed annulus and write \(B(\xi)=d\cdot\omega(\xi)-1\). All radii at the preimage points are bounded for this fixed \(W\). By (3), applied at the two signs separately, there are constants independent of \(\epsilon,W\) in the first term of
\[
                 |\Im(k t B(\xi))|\le C_2\epsilon W^2+C_\epsilon' W
                                      =:M_W .                         \tag{5}
\]
Indeed for \(|t|\ge\max(1,C_0\epsilon |\omega|)\) use the two upper bounds in (3) after removing \(e^{\pm ikt}\). Otherwise use \(|B|\le C W\) and the trivial modulus bound. Increase the constants to make \(M_W\ge1\).

On the preimage curve use the holomorphic function
\[
            \frac1{B(\xi)}
                     \tanh\left(\frac{\pi k t B(\xi)}{8M_W}\right),
\]
removing the singularity at \(B=0\). By (5) it has no poles there and the hyperbolic tangent has modulus at most one. Its maximum is at most \(1/(cW)\) by (4). Indeed use the maximum principle on local curve branches: on approach to \(t=0\) the function tends uniformly to zero for this fixed annulus, and there are no other escape points away from the two boundary circles. An excess interior maximum can also be excluded by a small strictly subharmonic perturbation of the squared modulus by \(|t|^2+|\xi|^2\), on a compact truncated preimage. The equation is defined in a neighborhood of every point with \(t\ne0\), including over both circles.

For points where \(|B|\le cW/2\), inversion of \(\tanh\) on the strip \(|\Im z|\le\pi/8\) now gives \(|t|\le C M_W/W\), increasing constants for the fixed \(k\): use \(|\operatorname{artanh} z|\le2|z|\) for \(|z|\le1/2\), or the value at the removable point. To ensure this at the starting point we may and do take \(L\) still larger in (4) so that the lower bound \(c\) exceeds 4; the leading terms there grow linearly in \(L\), and \(|B(1)|\le W+1\). This \(L\) stays fixed independently of \(\epsilon,W\). Thus \(|t_*|\le C\epsilon W+C_\epsilon''\). Sending first W and then the inverse source radius to infinity proves (1).

### Analytic finite-fibre alternative

Fix an irreducible hypersurface component \(D\) and set
\[
       K(\omega)=\{0\}\cup\{t\in\mathbb C^*:(t,\omega)\in D\}.
\]
It is compact, locally uniformly bounded and has closed graph by the preceding bounds and closedness of \(D\) in the punctured product. Near each nonzero fibre point a Weierstrass polynomial in \(t\) describes the local cluster, by discreteness of the fibre. Thus every such point persists as nearby points, allowing collisions; zero belongs permanently. This proves Hausdorff continuity by compactness. For \(n\ge1\) take the logarithm \(u_n\) of the maximum of the Vandermonde product \(\prod_{i<j}|t_i-t_j|\) over \(n+1\) members of \(K\), with \(\log0=-\infty\). It is upper semicontinuous and plurisubharmonic, allowing the identically \(-\infty\) case. Indeed restrict to a local coordinate disk through a point of finite value, select a maximizing tuple of distinct members and take convergent one-parameter Puiseux branches through the nonzero entries by the local polynomials. Use a common finite power cover and take the constant branch for zero if it occurs. The logarithm of the absolute product is harmonic near zero on the cover; the mean inequality on each sufficiently small circle descends since the covering takes normalized angular measure to itself. At \(-\infty\) the inequality is automatic.

If every \(u_n\) is nontrivial, their \(-\infty\) sets give the asserted exception for infinite count. Each meets the real sphere in an area null set. For clarity, in local holomorphic coordinates straightening the real sphere to a real rectangle by analytic complexification, a plurisubharmonic function which is \(-\infty\) on a set of positive real area must be identically \(-\infty\). Indeed apply Fubini and the elementary fact that a polar set in a complex disk has length zero on a real interval (positive length supports a restriction of Lebesgue measure with finite logarithmic energy, or use the local logarithmic potential representation). First a positive length of slices must be identically \(-\infty\), and then every transverse slice is identically \(-\infty\). The identity conclusion extends on the connected quadric. The infinite discrete fibres can accumulate only at zero by compactness.

If any \(u_n\) is identically \(-\infty\) the count is bounded. Let \(N\) be its finite positive maximum counting distinct nonzero roots. On the open set where that maximum is attained, these roots give a monic polynomial of degree \(N\) with holomorphic coefficients: each separated cluster there has only one distinct value, obtained by the normalized trace of its local Weierstrass polynomial. At drops in the root count two roots can coalesce away from zero. To account for this, observe that the product of all the nonzero roots times the squared Vandermonde of these \(N\) roots tends to zero at any drop in distinct count, by compactness. Extend this latter function by zero. It is continuous, holomorphic off its zero set and therefore holomorphic by Radó's theorem (apply on coordinate lines, then separate analyticity). Its zero set is proper. The elementary symmetric coefficients extend across that analytic set by local boundedness. On each fibre the nonzero roots of the extended polynomial are exactly the points of \(D\), by continuity of the roots of monic polynomials and persistence of each nonzero fibre point, including at a collision.

By (1) the coefficient \(a_j\) is \(o(|\omega|^j)\), first on the full-count locus and then throughout. On the affine quadric a holomorphic function with this bound is a polynomial of degree at most \(j-1\). Indeed split under the flip of the third coordinate into an even part and the third coordinate times an even part, descending to entire functions of the first two coordinates. This follows at the branch points by the local Taylor series in the third coordinate. For the even part the bound is \(o(|\omega'|^j)\) at infinity on \(\mathbb C^2\), by the quadratic relation, so its degree is at most \(j-1\). For the quotient odd part on each line \(\omega'=s w\) with \(w^2\ne0\), the third coordinate has size comparable to \(|s|\) at infinity, so the quotient has degree at most \(j-2\) on that line (zero if \(j=1\)). Its homogeneous Taylor coefficients above that degree vanish on an open set of \(w\)'s and hence identically. This proves (2). In particular the finite alternative gives an algebraic hypersurface in the punctured product.

Finally a finite count of all the common zeros on positive real area forces the finite alternative for each selected \(D\). Its image under \((t,\omega)\mapsto t\omega\) lies on an irreducible complex polynomial surface, taking Zariski closure. Indeed the projection has finite fibres and is a local isomorphism off \(t=0\), so the algebraic closure has dimension two, and analytic irreducibility of \(D\) gives irreducibility of the closure. For the selected physical open wall patch, reduce to a regular point of that surface: the complex singular locus has dimension at most one and cannot contain the real analytic patch by complexification. Conjugation preserves the irreducible surface by identity from that real patch, so its defining equation can be scaled to be real. This proves the final assertion.

