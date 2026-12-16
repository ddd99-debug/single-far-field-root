# NHD38-03. Simultaneous rate selection and the derivative depth

Write $N=2^j$ as in N245. Use either sign by itself. Write $d_s$ for the capacity of $K_s^\sigma$, $\ell_s$ its outer radius, $D=1+\log(1/\ell_{2N})$. The radii and capacities for the two signs agree by reflection. Set
\[
   \Delta_j=\log(d_{N/2}/d_{2N}),\qquad
   \Gamma_j=\max(N^{-1},C_*\sqrt{\Delta_j}).
\]
The capacity increment tends to zero on a suitable common sequence of blocks. On that sequence one has, with some $\alpha>0$, $\epsilon<\alpha/4$, $p=21/20$,
\[
 \begin{split}
 \Gamma_j&=o(e^{\epsilon D}/\sqrt j),\qquad \Gamma_j=o(1),\\
 N^{-1}\int_N^{2N} B_q\,dq&=o(e^{-\alpha D}/j),\qquad
 B_q=\int_{\mathbb T}(U_q^*)^p\,dm,                                    \tag{1}\\
 A_j&=o(e^{-\alpha D}/j).
 \end{split}
\]
Here $U_q$ is the single-sign Poisson majorant of NHA37-reverse, $U_q^*$ its boundary function. The area quantity $A_j$ is specified below. These selections have full logarithmic density in the block index $j$ with errors tending to zero sufficiently slowly, so one may intersect them with the selections in N245.

For the first line note $\sum_{j\le J}\Delta_j=o(J)$ by telescoping and $D=o(j)$. Also $\sum_j e^{-2\epsilon D}\Delta_j<\infty$, by summing boundedly overlapping increments in $\log(1/d)$ with the decreasing exponential weight evaluated at their upper endpoints, using capacity comparability. These assertions give both selections by Markov's inequality in the weight $1/j$ and a diagonal choice of slow errors.

For the second line one can insert $e^{c D_s}$ in the integrated estimate (7) of NDT28-area for a fixed sufficiently small $c>0$. Indeed on the contributing physical image $|b|\le C\ell_s$, so that $e^{c D_s}\le C'|b|^{-c}$. Use the same bound by the length of the allowed $s$ interval at each $b$, and integrate against this locally integrable weight. The small disk refinement of §2 there persists. The cross-term arguments in (8), (9) are unchanged since the inserted weight is angularly constant at fixed $s$. In NHF29-envelope §1 the corresponding bound for $R_0^2$ is therefore valid with that weight. For $R_1$ interpolate the exponentially weighted squared bound with the **unweighted** support bound there, obtaining the same $8/5$ power estimate with the weight $e^{(4c/5)D_s}$. By the derivation of $U_q$ in NHA37-reverse, the assertion follows after using $D_{2N}\le C D_s$ on the block (convexity of the log radial maximum as in NHA37-clocks) and absorbing the divisor $D_s$ by decreasing the exponent. In detail the integrated bound through $2^J$ for the resulting weighted means in $ds/s$ is $o(\log J)$, giving (1) by selection with weight $1/j$.

## The area and the cone

Use either $M=C_0N\log j$ or $M=C_0Nj$, and put
\[
 P_M(b)=\log^+\big(N^{1/2}\|H_\sigma(\cdot,b)\|_{L^4(1/4<|t|<10M)}\big)+c_M
\]
on both turns in the small physical disk, where $0\le c_M=O(\log j)$. A smooth spatial cutoff, identically one sufficiently near zero, may extend this to zero outside the disk. All prices at least $N/2$ are in the uncut region for late blocks by compact-parameter estimates. For $A_j$ take the sum, for the two signs and both cones, of the area of the set $N/2\le P_M(b)\le 3N$ for which at some $q\in[N,2N]$ the point lies in the single-sign exterior and $g_q^\sigma(b)\ge e^{-N}$. This last restriction holds already for $q=2N$ if it holds for some $q$, by monotonicity. The area integral is measurable.

