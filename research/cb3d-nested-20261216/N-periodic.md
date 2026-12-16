# N106. Vertical periodization with the physical pressure terms retained

Let the physical axial pair be strictly nested and matched. The proof also works for a matched pair with an arbitrary entire incident wave of the form $p+Hh$, axial and with smooth density $h$. Put $H_0=-\Delta-k^2$, $\mu_D=q_D\,dS_D$, and
\[
 W=U_A^0-U_B^0={\bf1}_{\Omega}U_A,\qquad H_0W=\mu_B-\mu_A.
\]
Zero superscripts indicate material zero extension and normals point out of material. $W$ is continuous, compactly supported and in $H^1$. For $t\in\mathbb R$ introduce
\[
 C(t)=\int_{\Gamma_B}\bar q_B(y)W(y+td)\,dS_y
             -\int_{\Gamma_A}\bar q_A(y)W(y+td)\,dS_y .
\]
Thus $C$ has compact support, $C(0)=0$ and $C(-t)=\overline{C(t)}$ by distributional integration by parts in the $H^1$ pairing.

For every $0<T\le\pi/k$ and $k\le\beta\le 2\pi/T-k$,
\[
 {\cal E}_T(\beta)=2\Re\sum_{n\ge1}e^{-i\beta nT}C(nT)>0 .                \tag{1}
\]
There are only finitely many terms. In particular at $T=\pi/k$ the factors are $(-1)^n$. For $T<\pi/k$ the real trigonometric polynomial has zero mean on a period and has a strictly negative value somewhere on the complementary open arc. In fact all its negative values come from the single propagating mode available there.

## Proof

Periodize $W_T(y)=\sum_{n\in\mathbb Z} e^{-i\beta nT}W(y+nTd)$. It is quasiperiodic, with smoothness understood in $H^1$ on cells. Unfolding in the form $\int(\nabla\bar W_T\cdot\nabla W_T-k^2|W_T|^2)$ over a cell proves equality to the polynomial in (1), using the two conormals in $H_0W$ and $C(0)=0$. There is no assumption of disjoint translated shells. With $\eta_j=\beta+2\pi j/T$ and $V(\rho,\eta)=\int e^{-i\eta z}W(\rho,z)\,dz$, Fourier series give exactly
\[
 {\cal E}_T(\beta)=\frac{2\pi}{T}
 \sum_{j\in\mathbb Z}\int_0^\infty \rho
   \bigl(|\partial_\rho V(\rho,\eta_j)|^2+(\eta_j^2-k^2)|V(\rho,\eta_j)|^2\bigr)d\rho .
\]
These are three-dimensional norms and use no free data at $\rho=0$. A critical mode with $|\eta_j|=k$ contributes strictly unless zero because the transverse support is compact. There is no negative term on the indicated closed arc.

To check strictness, $W_T$ cannot vanish identically. Indeed $\Gamma_B$ is analytic away from the axis. Here is a local justification suited to the actual geometry. In a two-dimensional meridian chart at positive radius, take a nonzero real part after fixed phase rotation of $U_A$, analytic on a full neighborhood of this wall by clearance. Its first nonzero homogeneous Taylor term is harmonic for the two-dimensional Laplacian by the weighted equation. It has simple angular zeros. The local real zero curves are therefore analytic graphs over their distinct tangent lines, by using the slope as variable and dividing by the corresponding power of the tangential coordinate before applying the analytic implicit function theorem. The smooth wall follows one such graph through the point. The real part is chosen nontrivial, which is possible at every point by unique continuation. The positive-radius meridian of the wall is connected and relatively closed in the open half-plane, by the smooth rotational quotient (an open interval or a circle). It cannot share an arc with any nonzero vertical translate of itself. Otherwise analytic continuation along the two embedded curves makes them equal there and then throughout the half-plane, impossible by boundedness.

In $\rho>\max_{\bar A}\rho$ the translated inner walls are absent. The original B wall has an open arc there. Only finitely many B translates intersect a fixed neighborhood of the arc. Remove their discrete intersections and take a smaller arc where $q_B$ is nonzero, possible by boundary Cauchy uniqueness. In a neighborhood of a point of that arc $H_0W_T$ is just the nonzero B charge. This proves strictness. For the complementary open arc choose $\beta$ modulo the period in $(-k,k)$. Exactly one $\eta_j$ is then subcritical, proving the claim about the negative part.

## Check of the incidence and of the intersection terms

For each summand one must integrate $p-S_A^+q_A$ only on the portion where $y+nTd\in\Omega$ in the pure experiment. In a mixed experiment the same formula has $p+Hh$ on that portion. Extending the integrals to the whole walls without an exterior subtraction would discard the effect. Indeed for any entire homogeneous Helmholtz solution $I$,
\[
 \int(\bar\mu_B-\bar\mu_A)(dy)\ I(y+td)=0.
\]
More precisely, if $D$ is A or B then
\[
 \int(\bar\mu_B-\bar\mu_A)(dy)\ U_D^0(y+td)
       =-\int_{\Gamma_D}q_D(y)\overline{W(y-td)}\,dS_y,
\]
by transferring $H_0$ from $W$ to the other field, with a cutoff on the compact test region. No infinity term occurs in this operation. The full translated incidence disappears even if the cutoff is needed for a growing entire solution. Identity (1) therefore supplies a constraint on actual overlap terms, not a separation of pure incidence. In particular the smooth nonzero belt in R998 is consistent with strict positivity. Assuming those terms vanish for a thick shell is not permissible.