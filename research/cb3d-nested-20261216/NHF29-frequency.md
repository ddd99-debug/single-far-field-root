# NHF29. A two-sided angular window for the unscaled high phase

Work with NHF29-envelope and the actual one-point setting of N211, using the same fixed single plane and its true conjugate continuation. On the angular high events of NDT28-phase write $a$ for the unique high label, $Y=a/n$, and $P_{\sigma,n}(z)=z f_{\sigma,n}(z)^2$ for the normalized disk functions of NOR26-analytic. Use $\sigma=\pm1$ for the plane exponent in $G_\sigma(t,x)=-\sqrt{t-x}\exp(\sigma ik(t+x)/2)$ at the actual joint zero. With $\zeta=e^{i\theta}$, $x=\Phi_n(\zeta)$, the angular high event $E_n$ may be taken of probability $(1+o(1))\alpha_n$, with excluded high count $o(\alpha_n)$. Then for some fixed $c>0$, uniformly over disk holomorphic $B$ with $\|B\|_\infty\le1$ and integers
\[
                 0\le m\le c\, n\log n/D_n,
\]
one has for each sign and every fixed continuous bounded complex function $h$ of $Y$ **on the corresponding bank in the sense specified below**
\[
 \int_{E_n}\zeta^{-m} B(\zeta)\,
            P_{\sigma,n}(\zeta)\,h(\Re Y)\,\frac{d\theta}{2\pi}
                                =o(\alpha_n).                          \tag{1}
\]
Here $h$ is simply a continuous bounded function on $\mathbb R$. The opposite bank contributes $o(\alpha_n)$ because there $P_{\sigma,n}=o(1)$. The estimate applies on the simultaneous levels of NHF29-envelope. The bound in (1) is for the full amplitude of the oscillatory phase, without reducing its frequency by a fixed factor.

We first establish a strip version with $h$ replaced by an entire multiplier $H(Y)$ bounded, with bounded derivative, in a fixed enlarged horizontal strip. The eventual resolution in $h$ follows by weak convergence. Set $a_0=2/k$, choose $b_2>b_1>a_0$, and $W(Y)=\tanh(\lambda Y)$ for sufficiently small fixed $\lambda>0$ so that $|W|\le1$ on $|\Im Y|\le b_2+1$. In that strip the local analytic inverse
$A(w)=\operatorname{arctanh}(w)/\lambda$
has $A(W(Y))=Y$. Let $S_n(w)$ be the Taylor polynomial through degree $r=\lfloor c_0 n\rfloor$ at 0 of
\[
                      \exp(-2n+\sigma ikn A(w)).
\]
On some fixed circle $|w|=\rho<1$ the modulus is at most $e^{-n}$ by taking $\rho$ small. Take $c_0>0$ so small that $S_n$ and its derivative are $O(e^{-c_1 n})$ on the closed unit disk, by the coefficient bound $e^{-n}\rho^{-j}$. On $1\le |a|\le 2$ the Taylor remainder and its derivatives in $a$ through order two are bounded by $e^{-c_2 n\log n}$, by applying the series estimate on $|a|\le3$ and then Cauchy.

