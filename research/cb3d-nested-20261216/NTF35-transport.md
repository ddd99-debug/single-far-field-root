# NTF35-2. Arbitrarily large symmetric transport supported on true low labels

This is an application of NTF35-1 to the **same fixed physical analytic incidence** over all levels. We keep the symmetric marked union with the superpower height law of N119 and the tests of N207 and N209. We prove an angular transportation assertion with a capacity constraint on each individual actual edge. The mass can be any fixed constant $M>0$, independent of the later contact level. No prescribed growing rate for it is assumed.

## 1. Supply on fixed compact arcs

On the normalization with both coordinates in $\mathbb C^*$, the regular arcs
\[
          |x|=|y|,\qquad d\arg(y/x)\ne 0
\]
have infinite total measure $|d\arg(y/x)|/(2\pi)$. Here we omit components on which the ratio is constant.

To see this, first replace the compactum by the disk $|x|\le 1/R$, using $U=\log(R|x|)$, $V=\log(R|y|)$ on the exterior. No physical estimates for the short-test contacts are transferred to this new disk. The identity of N207 at $t=0$ uses only local power charts and compactness, and gives
\[
 \frac{1}{2\pi}\int_{|x|=|y|}\!\log^+(R|x|)\,|d\arg(y/x)|
    =\frac{1}{2\pi}\int_0^{2\pi}
         \sum_{y\ {\rm over}\ e^{i\theta}/R}\log^+(R|y|)\,d\theta .   \tag{1}
\]
No constant-ratio component can occur: it would continue on that explicit ratio graph with the finite radial lift, forcing both coordinates to diverge simultaneously. At equality the physical escape bound gives a fixed upper bound for $|x|=|y|$, so the weight on the left is at most $\log R+C$. On the right the function of $X=1/x$ obtained by taking $\max_y\log^+ |y|$, or zero if no such $y$ exists, is subharmonic and zero near $X=0$. Indeed each positive local maximum is attained on a finite cluster, with the submean inequality by the power parametrization; omitted points near $y=0$ do not affect the maximum. Thus the boundary integral on the right for $R>1$ dominates $\frac13\log^+ M_*(R/2)$ by the Poisson bound, where $M_*$ is the physical maximum height of N119 in the swapped orientation. Its logarithm divided by $\log R$ tends to infinity. This proves the claim, since critical points are isolated and carry no angular mass.

It follows that for each fixed $M$ we can choose a finite collection of compact regular subarcs carrying mass strictly greater than $2M$, avoiding critical points, singular points and the ends of the normalization. Symmetrize under swap by averaging the selected density with its swapped density if necessary. All these arcs persist on $U=V$ for the actual $g_n$ of the short test as $n\to\infty$. Indeed $g_n(x)+\log d_n\to\log |x|$ in every fixed number of derivatives on compact subannuli by the exterior expansion near the pole of $\Phi_n$ and Cauchy estimates. The regular-level implicit function theorem on the finitely many subarcs and convergence of the angular differential give the assertion. One can use disjoint subarcs before averaging, by first losing an arbitrarily small amount of mass at their endpoints. Thus, for all large $n$ and all sufficiently small ordinary $\delta>0$ as in NTF35-1, there is a symmetric submeasure $\sigma_n\le L$ of exact mass $2M$ on fixed compact patches with
\[
      |z|+|w|\le C_M\ell_n,\qquad
          U=V=D_n+O_M(1).
\]
The two genuine signed meridians alone give $2M=4$ whenever both are compact circuits enclosing zero in the continued common incidence. The infinite supply assertion uses the complete marked incidence with N119, without identifying additional arcs with physical meridians.

## 2. Joint angular law and capacity on individual labels

Sweep $\sigma_n$ to the two faces by the same motion on the normalization as in NTF35-1. Call the result $\eta$. It is dominated by $J$ and symmetric under interchange, so it has mass $M$ on each face. In particular on the first face it is given by nonnegative fractions at most one of the actual projected labels with measure $d\arg z/(2\pi)$ each, counting their projection multiplicities. There is no summation over unobserved returns of a single edge.

