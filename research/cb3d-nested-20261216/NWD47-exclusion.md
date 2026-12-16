# NWD47-3. Exclusion of every infinite same-ray return at a regular curved ordinary companion

Under the true physical hypotheses at the start of NWD47-1, the infinite opening is impossible. In particular there is no escape through arbitrarily flat complex disks of the joint map. No lower bound on true amplitudes beyond the previously proved NVC46-9 nonexponential selection is used. The regular curved compact companion, clearing, one-sheet finite collar, active degree two and same-side joint access are still hypotheses.

## 1. Nonconstant limits, with sign retained

Use $D,P,h,\epsilon$ as in NWD47-1. At any sequence of centers (2) there, (4) of that note and NWD47-2 give strong local $L^P$ convergence along a subsequence, writing the limits $f,g$ and the original normalized inputs $f_n,g_n$. The mean of $f$ on $[0,1]$ is zero and its $L^P$ norm there is one. We have
\[
           g=\mathcal S f,\qquad g^2=\mathcal S(f^2).                \tag{1}
\]
Indeed the defect tends to zero in local $L^P$ by NWD47-1 (4). The local convergence in the Hilbert transform follows by localization and the uniform summable tails follow from NWD47-1 (3), for both the first coordinate and its square. The limit functions have unit-interval norms bounded by $C(1+|j|)e^{\epsilon|j|}$ at integer center $j$.

We verify that the signed limit $u=f-g$ is continuous. A discontinuous choice of sign from a smooth square alone would not imply this assertion. On a fixed smaller interval take the cutoff of NWD47-2 equal to one. Its functions $Z_n,W_n$ converge strongly to $Z,W$ in the respective $L^P,L^{P/2}$ circle norms by the just-obtained strong limit. Moreover $W$ is real, equal to the square of the localized $u$, since the localized defect tends to zero. The weak derivative bound on $P_-W_n$ therefore gives $W\in W^{1,4/3}$ by conjugation. We have the distributional convergence
\[
                   Z_n W_n'\ \longrightarrow\ Z W'.                \tag{2}
\]
In detail, use the four products in NWD47-2 §3. For all products containing $W_{n,-}'$, weak convergence of these derivatives and strong $L^P$ convergence of the other factor suffice. For $Z_{n,-}W_{n,+}'$ integrate by parts as there using the derivative bound on $Z_{n,-}$. For $Z_{n,+}W_{n,+}'$ use strong $L^4$ convergence of both factors before differentiation and (2) of NWD47-2 for their primitives. The resulting derivative at the limit is the ordinary product since $W_+\in W^{1,4/3}$, as is seen also by smooth radial approximation. This proves (2).

In (6) of NWD47-2 the last term tends to zero in distributions by (7) there. On the interval where the cutoff is one we conclude
\[
                  \tfrac23 (u^3)'=u (u^2)' .
\]
The right side is in $L^q$ for $1/q=1/P+3/4<1$. Thus $u^3$ has a positive Hölder exponent, hence so does its real cube root. Since $P_-Z\in W^{1,P}$, local Hilbert recovery as in NWD47-2 gives this conclusion also for $f,g$ after a decrease of exponent if needed. The same estimates hold on all translated unit intervals after dividing the inputs by $(1+|j|)e^{\epsilon|j|}$ for the center $j$. Indeed the normalized local norms and weighted tails are uniform by the above bounds, the localized derivative estimates of NWD47-2 §2 therefore have uniform constants, and the signed differential identity just obtained is homogeneous. Thus these Hölder estimates have the same growth as the original $L^P$ estimate.

