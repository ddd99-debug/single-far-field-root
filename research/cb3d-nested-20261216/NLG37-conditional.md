# NLG37-2. An exact angular first moment over all terminal labels and its critical phase test

Use the symmetric compactum \(K=K(n,n)\), capacity \(d\), exterior coordinate \(Z=\Phi^{-1}\) and the true one-puncture continuation in N241. The letters \(X,Y\) denote both projections of one Brownian path on the actual marked normalization, stopped at the first contact with \(K\). A regular fixed start \((x_0,\bar x_0)\) on a true signed meridian, with \(\Re x_0\ne0\), suffices. No exterior sweep is needed for this test. Interchange and conjugation are taken together, or the law is averaged with its interchanged conjugate. At a tie between contacts average the two designations. Put \(\varsigma=\operatorname{sign}(\Re x_0)\) and
\[
      F(x)=d\big(1/Z(x)+Z(x)\big),\qquad M=2|\Re x_0|>0 .
\]
On the contact circle \(F\) has the real angular value \(2d\cos\theta\). Off \(K\), \(F(x)=x+O(\ell)\) uniformly, by the conformal expansion at zero and exterior distortion elsewhere. We use angular boundary values on the stopped path, even if a physical point has more than one access.

Designate the contacting projection by \(x\), the other by \(y\), and the contacting angle by \(\zeta\), with \(\omega(d\zeta)=d\theta/(2\pi)\) on the circle. Define the single complex density
\[
        G(\zeta)\,d\omega(\zeta)
                = \varsigma\,{\bf E}\big[F(y)\,;\ \zeta\in d\zeta\big].
                                                                    \tag{1}
\]
This is a signed projection of the entire marked law, with a single overall sign \(\varsigma\). It incorporates **all** low labels, shared angles, multiple high labels and both contact orders. No independent angular coupling is imposed. The contact density is bounded, so the moment estimates below give \(G\in L^a\) for every finite \(a\) at each fixed \(n\), by conditional Jensen. We have \(G(\bar\zeta)=\overline{G(\zeta)}\).

## 1. Integrability at a fixed level

For clarity, removing a temporary far cutoff requires all finite moments here because the exponent of the angular multiplier can approach one. At each fixed sufficiently large \(n\),
\[
        \Pr\{\sup_{\rm until\ contact}\max(|X|,|Y|)>R\}
                      \le C_n e^{-c_n\sqrt R}\quad(R\gg_n1).           \tag{2}
\]
One way to obtain (2) uses the actual history estimate in NOC35-records §1. Use only the fixed terminal bound \(J\le e^n\) for both signs on the small part of either projected path. With the homogeneous propagator removed, the expected squared maximum of the forced integral on the enlarged two-turn test strip up to dyadic radius \(T\) is bounded by \(C_n e^{C\sqrt T}\). This follows exactly as there from the bounded mixed coefficient, the two ordered factorials, and Itô isometry in the area norm. At a fixed compact start one uses finite expected occupation of the small physical disk before its own contact. For example the killed density in conformal coordinates is the disk Green function with pole \(Z(x_0)\) up to the fixed normalization of Brownian motion, evaluated at \(Z(x)\) by conformal invariance of planar Green functions. The small physical disk can be chosen separated from both starts, making that density bounded there at fixed \(n\). The bound applies to each projection by completing it after the pair stop, as in N241. On each small excursion use increments of the same stochastic integral, a bounded-price entry state and the strip interior estimate of NOC35-records, on both marks.

More explicitly, increase the constant in \(C\sqrt T\) and use squared-mean Markov with an extra factor \(e^{2a}\) for \(a\ge1\). Summing the failure bounds over dyadic \(T\ge4\), the two signs and both projections costs \(C_n e^{-2a}\), since \(\sum_T e^{-c\sqrt T}<\infty\). On the remaining paths the log modulus of each weighted scattered entry with the small coordinate on that history and opposite test \(|t|\ge1\) is at most \(C_n+C\sqrt{|t|}+a\), absorbing the polynomial strip lengths in the square-root term. At a genuine joint zero with one projection of sufficiently large modulus, R2243 forces the other into this small disk. Use the growing plane sign there. Its modulus with the weight forces each imaginary coordinate up to the temporary radius \(R\) into \(|\Im x|\le C_n+C\sqrt R+C a\). With \(a=\sqrt R\), the probability of reaching \(R\) in this strip is \(O_n(e^{-c_n\sqrt R})\) by the Brownian strip estimate on either time-changed projection. The strip estimate follows also by crossing consecutive squares of side a fixed multiple of the strip width, with a fixed positive chance of vertical exit before each next horizontal advance. This proves (2) and justifies the moment assertion. The true plane and both radiation determinations are used here.

## 2. The test and what survives the angular limit

