# N153. One harmonic function for all macroscopic heights on an open set, at every large scale

Work in the actual single axial puncture alternative, without a growth order at the finite singularity. Use $a=z+i\rho,\ b=z-i\rho$, the two determinations, $G_\sigma,H_\sigma$ of N140, and a fixed inner test radius $R>4$. Take constants $0<\alpha<h_0<h_1$. The scale $s$ tends to infinity **without choosing a subsequence of the null-series maxima**. For $K$ a sufficiently large fixed constant use the same norm
\[
 J_{s,K}(b)=\max_{\sigma=\pm1}
   \left(s^{-2}\int_{R<|t|<Ks}|G_\sigma(t,b)|^4\,dA(t)\right)^{1/4}
\]
over the whole double cone. There are choices $K=K_s\to\infty$ sufficiently slowly, $m_s\to\infty$ with $\log m_s=o(\log s)$, and $\delta_s\downarrow0$ (or tending to zero) such that the following conclusions hold. Write $J=J_{s,K_s}$. For large $s$ put
\[
 B_{s,j}=\{0\}\cup\{0<|b|\le\delta_s:J(b)\ge e^j\},\qquad
                \mathcal O_s=\widehat{\mathbb C}\setminus B_{s,\alpha s}.
\]
There is a *single-valued* bounded real harmonic function $v_s$ on $\mathcal O_s$, odd under conjugation, with $|v_s|\le 2h_1/k+o(1)$. For every fixed $C>0$ and every $\gamma_s\uparrow1$ with $\gamma_s<1$ one has
\[
 \sup_{\substack{b\in\mathcal O_s,\ (a,b)\ \text{on the joint curves}\\
                    s^{\gamma_s}\le |a|\le Cs}}
              |\Im a/s-v_s(b)|\ \longrightarrow 0.                    \tag{1}
\]
This is deterministic, at both marks and with no initial choice of height. In particular on the real $b$ line all these heights have imaginary part $o(s)$, uniformly. On **each** component of $\mathcal O_s$, $v_s$ is the imaginary part of a single-valued holomorphic function $f_s$, including at infinity on its component. For a planar Brownian lift starting as in (1) with $\log|a_*|/\log s\to1$, until first exit of $\mathcal O_s$, the process
\[
 (a-a_*)/s-\big(f_s(b)-f_s(b_*)\big)                                  \tag{2}
\]
and its total quadratic variation tend to zero in probability (use the supremum for the process). Use the lifts up to the stopping times in the proof. The probability of an added stop before that exit tends to zero. Constants in the real part of the primitive play no role.

## Construction from the pure paired readings

By R2243, $|a|\to\infty$ forces $b\to0$ on the curves. Choose, for example, $m_s=\exp(\sqrt{\log s})$. For each fixed $K$ choose $\delta_s\to0$ slowly enough that
\[
 \sup_{|a|\ge m_s}|b|<\delta_s/4,\quad
 \sup_{\delta_s/2\le |b|\le 1}\log^+J_{s,K}(b)=o(s).
\]
For the second estimate use the order-one-half bound in the first height at fixed nonzero opposite height, locally uniform in that opposite variable by R2243 and NDS-03, followed by a slow diagonal choice over the compact annuli. The $\delta_s$ can be the same for each fixed integer $K$ by exhausting these constants. The norm $J$ is continuous subharmonic for $0<|b|<1$ by the fourth norm on the cone, permutation of marks and maximization over signs. Hence each $B_{s,j}$ for $\alpha s\le j\le h_1s$ is connected, using the superlevel argument in N139. These sets are nondegenerate for $s$ large. Indeed, for any given $s,K$, let $|1/b|$ tend to infinity at circle maxima of the physical null series. The estimate at fixed $t$ of modulus $2R$ in N142 §1 makes the norm unbounded by the area mean on a small disk. This uses the unresolved growth alternative of N119. In particular the boundary of each complementary domain has nonzero logarithmic capacity, and its complement in the sphere is connected. For the last claim the other complementary domains have closures meeting the connected compactum. The components are simply connected by the plane domain criterion. The full probability law of Brownian first hits is available from any ordinary point of the complement.

For an integer $n$ in $[h_0s,h_1s]$ put $\tau_n$ equal to first hit of $B_{s,n}$. On this compactum prescribe the bounded real function $Y_n=-2n\sigma/(ks)$, where $\sigma$ is the sign with larger fourth norm at that point, and put zero on ties and at zero. Conjugation exchanges the two norms, so $Y_n(\bar b)=-Y_n(b)$. Use
\[
                  v_s(b)={\bf E}_{n,b}Y_n(b_{\tau_n}),                \tag{3}
\]
where $n$ is independent and uniform in the integer interval. This is bounded harmonic on the stated open set by the Markov property, with the bounded singularity at infinity removed, and has the required oddness. The holomorphic primitives follow from simple connectivity.

## Control at the common stopping level

We first take $K$ fixed. Fix $D>C+2$ for a horizontal cutoff on $\Re a/s$ and choose $K>2(D+C+2h_1/k+4)$. Lift the planar path in $b$ from a regular point in (1). Stop at $\tau_n$, the lower circle $|a|=m_s$, the sides $|\Re a|=Ds$, or the lines $|\Im a|=(2h_1/k+1)s$. Almost sure lifting up to these stops follows by the same compactness and polarity argument as N140. The radial cap $|b|=\delta_s$ cannot be reached before the lower stop. The prescribed weighted planes give at every time up to the stop
\[
  \sqrt{|a-b|}\exp(k|\Im(a+b)|/2)\le C_1 s^{1/2} e^n .               \tag{4}
\]
Indeed an ordinary bounded-radius disk in $t$ gives the factor $C s^{1/2}$ by the normalized fourth norm, which suffices. Thus the imaginary-line cutoff cannot occur, and all the imaginary parts divided by $s$ are bounded by $2h_1/k+o(1)$. This also checks the initial position by using the bound at $\alpha s$.