We can now apply NVC46-10 §3 and NVC46-8 §2 to the exact limiting equations (1). To recall the dependencies, the logarithmic part of the two transforms gains one derivative on positive Hölder classes. The negative projection of the square then gives $u^2\in C^{1,\beta}_{\rm loc}$ for some $\beta>0$. Its continuous signed root has local exponent $(1+\beta)/2>1/2$. If $f=g$ at a point $s$, the derivative there of the transformed square of $f-f(s)$ would vanish by (1), yet equals the strictly positive integral with kernel $(tK'(t))'$ of NVC46-10 (2). Consequently $f,g$ are locally differentiable and
\[
                 (g-f)g'>0,\qquad (g-f) f'>0                         \tag{3}
\]
by the direct and reflected kernel identities. The exponential tail bounds required there hold at $\epsilon=1/100$. The positive primitive $J_{f,f}$ of NVC46-3 §3 is a positive constant by (1), and NVC46-8 §2 applies to monotone functions with these value bounds, using the corresponding unit-interval derivative masses as in NVC46-10 §3. Thus $f$ has no finite limit at either real end. In particular it cannot have exponentially decreasing deviations from its unit-window means along either whole half-line.

## 2. Actual ordered means and uniform comparison to their shifts

Write $M(s)=\int_s^{s+1}a(t)\,dt$. For each real base $s$ far down the tail take a maximizer $r=r(s)$ of $D(v)e^{-\epsilon|s-v|}$ on the fixed final half-line $v\le s_0$. Such maximizers tend to $-\infty$ as $s\to-\infty$ and satisfy (2) of NWD47-1 by the proof of NVC46-8 §3, using NVC46-9. Explicitly $D(v)e^{-\epsilon v}$ is unbounded at the negative end, since exponential decay would contradict NVC46-9 via (1) of NWD47-1. Hence any fixed compact interval of competitors can eventually be beaten by a more negative fixed center. The envelope inequality follows by the triangle inequality, and comparison of $D$ at a fixed center gives the required lower bound.

The distances $|s-r(s)|$ remain uniformly bounded. Otherwise take a sequence escaping in one direction and apply §1. On each fixed translated window in the direction from $r$ toward $s$, maximality gives $D(r+t)/D(r)\le e^{-\epsilon|t|}$. Strong $L^P$ convergence transfers this inequality to $f$, precluding an infinite limit in that direction by overlap of half-unit windows and monotonicity. This contradicts §1.

Consequently, on a final interval, after possibly reversing the first coordinate, there are constants $c,C>0$ such that
\[
            cD(s)\le M(s+1)-M(s)\le C D(s).                        \tag{4}
\]
For verification $D(s)>0$ on this interval by analytic nonconstancy of the anchor there (a constant would contradict NVC46-9). Translate any sequence of such bases by its maximizing centers. After subselection the base offsets have a finite limit, and the normalized unit mean differences and deviations at the bases converge to the corresponding quantities of $f$ there. This uses strong local $L^P$ convergence, also for moving bounded offsets by continuity of translation of the fixed limit. The limiting deviation is positive and the mean difference is nonzero by strict monotonicity. This proves a two-sided absolute comparison by contradiction, and continuity gives the eventual fixed sign. Formula (3) and (4) now imply that **every** nonconstant normalized limit at these centers is strictly increasing with $g>f$.

## 3. Record centers and the entire earlier bad set

The previous step controls actual means. It does not allow comparing a point value of the physical trace to its own mean at an arbitrarily chosen inverse. To supply that missing comparison in measure, choose bases $s_n\to-\infty$ where $D(s_n)=\sup_{v\le s_n}D(v)$. Such bases exist since $D$ is positive and tends to zero (maximize on $v\le -n$). Their maximizing centers $r_n$ can be chosen with $r_n\ge s_n$ and satisfy
\[
                        D(v)\le h_n=D(r_n)\quad(v\le r_n).          \tag{5}
\]
Indeed no earlier $v<s_n$ can beat the base. On $[s_n,r_n]$ the comparison of the weighted objective with that at $r_n$ gives (5). Choose a subsequence with limits as in §1. For each integer $j\ge0$ put
\[
      b_j=\frac{M(r_n)-M(r_n-j)}{h_n},\qquad
      d_j=\frac{D(r_n-j)}{h_n}\quad (j\ge1).
\]
Here the index $n$ is suppressed. By (4)–(5), $0<d_j\le1$ and $c d_j\le b_j-b_{j-1}\le C d_j$. For each fixed $J$,
\[
     b_J\longrightarrow -\int_{-J}^{1-J} f(t)\,dt ,
\]
whose right side tends to $+\infty$ as $J\to\infty$ by §1.

Fix $K>1$ large enough that the set of $t\in[0,1]$ where $g_n(t)\ge-K+1$ has measure at least $1/2$ for all $n$, using the uniform local $L^P$ bound. On every true preimage $\phi(p)=r_n+t$ of such a $t$, (5) of NWD47-1 implies
\[
                     a(p)\ge M(r_n)-K h_n                            \tag{6}
\]
for large $n$. On the other hand $p-r_n\to-\infty$ uniformly on all preimages of this window. Thus for fixed large $J$ they belong to the cells $[r_n-j,r_n-j+1]$ with $j\ge J$. For $b_{J-1}>K+1$ the total Lebesgue length in these cells of **all** points satisfying (6) is at most
\[
 \sum_{j\ge J}\frac{d_j^P}{(b_j-K)^P}
 \ \le\ c^{-1}\sum_{j\ge J}\frac{b_j-b_{j-1}}{(b_j-K)^P}
 \ \le\ \frac{(b_{J-1}-K)^{1-P}}{c(P-1)} .                          \tag{7}
\]
The first bound is Chebyshev on each earlier cell. The second uses (5) and the last is lower-end integration of a decreasing function. The forward real map $\phi(p)-r_n$ is Lipschitz with uniform constant, so the length of its image is at most this constant times (7). Choose $J$ large, then $n$ large, to make that strictly less than $1/2$. Yet every $t\in[0,1]$ has a preimage on the final ray by continuity and the two endpoint limits, and all the preimages of the half-measure subset must satisfy (6). This is a contradiction.

The proof excludes the stated infinite opening for the actual pair, even if isolated real fibers have arbitrarily many points or the return oscillation on entire log disks is smaller than every prescribed power of the delay. It does not turn mixed incoming data into the specified plane. The pure component was used upstream through the genuine compact nonaffineness and nonvanishing and the two real quadratures. In particular there is no assertion that the true mixed examples such as R998 have the screened one-sheet configuration and a converging regular curved ordinary companion. No general reduction to this configuration has been used or proved. The unrestricted N question remains open here.
