# NTI25-1. Exact positive kernel on a single pair of tilted faces with every true wall term

All coordinates and integrals in this note are three dimensional. For a genuine obstacle $D$ let $U_D^0$ be the material-zero extension of its total field, $p=\exp(ikd\cdot x)$, and $q_D$ its actual material-outward pressure. Keep the full $k>0$ and every smooth wall. The countertest allows an additional smooth angular Herglotz term but the residual is still $s_D=U_D^0-p$ in both experiments. Thus
\[
  (\Delta+k^2)s_D=q_D\,dS_D,\qquad
  s_D(r\omega)=r^{-1}\{e^{ikr}a_+(\omega)+e^{-ikr}a_-(\omega)\}+O(r^{-2}).
\]
The expansion has differentiated symbol bounds by the layer and smooth angular representation as in N78. In the pure experiment $a_+=F_D/(4\pi)$ and $a_-=0$. In the mixed countertest $a_-(\omega)=-2\pi h(-\omega)/(ik)$ with unnormalized angular density $h$. No independent choice of either amplitude is made.

Let $e$ be any unit vector, $0<\ell\le L=\pi/k$ and $\Pi_t=\{x:e\cdot x=t\}$. Use true spatial translates $s_a(x)=s_D(x+a)$, or translates of either obstacle label when the labels are specified. These are test fields, not new scatterings of the fixed geometry. Define the **unstacked** face kernel
\[
 B_t(a,b)=\frac1{2i}\int_{\Pi_t}
    \{\overline{s_a(x)}\,s_b(x+\ell e)
                   -\overline{s_a(x+\ell e)}\,s_b(x)\}\,dS_x .       \tag{1}
\]
It is absolutely convergent in the indicated combination. On the distant parts of each face, $s_a=O(|x|^{-1})$ and $\partial_e s_a=O(|x|^{-2})$ uniformly on the bounded axial ranges used, so the integrand costs $O(|x|^{-3})$. There is no deletion of the grazing transverse spectrum.

Write $R_{a,r}=q_{D_a}(x+a+r e)dS_{\Gamma_{D_a}-a-r e}(x)$ for the translated pressure measure, where $D_a$ denotes the label. For $0<r<\ell$ put
$f(x)=s_a(x+r e)$ and $g(x)=s_b(x+(\ell-r)e)$. With the indicated labels, put
\[
 C_t(a,b)=\frac1{2i}\int_0^\ell
     \left\{\int_{x\cdot e>t}\bar f\,dR_{b,\ell-r}
                    -\int_{x\cdot e>t} g\,d\overline{R_{a,r}}\right\}dr.
                                                                         \tag{2}
\]
If both labels have the same spherical amplitudes, in particular for a single obstacle or an actual match, one has
\[
 \boxed{\displaystyle
 B_t(a,b)+C_t(a,b)=
 \int_{S^2} e^{ik\omega\cdot(b-a)}
 \frac{\sin(k\ell\,\omega\cdot e)}{\omega\cdot e}
 \left\{
    {\bf1}_{\omega\cdot e>0}|a_+(\omega)|^2
   -{\bf1}_{\omega\cdot e<0}|a_-(-\omega)|^2
 \right\}d\omega .}                                                  \tag{3}
\]
Use the continuous weight at zero. The formula holds for any cut height, including heights which enter the shell. Different labels without matching far fields have the corresponding crossed amplitude products.

## Proof of (3)

By absolute continuity along the segments and the estimates after (1), the left face integral (1) equals the integral over $r\in(0,\ell)$ of
\[
             \frac1{2i}\int_{\Pi_t}
                     (\bar f\,\partial_e g-g\,\partial_e\bar f).
\]
Indeed the negative derivative of $\overline{s_a(x+r e)}s_b(x+(\ell-r)e)$ is the numerator before division by $2i$. The divergence of $\bar f\nabla g-g\nabla\bar f$ is precisely the two translated measures with the signs in (2). This follows piecewise, or by the weak product rule with continuous piecewise smooth fields. Use the region $\{x\cdot e>t\}$ truncated by a large sphere. The plane has outward normal $-e$. For almost every $r$ the translated physical surfaces meet the plane transversely by Sard; a coincident pair of translated surfaces causes no issue since the measures multiply continuous fields. Equivalently one can use smooth cutoffs and the weak divergence identity, taking traces for these parameters.

