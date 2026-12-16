# NVC46-5. Exclusion for actual variable openings with a regular curved compact end

This note uses the genuine single-sheet, degree-two setup of NEN45-7 on the cleared real half-ray, with one persistent ordinary companion, the other actual root returning on that same side, and finite chart limit $\Lambda>1$. Normalize the disk endpoint and physical positive coordinate as in NVC46-1. Assume either

1. $\Lambda\le4$ and the lower limit of the log derivative of the inverse radial chart is at least $1/3$, or
2. $\Lambda\le e^2$ and the scaled domains contain every compact subset of the open right half-plane eventually, as in NVC46-1 (2).

For the first condition a sector with opening $\pi/3$ about the ray in the scaled kernel suffices: the limiting direct chart maps this sector into the right half-plane, so Schwarz–Pick in the sector gives the bound after cubing the variable. No limiting derivative or limiting physical ratio is assumed.

Then a compact companion converging to an ordinary value with regular, nonzero-curvature limiting profile **real in the two quadratures on the real parameter germ** is impossible. Here regular curved means the two complex coordinates of that profile have linearly independent first and second derivatives at the value. More generally if the compact profile in a neighborhood of the entire cluster set lies on one strictly convex or concave real analytic graph with nonzero curvature and the limiting parametrization is regular there, there is no such physical configuration. The two real coordinates always refer to the actual conjugate radiation pair on the axis.

## 1. Uniform bounds in chart time

Put $x(u)=X(e^u)$ in the chart of NVC46-1, so $u\to-\infty$. Its positive real logarithmic derivative has upper limit at most 2 by the half-plane normal limits and Pick bound in that note; its lower limit in case 2 is at least one. The entire family of translates $x(u+\cdot)/x(u)$ has normal limits on $|\Im s|<\pi/2$, which are univalent there. In particular the ratios $x^{(j)}(u)/x(u)$ are bounded for each fixed derivative.

In the two log chart variables $u=\tau-\eta,\ v=\tau+\eta$ take the actual weighted pair
\[
      Z(\tau,\eta)=\sqrt{x(v)-x(u)}\,U(x(u),x(v)),\qquad P=Z/\sqrt\eta
\]
with the signed entire contribution appropriate to the actual joint root, as in NEN45-1. The cone edge now has $\eta=H(\tau)\to H_0=\tfrac12\log\Lambda$, $H'(\tau)\to0$, by the chart dilation and inverse function argument of NVC46-1. Each scalar projection satisfies
\[
          P_{\tau\tau}-P_{\eta\eta}-\eta^{-1}P_\eta=\mathcal V P,\qquad
          P_\eta(\tau,0)=0,\quad P(\tau,H(\tau))=0,
\]
where
\[
 \mathcal V=\frac{x'(u)x'(v)}{(x(v)-x(u))^2}-\frac1{4\eta^2}
                                       -k^2 x'(u)x'(v).
\]
Indeed the untransformed mixed potential is $1/(4(y-x)^2)-k^2/4$, and the change in the two independent variables gives the displayed factors. The regular endpoint follows from the even regular-axis expansion and the even quotient $(x(v)-x(u))/\eta$. In particular no forbidden logarithmic solution was added.

On the entire interval $0\le\eta\le H(\tau)$ one has
\[
                          |\mathcal V|\le .36                         \tag{1}
\]
for sufficiently late times in both cases. To see this pass to any normal limit $b(t)=B(e^t)$ of the normalized chart. Its real Schwarzian satisfies $-2\le S_b\le1$. In fact $|s^2S_B(s)|\le3/2$ for $s>0$: apply the disk area coefficient bound $|a_3-a_2^2|\le1$ to the normalized composition with $s(1+z)/(1-z)$. For completeness this coefficient bound follows by applying the exterior area integral to $1/F(1/z)=z-a_2+(a_2^2-a_3)/z+\cdots$ for normalized univalent $F$. On $|z|=r>1$ the enclosed area is $\pi(r^2-\sum_{j\ge1}j|b_j|^2 r^{-2j})\ge0$ by Fourier integration; take $r\downarrow1$. The composition law for the Schwarzian now gives the claim because $S_{\exp}=-1/2$.

