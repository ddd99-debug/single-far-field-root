# N303. A growing high pair can be lifted to arbitrary finite heights with bounded separation

This uses both sign comparisons up to NNT42-4. In the one-sheet disk alternative of NNT42-1, suppose the physical height order $\limsup (\log s(t))/t$ is positive. Use signed coordinates $a=\rho+iz,\ q=-\rho+iz$ and $Z_h(q,a)=\sqrt{q-a}\,W_h(q,a)$ for the cosine part as in NNT42, with
\[
    V(q,a)=h^2+1/(4(q-a)^2),\qquad (Z_h)_{qa}=VZ_h,\quad h=\pm k/2.
\]
After reflecting both physical coordinates and interchanging signs if necessary, work with a growing disk for $h=k/2>0$. Constant phases from the weight can be fixed in common. On a pair of high roots write $M=(q_1+q_2)/2$, $\Delta=q_1-q_2$. There is no requirement of a bounded initial lattice separation.

**Conclusion.** From any sufficiently late record window as below choose a scale $s$ there, then a bound $D$ fixed for all subsequent motions, with $1\ll D=o(s)$ in the initial selection. There are genuine joint lifts of both roots simultaneously up to each arbitrarily large finite time $T$, along which $|\Re\Delta|,|\Im\Delta|\le D$,
\[
 \begin{split}
  P &= M+\beta\Delta^2/D=P_0+(1+i v)u+\varepsilon B_u,\qquad 0\le u\le T,\quad |v|\le1,\\
  |P_0|&\le C s,\qquad \Re P_0\ge c s,\qquad \varepsilon\sup_{u\le T}|B_u|\le e^{-T^2}.
 \end{split}                                                        \tag{1}
\]
Here $\beta>0$ is a fixed small constant, and $B$ is a chosen planar Brownian sample with a sufficiently small positive coefficient, e.g. $\varepsilon=e^{-T^6}$. The low slot stays in an outer disk-chart collar of depth $o_s(1)$, inside the genuine material. On the motion
\[
               \int_0^T(s+u)|a_P|^2\,du\le\eta_s,\qquad
                       \eta_s\to0 .                                  \tag{2}
\]
The low physical path differs in increments from $\int(1+iv)a_P\,du$ by at most $e^{-T^2}$. At late times as $u\to\infty$, uniformly with $s,D$ fixed, $\Delta$ tends to a **nonzero** member of $(\pi i/h)\mathbb Z$ up to $o(1)$, constant along each late segment. Its parity is fixed by the relative determinations at the chosen initial pair, even for the same determination. This is a family of finite paths, not the assertion of a particular infinite inverse branch.

## 1. Initial disk

Use a growing chart of NNT42-2 §3 and NNT42-3,4, at positive-slope records. Write $s$ for the large normalizing height there. For each fixed pair, on a smaller fixed parameter disk, $M/s\to Q$ nonconstant with $\Re Q>0$, $Q'\ne0$, both $q_i/s\to Q$, and $\Delta=o(s)$ uniformly. The graphs are simple, $\Re \Delta=o(1)$ by NNT42-4. On this disk
\[
 \sup_{c_0s\le|q|\le C_0s} |(Z_h)_q(q,a)|
        =o(s^{-1})\sqrt{s}\exp(h\Re M),                              \tag{3}
\]
for any fixed sufficiently small $c_0>0$ and sufficiently large $C_0$, by NNT42-1 (12). In using that formula one can replace the average of all roots by this pair average since all real parts differ by $o(1)$. The same estimate with $O(1/s)$ would suffice. On $|q|\ge c_0s$, the growth for either test sign is bounded by
\[
        \log(2+|Z|+|Z_q|)\le C s+C\sqrt{(1+\log s)|q|}
                                    +C\log(2+|q|).                  \tag{4}
\]
Indeed NNT42-2 (4) bounds the log anchor prices by $Cs$ along the entire low radial path, whose physical length is $O(1+\log s)$ as in that note. Launch at a fixed large $q$ circle using the ordinary fixed low start there and the $O(\sqrt{|q|})$ log bound from the actual compact source at that start. Use the bounded coefficient rectangular estimate on those two paths, with a $q$ buffer for Cauchy. The double Volterra series costs $\exp(C\sqrt{(1+\log s)|q|})$. Finite turns and compact joins are included. The constants in (4) are independent of the choice of the remote outer cutoff in (3).

