# N247. A signed two-bank constraint on the true radial cover

Use NHP38-half and N245 in the one-axial-puncture alternative. Choose a common uniform log threshold $q\in[N,2N]$ on a selected dyadic block. Use the genuine joint stop at $K_q$ without a safety line. The compactum, its exterior disk parameter $Z=Z_q$, its capacity $d$ and its outer radius $\ell$ are as in N241. Choose a regular real start $(x_0,y_0)=(x_0,\bar x_0)$, or any bounded measure of starts on the two real ovals as in N241. Lift both coordinates to
\[
          U^2=X,\qquad V^2=Y,\qquad UV=r,\qquad r^2=XY
\]
with the **actual** radial mark $r$. Initially $V_0=\bar U_0$, since $r=|x_0|$. The lifted motion does not hit zero. The common reversal of $U,V$ is permitted.

Write $a=(2q-\log N)/k$. At an actual high stop with $Y$ the large coordinate at contact of $X$, let $j$ be the maximizing short sign there, with any tie rule, and take
\[
       \widehat Y=\Re Y-ij a .
\]
Use the root of $\widehat Y$ closer to $V$, denoted $\widehat V$. Define the four-valued variable
\[
       C_Y=\operatorname{sgn}\Re\widehat V+i\operatorname{sgn}\Im\widehat V
           =(1-ij)\operatorname{sgn}\Re\widehat V .
\]
Use zero for $C_Y$ outside this event. Define $C_X$ likewise. A high means the other modulus is $>1$. In any tie of nearest roots choose a measurable sign, equivariantly under simultaneous reversal. The following estimates are in mean absolute error over $q$ (inside that error is the average of the motion with its stated starts):
\[
       \frac{\sqrt{\pi a}}{2}\mathbf E C_X=\mathbf E U_0+o(1),
       \qquad
       \frac{\sqrt{\pi a}}{2}\mathbf E C_Y=\mathbf E V_0+o(1).          \tag{1}
\]
In particular these retain which lift has arrived on each bank. For sign $j$ alone the left real statistic with $(\Re C_Y-j\Im C_Y)/2$ gives the right coefficient $(\Re V_0-j\Im V_0)/2$. This is an absolutely calibrated *signed* law at the original scale. Weak convergence of heights in a strip does not yield (1).

## 1. The harmonic test

In the variable $w$ on $|\Im w^2|<3/2$ take the odd analytic branch
\[
       b(w)^2=\tanh(\pi w^2/4),\qquad b'(0)=\sqrt\pi/2 .
\]
The domain is star-shaped about zero. The quotient by $w^2$ is nonzero holomorphic there and the finite values $\pm1,\pm i$ of $b$ are omitted. The latter assertion uses that $\tanh$ omits both $1$ and $-1$. Take the inverse functions in the following formula by analytic continuation from zero:
\[
       D(w)=\frac4\pi\Big(\Re\arctan b(w)
                                  +i\Im\operatorname{artanh} b(w)\Big).
\]
It is harmonic in each real component, bounded, and
\[
       D(w)=2w/\sqrt\pi+O(|w|^3),\qquad
       D(w)=\operatorname{sgn}\Re w+i\operatorname{sgn}\Im w
                           \quad (|\Im w^2|=1).                     \tag{2}
\]
Indeed $|b|<1$ on the smaller strip preimage, and $|b|=1$ on its two bank preimages, where each quadrant is preserved by $b$. For instance the determination over the upper line with $\Re w>0$ has $b$ in the first quadrant by the explicit hyperbolic tangent and continuation from the imaginary axis in $w^2$. The elementary logarithms of $1\pm i b$ and $1\pm b$ give the square-boundary values in (2). In local coordinates $t=w^2$ the two complex primitives have derivatives $(\pi/8)(1/b-b)$ and $(\pi/8)(1/b+b)$, respectively. These are uniformly bounded for $1/2\le|\Im t|\le 3/2$. Integrating vertically from the lines proves boundedness on the larger domain and a Lipschitz comparison to (2) on the same lifted vertical. On each such segment analytic continuation of the root agrees with nearest sign since the two arguments are in the same open half-plane.

Stop additionally if either $|\Im Y|$ or $|\Im X|$ reaches $5a/4$. The averaged probability is $o(1/N)$ by N245 (3), whose proof uses only uniform marginals and applies at the common uniform level. This safety line comes before the $3N$ cutoff. Apply optional sampling to $\sqrt{\pi a}\,D(V/\sqrt a)/2$. Its initial value is $V_0+o(1)$, and omitting the safety event costs $o(1)$ even for the bounded terminal statistic times $\sqrt a$.

When $|Y|\le1$ the cost is $O(\sqrt{|Y|})$. Its average tends to zero since the contacting coordinate is uniformly small and any fixed band $b_0\le |Y|\le1$ has vanishing probability by NFA28-gap and bounded angular hitting density from fixed starts. When $Y$ is high the error of replacement by $\sqrt{\pi a}\,C_Y/2$ is at most
\[
           C\sqrt N\min\{1,|q-p_j(Y)|/N\}
                    \le C N^{-0.003}|q-p_j(Y)|^{0.503}
\]
by (2), where $p_j$ is as in N245. If the points are not on the stated vertical segment the height discrepancy is at least a fixed fraction of $N$, so the same bound applies. This tends to zero in mean by NHP38-1. This proves (1) in both orientations.

## 2. Reading the spin at an angle

On the two-fold angular cover write $\eta^2=Z(X)$ with the branch specified by $\eta U=\sqrt{X Z(X)}$. On the right take the exterior analytic branch positive at infinity, of value $\sqrt d$ there. Indeed the product extends nonvanishingly over the simply connected sphere exterior. The double exterior is parametrized by the disk in $\eta$, with infinity included at zero. Use $\xi$ for the analogous parameter of $Y$. At contact the corresponding parameter has modulus one. Complete the other by harmonic measure on the disk of that parameter. For either marginal, testing the completed angle against bounded data gives the corresponding harmonic extension at the lifted start by optional sampling.

