# Confinement of the full physical error and a necessary budget for one level

Work under (S1), with the same incident field, fixed envelope, room, reference chart and compact smooth family. Write $s$ for distance on $\Sigma$ from the seam, $\chi$ for the complex physical trace, or equivalently its real pair. All $L^2$ norms on faces use true area measure.

The following strengthens (S2). For every fixed $0<a<1$ and $0<\eta<1-a$,
$$
 \|F_f-F_i\|_\infty\le C_\eta\tau R^{(1-\eta)/2},
 \qquad
 \|\chi_f-\chi_i\|_{L^2(s>R^a)}
              \le C_{a,\eta}\tau R^{(1-a-\eta)/2}.                 \tag{K1}
$$
In the first estimate any $0<\eta<1$ works. The second estimate is in operator norm against the whole unit ball of $L^2$ tests on the indicated shrinking complement. Constants can depend on $p,C_0$. There is no lower bound required for the smallest active scale. 

If $C=i\,\mathrm{Id}+J_c$ with compact $J_c$, in particular for (C3), every level satisfying (S1) obeys
$$
 \Phi_i-\Phi_f
  =4\!\left(\|\mathbf1_{s\le R^a}\chi_i\|_2^2-
             \|\mathbf1_{s\le R^a}\chi_f\|_2^2\right)+o(\tau^2).
                                                                    \tag{K2}
$$
Thus for a fixed relative decrease $\Phi_f\le \xi\Phi_i$ with $0\le\xi<1$, at least $(1-\xi)/4-o(1)$ of the initial loss in units of $\Phi_i$ must already occur as squared physical trace inside **every** one of these collars. Equivalently, if even one such normalized squared trace stays below $(1-\xi)/4$ by a fixed amount, any decomposition achieving that relative decrease with maximum radius $R\to0$ must have $\sum_\mu r_\mu^p\|h_\mu\|_{C^1}/\sqrt{\Phi_i}\to\infty$ for every fixed finite $p\ge0$. These conclusions allow arbitrary signs and sizes of the individual changes within (S1), not just moment tests.

## K1. The dual gain on exterior volume sources

Use (S9)–(S11). If $f$ is supported in $E$ at distance at most $C H$ from the edge, then
$$
             \left|\int_E W f\right|\le C'\tau H^{1/2}\|f\|_2.     \tag{K3}
$$
In fact solve the outgoing Dirichlet problem on $E$ with forcing $f$ and zero trace. The $H^1$ norm of its solution $z$ in the working truncation is $O(H\|f\|_2)$. In the dual estimate a test with zero trace has $L^2$ norm in this collar bounded by $C H$ times its $H^1$ norm by integrating from a face in flattened quadrant coordinates. Apply the bounded inverse of the truncated form from G2 on the full dual space. By G2 the local $H^2$ bound up to the boundary is $O(\|f\|_2)$. The multiplicative trace estimate applied to the first derivatives gives $\|\partial_n z\|_{L^2(\partial E)}\le C H^{1/2}\|f\|_2$. Pair with $W$ by Green's identity using symmetry on the truncating sphere. The trace of $W$ is zero on $M\Sigma$ and equals $\chi_f-\chi_i$ on $\Sigma$, giving (K3) by (G1).

## K2. Uniform control of jets for tests approaching the edge

Take $l=R^a$ and $H=R^{1-\eta}$. We need (S4) uniformly on a new class of input jets. The label $L$ below still denotes $-\Delta-1$. The $l$-scaled angular norm is
$$
          |v|_{k,l}^2=\sum_{j=0}^k\|(l\partial_\theta)^j v\|_2^2
$$
on the arclength circle, with the same notation when the $L^2$ norm also includes $s,y$ of S2. Let $S_l$ multiply jet component $j$ by $l^j$. For an arbitrary integer $J$ we can prescribe $\mathcal JY_H=g$ as in S2 with
$$
 \|LY_H\|_2\le C|S_l g|_{m,l},\qquad
 \operatorname{supp}(LY_H)\subset\overline E\cap\{d\le C H\},\qquad
 \|Y_H\|_{C^{J+2}(\mathrm{tube})}\le C H^{-(J+4)}|S_l g|_{m,l},       \tag{K4}
$$
for some fixed integer $m$. Here $d$ and the tube use the physical coordinates of S2. Only small $R$ is needed. We give the rescaled construction because using the unscaled high angular norms of $g$ in (S4) would not suffice.

For $0<h\le H$ use $W_h v$ from S2b. It has right hand side of $L^2$ norm $\le C|v|_{0,l}$ supported in the exterior sector at $d\asymp h$. As before the approximation with profiles $P_j$ has exactly the requested scaled jet, but cut it off now at a fixed small multiple of $l$ by $\chi_0(d/l)$ with $\chi_0=1$ near zero. We claim for a fixed $q=J+10$,
$$
 |(S_h\mathcal J W_h-\mathrm{Id})v|_{k,l}
       \le C_k (h/l)^{1/2}|v|_{k+q,l}.                             \tag{K5}
