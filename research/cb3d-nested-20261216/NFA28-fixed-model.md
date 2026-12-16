# NFA28. One fixed marked divisor along sparse angular levels

The preceding countertests can even be made on **one and the same** marked analytic divisor. The levels will only be a sparse subsequence, with circular test compacta, and their observable will not arise from a physical pressure. In particular, there is no physical counterexample here.

Use permanent coordinates $X=1/x$, $Y=1/y$, $Q^2=XY$. Let $P(v)$ have the meaning of NFA28-model. Choose successively integers $n_i$ growing sufficiently rapidly as specified below, and use
\[
 L_i=\log n_i,\quad R_i=e^{\sqrt{L_i}},\quad d_i=1/R_i,\quad
 m_i=\lceil2\sqrt{L_i}\rceil,\quad j_i=2m_i+1,\quad C_i=\sqrt{n_i/d_i}.
\]
Use the polynomials $h_{n_i}$ from NFA28-strip-model. Define the symmetric real polynomials
\[
  B_i(X,Y)= C_i d_i\big((d_iX)^{m_i}+(d_iY)^{m_i}\big)
         h_{n_i}((d_iX)^{j_i}) h_{n_i}((d_iY)^{j_i})
\]
and impose the fixed equation
\[
                      P(Q^2)-Q\sum_{i\ge1}B_i(X,Y)=0.               \tag{1}
\]
Take its full reduced marked divisor in the twice punctured product.

## Choice of scales and fixed geometry

For a candidate scale as $n_i\to\infty$, $B_i$ tends to zero on every fixed compact bidisk. Indeed the $h_{n_i}$ terms are bounded there since their arguments tend to zero and $\log(C_i d_i)-m_i\log R_i\le-3L_i/2$. We can therefore make $\sup |B_i|\le \epsilon_0\,2^{-i}$ on $|X|,|Y|\le\max(8,2R_{i-1})$ with $R_0=1$. Simultaneously require
\[
        \sup_{|X|,|Y|\le2R_i}
                \left|\sum_{k<i}B_k(X,Y)\right|\le n_i^{1/i}.       \tag{2}
\]
This is possible since the earlier sum is a fixed polynomial, and $\log R_i=\sqrt{L_i}$. Take $R_i$ increasing at least by factors of 4. The series is locally normally convergent and entire. The value of the left side of (1) at either missing axis is 1, excluding approach to an axis with the opposite coordinate bounded. The same constant term at $Q=0$ after fixing either nonzero projection excludes constant projections on a component. Symmetry and conjugation hold with the specified radial marks.

For the positive real mark on the physical slice write $X=u e^{i\theta}$, $Y=u e^{-i\theta}$, $Q=u>0$. The equation is a uniformly small real analytic perturbation of $P(u^2)=0$ on $1/2\le u\le3$, also in first derivatives by Cauchy estimates, taking $\epsilon_0$ sufficiently small. The two simple positive roots give two separated analytic radial graphs. Smoothness of the rotated boundaries at both poles follows from evenness and periodicity in $\theta$ together with analyticity, equivalently analyticity in $\cos\theta$ near both endpoints. Both walls and their connected star-shaped obstacles are now fixed throughout the sequence.

## The whole exterior labels at the selected levels

Take $K_{n_i}=\{|x|\le d_i\}$. At this scale abbreviate $n=n_i$, $R=R_i$, $d=d_i$, $C=C_i$, $j=j_i$, $m=m_i$; write $z=dX$, $w=dY$, $r=d Q$, so $r^2=zw$. With $|z|=1$ fixed and $w=r^2/z$, the $i$-th term $Q B_i$ is precisely
\[
             C r(z^m+w^m)h_n(z^j)h_n(w^j).                          \tag{3}
\]
On $|r|\le1+n^{-1/4}$ we have $|X|,|Y|\le 2R$. By (2) and the tail choice, the remaining terms $Q\sum_{k\ne i}B_k$ have modulus at most $|r| n^{o(1)}$. Also $|P(r^2/d^2)|\le n^{o(1)}$. For the $h_n$ factors in (3), the bounds $c_1\le|h_n|\le C_1\sqrt{\log L_i}$ hold up to radius $1+1/(8 L_i)$ for their arguments, by the same Cauchy argument as in NFA28-strip-model on the larger circle $1+1/(2L_i)$. This covers $w^j$ since $j=O(\sqrt{L_i})$.

On $|r|=1+n^{-1/4}$, the modulus in (3) is at least $c C ((1+n^{-1/4})^{2m}-1)\ge c' n^{1/4}$. Thus the full fixed equation has exactly $2m+1$ zeros in this disk by Rouché, counting analytic orders, since the two $h_n$ factors are zero-free there. On $|r|=A_*/C$ the earlier and later terms are $o(1)$ and $P=1+o(1)$. For a large fixed $A_*$, the same argument gives precisely one simple root, with
\[
                  y/n=A((1-1/L_i)z^j)/(1-1/L_i)+o(1)               \tag{4}
\]
uniformly, using the strip map $A$ and the estimates of NFA28-strip-model. The error from the other scales in (4) is $n^{-1/2+o(1)}$ including the factor $\log L_i$.

For every root with $|w|\le1$, (3) implies
\[
               |r|(1-|w|^m)\le n^{-1/2+o(1)}.
\]
If $|r|\le1/2$, its modulus is first $n^{-1/2+o(1)}$ and then $O(1/C)$ since the left-hand terms besides (3) are $1+o(1)$ in the original equation. It must be the previously found unique small $r$. All others with $|w|\le1$ thus have $-\log |w|\le n^{-1/2+o(1)}/m$. There are at most $2m$ such roots, including projection multiplicity on the reduced divisor by the argument principle and local perturbation. Every label with $|w|>1$ has $|y|<d$. This proves the small angular price and gap uniformly in the angle. The corresponding $\limsup_{\delta\downarrow0}$ estimates for inward perturbation of the $z$ contour hold at every fixed selected level since the larger circle in $r$ above is zero-free uniformly and contains all contributing labels. Roots there vary continuously with multiplicity; taking the reduced divisor only lowers the upper bounds.

Thus N207, the small-weight assertion of N209, the one-high count, the gap of NFA28-gap, and the limiting horizontal law of NHJ27-lines at these levels coexist with the two fixed real walls. The slope defect still diverges as in NFA28-strip-model by N207 (4). One can even regard the circular compacta as a subsequence of sublevels of a single radial subharmonic logarithm in the punctured $x$ plane, using a continuous increasing convex interpolation through $(\log R_i,n_i)$ in the variable $\log(1/|x|)$, choosing the scales sufficiently rapidly to have increasing secant slopes. This is only an abstract scalar observable.

The test does not realize the meridian PDE or its full incidence phases; it gives neither the physical short test at any level nor the all-level transfer between consecutive physical compacta. Its purpose is to isolate the insufficiency of a slope passage based only on the angular, same-level count and selected high-line law, even on a fixed analytic incidence.
