# Author-side adversarial checks on the aperture argument

This is a local author-side calculation, not a native referee verdict. It concerns [aperture.md](aperture.md), equations (228)–(250) and the label propagation through (253). I tried to violate the selection by a very high narrow spike, to exploit unbounded $L/S$, to put pressure in the missing angular pieces, to generate a stationary incoming term outside (236), and to move between labels through a thin exceptional set. I find no blocking defect in §§2, 3, 5, 6 given (P2)–(P4) and the transfer estimate (242) with the asserted enlargements. I also checked the geometric, oscillatory and homogeneous error bounds used in §4. The numerical slacks are small but strict.

## A. True sources and available amplification

The fields in a matching pair have actual zero trace on each room endpoint. On the exposed upper face the conormal of the room in the outward direction is the conormal of the common exterior total pointing into that fluid. Only the modulus is used for the upper bound in (230). For a real projection $v$, the zero extension of $|v|$ contributes $|\partial_\nu v|$ to $(\Delta+1)|v|$ on a regular face. Inside the room the convex regularization inequality has nonnegative right side. For the upper bound with gradients use the weak derivative of the absolute value, dominated in modulus by $|\nabla v|$. Summing the two projections on each label and then the labels does not require a lower bound on the size of the rooms. Their interiors are disjoint. For the representation, $(\Delta+1)G=-\delta$ gives the negative sign in $F^s=-G*\beta$. A smooth own solution at each fixed wall gives bounded derivatives up to the open faces on the room side, so tubes about the smooth seams introduce no additional source.

With $N\lesssim\mathcal V\lesssim L^3$ from (P2), the global $H^1$ room bound costs at most $C(1+L)^{3/2}$ by (P3)–(P4). The choice of a cutoff one on $\bar O$ gives $\|\beta\|_{\rm TV}\le C\int |w^\#|\lesssim (1+L)^3$. A test in (230) of the form $\xi(|y-x|)(|y-x|^2+\delta^2)^{-1/2}$ has positive Helmholtz part bounded by $C(1+|x-y|^{-1})$ on a fixed ball uniformly in $\delta$ because the regularized Newton potential has nonpositive Laplacian. Its local $L^2$ norm in dimension three is bounded. This proves the asserted short-range estimate and the global $F^s$ bound. A ball of bounded radius near an edge or a tiny room costs the same constants. Powers of $1+L$, finite numbers of changes of variables involving $S$ or $L/S$, and even a unit-ball cover of the whole housing cost $\exp(CR^\gamma)$ for fixed $C$ at this point. They must not be inserted in each step of the $J$-fold contraction. The local contractions below have numerical constants instead.

## B. Selection, spikes and missing area

The summation in the eligibility proof can be taken in $d\omega$. On a contributing radial scale $s\le r\le4s$,
\[
 \int s^{-2}|\nabla_\omega w|^2 r^3\,dr\,d\omega
       \le 16\int r|\nabla_\omega w|^2\,dr\,d\omega .
\]
The latter integral with bounded overlap is controlled by $D$. The polar taper costs $C R/s^2=O(R^{-1})$ in the squared norm, and the metric disks cost $C R^{-.98}$. Derivatives of the Hilbert norm in $r$ are bounded by the norm of the angular derivative, including on its zero set almost everywhere. The factor $s^2$ in the area of an individual scaled disk cancels in its quotient. Thus some quotient is below $R^{-.94}$ for large $R$. The center is within $C R^{-.5}+C R^{.49}/s=O(R^{-.5})$ of the pole, and $s\ge 10 c_0 R$ after reducing $c_0$. For compactness in the selection, keep the geometry fixed first, normalize in $L^2(d\omega)$, bound the gradient by the finite upper bound using $s\le L$, and pass to a subsequence. Any compact subset of the open complement of the limiting closed support is excluded eventually. This gives eligibility at the limit. The maximizing inequality gives $S\ge 5 c_0R$ and
\[
  R^{.2} u_0\le\log L-\log(10c_0R)+O(R^{-.3}),
\]
hence (233). There is no pointwise claim that the winning center itself meets material at $S$.

