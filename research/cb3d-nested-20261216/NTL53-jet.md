# NTL53-01. The penultimate pressure jet has a linear-scale lower test at all possible first-loss orders

Work in the actual finite expanding alternative of N371, N396. Write $m$ for the shortest positive directed distance from an ordinary mark to an ordinary mark. Consider a positive-measure test of unpriced paths of directed length $m+1$ from a genuine mark. The arguments below apply to the final step of any fixed-length such unpriced test for which the stated pressure estimates hold. The application of the result to the earlier angular controls in NTL53-03 will use length $m+1$.

Use the notation of NPR47-04, writing $\ell$ for its contact order, $a=a_0,\ldots,a_b=u,c$ for the low physical positions, $A$ for the initial ordinary opposite, and $w$ for the centered log angle of $c$. Write
\[
  Z(u,t),\quad W(a,d),\quad P_j=Z_{t^j}(u,c),\quad p_j=W_{d^j}(a,A),
       \qquad P=P_1,\quad p=p_1
\]
with the constant incidence normalizations there. The intrinsic remote data $G(t)$ have coefficient one in $Z(u,t)$. The superscript $1$ denotes the first entry, chosen to give $p^1\ne0$ with terminal clearance. Let $R_l$ be the $l$th derivative of the scalar residual using the ordinary inverse in entry 1. Write $h_l$ for the $l$th derivative of the ordinary graph of entry 2 over entry 1 at its zero. In particular
\[
           h_1=p^2/p^1,\qquad h_2=\det(p,p_2)/(p^1)^3\ne0 .
\]
The nonzero regular pressure pivots have nonzero terminal limits a.s. Use the terminal frozen profiles of N376, with the actual last-slot data in $Z_*(t)$ still varying intrinsically. Let $\widehat R_l(t)$ denote the $l$th physical derivative of their scalar residual, using the local solution $W_*^1(\widehat A(t))=Z_*^1(t)$ on the same small component. In particular $\widehat R_0$ is the residual itself. The quantity tested in this note is
\[
                    J(w)=\widehat R_{\ell-1}(c(w)).
\]
No transversal continuation of a low motion through the omitted set is used.

Put $D(N)=\sqrt{(1+N)\log\log(N+10)}$, $D_j(N)=D(N)\log^j(N+10)$. Consider first hits of $\Im w=R=2^{-N}$ on the terminal path with horizontal offset $\le R$ from its final angle. Call the center $w_0$ on such a hit. The following lower test holds for all sufficiently large such $N$ on an eligible member:
\[
             \sup_{|w-w_0|<R/32}|J(w)|
                           \ \ge\ R\exp(-C D_4(N)).                \tag{1}
\]
Here eligibility has the precise selection meaning below. The constant may depend on the observed terminal diagram. The proof treats orders $1,2,4$, including the collinear pressure case at order two.

## 1. Selection and envelopes

Use tests invariant under shortening in the sense of N361, including any prior positive-measure restriction of the terminal event expressing a purported failure of the final geometric conclusion. Fix length, contact order and regular chart choices by countable tests. The last edge on an unpriced word has an infinite incoming list whenever nonempty a.s., by N371 and NPR47-07. This remains true with the specified restrictions on its realizing prefixes, even if several presentations exist for one edge. Select a member and its finite support as in NPR47-05–07, taking distinct starting marks where needed by the finite forward degree. For $\ell\ge5$ there is no loss by NCC48-02, and order 3 is excluded by NPR47-04. Thus a positive failure test leaves one of the following.

* At order 1 the intrinsic $G'$ has bound $\exp(CD(N))$ and the first residual is nonzero as a germ.
* At order 2 either $G'$ is a regular analytic state evaluation on a finite supporting diagram, or the selected member has
\[
       P=\lambda p,\qquad dA=\Theta\,dc,\qquad
       \Theta\ \text{regular},\qquad \lambda-\Theta\not\equiv0 .   \tag{2}
\]
Indeed independent pressure directions and the identical-$E$ case give the regular evaluation by NPR47-05. Otherwise the collinear difference $\gamma p$ supplies (2) by the calculation there. In (2) $\lambda=P^1/p^1$ need not have a limit. The nonzero residual $R_2$ is a regular nonzero factor times $\lambda(\Theta-\lambda)$.
* At order 4 both $G',G''$ are regular on a finite supporting diagram by NCC48-01. Here $dA=\lambda dc$, $\lambda$ regular. One can retain the upper bound on $R_4$ from NPR47-05–07 on the chosen member.

