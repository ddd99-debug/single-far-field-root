# NHF29. A countertest to deducing simultaneous high events from angular frequency alone

This is a terminal-data example. It keeps the holomorphic angular anchors, a separated low edge and the new frequency and bank tests. Its high indicator is stipulated on the terminal circle. It supplies neither analytic incidence of the high mark over the whole disk, nor the same marked meridian motion through consecutive thresholds. In particular there is no physical scattering pair in this construction.

For integral $n$ take $\ell=1/\log(n+3)$, $\Phi(z)=\ell/z$ and use the edge $x=\Phi(z)$, $y=\Phi(-z)=-x$. Its radial determinations are $\pm ix$. A disk Brownian start at $\ell/x_*$ for fixed $x_*\ne0$ gives the two simultaneous low contacts with angular densities $1+O(\ell)$; we use normalized arclength as in the high-frequency test. Write $q=4n^2+2$ and $w=z^q$. Define $F_n$ to be the conformal map of the disk to
\[
       \Omega_n=\{a:k|\Im a|+\log|a|<2n\}\cup\{0\},\qquad
                 F_n(0)=0,\quad F_n'(0)>0 .
\]
This is a bounded star domain with a simple closed radial graph, since along each ray the left side increases strictly from minus infinity to infinity. The map has continuous boundary values and real Taylor coefficients by the symmetries and normalization. Define
\[
        f_{\sigma,n}(z)
           =z^{q/2}\sqrt{F_n(w)/w}\,
                       \exp(\sigma ikF_n(w)/2-n).
\]
The square root is taken positive at zero and exists on the disk by univalence. Boundary values are well-defined because $F_n$ has no boundary zero. The functions are odd, coefficient-reflected across the signs, and bounded in modulus by one, since
\[
        P_{\sigma,n}(z)=z f_{\sigma,n}(z)^2
                    =z F_n(w)\exp(\sigma ikF_n(w)-2n).             \tag{1}
\]
At each boundary point the maximizing sign has modulus one. Schwarz's lemma with the zero of order $q/2$ gives the early smallness $|f_{\sigma,n}|\le e^{-n/2}$ on $|z|\le C\ell$ for fixed $C$ and all late $n$. The low-edge relation of NOR26-order holds exactly for the half turn from $z$ to $-z$ through oddness.

Declare a high mark precisely on the arc
\[
         E_n=\{z=e^{i\theta}:|\theta|<(\log n)^{-1/2}\}.
\]
Assign it the value $a=F_n(z^q)$ there. Its relative density $\alpha_n=|E_n|/(2\pi)$ satisfies $\alpha_n\log n/D_n\to\infty$ for $D_n=1+\log(1/\ell)$. The two low vertices **never** both carry a high mark. On the high event the label has modulus at least $c n$, and
\[
  k|\Im a|/2=n-\tfrac12\log|a|,\qquad
  e^{-2n}(a-x)e^{\sigma ik(a+x)}
                      =P_{\sigma,n}(z)+o(1)                          \tag{2}
\]
uniformly for both signs, since $x=o(1)$, $z=1+o(1)$ and the right side of (1) has modulus at most one. In particular there is no uncontrolled integer phase rounding in this example.

The law of $a/n$ conditional on the high event tends to the two strip banks. In fact $w$ has density $1+O((q\alpha_n)^{-1})$ under this conditioning by counting turns. Under uniform $w$ the image law is the harmonic exit law from zero in $\Omega_n/n$. These domains are contained in the strip $|\Im Y|<2/k$ for all large $n$, since at $|\Im Y|\ge2/k$ one has $\log(n|Y|)>0$. Every compact subset of the strip is eventually contained. For a planar Brownian path started at zero, the exit times therefore converge to the strip exit time almost surely by continuity, compactness before each strictly earlier time and finite strip exit. This gives the bank law, with density as in NHJ27-lines. The opposite sign has modulus tending to zero in conditional probability; one may exclude an arbitrarily small relative tail to obtain uniform bank bounds. The law is independent of the limiting angle, whose conditional marginal tends to the point $1$. The mean log height is $\log n+O(1)$ under this conditioning: the uniform lower modulus was noted above, and the exit real part is bounded by the maximal real displacement before strip exit, which has a finite second moment by the finite mean strip exit time and the martingale maximal inequality.

The full frequency assertion of NHF29-frequency also holds. For $h(t)=e^{iut}$ fixed take
\[
 H(Y)=\exp(iu(Y+\sigma i a_0)),\qquad a_0=2/k .
\]
This has bounded modulus in the strip and on the limiting maximizing bank equals $h(\Re Y)$. Thus after multiplication by $P_{\sigma,n}$ replacing $h(\Re(a/n))$ by $H(a/n)$ costs $o(\alpha_n)$ in $L^1(E_n)$ by the bank law and the suppression on the other bank. Now
\[
  z F_n(w)e^{\sigma ikF_n(w)-2n} H(F_n(w)/n)
\]
is holomorphic, bounded uniformly in $n$ on the disk and vanishes to order at least $q+1$. Approximate the arc indicator by its Fejér mean of degree $\lfloor q/2\rfloor$. The $L^1$ error is $O(\log q/q)$ by integrating the arc translation error $O(|t|)$ against the Fejér kernel, bounded by $C\min(q,1/(qt^2))$ for $|t|\le\pi$. The angular integral against this trigonometric polynomial times $z^{-m}B(z)$ is zero for $0\le m<q/2$ and any bounded analytic $B$, by the order of vanishing. Since $\log q/q=o(\alpha_n)$ and $n\log n/D_n=o(q)$, this proves the asserted uniform estimate for these $h$. General fixed bounded continuous $h$ follow by the same tightness and Fourier uniqueness argument as in NHF29-frequency. The basic two-sided test of N211 also follows by replacing the displayed analytic function by $\psi(F_n(w)/n)$ for a pole strictly outside the strip and a zero at zero. The Fejér error is then $O(\log q/q)=o(1/n)$ uniformly in that frequency range.

The declaration on an arc is essential: the formula for $F_n(z^q)$ remains analytically meaningful outside the arc, but those values are not declared to be true labels. One cannot use this artificial restriction on an actual joint analytic curve. Also the maps and anchors here vary with the level, and no common true outgoing and conjugate field, or two enclosing real walls, have been supplied. This is why the example can address only an inference from one-level angular tests, without settling the physical question.

## The abstract radial sign can be retained too

On the declared high arc use the determination of $z^{1/2}$ near 1 and put
\[
             W=z^{q/2} z^{-1/2}
                       \sqrt{F_n(w)/(n w)} .
\]
Then $W^2=(a/n)/z$, just as for the marked terminal variable of NIB29-inverse when $z\Phi(z)/\ell=1$. The corresponding radial mark is $\sqrt{n\ell}\,W$. The quantity
$\sqrt n W\exp(\sigma ik a/2-n)$
differs from $f_{\sigma,n}(z)$ by $o(1)$ uniformly on the high arc; if a minus sign is desired for the chosen convention, reverse the radial mark everywhere. Adjacent complete turns of $w$ at the same $w$-argument have opposite values of $z^{q/2}$. Pair these turns. The added factor $z^{-1/2}$ tends uniformly to 1, and at most a bounded number of incomplete or unpaired turns have vanishing relative measure. By tightness of $a/n$, this gives the equal conditional split of the two limiting signs at given $w$ or at given limiting $Y$, in the weak-measure sense of that note. It supplies no physical relation among the marks off the declared arc.
