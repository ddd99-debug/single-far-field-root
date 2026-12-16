# NRP30. Conditional replacement distribution, critical angular coefficient and number of eligible marks

Use the notation and estimates of NRP30-tests. Let $v=\log m$, $s=-\log d$, $P_D=\Pr_*(D\mid\mathcal F)$, and $p_Z'=\Pr_*(R_Z\mid\mathcal F)$. All the measures below include the initial restriction $A$ of N219. Angular measures are normalized arclength $\lambda$. Denote by $\omega$ harmonic exit measure from zero in $|\Im w|<a_0$.

## 1. Conditional bank distribution after selecting any individual replacement

For each fixed bounded continuous $\varphi$ on the plane,
\[
 \mathbb E_*\mathbf1_A\sum_Z\left|
       \mathbb E_*[\mathbf1_{R_Z}\varphi(Z_m/m)\mid\mathcal F]
                           -p'_Z\int\varphi\,d\omega\right|=o(1/v).   \tag{1}
\]
The error can also be measured relative to $\Pr_*(A,\bigcup R_Z)$ on any sequence where that probability is at least an inverse power of $v$. In particular the estimate includes selection by the earlier history and which of its many labels wins. The conditional event $\zeta$ in a given measurable set is not included.

For proof, (1) of NRP30-tests with $p=0$, $H_Z=1$ gives all positive integer moments of the disk variables, and conjugation gives the negative phase moments. The exceptional probability in the full later list from N217 remains power-small at old high normalization. Thus all contributing disk variables $B(Z_m/m)$ have modulus $1+O(m^{-c})$ except at power-small cost, using the bounded cutoff convention. The scaled law on this list, together with the assigned labels, gives the stated comparison to uniform disk measure for every trigonometric polynomial on the phase. The absolute errors are summed over the conditional labels throughout. By (1) of N215 the total probability is $O(1/v)$, so uniform trigonometric approximation gives the assertion for continuous angular functions. When dividing through by a replacement probability bounded below by $v^{-C}$ apply the same argument after dividing, since every polynomial error is power-small. Compact horizontal truncation of the banks is justified **after** this disk comparison: the two ends of the banks correspond to the two disk points $\pm1$, and the uniform angular law has arbitrarily small mass in small neighborhoods of them. On the remaining arcs the inverse strip map is continuous with bounded derivative. Applying this to $\varphi$ proves (1). Equivalently, when the conditional choice of a mark and history is weighted by its own replacement probability of at least polynomial order in $1/v$ in total, the scaled height on replacement is asymptotically independent of that information. It need not be independent of the new angle $\zeta$.

## 2. Holomorphic angular densities through the first $q-1$ negative tests

For fixed $q\ge1$ define the conditional complex measures
\[
 M_{q,Z}(S)=\mathbb E_*[
       \mathbf1_{R_Z}\mathbf1_{\{\zeta\in S\}}\mathcal B_m(Z_m)^q
                     \mid\mathcal F].
\]
Then, writing $r_{q,Z}=dM_{q,Z}/d\lambda$,
\[
       \mathbb E_*\mathbf1_A\sum_Z
          \operatorname{dist}_{L^1(\lambda)}
                 (r_{q,Z},\,\zeta^q H^1)\ \le C_q m^{-c_q}.          \tag{2}
\]
Here $H^1$ is the usual Hardy space of analytic functions on the disk with integrable boundary values. The conditional law of the completed angle on $D$ is absolutely continuous: completing from $Y_*$ also on $D^c$, the full conditional law is disk harmonic measure from $z(Y_n)$ by the bounded harmonic martingale. Restriction preserves absolute continuity.

For elementary details, the annihilator of $\zeta^q H^1$ in $L^\infty$ under bilinear integration is $\zeta^{-(q-1)}H^\infty$. This follows by testing monomials and the Poisson extension of a bounded function whose negative coefficients vanish. The Hardy subspace is closed by the same Fourier characterization. Its distance in $L^1$ is therefore the corresponding dual supremum. There is a countable collection sufficient for this supremum, obtained by radial dilation and uniform polynomial approximation, then a rational approximation of the coefficients and norm adjustment. Radial dilation gives convergence against every $L^1$ function by dominated convergence at almost every angle. For each finite initial segment of the enumerated marks choose the maximizing tests to arbitrary tolerance from this countable set by the earlier history, use NRP30-tests with $p=q-1$, and pass to the countable sum. This proves (2).

In particular the order in (2) is controlled *for each previous mark*, with the errors summable, even though the Z variables have common motion. It still allows a rapidly rotating boundary phase. The analytic multiplier cannot be replaced by every bounded measurable angular event.

## 3. The missing critical Fourier coefficient for a specified mark

