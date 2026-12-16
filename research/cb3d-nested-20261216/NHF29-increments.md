# NHF29. Conditional unit-scale phase motion across every prescribed low edge

Work in the actual one-point situation of NDT28-phase. Take a fixed finite connected marked graph of N185, any designated vertex $b$, and a common Brownian continuation from an ordinary starting chart. Use $m=n+h$ for any fixed $h>0$, and stop at the **graph** first hits $\tau_n,\tau_m$ of the respective $K_n,K_m$. Work on simultaneous selected levels for NDT28 at $n,m$, which may also satisfy NHF29-envelope and N213. This selection is possible: the exceptional sets measured in $dn/(n\log n)$ have the same vanishing relative cost under a fixed additive translate, and $f_m/f_n\to1$ can be included as in N213. In particular $\alpha_m/\alpha_n\to1$.

Let $E$ be the event at $\tau_n$ of a true marked high $a$ over $b$ in a fixed compact bank window of nonempty relative interior, on the corresponding maximizing sign $\sigma$. Require (1)–(3) of NDT28-phase at the initial stop with errors $o(1)$ in their normalized forms and the near-maximum conclusions of NHJ27-synced there. Require all vertex moduli $\le C\ell_n$ there. The errors can be taken sufficiently slow, and the bank window slightly enlarged in the ambient plane, that $\Pr(E)\ge c_E\alpha_n$ by NDT28-phase. These requirements use **only data at the first graph stop**, without requiring any favorable future completion. Choose the mark measurably from those on the event, retaining the same label. All statements below continue to hold if further restricted to any event of the first stopped history with probability bounded below by a fixed multiple of $\alpha_n$. Any finite list of additional genuine high labels over vertices already in the graph may also be retained if they are present in fixed compact bank windows with the same estimates. No existence of those additional labels is assumed.

Write
\[
        C_{\sigma,j}(t)=\sqrt{1-x_j(t)}\,s_\sigma(1,x_j(t)),
                  \qquad \tau_n\le t\le\tau_m
\]
on continuously lifted determinations for the vertices. With probability tending to one conditional on $E$, all these anchors are nonzero along this segment. For their continuous complex logarithm **increments** $\Lambda_j(t)$ from $\tau_n$, and the continued chosen height $a(t)$, one has in probability given $E$
\[
 \begin{split}
    \max_j\sup_{\tau_n\le t\le\tau_m}
                    |\Lambda_j(t)-\Lambda_b(t)|&\longrightarrow0,\\
    \sup_{\tau_n\le t\le\tau_m}
       |\Lambda_b(t)-\sigma ik(a(t)-a(\tau_n))/2|&\longrightarrow0,
       \qquad \Re\Lambda_b(\tau_m)=h+o_{\Pr}(1).                      \tag{1}
 \end{split}
\]
Every extra high label present with the stated initial conditions has this **same** increment to $o_{\Pr}(1)$ in unscaled height. Moreover the imaginary increment at the later graph stop has the conditional Cauchy law. For every fixed real $\xi$, writing $\mathcal F$ for the history through $\tau_n$,
\[
  \mathbb E\left[
   \left|\mathbb E(e^{i\xi\Im\Lambda_b(\tau_m)}\mid\mathcal F)
                        -e^{-h|\xi|}\right|\,\middle|\, E\right]\to0. \tag{2}
\]
One may assign zero increments on the exceptional paths where a logarithm is unavailable. In particular the oriented real displacement $\sigma k\Re(a(\tau_m)-a(\tau_n))/2$ has the same limiting characteristic function, including after arbitrary conditioning of positive relative mass on the initial history. The conclusions concern a fixed graph, not every label approaching the puncture at once.

## 1. Uniform estimates over the intervening path

At the upper level $m$ exclude escapes to $R/2$ for $R=m^{1/100}$ and encounters of two distinct vertices closer than $\ell_m m^{-1/2000}$, at any time before or at $\tau_m$. Their total probability is $O(D_m/\log m)=o(\alpha_n)$: the proof in N185 with the temporary stop additionally stopped when the specified pair first gets this close gives the bound. Indeed the logarithm of its separation has expected value bounded below by its initial value after the upper cutoff, while its positive part is bounded in expectation by the sum of the two initial Green functions plus a constant. Use a finite union. The angular bad cells in N183 are already excluded for **all visited points** at a further power-small probability cost.

Consequently, for any fixed $L>0$, whenever one vertex is in the small disk with short anchored total at sign $\sigma$ of modulus at least $e^{n-L}$, it and every other vertex have conformal depth $\le m^{-1/2}$ for $K_m$, and at every edge $i,j$
\[
                       C_{\sigma,i}^2+C_{\sigma,j}^2
                                     =O(e^{2m}m^{-c}).               \tag{3}
\]
Here the sign starts at any fixed vertex and is propagated across the finite graph. To verify uniformity, start at that vertex and use the early bound in NHJ27-synced: depth exceeding $m^{-1/2}$ would bound its short test by $\exp(m-m^{2/5})$. In the rectangular argument of N185 the two endpoints are actual visited points with the stated separation. Their arcs are controlled by the same good-cell event, and all early, late and test-leg bounds in NHJ27-synced apply deterministically to them. The joint zero makes the two transported anchored values cancel to $O(e^m m^{-c})$. The next endpoint cannot have depth greater than $m^{-1/2}$ by the same early bound. Iterate over the finite graph, with the initial fixed fraction $e^{-(L+h)}$ of the upper level preserved up to $o(1)$. Subtracting the bounded anchor plane and reversing the weight on both squares does not change (3). This argument uses no choice of a moving vertex as a new starting germ.

