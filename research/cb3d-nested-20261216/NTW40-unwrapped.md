# NTW40. Removing the cost of an arbitrary logarithmic winding at a common toroidal fiber

We work in the isolated-pair alternative of NMQ and NPH, with the actual unit plane in the two real signs $h=\pm k/2$, $a=r+iz,\ c=-r+iz$. Keep the notation for the fixed focus $e$, $b=c-e$, weighted angular period $P_h$ and weighted short period $D_h$ of NTC39-pair. Fix any finite list of components $V_i$ with distinct fixed unsigned intersections $m_i$, and use the same pair rule as in that note: different components can always be compared, and two different normalized points of the same component can be compared when they have the same actual $\eta=-\log b$, including normalized collision limits.

## Claim and choice of price

On the prescribed lift of a label use its actual weighted angular contribution divided by its signed nonzero complementary coefficient. Denote it by $G_{i,h}$. In a local common frame,
\[
  G_{i,h}=P_h+\chi_iD_h,\qquad
  G_{i,h}(a_i,c)= -\frac{\epsilon_i}{m_i}\sqrt{a_i-c}
          \{\exp(h(a_i+c))+S_h(a_i,c)\},\qquad\epsilon_i=\pm1.          \tag{1}
\]
Here $S_h$ is the compact sine contribution of the physical pair. The overall signs of the weights are conventional. These formulas retain the complete transported coefficient; $\chi_i$ is not a reset to a bounded-sector coefficient. On the common logarithmic plane each $G_i$ is holomorphic with the actual continued determination. In particular
\[
       G_{2,h}-G_{1,h}=\chi D_h,\qquad
       (\partial_q G_{i,h})_c=\left(h^2+\frac1{4(q-c)^2}\right)G_{i,h},
                  \qquad\chi=\chi_2-\chi_1                         \tag{2}
\]
with constant $\chi$ along the paired motion, for both entries. The first formula uses a common orientation of the short column. The short monodromy is trivial there and the complement gains a fixed integer multiple of it; this is exactly the transport in N158 §1. In $q$ the weight cancels the common scale sign at infinity. No artificial entire addition has been made.

For the fixed $K,L,R$ in NTC39-pair (2), take $T_i$ to be the least $T\ge1$ for which
\[
 \log|\partial_q G_{i,h}(q,c)|\le W_T(|q|)\quad
       (h=\pm k/2,\ |q|\ge R),\qquad
 W_T(l)=KT+\log(\exp(1)T)\big(l^{3/4}-(LT)^{3/4}\big)_+ .            \tag{3}
\]
We write $\Lambda=\max(T_1,T_2)$ for a pair. These are prices on the logarithmic lifts. They need not be single-valued as functions of $b$ alone.

There are constants $R_0,C_0$ depending on the fixed list such that on **all** admissible pairs at a common $b$, with $s=\min |a_i|>R_0,\ M=\max |a_i|$,
\[
                     s M\le C_0\Lambda.                             \tag{4}
\]
There is no bound in the hypotheses on $|\eta_i|$, the individual shear, their difference, the relative size $M/s$ or the prior motion. The price of the actual combination remains in the conclusion. We first prove the needed physical nondegeneracy and the lifted oscillation estimate.

## 1. A nonzero derivative of the regular short column at the focus

There is a fixed $q_0$ with $|q_0|>R$ and a sign $h$ for which
\[
                         \partial_q D_h(q_0,e)\ne0.                  \tag{5}
\]
To prove this use $f=-\bar e$, the opposite focus. First suppose $e=v$ and $f=u$ in NMQ, so that on the positive signed chart the regular period is the one vanishing topologically at $L=0$, with $L=-(q-u)(c-v)$. The terms "short" and "vanishing" describe the cycle. The value of its integral need not vanish. This column, without the square-root weight, is the physical companion of NTG-1 up to orientation. It is holomorphic in a neighborhood of the real point $(f,e)$: for each source the regular kernel in that note is real analytic throughout the positive radius half-meridian, uniformly on the source compactum. The same branch at $c=e$ for large $q$ continues to this chart with $q$ in the positive half-plane. Indeed for fixed $c=e$ the regular source kernel has no collision except possible $L_y=0$, which is removable for the short period: $M_y=-(q-v_y)(c-u_y)$ and $L_y-M_y$ cannot vanish for $\Re q>0$, $\Re c<0$, since the sources have positive radius. Here $u_y=r_y+i z_y$ and $v_y=-\bar u_y$. One can take separated paths inside those two half-planes and use compact charts as in NTG-4. The branch agrees up to the fixed orientation with the regular short column on the large annulus by the unique primitive direction of the cusp shear. The weight $\sqrt{q-c}$ is nonzero near the real point.

