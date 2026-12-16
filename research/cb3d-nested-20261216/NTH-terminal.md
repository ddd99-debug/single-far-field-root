# NTH. A projected terminal distribution from a single real start

In the physical puncture alternative of R2243 and NRS-9, use the notation,
cone, full norm \(J\), compact targets \(B_{s,n}\), and fast scales \(s=L(r)\),
\(\ell=1/r\), of N142. The power-probability gap of N143 on a shorter cone
does not suffice to control the height **at** the common terminal point.
Here the original full cone is retained. No second high lift or finite
order is assumed.

Fix \(0<e<1/2,\ 0<h_0<h_1<1\) as there, put
\[
          m=(1+2e)\ell,\qquad H(v)=2v/k,\quad H_1=2h_1/k ,
\]
choose \(D>0\) and take the outer parameter \(K>\sqrt{D^2+(H_1+1)^2}+2\).
Start on any regular point of the projected joint curve with
\[
        |b_*|\ge 2\ell,\qquad c_0\le |a_*|=o(s),\qquad c_0>0
\]
and set
\[
          p_s=\frac{\log(|a_*|/m)}{\log(s/m)} .
\]
The start can be a fixed regular point of a real physical germ. Let \(n\)
be uniform among the integers in \([h_0s,h_1s]\), independent of a single
planar Brownian motion from \(b_*\). Let \(\tau\) be the first hit of
\(B_{s,n}\). Lift this path from the chosen germ. Call it successful if
before and at \(\tau\) its first coordinate stays in
\[
        |a|>m,\qquad |\Re a|<Ds,\quad |\Im a|<(H_1+1)s ,
\]
and the N142 uniform amplitude conclusion holds at the terminal point.
For definiteness the last condition can be taken to mean that some sign
has \(|G_\sigma|/\exp n\) within \(\epsilon_s\) of 1 throughout the whole
cone and all the pairwise complex ratios for this sign are within
\(\epsilon_s\) of 1, for a deterministic \(\epsilon_s\downarrow0\) chosen
sufficiently slowly in the proof. We may require also
\(\sum_q q\|H_\sigma\|_q/\exp n\le\epsilon_s\) for both signs.

For every bounded continuous test \(f\) on the compact range of the
rescaled successful endpoints, with arbitrary continuous bounded
extension if needed,
\[
 \frac{{\bf E}\big[{\bf1}_{\rm success}
                   f(n/s,a_\tau/s)\big]}{p_s}
 \ \longrightarrow\
 \frac1{h_1-h_0}\int_{h_0}^{h_1}
    {\bf E}_0\!\left[{\bf1}_{\mathrm{horizontal}}
                         f(v,Z_{\theta(v)})\right]dv .               \tag{1}
\]
Here \(Z\) is ordinary planar Brownian motion and \(\theta(v)\) its exit
from the rectangle \(|\Re Z|<D,\ |\Im Z|<H(v)\). Only exits through its
two horizontal sides are included on the right. In particular every
fixed open window on either side gives a positive multiple of \(p_s\)
of terminal probability. These hits have the stated sign and coherence
properties simultaneously for **all** first heights over that same \(b\)
in the N142 cone, on their own determinations. The coefficient-one plane
gives the exact test there.

The estimate is uniform for the specified ranges in the sequential
sense, including when \(p_s\to0\). Increasing \(D\) and \(K\) through
fixed values gives the horizontal strip law. If desired these constants
can tend to infinity slowly by diagonalization, which changes the
targets with the specified sequence of cones.

## 1. A low cost at the first intermediate upward hit

Fix \(0<\alpha<1/2\), \(T=s^\alpha\). When \(|a_*|<T\), stop first on
\(|a|=m\), \(|a|=T\), or the first hit of \(B_{s,j_0}\) for
\(j_0=\lfloor h_0s/3\rfloor\). The chance that the target comes before
or at the two radius stops is \(O(s^{-c})\) for some \(c>0\).
This is the estimate needed to restart N142 on a rare event, without
conditioning its small errors on that event.

As in N142 and N143, the lifted coordinates are holomorphic local
martingales. Up to a finite base hit there is almost surely no loss of
the lift in the band: use the time-changed Brownian motion of \(a\),
boundedness, polarity of the missing points and critical values, and
compact normalization on compact coordinate sets with nonzero entries.
These stops are finite by recurrence of \(b\) and the continuum inside
the target. The first-height clock, extended independently after a stop
when necessary, is ordinary planar Brownian motion. In particular this
assertion requires no bound on the pointwise inverse derivatives.