For a ball in §3.1 take its angular center to be the direction of its physical center, even at the slices $s$ other than $r$. The disk required in the criterion contains the slice because its diameter measured at $s$ is $O(R^{.48})$. The score exceeds the maximum since
\[
       \log(s/S)-R^{.2}(u(\omega)-u_0)
                    \ge (R^{.70}-C R^{.48})/r>0.
\]
No angular derivative of $u$ is needed here. The lower endpoint $c_0R$ is respected since $r\ge S/2$. The slice $\zeta r'w^\#$ is in $H^1$ for almost every $r'$ and supported in the relevant superlevel set. The radial Dirichlet inequality holds also after multiplying by a cutoff, since along a fixed angle the sum has at most one interval. Hence (234) contracts the squared norm by at most
\[
              C(R^{-.06}+R^{.94+.002-.96})\le C' R^{-.018}.
\]
The global amplification occurs once before these $J$ steps. This yields an error bounded by $\exp(CR^\gamma-cR^{.001}\log R)$ on every fixed ball after taking a square root. The derivative version follows by one interior cutoff energy test of the zero-trace solution. To omit the pressure uniformly against arbitrary test points, if a point is within one of an omitted source, center the decay ball at such a source with its fixed final radius enlarged by four. The local Newton estimate applies there. The rest is covered by variation and a packing of at most $C(1+L)^3$ balls.

For the missing-area calculation, a square with a positive square norm and low quotient exists by bounded overlap and covering the entire eligible support. After rescaling and normalizing, the $L^2$ gradient bound is $C R^{.37-.47}=C R^{-.10}$. Subtracting the mean in a unit square and integrating along segments from $x$ produces the integrable majorant kernel $C|x-y|^{-1}$ cut off at two. Its $L^{2p/(p+2)}$ norm is at most $C\sqrt p$. The mean has modulus at least $1/2$ for large $R$, also for complex witnesses. Thus with $p=R^{.01}$ the fraction of its zero set is at most $(C R^{-.095})^{R^{.01}}$. The chosen subdisk loses a constant fraction at most in this bound. The ball in (235) lies at radii below $S$ since $.41>.37$. By choosing its small constant radius factor once, its angular projection lies in that subdisk, and polar coordinates with radial length at most twice the ball radius bound the missing volume fraction by the same order. Multiplication by the rescaled bump and the global bound for $F^s$ still gives $\mathfrak e$. Dense perforations on ever smaller scales are allowed in this argument.

## C. Cone of contributing sources, and the two large radial ratios

Write $\xi=x_0/|x_0|$. When $d_0=|x'-x_0|\le R^{.49}$ one has $|r'-S|\lesssim R^{.49}$ and $S|\omega'-\omega_0|\lesssim R^{.49}$. Above this threshold let $\delta=|n+e_3|$. If (237) holds, use the directional derivative along the gradient of $|x-x'|-z$ at $x_0$. Its norm there is exactly $\delta$, and the gradient varies by at most $C'R^{.37}/d_0$ throughout the bump. Thus a sufficiently large fixed constant in (237) suffices. In rescaled variables the derivative has modulus at least $cR^{.37}\delta\ge cR^{.08}$. For derivative orders $j\ge1$ the rescaled derivatives of this first derivative are bounded by $C^{j+1}j! R^{.37}(R^{.37}/d_0)^j$ from the analytic distance. These are the required relative bounds. The same uniform bound for the reciprocal follows by a geometric series on a sufficiently small disk. The amplitude has its factor $C/d_0$.

If (237) fails and $d_0\le R^{.72}$, the direct estimate is
\[
 S|\omega'-\omega_0|\lesssim R^{.49}+R^{.37}
                        + d_0(R^{-.2+\gamma}+R^{-.29})
                       \lesssim R^{.5200001}.
\]
This is strictly below the exponent $.526$, and the radial cutoff $3R^{.72}$ has slack. If $d_0>R^{.72}$ then $x_0$ and $n$ point close to the same backward pole, so $r'\ge S+c d_0$ and $r'\asymp S+d_0$. Replacing $n$ by $-e_3$ decreases the angular distance to that pole relative to $\xi$. Restoring $n$ changes the unit vector by at most $C d_0\delta/r'$. Here the bump correction in $\delta$ is $O(R^{.37-.72})$, below $R^{-.29}$. Therefore
\[
 r'\mathcal L(x')\ge c' d_0
                - C R^{.69}r'/S-C R^{-.09}d_0 .
\]
For $d_0\le S$ the middle term divided by $d_0$ is $O(R^{-.03})$. For $d_0>S$ it is $O(R^{.69}/S)$. This covers $r'/S$ arbitrarily large and leaves $r'\mathcal L\ge R^{.70}$. The contraction of §3.1 applies. The exclusion in the collar just above $R^{.49}$ specifically needs the $R^{.37}/d_0$ correction in (237).

