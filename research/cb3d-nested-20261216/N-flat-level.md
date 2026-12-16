# N140. At typical first crossings a single amplitude tests the whole long cone

Work at the single axial puncture of NDS, N135, N137. Fix \(0<h_0<h_1\), \(R>4\), and a constant \(K\) larger than the initial scaled height. The marked height \(a\), opposite coordinate \(b\), and test variable \(t\) are as there. On the full radial double cover \(R<|t|<Ks\) write
\[
 G_\sigma(t,b)=\sqrt{t-b}\,s_\sigma(t,b),\quad
 H_\sigma=\partial_t G_\sigma,\quad
 \|F\|_s=\left(s^{-2}\int |F|^4 dA(t)\right)^{1/4},\quad
 J_s(b)=\max_\sigma\|G_\sigma(\cdot,b)\|_s.
\]
The displayed integral uses the cone. Initial points \(b_0\) are on an NDS-04 horizontal lift at scale \(s\) or satisfy the initial conditions of N137 for **one** first height there. Take \(R\) above the inner cutoff in those estimates. Thus \(J_s(b_0)\) and both initial derivative norms are \(\le\exp(o(s))\). This use of the puncture alternative requires the original pure illumination.

Let \(\delta_s\to0\), \(|b_0|<\delta_s\). Run a planar Brownian path from \(b_0\). Stop at the first exit \(\tau_j\) from
\[
   D_j=\{0<|b|<\delta_s:\ J_s(b)<e^j\}.
\]
Select \(n\) uniformly from the integers in \([h_0 s,h_1 s]\), independently. For each fixed \(K\),
\[
     s e^{-n}\max_\sigma\|H_\sigma(\cdot,b_{\tau_n})\|_s
                                     \longrightarrow0
                                      \quad\text{in probability}.     \tag{1}
\]
In particular, on exits reaching the level rather than just the radial cap, the weighted scattered profile of a maximizing sign agrees at **all** test heights on both marks with one nonzero value to a relative \(o_{\Pr}(1)\) error. These are full profile estimates and the point on the level is selected by first exit, with no requirement of reaching a prescribed circle maximum.

## Proof

The norm \(J_s\) is continuous subharmonic in the punctured disk. Locally this follows from holomorphic dependence in the fourth norm (the cone occupies a compact radial range at each fixed \(s\), and the source series converges normally there). A full turn in \(b\) exchanges the two \(t\) determinations, up to a sign depending on the square-root convention. The norm is unchanged. Hence N139 applies. The zero point is polar. The derivative in \(b\) of \(H_\sigma\) on the marked motion is exactly
\[
       \partial_b H_\sigma=V(t,b)G_\sigma,\qquad
                 V(t,b)=-k^2/4+1/(4(t-b)^2),                          \tag{2}
\]
so its size in fourth norm is at most \(C e^j\) before \(\tau_j\).

Here are details for summing the stopped estimates over the earlier levels. Let \(j_0=\lfloor h_0s/3\rfloor,\ j_1=\lceil h_1s\rceil\). For \(0\le m\le\lfloor h_0 s/3\rfloor\) put \(l_m=\epsilon e^{m/2}/s\), with \(\epsilon>0\) fixed. Averaging over \(n\) and using (1) of N139 for the levels \(j_0,\ldots,j_1\) gives
\[
 \Pr(\tau_{n-m}-\tau_{n-m-1}>l_m^2)
 \le C\left[\left(\frac{\delta_s}{\epsilon e^{m/2}}\right)^\gamma+
       \frac{1+\log^+(\delta_s s/\epsilon)}{s}\right].
\]
Sum for \(m\le 4\log s\). This is \(o(1)\). For \(m>4\log s\) the entire remaining time is bounded by the disk exit time, which exceeds \(l_m^2\) at the first such index with probability \(o(1)\). Thus all the short bounds hold together with probability \(1-o(1)\).