Apply N140 with the initial threshold $\alpha s$ in place of its subexponential initial size. The same flatness conclusion at the terminal hit holds with exceptional probability $o(1)$, uniformly in the stated starts. To spell out the modification, use the nested disk exits at levels from $\alpha s$ to $h_1s$ with the outer radial cap $\delta_s$ and start inside the first domain. Average the last $O(\log s)$ increments as in N140 using N139, which gives the same small-time bounds since $h_0-\alpha>0$. At the start the derivative might be very large near the integration rims. Use the increment $G_\sigma(t,b(\tau))-G_\sigma(t,b_*)$ on the transported cone instead. Its $t$ derivative is the increment of $H_\sigma$, estimated directly by integrating $dH_\sigma=VG_\sigma\,db$ over the full cone as in N140. The earlier intervals together cost exponentially little after normalization by $e^n$ and truncation at unit total disk-clock time. The initial $G_\sigma$ itself has fourth norm $\le e^{\alpha s}$, and at a height in the stopped band is bounded by $C s^{1/2}e^{\alpha s}$ pointwise. Thus the increment has oscillation $o_{\Pr}(e^n)$ on the entire cone by N140 (3), and its fourth norm on the maximizing sign differs from $e^n$ by at most $e^{\alpha s}$ on an actual hit before the cap.

Consequently at a terminal hit before added stops every maximizing sign satisfies
\[
          \Im a/s=-2n\sigma/(ks)+o_{\Pr}(1)
\]
by the true plane value and $|a|\ge m_s$. Indeed the near-constant increment has modulus bounded below by a fixed positive multiple of $e^n$ for this fixed $K$, and the log of the square-root weight is $O(\log s)$. The opposing signs cannot both satisfy this on the band. This justifies using the harmonic terminal datum from (3), even though ties off the band may occur. The uniform error argument is on the original unconditioned law of $n,b$ and does not condition away trajectories that hit the lower circle.

## Martingale comparison

The added horizontal stop has probability at most $\epsilon(D,C)$ tending to zero as $D\to\infty$ for bounded $C$, by (4) and planar strip exit in the first-height clock, extending that Brownian motion after stopping if needed. The lower stop costs at most
\[
  \frac{\log(C_Ds/|a_*|)}{\log(C_Ds/m_s)},\qquad
                              C_D>D+2h_1/k+2,                         \tag{5}
\]
by comparison with the ordinary annular first exit. Initial points with $\log|a_*|/\log s\to1$ therefore give vanishing lower cost for fixed $D$. At the combined stop $\tau$, the equality of expectations for the bounded imaginary coordinate and (3) proves
\[
  \big|\Im a_*/s-v_s(b_*)\big|
   \le o(1)+C_{h_1,k}\epsilon(D,C)
           +(2h_1/k+o(1))\frac{\log(C_Ds/|a_*|)}{\log(C_Ds/m_s)}.     \tag{6}
\]
For the last term the imaginary coordinate on the lower circle is at most $m_s/s$. This estimate holds for $m_s<|a_*|\le Cs$ whenever the initial $b_*$ is in $\mathcal O_s$ on the actual curve. Here and below all uniform estimates are first for regular initial germs. Approximation by regular points gives the deterministic bound throughout, increasing $C$ slightly as necessary. In particular for each fixed $0<\gamma<1$ the limsup of the supremum in (1) with lower cutoff $s^\gamma$ is at most $(2h_1/k)(1-\gamma)$ rather than a claimed zero error for this whole range.

To obtain (2), in the joint probability space leave the level $n$ unknown until the first hit of $B_{s,\alpha s}$ or an earlier added stop. Up to that time $\mathcal T$ the law of $n$ is unchanged. Thus $v_s(b)$ is the conditional expectation process of the random terminal reading, and $\Im a/s$ that of the stopped first-height reading $\Im a_\tau/s$. Both are bounded. The second moment of the difference of the two terminal readings is bounded by a quantity tending to zero for the initial regime of (1), in the iterated limit $s\to\infty$, $D\to\infty$. This follows from the terminal comparison and the same two error probabilities. Conditional Jensen and the martingale isometry bound the expected bracket of their difference up to $\mathcal T$ by the same second moment. Localize first to compact interior charts, using the bounded conditional martingales up to the terminal time. The real part of the holomorphic difference in (2) has exactly that same bracket. The two martingale maximal inequalities prove the asserted control up to $\mathcal T$, with limits at the stop in the sense of the martingales. In fact $v_s$ is harmonic across the earlier target boundary away from 0 since all $n\ge h_0s>\alpha s$; zero is polar. The cost of the added stops tends to zero.

Finally choose an increasing sequence of cutoffs $D$ and admissible $K$ going to infinity sufficiently slowly, by taking the preceding uniform bounds for $C$ in each bounded range. One can arrange $\log D=o(\log s)$ and the estimates (5),(6) then hold with the same limiting costs. No particular $\gamma_s$ is needed for this choice. This proves (1),(2).

The construction supplies the same imaginary-coordinate approximation on a whole **open** set for independent initial points. It does not control a real additive constant between different fibers. The exact two unit planes were used for (4) and both signs of the terminal reading. The subharmonic norm argument alone says nothing analogous about the two exponentials in the presence of a further incident term.
