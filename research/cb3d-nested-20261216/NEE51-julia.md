# NEE51-9. No wandering target in a fixed angular input window

Let $\alpha$ be any fixed angle on the outer unit circle in the genuine finite expanding correspondence, with no regularity at that angle assumed. Write $X=\alpha e^{-rz}$, $t(Y)=-\log|Y|$, and let $r\downarrow0$ through all positive radii. The multiset of the $d$ active outputs splits as follows, locally uniformly in $\Re z>0$.

* Some $k$, $0\le k\le d$, counted with multiplicity, have the form
\[
                 Y_j=\beta_j\exp(-c_j rz+o(r)),\qquad
                         c_j\ge\lambda .
\]
Here the $\beta_j$ are **fixed** angles. The assertion is as unordered multisets and retains collisions.
* Every other output has $t(Y_j)/r\to\infty$.

Thus a target observed only to have $t(Y)=O(r)$ along a nontangential sequence already belongs to one of these finitely many fixed angular charts. This strengthens the rotated N422 test where bounded angular separation from a target angle was assumed in advance.

## 1. Depth partial sums and boundary derivative measures

For each $1\le i\le d$ use
\[
         u_i(X)=\text{sum of the $i$ smallest of }\{t(Y_j(X))\}.
\]
As in N422, these are positive superharmonic by the local minimum over subsets and continuity across branch values. Use an annulus cut inside the finite active collar, with positive harmonic part and positive Green potential in the Riesz decomposition of $u_i$. On the outer boundary of this annulus let $\nu$ be the measure of that harmonic part; write $\mu$ for the Green-potential measure. Suppose $u_i(\alpha e^{-r_j z_j})/r_j$ is bounded for some $r_j\downarrow0$ and $z_j$ in a compact right half-plane set. We claim
\[
                r^{-1}u_i(\alpha e^{-r z})\longrightarrow b_i\Re z       \tag{1}
\]
in local $L^1$ for a finite nonnegative $b_i$.

Here are details on the boundary estimate for division by $r$ (as opposed to multiplication by $r$ in N422). The harmonic part is the disk Poisson extension of $\nu$ plus a harmonic correction regular and zero at the outer boundary, by the annular representation. The correction contributes a finite multiple of $\Re z$ in the limit. For the disk Poisson part, Fatou at the bounded subsequence gives
$\int |\alpha-\xi|^{-2}\,d\nu(\xi)<\infty$,
excluding an atom at $\alpha$. The divided Poisson kernels on compact scaled sets are bounded by $C_K|\alpha-\xi|^{-2}$ and converge for fixed $\xi\ne\alpha$ to $2\Re z/|\alpha-\xi|^2$.

For the Green part, material supported away from the outer boundary gives a positive harmonic function in a smaller collar with zero outer values and regular first derivative there. One way to see this is to restrict to a closed annular subcollar separated from the support and use the positive Green functions with their common zero boundary values. Reflection across an arc and Harnack on a fixed interior circle give local bounds on all derivatives at the outer edge by a constant times the Green value at an ordinary interior point, integrable by the Riesz representation. Equivalently use the annular Poisson extension from an intermediate circle with zero outer data and integrate the positive kernel formula.

For $w$ near the outer boundary the annular Green function is the disk Green function minus the extension of its inner-circle values with zero outer data. That correction and its outer first derivatives cost $C(1-|w|)$, by the disk Green formula away from the pole and regular annular extension. This integrates since $\int (1-|w|)\,d\mu(w)$ on that collar is finite by evaluation of the Green potential at an interior point. Thus we may use the disk kernel, retaining a regular correction. Fatou gives
\[
                 \int_{\rm collar}
                 \frac{1-|w|}{|\alpha-w|^2}\,d\mu(w)<\infty ,
\]
since at fixed interior $w$ the divided kernel tends to
$(1-|w|^2)\Re z/|\alpha-w|^2$; take a subsequence with $z_j$ converging in the indicated compact set. For a compact $K\Subset\{\Re z>0\}$ the local area integral over $K$ of $r^{-1}$ times this disk Green kernel is bounded by $C_K(1-|w|)/|\alpha-w|^2$. Indeed if $|\alpha-w|\gg_K r$, the estimate follows directly from the logarithmic disk formula. If $|\alpha-w|\le C_K r$ and $1-|w|\ll_K r$, the scaled chart stays distance $\gtrsim_K r$ from $w$ and gives the same bound. For $1-|w|\asymp_K r$ in this latter region the bound is of order $1/r$, by the change to coordinates $(X-\alpha)/r$ and local integrability of the logarithmic singularity. These cases give the asserted domination and hence (1). All these calculations are for one $i$ at a time.

## 2. Uniformity, fixed targets and slopes

The cluster estimate of NEE51-5 §1 applies in every fixed compact scaled set. For two scaled points $z,z'$ sufficiently close, outputs match with pseudohyperbolic distances $\le C_K|z-z'|^{1/d^2}$. This gives a multiplicative distortion of $1-|Y|$ by $1+O_K(|z-z'|^{1/d^2})$, and the same for $t(Y)$ when the outputs are near the boundary. Indeed the ratio distortion follows by a disk automorphism or by hyperbolic distance, using the bounded hyperbolic gradient of $\log(1-|Y|)$, and similarly for $\log t(Y)$ near the rim.

From (1) there is a point in any fixed scaled interior disk where $u_i/r$ is bounded uniformly as $r\downarrow0$. On a connected compact enlargement in the right half-plane, chain finitely many small steps of the preceding matching, starting with those $i$ outputs. They keep depth $O_K(r)$ across the whole compact set. Matching the smallest $i$ from either side now gives equicontinuity of $u_i/r$ on compacta. Therefore (1) is locally uniform. If there is no bounded subsequence of the stated kind, the quotient diverges locally uniformly. Since the partial sums increase with $i$, there is a largest $k$ with the bounded alternative, using $u_0=0$. Exactly $k$ outputs have depth $O_K(r)$ and the next (if present) has depth divided by $r$ tending to infinity locally uniformly. Subtracting (1) gives slopes $b_i-b_{i-1}$ for the ordered small depths, though no ordering of equal branches is required.

At $z=1$, the small output multiset at $r$ and that at $r/2$ can be matched with Euclidean displacements $\le C r$, by the same finite chain within the scaled segment $[1/2,1]$. There is no interchange with the larger depths, since the two groups are separated in ratio. Take the multiset distance given by the minimum over permutations of the maximum matched Euclidean displacement. The dyadic sum converges and gives a limit multiset of $k$ boundary angles with distance $O(r)$ to the multiset at $r$. Intermediate radii and every fixed compact set of $z$ have the same conclusion by the preceding chains. This proves that the target angles are fixed, even when several targets coincide.

For each of those angles $\beta$, rotate every output of the correspondence by $\alpha/\beta$ without changing the input, so strict expansion and all analytic hypotheses of N422 are preserved. The bounded angular distances just proved are exactly those giving the finite repelling slopes in N422. Its uniform multiset conclusion yields the announced $c_j$ and expansions. This argument is local at the input, so one may iterate over any fixed finite number of windows. It does not give a finite **global** set of all successor angles or prohibit infinitely many distinct angles along an infinite path.
