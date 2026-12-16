# NVC46-9. No exponential loss at any infinite same-side opening, even with folds

In the setting of NVC46-2 no positive derivative bound on $\phi$ is needed to exclude exponentially small anchor oscillations. This replaces the log-speed-dependent energy estimate of NVC46-8 §1. More precisely, let $D(t)=e^{t/2} f_{\rm axis}(e^t)$ on the genuine regular signed determination at the joint return, with both real quadratures included. Suppose the true weighted zero condition holds along $x=e^p, y=e^{\phi(p)}$,
\[
       \phi(p)-p\to\infty,\qquad \phi(p)\to-\infty,\qquad
                        |\phi'(p)|\le C \quad(p\to-\infty).
\]
The upper derivative bound follows in our problem from the compact separation and the chart argument in NVC46-7 before using its extra lower bound. If $D$ decays exponentially at the negative end, it vanishes on a final interval. We prove this directly for each scalar component with the original $k$ term. Thus by genuine nonvanishing and the Abel extraction of NEN45-1 the pair of anchor oscillations cannot decay exponentially at any positive rate.

## 1. A causal Abel input and a bounded second transform

Write $s=\phi(p)$, $\ell=s-p$, $K(v)=(1-e^{-v})^{-1/2}$ for $v>0$ (this letter is local to this proof), $\Delta=K-1$. N327 (2) for the full signed regular field gives exactly
\[
 0=\int_p^s D(t)K(t-p)K(s-t)
           \cosh\!\left(k\sqrt{(e^t-e^p)(e^s-e^t)}\right)dt .       \tag{1}
\]
The removed scalar factor is $\sqrt{1-e^{p-s}}/\pi$. There is no small-opening approximation.

For every sufficiently negative $s$ choose a preimage $p=\alpha(s)$ on the final ray. For instance take the first attainment as the input increases from $-\infty$. This choice is measurable, $p\to-\infty$, and $L_0=\inf_{s\le s_0}(s-\alpha(s))\to\infty$ as $s_0\to-\infty$. For any $\beta>0$ the squared norm is denoted by $\|F\|_\beta^2=\int |F(t)|^2 e^{-2\beta t}dt$. The ordinary real change of variable on intervals between the discrete critical points gives
\[
   \|F(\alpha(\cdot))\|_{\beta,(-\infty,s_0]}
             \le C^{1/2} e^{-\beta L_0}\|F\|_\beta .                \tag{2}
\]
Indeed the chosen preimages are a subset of all such intervals, and each input is used at most once. The bounded derivative is on the forward map. No inverse regularity or uniform bound on the number of folds enters.

Assume an exponential decay rate and choose $0<\beta<1/2$ smaller than this rate. On the final half-line put
\[
 A(t)=\int_0^\infty K(v)D(t-v)\,dv .
\]
We use a smooth extension of $A$ to zero just above $s_0$ (keep the true input to $s_0$, then cut off on $[s_0,s_0+\delta]$). The full-line norm tends to the restricted norm as $\delta\downarrow0$. Write the extension still as $A$ and define on the whole line
\[
 C(t)=\frac1\pi\int_0^\infty e^{-v/2}K(v)A(t-v)\,dv,\quad
 D_1=C',\qquad
 B(t)=-C(t)+\int_0^\infty\Delta(v) D_1(t+v)\,dv .
\]
Then $C=\int_{-\infty}^t D(r)dr$ and $D_1=D$ on $t\le s_0$ by the two Abel kernels. Moreover
\[
                    \|C\|_\beta+\|B\|_\beta\le C_\beta\|A\|_\beta . \tag{3}
\]
To verify both assertions, at $z=\beta+i\nu$ the causal kernel for $A$ has multiplier $a(z)=\mathrm B(z,1/2)$. That for $C$ from $A$ is $\mathrm B(z+1/2,1/2)/\pi=1/(z a(z))$. This gives the primitive exactly by causality and the beta integral, and $A=K*_{\rm past} D_1$ on the whole line. The multiplier of $B$ relative to $D_1$ is
\[
       -1/z+\int_0^\infty e^{zv}\Delta(v)dv=\mathrm B(-z,1/2)
\]
by continuation after subtracting the constant, since $\Delta$ decays with rate one. Thus the ratio to $A$ is bounded on the vertical line by the gamma quotient and Stirling, with no pole at the chosen $\beta$. This proves (3) by Plancherel. In the physical application the inputs are smooth with bounded derivatives on the negative tail by the differentiated Abel formula and strip bounds; under exponential decay one obtains the same estimate for any fixed finite number of derivatives at a slightly smaller rate by interpolation. One can therefore work throughout with smooth weighted inputs, decreasing $\beta$ if necessary. In particular the extension cost in (3) depends on no cutoff derivatives.

