# N209. A small total Green weight for the whole low part of the angular contact

Work in N207 with the **fixed** test $1\le |T|\le2$ and its compactum $K_n$, $d=\operatorname{cap} K_n$, $\ell=\max_{x\in K_n}|x|$, $D=1+\log(1/\ell)=o(\log n)$. The two actual incident signs are retained, and all joint curves are counted on their radial cover with multiplicities. For some $c>0$ we claim
\[
 \limsup_{\delta\downarrow0}\int\!
    \sum_{\substack{y\ {\rm joint\ over}\ x\\ |y|<1/4}}
           (g(y)-\delta)_+\,\frac{d\theta}{2\pi}
                   \ \le C n^{-c},\qquad
               x=\Phi(e^{-\delta+i\theta}).                           \tag{1}
\]
The same bound holds for the actual limiting contact law by Fatou. The proof uses an independent angular integration to count zeros of one sign. It does not impose independence of the terminal coordinates on a continued graph.

### 1. Uniform integrability at the two boundary circles

Use $\Psi(z)=\Phi(e^{-\delta}z)$, so the two circles of measurement are $x=\Psi(e^{i\theta}), y=\Psi(e^{i\phi})$ and the new Green level in the exterior is $g-\delta$. Write $d'=d e^\delta$. We can take $\delta$ arbitrarily small at fixed $n$. The compactum is then contained in $|x|<2\ell$, by Green continuity and positivity off $K_n$; all distortion and area constants of N183 apply uniformly. Use normalized Lebesgue measures for both circles. All traces here at $\delta>0$ are on ordinary analytic contours.

For either sign put $Z(x,y)=\sqrt{x-y}\,U(x,y)$, use both marks, and denote by $D_x(y)$ the product of the two weighted values with the same weight, a single-valued holomorphic function in $y\ne0$. We use the abbreviations
\[
     L(x,y)=\log^+\big(e^{-n}\max_{\sigma,\mathrm{marks}}|Z_\sigma(x,y)|\big),
     \qquad \|L\|_{L^p(d\theta d\phi)}\le C_p(1+D)^2,\quad p<\infty.      \tag{2}
\]
We prove the bound including arbitrarily near endpoints. Use both bent approaches of N183 to the two circle points, with the signs chosen to separate them in the disk. Let $B(\theta)\ge1$ be one plus the sum for both choices of the square roots of the integrals of $|\Psi'|^2/\ell^2$ in $dr$ for $1/2<r<1$. Its squared mean is bounded by area and univalence. The terminal length on depths at most $v\le1/2$ is bounded by $C\ell B(\theta)\sqrt v$. Put $B_* = B(\theta)+B(\phi)$.

For $x\ne y$ choose a depth $0<q<1/4$ with
\[
 C \ell B_*\sqrt q<|x-y|/8,\qquad
 \log(1/q)\le C'(1+\log B_*+\log^+(\ell/|x-y|)).
\]
The right side has all finite moments uniformly. Indeed for fixed $x$, a disk of radius $r\ell$ at $x$ has harmonic measure at infinity of intersection with the contour at most $C r^\gamma$ for some $\gamma>0$. The enclosing continuum has diameter at least $\ell$ and meets each intermediate circle about $x$ up to radius $\ell/3$. Successive stopping in annuli of fixed ratio gives a probability bounded below of a separating Brownian subloop meeting this continuum at each step, as in N139. This bound also holds for harmonic measure started at infinity by taking its exterior start limit. The diagonal itself has zero product measure.

Begin the approaches at modulus $2$, as in N183. The starting radii in the disk are comparable with $d'$. For the part of the rectangle of paths ending at depths $q^{40}$ use parameter separation and the quarter-disk estimate of N183, giving
\[
     \iint |V(x'-y')|\,|dx'|\,|dy'|
                       \le C(1+D+\log(1/q))^2
\]
there, where $V(v)=-k^2/4+1/(4v^2)$ and $x',y'$ here denote running coordinates. On the remainder the physical separation is at least $c\ell q^6$: if one depth is at least $q$ this follows as in (7) of N183 by distortion at that coordinate, and otherwise both terminal lengths are negligible compared to $|x-y|$. One length on this remainder is bounded by $C\ell B_* q^{20}$ and the other by $C(1+\ell B_*)$ by the initial small-radius bounds and Cauchy–Schwarz. Thus the remaining coefficient integral is bounded by $C(1+\ell^{-1})$ directly, and in fact by a constant by decreasing $q$ further to be at most $\ell/B_*$, at additional log cost $O(D+\log B_*)$. The initial sides of the rectangle have size at most $e^n$ for large $n$: this is the fixed test where the moving coordinate is small, and a fixed compact estimate elsewhere. Ordering the mixed integral (6) of N183 in one variable gives the exponential bound by the entire coefficient integral. This proves (2).

