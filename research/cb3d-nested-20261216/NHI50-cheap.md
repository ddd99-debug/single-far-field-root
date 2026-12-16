# NHI50-6. Closing the cheap opposite-history case on the whole finite chain

Use NHI50-4–5. We treat the first case of NHI50-5 §2: all observed weak histories of the low word have short log below $\alpha n$, including the intermediate vertices. Here $\alpha>0$ may be fixed sufficiently small. There are never two simultaneous choices of incident fields: we use the actual entries of the pure wave and its conjugate. We prove that this first case cannot carry positive normalized integrated mass. This includes arbitrarily large but fixed numbers of intervening low edges.

In this note rotate to $a,t$ as in N404. Write $h=\sigma k/2$ in the growing entry. Let
\[
 W_j(a,t)=\sqrt{t-a}\,W^0_j(a,t),\quad F_j(a)=W_j(a,T),
\]
where $j=h,-h$, $W^0$ is the cosine column of NNT42-1 and $T$ is a fixed exterior anchor in the short annulus. The weighted function satisfies $(W_j)_{at}=V W_j$, $V=h^2+1/(4(t-a)^2)$. On each actual edge, with a consistent determination,
\[
 W_j(a,t)=\pm\sqrt{t-a}\,(e^{j(t+a)}+S_j(a,t)).
                                                                    \tag{1}
\]
Here $S_j$ is the genuine entire sine correction. The equality of the unweighted cosine under exchange up to sign gives a constant factor $\pm i$ after exchanging weighted slots. Each anchor determination will be retained along the band, allowing constant signs in the comparisons.

## 1. Stopped estimates uniform over the whole band

Use the common interval from NHI50-4 with (2) of NHI50-5. Its initial time is $S_{(1-\varrho)n}$. All low physical motions are confined within $e^{-c_0 n}$ of their initial positions, at distances $\le e^{-c_0 n}$ from $L$, with square roots of physical clocks bounded by $e^{-c_0 n}$, decreasing $c_0>0$ if needed. These exponents are fixed before choosing the final small slacks. In the two single-sign charts $\Omega^j_{B_j n}$ use
\[
                    B_h=1+2\eta,\qquad B_{-h}=2\alpha .
\]
Every retained low launch stays in its respective exterior up to the relevant stop because of the earlier record bounds. In these charts actual disk depths throughout the band are $\le e^{-c_1 n}$ for fixed $c_1>0$ independent of the slacks: indeed $g_{\Omega}\le g_D$, and $g_D\le C\operatorname{dist}(\cdot,L)^\gamma$ near $L$ by the annular loop estimate and harmonic comparison on a fixed exterior circle. The same statements apply after rotation.

For any fixed $0<\gamma'<c_1$, the last parts of radial or bent legs of disk depths below $e^{-\gamma'n}$ have lengths $\le e^{-\gamma'n/4}$. The complete lengths from physical modulus 2 are $\le n^{7/12}$. Both claims hold simultaneously at **all** times of observation in the retained band off sets of finite integrated probability. To see this use the first violation with a strict slack, testing the indicated leg length at the current position, and stopping also on first loss of the corresponding short exterior. The length truncated before the circle at a current interior position is a continuous function of that position on the late collar, with continuous choice of either fixed bend. One can use first attainment of half the bound. The ordinary stopped completion and angular area estimates of NLG49-3 §2 at this one stopping time cost $O(e^{-\gamma'n/2})$ and $O(n^{-7/6})$. The fixed initial parts in the given domains have bounded lengths. An initial position in the interior of the observed leg domain can be handled by the same inequalities. Use each of the two bends and each sign separately. Apply on the fixed list of ordinary launches in NHI50-1, before retrospective selection, beginning those length tests at any current late position in the thin collar. Thus an uncountable collection of times incurs no multiplication by a grid size. For the finite choices of exponents below we may use these bounds jointly. The thresholds of the two signs need not define the same domains.