Use smooth cutoffs $\chi(a)$ vanishing for $|a|\le1$ and equal to 1 for $|a|\ge2$, and $\xi(\Im Y)$ equal to 1 for $|\Im Y|\le b_1$ and vanishing for $|\Im Y|\ge b_2$. For fixed $0<\delta\le1$ put
\[
 q(a)=\chi(a)\xi(\Im Y)\, a H(Y)e^{-\delta Y^8}
                \{\exp(-2n+\sigma ik a)-S_n(W(Y))\},\qquad Y=a/n.     \tag{2}
\]
The taper is bounded in the strip, and its modulus at large $|\Re Y|$ is bounded by $C_\delta e^{-3\delta |Y|^8/4}$. With $D$ from NHF29-envelope, for **every** marked point over $x=\Phi_n(z)$ on this strip,
\[
 \begin{split}
  |D(z)^2 q(a)| &\le C_{\delta,H}\exp(-c_\delta |Y|^8),\\
  |D(z)^2|\,(|\partial_{\bar a}q(a)|+|\Delta q(a)|)
     &\le C_{\delta,H}\left[
        e^{-c_2' n\log n}\mathbf1_{1\le|a|\le2}
         + e^{-c_\delta |Y|^8}\mathbf1_{b_1\le|\Im Y|\le b_2}\right].
                                                                    \tag{3}
 \end{split}
\]
Indeed for $|z|\ge C_0\ell_n$ the exact plane identity reads
\[
     a e^{-2n+\sigma ik a}
               =\frac{a}{a-x} e^{-\sigma ikx}
                                  (e^{-n}G_\sigma(a,x))^2.
\]
Use $|a|\ge1$, $|x|\le1/8$ and (1) of that note. Derivatives of the **explicit exponential in (2)** only introduce fixed factors, while derivatives of $H$ or the taper cost at most polynomial factors in $|Y|$ after shrinking the taper constant. The derivatives in (3) vanish outside the two cutoff regions by holomorphy. For the remaining $|z|<C_0\ell_n$, $x$ has a fixed positive lower bound in modulus by the expansion at zero; all heights are then bounded by R2243, and the Taylor remainder estimate applies on that fixed compact band too. There are no summands at $|z|<c_*d$ by N211, with $d=\operatorname{cap}(K_n)$.

## 1. A weighted derivative estimate

Write $N(z)=\#\{|a|\ge1\}$ over $\Phi_n(z)$ with multiplicities and $g=-\log|z|$. For every bounded holomorphic disk function $V$ of norm at most 1,
\[
                    \int g N(z)|V'(z)|^2\,dA(z)\le C(1+\log n).     \tag{4}
\]
Here and below the integrals in $z$ without a specified domain use the unit disk. To see this, on $1/2\le|z|<1$ put
\[
                    A(z)=\int_{1/2}^1|\Phi_n'(t z)|^2\,dt.
\]
The radial count bound of NPA27-product (6),(7) applies at every such interior point using the length up to $z$. That length after radius $1/2$ is bounded by $C\sqrt{A(z)}$, by substitution. It yields
$N(z)\le C(1+\log n+\log(1+A(z)))$.
The same argument for $|z|<1/2$ in the small physical disk gives $O(1+\log n)$ using the uniform early length from N183, starting at the fixed compact annulus for the small count cutoff of NPA27. Elsewhere the counts are bounded by compactness and escape.

The function $A(z)$ is nonnegative subharmonic on the annulus and has uniformly bounded circular means by area and $t|z|\ge1/4$. Its initial values on $|z|=1/2$ are uniformly bounded. It is bounded on this annulus by a nonnegative disk harmonic function $L$ with $L(0)\le C$. For instance take disk Poisson majorants from its circles $|z|=r\uparrow1$, add a uniform constant for the inner circle and use a locally convergent subsequence by Harnack. Let $J$ be the analytic function with real part $1+L$ and real initial value. Then $Q=J^{1/4}$ satisfies $\|Q\|_{H^2}^2\le C$, since $|J|^{1/2}\le\sqrt2\Re J^{1/2}$. In particular $\log(1+A)\le C |Q|^2$. The disk Green identity for $|VQ|^2$ and $|Q|^2$ gives
\[
 \int g |V'|^2 |Q|^2
       \le 2\int g \{|(VQ)'|^2+|Q'|^2\}\le C\|Q\|_{H^2}^2.
\]
The same identity for $|V|^2$ proves (4).

## 2. The test at negative frequencies

Use the trace
\[
                 T(z)=z^{-m}B(z)D(z)^3\sum_a q(a) .
\]
It vanishes on $|z|<c_*d$. In regular local charts its Laplacian sums
\[
 z^{-m}BD^3(\Delta q)(a)|a'|^2+
              4(z^{-m}BD^3)'(\partial_{\bar a}q)(a)\overline{a'} .
\]
As in N211 this formula holds through ramification by the normalized local charts. There are at most finitely many contributing clusters over a compact subset of the disk. By (3), in the second term one may take the respective factors
\[
                     |z|^{-m}(|B'|+3|D'|+m/|z|),
\]
leaving $|D|^2$ with the $q$ derivative.

For $1\le |a|\le 2$ the integrals of $g\sum |a'|^2$ and $gN$ are $\le C f_n$ by N211 (5),(6), and (4) controls the other factors by Cauchy–Schwarz. With $|z|\ge c_* d$ and $m\le c n\log n/D_n$, the factor $|z|^{-m-1}$ is at most $\exp(c_2' n\log n/2)$ after reducing the fixed $c$. Hence this whole contribution to the Green integral is exponentially small.