Work during portions with \(|b|<b_c=(1+e/2)\ell\). On the full double
cone \(\mathcal A=\{(1+e)\ell<|t|<Ks\}\) write
\(w(t)=\exp(-|t|/T)\), \(H_\sigma=\partial_t G_\sigma\), and use
ordinary unnormalized area fourth norms. The following primitive estimate
holds uniformly for all \(m\le |a|\le T\):
\[
    \|w(Q-Q(a))\|_4\le C T\|w\partial_tQ\|_4 .                        \tag{2}
\]
For \(|t|\le 2T\) the right side before the area norm is
\(C T^{1/2}\|w\partial_tQ\|_4\) by N140 (3) rescaled, with an inner
radius that may shrink. Explicitly, integrate along radial paths out
to radius \(T\) and an angular arc there, using the area-mean bound
by the inverse square root of the distance to the two rims on the
truncated cone with outer radius \(2T\). The integrable cost is
\(O(T^{1/2})\), independent of the inner radius. This bounds the
contribution from the starting part of every path, since
\(\|w\|_4=O(T^{1/2})\). For the radial remainder from \(T\) to \(r>T\),
write \(u\) for the inner integration variable. Absorb the polar
Jacobian by multiplying by \(r^{1/4}\). For \(u\ge T\),
\[
 (r/u)^{1/4} e^{-(r-u)/T}
                \le (1+(r-u)/T)^{1/4}e^{-(r-u)/T}.
\]
The resulting one-sided convolution on each ray costs \(O(T)\) in
fourth norm by its integral, proving (2).

At each time of these portions the real root identity gives
\(G_\sigma(a,b)=-\sqrt{a-b}\exp(\sigma ik(a+b)/2)\), with magnitude
at most \(\exp(C T)\). The true axial equation on the cone gives
\[
 dH_\sigma=V G_\sigma\,db,\qquad
 V=-k^2/4+1/(4(t-b)^2),\qquad |V|\le C_e\ell^{-2}.
\]
Consequently, for some constant \(C_1\) independent of the path, putting
\(F=(\exp(C_1T)+\|w H_\sigma\|_4^4)^{1/4}\),
\[
                 \|w V G_\sigma\|_4\le C_e\ell^{-2} T F .
\]
The log energy identity now bounds the drift of \(\log F\) above by
\(C_e\ell^{-4}T^2\,du\) and the bracket of its real martingale part
by the same expression, where \(u\) is the base Brownian clock.
Indeed the fourth-power drift is at most
\(C\|wH_\sigma\|_4^2\|wVG_\sigma\|_4^2\,du\); the martingale size
is at most \(C\|wH_\sigma\|_4^3\|wVG_\sigma\|_4\). Divide by \(F^4\)
and use the favorable log correction. Localization inside regular
charts followed by integration is legitimate by normal convergence of
the full expansions on compact coordinate ranges and analytic
coefficients. A change of the common square-root choice does not affect
the norms.

The expected time before the target spent in \(|b|<b_c\) is at most
\(C\ell^2\). In fact start the occupation calculation at the first
entrance into the disk; by N143 §1 the killed Green upper bound there
is \(C(1+\log^+(\ell/|x-y|))\) for a continuum reaching modulus
\(\ell\), and its area integral is \(O(\ell^2)\). Thus the expected
total upper drift and expected bracket during the portions in question
are \(O_e(T^2\ell^{-2})=s^{2\alpha+o(1)}\).

At the beginning of each open excursion \(|b|<b_c\), \(\log F=o(s)\)
uniformly by the outer estimate N142 (2), also for \(H_\sigma\) since
\(|t-b|\gtrsim_e \ell\) there and all conversion factors are polynomial
in \(s\). No count of the excursions is required. Indeed integrate the
martingale coefficients with the indicator of this disk, and on any one
excursion use twice the global maximum of the resulting absolute
martingale plus the total upper drift. This inequality holds
simultaneously on the open excursion intervals by continuity, first
on rational subintervals compactly contained in them. Markov's
inequality and the martingale maximal estimate give, outside a set of
probability \(O(s^{-c})\), a uniform upper bound \(o(s)\) for
\(\log F\) on these portions. For example use the additional threshold
\(s^\gamma\) with \(2\alpha<\gamma<1\).

