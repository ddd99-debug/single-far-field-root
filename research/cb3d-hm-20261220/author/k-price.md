# Two-sided cost of the full angular test on the true intersection

HM author contribution. Use (K1)–(K5) of k-reentry.md. All constants below may depend on the fixed geometry. Write $Y_n$ for the entire mirror-even spherical harmonic span of degrees at most $n$, with orthogonal projection $\Pi_n$. Additional $J$ symmetry can be imposed simultaneously. Let
$$
 A_n=\min\{\|h\|:\Pi_n\mathcal Hh=\Pi_n D\},\qquad
 d(m)=\min_{\|h\|\le m}\|D-\mathcal Hh\|_Y,\qquad
 N_0=\ker L .
$$
These are aperture norms, with no return across the physical positive chamber imposed. To obtain tests for the **actual** pressure map, put
$$
 S_n=\{q\in Y_n:\mathcal H^*q\perp N_0\},\qquad
 B_n=\sup_{0\ne q\in S_n}
        \frac{|\langle\beta,-\mathcal J^*q\rangle|}
             {\|T^*\mathcal J^*q\|}.
$$
Use zero if $S_n$ is trivial. At most $\dim N_0$ rows have been set aside in defining $S_n$. No mode is omitted in $A_n,d(m)$ or in the exact reachability claim.

**Result.** For every fixed geometry of k-reentry.md §1,
$$
 A_n\le e^{C(n+1)},\qquad
 c A_n-C\le B_n\le C A_n .                                            \tag{P1}
$$
The following are equivalent: bounded $A_n$, bounded $B_n$, $d(m)=0$ at a finite budget, and exact reachability of the first equation $T\alpha=\beta$. If reachable, $A_n\uparrow\|L\alpha\|$, $B_n\uparrow\|\operatorname{proj}_{N_0^\perp}\alpha\|$. We specify recovery of the remaining modes below. For the **fixed re-entry** geometries of (K7), including all scales of (G) and the complete window geometry,
$$
 A_n,\ B_n\ \ge e^{cn}\quad(n\ \text{sufficiently large}),\qquad
 e^{-C\,\log m\,\log\log m}\le d(m)\le
 e^{-c\,\log m\,\log\log m}\quad(m\ \text{sufficiently large}).       \tag{P2}
$$
In particular the sphere error is measured over its full tail. Either finite row cost gives its exact limiting logarithmic rates, in the following sense. For $a_n$ equal to either $\log A_n$ or $\log B_n$,
$$
 \limsup_{m\to\infty}\frac{-\log d(m)}{\log m\,\log\log m}
     =\frac1{\liminf_{n\to\infty}a_n/n},\qquad
 \liminf_{m\to\infty}\frac{-\log d(m)}{\log m\,\log\log m}
     =\frac1{\limsup_{n\to\infty}a_n/n}.                              \tag{P3}
$$
Every finite initial segment of the actual $D$ admits an exact fit by an aperture load. Even on this same fixed body the full budget diverges.

## 1. Projection and mixed modes

Density in (K4) makes the finite projection onto $Y_n$ surjective. Its positive Gram operator on $Y_n$ is $G_n=\Pi_n\mathcal H\mathcal H^*|_{Y_n}$. Thus the minimizer is $\mathcal H^*G_n^{-1}\Pi_n D$ and
$$
       A_n=\sup_{0\ne q\in Y_n}\frac{|\langle D,q\rangle|}
                                     {\|\mathcal H^*q\|}.
$$
This follows by the exact equations and orthogonality to the homogeneous kernel. A bounded sequence of minimizers has a weakly convergent subsequence and the limit solves every row, so solves the full equation. Injectivity identifies that limit and gives the claimed limiting norm by weak lower semicontinuity. The distance to the image of a ball is attained by the same weak compactness. Apply (K3).

Since $C_-$ is unitary, $L$ is normal. It is identity plus compact, so $L^*$ is bounded below on $N_0^\perp$ by some $c>0$. Otherwise a unit sequence there with images tending to zero would have a strongly convergent subsequence by compactness, giving a unit vector both in $N_0$ and its orthogonal complement. Hence $B_n\le C A_n$ and every denominator defining $B_n$ is positive by (K4) and (K5).

