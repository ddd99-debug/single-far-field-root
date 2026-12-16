# N213. The conditional transition and loss of the same high branch

Use the entire marked symmetric incidence of the single axial puncture alternative, and the fixed tests of NDT28. All motion below is on the same normalization as in NHJ27-clocks. Take any fixed $L>1$. There are arbitrarily large $n$ such that at both $j=n,m=Ln$ the NDT28-area and NDT28-phase conclusions hold, and
\[
        s_m-s_n=o(1),\qquad f_m/f_n\to1,\qquad
        \alpha_m/\alpha_n\to1,\qquad s_j=-\log\operatorname{cap}K_j.
\]
Here $s_n$ is the logarithm of the reciprocal capacity, $s_n=D_n+O(1)=o(f_n)$.

Run planar Brownian motion $X$ from a rotationally invariant smooth density on a sufficiently large fixed annulus. Take the first hits $\tau_j$ of $K_j$, of laws $\omega_j$. Mark **every** root $Y$ over $X_{\tau_n}$ with $|Y|>1$, each with its projection multiplicity. Give these marks the averaged counting law divided by $\alpha_n$ and continue them to $\tau_m$ along this same $X$. Denote their values at the two contacts by $Y_n,Y_m$. The mark selection leaves the future of $X$ unchanged. Let $\mathcal F$ include the past up to $\tau_n$ and the chosen mark. Write $\mathbb E_*$ for this probability law. Define the open strip $S=\{|\Im w|<2/k\}$, harmonic measure $\omega^S_z$ on its two horizontal banks, and positive Green function $G_S(z,0)$ with singular part $\log(1/|z|)$.

The following are statements for these **same** labels, including conditioning on an arbitrary past event of positive relative weight.

* The law of $Y_n/n$ converges to $\omega^S_0$. For every bounded continuous function $\phi$ on the plane the conditional expectation of $\phi(Y_m/m)$ given $\mathcal F$ differs from $\int\phi\,d\omega^S_{Y_n/m}$ by $o(1)$ in $L^1(\mathbb P_*)$. Evaluate the latter as zero outside a fixed closed horizontal substrip of $S$ whose interior contains the lines $\Im z=\pm 2/(kL)$.
* More precisely,
\[
 \mathbb E_*\left|
    (\log m+s_m)\,\mathbb P_*(|Y_m|\le1\mid\mathcal F)
                     -G_S(Y_n/m,0)
                        \right|=o(1).                                  \tag{1}
\]
For this formula set the Green function to zero also when $|Y_n/m|\le 1/(kL)$ and use the same substrip cutoff. In particular the probability of losing this very label is $(\log L+o(1))/\log m$. Probability of a new label is a separate question.

## 1. Joint selection and both logarithmic tails

Use the variable $v=\log n$, weighting levels by $dv/v$. The set of levels with $s_{Ln}-s_n>\epsilon$ has $o(\log V)$ measure on $v_0<v<V$ for any fixed $\epsilon>0$. Indeed the ordinary length up to $v$ is $o(v)$ by monotonicity and $s_{e^v}=o(v)$, integrating a fixed translate difference, then use integration by parts. The same holds for $\log f_{Ln}-\log f_n$, since $f_n$ is increasing, tends to infinity and is $O(\log n)$ by NFA28-gap. By (9) and the final tail estimate in NDT28-area, $j^2 Q(j)\log j/D_j>\epsilon$ costs $o(\log V)$ in this measure at either $j=n$ or $j=Ln$. Diagonal selection proves the assertions, using $f_j\sim\alpha_j\log j$ of NFA28-gap.

For $j=n,m$, with the law of **all** high labels at $j$ normalized by $\alpha_j$, we have uniform integrability along these levels of $\log |Y_j/j|$. For the positive tail, the annular cone estimate of NHJ27-clocks gives for fixed large $R$
\[
 \limsup f_j(R j)/\alpha_j\le C/R ,
\]
which is the positive-part tail integral above $\log R$. We justify the negative tail since just weak convergence to the banks would not suffice.