Take $D\to\infty$ dominating $1+\sup|\Delta|$ on this disk by a factor tending to infinity, still with $D/s\to0$. Take $\beta=1/20$. Then $P/s\to Q$ locally uniformly and with derivatives, so a disk of radius $cs$ with a regular inverse from this chart can be used for $P_0$, shrinking $c$ if needed. The signs in
\[
      Z_h(q_j,a)=\epsilon_j\sqrt{q_j-a}\,(\exp(h(q_j+a))+S_h(q_j,a))
                                                                    \tag{5}
\]
have a fixed ratio on the chart. Here $S_h$ is the entire physical sine correction, $|\log(2+|S_h|)|\le C(1+\sqrt{|q|})$ for bounded $a$ and large $q$. The same signs work for the other entry. The square roots are coherent in a right half-plane. On any path keeping both high slots there these signs have fixed ratio, since the same low motion transports the common odd determination. Isolated crossings with the half-sum zero set do not change the analytic continuation of an identity.

## 2. The area budget

Take the normalization of the ordered distinct-root pair over the low annulus, using separate elements of the reduced correspondence; its degree in the low slot is at most $d(d-1)$. Select the component reached from the chart. The holomorphic projection $P$ is not constant. Sample $P_0$ uniformly in the indicated disk, $v$ uniformly in $[-1,1]$, and the process in (1) with independent noise. Stop if $|\Re\Delta|$ or $|\Im\Delta|$ reaches $D$, or the noise exceeds $e^{-T^2}$, or at $T$, taking $T$ sufficiently large compared with $s,D$. Until this stop
\[
     \Re q_j\ge c'(s+u),\qquad |q_j|\le C'(s+u) .                    \tag{6}
\]
Hence the low depth tends uniformly to zero as the initial $s$ increases by compact-fiber control, or by the upper power of NNT42-1. We can work inside the material since $L$ is compactly inside by the opening argument of N301, which does not use $d=2$. The inner edge of the chosen annulus is inaccessible.

Almost surely the lift persists to the stop. To see this, absolute continuity on any fixed finite time interval permits ordinary planar Brownian projection, irrespective of the cost of the change of law. Critical values of each projection and isolated collisions are polar. At a premature exit the low physical coordinate has bounded clock and a limit, since a bounded time-changed Brownian motion cannot run for infinite clock on the relevant final interval. Both high positions are bounded on that interval and likewise have limits. An interior low limit is covered by properness and the local normalized finite projection. At a low limit on $L$ the two high positions are ordinary and distinct a.s., by polarity also for the difference of the two germs. Over the low motion on its final approach the two branches now give precisely NRS-2,3 at singular interior material positions, impossible by NRS-4. Equivalently restart at ordinary charts on the low Brownian motion. If it hits $L$ it has run to its true killing time in this projection and these are two distinct ordinary common-future lifts. The finite directed pair surface and countable restarts make this application independent of choices. This reasoning is the reason for using a pair and a nonzero noise.