If both derivatives in (5) vanished identically on the large annulus, the two weighted entries $D_h(q,e)$ would therefore be constant in $q$ up to and near $f$. At real positive points the two unweighted companion entries are negatives of each other's complex conjugates (NTG-3), and the weight can be chosen positive there. The real involution of the complexified coordinates is $(q,c)\mapsto(-\bar c,-\bar q)$. The conjugation identity on that totally real slice extends to its complex neighborhood by the identity theorem. Consequently both $D_h(f,c)$ are also constant, with the constants fixed by the common values at $(f,e)$.

For the real single ring at $(f,e)$ the unweighted short kernel on $L=0$ is $1/(i\sqrt{M})$, $M=-(q-e)(c-f)$, by the scaled short integral of NTG-1. Multiplication by $\sqrt{q-c}$ gives the **same nonzero constant** on $q=f$ and $c=e$, by the value at their intersection. The weighted equation (2) has a holomorphic coefficient at that intersection. Uniqueness on the two crossing characteristics implies that each weighted companion entry is precisely a constant multiple of this one-ring companion as a product germ. This holds also for a zero constant. Continue to the physical exterior and around the diagonal $q=c$ away from the two rims, using the unweighted frame. The companion gains $\pm2$ times the regular cosine on that turn, with the same coefficient for the one-ring source and the physical source in consistent orientations (N149 (2), NTG-3). Hence the physical cosine entry is the corresponding multiple of the one-ring cosine as well. Both period columns continue accordingly by NMQ-1.

At a large fixed anchor and $c\to e$ in bounded sectors the one-ring short entry is regular and its complement has at most logarithmic growth, as follows by scaling the short integral and taking the logarithmic endpoint of the other period. Equivalently the long integral near the collision has an analytic numerator times the two colliding square roots, giving $O(1+|\log|c-e||)$ after splitting off a disk of radius $2|L|$ about the colliding endpoint. The remaining endpoint is uniformly separated. This contradicts the physical lower bound NPH-4. For $e=u$ exchange the signed charts, using the negative meridian and the cycle at $M=0$ with the roles reversed. The weight differs at most by a fixed phase, so reflection still takes a constant weighted trace to a constant trace and the same single-ring comparison applies. This proves (5). The argument needs the pair of true entries, not independence of their values at one point.

In particular for all sufficiently small $|b|$,
\[
                      |\chi|\le C\exp(K\Lambda+C).                  \tag{6}
\]
Use (2) and both derivative tests at $q_0$, with a fixed additive constant to cover $L\Lambda<|q_0|$. This estimate controls the *difference* of the two normalized shear coefficients even if their common offset is arbitrarily large.

## 2. Green oscillation on the logarithmic cover

Let $z=x+iy$ in the right half-plane $H=\{x>0\}$, $O\subset H$ open. Suppose a real locally Lipschitz function $F$ on $O$ has gradient bounded almost everywhere by $D e^{-x}$. Brownian motion in $O$ up to its exit satisfies
\[
          \Pr_{z_0}\{\sup|F(z_t)-F(z_0)|>l\}
                            \le 2\exp(-c l/D),\quad l>0,             \tag{7}
\]
up to an absolute choice of $c$. This estimate is independent of the initial height, the vertical range and the shape of $O$.

For a smooth relatively compact exhaustion domain with pole $p=a+ib_0$ containing the start, use its positive Green function $G$ normalized by $-\Delta G=2\pi\delta_p$, extended by zero. We show
\[
                   \int_H |\nabla G|\,e^{-x}\,dA\le C .              \tag{8}
\]
It is bounded above pointwise in value by
\[
              G_H(z,p)=\tfrac12\log(1+4ax/|z-p|^2).
\]
In $|z-p|<a/2$ the area of its $G>j$ portion is at most $Ca^2 e^{-2j}$, $j\ge0$. On each layer $j<G<j+1$ the integral of $|\nabla G|^2$ is $2\pi$, by the usual truncated Green test. Cauchy–Schwarz and summation thus give at most $Ca e^{-a/2}$ on this disk.

