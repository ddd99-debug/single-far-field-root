# NDX57-04. Spectral cancellation on essentially all steep parts of a compressed high crossing

Combine the genuine radial crossing (1) of NDX57-02 with a short-price excess (2) of NDX57-03 anywhere on its low by high product. Pass to an orientation $\sigma$ so that the high positions are in (1) of NDX57-03, with fixed margins for small angular disks. This is possible by $|\Re v|\le C n$ and $|v|\asymp n^2$, since its imaginary sign is fixed on a connected crossing. The real angular interval is denoted $J_n$. The physical low path and its small complex adjustments have diameter $o(1)$ by distortion and lengths bounded polynomially. The earlier short price premise applies in particular with the global limsup $\beta$ of N468, after including all the actual short determinations. For **every** synthesis from NDX57-03 define at a real center $s$ the complex measure on its bounded real frequency interval $I_p$ by
\[
 \nu_s=\frac{\sum_j C_{j,n}
                  e^{n a_j(x(s)-x_*)+b_j v(s)/n}\delta_{p_{j,n}}}
                      {E(x(s))\exp(\gamma n\Re\tau(s))},\qquad
    v(s)=i\sigma n^2\tau(s).
\]
Write $\|\cdot\|_{\rm BL}$ for the supremum of the absolute pairings against complex Lipschitz functions of sup norm and Lipschitz constant at most one. For every fixed $c,\delta>0$,
\[
  \left|\left\{s\in J_n:
         |v'(s)|\ge c n,\quad \|\nu_s\|_{\rm BL}\ge\delta
            \right\}\right|=o(n).                                  \tag{1}
\]
In contrast, $|\nu_s|(I_p)$ is bounded above **and bounded away from zero** at all these centers. Thus (1) forces a loss of resolved complex amplitude on the large angular speeds. It does not imply that the nonplane field is zero. A crossing as assumed has $|v'|\ge c n$ on a set of length at least $c'n$ for some $c,c'>0$, by (1) and (3) of NDX57-02. The conclusion also holds in angular-speed-weighted measure, dividing $|v'(s)|\,ds$ by $n^2$ and letting $c\downarrow0$ after using (1).

## 1. Uniform cancellation and what a nonzero weak limit would cost

The total variation assertion follows because the $p_{j,n}$ are bounded and
\[
        \Re(b_jv/n)=\gamma n\Re\tau+\sigma p_{j,n}\Re v/n ,
        \qquad |\Re v|\le C n.
\]
On each sufficiently small disk about a selected center the angular regularity in NDX57-02 §1 holds. In particular at $|v'(s)|\ge c n$ the real part of $h(v(s+u)-v(s))/n$ reaches a uniform positive value on a fixed disk. The log of the denominator in $\nu_s$ changes by $o(n)$ on that disk: the contribution of $E$ is at most $C n d(s)$ with $d(s)=|x'(s)|=o(1)$, the other term changes by $O(1)$. At the point of real increase, use the true equality $G=-P$ and NDX57-03 (3). As in NDX57-02 §3 this forces
\[
           |P(s+u)|\le e^{-c_1 n}
                           E(x(s+u)) e^{\gamma n\Re\tau(s+u)}
                       \qquad (|u|\le\epsilon_1)                     \tag{2}
\]
for a fixed small disk and $c_1>0$. In particular $\nu_s(1)=O(n^{-3})$, using (3) there. We use the prescribed exponential with its actual real slope. The claim is not based on a zero on a finite set of observed positions.

We prove two necessary properties for the centers in (1), uniformly for large $n$, by contradiction. Along any sequence of these centers, extract a weakly convergent subsequence $\nu_s\to\nu$ on the fixed real interval. Total variation is bounded. The limit is nonzero by the BL norm lower bound and compactness of the indicated class of test functions in the supremum norm.

First, $n d(s)$ must be bounded below by a positive constant. If it tended to zero then $n(x(s+u)-x(s))\to0$ uniformly on the small disk by distortion. Extract a limit of
\[
                           V_n(u)=\frac{v(s+u)-v(s)}{n}
\]
with $V'(0)\ne0$, using (3) of NDX57-02. Applying (2) and (3) of NDX57-03 on the disk and dividing everywhere by the central denominator gives
\[
                    \int_{I_p} e^{\sigma(p-i\gamma)V(u)}d\nu(p)=0 .
\]
Here the denominator ratios are bounded, all coefficient factors involving the low change tend uniformly to one and $p$ remains bounded. Thus the entire transform vanishes identically by open mapping. All polynomial moments of $\nu$ are zero, contradicting nonvanishing by uniform polynomial approximation on a real interval. This use of **all** moments is within a compact finite complex measure class.

Second, for $a(p)=h^2/(\sigma(p-i\gamma))$ the variance of $a$ in the probability distribution
\[
      \pi_x=\frac1{E(x)}\sum_j |C_{j,n}|\,
                 \exp(n\Re(a_j(x-x_*)))\,\delta_{p_{j,n}}
\]
at $x=x(s)$ must be bounded below. Otherwise pass to a weak limit of these probability measures with zero variance. By injectivity of $a$ it is a point mass. But $|\nu_s|\le C\pi_{x(s)}$, so $\nu$ is supported on that point and $\nu(1)=0$, again a contradiction.

## 2. Area cost independent of the number of modes

The log of the spectral sum amplitude, viewed as a smooth real function on the physical low plane, obeys
\[
      |\nabla\log E|\le C n,\qquad
      \Delta\log E=n^2\operatorname{Var}_{\pi_x}(a).
\]
These identities follow by differentiating the positive sums, since the two-dimensional gradients in the exponents are $n(\Re a_j,-\Im a_j)$. The variance here is $\int |a-\int a|^2d\pi_x$. On any disk of radius $c_2/n$ about such a point the weights $\pi_x$ are uniformly comparable to their central values. Consequently the variance lower bound persists there, for example by the double-integral formula for variance. Take $c_2$ small enough that the physical disk is contained in the univalent image of the angular disk of radius $\epsilon_1$. This is possible by §1 and Koebe. Each such disk consumes a fixed positive amount of the integral of $\Delta\log E$.

All these disks are in one physical disk of radius $o(1)$ by the low-diameter hypothesis. On that enclosing disk the divergence theorem and the gradient bound imply
\[
                         \int \Delta\log E=o(n).
\]
Thus there are only $o(n)$ pairwise disjoint selected angular disks, since their images are disjoint by the actual low univalence. A maximal separated family controls the one-dimensional length of all their centers, proving (1). Neither this bound nor the weak convergence argument loses a factor equal to the size of the Fourier grid.

## 3. Remaining issue

The hypothesis of fixed separated modes of NDX57-02 is avoided. The unavoidable alternative now is **weak cancellation on almost all steep windows** after normalization by the absolute amplitude. Such cancellation is not excluded by an $L^2$ or $L^1$ bound on the Fourier coefficients. For example measures $\sum_{j=1}^{2m}(-1)^j\delta_{j/(2m)}/(2m)$ have total variation one and pairings $O(1/m)$ with the present Lipschitz tests. That example illustrates the loss only at the level of measures and is not a physical construction. Nor does the argument handle an arbitrary uncompressed low path. A contradiction at the actual absolute pressure level requires an additional lower comparison or a mechanism surviving this cancellation.
