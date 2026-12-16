# NLF55-2. Transfer on a high survivor with an arbitrary analytic angular test

Use NLF55-1. Pick $0<r_1<r_*<r_2<1$ in the outer chart, as close to one as desired. Put $M_*=\{\xi\in M: |b(\xi)|<r_*\}$. The cut here only keeps the output away from the low continuum and the diagonal difficulties. It does not assert that all kept positions are physically large. Let $K(X,Y)$ be holomorphic for $0<|X|<1$, $0<|Y|\le r_2$, with a small buffer at $r_2$. There is a fixed $a\in(0,1)$ depending only on the correspondence and $r_1$, such that if
\[
      \sup_{a\le |X|<1,\ |Y|=r_1\ {\rm or}\ r_2}|K(X,Y)|\le B,      \tag{1}
\]
then the following hold.

Write the principal part of the $Y$ expansion as $P(X,1/Y)=\sum_{n\ge1}a_n(X)Y^{-n}$ and the remainder as $Q(X,Y)$. The high principal measurement
\[
 \mathcal T_*(K)=
   \sum_{n\ge1}\int_M a_n^*(\xi)b^{-n}\,d\ell
    -\int_{M\setminus M_*} P^*(\xi,1/b)\,d\ell
    +\int_{M_*} Q^*(\xi,b)\,d\ell                                  \tag{2}
\]
exists and has absolute value $\le C B$. The series consists of absolutely convergent integrals and the **sum of their absolute values** is bounded by $CB$. This does not assert integrability of the sum of the absolute pointwise terms. The same conclusion, with an extra factor $\|A\|_2$, holds for $A(X)K(X,Y)$ with any $A\in H^2$ and with the natural coefficientwise interpretation. For $A$ polynomial no degree enters.

If $K$ is controlled on the actual high pairs, more precisely if for every fixed $\epsilon>0$
\[
 \sup_{\substack{|X|\text{ near }1,\ i\text{ active}\\|Y_i(X)|<r_*}}
             |H(X)|^\epsilon |K(X,Y_i(X))|<\infty,                 \tag{3}
\]
where $H$ is the weight of NOP54-3 or a stronger common one, then
\[
 \mathcal T_*(A K)=
     \lim_{\epsilon\downarrow0}
     \int_{M_*} H^*(\xi)^\epsilon A^*(\xi)K^*(\xi,b)\,d\ell .        \tag{4}
\]
Here angular values on $M_*$ are taken by ordinary completion with the fixed lifts. For (4) suppose also the fixed $Y$ families of $K$ have angular values locally uniformly on the punctured $Y$ disk, as is the case for the examples below. It suffices that their products with $H^\epsilon$ be bounded on each such compact family on the input collar. The power of $H$ uses its analytic logarithm. Only the **input** needs this last regularizing power. Uniform boundedness of the angular weight at a nearby common low output is not required.

## 1. Proof of the estimate

Take $\delta>0$ so small that $e^\delta r_1<1$. Use NLF55-1 (3) and choose $a$ sufficiently small that $a C_\delta<1/2$. Cauchy on $|Y|=r_1$ gives $\sup_{a\le |X|<1}|a_n(X)|\le B r_1^n$. The Laurent expansion of $A a_n$ in $X$ has a nonnegative part of $H^2$ norm $\le \|A\|_2 B r_1^n$. Its coefficient of $X^{-j}$ is bounded by $\|A\|_2 B r_1^n a^j$, using the mean on $|X|=a$. NLF55-1 (2),(3) therefore give
\[
  \left|\int_M A^*(\xi)a_n^*(\xi)b^{-n}\,d\ell\right|
        \le C \|A\|_2 B(1+n)(e^\delta r_1)^n .
\]
One can first truncate the negative Laurent tail since it is absolutely summable on the input circle and $1_M b^{-n}\in L^1$ at each fixed $n$. The bound is summable in $n$. On $M\setminus M_*$ the principal part itself is bounded by $B\sum_{n\ge1}(r_1/r_*)^n$, and on $M_*$ the regular part by $B\sum_{m\ge0}(r_*/r_2)^m$, by Cauchy at the indicated two radii. This proves (2) with all the asserted bounds.

## 2. Identity with the regularized high integral

First take $A$ polynomial. For the entire principal part $P$, apply the **oriented**, unsymmetrized contour of NOP54-4 as in NLF55-1. Use the full $M$ and the joint angular part. With $H^\epsilon$ included this test is bounded on the active collar: use (3) and the uniform bound for $Q$ on the high portion, and the bound for $P$ on the remaining portion. Its angular law is the ordinary one. In detail, the active sum is bounded and holomorphic through ramification. Along the genuine ordinary approach its individual values converge at interior output by local uniform angular completion, and at a joint output by the absolutely summable principal expansion on $|Y|\ge r_*$. Uniform boundedness gives the integral on the full $M$ and the joint part. This reasoning for $P$ avoids any ambiguity at a positive measure set of marks with $|b|=r_*$.

Each finite principal polynomial satisfies the same oriented contour with $H^\epsilon$ by N444 and the uniform circle moments used in NLF55-1. On compact ties its series converges uniformly to $P$, since negative Laurent coefficients can be computed arbitrarily close to $Y=0$ on every compact input set. Its joint angular series is absolutely summable uniformly, as above. Thus the **full** ordinary weighted integral of $P$ is the sum of the weighted coefficient integrals. Insert the two complementary integrals of (2) to get (4) with $A H^\epsilon$ on the right before taking the limit. Their angular bounds were independent of $\epsilon$. In the principal estimate use $\|A H^\epsilon\|_2\le\|A\|_2$. Hence (4) follows from dominated convergence on each fixed coefficient and the uniform summable bound, since $\log H^*$ is finite a.e. The same argument for general $H^2$ input follows by polynomial approximation at each fixed $\epsilon$ (bounded high integral kernel after weighting) and continuity of the right side of (2) uniformly in the regularization.

## 3. Strict linear frequency range

For example set $K(X,Y)=X^{-j}e^{iT\psi(Y)}$ with $j\ge0$. Given $\gamma>0$ choose the two circles close enough to one that $\psi(Y)$ there stays within $\gamma$ of $L$. Then
\[
     |\mathcal T_*(A K)|
       \le C_\gamma \|A\|_2
             \exp\!\left( \max_{z\in L}\Re(iTz)
                                  +\gamma|T|+ C'_\gamma j\right). \tag{5}
\]
Here (3) follows from NOP54-3 (7) and the construction of $H$. The same estimate over the whole $M$ follows by restoring the bounded complementary term, since $\psi(Y)$ is within $\gamma$ of $L$ on that collar too. Thus for $|j|=o(|T|)$ in either orientation the upper exponential type in NOP54-8 holds. More sharply, for real $T$ and $\gamma<(\rho_A-\rho_L)/3$, the rate stays strictly below the smaller of the two real maximal radii for all $0\le j\le c_\gamma |T|$ with sufficiently small **fixed positive** $c_\gamma$, and for every subexponential family of analytic input weights. There is no positive-order restriction on a single positive Fourier mode. No use of N452 was made.

The excluded range is a linear negative input frequency beyond this configuration-dependent constant, in particular simultaneous large principal parts in the two slots. The constants in (5) do not warrant taking $c_\gamma$ arbitrarily large.
