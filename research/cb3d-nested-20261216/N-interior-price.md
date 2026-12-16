# N416. A strict internal pressure maximum is necessary on every simultaneous nonlattice interval

Use the divergent finite expanding case and a retained word and common final band as in NHI50-4–7. For **each** pair of high leaves on a low subword $x_0,\ldots,x_m$, $m\ge1$, consider their two low parents $x_0,x_m$. Suppose the pair is nonlattice in the sense
\[
          |(-1)^m\exp(2\kappa(x_0-x_m))-1|\ge e^{-o(n)}
\]
at the start of the band, with $\kappa=2h$ in the rotated convention. Use the same sign conventions as in N404. Write $M_i$ for N414's short **opposite** cosine price at that start and set
\[
       \ell_i=\frac1n\log M_i,\qquad
       b_i=\frac1n\log\frac1{1-|X_i|^2}.
\]
Here $X_i$ is the input disk position. On each fixed word, $b_0\ge b_1\ge\cdots\ge b_m\ge c_*>0$ by strict expansion and the lower pressure bounds, for a constant independent of the fixed word length at sufficiently large $n$. Then on retained sequences off negligible normalized errors,
\[
 \boxed{\displaystyle
 \max(\ell_0,\ell_m,0)\ \le\
                 \max_{0<i<m}(\ell_i-b_{i+1})+o(1).}                    \tag{1}
\]
For $m=1$ the configuration is impossible. In particular some **strictly intermediate** low point has price exponentially larger than either high parent. Necessarily $b_m\le1+o(1)$, using the instantaneous pressure bound. These conclusions use the current actual profiles even if a previous large record was completely lost. All little-oh assertions are in the sense of excluding each fixed violation on positive normalized mass; one can equivalently work on a diagonal sequence of the required fixed tolerances. They apply simultaneously to any fixed number of the indicated intervals.

## 1. A sharp upper bound on remaining physical clocks

For any fixed $\delta>0$ small and $D>2$ fixed, at a low node put $b_i'=\min(b_i,D)$. Off events of finite integrated probability, each node travels at most $e^{-n(b_i'-\delta)}$ in physical distance during the band and the square root of its physical clock is bounded by the same amount.

Here is a proof uniform for the stopping positions in question. For the ordinary marginal disk motion before exit, use first hits of
$\log(1/(1-|X|^2))=q n$
on a finite grid with mesh less than $\delta/8$ between a small positive value and $D$. For a motion from a compact disk start and $q$ in that range, the clock
$\mathcal T=\int (1-|X|^2)^{-2}ds$
at such a hit is $\le C_D n$ off an exponentially small exception. In fact for Brownian components of variance $ds$ the log has drift $2\,d\mathcal T$ and martingale bracket at most $4\,d\mathcal T$. Stop first at the proposed clock bound or the level and use the exponential martingale inequality. For $p$ one of two separated fixed points of $L$, the holomorphic univalent function $1/(\psi-p)$ on the disk has logarithmic derivative of its derivative bounded by $C/(1-|X|^2)$ by univalent distortion. Its log derivative modulus thus has martingale bracket $\le C\mathcal T$ and absolute difference from its initial value at the grid hit is $\le\delta n/16$ off an exponentially small exception. Use $|\psi-p|$ bounded above on the collar to get $|\psi'|\le C e^{\delta n/16}$ there. By conformal radius comparison the physical distance to $L$ is $\le C e^{-qn+\delta n/16}$. For example apply Schwarz–Pick to the inverse chart on the disk about that position free of $L$.

By a planar annular escape estimate for a fixed nondegenerate continuum, the subsequent physical displacement before hitting $L$ exceeds $e^{-qn+\delta n/4}$ with exponentially small probability. The chance to remain inside such a disk for time $e^{-2qn+\delta n}$ is likewise exponentially small by Brownian scaling. Stop at any earlier termination; a completed ordinary marginal only increases these upper bounds. Select the grid hit just below the observed level, which has already occurred before the band start. A bounded factor for differences from the start is harmless. Sum over the finite expected launches as in NHI50-1. This proof also controls future motion if the disk again retreats after reaching the chosen grid level.

## 2. Use the correct price separately at each node

Set $d_i=b'_{\min(i+1,m)}$. We establish
\[
         \max(0,\ell_0,\ell_m)
                \le D_*+o(1),\qquad
            D_*=\max_{0\le i\le m}(\ell_i-d_i).                    \tag{2}
\]
Here $D_*$ uses **all** nodes including the endpoints. The cost $d_i$ charges vertex $i$ at the shallowest of its own clock depth and those of its neighbors: in N414 (3) an increment in $x_{i+1}$ can be multiplied by a price from $x_i$. It would be incorrect to replace $d_i$ by $b_i'$ without another estimate. As $d_i\ge c_*$ after decreasing the constant, (2) implies (1); an index with $d_i=D$ cannot maximize the right side since $\ell_i\le1+o(1)$ and $D>2$.