For the transfer patch of radius $10R^{.536}$ in (238), the loss is at most $10R^{.736}r'/S$. Writing $r'=S+\Delta$ splits this as $10R^{.736}+10R^{.736}\Delta/S$, which is $o(\Delta)$ if $\Delta\ge R^{.737}$. The same split works in §4.2 at a remote source, where $d_1\ge cH_0$ and $H_0$ has exponent $.740$ or $.944$. If $|n-\omega|\le c R^{-.2}$ then
\[
    r'\mathcal L\ge c'd_1-C R^{.736}r'/S-C c d_1 .
\]
The first constant is independent of the small fixed $c$ because $jT/H_0=o(1)$. The contrary case has $D_1\ge c^2 R^{-.4}/2$ throughout. This sign test uses $n$ pointing from observation point **toward** source. The sign in (237) is the opposite because that test is demodulated by the incident plane.

## D. Oscillation, comparison errors and amplification

For line integration by parts with $J=\lfloor R^{.001}\rfloor$, the logarithm of the crude factorial bound $C^{J+1}((2J)!)^2$ is at most $.004 J\log R+O(J)$. Thus even the stated low threshold $D_0\ge cR^{.02}$ beats both $\exp(CR^\gamma)$ and $\mathfrak e^{-1}$ in the sense of the desired error decay. The Gevrey cutoff comes from the $h^{-n}e^{-c/h}$ bound times $C^{n+1} n!$, with the additional $n!$ obtained by optimization. The normalized product bump has the same bounds in any fixed unit direction with only a fixed exponential-in-order cost. In the remote radial comparison the nonstationarity parameter is at least $c T R^{-.4}$, and in the oblique incident integral it is at least $cR^{.04}$. The axial incident phase variation across the slabs is $O(R^{.001+.73-.90})=O(R^{-.169})$.

I separately checked the geometric part of (243). For $D_1>0$ the identity $\partial_r D_1=D_1(1+n\cdot\omega)/d_1$ gives relative analytic estimates at scale $d_1$ even for small $D_1$. On each distance piece $d_1\asymp D$ in the intermediate angular range the derivative lower bound is $c v_0^2/D^2$, since $H_0/S=o(1)$ and the transverse component is comparable to $v_0/d_1$. The integration scale $\min(D,T)$ gives $c v_0^2/(T R^{2\zeta_0})$, which is at least $cR^{.03}$ beyond the kernel cutoff. At $v_0>10 H_0$, $r-r'\ge-(2+o(1))H_0$ and $d_1\ge(1-o(1))v_0$ give a fixed derivative lower bound. For $v_0=0$ the absolute logarithmic majorant need only hold almost everywhere in angular measure. The first moments and disk support after (243) cost:
\[
 \begin{array}{c|ccc}
 &\text{support exponent}& \sqrt{T/R}\,R^{3\zeta_0}
                                      &R^{-1/2}R^{2\zeta_0}\\
 \hline
 \text{oblique}&.489 &R^{-.018}&R^{-.492}\\
 \text{axial}&.390&R^{-.105}&R^{-.480}
 \end{array}
\]
Logarithms fit inside $\rho=R^{-.012},R^{-.09}$ respectively. The angular rotation difference quotient for $B_g$ differentiates $g$, not the majorant kernel. The prefactor $S^2/(Rr'^2)$ cancels the radial Jacobian at retained radii. Where a uniform kernel error is multiplied by an $H^1_Q$ test at the source, one must use (230) with the test modulus and radial cutoff, not simply the global variation with an unavailable supremum. The paper does this. The lower cutoff in (244) is important: without it the local radial enlargement in the iterations would not stay fixed. The upper tail multiplied by a test uses the derivative version of the decay in B above.

For (246) it is harmless to specify the allowed increase of $M_+$ explicitly. Add a common $E_R=C R^a\exp(-c R^{.0001})$ with a sufficiently small fixed $c>0$ and a fixed $a$ absorbing the *finite* local errors after square roots, then take $\widehat M=M_++E_R+e^{-R^{.0002}}$. The quotient test has $\|\nabla_Q H_1\|_2\le C$ and the lower-order radial deficit is $\le C R^{-1/2}\widehat M$. No raw $\mathfrak e$ is divided by $e^{-R^{.0002}}$ without this increase. For the sign, on $r<r'$ the angular integral of $K_j$ gives $+i e^{ir'}/2$ to leading order. The scattering representation changes the sign. The upper first-sine derivative at $b_*=a_*+\pi$ gives $-e^{ib_*}=(-2i/\pi)\int_0^\pi e^{i(a_*+t)}\sin t\,dt$. Thus the product coefficient in $A_j$ is $(-i/2)(-2i)=-1$.