At each low position on this band, for either entry,
\[
 |W_j(a,q)|\le\exp(B_j n+o(n))\qquad
       (1\le |q|\le K_1' n) .                                     \tag{2}
\]
Here $K_1'$ is any fixed large number. For the low leg use its radial length bound just obtained, with the entire respective short trace bounded by $C e^{B_j n}$. On the compact initial low coordinate the weighted cosine in the exterior has log cost $O(1+\sqrt{|q|}+\log(2+|q|))$ by the actual compact-source continuation. As in NLG49-4 §3 one can choose an initial anchor facing away from the radial leg, then reach the exterior test on a path of length $O(1+K_1'n)$ with uniform clearance. The two ordered factorials give additional log cost $O(\sqrt{n^{7/12} n})=o(n)$. Both turns and all genuine signs are allowed. This radial argument also applies to a prefix ending earlier on the same radial path.

## 2. Controlling the intermediate weak edge costs

Write $u,v$ for adjacent low positions (not the high displacements of N404). On the whole frozen interval their mutual separation is $\ge e^{-\lambda n}$ for any prescribed fixed $\lambda>0$ small enough, off integrable errors by NHI50-3. Choose
\[
             \lambda\ll\gamma_b\ll\gamma_a\ll c_1,
       \qquad \gamma_b>20\lambda,\qquad\gamma_a>40\gamma_b .
\]
Here these two gamma parameters can be arbitrarily small, independently of $B_j$. At a current point take the opposite bent legs of NLG37-low in the single-sign exterior $\Omega^j_{B_j n}$ to $u,v$, starting at modulus-2 anchors. For **every** point $q$ on the $v$ leg,
\[
 |q-u|\ge c e^{-2\gamma_b n},\qquad
 |W_j(u,q)|\le \exp((B_j+C\gamma_a)n+o(n)).                        \tag{3}
\]
Indeed until depth $e^{-\gamma_b n}$ the leg has physical distance $\ge c e^{-2\gamma_b n}$ to $L$ by the distortion estimate in NLG49-3 §2, while afterwards it stays within $e^{-\gamma_b n/4}$ of $v$. The two terminal depths are exponentially small and the relative parameter separation needed for the opposite bends holds by physical separation and the distance-to-$L$ bounds as in NHI50-1 §3. Use the Riemann formula for the full first leg and the prefix of the second ending at $q$, exactly as in NLG49-3 §3. The terminal $u$ part below depth $e^{-\gamma_a n}$ has length $\le e^{-\gamma_a n/4}$, negligible even against the displayed separation from $q$. When $q$ occurs after depth $e^{-\gamma_b n}$ its terminal part from that depth is also negligible compared with $|u-q|\ge e^{-\lambda n}/2$. Thus the backwards germs are regular during those terminal parts. Outside them use a small regular terminal fraction if longer, then the separated Fuchsian estimate of NLG49-3 §3 with remaining metric length $O(1+\gamma_a n)$. The two entire short legs have initial traces of size at most $C e^{B_j n}$. These facts prove (3) for either determination. Interchanging the roles and taking the larger depth exponent for the newly fixed leg gives the exchanged estimate as well.