We will also use
\[
 \log^+\!\left(e^{-n}\max_{|T|=4,\ \sigma,\mathrm{marks}}
                                    |Z_\sigma(x,T)|\right)
                    \le C+\log(1+B(\theta)).                          \tag{3}
\]
For this, include also the straight radial angle in $B$, which preserves its bound. On a final path inside $|x|<1/4$ from the last entry the length is $O(1+\ell B)$. The anchor at $T=1$ is bounded by $e^n$. The gauge of N187 on a fixed test strip containing $1\le |T|\le 5$ has bounded transport and inverse on the disk since its mixed coefficient is bounded and analytic there. The initial price is bounded independently of $\delta$ on the fixed entry circle. This proves (3), also on any fixed circle with radius between 3 and 6.

### 2. A preliminary bound also at bad angles

Let $S_\delta(\theta)$ be the sum in (1). For either sign the product $D_x(y)$ can be used to count all joint zeros by Jensen, with at least their projection multiplicities by local perturbation as in N187. Use the ordinary annulus
\[
                  d'/4<|\zeta|<1,\qquad y=\Psi(\zeta).
\]
The inner contour has $3<|y|<5$ for large $n$. At the point corresponding to a maximizing test $T_x$ on $1\le|T|\le2$, provided $J(x)\ge e^n/2$, choose its maximizing sign. The even part of the two determinations is uniformly bounded on these tests. Thus $\log|D_x(T_x)|\ge 2n-C$. Without this last restriction on $J$ one still has a lower bound $-C$ at some such test for large $n$. For a fixed sign choose a circle $1<|T|<2$ on which the even part at $x=0$ has no zero, hence has a positive uniform lower bound for small $x$. The even part is the plane plus the regular sine layer, not identically zero by the two growth orders at $x=0$ as in NMA26-reciprocal §2. If the product were uniformly smaller than a sufficiently small constant along that circle, then precisely one unweighted mark would be small while the other is bounded away from it throughout. One turn interchanges the two, impossible.

At such a pole the annular Green function is bounded below by $c(g(y)-\delta)/(1+D)$ for all points with $|y|<1/4$ in the annulus. In fact the pole has modulus between $0.45d'$ and $1.1d'$ by expansion, and these comparison points have $|\zeta|>2d'$ for large $n$. On $|\zeta|=2d'$ use the lower bound on the fixed-ratio subannulus with radii $d'/4,3d'$ by dilation. Continue by the radial harmonic barrier to the outer circle. Harmonic measure on the outer circle is bounded above by the disk Poisson kernel from the same pole, hence by a constant. The inner boundary bound in (3) is uniform on the full inner contour by the same strip proof. Applying Green–Jensen to $\log|D_x|-2n$ now gives
\[
 S_\delta(\theta)\le C(1+D)
 \left(1+\log(1+B(\theta))+\int L(x,y)\frac{d\phi}{2\pi}
                                      + n{\bf1}_{J(x)< e^n/2}\right).  \tag{4}
\]
Boundary zero values cause no difficulty by a decreasing regularization of the logarithm. For fixed $n$ the indicator tends to zero almost everywhere as $\delta\downarrow0$. The rest has $L^2$ norm $O((1+D)^3)$ uniformly.

### 3. A sharp angular estimate

Take the good angle estimates of N183 with $h=n^{-1/2},\ H=n^{-1/160}$ on the new contour. They exclude measure $O(H^{1/2})$ uniformly by the identical area proof. On $|z|\le1-h$ in the part with $|\Psi(z)|\le 2$, the logarithm of $J$ is $\le n-n^{2/5}$ by the same interpolation to the inner comparison circle. The new outer boundary has $J\le e^n$. Omit also $\theta$ with $J(x)< (1-n^{-1/40})e^n$, of measure tending to zero at fixed $n$.

For each retained $\theta$, choose the sign of the test maximum. The late-arc estimate of N183 shows that $e^{-2n}D_x(T)$ on $1\le|T|\le2$ lies in a disk of radius $O(n^{-1/40})$ about a constant of modulus $1+O(n^{-1/40})$. Indeed transport a weighted value over the whole double turn at cost $O(\ell h^{1/4}+e^{-n^{2/5}})$ after normalization. The even part is bounded and the weight reverses on one turn. In particular the winding is zero on the inner comparison contour $|\zeta|=2d'/3$ of physical size $3/2+O(\ell)$. By annular Jensen beginning at this contour,
\[
       S_\delta(\theta)
              \le \int \log|e^{-2n}D_x(y)|\,\frac{d\phi}{2\pi}
                                    + O(n^{-1/40}).                  \tag{5}
\]
All comparison zeros with $g(y)>\delta$ lie in this annulus and are counted with their actual logarithmic weight. The right side can be interpreted by limits at radius one.

