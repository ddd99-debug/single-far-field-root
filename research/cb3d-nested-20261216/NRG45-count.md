# NRG45-5. A uniform local count at isolated compact contacts

A quantitative local consequence of NRG45-1 is useful when no uniform sector or covering is available. Keep its natural profiles and the setting of NUC44-2, for instance $L\Subset K^\circ$. Let $a$ approach $a_*\in L$ along any finite-length arc with remaining length $r$ and bounded anchor $F$. Along any sequence of points with
\[
                             r^3=o(|a-a_*|^2),                       \tag{1}
\]
the number of distinct actual reduced inverse roots in any fixed ordinary compact test is eventually at most **128**, even counting projection multiplicities. This is a coarse upper bound, not a proposed sharp degree. Neither a corresponding number of labels surviving along the arc nor a proper global projection is assumed. One can use the same proof on radial-plus-transverse Stolz accesses at regular angles as in NUC44-5 whenever the anchor is uniformly bounded along the indicated paths.

## Proof

Suppose a sequence $a_\ell=a_*+\delta_\ell$ violates the bound. The integrals $N=\int F\,da$ and $T=\int (a-a_*)F\,da$ along the remaining path from the terminal point are $O(r)$ and $O(r^2)$. On any fixed compact test system the expansion (1) of NRG45-1 holds with $O(r^3)$ remainder by its integrated mixed-equation proof. By (1) the first-order remainder is $o(|\delta_\ell|)$ and the second-order remainder is $o(|\delta_\ell|^2)$. These coefficients and the profiles are fixed along the arc, with the limiting tests of NUC44-2. For the radial-plus-transverse version use the terminal radial arc and append the shrinking transverse segment, so the limiting profiles remain fixed.

Apply NUC44-2 to just two of the chosen roots. Its clearance conclusion gives $|N(a_\ell)|=O(|\delta_\ell|)$ and a low disk of radius $c|\delta_\ell|$ with bounded $F$. On a smaller disk define the primitives using the values at $a_\ell$. Appending these short segments to the paths preserves the expansion with the error just given. Extract local compact limits in $w=(a-a_*)/\delta_\ell$ near 1 for the bounded trace and $N/\delta_\ell$. By NUC44-2 the limiting trace $-G$ is nonconstant. Monic extraction on the compact test neighborhoods of the limiting positions gives at least 129 distinct germs at a nearby generic point: at a collision the monic limiting degree is preserved, and a repeated component is impossible by scalar inversion of a nonconstant limiting profile or by the distinction of the two physical marks as in NUC44-4 §1. Coefficients on different test disks are compared at a common regular base by shrinking the base neighborhood first. An exceptional initial value can alternatively be approximated by ordinary preimages with their actual multiplicities, using perturbations small enough to preserve all errors and compact bounds.

If $T(a_\ell)/\delta_\ell^2$ is bounded along a subsequence, exactly the calculation of NRG45-1 gives the dimension bound there for the joint pairs
\[
                   (S_i,T_i)=((t_i-a_*)^2,(t_i-a_*)^{-2}).
\]
Here the symbols $T_i$ are reciprocal test functions and not the primitive $T$. Otherwise write $\theta_\ell=T(a_\ell)/\delta_\ell^2+\widehat\theta_\ell$ on the low disk in the scaled variable. The second term is locally bounded with derivative $wF(\delta_\ell w)$ in the shifted notation of NRG45-1, whereas the constant term has modulus tending to infinity. Formula (3) of that note remains valid, since $|T|=O(r^2)=o(|\delta_\ell|)$. In the moment combination of §3 there, use the same exact first-order cancellations. For the diverging **two-entry** constant pass to a subsequence with
\[
 \frac{T(a_\ell)/\delta_\ell^2}{|T(a_\ell)/\delta_\ell^2|}\to e,\qquad |e|=1 .
\]
Divide by $\delta_\ell^2 |T(a_\ell)/\delta_\ell^2|$. The $p_i^2$ combination vanishes in the limit by the polynomial moments, and the surviving equation is
\[
                       \det(G',e)\sum_i\alpha_i q_i=0 .
\]
No rate of convergence of the first-order coefficients is needed. Nonaffinity of $G$ shows $\sum_i\alpha_i q_i=0$ identically. This gives an even smaller dimension bound.

For either case the affine span of the pairs $(S_i,T_i)$ has dimension at most seven. Indeed the six moments include the constant moment and on the common kernel the pair sums have dimension at most two by (6) of NRG45-1 and its proof. Thus the map on coefficients with zero constant moment has rank at most $5+2$. Inside this affine span the condition $S T=1$ is the common zero locus of finitely many polynomials of degree at most two, by expanding in a basis of the finite-dimensional span of the products and the constant. In affine dimension $m\le7$ it has at most $2^m$ irreducible components. For clarity, starting from affine space assign to an irreducible piece of dimension $s$ and degree $D$ the weight $2^s D$. On imposing a quadratic polynomial, each piece already contained in its zero set keeps its weight, and otherwise the proper intersections have dimension at most $s-1$ with sum of degrees at most $2D$ by the projective hypersurface Bézout inequality, discarding any components at infinity. Thus total weight never increases. This proves the count and also accommodates components of mixed dimensions.

Each component contributes at most one projective class of $S$: by NRG45-1 §4 the projective images of the whole solution set are finite, and on each irreducible component the projection to the projective class is regular since $S\ne0$. Two of the actual limiting germs in one such class would satisfy the forbidden affine dilation of NRG45-1 §5. Therefore at most 128 germs occur, the required contradiction.

The argument above is about compact tests only. It cannot count labels tending to the excluded continuum or the exterior pole by first applying the bound to a test compact that itself varies with the sequence.