Outside it use dyadic $r\le x\le 2r$, dividing into squares of side $r/100$ meeting the outside. Enlarging a square by factor 2 still stays a definite fraction of $r+a$ from the pole, or farther for a large vertical separation. Indeed if $r\ge4a$ the horizontal separation suffices, and if $r<4a$ the enlargement about a point of distance $\ge a/2$ loses less than $a/4$. The Caccioppoli test $G$ times a squared cutoff in the enlarged square gives $\int_{\rm square}|\nabla G|^2\le C\sup_{2\,{\rm square}}G_H^2$ also across the domain boundary, since $G=0$ there. For square center of imaginary coordinate $y_j$ this supremum before squaring is at most
\[
               C ar/(a^2+r^2+(y_j-b_0)^2).
\]
Summed over the squares in one strip it is at most $C$, by comparison with the integral on a grid of spacing $r/100$. The total contribution of the strip to (8) is at most $C r e^{-r}$ by Cauchy–Schwarz. Summing over dyadic $r$ proves (8).

Apply Green representation to $|F-F(z_0)|$ by smooth local approximation on the exhaustion domains and integration by parts as in NCT23-01 §2. Its expected value at exit is at most $CD$ by (8). Exhaust the component of $\{|F-F(z_0)|<l\}$ in $O$ to obtain a crossing probability at most $CD/l$ by Fatou. Restart at successive displacements $2CD$ and use the strong Markov property to get (7). The assertion includes any earlier stop and ordinary terminal points by continuity.

In the coordinate $\eta=-\log b$ restricted to $|b|<\rho$, use $x=\Re\eta-\log(1/\rho)$. Thus a local gradient bound $D_0$ in the $b$ coordinates gives (7) with $D=\rho D_0$. This is a cover estimate; it does not require that $F$ descend to one function of $b$.

## 3. The clipped actual price and common motion

On the logarithmic plane $\Lambda$ is finite, continuous and locally Lipschitz, by the compact-subannulus estimate of NPH-4 and (3), discarding the distant tail locally. In an open band where at least one of the two actual roots has modulus between $R_1$ and $LT$, the price $\log\max(T_0,\Lambda)$ with $T=\max(T_0,\Lambda)$ has a uniform local gradient bound in $b$ as in N196. Here $R_1>R+4$ is fixed sufficiently large, $T_0\ge1$ is an arbitrary floor, and the gradient bound refers only to the indicated band. No upper restriction on either $\eta_i$ is imposed.

For the combination of the root in the band, (1) bounds its value there by $C\sqrt T\exp(kLT/2+C\sqrt T)$. Integrate its derivative on the plateau to the fixed $q_0$ of (5) (use a constant additive weight cost if $LT<|q_0|$). At this one $q_0$ the *other* combination has modulus at most $C T\exp(KT)$ too, by (6) and regularity of $D_h$ at $q_0$. Thus integration from $q_0$ and the radial primitive bound of N196 give, for both combinations,
\[
                 e^{-W_T(l)}|G_{i,h}(q,c)|\le C(T+l^{1/4}).
\]
Using (2) and the lower bound on $\partial_{\log T}W_T$ on either side of the corner gives the claimed bound, exactly by the active test argument of N196. The fixed $q_0$ step avoids an unsupported assertion that the product $|\chi D_h|$ is at most $\exp(KT)$ on the whole plateau. Formula (7) now applies on the open band in the common log-plane, with parameter $C\rho$ when $|b|<\rho$.

We will use the following qualitative displacement estimate. Start with $s\le|a_i|\le C_1s$ and $\Lambda\le C_1s$ for a fixed $C_1$. For fixed $C_2>C_1$ continue the paired lift to the first maximum modulus $C_2s$, with earlier stop if a modulus is below $s^{1/2}$. With probability tending to one the upper stop occurs first and
\[
     \sup |(a_1-a_2)-(a_1-a_2)_{\rm start}|/s\longrightarrow0
                           \quad\text{in probability}.               \tag{9}
\]
This is uniform over all actual logarithms. For clarity the earlier stop has negligible probability also by the individual annular tests.

