# N422. Repelling dilations for a ramified positive angular correspondence

On the genuine finite expanding annulus in NNT42 write $X$ for an input and $Y_j(X)$ for all active outputs with multiplicity. Put
\[
       H_j=\frac{X+Y_j}{X-Y_j},\qquad U=\sum_j\Re H_j,\qquad
                t_X=-\log|X|.
\]
The functions are a proper finite multiset, holomorphic off ramification, with bounded symmetric expressions on compact subannuli. The $H_j$ have positive real part since $|Y_j|\le |X|^\lambda$ with $\lambda>1$. The sum $U$ is positive harmonic. Denote its outer boundary measure in the Poisson convention by $\nu$.

If $t_X\to0$ and $|Y_j-X|\le C t_X$ along a sequence, one can always take a subsequence approaching one of **finitely many** angles $\xi\in\mathbb T$ nontangentially. Those angles have $\nu(\{\xi\})$ bounded below by a positive constant depending on $C,\lambda$. At every fixed $\xi$, as $r\downarrow0$, $X=\xi e^{-r z}$, the multiset of functions $r H_j(X)$ converges on compact sets of $\Re z>0$ to
\[
                     \{2a_j/z:1\le j\le d\},\qquad
            a_j\ge0,\quad \sum_j a_j=\nu(\{\xi\}).                 \tag{1}
\]
The convergence is unordered and uniform, so it retains collisions. In particular the branches at bounded relative distance from the same angle have, with multiplicity,
\[
              Y_j(\xi e^{-r z})=\xi\exp(-\lambda_j r z+o(r)),
                \qquad \lambda_j=1+1/a_j\ge\lambda                \tag{2}
\]
for the indices with $a_j>0$. All zero-weight indices have $|X-Y_j|/r\to\infty$ locally uniformly. No holomorphic extension or unramified labeling at the circle is assumed.

## 1. Bounded normalized heights

In a fixed outer collar the harmonic $U$ is the disk Poisson integral of a finite positive measure plus a bounded harmonic correction with zero outer data. This follows by annular representation with fixed inner cut and compact inner data; finiteness of the outer measure also follows from the affine mean in log radius. On angular approach as above
\[
            rU(\xi e^{-rz})\longrightarrow
                     2\nu(\{\xi\})\Re(1/z)
\]
by dominated convergence on each compact. In particular $r\Re H_j$ is locally uniformly bounded. At a close input,
$\Re H_j=(|X|^2-|Y_j|^2)/|X-Y_j|^2\ge c/t_X$. Thus on a subsequence with $X\to\xi$, the Poisson formula forces the atom and the nontangential approach. Indeed the Poisson integrand multiplied by $t_X$ is bounded, tends to zero away from $\xi$, and even the contribution of $\xi$ tends to zero if the aperture diverges.

For control of the imaginary constants, the proper multiset of $\exp(-rH_j)$ is uniformly bounded and bounded away from zero on each such fixed compact. Its elementary symmetric functions are bounded holomorphic, with locally uniform derivative bounds by Cauchy. On a short enough segment in the scaled variable, each initial value is thus continued within the union of disks of arbitrarily small fixed radius about the initial values, by the monic equation (evaluate the initial polynomial at a new root). Each connected cluster of these disks has diameter at most $2d$ times that radius. Choose the radius so a single logarithm on each cluster costs bounded variation **in endpoint values**. Hence following the $rH_j$ along the segment changes each by at most a fixed constant. Along segments crossing ramification use continuous lifting on intervals, or perturb and pass by properness. A finite chain gives this same conclusion, with a changed bound, on the radial segment $1\le z\le2$. Consequently
\[
 \max_j|r H_j(\xi e^{-r})|
       \le \tfrac12\max_j|2rH_j(\xi e^{-2r})|+C .
\]
Dyadic iteration from a compact annulus proves boundedness at 1 and the segment argument gives it on compacta. The normalized multisets therefore form a normal family by their bounded holomorphic coefficients.

## 2. Positive superharmonic partial sums

For $1\le l\le d$ let $U_l$ be the sum of the $l$ **smallest** numbers $\Re H_j$. It is nonnegative superharmonic by taking a finite minimum of harmonic sums locally, and across branch points by continuity. Its Riesz decomposition in an outer annulus has a nonnegative harmonic part and Green potential $\int G_{\rm ann}(X,w)\,d\mu_l(w)$, where $\int_{\{|w|>r_0\}}(1-|w|)\,d\mu_l(w)<\infty$ for a slightly smaller outer collar. This last fact follows by evaluating at a fixed interior point, since the Green function there is bounded below by a fixed multiple of boundary distance. Contributions away from the outer collar are bounded near the rim by the same harmonic comparison (or cut to a smaller annulus).

At each fixed $\xi$ the Green part multiplied by $r$ tends to zero in local $L^1$ in $z$. For details on a compact $K\Subset\{\Re z>0\}$, use the disk Green upper bound
\[
 G_{\rm ann}(X,w)\le\tfrac12\log\left(1+
                    \frac{(1-|X|^2)(1-|w|^2)}{|X-w|^2}\right).
\]
Writing $v=1-|w|$, the integral over $K$ of $r$ times this bound is at most $C_K v$. If $v$ is much smaller or much larger than $r$, use the distance to the radial range of $X$, which is then at least a fixed multiple of $\max(r,v)$. For comparable depths change variables to $(X-\xi)/r$ on a bounded region and use local integrability of a logarithmic pole. For each fixed $w$ the integral tends to zero. This proves the claim by dominated convergence. The harmonic part converges after scaling to $2b_l\Re(1/z)$ with $b_l$ the corresponding outer atom.

By the normal family of §1, the real partial sums of any limit multiset are continuous and hence have these limits everywhere, not just almost everywhere. Subtracting consecutive ordered sums gives the real parts $2a_j\Re(1/z)$ with the same ordered nonnegative coefficients $a_j=b_j-b_{j-1}$, where $b_0=0$. On ordinary unramified elements of a limiting multiset, holomorphy then forces its entries to be $2a_j/z+i c_j$ for real constants $c_j$. For a multiple limit use its reduced analytic roots off isolated coincidences with multiplicities restored. Equivalently on any simple disk each entry with the specified real part is determined up to a constant, and the polynomial coefficients continue that same multiset.

## 3. Removing imaginary constants

Let $B(r)=\max_j|\Im(r H_j(\xi e^{-r}))|$. Along every convergent subsequence of normalized multisets the limiting maximum absolute imaginary parts at 1 and 2 are the same. Hence $B(r)=B(2r)/2+o(1)$. Since $B$ is bounded, the limsup is zero. This proves (1), and solving for $Y_j/X$ gives (2) including the expansion lower bound. This last step relies on all partial sums, not just a harmonic trace of the full multiset.
