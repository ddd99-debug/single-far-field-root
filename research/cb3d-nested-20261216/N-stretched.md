# N452. A stretched exponential threshold for the true short logarithms and high survivors

Assume N450. There are $a>0$, $c>0$ depending on the actual configuration such that
\[
    \mathbb E_0 \exp(c(\sup f)^a)<\infty,\qquad
    \int_M\exp(c|b|^{-a/(1+a)})\,d\ell<\infty.                       \tag{1}
\]
In particular the first-order obstruction to interchanging moments of fixed degree on the expanding one-sheet alternative can be removed with a quantitative tail. We do not conclude that the full physical exponential or its entire sine is integrable without weights.

## 1. Earlier observation and final transmission

Write $p(n)=p_n(0)$. Choose a fixed $0<r<1/8$ so small that $4r/\log\lambda<\Delta/2$ with $\Delta$ from N446. On a hit of $n$ use N450 at scale $r n$. Except at cost $C e^{-c n^{1/4}}$ it supplies a stopping time $S$ up to $S_{rn}$ with root pressure $\ge rn/2$ and an actual low vertex $V$ of generation at most $(rn)^{1/4}$, with
\[
           B(V)\le4rn,\qquad B\ge c_1 rn
\]
at all positions from the root through $V$, including $V$. Choose one measurably at $S$. No later persistence of a high incidence is required. Take
\[
                     u=\sqrt{p(n/2)}+e^{-n^{1/4}} .
\]
This tends to zero by the ordinary terminal bound and exceeds $t(V)$ for large $n$. At $S$ extend the chosen prefix by the single word of N442 §1, until all $d$ final outputs are in $K_u$. Its length including that last list is at most $1+4rn/\log\lambda$ by (3) there. Its total generation including the original prefix is below $\Delta n$.

Up to the final root hit, loss of any input through the last one costs at most $C u$ conditionally at $S$ by (4) there. The height sum includes the earlier prefix by the same expansion. On the surviving event all these positions still belong to the active collar, so N446 part 1 at $S_n$ forces them to be low. At least $d-1\ge1$ members of the final list must then reach short value $\ge n/2$. The N446 exceptional probability is charged without conditioning. For the conditional cost of this last requirement, ordinary marginal completion gives $d\sup_{K_u}p_{n/2}\le C p(n/2)/u$ since the probability function is harmonic up to radius $1-e^{-c_2 n}$ and the compact radius $e^{-u}$ is at distance $\ge c_3 u$ from it. This Harnack comparison is valid for the varying compact set by polynomial pressure. Thus altogether
\[
          p(n)\ \le\ C p(rn/2)\sqrt{p(n/2)}+C e^{-c n^{1/4}}.        \tag{2}
\]
The adaptive choice at the earlier stop is important here; enumeration of even $e^{C n^{1/4}}$ words in the first term would lose this estimate.

## 2. Iteration and modulus

Choose $0<a<1/4$ with
\[
                 \Lambda=(r/2)^a+\tfrac12(1/2)^a>1.
\]
Take $C\ge1$ as in (2). Choose $H$ so large that $C e^{-(\Lambda-1)H}\le1/2$. Then choose $n_0$ sufficiently large that $p(r n_0/2)\le e^{-H}$ and $C e^{-c n^{1/4}}\le \tfrac12 e^{-H(n/n_0)^a}$ for all $n\ge n_0$. On the initial interval $[r n_0/2,n_0]$, $p(n)\le e^{-H(n/n_0)^a}$ by monotonicity. Equation (2) extends this bound successively to intervals $[2^j n_0,2^{j+1}n_0]$. This proves the first assertion of (1) with some smaller constant in the expectation.

For the second, on each ordinary active output launch from a fixed intermediate circle the maximum vertical physical displacement has tail $\le C e^{-c n^a}$ by the first line test of NLG49-4 §3 with the improved length cost N444 §2, using compact Harnack for the earlier root reach. A displacement of modulus $R$ either already has a vertical displacement $R^{1/(1+a)}$ or requires travel by order $R$ before leaving the strip of the latter width. The ordinary strip cost is $\le C e^{-c R^{a/(1+a)}}$. This bound on the actual stopped maximal modulus transfers to the ordinary mark law as in N444. It gives the second assertion of (1).

Neither $a$ nor the scale ratio $r$ is uniform. The size of $r$ in the extension test is limited by the absolute probability cost of the simultaneous transmission on a long tree. In particular $a/(1+a)$ obtained here is below $1/2$. There is no justification for summing the ordinary sine series absolutely merely from this result.