On this edge use the weak entry and let $W=W_{-h}$. For some constant factors $\zeta_1=\pm1,\zeta_2=\pm i$,
\[
      D(u,v)= W(u,v)-\zeta_1 F_{-h}(u)-\zeta_2 F_{-h}(v)
\]
satisfies throughout the band
\[
           |D_u|+|D_v|\le \exp((2\alpha+C'\gamma_a)n+o(n)).         \tag{4}
\]
Indeed at fixed $u$ integrate $W_{ut}=VW$ on the leg from the anchor to $v$, extending to $T$ in the remote annulus. By (3), (2) and the length bound the integral costs at most the indicated amount. It equals the difference of the two first derivatives using the sign obtained along the path. Exchange gives the second derivative comparison. There is no bound being assumed here on an individual full anchor derivative.

The choices of $\zeta_1,\zeta_2$ are constant along the observed interval. To check, continue the low determinations along the actual motions and take a reference leg at the beginning. The current leg from $T$ to the second coordinate, continued along the reverse motion of that coordinate and back by the initial leg, avoids a disk about the initial first position of radius $c e^{-2\gamma_b n}/2$ by (3) and the exponentially small low motions. For adjacent positions one uses directly NHI50-3 (3). That disk meets $L$. The loop has the same winding about the fixed first position as about $L$, since their union with that disk is connected and avoids the loop. The weighted cosine sign on this loop is therefore unchanged: the cosine contributes $(-1)^{\operatorname{ind}_L}$ by NRS-8 and the weight contributes $(-1)^{\operatorname{ind}_u}$. Moving the first position inside its observed ball relative to the loop gives no further sign. Equivalently compute both signs by the index of the closed paths of the two slots about $L$ and the index of their difference, holding the second at the far anchor during the first-slot motion on the return leg. A transported low path in its own small ball has no nonzero winding about the whole nondegenerate continuum. This proves constancy for the first comparison and the other is identical after exchange.

Take $\alpha,\gamma_a$ so small that $2\alpha+C'\gamma_a<c_0/4$. Along the genuine joint motion $D$ is a conformal local martingale on the observed lift with differential $D_u\,du+D_v\,dv$. Stop at the displayed bounds, including the clock caps, starting at the earlier contact. Its maximum increment is exponentially small off an exponentially small error by the squared maximal inequality with integrated bracket $\le C e^{(4\alpha+2C'\gamma_a-2c_0)n+o(n)}$. All bounds here are stopped at violations, not sampled after conditioning on the final contact. Take all finitely many initial choices of signs. On the actual edge (1) shows that $W(u,v)$ itself varies by an exponentially small amount: its low entire terms are in a fixed compact set and the weight derivative costs at most $C e^{\lambda n}$ by separation. Hence
\[
                  F_{-h}(u)-\theta F_{-h}(v)
                           =C_{uv}+O(e^{-c_2 n}),\quad
         |\theta|=1,\qquad |C_{uv}|\le \exp(2\alpha n+o(n)).         \tag{5}
\]
The constant can be taken as the initial value of the difference. Combine along the fixed finite word. The resulting exponent $c_2>0$ may be taken independent of $\alpha$ sufficiently small.

## 3. Moving high leaves and the two frozen comparisons