Conversely $\mathcal H^*$ has dense range by injectivity of $\mathcal H$. Consequently the map $q\mapsto \operatorname{proj}_{N_0}\mathcal H^*q$ is onto $N_0$ already on some $Y_{n_0}$ by finite dimensionality and density of the harmonics. Choose a fixed bounded linear right inverse $R_0$ there. For $n\ge n_0$ and $q\in Y_n$, set
$$
         q'=q-R_0\operatorname{proj}_{N_0}\mathcal H^*q\in S_n .
$$
Then $\|\mathcal H^*q'\|\le C\|\mathcal H^*q\|$ and $|\langle D,q-q'\rangle|\le C\|\mathcal H^*q\|$. Applying (K5) to $q'$ proves $A_n\le C(1+B_n)$, with a harmless change in constants for smaller $n$. The same correction proves $\bigcup_n\mathcal H^* S_n$ dense in $N_0^\perp$. Applying $L^*$ preserves that density there, since its range is closed and dense there by normality and the bound just proved. Thus when $\alpha$ exists, (K5) and ordinary Hilbert duality give the asserted limit for $B_n$. The omitted component is uniquely recovered by solving $T\alpha_0=\beta-T\operatorname{proj}_{N_0^\perp}\alpha$ on $N_0$, since $T$ is injective. Equivalently, for $D=\mathcal H h$ one has the exact $\alpha=h-iW_h|_I$ of (K3). The constrained ratios used here give no reason to assume that $L$ is injective.

## 2. Keep the factorial scale on both sides

Use an orthonormal basis of real spherical harmonics, writing $q_{\ell j}$ for the coefficients. Fix a sphere $r=r_0$ surrounding the two bodies and a number $R>r_0+3$ large enough to include all fixed propagation chains below. For $q\in Y_n$ define
$$
      \mathcal W(q)^2=\sum_{\ell,j}
      \left(\frac{R^\ell}{(2\ell+1)!!}\right)^2 |q_{\ell j}|^2 .
$$
There are constants independent of degree such that
$$
 \begin{split}
 |\langle D,q\rangle|+\|\mathcal J^*q\|+\|\mathcal H^*q\|
    &\le C \mathcal W(q),\\
 \|\mathcal H^*q\| &\ge c e^{-Cn}\mathcal W(q),\\
 \mathcal W(q)&\ge e^{-n\log n-C(n+1)}\|q\|\qquad(n\ge1).
 \end{split}                                                       \tag{P4}
$$

To prove the upper bound, use the incident $p_q$ of (K4). Its coefficients at radius $r$ are $4\pi(-i)^\ell j_\ell(r)\overline{q_{\ell j}}$ for the regular spherical Bessel function. For example apply the homogeneous harmonic differential polynomial of degree $\ell$ to $\int_{S^2}e^{-i\omega\cdot X}\,d\omega=4\pi\sin r/r$. In a radial derivative expansion all contractions of two polynomial indices vanish by harmonicity, giving the harmonic polynomial at $X$ times $(r^{-1}\partial_r)^\ell$ of the radial function. This gives the formula and the series
$$
          j_\ell(r)=\sum_{s=0}^\infty
           \frac{(-1)^s r^{\ell+2s}}{2^s s!(2\ell+2s+1)!!}.
$$
Thus $|j_\ell(r)|\le C_R r^\ell/(2\ell+1)!!$ for $r\le R$. Orthogonality bounds the incident $L^2$ norm in this ball by $C_R\mathcal W(q)$. Interior estimates control the incident data on a surrounding sphere strictly inside it. The bounded direct solution operator at $K$ gives the local $H^1$ bound $C\mathcal W(q)$ for the total $U=U_K[p_q]$, including through the smaller housing and in a neighborhood of $r_0$. Apply (K4) and $D=-\mathcal J\beta$.