Use $f=f_{\sigma,n,\delta}$ of NOR26-analytic for the chosen sign with $\Psi$ in place of $\Phi$. On the circle this differs by $O(e^{-n/2})$ from
\[
       e^{-n}\sqrt{\frac{1}{z\Psi(z)}}\sqrt{1-\Psi(z)}\,W_\sigma(\Psi(z),1)
\]
in the notation of NOR26-order. The proof by negative Laurent truncation uses only the upper bound $J\le e^n$ at radius one and fixed compact initial bounds, so applies verbatim. In the disk $|f|\le1$, and
\[
                      |f(z)|\le |z|^{c n/(1+D)}
                         \quad (C_0\ell\le|z|<1)                     \tag{6}
\]
by the inner bound $e^{-n/2}$ and logarithmic interpolation. At $z=e^{i\theta}$ its modulus is $1+O(n^{-1/40})$.

Except on a set of $\phi$ of measure $O(n^{-c_1})$ with $c_1>0$, both angles are good and $|x-y|\ge\ell n^{-1/2000}$. Use the small disk harmonic-measure bound in §1 for the distance exception. Take representatives $\theta<\phi<\theta+2\pi$. By N183 (6)–(7) the value at the terminal corner differs after normalization from the sum of the two anchor legs by $O(n^{-1/40})$. No vanishing at this corner is imposed. Indeed the early rectangle is exponentially small and the remaining coefficient integral is $O(n^{-1/40})$. Using the signed half-angle rule of NOR26-order (5) and transporting the two anchors over the fixed test annulus gives
\[
       |e^{-2n}D_x(y)|
        \ \le\
          \left(\left|i e^{i\theta/2}f(e^{i\theta})
                       +e^{i\phi/2}f(e^{i\phi})\right|
                           +C n^{-1/40}\right)^2.                   \tag{7}
\]
For clarity the odd weighted part on the two paths is
$\sqrt{1/y-1/x}\, W_\sigma(x,y)$ up to a common sign. The phase at the corner with $y$ still on the test circle has factor $i e^{i\theta/2}$, at the other corner $e^{i\phi/2}$. The divided difference of $1/\Psi$ on the bidisk has a holomorphic square root as in NOR26-order. The even part is $O(e^{-n})$ after normalization at all terminal and anchor corners. The other mark has the opposite odd part, which proves (7).

Rotate by a unit complex number to make the first summand positive, and set $v(\phi)=\lambda e^{i\phi/2}f(e^{i\phi})$, $|\lambda|=1$, with the same interval of angles. For $r=1-n^{-1/100}$, inequality (7) implies
\[
               \log|e^{-2n}D_x(y)|\le
                          2\log|1+r v(\phi)|+O(n^{-1/100}).          \tag{8}
\]
Indeed $|1+rv|^2-r|1+v|^2=(1-r)(1-r|v|^2)\ge0$, and $|1+rv|\ge1-r$. The half-turn cannot simply be dropped in taking the mean. On the disk slit at argument $\theta$ integrate the analytic logarithm
\[
               \log(1+r\lambda z^{1/2} f(z))\,dz/z
\]
using the determination on $(\theta,\theta+2\pi)$. The inner circle tends to zero in the integral because the logarithm is $O(|z|^{1/2})$. Both radial integrals are bounded in modulus by
\[
     \frac1{1-r}\int_0^1 \max_{|z|=u}|f(z)|\,\frac{du}{\sqrt u}
       \ \le\ \frac C{1-r}\left(e^{-n/2}+\frac{1+D}{n}\right)
\]
by (6) and the inner bound. This bounds the full angular mean in (8). On the exceptional angles replace (8) by $2L$ and use $|\log|1+rv||\le C\log n$. The lost mean after integration also in the good $\theta$ variable is $O((1+D)^2 n^{-c_1/2}+ n^{-c_1}\log n)$ by (2) and Cauchy–Schwarz. It follows from (5) that the good-angle integral is $O(n^{-c})$ for some $c>0$. On the bad $\theta$ use (4) and take $\limsup_{\delta\downarrow0}$ first at fixed $n$. This proves (1).

The small weight is an angular sum over **all** exterior low labels, including any accumulating toward zero in the limit. It is not a uniform bound on their unweighted count. The integral calculation by itself uses the two-determination regular remainder and the physical contact geometry. It does not by itself detect every smooth mixed incident change.