To check the adaptation of N191, first use the larger band $\delta s<|a_i|<Bs$, for fixed $0<\delta<1$ and then large fixed $B$, and the lines $\Re a_i=\pm B^{7/8}s$ for either height. In estimating from the first root use its homogeneous $G_1$ in the weighted fourth-norm calculation of NPH-6 (16)–(18), and similarly for the other root. The starting log derivative norm on the annulus up to $20Bs$ is at most $K C_1 s+o_B(s)$ from (3); the $o_B(s)$ notation here is for fixed $B$. By N152 the opposite coordinate stays in $|b|\le\rho_s\to0$, uniformly while the heights are in this band. Use the weight parameter $\mu^2=\max(\rho_s,s^{-1/2})/s$ there. The expected drift and bracket budgets are $O_B(\mu^2s^2+\mu^{-2}\rho_s^2)=o_B(s)$ by the actual clocks of the bounded coordinates. Weight removal costs $o_B(s)$ in log. The same primitive estimate is valid for the single-valued weighted annulus in $q$, even when the opposite branch has already turned many times: (2) has no extra term and along the motion the normalization in (1) is the actual one. If necessary first stop in bounded subsets of the logarithm plane. A fixed stopped $b$-clock has no finite path endpoint at zero by polarity, and the estimates do not charge the logarithm itself.

The forcing at the first root is at most $C_B\sqrt s\{\exp(\Re(h a_1))+\exp(C_B\sqrt s)\}$. At the other root $G_1$ differs from $G_2$ by a term of log modulus at most $K C_1s+O_B(\sqrt s+1)$ by (6) **at the start** and constancy of $\chi$. Testing the other root against the propagated bound therefore gives
\[
 \sup_{r\le t}\Re(h a_2(r))
       \le\max(C_3 s,\sup_{r\le t}\Re(h a_1(r)))+o_{\Pr,B}(s),
\]
on the stopped path for each sign, with $C_3$ independent of the fixed $B$, and conversely. One can use the usual running form by stopping at a finite mesh of record lines and then sending the mesh to zero. On either upper signed line the two real parts agree to $o_{\Pr,B}(s)$: after reaching a signed line $s\varepsilon$ short of the target, the probability of a retreat by $s\sqrt\varepsilon$ before the target is at most $\sqrt\varepsilon$. The large-modulus exit has probability $O(\exp(-c B^{1/8}))$ by the strip estimate, and the small-modulus exit probability is $O(\log B/\log(B/\delta))$. The squared normalized real difference at all stops is $\le 4B^{7/4}$. First let $s\to\infty$, then $\delta\downarrow0$, then $B\to\infty$. The second moment of the terminal real difference divided by $s^2$ becomes arbitrarily small. The real and imaginary parts of its holomorphic martingale have the same bracket, so the maximal inequality proves (9) before the specified upper stop, as in N191. All the planar continuation claims here use fixed compact bands first, as in NTC39-pair §2, without a priori angular control. In particular $\eta$ is a continued logarithm of the actual small coordinate, not a new free field label.

## 4. Moving beyond any initially prescribed number of turns

We first show impossibility of an unbounded sequence as in (9), at any fixed $C_1$. Choose $\epsilon=10^{-6}$. From one late pair run to maximum modulus $20(C_1+1)s$ as in (9). Except for probability tending to zero, the smaller terminal height exceeds $10(C_1+1)s$, the ratio is at most 2, and the price is below $2(C_1+1)s$. For the price clip at $(C_1+1)s$ and use (7) on the shrinking disk of N152. The smaller-height band condition in §3 holds with plenty of room, including prior to the final height stop. The motion is finite in the logarithm coordinate almost surely up to these stops. Take one successful outcome.

Now start with smaller modulus $S$, ratio at most 2, price $\le S$. Repeat to larger modulus $20S$ with smaller lower cut $\sqrt S$, price stop $2S$ by clipping at $S$, and displacement tolerance $S$ in (9). Their total failure probability is $o(1)$ uniformly, independent of either initial logarithm. The new smaller modulus lies between $15S$ and $20S$ since the starting difference modulus is at most $3S$. Both charts stay in their fixed components. Let $v=\Re\eta_i$ at the start of this step; it is the same for both. Demand also
\[
        v_{\rm end}\le 2^\epsilon v,\qquad
                \sup|\eta_i-\eta_{i,\rm start}|\le C_\epsilon v .    \tag{10}
\]
The displacements are identical. Impose the displacement stop throughout: its loss is at most $C/C_\epsilon$ by the half-plane estimate of NPH-3. The stopped positive harmonic coordinate has probability at least $1-2^{-\epsilon}$ of satisfying the first requirement by Markov's inequality, also with all the other stops. Choose $C_\epsilon$ and the initial $S$ large enough that the sum of other losses is smaller than this number. Thus a successful step exists, uniformly, and can be repeated as many finite times as desired.

