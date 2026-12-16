# NCY43-04. Inverse control on all but a polylogarithmic list of large-coordinate gates

This observation is for the **tilted finite paths** of N293–N295 on a genuine NNT42 expanding collar, where ordinary stops need not vanish. It needs no lower bound on a true discriminant. Put $S>2$, and fix a positive integer $d$, constants $K,A>0$ and $0<\delta<1/2$. The exponents in this note can be chosen after these constants.

## Local estimate

On $|z|<4$ let $Q$ be the multivalued solutions of a monic polynomial of degree at most $d$ in $Q$, with holomorphic coefficients bounded by $S^K$. Count projection multiplicities. There is an exceptional list of $O((\log S)^2)$ complex numbers such that the following holds for a real level $L$ with the distance of $L$ to the real part of every member greater than $20R$, $R=S^{1-\delta}$. Let $Q_*$ have real part $L$. On $|Q-Q_*|<R$ there are at most $C\log S$ holomorphic functions $z_\ell(Q)$ with
\[
      |z_\ell|\le C,\qquad |z_\ell^{(j)}|\le C_j R^{-j}
                      \quad(j\ge1).
\]
Every actual pair with $|z|\le1$, $|Q-Q_*|<R$ satisfies
\[
                   |z-z_\ell(Q)|\le S^{-A}                          \tag{1}
\]
for some index. Consequently on any continuous lift in these ranges with $|Q-Q_*|\le r\le R/2$, the diameter of the $z$ trajectory is at most
\[
                C\log S\, (S^{-A}+r/R).                             \tag{2}
\]
For a motion starting with $|z|\le1/2$ this bound prevents it from leaving $|z|<1$ before leaving the small $Q$ disk if the right side is less than $1/2$. The estimate is not a claim that each actual inverse is unramified or uniformly approximated by the *same* index along the motion.

To prove this take a Taylor polynomial in $z$ for every coefficient, giving $P(z,Q)$, still monic of degree $d'$ in $Q$, with $z$ degree $N=O(\log S)$. Choose the Taylor order so high that the errors on $|z|\le1$ are bounded by $S^{-B}$ for a sufficiently large constant $B$. As all true roots have $|Q|\le C S^K$ there, the residual $|P|$ at each true pair is at most $S^{-B/2}$ for $B$ sufficiently large. For inverting the polynomial in $z$, exclude the zeros of its leading coefficient, of the leading coefficient and discriminant of its square-free part over $\mathbb C(Q)$, and of $P(0,Q)P(2,Q)$. The list has the asserted size by polynomial factorization and the resultant determinant, since $\deg_Q P\le d$ and $\deg_z P=N$. Indeed take the product of the distinct irreducible factors having positive $z$ degree as square-free part. Factors in $Q$ alone have their zeros already excluded. For $N=0$ just exclude zeros of $P(Q)$, and (1) is vacuous by monicity and the residual estimate.

The inverse polynomial branches on $|Q-Q_*|<10 R$ are single valued on this disk, finite and omit $0,2$. Their spherical derivatives on $|Q-Q_*|<5R$ are bounded by $C/R$. This follows by normality for holomorphic functions omitting two fixed finite values, after rescaling. Branches taking any value $|z|\le2$ anywhere in $|Q-Q_*|<2R$ in fact form a uniformly bounded family on that latter disk and on a slightly larger disk. For otherwise on the rescaled larger disk a subsequence would converge spherically to a meromorphic limit with an interior pole but finite at another interior point. This is impossible by the zero-free reciprocals and Hurwitz. Thus those branches give the asserted derivative estimates by Cauchy.

**Large-branch refinement.** An upper bound linear in the branch size does not follow just from spherical derivatives. What is used below is a bound on the logarithmic variation of the product of distances to large branches. It follows without a derivative estimate for a large individual branch. Namely let $b(Q)$ be the $z$-leading coefficient and let the large branches be those with $|z_\ell|>2$ on $|Q-Q_*|<2R$. Put
\[
            J(Q)=b(Q)\prod_{\rm large}(-z_\ell(Q)).
\]
On the disk $|Q-Q_*|<2R$ the upper bound
\[
                  |J(Q)|\le \sum_{j=0}^N |[z^j]P(z,Q)|
\]
follows by the circle mean of $\log|P(z,Q)|$ on $|z|=1$, as the product there uses $\max(1,|z_\ell|)$ for all roots. The lower bound $|J(Q)|\ge |P(0,Q)|/C^N$ follows since every bounded root has modulus at most $C$. Over a disk relevant to a true pair one has $|Q|\le C S^K+O(R)$, so the upper bound is polynomial in $S$. The lower bound is inverse polynomial by $N=O(\log S)$ and monicity of $P(0,Q)$ with all its zeros excluded. Hence $|(\log J)'|\le C(\log S)/R$ on $|Q-Q_*|<3R/2$ by the harmonic gradient estimate. For each fixed $|z_0|\le1$ the extra factors $1-z_0/z_\ell$ for large roots have logarithmic derivatives $O(1/R)$ individually by Cauchy on their bounded reciprocals. This proves the required variation bound. In particular no linear-size derivative estimate on an individual large branch is required.

Now if the true point $(z_0,Q_0)$ were at distance $> S^{-A}$ in $z$ from every bounded branch over $Q_0$, on the disk $|Q-Q_0|\le R S^{-A-2}$ all those distance factors change by a relative $O(S^{-2})$. The large product changes by a bounded factor as just proved. Consequently throughout this disk
\[
                         |P(z_0,Q)|\le 2 S^{-B/2}.
\]
This contradicts the leading $Q$ coefficient one by Cauchy when $B$ is chosen large compared to $d(A+2)$. The constants depending on $B$ in the big-O estimates are fixed before $S\to\infty$. This proves (1). The finitely many disks of radius $C(S^{-A}+r/R)$ about the corresponding $z_\ell(Q_*)$ contain the entire trajectory. Each connected cluster has diameter bounded by (2).

## Use on an actual single active edge

Take $x$ the input in disk coordinates, $a=\psi(x)$ and $Q$ the *physical* active output. At a point $x_0$ use $x=x_0+c t_0 z$, $t_0=-\log|x_0|$, $c$ small fixed. For $S^{-K_0}\le t_0\ll1$ every output is bounded by $C S^{K_0P}$ on the enlarged disk by NNT42. The reduced finite characteristic polynomial in the physical $Q$ therefore satisfies the hypotheses above with some $K$. The intervals to be avoided in real part have total length $O(S^{1-\delta}(\log S)^2)=o(S)$. On a buffered good angular tube as in NCY43-02 the bound (2) for a motion beginning at $|z|\le1/2$ implies
\[
      \operatorname{diam} a \le C t_0^{1-o(1)}\log S\,(S^{-A}+r/R)
\]
when the path stays within the $Q$ disk, using $|\psi'|\le t_0^{-o(1)}$ on the buffered disk. If an endpoint has $|Q|\asymp S$, then $t_0\le C S^{-1/P}$ by NNT42. Thus the factor multiplying $r/S$ is a **negative power** of $S$ upon choosing $\delta<1/(2P)$. The estimate is deterministic for the path in its chart, retaining true ramification. It gives small diameter, not bounded variation of an arbitrary Brownian path.