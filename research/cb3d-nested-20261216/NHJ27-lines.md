# NHJ27. Exact limiting distribution on the two physical growing lines

There is a choice of the blocks and deterministic levels of NHJ27-mass such that, setting $a_0=2/k$,
\[
      \nu_n=(y\mapsto y/n)_\#\left(\frac{\mu_n|_{|y|>1}}{\alpha_n}\right)
                  \ \Longrightarrow\ \nu ,
\]
where the two horizontal lines $\Im z=\pm a_0$ carry the respective measures
\[
     d\nu_\pm(x)=\frac{dx}{4a_0\cosh(\pi x/(2a_0))},\qquad
             \int e^{i\xi x}\,d\nu_\pm(x)=\frac1{2\cosh(a_0\xi)}.     \tag{1}
\]
Both masses are $1/2$. On every fixed open segment of either line one can therefore prescribe the location of the extra high coordinate in NHJ27-synced to within an arbitrarily small fixed tolerance. Its event still has probability at least a positive constant times $f_n/\log n$, overwhelming the fixed-diagram exceptional costs. The limiting law is normalized by the **actual expected count** $\alpha_n$. It need not have been an integer.

## Choice of levels

Take $M$ arbitrarily large but fixed in the proof of NHJ27-mass. On average over each block, the expected number of labels $1<|y|\le MN$ not retained there is $o_M(q_N)$, including the smaller range excluded by NMA26-price. For each successively larger $M$ choose the block sufficiently late and a deterministic level in it with the discarded expected count divided by $q_N$ tending to zero. Require also (5) of that proof and the exponent approximations there with relative errors tending to zero. This is legitimate by the same averaged discarded counts, taking $M$ to infinity sufficiently slowly. The upper tail is negligible by (3) of NHJ27-clocks, since $q_N\asymp\alpha_n$. In particular the probability measures $\nu_n$ are tight, and every weak limit is supported on $|\Im z|=a_0$. The errors in N201 need only be used for each fixed lower height fraction on these levels; the radial bound on $\lambda_*$ at contact is uniform since (6) of NHJ27-mass holds for the whole region $|t|\ge1/2$.

## Green trace and its support

Use $u_n(z)=F_n(nz)/\alpha_n$ on the punctured plane. From the truncated nonnegative subharmonic traces at $1/y=0$ of NMA26-reciprocal the Poisson inequality gives
\[
      u_n(z)\le 3 f_n(nr/2)/\alpha_n\qquad (|z|\ge r>0).
\]
The right side is bounded for each fixed $r$ by the price upper bound and the logarithmic slope bound of NHJ27-clocks. For fixed large $r$ its upper limit is $O(1/r)$ by the proof of (3) there: the belt has angular fraction $O(1/r)$ and the exterior off the belt has exponentially small cost. By weak local compactness we may pass to a locally bounded nonnegative distributional limit $u$ off 0 along any weakly convergent subsequence of the measures, further subselecting if necessary. In particular $\sup_{|z|\ge r} u=O(1/r)$ for large $r$ in essential supremum. The Laplacian there and throughout the punctured plane is $2\pi\nu$ by the reciprocal identity (1) of NMA26-reciprocal.

In fact $u=0$ off the closed strip $|\Im z|\le a_0$. Here one needs the sharp coefficient in the plane. On a compact set with $|\Im z|\ge 2/k+\epsilon$ use the growing sign at $y=nz$ and divide the product of the two actual radial determinations of the unweighted total field by the square of that incident plane. Along the exterior radial arcs $b=\Phi_n(v e^{i\theta})$ from $v=C_*\ell_n$ up to the endpoint, the scattered terms at $nz$ are bounded by
\[
                 e^{n+O(\sqrt n+\log n)}(1+\sqrt{A_n(\theta)})
\]
by the same propagation as NHJ27-mass (6), before the crude angular cutoff. The comparison constants are uniform on this compact set. The plane has size at least $\exp(n(1+k\epsilon/2)-O(1))$. At the initial circle the quotient is uniformly exponentially close to 1 by the fixed-annulus bound, hence has winding zero, and at all later radii its log positive part is at most $C e^{-cn}(1+\sqrt{A_n})$. The radial product is single-valued. All joint comparison roots lie beyond the initial circle by the uniform R2243 escape bound, while local projection multiplicities cost at least that many zeros of the product. Annular Jensen and the angular area bound give $F_n(nz)\le C e^{-cn}$ as in NMA26-reciprocal §3. This vanishes after division by $\alpha_n$ by (2) of NHJ27-clocks.

For each fixed $r>0$ the circular mean of $u_n$ is
\[
 \frac{f_n(nr)}{\alpha_n}=\int\log^+(|z|/r)\,d\nu_n(z)
\]
for large $n$. The tails of this integral converge uniformly as the outer cutoff tends to infinity along the sequence. Indeed truncating the logarithm at $\log(R/r)$ costs exactly $f_n(nR)/\alpha_n$ with upper limit $O(1/R)$. Therefore the circular mean of $u$ at almost every $r<a_0$ is $\log(1/r)+\int\log|z|\,d\nu(z)$. Identification with the weak limit follows by integration against smooth radial tests, since the means are bounded on compact punctured ranges. Since $u$ is nonnegative harmonic on the punctured disk of radius $a_0$, this proves, on the whole plane,
\[
                            \Delta u/(2\pi)=\nu-\delta_0 .          \tag{2}
\]
For example the absolute values of its Fourier coefficients on each circle are bounded by the mean, excluding every negative radial power in the punctured harmonic expansion. The only singular summand is $\log(1/r)$.

## Resolving both banks

Test (2) by $e^{i\xi z}$ with a smooth cutoff in $\Re z$ equal to one for $|\Re z|\le R$ and zero for $|\Re z|>2R$, and a transverse cutoff identically one on a neighborhood of the closed strip. Derivatives of the latter give zero. The remaining Laplacian comes only from the first and second derivatives of the longitudinal cutoff with factors $O_\xi(1/R)$ since the plane exponential is harmonic and bounded on the strip. The supporting portion there has area $O(R)$ and $u=O(1/R)$ on it. Thus for every real $\xi$,
\[
                         \int e^{i\xi z}\,d\nu(z)=1 .
\]
Using this at $\xi$ and the conjugate of the equation at $-\xi$ gives
\[
    e^{-a_0\xi}\widehat\nu_+(\xi)+ e^{a_0\xi}\widehat\nu_-(\xi)=1,
    \qquad
    e^{a_0\xi}\widehat\nu_+(\xi)+ e^{-a_0\xi}\widehat\nu_-(\xi)=1
\]
with the positive exponential convention. Solve at $\xi\ne0$ and extend continuously. The density in (1) follows by integrating $e^{itz}/\cosh z$ on a rectangle of height $\pi i$, whose sole residue is at $\pi i/2$; the vertical sides vanish in the limit. This identifies every weak limit.

The terminal counts on compact windows of the two lines thus have positive limiting fractions, and by NHJ27-mass all but negligible count is represented by paths satisfying (5) there, with at most one retained marker. For a fixed starting chart of a finite diagram, angular measure and discarded paths transfer as in NHJ27-synced. Shrinking the prescribed open window inward by a fixed tolerance before using the $o(n)$ displacement proves the stated joint version. This law gives no second high label over a specified neighboring vertex.