## E. The final two contractions and the label chain

On the working patch changes of $u$ are $O(R^{.536}/S)=O(R^{-.464})$, smaller than the dividing threshold $R^{-.45}$. In the axial case $\|\nabla_Q\Phi\|_\infty\le C R^{.05}$. The test with $\zeta^2\overline{P_j}$ gives the asserted lower bound on the real part because $P_j=\theta_j(b_*)P_{j+2}+O_{L^2}(R^{-1/2}M_+)+\mathfrak e$ and $0\le\theta_j\le1$. The axial incident term costs a constant plus half the leading square. Covering any fixed enlargement by a fixed number of unit disks keeps the multiplier in (248) at $C R^{-.012}$ or smaller. Taking suprema and iterating geometric sums does not multiply the error by an exponential in $J$. The last global factor is paid only once. The net radial increase is $C J$ indices and the angular increase is $O(R^{.501})$. Both fit into the allowed margins.

The test in (249) has $H^1_Q$ norm $\le C R^{.05}/\sigma$ by the previous uniform local estimates and the local supremum in (240). Combining with $R^{-.09}$ gives $R^{-.04}/\sigma$. On $n>0$ for one label, its interval is the only interval on that direction at every radial index. Thus the full exceptional set in (250) bounds the one-label set $\{n>\sigma,\ m\le c_*/2\}$ too. The derivative of $n^2/m^2$ at $m>c_*/4$ involves the difference $\theta_j^2-n^2/m^2$, uniformly $O(1/T)$ on the occupied interval because $\theta_{j+2}=1$ throughout that interval if $n>0$. On $n=0$ the derivative vanishes almost everywhere. These facts prevent changes of the ratio through a narrow wall layer without using wall derivatives.

After discarding a set of parameters of length $\le\eta$ for each orientation, a starting horizontal line exists since $4\eta<b_0$. On the way from $m=c_*/2$ to $m=c_*/4$, the bound on the integral of $|\partial_l s|$ keeps $s\ge s_0/4$. Therefore $n>\sigma$ on this descent. Its length is at least $(c_*/4)^2/C_\eta$ by the $L^2$ derivative bound for $m$, contradicting the exceptional length $o(1)$. Most vertical lines inherit an intersection point with the same lower bounds. Applying this argument a second time misses at most $4\eta+o(1)$ in planar area after including exceptional lengths. Continuous representatives of the radial norms exist at each geometry by zero trace and smooth own solutions; the absolutely continuous line representatives agree at the selected intersections. In particular the argument does not require a common Sobolev representative on a moving exceptional curve.

Squares of side four with center steps at most one overlap in at least nine units of area. The threshold cost is $O(R^{.034}/T)=o(1)$ over the whole chain, with no accumulated loss of area because (253) is reproved on each square. At the pole the chosen label would occupy more than half a square invariant under negation. Otherwise its final square has $u_0-u\ge cR^{.534}/S$ by radial stereographic monotonicity, since the initial offset costs $O(R^{.529}/S)$ and the square diameter $O(R^{.5}/S)$. For $r<S$ down to $S-(j+3)T$ the term $r\log(r/S)$ is bounded below by $-C R^{.731}$; the gain is at least $cR^{.734}$. For $r\ge S$ there is no logarithmic loss. Hence (234) makes the room there exponentially small and the assumed positive-area label is impossible.

The final test with $\zeta m_j e^{-i\Phi}$ has norm $O(R^{.05}(M_++\mathfrak e))$. The small uniform supremum of $P_{j+2}$ permits absorption against $\int\zeta m_j$. Since $m_j^2\le C m_j$, the contraction is again on the **square**, with multiplier $C R^{-.04}$ and a fresh additive $\mathfrak e$. The repeated estimates do not take a sequence of square roots. The last covered set needs angular radius $R^{.526}$ and radial depth $3R^{.72}$ plus fixed margins. These fit into $R^{.528}$ and the smaller $T=R^{.73}$ respectively. Its cover costs only powers of $R$. Thus the source retained for (235) cannot supply its nonzero incident pairing.

I find no need to alter the exponent $\gamma=10^{-7}$ for these particular checks. The argument would require new estimates if one allowed arbitrary global growth in $L$ at fixed $R$; replacing the global amplification by a constant is not justified by local regularity alone.