$$

Indeed for the residual $R_h$ of this approximation,
$$
                  |R_h|_{k,l}\le C_k(h/l)|v|_{k+2,l}.
$$
Put $z=d/h$. Transverse principal errors and first order errors without angular derivatives are bounded by $C(1+z)^{-2}$ times the amplitudes, the mass term by $Ch(1+z)^{-1}$. Their transverse $L^2$ cost is $O(h)$. One angular derivative on the amplitudes costs $l^{-1}$ and the accompanying transverse first derivative has profile $O((1+z)^{-2})$. Two angular derivatives give $O(h l^{-2}(1+z)^{-1})$, at transverse $L^2$ cost $O((h/l)^2\sqrt{1+\log(l/h)})$. Differentiating the cutoff contributes at most $O(h^2/l^3)$ on $d\asymp l$, at cost $O((h/l)^2)$. Applying $(l\partial_\theta)^k$ preserves coefficient bounds and uses at most $k+2$ scaled derivatives. On $d\le C h$, for any fixed transverse order $i$, further scaled transverse derivatives $h\partial_s,h\partial_y$ of the residual preserve the bound $C_{i,k} l^{-1}|v|_{k+2,l}$ in $L^\infty_{s,y}L^2_\theta$. This follows from the profiles and the transverse principal block being constant on the edge for all $\theta$.

Write $Z_h$ for true solution minus approximation. As in S2b, with $T=\partial_\theta$ extended smoothly and tangentially,
$$
 \|(lT)^k Z_h\|_{H^2(\mathrm{working\ ball}\cap G)}
                 \le C_k(h/l)|v|_{k+2,l}.                           \tag{K6}
$$
This uses the smooth exterior estimate, commuting the compactly supported tangential field. Lower commutator terms involve at most two derivatives of lower powers with bounded coefficients since $l\le1$.

Fix $0<\epsilon<1$ so small that $h^{-\epsilon}\le(l/h)^{1/2}$ for all $h\le H$, possible since $1-\eta>a$. Apply the two-dimensional embedding $H^2\hookrightarrow C^{0,1-\epsilon}$ on a fixed half rectangle, first at each $\theta$, then integrate squares. Zero wall trace and (K6) give
$$
 \sup_{d\le Ch}\|(l\partial_\theta)^k Z_h(s,y,\cdot)\|_{L^2_\theta}
        \le C_k h^{1-\epsilon}(h/l)|v|_{k+2,l}.
$$
Rescale only the transverse variables by $h$. The scaled $L^2_\theta H^2_{\rm trans}$ norm of $(l\partial_\theta)^k Z_h$ is bounded by $C_k h^{1-\epsilon}(h/l)|v|_{k+2,l}$ by (K6) for second derivatives (gaining $h$), the last display for order zero and interpolation. Use the equation with transverse principal block on nested half disks at each $\theta$, then integrate in $\theta$. To pass to $H^{j+2}$ use the transverse $H^j$ norm of the scaled source. Its residual part costs $C_{j,k}h^2/l$ times $|v|_{k+2,l}$. The mixed terms use one extra scaled angular derivative and transverse order $j+1$, the pure angular terms two extra and transverse order $j$, with bounded factors since $h/l\le1$. Commuting $(l\partial_\theta)^k$ through the transverse coefficients also gives transverse order $j+2$ with strictly fewer angular derivatives. Induct on transverse order and within each order on $k$, shrinking disks finitely many times. At order $j+2$ the bound is $C_{j,k}h^{1-\epsilon}(h/l)|v|_{k+3+j,l}$, since for $j=1$ at most $k+4$ scaled derivatives occur and for $j\ge2$ the count is at most $\max(k+1+3+j-1,k+2+3+j-2,k+2)$ apart from the lower $k$ terms. Use order $J+3$ and transverse embedding for point derivatives through order $J+1$, losing a factor $h^{-1}$ in $S_h\mathcal J$. This proves (K5).

We also have $\|W_h v\|_{C^{J+2}(\mathrm{tube})}\le C h^{-M}|v|_{M,l}$, $M=J+4$, from the ordinary three-dimensional $H^{M+2}$ estimate as in (S6), since $h\le l$. Use $b=2J+1$ as in S2c, now with
$$
 P_h w=W_h\sum_{i=0}^b(-\mathcal E_h)^i S_h S_l^{-1} w,
 \qquad\mathcal E_h=S_h\mathcal J W_h-\mathrm{Id}.
$$
The residual of $S_l\mathcal J P_h-\mathrm{Id}$ has norm at most $C_k(h/l)|w|_{k+Q,l}$ in $|\cdot|_{k,l}$, by telescoping and $(l/h)^J(h/l)^{(b+1)/2}=h/l$, with $Q=(b+1)q+M$. The source of $P_h$ costs $C|w|_{Q,l}$ in $L^2$ and its $C^{J+2}$ cost is $\le C h^{-M}|w|_{Q,l}$.

