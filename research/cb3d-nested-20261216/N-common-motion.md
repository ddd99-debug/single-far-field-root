# N191. A bounded profile scale suffices for common motion of a full pair

Use the actual single-puncture alternative, the conventions for $a,b$ and the two weighted scattered derivatives $H_\sigma$ in N135–137. Allow arbitrary initial phases and real offsets. At a common $b=b_s$ let
\[
        c s\le |a_j|\le C s,\qquad j=1,2.
\]
Take regular germs on the normalization of the paired lifts, distinct as marked points. Suppose for some $0<\alpha<1$ that
\[
 \limsup_{s\to\infty}
  s^{-1}\log^+\sup_{\sigma,\ R<|t|<Ks}|H_\sigma(t,b_s)|\le C_0(1+K^\alpha)   \tag{1}
\]
on both radial marks for every fixed large $K$. This follows in particular from $\lambda(b_s)=O(s)$ in NCT23-01. It does not require either height to be near a crest.

Then $\Im(a_1-a_2)=o(s)$ initially. For any fixed $L>C$, run the joint lift in the common opposite coordinate up to first reaching $\max |a_j|=Ls$. With probability tending to one it reaches that stop without other loss and, writing $\Delta=a_1-a_2$,
\[
       \sup |\Delta-\Delta(0)|/s \to0,\qquad [\Delta]/s^2\to0
                       \quad\text{in probability}.                   \tag{2}
\]
The bracket is that of the real part. The same holds pairwise for any fixed finite list of comparable heights.

Choose large fixed $D$ and $h=D^{(1+\alpha)/2}$, so $C_0(1+(20D)^\alpha)<kh/4$ for sufficiently large $D$. Follow the common motion until a first height hits one of the lines $\Im a=\pm hs$, or leaves the band $\delta s<|a|<Ds$, with $0<\delta<c$. Use the finite-clock and continuation argument of N137. Apply N135 from **each** root to the whole required test cone, of outer size at most $20Ds$ at input. Its proof charges the initial cost and gives for the running record of either signed imaginary part of either height the upper bound
\[
 \max(hs/2,\ \text{corresponding running record of the other})
                                      +o_{\Pr}(s).
\]
Indeed the initial fourth-norm log costs only an additional $O_D(\log s)$, and the test is the actual plane value on the other root. The records need not previously have been close below $hs/2$. On a line stop the other height must therefore have reached that same signed level to $o_{\Pr}(s)$ at some prior time or by the stop. Starting at the first hit of $(h-\eta)s$, the chance to fall below $(h-\sqrt{\eta})s$ before reaching $hs$ is at most $\sqrt{\eta}$ by the one-dimensional exit rule in its own clock. This also bounds that event before any earlier stopping by extending the scalar Brownian path. Thus the two imaginary parts at line exit agree to $o_{\Pr}(s)$ on line exits. There is no conditioning away of early stops.

For each projected height the probability of a lower band stop is bounded by $\log(D/c)/\log(D/\delta)$ in its own clock. An upper band stop has probability $O(e^{-c_1 D/h})$ for absolute $c_1>0$. In units $s$ an upper exit before a line needs a real displacement at least $D/2$ for large $D$. Either this occurs by time $Dh$ with exponentially small probability by the Gaussian maximum bound or the imaginary motion stays inside $(-h,h)$ this long. The latter probability decays geometrically in the number of full intervals of length $h^2$ by the Markov property. Therefore the limiting upper second moment of the normalized terminal imaginary difference is at most
\[
               C' h^2\left(e^{-c_1 D/h}+
                           \log(D/c)/\log(D/\delta)\right).
\]
First send $\delta$ to zero and then $D$ to infinity. Since the imaginary difference is a bounded martingale on each band, this proves the claim at the starting point, and bounds the expected bracket up to the combined stop by the same expression after normalization. The real difference has identical bracket by holomorphicity. The maximal inequality now gives (2) since $\max |a_j|=Ls$ comes before each high line or upper band stop, and lost lower stops have arbitrarily small probability. The same argument applies with a finite union bound and all heights stopped together at the first line, comparing each to the one that reached the line.

## Consequence for reach

Take $a_1/s\to z_1\ne0$, $\Delta(0)/s\to d$ after passage to a subsequence. On this scale a Brownian path of the first height through any fixed open tube avoiding $0$ and $d$, on a fixed finite interval, has positive probability independent of the scale, when it starts in an interior neighborhood of the limiting start and the tube contains a continuous path from that start. Use (2) with a large enough $L$. The second height tracks the first one minus $d$ to $o_{\Pr}(1)$ in this clock. In particular one can reach any prescribed large fixed multiple of the initial scale in a near-horizontal direction while both heights remain comparable, with the **same** real difference to leading order. This is a probabilistic statement about complex analytic lifts, not a physical deformation.

Neither the error nor the exceptional probability in (2) can here be multiplied by $s$. The real offset remains, even if small relative to the next height. For the passage to a normal disk, imposing a cutoff on this offset changes what happens when a near-extremal lift is continued to a slightly smaller height. A nominally constant ratio to the evolving height is not a conserved cutoff.