After $j$ steps the smaller modulus is $\ge15^j S$, while both actual logarithm moduli are at most
\[
       \max_i|\eta_{i,\rm initial}|+
                    C_\epsilon' v_{\rm initial}\,2^{\epsilon j}.
\]
This eventually lies below the $10^{-5}$ power of the attained smaller modulus, however large the finite starting offset was. At each such endpoint convert one actual homogeneous derivative test to the single-valued test of NTC39-pair (1)–(2). The additive derivative correction has modulus at most $C(1+|\eta_i|)\exp(C\sqrt{|q|})$ by the actual shear rule. It is absorbed by (3) with $T$ a fixed multiple of the attained smaller modulus. More explicitly $W_{2T}(l)-W_T(l)\ge cT$ by the lower derivative bound of N196, and $W_{2T}(l)$ dominates $C\sqrt l+\log T$ uniformly for large $T$. We obtain arbitrarily late pairs satisfying (3) of NTC39-pair, a contradiction. The concatenation is an existence argument after each positive-probability step. It does not postulate an infinite successful path of positive probability.

Next suppose $s\to\infty$, $\Lambda\le s$ and $M/s\to\infty$. Use the finite amplification of N201 with the clipped common lifted price. Before the smaller reaches $\sqrt s$ or $2s$, the larger moves a distance $M/4$, or the clipped price rises from $s$ to $3s/2$, integrate (3) from $q_0$ with the two bounds in §3. Both real parts satisfy
\[
                |\Re a_i|\le C s+C\log(\exp(1)s)M^{3/4}
                                     + C\log(\exp(1)M).
\]
The terms after the first are $o(M)$ uniformly when $M>D s$. Increasing $D$ forces large motion before the other stops to cost at most $1/4$ in the strip. The price stop costs $o(1)$ by (7), and the lower cut costs $O(1/\log s)$. A successful doubling of the smaller modulus exists, with larger modulus between $3M/4$ and $5M/4$, and price at most the new smaller height. Repeat until the ratio is bounded, since each step reduces the ratio by at least the factor $5/8$. There is now no need for (10) in these steps: §4's bounded-ratio prohibition required no initial log control. We conclude that for some fixed $R_0$, whenever $s>R_0$,
\[
                                s<\Lambda .                          \tag{11}
\]

## 5. Product estimate

Increase $R_0$ so every component under consideration stays in $|b|<\rho$ whenever its modulus is at least $R_0$, with $\rho$ small enough for (5)–(7). Use the common motion until $s=R_0$ or $M=U$ for any large finite upper cap, using the same letters for moving moduli in this paragraph. Put $S_*=\max(M_{\rm start},\Lambda_{\rm start},1)$. By (11), throughout the open band the smaller root is in the range for §3 at $T=\Lambda$. From (7) the probability of $\Lambda>S_* w^{1/2}$ somewhere before these stops is $O(w^{-c})$, $w\ge2$, with constants independent of $U$. Until that event or $M=w S_*$ one has the real strip
\[
                 |\Re a_i|\le C S_* w^{7/8}
\]
by the same integration estimate as at the end of §4. For instance $\log(\exp(1)S_*\sqrt w)(wS_*)^{3/4}\le C S_* w^{7/8}$. Thus reaching $w S_*$ has additional cost $C\exp(-c w^{1/8})$, and $\mathbb E\log(1+\sup M/S_*)\le C$ uniformly in $U$. This is the lifted analogue of NPA27-product §1.

The harmonic sum of the two log moduli is bounded at each finite cap. The contribution of the upper cap to its expected terminal value tends to zero by the power tail just proved. On the lower cut the sum is $\log R_0+\log M$. Hence
\[
               s_{\rm start} M_{\rm start}
                     \le C R_0\max(M_{\rm start},\Lambda_{\rm start}).
\]
For $s_{\rm start}>2C R_0$ the maximum must be $\Lambda_{\rm start}$. This proves (4) with enlarged constants. Lifting over the prescribed log-plane changes neither the two true wall equations nor the projected Brownian clocks.