Group angular Fourier modes into dyadic blocks $w_n$ where $2^n\le1+l|\xi|<2^{n+1}$, $n\ge0$, with $\xi$ the angular frequency. Use $h_n=H2^{-Bn}$ with $B>Q+2$ and $m>BM+Q+3$. The defect of $S_l\mathcal J\sum_n P_{h_n}w_n$ from $w$ has $|\cdot|_{m,l}$ norm at most
$$
  C_m (H/l) \sum_{n\ge0}2^{(Q-B)n}|w_n|_{m,l}
             \le C_m'(H/l)|w|_{m,l}.
$$
The bound uses scaled $L^2$ derivatives on whole blocks, so no factor for the number of frequencies enters. The inverse has norm at most two for small $R$. Use the corrected input for the target $S_l g$. Absolute summation by the choice of $m$ gives (K4). The source vanishes in the sector next to the buried face, so all derivatives of the equation needed for the zero-jet induction in S3 vanish at the rim.

## K3. Tests of the whole face outside the enlarged collar

In the smooth exterior of the initial material take the outgoing S3 test $Y$ with $LY=\psi\delta_\Sigma$, where $\|\psi\|_2\le1$ and $\psi$ is supported at face distances at least $l$ from the seam. Then
$$
 |S_l\mathcal JY|_{m,l}\le C_m l^{-1/2},\qquad
 \|Y\|_{C^{J+2}(d<c l)}\le C_J l^{-J-3}.                            \tag{K7}
$$
To see the first assertion split $\psi$ into dyadic pieces supported at face distances $D$ to $2D$ for $l\le D$ small, with a last piece away from the edge. Each corresponding solution $Y_D$ has $H^1$ norm on the working ball at most $C\sqrt D\|\psi_D\|_2$ for the near pieces. Indeed the dual test has zero wall values, so its $L^2$ norm in the tube of radius $C D$ is at most $C'D$ times the $H^1$ norm by transverse integration. The rescaled trace inequality there gives the factor $\sqrt D$ on this part of $\Sigma$. Use the bounded exterior inverse. On $d<c'D$ the field is homogeneous and has $L^2$ norm $\le C D^{3/2}\|\psi_D\|_2$ again by vanishing on the wall. Cover the edge by boxes of size comparable with $D$, bounded overlap also after a small enlargement. On these boxes, uniform smooth-wall estimates in rescaled variables bound each fixed derivative of the rescaled solution in supremum norm by $C D^{-3/2}$ times its physical $L^2$ norm in the enlarged box. Thus derivatives of order $j+1+k$ restricted to the edge cost $C D^{-j-1-k}D^{1/2}\|\psi_D\|_2$ in angular $L^2$ by squaring, integrating on the segments and summing. Multiplication by $l^{j+k}$ and geometric summation give (K7). The second bound follows by the same box estimates without integrating. The last piece uses fixed-scale estimates. For far-field tests of S3 both right sides in (K7) may be replaced by fixed constants.

Use (K4) with $g=\mathcal JY$. Put $A_l=l^{-1/2}$ for the face tests and $A_l=1$ for the far-field tests. From (K3) we have $|\ell(Y_H)|\le C\tau\sqrt H A_l$. In the whole tube $d\le K R<c l$ the jet argument of S3 gives
$$
           |Y-Y_H|+|\nabla(Y-Y_H)|\le C A_l H^{-M}d^{J+1}
$$
by (K4), (K7). Apply (S10)–(S11) as in S3 to get $|\ell(Y-Y_H)|\le C A_l \tau H^{-M}R^{J+1-p}$. Choose $J$ large enough that $J+1-p-(1-\eta)(J+4)\ge (1-\eta)/2$. This proves (K1) by duality and the S3 far-field identity.

## K4. Relative decrease

Use (D3), proved below, for the two physical quadratures at the endpoints. Pass to any subsequence, then a further subsequence where both normalized $t$'s have the same weak limit by (S3), and likewise the two normalized $\chi$'s. The normalized remainders $(t-2\chi)/\tau$ from (D3) are precompact in $L^2$ and therefore converge strongly to a common limit. The correction $J_c$ is compact. Expanding the squared norms and pairing weak and strong limits gives
$$
    \Phi_i-\Phi_f=4(\|\chi_i\|_2^2-\|\chi_f\|_2^2)+o(\tau^2)
$$
on every such subsequence, hence on the full sequence. The difference of the squared norms outside the enlarged collar is $o(\tau^2)$ by (K1) and (G1). This proves (K2) and the stated consequences by contradiction on a bounded-budget subsequence. The argument does not assume that the error of either endpoint has an asymptotic profile on one scale.
