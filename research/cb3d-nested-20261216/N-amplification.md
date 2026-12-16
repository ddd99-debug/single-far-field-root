# N201. Finite amplification removes the upper ratio in the pair test

Assume the actual single axial puncture hypotheses and the conclusion of N199. Write $\lambda_*$ for N196. For every fixed $C>0$ there is $m_0$ such that at every projected point $0<|b|<1/4$ there is at most one marked height, counted with multiplicity, with
\[
                         |a|\ge\max(m_0,\lambda_*(b)/C).             \tag{1}
\]
No upper bound is put on the height. The possible low neighbors are not included.

Suppose instead that $m=\min |a_j|\to\infty$, $\lambda_*(b)\le C m$ and $M=\max|a_j|$ is unrestricted. Enlarge $C$ to at least 1. The case $M/m$ bounded on a subsequence is N199. We give a uniform one-step assertion when $M/m>D$, with $D>10$ sufficiently large depending on $C$ and the fixed envelope. A pair then exists at a possibly different point with
\[
 m'=2m,\quad 3M/4\le M'\le5M/4,\quad \lambda_*(b')\le C m'.         \tag{2}
\]
As before one can start on a normalized germ above a collision. If necessary take regular approximations first with $C$ increased by a fixed factor.

Run the common motion until the smaller height reaches $\sqrt m$ or $2m$, the larger moves from its initial value by $M/4$, or $\max(\log\lambda_*,\log(Cm))$ increases by $\log(3/2)$. These stops occur on bands separated for $D>10$. By R2243 the projected motion remains in a disk of radius tending uniformly to zero while the smaller is above $\sqrt m$, and for each step avoids the puncture almost surely. The projection argument of N191 applies to these finite bands, without any estimate uniform in their upper radius needed for existence of the lift. The clipped log price is locally Lipschitz on the projection of the open band with the same constant as in N196: near and above the clipping threshold a root in $(\sqrt m,2m)$ has modulus less than $L\lambda_*$. Its Green oscillation estimate makes the probability of the price stop $o(1)$ uniformly. The smaller height reaches its lower circle before the other stops with probability at most $\log2/\log(2\sqrt m)$.

On the stopped band the actual smaller root supplies $G_\sigma=-P_\sigma$ on its mark. Integrate $H_\sigma$ on the two-turn cone to the larger root. From N196 and the two actual values at that root we get
\[
  |\Im a_{\rm large}|
       \le C_1 m+C_2 \log(e m) M^{3/4}+C_3\log(e M).
\]
The second and third terms are $o(M)$ uniformly for $M>D m$ as $m\to\infty$. Thus the larger motion stays in $|\Im a_{\rm large}|\le 2 C_1 M/D$ after increasing $m_0$ depending on $D$. Moving a distance $M/4$ before leaving this strip has probability less than $1/4$ if $D$ is sufficiently large, by the strip estimate of N191. With positive probability the smaller therefore reaches $2m$ first. This proves (2).

The step is an existence assertion from every point with the indicated bounds. The ratio decreases by a factor at most $5/8$ at each step. For each original pair, after finitely many steps the ratio is at most $D$. No lower bound on the probability of the concatenation is needed. The final sequence still has smaller modulus tending to infinity, with the same admissible constant $C$, contradicting N199.

## High contacts

At a first $b$ hit in the setting of NSH26-exponent, except for probability $O(N^{-1})$, on the successful paths one has $\lambda_*(b)\le C' N$. To see this, repeat the early estimate in §1 there with final level $n$ and radii $T=2^j T_0$, $j\ge0$, $T_0>4R$ fixed. The clock cutoff $N$ is common. With polynomial slack $N(1+j)^2$ in the area-norm bound after isometry, the sum of error probabilities is $O(N^{-2})$. At each radius use the same terminal contact and level and the genuine scattered derivative. The Cauchy estimate on the inner half of the strip gives
\[
      \log^+|H_\sigma(t,b)|\le n+C\sqrt{|t|}+C\log(eN|t|),
                          \qquad |t|\ge R
\]
by the first applicable dyadic radius, for both determinations. Taking $T'=C'N$ large in (1) of N196 absorbs this bound first up to $LT'$ and then beyond, since the derivative of $\log(eT')r^{3/4}$ dominates that of $C\sqrt r+C\log r$ for $r>LT'$. This proves the claim including the common clock loss.

Consequently, on the success sets of NSH26-visible with this exception removed, for each fixed $c>0$ the first marked root is the **only** one above $cN$ whenever its modulus is at least $cN$. This includes all unselected labels. The NSH26-all-heights and NSH26-exponent tests moreover rule out the second-large option of NSH26-neighbor for a distinct preselected neighboring germ at common first contact, up to their indicated $o(1/\log N)$ errors. Indeed in that option its modulus is $\ge c_kN$ by its signed imaginary exponent. Continuation cannot identify distinct regular germs away from polar exceptional values. Thus the remaining cases in that experiment are the low end and the close approach. We have not shown that an arbitrary physical nesting produces the double high event.