For the reverse bound normalize $\mathcal W(q)=1$ and write $\eta=\|\mathcal H^*q\|\le1$, the case $\eta>1$ being immediate. We detail the quantitative Cauchy step on an interior subdisk of $I$. In a ball about the origin compactly inside $G_K$, the total has fixed holomorphic bounds on a smaller complex ball by harmonic lift and Poisson. Its $x=0$ trace has supremum $\le C\sqrt\eta$ on a smaller real square by its $L^2$ bound and the derivative bound as in (K6). Apply the half-disk subharmonic estimate and finite-disk propagation first in $y$ at fixed real $z$, then in $z$ at fixed complex $y$, shrinking each disk. This gives $|U(0,y,z)|\le C\eta^\theta$ on a fixed complex bidisk about zero for some $\theta>0$. By evenness all odd normal derivatives vanish, while
$$
           \partial_x^{2m}U|_{x=0}
                =(-1)^m(\partial_y^2+\partial_z^2+1)^m U|_{x=0}.
$$
Cauchy estimates on a smaller bidisk bound the right side by $C C_1^m(2m)!\eta^\theta$. Thus normal Taylor expansion gives a small real ball with that power estimate. A finite interior chain through $G_K$ to the sphere $r_0$, as for (K7), and interior differentiation there bound both data $U,\partial_r U$ in spherical $L^2$ by $C\eta^{\theta'}$ for some $\theta'>0$. Neither exponent depends on $n$.

For clarity the outgoing spherical Hankel functions satisfy at fixed positive $r$
$$
 h_\ell(r)=\frac{(-i)^{\ell+1}e^{ir}}r
           \sum_{j=0}^\ell \frac{i^j(\ell+j)!}{j!(\ell-j)!(2r)^j},
 \qquad
 h_\ell(r)\sim-i(2\ell-1)!!r^{-\ell-1}.
$$
Here $h_\ell=h_\ell^{(1)}$, and the asymptotic is for large $\ell$, uniform on compact positive intervals. The finite sum follows by substitution into the radial equation with the outgoing normalization. Divide by its last term and reverse the sum. The term with reversed index $s$ becomes
$$
          \frac{(-2ir)^s}{s!}\prod_{j=0}^{s-1}\frac{\ell-j}{2\ell-j}.
$$
Its modulus is at most $|r|^s/s!$, and its limit is $(-ir)^s/s!$. This proves the asymptotic by locally uniform convergence and bounds the derivative by $C(\ell+1)(2\ell-1)!!r^{-\ell-2}$ on such intervals. For the finitely many small orders $h_\ell$ never vanishes on the positive axis, by the Wronskian with its conjugate.

The radial coefficients of $U$ outside the housing are the displayed regular incident coefficients plus constants times $h_\ell(r)$. Form their Wronskian with $h_\ell$ at $r_0$. The outgoing constants cancel, and the regular Wronskian $j_\ell h_\ell'-j_\ell' h_\ell=i/r_0^2$ follows from the radial equation and the small-radius terms in the two sums. After multiplication by $R^\ell/(2\ell+1)!!$ the extraction cost on each coefficient of the Cauchy data is at most $C(R/r_0)^\ell$ by the bounds just proved. Thus $1\le C(R/r_0)^n\eta^{\theta'}$. This proves the middle line of (P4). The final line follows from $(2\ell+1)!!\le(2\ell+1)^{\ell+1}$ for $\ell\le n$. These estimates prove (P1).

## 3. All degrees and all remaining rows

Let $u=W_h-Z$ on the exterior and $m\ge\|h\|$. At $r_0$ its $L^2$ trace is bounded by $C(2+m)$ by (K1) and interior estimates. Its radial components are outgoing multiples of $h_\ell$. When $\Pi_n\mathcal Hh=\Pi_n D$, the coefficients up through degree $n$ vanish everywhere outside that sphere. On any fixed shell $\mathscr S$ entirely beyond a larger radius $r_1>r_0$, the just-proved large-order bound gives
$$
 \|u\|_{L^2(\mathscr S)}
            \le C(2+m)(r_0/r_1)^n .
$$
Applying (K7) with a minimizing load gives $c(2+A_n)^{-C}\le C(2+A_n)(r_0/r_1)^n$, hence $A_n\ge e^{cn}$ eventually. Use (P1) for $B_n$.

For the same projected equality the **full** FF4 residual satisfies
$$
        \|D-\mathcal Hh\|\le C(2+m)e^{-n\log n+C n}\qquad (n\ge1).
$$
Indeed the outgoing multipliers at infinity have FF4 modulus $4\pi$ for the normalized Hankel basis, whereas the trace at $r_0$ multiplies them by $|h_\ell(r_0)|\ge e^{\ell\log\ell-C(\ell+1)}$, from the finite-sum asymptotic and $(2\ell-1)!!\ge\ell!\ge(\ell/e)^\ell$. Taking the smallest lower bound for $\ell>n$ gives the estimate, after enlarging constants for small $n$. Conversely if $A_n\ge2m>0$, choose a maximizing $q$ in $Y_n$ for $A_n$ of unit spherical norm. Testing any allowed residual against it gives
$$
       d(m)\ \ge (A_n-m)\|\mathcal H^*q\|
                 \ \ge\ m e^{-n\log n-C(n+1)}
$$
by (P4).

For large $t$ put $j(t)=\max\{n:\log A_n\le t\}$, with zero values of $A_n$ counted as admissible. It is between two positive constant multiples of $t$. The two preceding estimates give
$$
 \begin{split}
 j(t)\log j(t)-O(t)
   &\le -\log d(e^t)\\
   &\le (j(t+\log 2)+1)\log(j(t+\log 2)+1)+O(t).
 \end{split}
$$
This proves (P2). Upon division by $t\log t$, the two bounds have the same limsup and the same liminf as $j(t)/t$. For $a_n=\log A_n$, monotonicity gives $a_{j(t)}\le t<a_{j(t)+1}$. Taking $t=a_n$ and $t=a_n-1/n$ along the appropriate subsequences gives respectively $\limsup j(t)/t=1/\liminf(a_n/n)$ and $\liminf j(t)/t=1/\limsup(a_n/n)$, including any plateaus. This proves (P3), also with $\log B_n$ by (P1) and eventual exponential growth.

## 4. Explicit rows for (5)

For large $n$ choose the maximizing vector for $B_n$ by the finite positive Gram inverse on $S_n$ for the map $q\mapsto L^*\mathcal H^*q$, applied to $\operatorname{proj}_{S_n}D$. Equivalently use the restriction of the Hermitian form $\langle L^*\mathcal H^*q,L^*\mathcal H^*q'\rangle$ to that space. Denote by $\psi_n$ its image under $-\mathcal J^*$, normalized to have unit whole-face norm, with phase chosen for positive numerator. Then
$$
       \Re\langle\beta,\psi_n\rangle
          =B_n\|T^*\psi_n\|,\qquad
       \|T^*\psi_n\|\ge c e^{-Cn}.
$$
The first equality is (K5). The last estimate follows from (P4) and the lower bound on $L^*$ restricted to $N_0^\perp$, before normalizing by $\|\mathcal J^* q\|\le C\mathcal W(q)$. Hence the pressure ratio grows between two exponentials of degree, with the same logarithmic rates as the finite aperture cost. Taking $n$ of size $C_1\log(2+m)$ large enough that $B_n\ge2m+1$ gives a whole-face witness with $\Re\langle\beta,\psi_n\rangle-m\|T^*\psi_n\|\ge c(2+m)^{-C}$. This recovers (K6) on the geometries of (K7) using only specified families of far-direction tests.

The finite Gram construction describes mathematical witnesses using exact exterior and chamber maps. It is not a finite numerical surrogate for those maps. For example the mixed nullspace can be nontrivial and the projection correction in §1 is necessary for the upper bound on these particular constrained ratios. None of the estimates implies that an arbitrary geometry has the fixed nonzero continuation test used in (K7). On replacing the physical column by an arbitrary vector of $Y$, (P4)'s numerator estimate need no longer hold. On replacing the incidence by a manufactured illumination, the endpoint in (K7) must be checked afresh.