Suppose (2) fails by at least $\tau>0$, along a sequence of positive normalized mass. Put $H=e^{n\max(0,\ell_0,\ell_m)}\ge1$. Take a fixed slack $\delta$ arbitrarily small relative to $\min(\tau,c_*)$, also small in comparison with the strong comparison exponent of NHI50-6. Up to enlarged prices $M_i(s)\le e^{\delta n}(M_i+H)$, the maximal martingale estimates with N414 (2),(3) and §1 give, with $\tau_1>0$ depending only on $\tau,c_*$, all the following bounds with errors at most
\[
                                 H e^{-\tau_1 n}.                   \tag{3}
\]
* At each node the increment of its weighted cosine at every **fixed** exterior test, less the free anchor increment, has this bound. Test simultaneously on the entire short annulus and the required high rings.
* On each low edge the sum of the two anchor increments with the appropriate factors has this bound.

Indeed the bracket square root for each subtracted derivative integral is at most
\[
 C e^{4\delta n}\max_i (M_i+H)e^{-n d_i}
                    \le C H e^{(4\delta-\min(\tau,c_*))n}
\]
using N414 with suitably small slack. Use the maximal squared inequality and integrate in area over the enlarged testing region of area $O(n^2)$, with the interior disk bound as in NHI50-6. To include the short annulus use the exterior formula of N414 also on a slightly smaller fixed inner modulus, for instance $9/10$: the terminal part stays inside $1/3$ and the earlier exterior estimate on a fixed separated connector is unchanged. Alternatively bound the subtracted derivative in the test variable on the short circle by the mixed equation, integrate the maximal estimate in test arclength and use the anchor. The increments of the low entire terms, including the weights, cost $\le C e^{-(c_*-\delta-C\lambda_0)n}$ by the actual separations. Thus the true edge equations give the second bound. All tests can be stopped at the clock and price caps. The initial random denominators $H,M_i$ and depths are known at the band start; condition there for the stopped square estimates, before testing subsequent success. Equivalently use finite grids of the exponents with slack. No probability is conditional on the final high excursion.

At the first high parent its moving anchor differs, up to (3), from the value forced by the current actual high argument with the low coordinate frozen. The frozen weighted cosine there costs at most $e^{\delta n/3}H$ by N414 (1) with remainder allowance $\delta/6$, using the Laurent coefficient bound and polynomial growth of every fixed Laurent order.
The moving weak plane decays exponentially and its sine costs $e^{o(n)}$ there. The resulting anchor increment has modulus at most $C e^{\delta n/3}H$, and hence all anchor increments have that bound with a fixed larger constant by the low equations. The short tests therefore cannot reach their enlarged price thresholds. This removes the price stopping on retained paths. In this argument the comparison is only inside the strong band, where the signs and high half-plane remain fixed.

## 3. Testing the frozen cost

Chaining the second estimate of §2 and applying the first at both actual high arguments gives the comparison (7) of NHI50-6 with error $\le H e^{-\tau_2 n}$ for some fixed $\tau_2>0$. Indeed changes of the low arguments in the sine cost $e^{o(n)}$ times the physical displacement, and the weak planes can be dropped. Use the frozen **actual cosine** at each end with its corresponding sign; the anchor increments begin at zero, so there is no need for arbitrary additive constants. The strong comparison (8) there holds with a fixed exponential saving and $\theta^2=(-1)^m$. Hence the displacement parameter $\Delta$ of N404 satisfies $|\Delta|\ge e^{-o(n)}$ by the assumed nonlattice bound.

Choose the upper radius and lower radius of the exterior rings as required in N404 and take the positive slack $\delta$ in §2 sufficiently small for its tolerance at the fixed saving. By N414 (1) each signed frozen cosine term on these high rings and its short tests has a Laurent part plus a remainder bounded by $e^{\delta n}$. Denote the two Laurent parts including the comparison multipliers by $P,Q$, and use $B$ of N406 (maximum nonconstant coefficients and constant difference). At the **initial actual high zeros**, the weak weighted cosine itself has modulus at most $e^{o(n)}$ by the actual plane and sine. Thus each separate constant coefficient is bounded by
\[
             e^{o(n)}(B+e^{\delta n}).
\]
The degree is fixed once $\delta$ has been fixed. By going back to the short tests in (1) of N414, including the correct argument translations, this gives
\[
                     H\le e^{o(n)}(B+e^{\delta n}).
\]
Consequently the weak comparison error is allowed by N406 (3). Its conclusion and the exponential version of N404 in NHI50-3 give $|x_0-x_m|\le e^{-c n}$ on the selected sequence. This contradicts NHI50-3 §2. The choices can be made in this order: fix the gap $\tau$, clock scale $c_*$, and strong comparison and geometry first. Use a saving smaller than a fixed fraction of $\min(\tau,c_*)$ and the strong saving. Fix N404's rings and tolerance, then $\delta$ and the smaller N414 cutoff scales. Its Laurent orders and the final separation slack are fixed last. The $o(n)$ losses in N406 at any such fixed degree are harmless.

Thus (2) and (1) are proved. This result requires neither small weak history nor a prescribed upper bound on the number of low vertices once the tested word length is fixed. It implies that the large weak price cannot be carried by either end of any such interval. For a subword with no internal vertex the simultaneous nonlattice comparison is excluded without any other price restriction. It does not on its own exclude a pattern with a large internal price between successive high tags. It uses the exact coefficient-one plane and weighted opposite-sine test of N402; an independent incident belt is not permitted.