For fixed $u$ the function $(b(v)-b(u))/\sqrt{b'(v)b'(u)}$ solves $J''+S_b(v)J/2=0$ in $v$ with initial value zero and derivative one. Comparing Wronskians with the two constant coefficients gives
\[
    \sqrt2\sin((v-u)/\sqrt2)\le J(v)\le\sinh(v-u)
                      \qquad (0<v-u\le2.02).
\]
Thus for $0<\eta\le1.01$ the limiting potential without the vanishing frequency term lies between
\[
      1/\sinh^2(2\eta)-1/(4\eta^2),\qquad
      1/[2\sin^2(\sqrt2\eta)]-1/(4\eta^2).
\]
The lower bound is at least $-1/3$ by $(1-z^2/3)(\sinh z/z)^2\le1$, obtained by coefficient comparison. The upper is at most $.33$ using $\sin z\ge z(1-z^2/6)$ up to $z=1.01\sqrt2$. At $\eta=0$ the cancellation is uniform by local analytic convergence and the positive derivative of every limit. This proves (1).

## 2. Energy cannot lose the anchor at an exponential rate above the curvature scale

Use
\[
 E(\tau)=\tfrac12\int_0^{H(\tau)}\eta(P_\tau^2+P_\eta^2)\,d\eta
\]
summed over both real projections. The total energy is nonzero by analyticity and the genuine whole-plane nonaffineness as in NEN45-1. Cauchy–Schwarz from the zero endpoint yields
\[
 \int_0^H\eta P^2\le(H^2/4)\int_0^H\eta P_\eta^2
\]
since $\int_0^H\eta\log(H/\eta)\,d\eta=H^2/4$. Integration by parts gives a bulk work term $\int\eta\mathcal V PP_\tau$ of absolute value at most $.36 H E/2$, and a moving boundary term $-H H'(1-H'^2)P_\eta^2/2$. The fixed-window bound $\int_I P_\eta(\tau,H(\tau))^2d\tau\le C\sup_I E$ on intervals of length at most one follows exactly by multiplying by $\eta\chi(\eta)P_\eta$ as in NEN45-1, with support near the positive limiting endpoint and (1). Therefore on each such interval starting at $t$,
\[
   \sup_I E\le e^{.18 H_{\max}}\big(E(t)+o(1)\sup_I E\big),
\]
by the integral Gronwall inequality, taking $H_{\max}=.70$ in case 1 and $1.01$ in case 2. Iterating backwards gives
\[
      \sqrt{E(\tau)}\ge c_\beta e^{\beta\tau}
               \quad\text{for every }\beta>.09 H_{\max}.            \tag{2}
\]

It follows that the two physical log-time anchor components cannot both have unit-window oscillations $O(e^{.21 s})$, $s=\log x\to-\infty$, with oscillations measured by the $L^p$ deviation from the local mean for arbitrarily fixed sufficiently large $p$. Indeed such an estimate implies exponential convergence to constants by overlapping means. All fixed derivatives would be $O(e^{.20 s})$ on the line by interpolation with the available bounded analytic strip and the slack in the exponent. To spell out the latter step, for derivatives through any fixed order use convolution with a compactly supported smooth kernel of vanishing moments through a large fixed order at scale $e^{\delta s}$; the local $L^p$ bound loses only $\delta(j+1/p)$ in order $j$ and Taylor remainder is small at an arbitrarily large multiple of $\delta$. Choose $\delta$ first and the order thereafter.