At an ordinary contact angle $\eta$ let $x=\Phi(\eta^2)$ with $\Phi=Z^{-1}$. If there is exactly one high **marked** label $Y$ over $x$, define $b_q(\eta)$ to be its four-valued spin above with $U=\sqrt{x Z(x)}/\eta$ and $V=r/U$. Use the prime end value from that angle. This is an odd function of $\eta$. Contact sign ties are decided by the same rule on the physical point as above. Away from these angles allow **any** odd measurable extension with $|b_q|\le2$.

On a high event with $X$ contacting,
\[
 \sqrt N\,\mathbf E\big[{\bf1}_{H_Y}|b_q(\eta)-C_Y|\big]=o(1),\quad
 \sqrt N\,\mathbf E\big[{\bf1}_{H_Y}
         |\mathbf E(b_q(\xi)\mid\text{terminal state})|\big]=o(1) . \tag{3}
\]
These estimates again use absolute means over $q$, with positive starting measure. Indeed $|Y|\ge cN$ on the event up to a loss of $o(N^{-0.503})$ by NHP38-1 (2). N241 (4), including the two-mark multiplicity convention of NPA27, gives $|Y Y'|\le C N$ if another high is present and $N/|Y'|\le C(1+R_q)$. Thus any such other height would require $R_q\ge c'N$, which costs $o(N^{-8/5})$ by N245 §4 at the contacting angle. Only threshold-averaged bounds are used, also for the $O(N^{-8})$ exceptional set. The Poisson mean for the other coordinate is $O(\sqrt{d/|Y|})$ by oddness and the expansion at infinity. This proves (3). The estimates with $X,Y$ exchanged are identical.

## 3. Two required low currents on the lifted disk

There are two finite real measures $\sigma_R,\sigma_I$ on the lifted real meridians satisfying
\[
 \int U_0\,d\sigma_R=1,\quad \int U_0\,d\sigma_I=i,\qquad
 \int h(U_0)\,d\sigma_\bullet=\int h(V_0)\,d\sigma_\bullet=0          \tag{4}
\]
for every bounded harmonic function exterior to the lifted inner meridian including infinity. In the $U$-plane each lifted meridian is a smooth Jordan curve invariant under sign reversal and conjugation, since each of the original ovals encloses zero once. For $\Re U$ and $\Im U$ separately subtract the bounded exterior harmonic extension from the inner meridian, take this difference as a density against outer arclength, then subtract its exterior harmonic sweep onto the inner curve. The square integral of the difference on the outer curve is strictly positive by annulus uniqueness and the growth at infinity. Divide by this integral. Conjugation symmetry removes the other linear coordinate, exactly as in N241 (1). These measures have bounded densities. At the fixed starts of these laws $V_0=\bar U_0$.

Let $L$ denote low contacts. With signed expectations under these respective measures (without taking absolute values inside), for all of the above extensions
\[
 \frac{\sqrt{\pi a}}2\mathbf E_{\sigma_R}\big[{\bf1}_L
                   (b_q(\eta)+b_q(\xi))\big]=-2+o(1),
 \quad
 \frac{\sqrt{\pi a}}2\mathbf E_{\sigma_I}\big[{\bf1}_L
                   (b_q(\eta)-b_q(\xi))\big]=2i+o(1).                 \tag{5}
\]
Indeed (4) kills both marginal expectations. On the high portions (3) reads $C_Y$ for the first marginal, $C_X$ for the second, with negligible noncontact contributions. Equation (1) gives (5). The errors are uniform in these bounded extensions, in the absolute mean over $q$. In particular the two real tests $\Re b_q,\Im b_q$ may be replaced by their combinations $(\Re b_q-j\Im b_q)/2$, nonzero on just one specified short sign among the prescribed high angles. Their respective scaled low moments in (5) are $-1$ and $-j$.

For example the second equation restricted to a single sign by this combination forces chains of low angular pairs between marked high vertices with **different values** of that sign's three-valued statistic, with mass at least $c/\sqrt N$ and lengths at most $C\sqrt N$ on a subset of levels of relative measure tending to one. Indeed for the signed low law of $\sigma_I$ the marginal difference off the prescribed high vertices of either sign has total variation $o(N^{-1/2})$ on these levels. The noncontact completion differs from its constant mass times uniform law in variation by at most the integral of $C\sqrt{d/|Y|}$ on the retained highs, as in (3). Its total signed mass vanishes in each orientation by simultaneous reversal of lifts. The high exceptions have already been estimated in (3). Use N241 §4 and retain unsplit paths. Their expected edge count is bounded by the original total variation. Deleting paths longer than $C\sqrt N$ costs $O(1/(C\sqrt N))$ of the statistic. Non-prescribed endpoints cost $o(1/\sqrt N)$. Apply (5) to obtain the assertion. Endpoint changes include transitions to the value zero on the other sign. If transitions changing short sign had mass $o(N^{-1/2})$, the remaining changes would have to reverse the lifted value of the same sign.

These are paths of **angular measures**. Neither coherence of all the physical lifts nor preservation of their signs by intermediate contacts follows. A low endpoint at an angle can have an unrelated high mark. An oscillatory physical pressure readout does not directly determine the lift of a far height without also fixing a real phase period. The unit-plane-only transfer is needed in NHP38-1, in particular at large complex heights where mixed incident data need not be small. The argument by harmonic testing itself imposes no new regularity or absence of vortices. No decision of N has been made.
