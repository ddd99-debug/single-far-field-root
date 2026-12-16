# NDT44-02. A holomorphic numerator for inverse velocity at a tilted pole

Use a genuine adjacent pair of low vertices with a direct pole above each as in N299. In the $a,c$ physical convention let the two pole coordinates be $A,C$. Use $h=k/2>0$, $x=\phi(a),y=\phi(c)$. Work on a restricted common terminal event with separated low limiting points. Keep the finite active and subpower conclusions of N321, N297 and NCY43-17. In this note primes on $A,C$ as functions of their own inputs are in physical coordinates. The list and all ordinary analytic derivatives are taken on the actual lift. We show there are holomorphic scalars $J,D$, neither identically zero, such that
\[
                J\,da=D\,dc .                                      \tag{1}
\]
Along the common event, up to first $|C|=e^j$, the following upper bounds hold eventually:
\[
       \log^+ |J|\le K e^j,\qquad
       \log^+ |D|\le K e^j+b_c+O(b_c^{3/4}),                        \tag{2}
\]
where $b_c$ is the running negative log disk depth of $y$ with a floor of one. At earlier fixed chart portions increase $K$ as necessary. More precisely the second bound uses the instantaneous $b_c$ with its usual running-maximum replacement. No lower bound at all is imposed on a pressure determinant. In particular ramification of $c$ over $a$ has not been treated as a removable singularity of $da/dc$.

## 1. Prices used here

On this event the two log heights have limiting ratio one by NCY43-08. Use $C$ as tag. At its real width $W$ both low running depths are arbitrarily large multiples of $\log W$ eventually: at some earlier position the tag modulus exceeds $W/2$, and the subpower envelope of N321 and expansion give this assertion. Every high modulus on the whole prefix is at most $W^{1+o(1)}$ by the strip bound and the log ratios. Similarly at first radius $S=e^j$, both high moduli on the prefix are at most $S^{1+o(1)}$. At such times the width has logarithm $\sim j$, by the strip estimate.

We need the following estimates **without** assuming comparable low depths. For both end arguments and both true entries the exterior derivative and value on $T_0\le|q|\le e^{(1+\delta)j}$ have log upper bound $K e^j$ on the prefix to the first radius, with fixed sufficiently small $\delta>0$. The low memories there have the same bound. Also the signed real positions of $A$ on any width prefix are $O(W)$; the converse bound for $C$ using the $A$ width holds as well. We give the details of the change in NCY43-19 (4).

In either observation $S=e^j$ (tagged radius or integer log width) cut **separately** at first passage of each low running depth through $K' j$, for sufficiently large fixed $K'$. Up to its own cutoff each input's earlier high moduli are $e^{o(j)}$ by N321 applied to that input. Equivalently, the width achieved by either high before that cut is $e^{o(j)}$ by equal log ratios and the compact earlier portions. The two separate NCY43-05 estimates thus bound the exterior and anchor log prices by $o(e^j)$ up to the respective cutoffs, using the enlarged test scale and depth cutoff above $2K'j$ and a floor $e^{j/2}$ on the real budget. This does not require knowing the final position of either low slot. On the part beyond its own cutoff the tag $C$ controls the test derivative at $c$ by the stopped estimate of NCY43-19 §2 with budget given by its actual real maximum and an $o(e^j)$ floor, then gives the fixed primitive there. The low-moment and drift estimates are those for the $c$ slot alone.

Next control the full low-edge memories, throughout the prefix, from the just bounded anchor at $c$, reading (3) of NCY43-08 in the reverse direction. Use the fixed total common-law clock and drift localization of NCY43-18 §1 and the ordinary stopped linear bound there. With caps $e^{K_0 e^j}$ for the known anchor and $e^{K_0 e^j+j^2}$ for the memory estimate, the losses are summable. This also gives the first low anchor. Finally at $a$ beyond its **own** cutoff use this known primitive at the fixed test and the same stopped exterior transfer. The only small-clock factor needed in the last estimate is that of $a$ after its own cutoff. Polynomial losses in $e^j$ in the exterior norm and the kernel derivative estimates are absorbed as in NCY43-19 §2. The common-law argument there and the likelihood localization are unchanged. Thus the stated log bounds follow, and the true exponential identity at the other high tag gives the real bounds since its sine logarithm is $o(e^j)$. Integer log widths give the whole-prefix conclusions by monotonicity. The order of these estimates avoids replacing independent depth cutoffs by the first one of the pair.

## 2. The scalars