## 2. A uniform small interaction estimate

For $a=t-p$, $b=s-t$, write
\[
 K(a)K(b)=K(\ell)\{1+\Delta(a)+\Delta(b)\}+R_\ell(a),
\quad R_\ell(a)=\Delta(a)\Delta(b)-\Delta(\ell)(1+\Delta(a)+\Delta(b)).
\]
For $\ell\ge4$, $R_\ell$ extends continuously to both endpoints and satisfies
\[
 |R_\ell(a)|\le C e^{-\ell},\quad
 |R_\ell'(a)|\le C e^{-\ell}
       [1+1_{a<1}a^{-1/2}+1_{b<1}b^{-1/2}] .                       \tag{4}
\]
Near $a=0$ combine $\Delta(a)(\Delta(\ell-a)-\Delta(\ell))$ before differentiating, using the exponential derivative bounds away from zero. Do the same near $b=0$; in the middle both tails give the product. The cosine correction after multiplication by $K(a)K(b)$ has zero endpoint values and derivative in $t$ bounded by
\[
 C_k e^{2s} e^{t-s}
       [1+1_{a<1}a^{-1/2}+1_{b<1}b^{-1/2}] .                       \tag{5}
\]
Indeed the argument squared before the factor $k^2$ is $e^{t+s}(1-e^{-a})(1-e^{-b})$, and $\cosh(k\sqrt u)-1$ is $u$ times an analytic bounded factor with bounded derivative on the needed range.

The principal three terms integrated against $D_1$ are exactly
\[
   A(s)+B(p)-\int_{-\infty}^p \Delta(s-t)D_1(t)dt
             -\int_s^\infty\Delta(t-p)D_1(t)dt .
\]
The two displayed tails, after integrating by parts using $D_1=C'$, are bounded in absolute value by
\[
 C_1 e^{-\ell}
       \left[|C(p)|+|C(s)|+\int_0^\infty e^{-v}
                        (|C(p-v)|+|C(s+v)|)\,dv\right].
\]
On $s\le s_0$ their weighted norm is $O_\beta(e^{-L_0})\|C\|_\beta$ by (2) and the integrable exponential kernels. For the two errors in (4)–(5) integrate by parts once in the same fashion. Endpoint costs are of the same type. The constant part of (4) uses
\[
  e^{-\beta s}\int_p^s |C(t)|dt
        \le\int_{-\infty}^s e^{-\beta(s-t)}
                         |C(t)|e^{-\beta t}dt ,
\]
a bounded convolution since $\beta>0$. Singular pieces are the one-sided integrable convolutions on $[0,1]$ evaluated at $p$ or $s$, controlled again by (2). Formula (5) only improves the central bound, with $e^{2s_0}$ in place of $e^{-L_0}$. All these estimates hold for variable $\ell$ and any measurable choice of the preimage used in (2). Dividing (1) by $K(\ell)\ge1$ in the error terms and using (2) for $B$ proves
\[
       \|A\|_{\beta,(-\infty,s_0]}\le
        C_{\beta,k}\{e^{-\beta L_0}+e^{-L_0}+e^{2s_0}\}\|A\|_\beta .
\]
Take $\delta\downarrow0$ in the extension and $s_0$ sufficiently negative. The factor is strictly below one, so the causal input and then the true $D$ vanish on this entire half-line.

The pair cannot vanish there: the regular-axis recurrence and analytic continuation would annihilate the genuine signed profile, inconsistent with the nonaffine physical profile obtained from the two pure exponentials in N323. Finally if both anchor oscillations were exponentially small, overlap, interpolation and NEN45-1 give exponential decay of the true $D$, including the signed entire part. This proves the claim. It does not give relative compactness through a fold of the inverse or a finite ratio.