The support calculations give at the actual path points of height $S$, with $N_S=\log(1/S)$,
\[
  e^{-C D_2(N_S)}\le |R_\ell|\le e^{C D_2(N_S)} .                    \tag{3}
\]
For clarity the upper bound is the selected estimate of NPR47-07, and the lower uses its two-level logarithmic argument from NPR47-03 §2. The variation controls for these selected finite diagrams do not require a regular family of all the incoming lifts. In (2) both $|\lambda|$ and $|\Theta-\lambda|$ satisfy the lower bound in (3) with adjusted constants, by the upper bound on $G'$ and the regular pressure pivot. At order 2 with regular $G'$ use $|G''|\le e^{CD(N_S)}$. At order 4 use $|G'''|\le e^{CD(N_S)}$ by the derivative argument of NPR47-03 and the regular evaluation of $G''$. At the center also
\[
                         |G^{(4)}|\le R^{-1} e^{C D(N)}           \tag{4}
\]
at order 4 by the relative disk bound in NPR47-05 and Cauchy in the univalent physical image. All statements are on actual ordinary final intervals. Earlier carrier coordinates on the support have heights $\le S$ by forward expansion. The arguments of N347 and NPR47-03 give remaining oscillation of every regular state and every required independent evaluation at most $S e^{C D_2(N_S)}$ on the chosen path. This also follows by including a fixed forward extension to a second mark, with NPR47-07 for its height ratios. The intrinsic component condition of N376 §1 and the fixed pressure pivot hold on $|w-w_0|<R/8$ by the same scalar superlevel tests as N400 §1.

The selection above suffices to refute a positive-measure failure of the angular displacement estimate, by imposing that failure **before** taking the list. No uniform lower bound over the whole conditional law or a choice of a member depending on a later fresh trial is made.

## 2. First-order transfer through the terminal state

At each actual path point compare the terminal-frozen and current ordinary profiles, retaining exactly the intrinsic last data at $t=c$. In estimates of this section write $O_j(R^q)$ for $O(R^q e^{C D_j(N)})$. Such bounds also hold along the portion from the center until its first displacement $R/64$ in $w$, with adjusted constants. By the endpoint oscillation estimates and the separated profile formulas, the mark inverse and the ordinary graph derivatives change by $O_2(R)$. For $P_1$ the leading $G'$ cancels in the difference. More generally
\[
  \widehat P_j-P_j=O_2(R)(1+\sum_{l<j}|G^{(l)}(c)|)                 \tag{5}
\]
by the scalar lower-jet coefficients of NPR47-04 (2). Here hats on partials mean terminal frozen bases. This is an estimate at a particular test point with its true data, not a continuation of the base profile through $L$.

At order 4 one has the extra bound
\[
                       \widehat h_1-h_1=O_2(R^2).                  \tag{6}
\]
We verify it to avoid differentiating across a terminal point. On this actual motion $dA=\lambda dc$, $dG=G' dc$ with regular state coefficients, and
\[
                          dh_1=h_2 p^1\,dA .
\]
The last equation follows from $dp=p_2\,dA$ at zeros. With total remaining clock $\le R^2 e^{C D_2(N)}$, first-order endpoint expansions with coefficients at the terminal state have errors $O_2(R^2)$. Indeed freeze the coefficients first at the adapted hit, stop at a sufficiently large such clock and at state increments of size $R e^{C' D_2(N)}$. The martingale integral of the coefficient difference has bracket $\le R^4 e^{C''D_2(N)}$, so its maximum is $O_2(R^2)$ almost surely for all large hits by the maximal inequality and summation (absorb a factor $N^2$). Use countably many fixed bounds and the existing pathwise clock and state estimates to remove the stops. Now one may replace the frozen constants by terminal constants with error $O_2(R^2)$. This uses adapted integrals only. Independent intrinsic memory increments at fixed tests have the same first-order expansion.

With stars denoting limits this proves
\[
 \begin{split}
     A-A_* &=\lambda_* (c-c_*)+O_2(R^2),\\
     h_1-h_{1,*}&=h_{2,*}p_*^1(A-A_*)+O_2(R^2),\\
     Z_*^1(c)&=P_*^1(c-c_*)+O_2(R^2).
 \end{split}
\]
The last identity uses the explicit frozen leg with undifferentiated free input $G$ and the intrinsic memories, using $Z_*^1(c_*)=0$ in the terminal-state sense. Since $P_*^1=\lambda_* p_*^1$, Taylor expansion of the regular ordinary graph at first entry zero gives (6). There is no assumed ordinary derivative of a continuation at $c_*$.

At order 1, and at order 2 when $G'$ is regular, the difference $\widehat R_\ell(c)-R_\ell$ is $O_2(R)$ by (5) and the upper bounds in §1. At order 4 it is again $O_2(R)$. Indeed the top term is $P_4^2-h_1P_4^1$ and the remaining polynomial uses jets through order 3 only. Use (5) on $P_4$, and (6) for the coefficient difference multiplying (4). All lower terms are controlled by the $\exp(CD_2)$ bounds for $G$ through order 3. By (3) and the physical coordinate derivative lower bound $|\partial_w c|\ge e^{-C D_2(N)}$ of NPR47-02, the derivative of $J$ at $w_0$ now has modulus $\ge e^{-C D_2(N)}$. Apply Cauchy on the ordinary test disk to obtain (1) in these cases.

## 3. A pressure-direction clock for the remaining order-two case

Use (2). At the center and on the path up to the first displacement $R/64$,
\[
                         \widehat P_1-P_1=O_2(R^2).                \tag{7}
\]
Here the two $G'$ cancel exactly. Write $E=P_1-G'$ and use the separated test formula with $G$ and the intrinsic memories as regular state variables. At a given adapted start with base $u$ frozen, the change $\widehat E_{\rm start}-E$ has vanishing first differential along the actual motion by $Z_{ut}=V Z=0$, as in NPR47-06 §2. The same first-order expansion as in §2 is applicable to $E$ since its regular state differential uses bounded field coefficients and $dG$ as a state increment, not a bound on $G''$. To see (7) directly, evaluate the regular analytic function of the $u$-side and the $c$-side data defining $E$. Its differential in the $u$-side coordinates on the actual motion at the initial state is the mixed-derivative coefficient $V Z=0$ times $du$, including the actual memory equations. Thus its first-order $u$-side increment up to the endpoint is zero with error $O_2(R^2)$ by freezing the differential and the state coefficients at the adapted start. The same holds at every point of the indicated segment by the uniform estimates from that start, or by subtracting the two expansions. Replacing the $c$-side data in that linear comparison by the current ones costs $O_2(R^2)$ by the product of the two displacements. This proves (7) without treating $\lambda$ as regular.

If the supremum of $|J|$ in (1) is below $R e^{-D_4(N)}$, then since $R_1=0$,
\[
      |h_1-\widehat h_1|\le e^{C D_2(N)}
                            (R e^{-D_4(N)}+C R^2 e^{C D_2(N)})       \tag{8}
\]
on this path segment, using (7), $\widehat h_1$ bounded, $P^1=\lambda p^1$ and (3). But a true pressure-direction motion at these scales cannot obey (8).

Use the adapted scalar martingale increment from the center obtained by integrating
\[
                        h_2 p^1(\Theta-\lambda)\,dc .              \tag{9}
\]
This equals $dh_1-h_2 P^1 dc$ on the actual path. Its supremum change on the segment is at least $R e^{-C D_2(N)}$ eventually a.s. Indeed the physical clock before the displacement is at least $R^2 e^{-C D_2(N)}$ by the planar Brownian modulus at the required angular displacement and the physical derivative lower bound on the segment. Its coefficient has lower bound $e^{-C D_2(N)}$. The probability that a planar Brownian motion stays in a disk of radius smaller than the square root of the resulting clock lower bound by a factor $N^2$ is summable in $N$. Use Brownian completion of (9), deterministic lower scales with countable constants and then the actual clock event. The displacement occurs before death since the angular distance to the rim starts at $R$. No terminal event has been imposed when applying the probability bound.

Finally the increments of $\widehat h_1$ agree with those of $\int h_2 P^1 dc$ up to $O_2(R^2)$ throughout the segment. Here are details for adaptedness in this comparison. The regular ordinary graph at the terminal base gives by ordinary Taylor expansion
\[
 \Delta\widehat h_1
       =h_2(\mathrm{start})\,\Delta Z_*^1(c)+O_2(R^2).
\]
The frozen leg formula gives
$\Delta Z_*^1(c)=\Delta G^1+E^1(\mathrm{start})\Delta c+O_2(R^2)$
by first-order expansion of its regular terms at the adapted start, using the intrinsic memory increments at fixed tests and the fact that their coefficients involve $G$, not $G'$. Replacing the terminal opposite coordinates by starting values in the increment of these terms only changes the error by a product of first-order changes. On the actual path $P^1 dc=dG^1+E^1dc$. Integrating $h_2$ against these increments and freezing $h_2,E^1$ first at the start gives precisely the same expression with error $O_2(R^2)$, by the stopped estimates in §2 using the finite state clock of $G$. Hence (8) contradicts the lower bound for (9).

This proves (1) in the remaining case. The argument does not bound $G''$ by a subpower in that case, nor pass an unproved extra power of clearance into the lower jet test.