On each low end keep the external weighted field with the sign of its actual root. Write $U(a,t)$ for the first, with $U(a,A)=0$ and $\widetilde U(c,t)$ for the second with $\widetilde U(c,C)=0$. Use a common low-edge field $Z(a,c)$ scaled by the nonzero incidence so that the free $a$ term has coefficient one relative to $U$ and the free $c$ term has coefficient $s$ relative to $\widetilde U$, as in NDT44-01 (2). Put
\[
 p=U_t(a,A),\quad q=U_{tt}(a,A),\quad
 P=\widetilde U_t(c,C),\qquad
 B=Z_a-U_a(a,A),\quad \widetilde B=s^{-1}Z_c-\widetilde U_c(c,C).
\]
All columns have two components. Equations on the actual lift give
\[
 \begin{split}
 Z_a&=B-p A'(a),\quad Z_c=s(\widetilde B-P C'(c)),\\
 Z_a\,da+Z_c\,dc&=0,\qquad dp=q\,dA,\qquad
 dB=L\,da-I p\,dA,\\
 I&=J_a(c)-J_a(A),\qquad J_a'(t)=V(a,t).
 \end{split}                                                       \tag{3}
\]
The derivative $C'(c)$ on the lifted tail is holomorphic on the chart where there is only one separated high output at $c$. Such a chart exists eventually by NCY43-17, the finite active collar and countable restart. Use the whole high cluster test with a gap and all other output bounds before any stopping. At each ordinary position on the tail, Harnack of the full active height at $y$ and the finite Blaschke estimate give a single high graph on a disk of radius $\delta' t(y)$ in the disk coordinate. Thus
\[
         \log^+ |C'(c)|\le b_c+O(b_c^{3/4}+j)
\]
on these prefixes, by Cauchy and the lower cone bound for $|\psi'(y)|$ in NCY43-14. This is the only unbounded velocity needed in the numerator.

The coefficients $B,\widetilde B,p,q,P,L,I$ themselves all have log upper bound $K e^j$. We specify the cancellation for the two regular derivatives to justify this claim at the moving pole. Write $F(a)=Z^0(a,T)$ for the weighted cosine at a fixed exterior test and use the true determinations at the first endpoint, so $U(a,t)=Z^0(a,t)+R(a,t)$ with the explicit weighted entire half-sum, including its sign, in $R$. Along exterior test paths to $A$,
\[
 U_a(a,t)-F'(a)=R_a(a,t)+\int_T^t V(a,v)Z^0(a,v)\,dv.
\]
The moving derivatives at the large argument are partials at a fixed test. The growth bound in §1 and the real bounds on $A$ give the required cost, by fixed exterior radius, path length polynomial in $e^j$ and the true subexponential sine estimate with derivatives. In the second partial subtract also $J_a(t)F'(a)$ with $J_a(t)=\int_T^t V(a,v)dv$. The remaining terms are $R_{aa}$, the integral with $V_a$ and the ordered integral with $V$ twice, again with this bound. Near the fixed low edge the same subtractions follow by differentiating the analytic memory representation of NDT44-01 (2), with buffered evaluations. Therefore $B$ is bounded at the claimed scale, and $Z_{aa}-U_{aa}(a,A)=I F'(a)$ plus a column at this same scale. Since $F'=-p A'-(U_a-F')$, differentiating $B$ along the lift gives the last relation in (3) with the asserted bound on $L$. The $c$ endpoint is treated with its own fixed anchor and incidence. These formulas require neither a limiting mark nor terminal regularity of an unweighted pressure. They concern holomorphic germs with coherent signs at each ordinary stage. One can use a simply connected tube along the lift or the covering retaining the sign determinations; moduli in the estimates are unaffected.

If $\det(p,B)\not\equiv0$ take
\[
               J=\det(p,B),\qquad D=-\det(p,Z_c).
\]
Then (1) and (2) hold. If this determinant vanishes identically and $B\not\equiv0$, put $R_*=\det(B,q)$ and $S_*=\det(L,p)$. The independence $\det(p,q)\not\equiv0$ of N161 applies on actual ordinary chart portions by the mixed equation and Cauchy uniqueness, so $R_*\not\equiv0$. Differentiating $\det(B,p)=0$ gives $R_*\,dA=-S_*\,da$. Hence use a nonzero component of $J=R_*B+S_* p$, and the same component of $D=-R_* Z_c$. Such a component exists since $Z_a$ cannot vanish identically along this noncharacteristic zero germ. If $B\equiv0$, $I\not\equiv0$ by the separated $a,c$ limits and $A\to\infty$. Now $L\,da=I p\,dA$ and $Z_a=-p A'$. Use a nonidentically zero component of $J=-L,\ D=-I Z_c$. In all cases retain the actual increasing-lifetime charts, countably many choices of component and initial chart, with the same nonconstant projections. Germ identities continue on those charts. This proves (1),(2).

In particular (1) clears inverse ramification using true wave expressions even when the first input has a pole, at a cost in log modulus proportional to the real width plus the depth of the **second** input. The resulting scale need not be as small as that second depth. No analogous estimate has been established for an arbitrary finite string of unmarked intermediate vertices.