Let $Z$ be any **one** earlier-history-selected low mark on $A$ (restrict further if it exists only on some histories). Write $c_0=B'(0)$, $Y^\flat=Y\,\Xi(Y)$ with the large cutoff of NRP30-tests. Use a fixed small $\eta$ for this cutoff. Before any approximation of low values the critical identity is
\[
\begin{split}
 &\mathbb E_*[\mathbf1_{R_Z}\zeta^{-q}\mathcal B_m(Z_m)^q
                                      \mid\mathcal F]\\
 &=\Xi(Y_n) z(Y_n)^{-q} B(Z_n/m)^q \\
 &\quad -
   \mathbb E_*\!\left[\mathbf1_{D^c}\Xi(Y_m)
       z(Y_m)^{-q}\Xi(Z_m) B(Z_m/m)^q\,\middle|\,\mathcal F\right]
                   +O_{L^1(A)}(m^{-c}).                              \tag{3}
\end{split}
\]
Here and in (3) a product with a cutoff is extended by zero off its support. In particular no exponentially growing uncut power of $Y_m$ is required. There is no smallness conclusion for the difference of these two displayed terms without another argument.

Indeed use the proof of NRP30-tests for this one chosen mark, but take $p=q$, $H_Z=1$ and **omit** the compact lower cutoff $\chi(Z)$. The full $B(Z/m)^q$ is regular at $Z=0$. Only the exponentially inexpensive drift bands remain, so that optional sampling at the joint stop with the $Y$ factor frozen afterwards gives the initial and final terms exactly up to exponentially small errors. The contributions on $D$ are estimated as in §3 of that proof, including replacement by $\zeta^{-q}$ and removal of the excess highs. The additional values on $D$ with $|Z_m|\le1$ cost $m^{-q+o(1)}$, using $|z(Y_*)|^{-1}\le e^{s+C}$. This proves (3).

Both occurrences on the right admit the product interpretation. At the start one may replace $\Xi(Y_n) z(Y_n)^{-q} B(Z_n/m)^q$ by
$\Xi(Y_n)(c_0Y_n Z_n/(md))^q$
in $L^1(A)$ up to a power error, since $|Z_n|\le1$, $|Y_n|>1$, and $z(y)^{-1}=y/d+O(1)$ there. Choose $\eta$ small enough for the polynomial factors in this expansion. In the survivor term restrict first to $|Z_m|\le1$. The portion of the survivor term with $|Z_m|>1$ is power-small: by the product inequality of NRP30-tests on both cutoffs its cost per such outcome is at most $C d^{-q}m^{q\eta}$, except on the exponentially small bad radial set. When both heights are bounded the same bound is automatic. Take $\eta$ sufficiently small relative to the exponent in the excess-count estimate divided by $q$. Thus one can write the second term with the product $(c_0Y_m Z_m/(md))^q$, retaining $\Xi(Y_m)$ and the indicator $|Z_m|\le1$ as above. This explains the difference from subcritical orders. A lower cutoff of a whole infinite list is no longer inexpensive at this order, and the normalized product can be of order one at both the initial and surviving endpoints.

## 4. A replacement priced at order $1/v$ must use unboundedly many competitors

With $p_Z=\Pr_*(|Z_m|>1\mid\mathcal F)$, we have
\[
               \mathbb E_*\mathbf1_A\sup_Z v p_Z=o(1).              \tag{4}
\]
Consequently any fixed number of earlier-history-selected labels accounts for only $o(1/v)$ of replacement. This assertion does not presume such a replacement rate is attained.

Indeed $K_m\subset K_n$, with $s_m-s_n=o(1)$ on N213's selection. The maps
$T=\Phi_m^{-1}\circ\Phi_n$
are univalent self-maps of the disk with $T(0)=0$, $T'(0)=e^{s_n-s_m}\to1$. They converge to the identity on compact subdisks by normality and Schwarz's lemma. Every smaller disk is contained in $T(\mathbb D)$ eventually by Rouché. Thus the points in $K_n$ exterior to $K_m$ have $g_m=o(1)$ uniformly; all the other points of $K_n$ have $g_m=0$. The harmonic maximum principle on the exterior of $K_n$ for $g_m-g_n$, including the removable value at infinity, gives
\[
                         \sup_x(g_m(x)-g_n(x))=o(1).
\]
On $A$ the expected sum of $g_n(Z_n)$ over the low list is power-small after normalization by N209 and N187. Hence $\mathbb E_*\mathbf1_A\sup_Z g_m(Z_n)=o(1)$. The summed conditional error estimate (1) of N219 now proves (4).

The infimum statement from (2), the critical two-product formula (3), and the individual bound (4) concern the same physical marks. None gives a lower bound for the total replacement rate or for its angular intersection with $E_m$ of the $Y$ projection. The original physical input enters NRP30-tests, N217 and N219; interpreting arbitrary auxiliary waves as though they obeyed those estimates is not justified.