Let $A$ be an observed high child of the low position $a'$, with its initial low argument denoted by $a$. For fixed exterior variable $q$ put
\[
            D_q(a')=W_{-h}(a',q)-F_{-h}(a').
\]
On $1<|q|\le K'_1 n$ this is single-valued in $q$ by NNT42-1. Its derivative in $a'$ is bounded by $\exp(2\alpha n+o(n))$ uniformly by integration of $V W_{-h}$ on the fixed exterior from $T$ and (2). Thus
\[
         W_{-h}(a',q)= F_{-h}(a')+
                     W_{-h}(a,q)-F_{-h}(a)+O(e^{-c_3 n})           \tag{6}
\]
on every fixed enlarged annulus $n/K_1<|q-a|<K_1 n$, with $c_3>0$ independent of $K_1$ fixed and of $\alpha$ sufficiently small. This is the same stopped martingale argument as in (4), now in the area norm of holomorphic functions on a slightly larger annulus. Explicitly use an initial exterior ring $n/(3K_1)<|q|<3K_1n$, taking $K'_1$ large enough. Its area is $O(n^2)$; the stopped second moment of the integrated squared increments is bounded by $C n^2 e^{(4\alpha-2c_0)n+o(n)}$. Use the maximal inequality inside the area integral, then the unit-disk mean inequality for the interior ring. This permits evaluation even at the moving high leaf. The actual low path stays in its small physical ball and the low determination is transported continuously.

Take the other high child $C$ at low position $b'$, with initial low argument $b$, and put $v=A-a,\ u=C-b$. The weak equation (1) at $A$ becomes
\[
 F_{-h}(a')+W_{-h}(a,a+v)-F_{-h}(a)
                           =\xi_a D_a(v)+O(e^{-c_4 n}),
\]
where $D_a$ is N404's opposite sine with weight, and $\xi_a=\pm1$. Indeed the weak plane is exponentially small by (2) of NHI50-5; freezing the low argument in the sine costs an exponentially small error by its uniform $O(\sqrt n)$ log bound on a slightly larger compact set in the low slot and Cauchy. The same applies at $C$ with its own fixed sign. The two signs are constant: in the signed large half-plane the weight continues without a turn around the small low argument, and the actual zero relations continue along the retained lifts. Eliminate the moving weak anchors by (5) on the chain. This gives
\[
       |C_a(v)+D_a(v)-\beta(C_b(u)+D_b(u))|\le e^{-c_5 n},          \tag{7}
\]
where $|\beta|=1$ and $C_a,C_b$ are the corresponding signed weighted cosines at the frozen low positions, with additive constants. They are single-valued and holomorphic on the required enlarged annuli, with log costs $\le 2\alpha n+o(n)$ by (2),(5). The error exponent can be fixed independently of sufficiently small $\alpha$ and every fixed annulus enlargement.

For the growing sign use the instantaneous estimate (4) of NHI50-1 §3 along the **whole** observed motion. Its derivation only needs the small terminal lengths, physical endpoint separation and earlier activation bounds, not that these positions are first hits or that their log sizes are known. More precisely use the chart $\Omega^h_{(1+2\eta)n}$ with any fixed sufficiently small terminal depth exponent $\gamma<c_1$ and $\lambda\ll\gamma$. On the earlier legs polynomial pressure gives log cost $O(1+\gamma n)$ and the kernel costs $\exp(C(1+\gamma n))$. On terminal legs the regular kernel variation costs $O(e^{-\gamma n/4+\lambda n})$, with actual trace cost $\exp((1+2\eta)n)$. This gives the anchor comparison along each low edge with error $O(e^{(1-\kappa)n})$ for a fixed $\kappa>0$ if $\eta$ is small enough. The constants relating the two anchor determinations can be chosen along the observed band by the same winding argument used in §2. One can also use the squared identity and continuity to select the root sign once the dominant terms are bounded below.

Likewise $W_h(a',A)=F_h(a')+O(e^{(1-\kappa)n})$ by the exterior rectangle of NHI50-1 §4 with $W_h$ in place of the weighted scattered field. The earlier part of its radial leg has pressure log cost $O(1+\gamma n)$ and length $O(n^{7/12})$, and on the terminal part the fixed-anchor cost is at most $C e^{(1+2\eta)n}$ with length $\le e^{-\gamma n/4}$. Shrink $\kappa$ if necessary. At the high leaves the sine term has log cost $O(1+\sqrt n)$ and is negligible. Choose $\chi<\kappa/4$ in NHI50-5 §1. Then both growing terms have modulus at least $e^{(1-2\chi)n}$ and (1) gives, after propagation across the finitely many edges and freezing the lows,
\[
                      |P_a(v)-\theta P_b(u)|
                                 \le e^{-c_6 n}|P_a(v)|,           \tag{8}
\]
with $|\theta|=1$. The freezing error is relatively exponentially small since the logarithmic derivatives of the pure factor in the low argument are uniformly bounded there.

## 4. Constants and contradiction

The low small-motion exponents can first be fixed from polynomial pressure and Beurling at levels at least $n/2$. Select the growing comparison depth exponent, yielding $\kappa$ independently of all sufficiently small $\eta$. Next take $\chi$, the fixed terminal width $\varrho$, upper cutoff slack $\eta$ and modulus constant $K$ as in NHI50-5 §1. Choose the weak derivative exponents sufficiently small depending on the low clock bound, and allow $\lambda$ as small as needed. Neither these choices nor the absolute saving in (7) for small $\alpha$ require fixing the weak price in advance. Apply N404 with $R=n$, the resulting uniform geometric bounds on the band of NHI50-4, and fixed positive exponent smaller than both errors in (7),(8). It prescribes a fixed $K_1$ and tolerance $\epsilon>0$. Finally take $\alpha$ small enough for $2\alpha<\epsilon/2$ and impose the estimates in (2),(6) on the corresponding fixed enlarged rings. NHI50-5 may use this single $\alpha$ for the weak-history split.

Conclusion (1) of NHI50-3 contradicts (1) of NHI50-5 on the stated positive normalized mass. Thus the cheap weak-history case has zero normalized limsup. In the divergent alternative the simultaneous **other signed instant** of NHI50-5 must occur on a positive normalized set. This proof does not identify the two different signed times. The external estimates use the physical compact-source remainder and both true weights and would fail for the genuine R998 incident belt as in NRY47-6.
