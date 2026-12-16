# N143. A lower growth bound from fixed physical starts, even with empty maximum fibers

Use the unresolved physical puncture setting of N119 and N142. The closed union \(D\) of joint curves used for the height maximum may be chosen to contain just one physical real germ and its radial reflection. Put
\[
 M(v)=\sup\{|a|:(a,b)\text{ on }D,\ |b|=1/v\}
\]
on the actual radial double cover. Choose a fixed margin \(0<e<1/2\) and scales \(s=L(r)\), \(\ell=1/r\) as in N142, with \(L(r/(1+e/8))=o(s)\). Then for every fixed \(0<\beta<1\) there are constants \(C,P>0\) such that, for all sufficiently large scales in this sequence,
\[
 M\!\left(C r
       \left(1+\frac{\log s}{\log M(r/2)+\log r}\right)^P\right)
                                                      \ \ge\ s^\beta . \tag{1}
\]
No high root at a null-series maximum has been assumed. The argument can start at a fixed real germ, giving the weaker denominator \(\log r\), or at any regular root over \(|b|\ge 2\ell\) with modulus at least a fixed positive number, using its own logarithm in the denominator. It makes no assumption on a second lift. It uses the physical plane in the rare-event estimate below.

## 1. A version of N139 for the compact targets themselves

Suppose the successive exits are first hits of decreasing compacta in \(|b|\le 2\ell\), each containing 0 and connected. Start on an earlier target, at \(|x|\le 2\ell\), outside the first set to be hit. Then (1) of N139 holds for \(0<l<\ell/8\) with \(\delta\) replaced by \(C\ell\), provided every set reaches modulus \(\ell\). In this assertion each compactum is the entire complement in the finite plane. One may take the open sets \(D_j\) to be the whole complements, even when disconnected.

In fact the proof of N139 works with all the exit points and the start in \(|b|\le2\ell\). The only Green bound required in the dyadic annulus step is
\[
 G_j(z,y)\le C\left(1+\log^+(\ell/|z-y|)\right),\qquad |z|,|y|\le 6\ell .
\]
To see it, for Brownian motion killed on the continuum use successive stages out to \(40\ell\) followed, if still alive, by returns to \(10\ell\). There is a uniform positive probability at every stage (including the first) of hitting the continuum before leaving \(40\ell\), by the winding argument of N139, scaling lengths by \(\ell\). On the first stage use the enclosing disk Green bound. Each later stage starts at \(10\ell\) and so has uniformly bounded expected occupation density in the inner \(6\ell\) disk; the waiting portions give zero there. The geometric sum gives the claimed upper bound. The estimate follows for the Green kernels off the pole by interior continuity, or by monotone exhaustion. The disks and averaging annuli used in the proof of N139 (2) fit in these bounds for \(R\le4\ell\). In (3) the packing also needs only the size bound on the exit locations, not the whole domain. Every nearby complementary continuum is now large enough for the annular avoidance proof, so there is no small-hole term. This proves the assertion. Hitting times are finite by recurrence and the same winding test.

## 2. A quantitative gap at earlier height cutoff

In the definition of \(J\) in N142 change the height range to
\[
                 (1+e)\ell<|t|<s^\beta .
\]
Use, for instance, \(h_0=1/4,\ h_1=1/2\). All claims (2) there are unchanged, and by the connected-superlevel argument **every** point of \(B_{s,j}\) lies in the component of 0. At the first hit of the independently uniformly chosen target \(B_{s,n}\), from any specified start outside \(B_{s,j_0}\), the probability that the displayed height annulus contains any joint root is \(O(s^{-c_\beta})\) for some \(c_\beta>0\).