For $b_1\le|\Im Y|\le b_2$ and $|Y|\le n^{1/2}$,
\[
             F_n(a)\le C e^{-c_3 n},\qquad
                  g(x)\le F_n(a)\quad\text{on every label}.        \tag{5}
\]
Indeed the off-strip estimate of NHJ27-lines holds uniformly up to these radii: the growing plane exponent is at least $(k b_1/2)n$ up to a bounded term, the scattered term on the accessible radial path costs at most
$e^{n+C\sqrt{|a|}}(1+\sqrt{A_n})$ by NMA26-price, and $\sqrt{|a|}\le n^{3/4}$. The initial quotient is exponentially close to 1. Uniform escape at infinity places all labels past the initial circle. Annular Jensen of the normalized two-mark product gives (5) exactly as in N211. In particular $|z|^{-m-1}\le2$ on this entire part, irrespective of the much larger bound near the disk center. The area change bounds $\int g\sum |a'|^2$ on this part by $C n^3 e^{-c_3n}$. Apply (4), N211 (6) and Cauchy–Schwarz once more.

Finally for $|Y|>n^{1/2}$ the taper in (3) absorbs the global $\exp(O(n\log n))$ bound for the factor and still leaves $\exp(-c_\delta |Y|^8/2)$ after reducing constants. Its area change is integrable with exponentially small cost by $F_n(a)\le3 f_n$ on $|a|\ge2$, using NMA26-reciprocal's subharmonic comparison from infinity. These estimates prove
\[
                       \int g |\Delta T|\,dA=O_{\delta,H}(e^{-c_4 n}).
                                                                    \tag{6}
\]
Use Green at zero on circles of increasing radius. Passage to terminal angles follows by radial limits as in N211. The trace is bounded near the boundary by $C_{\delta,H}N(z)$ by (3), and $N$ there is integrably dominated along the radii by the NPA27-product count with full $A_n(\theta)$. Thus the absolute value of the angular mean of the terminal trace is bounded by the right side in (6).

## 3. Restoration of the physical phase

The discarded high count from NDT28-phase contributes $o(\alpha_n)$ by (3). On $E_n$, $Y$ tends in distribution after normalization to the two banks of NHJ27-lines and is tight. For bounded $|Y|$ in this event all cutoffs in (2) equal one, and
\[
  a e^{-2n+\sigma ik a}
          =e^{-2n}C_\sigma(x)^2+o(1)=P_{\sigma,n}(\zeta)+o(1)
\]
for the maximizing sign, using the odd anchor truncation of NOR26-analytic. For the other sign both sides are $o(1)$. The Taylor polynomial contributes $O_H(n e^{-c_1 n})$ there. The replacement of $D^3$ by 1 on this retained bounded part costs $o(\alpha_n)$ by (1) of NHF29-envelope, Cauchy–Schwarz, and $D_n/\log n=o(\alpha_n)$. At the unbounded end use (3) and then tightness, since the target phase has modulus $\le1$ and the taper is bounded on the banks. We have proved
\[
         \int_{E_n}\zeta^{-m}B P_{\sigma,n}
                     e^{-\delta Y^8}H(Y)\,\frac{d\theta}{2\pi}
                                  =o(\alpha_n)
\]
where for $H$ and taper only the limiting bank values at $\Re Y-\sigma i a_0$ are required (replace these factors by those bank values before removing the bounded cutoff).

Let $\delta$ decrease to zero along the countable selection. The taper is uniformly bounded on the banks and converges to 1 uniformly on compact parts. Apply this first to each $H(Y)=e^{itY}$ with fixed real $t$ and divide by its nonzero constant bank factor. For any proposed violating sequence of $m,B$, the resulting finite complex measures on $\Re Y$ after division by $\alpha_n$ have tight total variations dominated by the normalized indicator laws. Every weak limit has zero Fourier transform, so is zero. This yields (1) for all fixed bounded continuous $h$.

The uniform sign in the phase at a common first stop need not be a high event at the neighboring vertex. In particular (1) prohibits low angular frequencies of the **masked** true phase but does not turn the neighboring phase into an analytic angular test on this disk. On genuine mixed incidence the pointwise exponential identity used in (3) would contain further terms and is not available as stated.