Use also §4 of NDT28-area **at every visited point of deficit $\le L+h+2$**, outside failure probability $o(D_m/\log m)$. The proof there uses $j=1$ for deficit at most 1. Here take the first fixed dyadic $j\ge L+h+2$ instead. The transverse length becomes $O(\epsilon_m j^{3/2}/m)=o(1/m)$ and the same Poisson argument applies. The estimate is valid on both marks out to any fixed test radius $M m$. It holds also on the boundary of the upper test compactum where an actual contact occurs. These exceptional costs are negligible conditional on $E$.

## 2. A common nonvanishing segment

Follow the designated scattered $C_{\sigma,b}$ from $\tau_n$ until the first of $\tau_m$, a drop of its modulus to $e^{n-L}$, or departure of $x_b$ from the fixed disk $|x_b|<1/8$. The last event can only follow a drop by compactness. The real log increment up to this stop is a bounded martingale in
$[-L-o(1),h+o(1)]$, by the $J$ bound for the total and the bounded plane term. The slight change from total to scattered in (3) is covered by increasing $L$ by 1 there. Conditional on the first history in $E$, the chance of a drop is at most
\[
                           \frac{h+o(1)}{h+L-o(1)}.
\]
The complex log increment until this stop is a conformal local martingale, with imaginary part tight in maximum for fixed $L,h$. Indeed the real part is bounded and the imaginary part has identical bracket, giving a uniform bound on its maximal second moment by stopping and the martingale isometry. Impose also $\sup|\Im\Lambda_b|\le K$ for a fixed large $K$. The additional probability cost is $O_{h,L}(K^{-2})$.

Work first on these no-drop paths after deleting §1's failures. By (3) all the other anchors stay bounded below by $\frac12 e^{n-L}$ in modulus and all vertex moduli are $O(\ell_m)$ throughout. The ratios $C_{\sigma,j}^2/C_{\sigma,b}^2$ are within $o(1)$ of the constant $(-1)^{d(b,j)}$ uniformly in time. Dividing by their initial values, the ratios have a continuous logarithm uniformly $o(1)$ with value zero initially. Therefore the first statement of (1) holds for the **unwrapped** logarithms. A comparison just at the two endpoints would not establish this assertion.

## 3. The propagated true plane fixes the displacement

Take the actual chosen mark over $b$ through the segment. Away from the countable critical values and the polar puncture it continues over the finite band in the height plane as in N213. Initially $|a(\tau_n)|\asymp n$. Stop temporarily if the displacement reaches a fixed $R_*>1$. On this part, NDT28-area at the visited point and the actual high equation give
\[
 \sqrt{a(t)-x_b(t)}
       \exp(\sigma ik(a(t)+x_b(t))/2)
        =-C_{\sigma,b}(t)+o(e^m)
\]
with a compatible determination. For safety one can simply square the identity: the two short-anchor squares differ by $O(1+e^m)$ by the regular even-part bound, so the comparison is independent of this determination. Since $L,h$ are fixed the error is relative $o(1)$. Divide the squared relation by its initial value, using
\[
 \frac{a(t)-x_b(t)}{a(\tau_n)-x_b(\tau_n)}=1+O_{R_*}(1/n),
           \qquad x_b(t)-x_b(\tau_n)=o(1).
\]
Hence $\exp\{\sigma ik(a(t)-a(\tau_n))-2\Lambda_b(t)\}=1+o(1)$ uniformly. The exponent starts at zero and is continuous, so is itself $o(1)$. Choose $R_*$ larger than $4(1+h+L+K)/k$ to preclude the temporary stop. In particular the true non-growing sign has exponentially small plane value at this mark. Its scattered anchor is $o(e^m)$ by the same profile estimate. At $\tau_m$, NHJ27-synced says one sign is maximizing at all short anchors and the designated one must therefore be $\sigma$. This yields $\Re\Lambda_b(\tau_m)=h+o(1)$. Repeat the same argument for any specified additional high label. By (3) its starting sign is the same. Taking $n\to\infty$, then $K\to\infty$ for each $L$, then $L\to\infty$ proves (1).

Finally for $\xi>0$ the stopped exponential $\exp(\xi\Lambda_b)$ is a bounded martingale up to the designated drop or graph stop, with modulus at most $\exp(\xi(h+o(1)))$. Its conditional expectation at the initial stop is 1. On the good paths it differs from $e^{\xi h} e^{i\xi\Im\Lambda_b(\tau_m)}$ by $o(1)$; all other paths are charged by their probabilities times a fixed bound. Taking conditional errors in $L^1$ as in (2) and using the same limits proves that formula for $\xi>0$. Use conjugation for $\xi<0$ and the constant for $\xi=0$. The standard Cauchy density $h/(\pi(t^2+h^2))$ has this Fourier transform. In particular all these laws apply to the increments of the **low** neighbors even without high marks at those neighbors.

The original exponential is used in §3 with its exact coefficient and sign. An arbitrary additional illumination gives extra terms there and the conversion of log displacements to true unscaled heights is not valid on that basis. This result says nothing yet about the creation of a high mark at an unmarked neighboring vertex or the persistence of these estimates through an excursion of macroscopic log depth.
