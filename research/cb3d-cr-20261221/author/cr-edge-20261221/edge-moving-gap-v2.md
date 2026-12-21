# What the enlarged block can and cannot do for the full pressure

## HZ1. Testing its lower end

Here are two checks on using HY. They concern the first step and the actual pressure, rather than the count of its derivative equations. Use the constants and scales fixed in HX–HY, including $N_0=2K$, $R=c_0 M^{-\sigma}$, $d_0=\delta 2^{A L}$ and $L=\lceil\log_2(M/(2K))\rceil$ in HX4.

First, the earlier retained readings need not be assigned zero **increments**. They can be corrected to arbitrary other values at the first step and held there, provided their desired increments obey
$$
      R^n|\Delta d_{n,k}|+R^{n+4}|\Delta e_{n,k}|
                  \le e^{-C_{10} K}
            \qquad(2\le n<J,\quad 0\le k\le K_n)
                                                               \tag{HZ.1}
$$
for a sufficiently large fixed $C_{10}$. The notation uses angular index $k$ and the two-component norm, omitting absent rows. In particular a sufficiently small **true** earlier discrepancy can be eliminated exactly on these tests. All physical assertions of HY remain valid with the specified changes and the same exponentially small movement bounds.

Indeed take $C_0$ in (HX.2) large enough for the first target of HX4 to use at most half of the available radius $e^{-2C_*'K}$ in (HI.4). There is a fixed $C$ with
$$
          n \log^+(d_0/R)\le
             J\big(A\log(M/K)+|\log c_0|\big)\le C K
                        \qquad (n\le J).
$$
The other normalization factors are at most polynomial in $M$ since $d_0^{-1},R^{-1}\le C M$. The number of earlier entries is also polynomial. Thus (HZ.1) fits in the second half of that ball on taking $C_{10}$ sufficiently large. All subsequent steps use zero changes on these entries, and the proof of HY is otherwise unchanged.

## HZ2. Why the missing input is substantial

One should **not** infer that the unproved earlier equations in an application to HT are a weak requirement merely because $JR\to0$. Consider a family of initial members satisfying the following **independent uniform hypotheses**. Use all the real and angular priors of HT1 on a fixed collar, its signed graph bound on the larger initial disks of radii at least $c\,d_0$, bounded $L_*$ and a common lower dissipative bound. Require the actual meridian pressure bound (HT.16) on a **fixed** tangent disk and the compact propagation priors of HT1b uniformly over this family. For the meridian bound it suffices to check the positive graph assumption of HT1 by the proof in HT1a. These uniform hypotheses are part of HZ2 when initial members vary. They are not consequences of a radius $c\,d_0$ by itself or of a separate finite-grade existence assertion. Assume the missing earlier readings for the **whole cutoff $K$** satisfy (HT.3) at the small $R$ and $S=K$ for all $n<J$. No control on the remaining grades, and no modifications of the initial members, are needed to deduce
$$
              \|P_Q-P_E\|_{L^2(\Sigma)}+\sqrt{\Phi}
                     \le C \exp\!\left[
                       -c'\frac{l_M}{\log M}(M/K)^\alpha
                                 \right]                       \tag{HZ.2}
$$
already on those initial members, with some fixed $\alpha>0$.

To see it choose $0<\alpha<\min(1/4,A/2,1/(8 C_0))$ and put $R'=R(M/K)^\alpha$. This is inside the larger initial disk for sufficiently large $M$ by $2^L\ge M/(2K)$. Changing $R$ to $R'$ in the measured coefficients costs at most
$$
             \exp[(J+4)\alpha\log(M/K)]\le e^{K/4}
$$
for large $M$, since $J\sim C_0 K/\log M$. Fixed polynomial factors in (HT.3) cost only $e^{o(K)}$. Hence the same earlier bound holds at $R'$ with $S=K/2$. Apply HT to the even grade $J-2$, the cutoff $K$ and this new radius. Indeed $(J-2)(R')^2\to0$ since $\sigma>7/8$, and
$$
                       (J-2)R'\asymp
                         \frac{l_M}{\log M}(M/K)^\alpha\to\infty.
$$
This proves (HZ.2).

Thus the exact cancellations in HX–HY are changes of genuine pressure coefficients on actual moving members. The sufficient test for small **full pressure** would still need information at earlier grades. At the full frequency cutoff, under the larger-disk uniformity of HZ2 that information would itself give (HZ.2). This deduction uses the entire earlier list through $K$, not merely the $K_n$ entries of (HZ.1). In particular no improvement of the actual Robin error on an arbitrary fixed nonmatching seed follows from the increasing number of exact cancellations alone.