On the first face keep $Z=z/r$ and move $w/r$ by planar Brownian motion to its own unit circle value $W$. On the other face do the opposite. These are auxiliary angular completions only. Average with the interchanged orientation, or equivalently use both faces already obtained from the symmetric source. Give this completed law total mass one by dividing by $2M$. On either face call a pair low if the other coordinate has physical modulus $<1/4$.

The mass of the omitted, non-low pairs in this probability law satisfies
\[
       \Pr\{\text{not low}\}
                     =O_M(D_n/\log n)+O_M(n^{-c})=o_M(\alpha_n).        \tag{2}
\]
Indeed the mean of $u+v$ before completion is exactly its source mean $2D_n+O_M(1)$ by (1) of NTF35-1. On a face the other physical coordinate of modulus $\ge n^{1/2}$ costs $\ge\frac12\log n$ by the Green lower bound for the disk of radius $\ell_n$. The intermediate labels with modulus between $1/4$ and $n^{1/2}$ cost $O(n^{-c})$ in full first-face count and likewise on the second face, by NFA28-gap and the approaching-circle convergence in NFA28-energy. Use domination by $J$ and $\alpha_n\sim f_n/\log n$, $f_n/D_n\to\infty$ for the final estimate.

The original completed law has both marginals with densities $1+O_M(\ell_n)$ relative to Haar. In fact the marginal is the average of the disk Poisson laws from $z/r$ or $w/r$ on the source by optional stopping of bounded harmonic functions, regardless of the other endpoint. Consequently its low submeasure has marginals bounded above by $1+O_M(\ell_n)$, each differing in total variation from Haar by $O_M(\ell_n+D_n/\log n)$. The low angular completions have mean squared displacement at most $C_M n^{-c}$ before normalization or after it, with constants depending on $M$. This follows from the variance $1-|w/r|^2\le 2v$ on the first face and its swapped analogue, along with $\eta\le J$ and N209. Thus in the low transportation one may replace a completed angle by the actual direction $w/|w|$ with power-small mean square cost, by the triangle inequality. This last assertion concerns angular displacement, not total variation between the uncompleted and completed laws.

There is stronger uniformity in every **positive mixed** direction. For all positive integers $p,q$ simultaneously, the image of the low probability submeasure under $Z^p W^q$ has a density
\[
                     1+O_M(\ell_n^2+D_n/\log n)                       \tag{3}
\]
uniformly on the circle. This estimate does not deteriorate for large integers. Indeed before restriction the image law is the average of the disk Poisson laws from $(z/r)^p(w/r)^q$ on the source, by testing all nonnegative integer powers of this holomorphic product and their conjugates. That source point has modulus at most $(C_M\ell_n)^{p+q}$. On an omitted face the modulus of the product is at most $C\ell_n$ because the other physical coordinate has modulus at least $1/4$. Conditional angular completion there therefore contributes a density $O(1)$ times the omitted probability, proving (3).

Likewise one can complete the marked $R$ of NTF35-1 by continuously lifting the auxiliary angular Brownian path of the other endpoint. This path avoids zero almost surely. Its bounded harmonic moments are obtained by optional stopping of powers of the continuously lifted square root, so the completed marked law before restriction is the average Poisson law of $R$ at the source. Its source modulus is $O_M(\ell_n)$, and the omitted modulus is $O(\sqrt{\ell_n})$. Thus (3) holds for this mark with $\ell_n$ in place of $\ell_n^2$. The completed marked square still equals $ZW$. The construction keeps the two radial orientations separate.

In summary one may assign fractions at most one of each true contact incidence on each face so that, after symmetrization and a power-small mean square low displacement, their low marginals have total mass $M(1-o_M(1))$ and are asymptotically $M$ times Haar. In (3) the assertion is even uniform in density after this same normalization. This is a capacity bound at the level of individual marks; it does not merely assert that the average low count diverges.

## 3. Limitation

The compact patches above depend on $M$. The argument gives no guarantee that one can take $M\gg1/\alpha_n$ if $\alpha_n\to0$. Also the angular law does not imply joint independence. Positive mixed powers can have exactly uniform law even with deterministic rotations $W=\lambda Z$ of a uniform angle. The two physical labels need not be high on the same projected contour, and one cannot replace a near contact by an exactly coincident high fiber without a physical continuation estimate. The terminal completions neither glue two fields nor impose another illumination.