The differentiated Abel integral of NEN45-1 and its log derivatives then give $e^{s/2} f_{\rm axis}(e^s)=O(e^{.20s})$ through the first derivative for the actual unweighted axis field. This uses the tail exponent $1/2>.20$ in that integral. Scaling the exact axis segment formula N327 (2) shows $P,P_\eta,P_\tau=O(x(\tau)^{.20})$ uniformly, since $x(\tau\pm\eta)/x(\tau)$ and its fixed derivatives are uniformly controlled and $(x(v)-x(u))/(\eta x(\tau))$ has a positive lower bound. In case 1, $x(\tau)\le C e^{.328\tau}$ eventually; in case 2 it is at most $C e^{.99\tau}$. But $.20\cdot .328=.0656>.09\cdot.70$ and $.20\cdot .99>.09\cdot1.01$, contradicting (2).

## 3. Normalized transfer to a genuinely varying limiting law

Suppose first that the compact companion converges. Formula (1) of NEN45-4 holds with its derivative estimates, since only a compact root and straight clearance are needed there. If the compact profile is not real in the given quadratures on its real parameter interval, the finite-order imaginary part argument there gives some exponential convergence but not necessarily the exponent of §2. Here we make the needed reality precise. At a compact axial point the full value $Z^0$ may differ from the real plane after a turn. For the conclusion of this note we assume the compact limiting germ is real on that real interval, or that convergence is not exponential at any positive rate, which implies this reality by (1) of NEN45-4. No reality of a new determination is inferred merely from convergence to a single real point.

Choose affine coordinates $a,w$ near the limiting regular profile so that $w=\psi(a)+O(e^s)$, $\psi''(a_*)\ne0$, including derivatives in the error. By §2 and the graph relation $D(s)=\|a-\mathrm{avg}\,a\|_{L^p[s,s+1]}$ is not $O(e^{.21s})$. Take $p$ a multiple of eight greater than 128. There are $s_n\to-\infty$ with $h_n=D(s_n)\ge e^{.21s_n}$ and
\[
                    D(s_n+t)\le h_n e^{.22 |t|}                     \tag{3}
\]
on the whole final half-line of admissible times. Indeed start where $D(s)e^{-.21s}$ is arbitrarily large and maximize $D(t)e^{-.22|s-t|}$ over the final half-line. The maximizing point goes to negative infinity and the lower inequality persists there by the two rates. The scale $h_n$ tends to zero by convergence.

