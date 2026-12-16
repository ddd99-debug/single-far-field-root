# N382. Real angular interpolation from stopped moments on a finite returning path

In the shortest **forward** case of N371 retain a typical terminal path with the two genuine marks. Let $u=w_0$ and $v=w_j$ in the local log coordinates of N376, $1\le j\le m$. For each fixed $K\ge2$ and all large integer $N$, $r=\exp(-N)$, there are real-symmetric holomorphic functions $T_{j,N}$ on $|u|<r^{19/20}$, of at most fixed polynomial growth in $1/r$ there, with the following properties.

* On $|u|\le 3r$ all derivatives of each fixed order are bounded independently of $N$. The Taylor coefficients at zero converge with errors smaller than $\exp(-N^K)$ to real coefficients, with constant term zero and linear coefficient $b_j=\lim s_j/s_0>0$.
* Use the actual N378 trial from the first hit $s_0=r$, with the angular cap stops of its proof. Until a stop, except on a set of probability at most $\exp(-N^K)$, at **all** times with $|u|\le 3r$, $\Im u\ge\exp(-N^K)$,
\[
                     |v-T_{j,N}(u)|\le\exp(-N^K).                  \tag{1}
\]
One may also use any late ordinary start on the same terminal path with $c r\le s_0\le C r$ for fixed $c,C>0$, using the same $T_{j,N}$. At those starting points themselves the approximations are deterministic on the original path even for $|u|\le C' r N^4$. Derivatives and approximations can use any such polylogarithmic enlargement of $3r$.

The proof only uses finiteness to isolate the angular endpoint tuple over a set of input angles of positive lower density. No graph over any entire cap is assumed.

## 1. Local uniqueness on a set of exits

At a.e. given input angle, the forward lists of length $m$ are finite by the active correspondence of NNT42-1 and N371. They are determined up to null sets by angle, by N361 and finite upper bounds $d^m$ on the number of distinct simultaneous paths. Distinct tuples differ in at least one terminal angle by the same fiber-product polarity. Choose fixed open arcs with rational endpoints about the slots such that among tuples in this product of arcs there is just one over this angle. This event in input angle is measurable and retains its full density at a.e. angle belonging to it, simultaneously for all rational arc products. Thus one has a measurable set $E$ of density one at the origin of the local real $u$ axis, on which any true terminal event in the product with this orientation and marks gives the same $v=V(t)$ when $u=t$. This assertion can be imposed on motion from any ordinary start by the disk null comparison. It remains valid for smaller cap stops. For a shortest folded path the same proof applies if the tuple is isolated among such marked paths in a fixed product of angular arcs almost surely on the subevent used here.

## 2. The stopped identity

Use N378 with $K+8$, stopping at input radius $R=r^{9/10}$, at the exceptional exits of that proof, or at genuine terminal death, called good. The coordinates are bounded to the stops. From each initial state specified above the cost of an exception is at most $\exp(-N^{K+7})$. The proof of N378 works verbatim from these comparable starts by its initial estimates. Fix one such trial. The conditional chance of an exception along this trial stays below $\epsilon=\exp(-N^{K+5})$ outside probability $\le\epsilon$, by the martingale maximal inequality. Consider any current state with this chance bound, writing $z=a+i s$ for its input position ($s>0$) and $v_0$ for the current $v$. Include the initial state.

For $f=1,v$, let $\mu_f$ be the measure of the real terminal input on good exits from this state, weighted by the terminal $f$. These are real measures, with densities by completion of the projected motion. They obey $\mu_v=V\mu_1$ on $E$. For $\Im w<0$ use the bounded holomorphic martingale $f/(u-w)$ up to the stops:
\[
       \int\frac{d\mu_f(t)}{t-w}
        =\frac{f_0}{z-w}-S_f(w)-D_f(w).
\]
Here $S_f$ is the contribution with $|u|=R$, $D_f$ that of exceptions of total probability at most $\epsilon$. Take negative imaginary parts on the real line and multiply by $d(t)=(t-z)(t-\bar z)$. Since $S_f$ extends to the disk of radius $R$, this gives
\[
 \pi d(t)\mu_f'(t)=A_f(t)+d(t)\Im D_f(t-i0),\qquad
 A_f(t)=s\Re f_0+(t-a)\Im f_0+d(t)S_f^\#(t),                         \tag{2}
\]
where $S_f^\#(w)=(S_f(w)-\overline{S_f(\bar w)})/(2i)$ is real symmetric and bounded by $C/R$ on $|w|<R/2$. In particular
\[
                     A_1(z)=s,\qquad A_v(z)=s v_0.                  \tag{3}
\]