Removing the weight costs at most \(Ks/T=o(s)\) in logarithm.
Oscillation on the full cone by N140 (3), anchored at \(a\), and
\(W_\sigma=\sqrt{t-b}H_\sigma\) give \(\log^+J=o(s)\) on the same
portions, including the stopped endpoints in the disk. The powers from
the area norm, the annular sum and the inner radius remain polynomial.
The first target is strictly inside this disk, and there \(J\ge e^{j_0}\).
This contradiction proves the probability estimate.

## 2. Conditional restart and the scale of the price

If \(|a_*|<T\), the Brownian annulus formula in the first-height clock
and §1 show that the probability of reaching \(T\) before \(m\) and
strictly before the earlier target is
\[
   \frac{\log(|a_*|/m)}{\log(T/m)}+O(s^{-c}).                         \tag{3}
\]
The error is \(o(p_s)\), since \(p_s\gtrsim1/\log s\). Outside the
exceptional event, failed lower stops cannot contribute to the success
in (1). The restart at \(|a|=T\) is independent of the uniform choice
of \(n\); specifically the event and the position of this first stop
do not use \(n\). If \(|a_*|\ge T\), simply take the starting point
itself as the restart. In this case it is exterior to the earlier
target by \(|b_*|\ge 2\ell\).

In either case the subsequent conclusions of N142 hold with error
probability \(o(1)\), uniformly conditionally on this restart and its
entire preceding path (the random choice of the level has not been
revealed). Although the statement there used a fixed start, the proof
is uniform for a start outside \(B_{s,j_0}\). The Brownian motion first
hits \(B_{s,j_0}\) by recurrence. The estimates after this hit, by N142
§§2–3 or N143 §1, depend only on the bound on its position, not on the
preceding motion. Those estimates apply to the full cone with \(K\)
fixed. Choose the deterministic tolerance \(\epsilon_s\downarrow0\)
slowly for these uniform probability bounds. In particular this
application incurs \(o(p_s)\) in the original probability when (3)
was needed; for larger starting heights \(p_s\) is bounded below.
There is no unproved division of an unconditional \(o(1)\) error by the
small price in (3).

## 3. Terminal Brownian law

Write \(a_0\) for the restarting height. It satisfies
\(T\le |a_0|=o(s)\). Until the terminal hit, and inside the chosen
rectangle above the lower radius, both physical signs give
\[
                  |\Im a|/s\le H(n/s)+o(1).                         \tag{4}
\]
In the cap \(|b|<\ell^{3/4}\) this follows from \(J\le\exp n\)
and the plane modulus provided \(|a-b|\) is bounded below by a fixed
multiple of \(\ell\). When \(|b|\le b_c\) this is automatic. For
\(|b|\ge b_c\), first take \(|b|\le B\) for any fixed sufficiently large
\(B\). R2243 (N2) with \(|1/b|\le r/(1+e/2), |1/a|\le r/(1+2e)\)
and Cauchy at \(r/(1+e/8)\) bounds the *unweighted* scattered entries by
\(\exp(o(s))\), exactly as in N142 (2) but allowing this larger fixed
upper radius. Here \(\sqrt{|ab|}=O(\sqrt{s})\); this avoids any issue
at \(a=b\). For \(|b|\ge B\) the height \(a\) is uniformly bounded by
R2243, since escaping heights force \(b\to0\). This proves (4) with
a deterministic uniform error. On a successful terminal hit, (1) of
N142 gives equality in (4) up to \(o(1)\) in the sense of absolute
difference, and in particular the height lies on a specified side up
to that error.

For completeness, begin the rescaled first-height Brownian comparison
with a circle of fixed small radius \(\rho<\min(D,H(h_0))/4\).
Starting at \(a_0/s\), the chance of reaching \(\rho\) before the lower
disk of radius \(m/s\) is
\[
                       \frac{\log(|a_0|/m)}{\log(\rho s/m)} .         \tag{5}
\]
This calculation uses the extended Brownian motion. An earlier
terminal hit outside the lower disk and inside this circle is excluded
by the uniform terminal conclusion except with \(o(1)\) conditional
probability. The probability of returning to the lower disk after
reaching \(\rho\) and before leaving a fixed disk containing the
rectangle is \(O_\rho(1/\log(s/m))\).