Use $a_{0,n}=\mathrm{avg}_{[s_n,s_n+1]}a$ and the two inputs
\[
 X_n=\frac{a-a_{0,n}}{h_n},\qquad
 V_n=\frac{w-\psi(a_{0,n})-\psi'(a_{0,n})(a-a_{0,n})}
                         {\psi''(a_{0,n}) h_n^2/2}
\]
translated by $s_n$. On unit windows indexed by $j$ these have respectively $L^p,L^{p/2}$ bounds by a fixed polynomial times $e^{.22|j|}$ and $e^{.44|j|}$, by overlap and Taylor. For the term $e^{s_n+t}/h_n^2$ use $h_n\ge e^{.21s_n}$ and the fixed upper cutoff on physical time. Beyond the cutoff the crude inverse power bounds suffice. Both exponents are below $1/2$. In the near-root equation NEN45-3 (1) the normalized errors therefore tend to zero with their first derivatives on each fixed window ($1/2-2\cdot.21>0$).

The actual log return maps $\phi_n(t)=\log y(e^{s_n+t})-s_n$ converge after subselection smoothly on compact intervals to $\phi(t)=\log R(e^t)$ as in NVC46-1. Their derivatives there are bounded and bounded away from zero, and the displacements are uniformly bounded above and below by positive constants. This is sufficient for NEN45-3 (2): the smooth difference kernel after the change of variable uses precisely a lower derivative bound, upper fixed-derivative bounds and separation. No limit derivative equal to one is needed. The negative-part estimates thus apply locally to $X_n+iX_n\circ\phi_n$ and $V_n+iV_n\circ\phi_n$. For the graph one uses the exact normalized analytic $\psi$ in place of $V_n$, an error tending to zero with first derivatives locally. NEN45-3 §§2–4 give strong local $L^p$ compactness of $X_n$. Its limit $X$ has mean zero and norm one on $[0,1]$. By Taylor and strong convergence the second limit is $X^2$. The two equations pass to the true variable limiting aperture by (2) of that note, uniform summability of the tails, and local smooth convergence of the maps. At this stage $X$ is an $L^p$ function, not automatically differentiable.

## 4. Regularity needed in the moving identity

The quadratic pair permits extra compactness at the complex endpoint. The argument of NEN45-6 §2 applies verbatim to the normalized pair $X_n,V_n$ on fixed windows with degrees $1,2$, except for two changes which we justify. First the contour from $\phi_n(t-iv)$ to $\phi_n(t)$ has uniformly bounded speed and imaginary displacement comparable with $v$ by the smooth analytic convergence to positive derivative. This suffices for (3) there. Second, the residual bound on the larger strip before narrowing is now $O(h_n^{-C})$ with $|\log h_n|\le.21|s_n|$; the real residual is $O(e^{.08s_n})$. Take a sufficiently thin fixed strip where the harmonic measure of the real diameter on a larger half disk is sufficiently close to one. The two-constants estimate still gives $o(1)$ in that strip. On fixed complex windows the unnormalized $a$ tends to its limit by normality from the real line, so $V_n=X_n^2(1+o(1))+o(1)$ uniformly by Taylor and the true analytic error. The genuine compact profile relation holds on a fixed complex neighborhood of the real window by the same sector argument as NEN45-4. Thus (3)–(4) of NEN45-6, with the incompatible quarter turns of degrees 1 and 2, give uniform holomorphic bounds on a smaller strip. In applying this after translation by a fixed $j$, the endpoint and tail bounds give
\[
                |X(t)|+|X'(t)|\le C(1+|j|)^C e^{.22|j|}
                          \qquad(j\le t\le j+1).
\]
Indeed the same fixed strip radii may be used by compactness of the normalized inverse charts and the two-sided derivative bounds. In the two input inequalities the real-contour constants are bounded respectively by the displayed envelope and its square by (3) and the gap to exponent $1/2$. Divide each input by the corresponding power of that envelope before the simultaneous quarter-turn estimate, then use the submean and Cauchy bounds. For fixed $j$ the residual tends to zero as $n\to\infty$. This supplies the indicated common constants for the limiting function. Alternatively the differentiated sign identity at each $x$ uses only local smoothness and the original weighted integral bounds since the remote derivative of the kernel is integrable.

Now (3) of NVC46-1 applies to the two nonconstant scaled inputs $X(\log x), X(\log x)^2$. In case 2 the strict sign with $Q\ge1/2$ already contradicts monotonicity. In case 1 the contraction in NVC46-4 remains valid: $R(x)/x\le\Lambda^2\le16$ by the logarithmic chart bound, and $(\log4/6)16^{.22}<1$. Iteration with the indicated polynomial times exponential envelope still forces zero difference. This contradicts the unit normalization.

Finally, if the entire cluster image belongs to a strictly convex or strictly concave analytic graph with regular nonzero curvature there, the unnormalized translated limits are constant by NVC46-4 in case 1 and NVC46-1 in case 2. If the companion did not converge, use the regular crossing selection in NEN45-4, where the graph is automatically real on the interval. This supplies (3) with arbitrarily small exponential rate on windows of radius $d_n\gg|\log h_n|$. Outside those windows the crude $O(h_n^{-2})$ bound is absorbed into the same tail exponent. The normalized proof above again gives a contradiction. In the convergent case this last formulation requires the local graph reality as specified at the start of §3, not just a one-point cluster lying on an arbitrary real curve.

This is an exclusion in a variable-opening branch of the real physical problem. Remaining issues include nonsupporting narrow accesses, larger chart movement, cusp or nonconvex whole-profile limits, lack of a single compact companion and other first-inward surfaces.