On the interval from \(\tau_{j-1}\) to \(\tau_j\), \(j=n-m\), stop additionally at elapsed time \(l_m^2\). For the resulting increment of \(H_\sigma\), (2) and the fourth moment martingale inequality give
\[
             {\bf E}\|\Delta H_\sigma\|_s^4\le C l_m^4 e^{4j}.
\]
For example apply the scalar stopped fourth moment estimate at each \(t\), bound the square of the bracket by \(C l_m^2\) times the integral of \(|G_\sigma|^4\) in the Brownian clock, and integrate over the cone. Scalar localization and then Fatou suffice. All estimates use a continuous determination of \(\sqrt b\) along the path. Before these intervals stop additionally at total time 1, which omits paths of probability \(o(1)\), and use the analogous estimate with \(j=n-\lfloor h_0s/3\rfloor-1\) for the early increment. The sum of the expected fourth norms (expectations of the norms themselves) of the late increments is at most
\[
          C\sum_{m\ge0} l_m e^{n-m}
                      \le C\epsilon e^n/s
\]
for each fixed \(n\). The early term and initial norm cost \(o(e^n/s)\). On the good event the increments telescope without the extra stops. Markov's inequality, followed by \(\epsilon\downarrow0\), proves (1).

We use the following elementary uniform oscillation inequality on the double annulus:
\[
          \sup_{t_1,t_2}|F(t_1)-F(t_2)|
                       \le C_K s\|\partial_t F\|_s                    \tag{3}
\]
for single-valued holomorphic \(F\) there. For a proof integrate the derivative on each radial segment to radius \(Ks/2\), then along a connecting arc on that circle. Area mean on a disk of radius comparable to \(\min(|t|-R,Ks-|t|)\) bounds the derivative by \(C s^{1/2}\|\partial_tF\|_s\) times the inverse square root of that minimum. This is integrable on the indicated radial paths with cost at most \(C_Ks\|\partial_t F\|_s\) and gives the same bound on the arc. Combine (3) with (1). At a true level exit \(J_s=e^n\) at least one sign has the stated fourth norm, so for this sign the common value has modulus
\[
     e^n\big(2\pi(K^2-R^2/s^2)\big)^{-1/4}(1+o_{\Pr}(1)).
\]
All conclusions on an event here mean that the probability of a violation intersected with that event tends to zero.

## Application at actual joint points

For a known starting lift with \(cs<|a_0|<Cs,\ \Im a_0=o(s)\), take \(0<d<c<C<L<K\) and choose the disk cap \(\delta_s\) **strictly larger** than the supremum of \(|b|\) over \(D,\ |a|\ge ds\), tending to zero by R2243. Before the lift leaves that band it cannot reach the radial cap. Take \(H_*>2h_1/k\). Even allowing the further stop at \(|\Im a|=H_*s\), the probability that the lift leaves the band before this last stop is bounded by a quantity \(e(d,L)\) tending to zero as \(L\) increases and then \(d\) decreases, by the planar estimates in N137. At the imaginary line, if the band stop has not occurred, the maximizing plane modulus times the weight is \(\ge c_d\sqrt s\,e^{kH_*s/2-O(1)}\), so the fourth norm of the corresponding \(G_\sigma\) is at least a fixed multiple of this by area mean on a disk of radius comparable to \(s\). This forces a level exit before then. These path statements use only a single lift, with the same compactness and polarity justification as N137. Consequently the event of a level exit carrying a true \(a\) in the band has probability at least \(1-e(d,L)\).

There, for a maximizing sign \(\sigma\), **every** joint height \(t\) in \(R<|t|<Ks\) satisfies
\[
 -\frac{\sigma k}{2}\Im(t+b)+\tfrac12\log|t-b|
       =n-\tfrac14\log(2\pi(K^2-R^2/s^2))+o_{\Pr}(1).                 \tag{4}
\]
Indeed the value is exactly the negative of the prescribed weighted plane. In particular no intermediate first height with \(R<|t|< (2h_0/k-o(1))s\) is possible at these exits. For **any** two such joint heights, with their own radial determinations,
\[
 \frac{\sqrt{t_1-b}}{\sqrt{t_2-b}}
      \exp\!\left(\frac{\sigma ik(t_1-t_2)}2\right)=1+o_{\Pr}(1).      \tag{5}
\]
The square roots must be evaluated on the marked cone. Squaring removes their signs. For heights on a fixed compact subannulus of the scaled plane the imaginary shift is thus
\[
          \Im(t_1-t_2)=\frac{\sigma}{k}\log|t_1/t_2|+o_{\Pr}(1).
\]
Another Herglotz wave would change both the lower test at the line and the amplitude on the left in (5). The estimate on the derivative does not itself eliminate the possibility of an empty second fiber in this annulus, or compare a disappearing height with the singularity \(t=0\).
