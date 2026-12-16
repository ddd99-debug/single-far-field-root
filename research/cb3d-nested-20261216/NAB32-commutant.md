# NAB32-6. All continuous operators commuting with the three translations

One route to a freely varying second slot in NAB32-5 would be to apply operators commuting with all three $T_j$ of N227. The following rigidity uses the actual outgoing space and the compact material, including for a torus.

Equip $X^\infty$ with the smooth topology on the closed shell, and $X$ with its ordinary volume norm. Suppose $L:X^\infty\to X$ is continuous and for each $j$ the outgoing amplitudes satisfy
\[
         (L T_j f)_\infty(\theta)=k\theta_j (L f)_\infty(\theta)
                         \quad(f\in X^\infty).                      \tag{1}
\]
For instance this follows from commutation with $T_j$ on the smooth domain, or with $T_j Lf$ interpreted in its graph closure. Then $L$ equals a constant-coefficient polynomial in $T_1,T_2,T_3$ on $X^\infty$. If it is bounded for the volume norm it is a scalar multiple of the identity. Conversely such polynomials satisfy (1).

## Entire multiplier and a support estimate

Write $\mathcal Q=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=1\}$, with bilinear dot product. For $y\in A$ let $r_y$ be the monopole of NAB32-4, $a_f=f_\infty$. The amplitude of each $f\in X$ is holomorphic on $\mathcal Q$ with estimate
\[
   |a_f(\zeta)|\le C(1+|\zeta|)^N
               \exp(k h_A(\Im\zeta))\|f\|_X,\quad
                    h_A(v)=\max_{\bar A}v\cdot x.                    \tag{2}
\]
Indeed the exterior boundary formula on $\Gamma_A$ uses the kernel $e^{-ik\zeta\cdot x}$ and its normal derivative. By (1) of NAB32-1 the Dirichlet trace is in $H^{-1/2}$ with norm bounded by $\|f\|_X$. Move the outgoing normal derivative onto the test kernel by bilinear symmetry and use the fixed smooth-boundary Dirichlet-to-Neumann estimate from $H^{3/2}$ to $H^{1/2}$. The kernel derivatives up to any fixed order have the indicated polynomial cost. The same boundary expression defines an entire extension to $\mathbb C^3$; only its restriction to the quadric is used as an amplitude. Formula (1) continues there by uniqueness on the totally real sphere and connectedness.

The pole derivative is $\partial_{y_j}r_y=-iT_j r_y$. By continuity, $e^{ik\zeta\cdot y}a_{Lr_y}(\zeta)$ is independent of $y$ in the connected material. Thus
\[
                      a_{Lr_y}(\zeta)=m(\zeta)a_{r_y}(\zeta).
\]
Here $m$ is holomorphic on the quadric and has an entire extension by fixing any one interior $y$, since $a_{r_y}=e^{-ik\zeta\cdot y}/(4\pi)$. The same identity holds for every smooth outgoing $f$. Indeed smooth density of the interior monopoles, established below, permits passage to the limit for each fixed $\zeta$.

Here is the needed density proof. Every smooth outgoing field is the exterior potential of a smooth single and double layer on $\Gamma_A$ by Green's formula. These layers can be approximated in $C^m$ on the closed shell by interior smooth sources for any prescribed finite $m$, using the following volume construction in place of shifting a singular kernel at a wall. Extend the field through $\Gamma_A$ with arbitrarily high finite smoothness, using its exterior normal derivatives in a smooth collar and a cutoff farther inside. For fixed $m$ take smoothness at least $m+4$. The load $g=(-\Delta-k^2)f^{\rm ext}$ is supported in $\bar A$ and has all derivatives through order $m$ vanishing on the wall. The outgoing convolution with $g$ is the extension by whole-space uniqueness. Convolve the load locally with smooth approximate identities after cutting off in a shrinking inner collar. The cut-off loads converge in $C^m$ by Taylor vanishing of the needed derivatives, and the mollifier radii can keep their supports inside $A$. The corresponding potentials converge in $C^m$ on the shell by moving derivatives onto the loads and using local integrability of the fixed kernel. Finally each such integral is approximated in $C^m$ by finite sums of poles by ordinary quadrature with positive separation. Diagonalization gives the smooth density and thus the multiplier identity.

Continuity of $L$ uses at most some fixed finite order of derivatives on the shell. Hence
$\|Lr_y\|_X\le C(1+\operatorname{dist}(y,\Gamma_A)^{-1})^{N'}$
for poles near the wall. Given $\zeta$ choose a supporting point $x$ maximizing $\Im\zeta\cdot x$ and move a distance $\epsilon/(1+|\zeta|)$ along its inner normal to obtain $y\in A$. For a fixed sufficiently small $\epsilon$ the smooth compact tubular neighborhood guarantees exactly that distance to the wall. The same choice works for $\Im\zeta=0$ with any wall point. The exponential factor of (2) divided by $|a_{r_y}(\zeta)|$ is now bounded uniformly. Thus $m$ has at most polynomial growth on the entire quadric.

## Reduction to a polynomial

Let $z=(\zeta_1,\zeta_2)$ and $w^2=1-z_1^2-z_2^2$. The even and odd expressions
\[
 F(z)=(m(z,w)+m(z,-w))/2,\qquad
 G(z)=(m(z,w)-m(z,-w))/(2w)
\]
are entire in $z$, by the ambient entire extension and the removable odd quotient. The first has polynomial growth, and the second has it wherever $|w|\ge1/2$. For fixed $z$ use a circle in the first coordinate centered at $z_1$ of radius between 1 and 5, chosen so that its distance from either root of $1-\zeta_1^2-z_2^2$ is at least $1/2$. The two excluded radius intervals have total length at most two. The circle has $|w|\ge1/2$, so the maximum principle supplies the same polynomial bound at the center. Cauchy estimates imply $F,G$ are polynomials. Therefore $m(\zeta)=F(z)+wG(z)$ on the quadric. Use the corresponding polynomial in $T/k$ and amplitude injectivity to conclude.

Finally if $L$ is bounded on $X$, every nonzero continuous angular evaluation functional satisfies the multiplier identity on $X$ by density. It gives $|m(\zeta)|\le\|L\|$ everywhere on the quadric. Each point lies on the two complex lines in the independent null tangent directions (the bilinear form on the tangent plane is nondegenerate). Restriction to either line is constant by Liouville, so all derivatives on the quadric vanish and $m$ is constant.

The theorem supplies no additional independently matched illumination. In particular the unbounded choices are precisely the polynomial derivative labels already available; their boundary values do not in general inherit a Dirichlet condition.