The integral of $|a_P|^2$ in projected area, summed over all these inverse elements subject to (6) and the low collar restriction, is $o_s(1)$. Indeed by change of variables it is at most $d(d-1)$ times the physical area of the shrinking **open** collar. This tends to zero for every compact $L$, even if $L$ itself has positive area. For the expectation of (2), at each time dominate the selected lift by the sum over the entire relevant fiber of this nonnegative function. Condition on the Brownian displacement for that time and retain the noise bound. The density of $P$ from $P_0,v$ is at most $C/(s(s+u))$ by the disk density and the transverse spread of length $2u$. For fixed $P$ the possible $u$ lie in an interval of length $Cs$ by real projection. Integration proves the expectation bound $o_s(1)$ independent of $T$. We may require (2) with probability tending to one as $s$ increases. The increment assertion for $a$ follows from the stopped isometry and maximal inequality using this same expectation and tiny noise. None of these bounds is a pointwise claim on the valence in $P$.

## 3. Damping in the record clock

Set $\widehat P=P_0+(1+i v)u$, $b(u)=\max_{0\le r\le u}|\Im\Delta(r)|$,
\[
 R(u)=\Re\widehat P+\beta b(u)^2/D,\qquad U(u)=\sqrt{s+u}\,e^{h R(u)},\qquad A(u)=|a_P|.
\]
Thus $dR\ge du$ as continuous measures. At each time
\[
 \min_j \Re q_j\le R+e^{-T^2},
\quad
 \max_j\Re q_j= \Re P+\beta((\Im\Delta)^2-(\Re\Delta)^2)/D+
                                                 |\Re\Delta|/2.       \tag{7}
\]
Let $\mathcal B$ be a closed rectangle in $\Re q\ge c_0 s$ with upper real and absolute imaginary limits $C_2(s+T)$, containing both roots and $\widehat P$ with ample margin. Put
\[
 W_u(q)=\exp\{-|q-\widehat P|/D-\kappa(|q-\widehat P|-Ls)_+\},
 \qquad N(u)=\sup_{\mathcal B} W_u(q)|(Z_h)_q(q,a(u))| .
\]
Take $\sqrt2\kappa<h/8$ with $\kappa>0$ fixed, and $L$ large fixed. By (3) and (4) the initial $DN(0)/U(0)=o(1)$ uniformly. Indeed $R(0)\ge\Re M(0)$, and for $|q-\widehat P(0)|>2Ls$ the last weight dominates (4) by taking $L$ large, while (3) handles the rest. Both roots are within $2D$ of $\widehat P$, so $W$ is bounded below on the connecting disk. Start at the root of smaller real part, use (5), (7), and integrate first to $\widehat P$, then on a straight radius from it. Since the integral of the reciprocal weight along such a radius costs at most $D$ times its terminal value,
\[
                 \sup_{\mathcal B} W_u |Z_h|\le C(U+D N).             \tag{8}
\]

Along the lift, for any fixed test $q$, $d(Z_h)_q=V Z_h\,da$. We can work on samples where the stochastic part integrated from time zero is uniformly $\le e^{-T^2}$ in the rectangle, also for the other test sign. In fact use a finite angular strip of the $q$ cover with $c_0s/2\le |q|\le C_3(s+T)$, covering the rectangle with margins of several full turns. Stop additionally at $\int(s+u)A^2=2\eta_s$ and before the unweighted sup of the derivatives for either sign on the strip exceeds $\exp(T^3)$. On this stopped range (5), (6) and paths of length $O(s+T)$ bound $|Z|$ by $\exp(2T^3)$ for either sign. Isometry for $\varepsilon V Z a_P\,dB$ and its test derivative, the maximal inequality and integration in test arclength on the strip perimeter give the stated error with probability tending to one as $T\to\infty$. Indeed the derivative integrand uses $V_q Z+V Z_q$, the one-dimensional first Sobolev norm controls the perimeter sup with at worst polynomial losses, and the maximum principle controls interior values. The integrals are holomorphic in the test by localization, or by the original differential and subtraction of the drift. The unweighted integral equation from zero and the same finite paths bound the derivative sup by Gronwall with exponent cost $C(s+T)\int_0^T A=O_s(T\sqrt{\log(2+T)})$ using (2). The forcing has log cost $O_s(1+T)$ for either sign. Thus on the good samples the sup stop is not reached. This uses transport of the low sign along the motion, not continuation through $L$.