From a point on the \(\rho\)-circle compare the first hits of the lines
\(|\Im Z|=H(n/s)\pm\eta\) for fixed \(\eta>0\) small and the vertical
sides \(|\Re Z|=D\). By (4), earlier than a vertical stop the path must
have hit the target by the outer imaginary line. On the good event it
cannot have hit it before the inner line. As \(\eta\downarrow0\) the
two first hits converge to the same Brownian time and point almost
surely by continuity and immediate crossing at first passage. A corner
has probability zero. This comparison also holds with the independent
levels converging in law to the continuous uniform variable, for
example couple them by one uniform random number and use continuity of
the first-passage comparison at its limiting line. These statements
are uniform for starting positions on the small circle by compactness
and translation of the same Brownian paths. Now send \(\rho\) to zero,
using the same continuity for the starting position. This gives the
rectangle law on the right of (1), multiplied by the price (5).
When a restart was used, multiplying by (3) cancels \(\log(T/m)\);
otherwise \(a_0=a_*\). In both cases the price after division by
\(p_s\) tends to one. This proves (1).

## 4. Consequences independent of a second lift

First, for every prescribed nonempty bounded open interval \(I\) on
the rescaled real axis and either prescribed sign on the horizontal
side, with \(D\) large enough the terminal hit occupies that window
with probability at least \(c_I p_s\). Indeed the Brownian exit from
the rectangle has positive probability on every open side subinterval,
by a path tube ending through the specified subinterval. The sign
\(\sigma\) in the actual N142 amplitude is opposite to the sign of
this horizontal side.

For an application to growth, let
\[
          R_s=\frac{\log s}{\log M(r/2)+\log r}.
\]
By N119 and monotonicity, \(M(r/2)=o(s)\). To check this choose a normal
radius in \([r/2,r/(1+e/4)]\), possible since the logarithmic exceptional
set has finite length. There \(M\le C L(r/(1+e/8))=o(s)\).
Approach a maximizing height at \(r/2\) by regular points with
\(|b_*|\ge 2\ell\), as in N143. The resulting \(p_s\) is comparable
to \(1/R_s\). The probability of reaching \(|b|=1/v\) before the
target is at most \(C(r/v)^\gamma\) for \(v\ge8r\), by the annular
winding estimate in N143 §3. Consequently for each fixed \(A>0\)
there are constants \(C_A,P>0\) for which
\[
         M\big(C_A r(1+R_s)^P\big)\ \ge\ A s .                        \tag{6}
\]
Indeed choose the window \(I\subset(A,A+1)\), make the last
probability smaller than \(c_I p_s/2\), and use the same subharmonic
maximum principle as in N143 §3. The points realizing the directed
window and either desired sign occur already for
\[
  1/\big(C_A r(1+R_s)^P\big)\le |b|\le(1+e/4)\ell.
\]
This reaches a caller-specified linear multiple, rather than a
sublinear power. The constant \(C_A\) can depend on that multiple;
there is no uniform assertion as \(A\to\infty\).

Second, take any finite list of distinct regular lifted roots in the
same initial \(b\)-fiber satisfying the uniform start bounds, with
\(\max_j |a_{j,*}|=o(s)\). The list may depend on \(s\). Over the
**same** Brownian path and the same random target, let \(N_I\) count
its successful lifts in a specified open side window. Then
\[
        {\bf E}N_I\ge c_I\sum_j
                     \frac{\log(|a_{j,*}|/m)}{\log(s/m)} .           \tag{7}
\]
The estimate follows from uniformity and addition of the individual
success probabilities, without asserting independence or requiring
that the earlier high excursions overlap. The counted heights are at
the common terminal point, on the common good amplitude test, and
remain distinct on the normalization by path uniqueness and polarity.
Equation (7) does not force the right side to exceed one.

## Remaining issue

The full projected law allows harmonic measure concentrated on very
small portions of the target for a given physical start. The original
assumptions do not supply a list with large right side in (7). The
multiplicative cost in (6) still permits growth on thin tracts. In
particular no sign or moment inconsistency on the original two real
walls has been obtained. An additional incident density changes the
physical root amplitude used in §1, (4), and the N142 terminal test;
the argument has not replaced the prescribed pure plane by such a
density.