For each \(0<\delta<\pi/2\) and each fixed \(0<\epsilon<M/4\), define a real bounded odd boundary phase \(p\) by the following rule. Set \(p=0\) where \(|G|\le\epsilon\) or \(\Im G=0\). Else take the unique argument \(\pi/2-\arg G\) modulo \(\pi\) strictly between \(-\pi/2,\pi/2\), clipping to the interval \([-\pi/2+\delta,\pi/2-\delta]\). Thus \(p(\bar\zeta)=-p(\zeta)\). Let \(P\) be holomorphic in the parameter disk with real part the Poisson extension of \(p\), with \(P(0)=0\), and let \(E=\exp(iP)\). Then
\[
             \Re E>0,\qquad E(0)=1,\qquad
          \|E\|_{H^r}^r\le \sec(r(\pi/2-\delta)),
                   \quad 1<r<\frac{\pi}{\pi-2\delta}.                \tag{3}
\]
Indeed the positive harmonic real part of \(\exp(irP)\) has mean one and bounds its modulus times \(\cos(r(\pi/2-\delta))\). The usual radial limits and \(L^r\) convergence can also be obtained by first taking any slightly larger exponent in (3), then uniform integrability of the disk martingale. The stopped values of \(E\) along either projected path up to first contact have bounded \(L^r\) norm by the terminal Poisson laws from the respective starts and conditional expectation. As \(Z(x_0)=O(d)\), the bounded-real-part estimate for \(P\) gives \(E(Z(x_0))=1+O(d)\) by the Schwarz integral, uniformly in \(\epsilon,\delta\). The same holds at the conjugate start.

Apply optional sampling to the holomorphic expression
\[
       \varsigma\big[F(Y)E(Z(X))+F(X)E(Z(Y))\big].
\]
Its stopped family is uniformly integrable by (2), (3), Hölder with an exponent slightly below \(r\), and the martingale maximal inequality after completing each individual coordinate. On compact exhaustions the expression is holomorphic on the actual normalization. At a first contact the real part of the term using \(E\) on the other coordinate has absolute value at most \(2d\,\Re E(Z(y))\). Its expected absolute value is \(O(d)\), by positivity and the sum of the two stopped expectation bounds. This particular step fails with a general complex-valued trace in place of the real Joukowski trace \(F(x)\). The remaining term gives
\[
                 \Re\int E(\zeta)G(\zeta)\,d\omega
                                 = M+O(\ell).                        \tag{4}
\]
The constants are uniform in \(\epsilon,\delta\).

Off the small and real sets, the intended boundary phase kills \(\Re(EG)\) **exactly** wherever no clipping was needed. On a clipped angle write \(G=a+ib\). The representative chosen above has the sign of \(ab\) when \(a\ne0\); hence \(a\cos p-b\sin p\) has the sign of \(a\) and modulus at most \(|a|\cos p\) after clipping. The case \(a=0\) has \(p=0\). On the real set the same bound is immediate with our convention. On the small set \(|\Re(EG)|\le\epsilon\,\Re E\) since \(p=0\). It follows that, with
\[
        C_\delta=\{\Re G>0,\ |\Im G|\le (\tan\delta)\Re G\},
\]
\[
 M-\epsilon-O(\ell)
       \le \int_{C_\delta}(\Re G)\,\Re E\,d\omega
       \le \sec(r(\pi/2-\delta))^{1/r}
          \|\mathbf 1_{C_\delta}\Re G\|_{r/(r-1)}.                   \tag{5}
\]
In particular at every sufficiently large fixed level the essential supremum of the positive real component on every arbitrarily narrow such cone is at least \(M-\epsilon-O(\ell)\), since \(\int\Re E=1\). This constrains the conditional mean of all genuine labels at one angle. It does not select the sign of a single unknown auxiliary partner.

For comparison, testing with bounded analytic functions of the disk in place of \(E\) also gives a useful exact diagnostic. Completing the noncontact coordinate to its Poisson angles, its coefficient is a real density \(h\) bounded by \(C d\), since the conditional factor \(F(x)\) is real and bounded there. For every analytic polynomial \(B\),
\[
   \int (G+h)B\,d\omega
      =\varsigma\{F(\bar x_0) B(Z(x_0))+F(x_0) B(Z(\bar x_0))\}.
                                                                    \tag{6}
\]
Here \(h\) includes the overall sign and the symmetric choice of designations. Thus \(G\) differs in essential sup norm by \(O(\ell)\) from boundary values of a Hardy function of mean \(M\), by deleting the explicitly prescribed negative Fourier modes of the right side of (6) and adjusting the constant. Indeed the negative modes have sum of absolute values \(O_{x_0}(d)\). This identity applies to every fixed start, without an assumed alignment of the angles.

## 3. Countertest at critical exponent one

One cannot set \(\delta=0\) by deleting a measure-zero real set. On the ordinary circle take \(G=1+\zeta\), analytic with real mean one. Away from its zero and the real positive crossing the phase prescribed for exact removal is \(\pi/2-\theta/2\) for \(0<\theta<2\pi\). With no small-set cutoff, the corresponding holomorphic \(E=1/(1-z)\) has positive real part and \(E(0)=1\). The product
\[
                       E G=(1+z)/(1-z)
\]
has purely imaginary boundary values almost everywhere and mean one at the center. Its harmonic real part has a point mass at \(1\). This example is a boundary-function countertest to the limiting argument, not a physical nested configuration. The choice of a small positive cutoff away from a neighborhood of \(1\) would not eliminate the \(\pi\) phase jump there.

The noncontact term and multiplicities in (4) are controlled without a cost depending on the number of low labels. What remains open is a physical mechanism excluding the concentration in (5). Power-small angular measure by itself does not imply that exclusion. The displayed conclusions use the actual pure forcing for the integrability input and do not infer any general incompatibility from the Hardy identity alone.