Moving the weights costs at most $\exp((h/4)(u-r))$ from $r$ to $u\ge r$ for $D$ large. Integrating the differential, using (8) and absorbing the noise at the initial end, bounds $n=DN/U$ by the nonnegative solution $y$ of
\[
       dy=-c y\,dR+C D A(1+y)\,du,\qquad y(0)=o(1),\qquad c=h/2 .
                                                                    \tag{9}
\]
Indeed Duhamel for this scalar equation has kernel $e^{-c(R(u)-R(r))}$ dominating the kernel obtained above, so compare by iteration. Take a deterministic small upper bound for the initial and noise terms. With $J=\log(1+y)-y/(1+y)$, $z_0=y/(1+y)$, the continuous bounded-variation chain rule gives
\[
 dJ\le -(c/2)z_0^2\,dR+C D^2 A^2\,du,\qquad
 \sup J+\int z_0^2\,dR+\operatorname{Var}_+(J)
       \le C\big(o(1)+D^2\eta_s/s\big)=o(D).                         \tag{10}
\]
In particular at most $o(D)$ points separated by a fixed positive distance in $R$ can have $y$ exceeding any fixed small threshold. In disjoint preceding $R$ intervals of a fixed small length either $y$ stays above half the threshold or $J$ has a definite positive variation. At most one initial interval can be incomplete.

## 4. Integer crossings and the stop

By (5), (6), (7), (8) and (10),
\[
  |\Re\Delta|/2-\beta(\Re\Delta)^2/D
   \le \beta(b^2-(\Im\Delta)^2)/D+O(1)+o(D).
\]
The true growing exponential dominates the sine error uniformly here. Since $\beta=1/20$, $|\Re\Delta|$ cannot reach $D$. At any first record $|\Im\Delta|=b$, the larger plane in (5) costs at least $c U$, since $|\Re\Delta|\le D$. If $y$ is below a fixed sufficiently small threshold, the oscillation of $Z_h$ between the roots is at most $C y U$ by integrating its derivative. The ratio of square roots tends uniformly to one as $D/s\to0$, and the sine error relative to the growing exponential tends uniformly to zero. It follows by division in (5) that at each such record
\[
             \operatorname{dist}(h\Im\Delta,\pi\mathbb Z)<\pi/4 .
\]
This applies regardless of the parity of the signs. If $|\Im\Delta|$ reached $D$, all the levels between $D/2$ and $D$ for which $h b$ is an odd multiple of $\pi/2$ would have a first record, since the initial separation is $o(D)$. These records are separated in $R$ by at least $\beta\pi/h$, by the quadratic penalty. Thus $\gtrsim D$ values of $y$ exceed the fixed threshold at separated times, contrary to (10). This proves (1)–(2) on the good samples up to any $T$ large compared to the fixed initial data.

Finally, at fixed $s,D$, $y\to0$ uniformly on late segments of these finite paths. From (9) start at $u/2$, where $y$ is bounded by (10) with constants depending on $s,D$. On $[u/2,u]$ one has $\int_r^u A\le C\sqrt{(u-r)/u}$ by (2). Use the resulting damped kernel in (9) to obtain $y(u)=O_{s,D}(u^{-1/2})$. Now $R-\Re M$ is bounded by a constant depending on $D$, even off records, so division in (5) gives the uniform lattice conclusion and its parity on the connected late segment. The zero lattice member is excluded for equal signs: on any fixed disk about the first root the normalized scalar test differs from $1-e^{h(q-q_1)}$ by $o(1)$ by the same derivative bound and (5). The scalar zero near zero displacement is unique and simple. Two reduced roots cannot lie there. This proves the conclusion without assuming a spacing bound on a record sequence.

The argument does not exclude a late path of bounded spacing. Its decaying sign and the relative determination still matter.
