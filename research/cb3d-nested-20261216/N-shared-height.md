# N137. Two actual joint heights at the same opposite coordinate move by the same macroscopic increment

Use N135 on the unresolved true puncture alternative. Retain both radial determinations and the single prescribed plane. Let \(s\to\infty\) along a sequence. Suppose at a common \(b=b_s\) there are two joint heights \(a_1,a_2\) on the normalization of the selected closed union \(D\), both regular under projection to \(b\), such that
\[
      c s\le |a_j|\le C s,\qquad j=1,2,\qquad
      \Im a_1=o(s).
\]
Suppose the physical profiles of both signs initially satisfy
\[
 \log^+\sup_{R<|t|<K s,\ {\rm both\ marks}}|H_\sigma(t,b)|=o(s)
                    \quad\text{for every fixed }K.
\]
This is the conclusion at NDS-04 horizontal starts, taking \(R\) large enough. It does not assert the existence of the second height there. It implies the same initial estimate for \(G_\sigma\) by integration from \(a_1\), and \(\Im a_2=o(s)\) by testing at \(a_2\) with the two signs.

Run **a single planar Brownian motion in \(b\)** starting at \(b_s\), lifting separately from the two marked points. Use either of the first heights as clock if desired. For any fixed \(h>0\), with probability tending to one, both lifts continue to the first time \(\tau\) at which either imaginary part has absolute value \(hs\). Up to that stopping time,
\[
 \sup_{u\le\tau}
  \frac{\big|(a_1(u)-a_2(u))-(a_1(0)-a_2(0))\big|}{s}
                      \longrightarrow0\quad\text{in probability}.      \tag{1}
\]
The same holds for the bracket of the complex difference divided by \(s^2\). In particular an initial real displacement of order \(s\) cannot rotate to a displacement of order \(s\) in the imaginary direction during an ordinary coupled excursion. This estimate holds on both signs of the original plane, without counting any finite selection of angular modes.

## Proof

Fix small \(d<c\) and large \(L>C+h\). Stop also at the first exit of either height from \(ds<|a_j|<Ls\); write \(\theta\) for the combined stop. The common \(b\) remains bounded by \(\delta_s\) of N135 before this time, so the stopped base motion has finite clock almost surely. In the respective height clocks the two processes are planar Brownian motions; no independence between them is used. No finite death occurs before \(\theta\) almost surely. Indeed a bounded lift with nonzero coordinates has limiting projections by martingale convergence on this band, the \(b\) limit avoids zero and the countable singular and critical values, and a compact lifting chart at a cluster point continues the lift as in N135. The common planar path exits any bounded disk in finite time. Thus the two paths actually reach a stop.

In either clock N135 can be used with the extra stopping, or directly in the common \(b\) clock by conformal time change. Its initial costs are \(o(s)\). For every visited height \(a_i(u)\) the other lift has controlled the whole fiber by (1) there. Therefore for \(i,j\) in either order and \(\varepsilon=\pm1\),
\[
 \varepsilon\Im a_i(u)\le
       \max(0,\sup_{v\le u}\varepsilon\Im a_j(v))+o_{\Pr}(s)
                    \qquad(0\le u\le\theta).
\]
Here \(o_{\Pr}\) means convergence to zero in probability after division by the indicated scale. The rooted power \(s^{1/2}\) in the plane makes only a logarithmic contribution. The estimate uses N135 with a larger fixed outer size covering both paths. Thus the two upper records agree to \(o_{\Pr}(s)\); the two lower records do also.

For \(0<\alpha<h\), on a stop by the upper line, except for an event of probability tending to zero the other height has already reached \((h-\alpha)s\) in imaginary part. After the first such hit the probability of falling to \((h-\sqrt\alpha)s\) before reaching \(hs\) is at most \(\sqrt\alpha\), by the one-dimensional hitting probabilities for the height's own Brownian clock, extended after the stop if needed. This argument uses the first hit as a stopping time, with no conditioning on future success. It applies to either label and also at the lower line. Hence on a horizontal-line stop the two imaginary parts at \(\theta\) differ by \(o_{\Pr}(s)\), by first taking \(s\to\infty\) and then \(\alpha\to0\).

The probability of a band stop before hitting a line can be made arbitrarily small, uniformly in \(s\), by taking \(L\to\infty\) and then \(d\downarrow0\). Indeed rescale each planar Brownian motion by \(s\), starting on the compact annulus \(c\le|z|\le C\). Before the first imaginary hit of \(\pm h\) the maximum modulus has uniformly vanishing upper tail, by first bounding the one-dimensional exit time and then the planar displacement. The probability of hitting the disk of radius \(d\) before radius \(L\) is at most \(\log(L/c)/\log(L/d)\). Use the sum over the two motions. Denote the resulting upper bound by \(e(d,L)\).

The difference \(a_1-a_2\) is a holomorphic local martingale on the coupled paths. In particular both real coordinates of the difference have the **same bracket**, including the full correlation terms. At the combined stop the imaginary difference is bounded by \(2hs\), and its squared normalized expectation has limsup at most \(4h^2 e(d,L)\). The initial imaginary difference divided by \(s\) tends to zero. By stopped martingale isometry, the expected brackets of both components divided by \(s^2\) have the same upper bound in the limit. The maximal inequality bounds both whole displacements, so this proves (1) on sending \(L\) large and \(d\) small and discarding the band stops. The bracket assertion follows as well.

## Limit of the conclusion

This proves equality of **increments** at scale \(s\). The argument does not eliminate a real offset, even a nonzero limiting one after rescaling, and it has no uniform lower estimate on the second modulus. Distinct branches at the second true wall are not known to supply comparable moduli at an NDS-04 start. A claim about all pairs by propagation down to \(|a_2|\ll s\) would require a new argument: the small-disk probability used above is not small for a starting point already near that disk.