Here are the error estimates. Restart at \(B_{s,j_0}\) as in N142, now with no radial cap. Apply §1 directly to all subsequent first hits. Take \(\eta\in(\beta,1)\). On each of the last \(1+\lfloor\log s\rfloor\) intervals, allow time \(s^{-2\eta}\). By the averaged estimate of §1 and a union bound the failure probability is \(O(s^{-c})\) for some \(c>0\), since \(\ell=s^{-o(1)}\) and the number of levels is comparable to \(s\). The Brownian maximum bound for the total allowed time gives (3) of N142 simultaneously except with a further \(O(s^{-c'})\) probability. Use the extra stops of N142 §3 with this time bound, including if a path is in a different component. Its expected derivative norm estimate after division by \(\exp n\) is now
\[
  C_e s^{-\eta}(s^\beta+\ell^{-1})
                         \sum_{m=0}^{\lfloor\log s\rfloor}\exp(-m).
\]
There is also the initial \(O(1/s)\) cost. With probability \(1-O(s^{-c''})\), the derivative term and the oscillation on the whole cone are each below \(\exp n/4\), by Markov's inequality and N142 (3). Consequently one sign has scattered magnitude at least \(\exp n/2\) in the weighted normalization everywhere. The weighted physical plane has modulus at most \(C s^{\beta/2}\exp(C s^\beta)\) throughout. This proves the quantitative gap. No count over an infinite set of marked roots is needed. The upper cutoff is now sublinear in \(s\), which is essential for this rate by this proof.

## 3. Comparing the two Brownian projections

Take a regular starting root \(a_*,b_*\) with \(|b_*|\ge 2\ell,\ |a_*|\ge c_0>0\). Suppose for some \(v\ge 8r\) that \(M(v)<s^\beta\). Then \(|a|<s^\beta\) on the whole selected union above \(|b|\ge 1/v\). Indeed the upper envelope in N119 is subharmonic in \(X=1/b\) and bounded above near zero by the uniform R2243 escape property. Equivalently use the maximum principle there for \(\log^+|a|\) with removable upper bound. Thus at the start also \(|a_*|<s^\beta\).

Continue the starting root over one planar Brownian path in \(b\) to the earlier of the first hit of \(B_{s,n}\) and of \(|b|=1/v\), using the same uniform independent \(n\) as in §2. The first height is a bounded complex martingale up to this time. To check the continuation, the \(b\) range on the finite path is compact away from zero. The bounded \(a\) projection is time-changed planar Brownian motion; it converges and cannot converge to zero by polarity. Local normalization then continues the path away from the countable exceptional values of the \(b\) projection, as in N142. Endpoints for each of these fixed scales can be treated by the same argument. The \(b\)-projection Brownian path for the event in §2 is continued regardless of stopping the chosen root early.

The chance of reaching \(1/v\) before the target is at most \(C(r/v)^\alpha\) for an absolute \(\alpha>0\). Use nested annuli centered at 0 between those radii and \(\ell\) in decreasing order, with ratio 8 between successive inner tests. At each scale the continuum contains points both inside and outside the winding tube of N139, giving a uniform positive chance of killing before the next test. A bounded number of incomplete annuli is absorbed by the constant. Therefore except for probability at most
\[
                      C(r/v)^\alpha+C s^{-c_\beta},
\]
the terminal height satisfies \(|a_{\rm end}|\le(1+e)\ell\) by §2. Test the stopped martingale with \(\log^+(|a|/((1+e)\ell))\). The process is bounded submartingale, so
\[
 \log \frac{|a_*|}{(1+e)\ell}
    \ \le\ \big[C(r/v)^\alpha+C s^{-c_\beta}\big]
                        \log \frac{s^\beta}{(1+e)\ell}.               \tag{2}
\]
In particular one may take a fixed starting point of any true analytic wall arc. To obtain (1), approach a maximizing height over \(|b|=2\ell\) by regular values with \(|b|\ge2\ell\), using local openness of the projection. This is legitimate at each scale, with no need for a uniform inverse chart. The left side becomes \(\log M(r/2)+\log r-O(1)\); it is eventually positive and divergent by N119. Absorb the last error in (2), since \(s^{-c_\beta}\log s\to0\). Taking \(P=1/\alpha\) and a sufficiently large \(C\) in (1) contradicts (2) if \(M(v)<s^\beta\), proving the assertion.

The growth comparison still allows a very rapid increase of \(M\) on a narrow radial interval, and it does not recover a second comparable height on one fiber. The simultaneous small-height possibilities in N142 are not removed by this estimate.