The overlaps of these sets among blocks are bounded. Indeed for a point in this set the radial parameter path for $K_{2N}^\sigma$ to it has length $O(1+N)$ with short price $\le2N$, as in NHA37-clocks §2. Propagation to a future cone gives $P_{M'}(b)\le 2N+C\sqrt{N'j'}+C\log(N'+N)$. Thus for $N'\ge 8N$ it cannot contribute to the later area. Also $|b|\le \ell_{N/3}$ by propagation along the straight physical radius from a fixed surrounding circle as in that proof. Hence $e^{c'D}\le C|b|^{-c}$ here for small $c'>0$ by $D\le C D_{N/3}$. Integrating on physical area with the bounded overlaps gives $\sum_j e^{c'D}A_j<\infty$, implying (1), reducing $\alpha$ as needed. Points with $0\le g_q^\sigma<e^{-N}$ at fixed $q$ may be restored at negligible **clock** cost. Indeed their expected occupation from any of the fixed starts is $O(e^{-N})$ by the $Cg_q^\sigma$ bound in NHA37-clocks. They need a separate treatment for area arguments, supplied just below.

In fact remove the part of the motion after the **first** $g_q^\sigma(X)=e^{-N}$ whenever a price rise is being used. Outside probability $O(e^{-N/2})$ it never gets back to $g_q^\sigma=e^{-N/2}$ before its short stop, by optional sampling of the Green function. Its remaining clock in the prescribed small disk has expectation $O(e^{-N/2})$ on the no-return event by the preceding occupation bound. On the no-return event $X$ remains inside that disk by the disk distortion bound. Thus with exponentially small error its remaining time is $\le e^{-N/4}$. On the rising intervals of NHD38-02 we have even the crude gradient bound $|\nabla P_M|\le N^C$ by integrating from the specified small actual anchor as in NHA37-displacement §2. The oscillation bound of NHD38-02 §1 applied after this stopping time makes any net gain of one unit on a subinterval there negligible. We may consequently keep, for example, the first three quarters of the prescribed ascent before reaching that small Green level. No uniform area decay in a vanishing boundary collar has been used.

## Improved depth estimate

Use the conformal parameters of NLG37-low, now for a single sign. The normalized holomorphic inclusion from the disk for $K_{N/2}^\sigma$ to that for $K_{2N}^\sigma$ fixes 0 and has derivative $e^{-\Delta_j}$. If $F$ is this inclusion, Schwarz–Pick applied to $F(z)/z$ gives
\[
                     |F(z)-z|\le 2\Delta_j/(1-|z|).
\]
On $|z|=1-\Gamma_j/4$ Rouché's theorem therefore includes the disk $|w|\le 1-\Gamma_j/2$ in its image for large fixed $C_*$. Hence the Green function for $K_{2N}^\sigma$ on $K_{N/2}^\sigma$ is at most $\Gamma_j$, and the same holds for $K_q^\sigma$ by monotonicity.

On the radial path in the disk of $K_q^\sigma$ up to $g_q^\sigma=2\Gamma_j$, the physical short test is bounded by $e^{N/2}$ in the small physical disk. The path from the fixed surrounding annulus has length $O(1+\log N)$ by distortion since $\Gamma_j\ge N^{-1}$. The ordered propagation of NDT28-area §3 gives
$P_M\le N/2+C\sqrt{Nj}+C\log N$ on this Green level. On the terminal boundary NHA37-reverse gives $P_M\le q+C(1+(M/N)^{16}+\log j)+U_q^*$ using the cone area and including the price shift. By the same Poisson comparison, now in the annulus $0<g_q^\sigma<2\Gamma_j$,
\[
             P_M\le q+C(1+(M/N)^{16}+\log j)+U_q
                         -cN g_q^\sigma/\Gamma_j .                    \tag{2}
\]
The comparison follows by subharmonicity of the log norm and the integrable radial bound in NHA37-reverse, or by using its weighted sup in place of the log norm on both boundaries. The inner boundary has room for the negative Green term by taking $c$ small and using $U_q\ge0$. In the exterior where $g_q^\sigma\ge 2\Gamma_j$ the same radial propagation bounds the price below $3N/4$ by using only the earlier portion, or by the compact-parameter bound. In particular a layer $P_M\ge q-o(N)$ must have $g_q^\sigma<2\Gamma_j$.