On the angle complement of the deleted tail $O((\log j)^{-6})$ in NDT28-area set
\[
     B(\theta)=j\left(\sum_{p,l}p^{-3} B_{p,l}(\theta)^2\right)^{1/2}
\]
where $p$ runs over that note's dyadic deficit levels. Its squared mean there is $o(D_j/\log j)=o(\alpha_j)$. For $0<t<t_0$ with $t j\ge 2$, if $t B(\theta)\le c_0$ for sufficiently small fixed $c_0$, there is no joint label of size $1<|y|\le t j$ there. Indeed repeat §3 of NDT28-area with test radius $\max(2,t j)$ and final length bound $B p^{3/2}/j$. The product of this radius with that length is at most $c_0 p^{3/2}$, so integration in the test variable costs at most
\[
 C c_0 \sum_{p\text{ dyadic}}p^{3/2}
                 e^{-p/2+C\sqrt{c_0}p^{3/4}}+o(1)
\]
relative to $e^j$ on the late radial pieces. All earlier estimates are uniform by the larger radius $j$. The full radial length on $[1/2,1]$ may be assumed $\le j$ outside measure $O(j^{-2})$ by the area bound. The plane on this smaller test range is exponentially negligible on choosing $t_0$ small. Thus a sign with maximum modulus at the original test stays nonzero on the entire comparison range on both marks. NFA28-gap controls any count in excess of one by $O(j^{-c})$. Consequently
\[
  \mu_j\{1<|y|\le t j\}\le t^2 o(\alpha_j)+O((\log j)^{-6}+j^{-c}).
\]
For $t j<2$ use the fixed-compact-band bound instead. Integrate in $dt/t$ from $1/j$ to $t_0$, using $\alpha_j\gg D_j/\log j$. This proves the claimed negative tail.

## 2. Conditional prices and preservation of the mark

The continuation and its completeness away from polar values follow exactly as in NHJ27-clocks. In particular, for each fixed pair of levels the countable fiber can be continued forward, almost surely uniquely, and no two distinct marks reach the same normalized point. For this direction only, a mark over a noncritical first hit is followed on a compact punctured range in $X$ up to the second hit. Its height is bounded on this random compact range by R2243, and the time changed planar motion cannot approach zero at a finite endpoint. An infinite clock while bounded is impossible. Critical values are countable, avoided also by the contact law since points are polar. Thus the image sublist at $\tau_m$ is charged at most once by the whole count.

For any fixed mark at $\tau_n$, $g_m(Y)$ is subharmonic along the continuation, using the continuous zero extension on $K_m$. There is no loss of this inequality at infinity under optional stopping. In detail $g_m(Y)\le C_m+\log^+|Y|$, and
\[
 \log^+|Y|\le H(X),\qquad
 H(X)=\sum_{y\ {\rm over}\ X}\log^+|y|
       \le {\cal P}_m[H|_{\partial K_m}](X)
\]
in the exterior, by the disk Poisson majorant. Here the boundary expression means radial limits. The subharmonic trace on radii $r\uparrow1$ converges to those values in $L^1$ by the truncated reciprocal formula at radius 1 of NMA26 and local properness at nonzero radial values. Taking the majorant first on the smaller circles gives the inequality. Along $X$ this majorant up to the second hit is the uniformly integrable martingale of the integrable terminal variable $H(X_{\tau_m})$. Apply localization and optional sampling, conditional on the past, first to any enumerated mark. The nonnegative conditional excesses can be summed. For the selected high marks,
\[
 0\le \mathbb E_*[g_m(Y_m)\mid\mathcal F]-g_m(Y_n),\qquad
 \mathbb E_*\big(\mathbb E_*[g_m(Y_m)\mid\mathcal F]-g_m(Y_n)\big)
                  \le o(1).                                           \tag{2}
\]
In fact before normalization the sum over **all** the initial marks is bounded by
\[
 \int F_m\,d\omega_m-\int F_m\,d\omega_n
           =(s_m-s_n)\alpha_m+O(n^{-c})=o(\alpha_n).
\]
Use NDT28-transfer (1) and estimate the reverse low sums by N209 and N187 as in that note. There is no requirement to continue past a zero coordinate.

