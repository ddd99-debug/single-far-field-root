# NTH. The reciprocal count and a Green bound involving all large roots

Use the physical puncture alternative of NTH-terminal. Take the reduced
union \(D\) invariant under the swap \(a\leftrightarrow b\) on the actual
radial cover. Such a union is obtained by including the reflected
component, retaining multiplicity one on each irreducible component.
No finite total valence is required. The first estimate is analytic.
The second needs the original physical illumination.

## NTH-02. An exact count of the prices available in a common starting fiber

For \(c>0\), write
\[
   u_c(X)=\sum_{P:\ b(P)=1/X}\log^+\big(|a(P)|/c\big).
\]
Each sum counts the reduced normalization with projection multiplicity.
For every \(R,c>0\),
\[
 \frac1{2\pi}\int_0^{2\pi}u_c(Re^{i\phi})\,d\phi
   =\frac1{2\pi}\int_0^{2\pi}
         \sum_{P:\ b(P)=ce^{i\theta}}
                \log^+(R|a(P)|)\,d\theta .                            \tag{1}
\]
Indeed R2243 gives a locally uniform upper bound on \(|a|\) at every
nonzero bounded \(X\) range and forces \(a\to0\) uniformly when
\(X\to0\), by swap. Above a compact punctured \(X\) range only finitely
many local clusters meet \(|a|\ge c/2\) near any one fiber, by
properness on that compact part of the radial cover, discrete fibers and
local normalization. Thus \(u_c\) is continuous subharmonic and vanishes
near zero. Its Riesz measure is the pushforward by \(X=1/b\) of
\(|d\arg a|/(2\pi)\) on \(|a|=c\). In a regular local parameter this is
the distributional Laplacian of \((\log|a|-\log c)_+\) divided by \(2\pi\);
integration against test functions transported under the projection gives
the sum on the base. Equivalently use local power charts. The isolated
critical points contribute no atoms by continuity, and constant-coordinate
components are ruled out by R2243 and the swap. Jensen at zero now gives
the weighted sum of \(\log^+(R|b|)\) over \(|a|=c\) averaged against
\(d\arg a\) with the sheet counts. Swap \(a,b\) to get (1).

For example, in NTH-01 take fixed \(c>0\), \(R=1/(2m)\), and average
the initial points over \(|b_*|=c\). Use every label with
\(|a_*|\ge 2m\). Those starts can be used uniformly in NTH-01: its proof
only needs \(p_s\gtrsim 1/\log s\) in the intermediate-stop argument,
which follows here from \(\log(|a_*|/m)\ge\log 2\). The upper height
bounds are uniform on this fixed circle, and the polar exceptions are
null. The argument then gives for either prescribed side window \(I\)
\[
 {\bf E}N_I\ \ge\ \frac{c_I}{\log(s/m)}
                       \frac1{2\pi}\int_0^{2\pi}u_c(Re^{i\phi})d\phi . \tag{2}
\]
Indeed \(\log(|a_*|/m)\ge\log^+(R|a_*|)\) for the retained labels and
the discarded terms on the right vanish. All counted successes occur
at the same terminal hit for that sampled starting fiber. Also the
mean in (2) dominates
\(\frac13\log^+(M(R/2)/c)\) by the Poisson bound at the inner half-circle
and \(u_c\ge0\). The use of a trace sum, instead of the maximum envelope,
is essential to (1). The lower bounds just obtained need not exceed
one after the price division, even though the mean diverges.

## NTH-03. A bounded rational test without any upper cutoff on the root

Take the original N142 targets \(B=B_{s,n}\) and \(H_1=2h_1/k\).
Here \(g_B\) is the Green function with pole at infinity on the unbounded
component of the complement of \(B\), zero on the filled compact.
For a fixed choice \(\lambda\ge\max(2,2(H_1+1))\) and \(K>2\lambda\),
every joint point with \(b\) in that exterior, \(|b|<1\), and \(|a|>0\)
satisfies
\[
       g_B(b)\ \le\
       \frac{\log r+C}{2\log s-C_\lambda}
       \left(\log(1+\lambda^2s^2/|a|^2)
                    -\log(1-\lambda^2/K^2)\right).                   \tag{3}
\]
Thus a high hit of size at least \(\gamma s\) can only lie over a region of Green
value \(O_{\gamma,\lambda}(\log r/\log s)\), meaning that its projection
has Green **value at most** this quantity. The bound covers arbitrarily
large unknown roots, including those never in the test cone. When
\(|a|/s\) and \(K\) are large there is the additional gain
\(O_\lambda((s/|a|)^2+K^{-2})\) in this bound.

In fact in \(0<|b|\le1\) outside \(B\), for \(|a|\le Ks\),
\[
                     |\Im a|/s\le H_1+o(1).                          \tag{4}
\]
This is deterministic. For \(|a|>m\) use the same two cases as (4)
of NTH-01: at \(|b|\le (1+e/2)\ell\) the full cone norm is bounded
by the target threshold, with \(|a-b|\gtrsim_e\ell\); for larger
\(|b|\) use R2243 and the smaller circle of the null series. For
\(|a|\le m\) the assertion is immediate. The boundary of \(B\) away
from 0 has the same estimate.

The rational function
\[
                    Q_s(a)=\frac{a^2}{a^2+\lambda^2s^2}
\]
has its two poles in the forbidden part of (4). Moreover \(|Q_s|\le1\)
for \(|a|\le Ks\), since \(\Re a^2\ge-(H_1+o(1))^2s^2\); elsewhere
\(|Q_s|\le(1-\lambda^2/K^2)^{-1}\) without using any field bound.
Consequently the envelope
\[
                 v(b)=\sup_{P:\ b(P)=b}\log |Q_s(a(P))|
\]
is subharmonic on the exterior restricted to \(|b|<1\), allowing
\(-\infty\) on empty fibers. This follows by the maximizing local
power-branch argument of N119, since \(|Q_s|\to0\) as \(a\to0\) and
the poles are excluded. On the outer circle \(|b|=1\), R2243 gives
\(v\le-2\log s+C_\lambda\).

The target contains a continuum from 0 to radius \(\ell\), and is
contained inside \(2\ell\). Its filled version has connected complement
and regular boundary. For instance the uniform annular hitting
argument of N143 at each boundary point gives boundary regularity by
continuity of the killed Green function at a nondegenerate continuum.
One has \(0\le g_B\le\log r+C\) on \(|b|=1\): the capacity is at
least \(c\ell\), seen by taking the lift to the continuum of uniform
radial measure on \([0,\ell]\). A Borel choice of a point at each
radius can be made using minimum angular argument in \([0,2\pi]\)
on each compact fiber; the sets where this minimum is at most a
specified value are compact projections. The logarithmic energy is
at most that of the uniform interval by the reverse triangle inequality.
The equilibrium representation or the exterior Green normalization
then gives the stated bound, using \(|b-\xi|\le1+2\ell\) on that circle.

Apply the maximum principle to
\(v+(2\log s-C_\lambda)g_B/(\log r+C)\) on the restricted exterior.
On its inner boundary use the uniform upper bound on \(v\) and zero
Green value, including at 0. This gives the upper bound
\(-\log(1-\lambda^2/K^2)\) everywhere. Since
\(v(b)\ge-\log(1+\lambda^2s^2/|a|^2)\) at a given root, (3) follows.

The original plane is necessary for (4); a free angular superposition
need not obey the same test. This localization does not exclude a
narrow or winding component above a small Green value. The reciprocal
formula (1) does not give a uniform lower count above the actual
level hits. Neither statement proves an incompatibility for N.
