# NHA39-5. Removing the safety lines by a radial majorant on the full cone

Use NHA39-3 and NHA39-4 on the same one-axis-puncture branch. Choose any two external short thresholds \(u_+,u_-\in[N,2N]\). Follow the genuine pair until the first of the four short hits, without distant truncation. Write \(Z_{\max}\) for the maximum of the two coordinate moduli up to then. For every \(R\ge C_0N\) and every fixed \(a>0\), uniformly for the stated start laws,
\[
       \Pr\{Z_{\max}\ge R\}
                  \le C e^{-cR/(N+\sqrt R)}+C e^{-c\sqrt R},
       \qquad
       {\bf E}Z_{\max}^a\le C_a N^a .                                \tag{1}
\]
Only the upper short level \(2N\) is used in this part. There is no use of a root count or the exact identification of the first high label.

To prove (1), take for each sign its own short compactum at \(2N\). In the small physical disk in that exterior, put
\[
     V(b)=e^{-2N}\sup_{|t|\ge1/4,\ {\rm both\ turns}}
                             |H_\sigma(t,b)| e^{-C_1\sqrt{|t|}} .
\]
Here \(H_\sigma\) denotes the weighted scattered derivative. From the entrance at conformal radius \(C_2\ell_{2N}\) and along the actual radial path to \(b\), the mixed propagation of NHA39-3, now using **all** the forcing at its crude bound \(e^{2N}+C\), gives
\[
     |H_\sigma(t,b)|\le C e^{2N+C_3\sqrt{|t|}}(1+\sqrt{A(\theta)}),
          \qquad
     A(\theta)=\int_{1/2}^1|\Phi_{2N}'(r e^{i\theta})|^2\,dr .
\]
Indeed the propagator from each forcing position to the running radial point costs \(C e^{C\sqrt{|t|}}\) from the bounded physical endpoint displacement, and the radial length is \(O(1+\sqrt A)\). The fixed annulus before the entrance, if needed, uses R2243's compact estimate. Here \(C_3\) can be chosen uniformly in \(N\); it comes from compact initial data and the homogeneous equation on the fixed small \(b\)-disk. Choose \(C_1>C_3+1\). Local continuity and subharmonicity of \(V\) hold by compact bounds with strict damping. For clarity, local uniform control of the infinite supremum also follows directly from the same propagation with radial lengths bounded on compact subdisks and the uniform square-root constant at the entry. In the compact physical collar near the fixed outer cutoff the bound on \(V\) is \(<1\). Extend \((V-1)_+\) by zero beyond that collar. Its radial values are dominated for all radii by \(C(1+\sqrt A)\), with uniformly bounded angular mean by area and Cauchy–Schwarz. As in NHA39-3 the positive extension is bounded above by its boundary Poisson integral, using a.e. nonzero ordinary radial endpoints. Thus on the whole projected motion to its upper gate the probability of \(V>1+e^v\) at any time is \(\le C e^{-v}\) for \(v\ge1\), by the positive harmonic maximal estimate and the dominating starts.

Apply this separately for each sign and each projection with \(v=\sqrt R\), until the earlier of the true short stop and first attaining modulus \(R\). These finite-band motions exist by the two bounded clocks, point polarity and continuation of the true normalization as in N243. On the retained paths, whenever either coordinate, say \(Y\), is sufficiently large, \(X\) is in the small disk by R2243. The prescribed two planes give
\[
 \max_{\sigma=\pm1}|G_\sigma(Y,X)|
        =\sqrt{|Y-X|}\ \exp(k|\Im(Y+X)|/2).
\]
The upper short anchors have modulus \(\le e^{2N}+C\). Integrate \(H_\sigma\) over a path of length \(O(1+R)\) in the cone from 1 to \(Y\) on the actual turn. The result and the majorant show \(|\Im Y|\le C(N+\sqrt R)\); the other orientation gives the same bound for \(X\). Thus up to this first contact or radius both planar coordinates have remained in a strip of width \(C(N+\sqrt R)\). The planar probability to reach radius \(R\) there is \(\le C e^{-cR/(N+\sqrt R)}\), using the usual rectangle estimate and bounded initial positions. This gives (1) including the deleted maximal events. Sending \(R\) to infinity proves that no loss at infinity precedes the short hit, and a bounded path cannot run forever without contact by the same bounded-clock argument. Integrating the tail first to \(N^2\), then with the exponent \(c\sqrt R\), proves the moment bound.

Now take any joint law of the two thresholds with both one-dimensional densities \(\le C/N\), including the uniform square and the common uniform level. Use N245's genuine safety stop \(S\) first. By NHA39-3 the averaged \(p_*=21/20\) moments of each positive overshoot tend to zero. A safety hit entails at least one overshoot \(\ge N\), so its averaged probability is \(o(N^{-p_*})\). The extra charge with the safety stop removed is at most \(C N\,o(N^{-p_*(1-1/a)})=o(1)\) by (1) for any \(a>21\). For the nonnegative deficits before the safety stop use NHA39-4 (1) in each of the four orientations, raising the other sign to \(2N\) for the upper bound. For the positive excess use NHA39-3 directly. Thus if \(x\) is the winning contact, \(\sigma\) its sign and \(y\) its companion,
\[
     \boxed{\displaystyle
       \left\langle{\bf E}\,\mathbf1_{\{|y|>1\}}
          \left|u_\sigma+\sigma k\Im y/2-\tfrac12\log N\right|
                                                     \right\rangle=o(1).}
\]
This proves the safety-removal claim for the same starts as NHA39-4. The proof did not invoke the Hardy-test or multiplicity parts of NLG37-3. In particular a bound of this strength for a mixture has not been assumed: an additional incident spectrum need not obey the two true pure-plane evaluations at the full complex anchor.