Only a measure estimate for the error is needed. For any positive measure of mass $b\le C\epsilon$ in the closed upper half plane let $H(w)=\int i/(q-w)\,d\mu(q)$, $\Im w<0$. Its real part is nonnegative, so $|H|^{1/2}\le\sqrt2\Re\sqrt H$. At $-i$ the right hand side is at most $C\sqrt b$. Poisson comparison for the positive harmonic real part on $\Im w<-\delta$, $0<\delta<1/2$, gives $\int_{-1}^1 |H(t-i\delta)|^{1/2}dt\le C\sqrt b$. Split the complex exception weights into four positive parts. The good imaginary Cauchy transforms have a.e. limits by ordinary Poisson convergence, so the remaining imaginary part has a limit in (2) and Fatou applies. Off length $C\epsilon^{1/4}$ one has $|\Im D_f(t-i0)|\le\sqrt\epsilon$. All statements here concern each given current state separately with uniform constants, not a common exceptional real set for all states.

## 3. Recovery in the interior

For the specified reference first hit of depth $r$ take
\[
                     T_{j,N}=A_v/A_1 .
\]
In $|w|<r^{19/20}$ the denominator is $r+O(r^{19/10}/R)=r+O(r)$ by the side bound alone. To see the strict improvement, the probability of reaching the side from this starting point is $\le C r/R$ by the half-plane semicircle bound. Hence $|S_f^\#|\le C r/R^2$ and the error is $o(r)$. The quotient has polynomial growth and is real symmetric. On $[-r,r]\cap E$ except length $C\epsilon^{1/4}$ it differs from $V$ by at most $C r^{-1}\sqrt\epsilon$ by (2). This division uses $A_1$, not an assumed positive good density.

At **any** state of §2 with $|z|\le C' r N^4$ take its own two functions $A_f$. The function
\[
                           A_v-T_{j,N} A_1
\]
is holomorphic with polynomial bound on $|w|<r^{19/20}$ and bounded by $\epsilon^{1/3}$ on a subset of $[-r,r]$ of length $\ge r$ by the two error estimates and the same $V$. Hence its sup on $|w|\le C' r N^4$ is at most $\exp(-N^{K+3})$. Here are elementary details. Interpolate at $p=\lceil N^{K+3}\rceil$ points in this subset of mutual distance $\ge r/(4p)$, by successive removal of intervals. The Lagrange bound for the polynomial is $p(C p N^4)^p\epsilon^{1/3}$. On a circle of radius $r^{19/20}/2$ Cauchy's integral for the interpolation remainder gives at most a polynomial factor in $1/r$ times $(C N^4 r^{1/20})^p$. This proves the estimate. Evaluate at $z$ by (3), and divide by $s\ge\exp(-N^K)$ to get (1). For the random time assertion it suffices to apply the bounds at countably many dense times and use continuity (enlarge the region slightly and lower the threshold by a fixed factor first). The conditional estimates concern the same future trial with the same stopping rules, so the one martingale maximal inequality in §2 suffices.

Finally $T_{j,N}$ and $T_{j,N+1}$ approximate $V$ on a common subset of $[-r/e,r/e]$ of length at least $r/e$, with errors at most $\epsilon^{1/3}$. The same interpolation proves a difference at most $\exp(-N^{K+3})$ throughout $|w|\le C' r N^4$ and on its fixed dilates. For each fixed derivative use Cauchy and sum over successive scales, whose enlarged radii eventually decrease. This bounds all derivatives there independently of $N$ and gives the Taylor coefficient convergence with the stated errors. At the actual starting points use (3) and their convergence to zero in both coordinates. This gives constant term zero. The ratio $\Im T_{j,N}(z)/\Im z$ tends to the linear coefficient by vertical integration using the uniform second derivative bound and the reality of the Taylor data. It equals $\lim s_j/s_0$ in the limit. The coefficients are independent of the fixed choice of $K$ by the comparison on $E$ or the true starting point asymptotics.

This establishes an all-order interpolation on actual motions, including a probabilistic estimate on any fixed logarithmic truncation. The interpolation does not imply convergence of a Taylor series on a fixed disk, and does not exclude critical points reached by extremely unlikely continuations.