On the distant sphere, after multiplying by the area factor, the two opposite radial cross terms cancel at leading order by their logarithmic radial derivatives. The outgoing term is
$k e^{ik\omega\cdot(b-a+(\ell-2r)e)}\overline{a_{+,D_a}(\omega)} a_{+,D_b}(\omega)$,
and the incoming term has the opposite sign and exponential, with both amplitudes replaced by the incoming ones. The error is $O(1/R)$ on a sphere of radius $R$ uniformly on the translation ranges in question. Taking the upper hemisphere limit and then integrating $r$ uses
\[
             k\int_0^\ell e^{ik\mu(\ell-2r)}\,dr=\sin(k\mu\ell)/\mu.
\]
Change $\omega$ to $-\omega$ in the incoming integral. This proves (3) and the signs of the cap terms.

## Full purity with the atom removed by the tests alone

In the prescribed pure problem (3) is a positive semidefinite kernel for every aperture and cut. On the same label, it is strictly positive on every nonzero finite vector of coefficients on distinct real translation points. In fact the transform
$P(\omega)=\sum_j c_j e^{ik\omega\cdot a_j}$
of a nonzero finite point set cannot vanish on an open spherical patch. Analytic continuation would give vanishing on the sphere, hence the outgoing finite point-source sum at the reflected points has zero far field. Rellich and continuation in their connected complement make that sum zero, contradicting its singular terms. The true pure outgoing amplitude is analytic and nonzero on a dense set, so strictness follows from the positive interior weight. In a paired kernel, rows with identical translation and matching labels agree after the full correction (2).

One may work instead with **only physical totals** and finite vectors satisfying
\[
                        \sum_j c_j e^{ikd\cdot a_j}=0 .             \tag{4}
\]
For these vectors the incident plane disappears identically in the physical linear combination, so both (1) and (2) on the vector are exactly the ones obtained with $U^0$ in place of $s_D$. The sign test retains its full force. For any fixed open ball of translations, however small, positive semidefiniteness even on (4) implies $a_-(-\omega)=0$ for $\omega\cdot e<0$. To prove this, the functions $P$ satisfying (4) are dense in $L^2(S^2,d\omega)$. Otherwise the transform of some nonzero $L^2$ density would agree on the ball with a fixed multiple of the transform of the atom at $d$. This follows by subtracting one chosen exponential times the ratio of its value at $d$. Real analytic continuation and uniqueness of the Fourier transform of compact measures force that density to be an atom, an impossibility. The multiplier on the right in (3) is bounded. Approximation of a nonzero function supported on any negative patch of that multiplier now contradicts semidefiniteness. The two directions $e$ and $-e$ suffice for exact exclusion of every nonzero smooth incoming amplitude. In particular the extra belt of R998 fails one of the two positive tests even if it misses the axial directions themselves. Strict positivity here concerns prescribed $k$; no averaging over frequencies was used.

For $t>\sup_{\bar D} x\cdot e+\sup_j|a_j|$ the cap correction (2) is zero. At a hypothetical nested match take instead
$\sup_{\bar A} x\cdot e<t<\sup_{\bar B} x\cdot e$
and a translation ball of sufficiently small radius. The full $A$ kernel on these very faces is then positive with no cap correction while the $B$ kernel has its genuine pressure term. The difference of the uncorrected kernels equals precisely the $B$ correction. Dropping it would presume a false two-sided free propagation for the outer obstacle.

## Why the kernel comparison alone has no strict inter-wall defect

For matched labels write $W=U_A^0-U_B^0$. It is compactly supported, with
$(\Delta+k^2)W=q_A\,dS_A-q_B\,dS_B$. Subtract (3) in one slot with labels $A,B$ at the same translation. Equivalently repeat the proof with the translate of $W$ in that slot. Its sphere integral is exactly zero even on a finite sphere beyond the compact support. Consequently the **entire** uncorrected difference of the face forms is canceled by (2). This cancellation needs only the compact difference and its two actual pressure terms. It even holds with any other locally regular Helmholtz field plus wall sources in the second slot, with all its source terms retained. It is independent of which spherical signs are present. Thus the pure positive kernel does not by itself violate the existence of a second label. No inference of nonexistence from the local positivity has been made.