On the high events at the corresponding levels $g_m(y)=s_m+\log |y|+O(\ell_m)$ uniformly. The terminal low terms have total normalized expectation at most $O(m^{-c}/\alpha_n)=o(1)$ by N209 and N187 applied to **all** marks. Thus (2) gives the $L^1$ identity
\[
 (\log m+s_m)\mathbb P_*(|Y_m|\le1\mid\mathcal F)
  =\log L-\log|Y_n/n|
     +\mathbb E_*[\mathbf1_{\{|Y_m|>1\}}\log|Y_m/m|\mid\mathcal F]
     +o_{L^1}(1).                                                    \tag{3}
\]
Both logarithms on the right are uniformly integrable by §1 and domination by the terminal counting law up to the factor $\alpha_m/\alpha_n$. Consequently loss has probability $O(1/\log m)$. The surviving marks have the same weak limiting terminal law as the whole high list by this loss bound and $\alpha_m/\alpha_n\to1$. Taking expectations in (3) already gives $\log L+o(1)$ for the mean of the left side.

## 3. Conditional harmonic exit and the loss kernel

For any fixed complex $c$ exterior to the closed strip take a smooth bounded $\psi$ equal to $1/(w-c)$ off a small disk about $c$ still disjoint from the strip. The time change formula, or Itô's formula on the normalization, gives
\[
 \mathbb E_*\big|
       \mathbb E_*[\psi(Y_m/m)\mid\mathcal F]-\psi(Y_n/m)
             \big|=o(1).
\]
Indeed the expected total absolute drift of all the relevant labels, **prior** to normalization, is bounded by
\[
       C_\psi m^{-2}\int_{y/m\text{ in that disk}}
                                    F_m(y)\,dA(y)=O(e^{-c' m}).
\]
Here use the occupation after $\tau_n$, bounded by the full occupation from the initial law in NHJ27-clocks, and the exact area change on the normalization. The entire tested region lies over the small disk by R2243. The bound is the true off-strip estimate of NHJ27-lines. Localization of the bounded test with integrable absolute drift permits the conditional identity. No assertion is made that the motion stays in the strip before its stop.

To see the full conditional conclusion, multiply by any real $\mathcal F$-measurable random weights of modulus at most one, even ones varying along the sequence. Pass to a subsequence of the resulting signed marginals of $Y_n/m$ and $Y_m/m$. They are tight, dominated in the limit by the rescaled initial bank law and the terminal bank law respectively. The terminal marginal has the same Cauchy transforms above and below the strip as the balayage of the initial one by $\omega_z^S$. Indeed $1/(w-c)$ is bounded holomorphic on this strip, so this follows from the displayed identity and the harmonic exit formula. The difference of the two real measures on the banks vanishes by N211 §2. For any bounded continuous $\phi$ the integrals of $\int\phi\,d\omega_z^S$ pass to the limit under the initial marginal with the indicated substrip cutoff, since the initial limit gives no mass to its boundary. Arbitrary weights, in particular signs of the real and imaginary conditional errors, prove the conditional $L^1$ assertion. Uniform integrability and negligible lost mass extend it to the truncated high logarithm in (3), by first cutting off both ends. On the two initial lines the identity
\[
        \int\log|w|\,d\omega_z^S(w)-\log|z|=G_S(z,0)
\]
follows by the strip Green formula, or the map $\tanh(\pi z/(4a_0))$ with $a_0=2/k$ and the Poisson formula for the logarithm of its quotient by $z$. For the latter, the quotient is nonvanishing and the absolute value of its log modulus is bounded by $C+\log(1+|\Re z|)$ on the strip. At vertical sides of length $2a_0$ at distances $R$ the exit probability from a fixed point is exponentially small by the harmonic barrier $\cosh(\pi\Re z/(4a_0))\cos(\pi\Im z/(4a_0))$ after normalization. These estimates also allow the logarithmic exit formula on a closed inner substrip away from zero. Substituting $z=Y_n/m$ in (3) now proves (1), discarding a set of vanishing probability by uniform integrability and the boundedness of the truncated Green function.

This law uses the pure wave in the estimates of NDT28, NFA28 and the off-strip estimate. It constrains motion of a randomly selected *actual* label. A surviving label need not have a companion over another vertex, and a loss need not leave the later high fiber empty.
