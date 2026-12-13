# Signed wall pressure and frequency sensitivity forced by a transverse gap

## Statement

Use one unit incident plane \(p=e^{ikd\cdot x}\), its complete complex FF4 \(F\), and original three-dimensional smooth sound-soft CB bodies, with arbitrary topology and any hidden common-fluid components. Write \(q_C=\partial_{\nu_C}U_C\) with solid-to-fluid normal. For any one true realizer \(C\) and any origin \(o\), put
\[
 M_C(o)=\int_{\partial C}(x-o)\cdot\nu_C\,|q_C|^2\,dS,\qquad
 F^o_C(\theta;k)=e^{ik(\theta-d)\cdot o}F_C(\theta;d,k),\qquad
 \mathcal L_{F,d}(H)=H(d)-\frac{ik}{8\pi^2}\int_{S^2}H\overline F .
\]
At fixed \(C,d\) one has the exact identity
\[
 \mathcal L_{F^o_C,d}\big(\partial_k F^o_C+F^o_C/k\big)=-M_C(o)/k . \tag{1}
\]
For any sphere \(S_T=\partial B_T(0)\) surrounding \(C\), there is also an identity at just the measured frequency:
\[
 2k^2\int_{B_T\setminus\bar C}|U_C|^2+M_C(o)
 =-\int_{S_T}\{\partial_r(D_o U_C)\overline{U_C}-
       (D_o U_C)\,\partial_r\overline{U_C}\},\qquad
 D_o=(x-o)\cdot\nabla .                                             \tag{2}
\]
In particular the right side of (2) is real and fixed by the single column on any common enclosing sphere.

Let \(A\) be a fixed smooth reference, \(n\) a fixed unit vector, and take a compact housing in a ball \(B_R\) for competitors \(B\), with \(h_B(n)\le h_A(n)-\delta_*\) for a fixed \(\delta_*>0\). Allow every original competitor in that housing, all \(k\ge1\), and all \(d\perp n\). At every exact match, for \(k\) sufficiently high, one has
\[
 M_B(o)\le-c e^{ck}\quad (|o|\le R),\qquad
 \|\partial_k F_B(\cdot;d,k)\|_\infty\ge c e^{ck},                 \tag{3}
\]
for constants depending on the reference and housing, uniform over these \(B,d,k,o\). The derivative is that of the individual fixed competitor at the matching experiment. Consequently all such matches require an exponentially large squared physical conormal moment on the portion of the wall satisfying \((x-o)\cdot\nu_B<0\), for every indicated origin. In particular no \(B\) star-shaped about *any* point of the housing ball can match at sufficiently high \(k\). This is uniform under arbitrary degeneration of the smooth competitor walls.

If the complete wall of \(A\) is real analytic, let \(n\perp d\) vary arbitrarily and put \(\delta=\min(1,h_A(n)-h_B(n))>0\). In a fixed common housing \(B_R\), all exact matches with \(B\) merely weakly star-shaped about some \(o\) with \(|o|\le R\) satisfy
\[
               \delta\le C\big(\log(2+k)/k\big)^{1/3}.               \tag{4}
\]
Here weak star-shapedness only requires \((x-o)\cdot\nu_B\ge0\) everywhere. More generally the same conclusion holds if the *negative part of the signed integral*, \(\max(0,-M_B(o))\), grows at most polynomially with common constants for at least one such \(o\). No a priori pressure or resolvent bound for the varying geometries is required in the star-shaped case. These implications use just equality at the stated experiment; the frequency slope is a prediction, not a supplemental measurement.

## Proof

Green's identity on the exact smooth own fluid inside \(S_T\), with \(U=U_C\), uses \((\Delta+k^2)D_oU=-2k^2 U\). On the inner boundary the outer normal of the integration region is \(-\nu_C\), \(U=0\), and \(D_oU=(x-o)\cdot\nu_C q_C\). Its flux \(\partial_N(D_o U)\bar U-D_o U\partial_N\bar U\) is therefore \(+(x-o)\cdot\nu_C |q_C|^2\). This proves (2), including its sign.

For (1) use centered coordinates \(z=x-o\) and the physical field \(U^o(z)=e^{-ik d\cdot o}U_C(o+z)\), with the original plane of coefficient one and FF4 \(F^o_C\). The exterior Dirichlet field is differentiable in \(k>0\) by the combined-layer formulation and analytic inversion near such a real \(k\). Then \(W=\partial_k U^o-z\cdot\nabla_z U^o/k\) is homogeneous Helmholtz, with the incident terms canceling. It is outgoing with FF4 \(H=\partial_k F^o_C+F^o_C/k\). For instance differentiate the layer representation outside a fixed enclosing sphere and use \(\partial_k \Phi_k(z-y)-(z\cdot\nabla_z/k)\Phi_k(z-y)=\Phi_k(z-y)/k-(y\cdot\nabla_z/k)\Phi_k(z-y)\); derivatives of layer amplitudes are finite on the fixed sphere. Equivalently, differentiate the smooth outgoing asymptotic expansion: the phases cancel under this combined derivative, including the order-one contribution from the next coefficient. On the material \(W=-(z\cdot\nu_C)q^o_C/k\).

Apply the homogeneous second Green identity with \(W,\bar U^o\). The inner flux is \(-M_C(o)/k\). On a surrounding sphere the incident part of the outer flux is \(-H(d)\): for an outgoing field \(W\) cut off to zero near the origin, the Fourier transform at \(kd\) of its compact source \(-(\Delta+k^2)W_{\rm cut}\) is \(H(d)\); integration against the conjugate plane gives the indicated minus sign. The scattered part of the outer flux at infinity is \(2ik(4\pi)^{-2}\int H\overline{F^o_C}\) by the Sommerfeld expansions. The sum is zero and proves (1). No equality between different frequencies was used.

Take now a fixed \(S_T\), sufficiently far outside the housing and \(B_{R+2}\), on which the energy and the first two spatial derivatives of the *reference* field are bounded by polynomials in \(k\), uniformly in \(d\). We recall the actual exterior estimate. For a fixed smooth Euclidean exterior, fixed cutoffs supported sufficiently far out on its Euclidean end on both sides of the real-frequency Dirichlet resolvent give \(O(1/k)\) in \(L^2\) at high \(k\), independently of trapping of the fixed compact core. This is the far-end part of Cardoso and Vodev, Theorem 1.1, [Uniform estimates of the resolvent of the Laplace–Beltrami operator on infinite volume Riemannian manifolds II](https://doi.org/10.1007/s00023-002-8631-8). For a cutoff \(\chi=1\) on the reference and with transition far in this end, \(s_A+\chi p\) has homogeneous Dirichlet boundary and outgoing compact forcing \([-\Delta,\chi]p\) of size \(O(1+k)\). Hence \(U_A\) is bounded in \(L^2\) on an open annulus still farther out. Local interior elliptic estimates and the trace theorem give polynomial bounds to any fixed order at a fixed intermediate sphere. A second cutoff supported across this good annulus represents \(s_A\) in the far exterior by a compact free Helmholtz source with polynomial \(L^1\) norm, so \(\|F_A\|_\infty\) is polynomial there as well. This only uses the local estimates of one fixed smooth body.

At each matched \(k,d\), the true \(U_B\) equals \(U_A\) near this sphere by Rellich and continuation in the unbounded common exterior. Thus the right side of (2) is polynomially bounded uniformly in \(B\) and \(|o|\le R\), even if all competitor regularity constants degenerate. For a fixed transverse gap, the cap pressure theorem in the appendix gives
\(\|U_B\|_{L^2(B_{R+2}\cap G_B)}\ge c_0 e^{c_0 k}\) if any match exists. For smooth \(A\) its proof uses the *first actual match* to obtain one fixed analytic exposed subpatch that is in every competitor's free halfspace. It does not assume that a smooth \(A\) is globally analytic. Substitute the lower bound into (2), absorb all fixed polynomials for large \(k\), and get the first inequality of (3). Since the positive part of the wall moment is nonnegative, its negative contribution in absolute value is at least \(-M_B(o)\). For (1) take \(o=0\). The coefficient bound
\[
 |\mathcal L_{F_B,d}(H)|\le
       (1+k\|F_B\|_{L^1}/(8\pi^2))\,\|H\|_\infty
\]
and \(F_B=F_A\) imply the second inequality after reducing \(c\). In particular \(B\) cannot have a nonnegative moment at any allowed centre.

For a varying positive gap and analytic \(A\), formula (2) gives a uniform polynomial upper bound for the true local \(L^2\) pressure under the moment condition. The analytic cap estimate bounds that same norm from below by \(c\delta^3e^{c k\delta^3}/((1+k)\sqrt{1+k\delta^3})\). If \(\delta<k^{-1}\) there is nothing to estimate; otherwise its prefactor is bounded below by a reciprocal polynomial in \(1+k\). Taking logarithms gives (4).

## Appendix. Exact previously checked cap lemma and proof

The following prior packet is reproduced to make the analytical dependency available in full. Its independent native return was 20261130T050437Z_973e08e461c3. The preceding proof uses its pressure estimates, independently of its pole corollary.

# Exponential pressure and resonances forced by a transverse support gap

## Statement

Use one coefficient-one incident plane \(p=e^{ikd\cdot x}\), \(k\ge1,\ d\in S^2\), and the full complex sound-soft far field. The reference \(A\) and every competitor \(B\) are original three-dimensional CB bodies, with arbitrary topology. Fix a ball \(B_R\) containing both closures in its interior. Let \(n\perp d\) be a unit vector, \(h_D(n)=\max_{\bar D}x\cdot n\), and suppose \(h_A(n)>h_B(n)\). Set \(\delta=\min\{1,h_A(n)-h_B(n)\}\).

1. Suppose the complete wall of fixed \(A\) is real analytic. There are constants \(c,C>0\), depending only on \(A,R\), such that any equal-data \(B\) satisfies, with \(m=k\delta^3\),
\[
 \begin{split}
 \|\partial_{\nu_B}U_B\|_{L^1(\partial B)}
       &\ge c\delta(1+m)^{-1/2} e^{cm},\\
 \|U_B\|_{L^2(V)}
       &\ge c\,\frac{\delta^3e^{cm}}{(1+k)\sqrt{1+m}} .
 \end{split}                                                     \tag{1}
\]
Here \(V\subset B_{R+2}\) is an open subset of the true fluid of \(B\), at distance at least \(c\delta\) from its material. It can be chosen in the union of a radius-one outer annulus separated from \(B_R\) and the strip \(h_A(n)-3\delta/4\le x\cdot n\le h_A(n)-\delta/2\), enlarged slightly in the fluid to make it open. The constants are uniform over \(B,n,d,k\). Thus a polynomial bound on the measured-parameter pressure in \(B_{R+2}\) or on its conormal gives the endpoint estimate \(\delta\le C'(\log(2+k)/k)^{1/3}\). The polynomial bound and its constants must of course be common if \(B\) varies.
2. Even when \(A\) is only smooth, fix \(n\), a housing compactly included in \(B_R\) with all its points at height at most \(h_A(n)-\delta_*\) for some \(\delta_*>0\), and allow all \(d\perp n\). If any exact match in this housing exists at any one of those experiments, then all such matches at \(k\ge1\) have \(\|U_B\|_{L^2(B_{R+2}\cap G_B)}\ge c e^{c k}\) for fixed positive constants. For **any fixed** \(B\) in that housing, every sufficiently high exact matching frequency, even with varying \(d\perp n\), lies within \(e^{-c_B k}\) of an outgoing scattering resonance of \(B\) in the complex wavenumber plane. In particular two fixed smooth bodies with \(\bar B\subset A\) have this resonance obstruction for a fixed incident direction, independently of trapping or topology. A fixed inner body with a polynomial resonance-free strip at high frequency therefore distinguishes the two at every sufficiently high frequency. The assertion about a pole concerns fixed \(B\) and does not require a resonance estimate uniform across rough competing families.
3. In the fixed positive-gap case choose a sufficiently large smooth radial cutoff \(\psi\) which is one on \(B_{R+2}\). The normalized truncation \(\psi U_B/\|\psi U_B\|_2\) has exponentially small Dirichlet Helmholtz residual, uniformly over the entire matching housing family, even when its geometries vary arbitrarily. Consequently \(k^2\) is exponentially close to the spectrum of the Dirichlet Laplacian in \(H\setminus\bar B\) for any bounded smooth artificial enclosure \(H\) containing \(\operatorname{supp}\psi\) in its interior as well as \(\bar B\). In (1), with varying gaps the same residual is bounded by a fixed polynomial in \(1+k,1/\delta\) times \(e^{-c k\delta^3}\).

The first estimate of this type for a smooth cap and polynomial conormal control uses repeated smooth integration by parts. The analytic estimate also controls pressure in an empty region and has a fixed-pair pole consequence. [Smooth support estimate](resume-original-projected-support-gap-18.md)

## Proof

Choose a supporting point \(x_0\) of \(A\) with outward normal \(n\). In coordinates \(d,t,n\) with \(t\perp n,d\), a graph of the complete wall is
\[
 X(s,u)=x_0+s d+u t+h(s,u)n,\qquad h(0)=Dh(0)=0,\quad h\le0 .
\]
On a real cylinder the outer side is the upper side. Every point of a sufficiently small patch of height \(>h_A(n)-\delta/4\) can be reached from above in the unbounded common fluid: go vertically above the supporting plane, outside \(A\) in the graph cylinder and always above \(B\), then continue to infinity. Rellich's theorem, continuation in precisely that component and the exterior Dirichlet trace of \(A\) yield \(U_B=0\) on the patch. This does not continue equality into a bounded common-fluid pocket. Compact embedded analyticity of the fixed wall gives common graph cylinder and complex extension radii about supporting points, with uniform bounds on the holomorphic graphs and their derivatives on smaller complex neighborhoods, in all orthonormal tangent frames. This follows from the analytic implicit function theorem on a finite cover and compactness of the tangent frame bundle, shrinking the cover to avoid other pieces of the embedded wall.

Take \(\rho=c_0\delta\) with a sufficiently small constant \(c_0\), and test this wall trace at \(X(\rho v_1,\rho v_2)\), \(-1\le v_i\le1\), against \(e^{-ik d\cdot X}\) and the positive weight
\[
 w_m(v)=e^{-m v_1^2}/Z_m,\qquad
 Z_m=\int_{[-1,1]^2}e^{-m v_1^2}\,dv\ \ge c(1+m)^{-1/2}.
\]
The incident contribution is one. Let \(J(y)\) denote the integral with this same test against \(\Phi_k(X-y)=e^{ik|X-y|}/(4\pi|X-y|)\). The zero-extended total satisfies \((\Delta+k^2)U_B^0=q_B\delta_{\partial B}\), \(q_B=\partial_{\nu_B}U_B\) for the material-outward normal. Its physical layer formula gives
\[
              1=\int_{\partial B} q_B(y)J(y)\,dS_y .                  \tag{2}
\]

We estimate \(J\) for all real \(|y|\le R+2,\ y\cdot n\le h_A(n)-\delta/2\). Write \(r=|x_0-y|,\ \ell_0=(x_0-y)/r,\ a=|\ell_0-d|\). Then \(\delta/2\le r\le 2R+2\), and \(a\ge\ell_0\cdot n\ge\delta/(2r)\). On the complex box \(|s|,|u|\le 3\rho\) use the square root continuing \(r\) of \((X-y)\cdot(X-y)\). It is comparable to \(r\) in modulus and \(\ell=(X-y)/\sqrt{(X-y)^2}\) satisfies \(\|\ell-\ell_0\|\le C\rho/r\le Cc_0 a\). Here the dot and square are bilinear and the norm in inequalities is Hermitian. Also \(|h_s|\le C\rho\le C_R c_0 a\). For \(\phi=\sqrt{(X-y)^2}-d\cdot X\),
\[
  \partial_s\phi=-\tfrac12(\ell-d)\cdot(\ell-d)+(\ell\cdot n)h_s .
\]
Since \(\ell_0-d\) is real and \(|\ell\cdot n|\le(1+Cc_0)a\), these bounds give \(\Re\partial_s\phi\le-a^2/4\) throughout the complex box. In particular \(k\rho a^2\ge c_1m\) for a fixed \(c_1>0\).

For fixed real \(v_2\), shift the \(v_1\) integral from \([-1,1]\) to \([-1,1]-i\tau\) with its two vertical sides. Choose a fixed \(0<\tau<1/2\) so small that \(m\tau^2\le k\rho a^2\tau/8\). On the shifted segment \(\Im\phi\ge\rho a^2\tau/4\); the Gaussian factor costs at most \(e^{m\tau^2}\). At vertical sides the exponential of the phase is bounded by one and the Gaussian by \(e^{-m(1-\tau^2)}\). Cauchy's integral theorem now bounds the normalized integral. Differentiating the original kernel once in \(y\) only changes its amplitude by a factor \(O(k+1/r)\) on these contours. We have thus proved
\[
 |J(y)|\le C r^{-1}\sqrt{1+m}\,e^{-c m},\qquad
 |\nabla J(y)|\le C r^{-1}(k+1/r)\sqrt{1+m}\,e^{-c m}.              \tag{3}
\]
The first inequality in (1) follows from (2).

For the second take the product cutoff \(\chi\) of a radial function, one on \(B_{R+1/2}\) and supported in \(B_{R+3/2}\), with a smooth height cutoff, one where \(h_A(n)-y\cdot n\ge3\delta/4\) and zero where this height is \(\le\delta/2\). It equals one near the material. Its transition support lies in the indicated outer annulus and strip, at least \(\min(1/2,\delta/4)\) from \(\bar B\). All points of \(\operatorname{supp}\chi\) lie below the patch. In particular \(J\) solves the free Helmholtz equation there. In the full-space distribution identity test against \(\chi J\) (no conjugation, or apply real and imaginary identities). By (2) this gives
\[
      1=\int U_B^0\{\Delta\chi\,J+2\nabla\chi\cdot\nabla J\}\,dy .
\]
Take \(V\) a sufficiently small open enlargement of the compact transition support, still at distance \(\ge c\delta\) from \(B\). The derivatives of \(\chi\) cost \(C\delta^{-1},C\delta^{-2}\), and its support has bounded volume. Cauchy–Schwarz and (3) give (1). Logs give the claimed endpoint rate: if \(\delta\le k^{-1/3}\) it is immediate; otherwise \(\log(1/\delta)\le\frac13\log k\) and all other prefactors cost \(O(\log(2+k))\) after taking logs.

For the fixed gap with only smooth \(A\), use a first exact match as in the statement. In the fixed exposed support chart at \(x_0\), the first matching field is real analytic in space and vanishes on the wall. At least one point arbitrarily close to \(x_0\) is a regular zero of one real quadrature: otherwise both quadratures would have zero Cauchy data on a whole open patch, and zero extension through that patch followed by elliptic unique continuation would contradict the prescribed incoming plane. The real analytic implicit function theorem gives an analytic wall chart about one such regular point \(x_*\). Fix it sufficiently near \(x_0\) that all its height differences from the inner housing retain a positive lower bound and its normals are close to \(n\). For all \(y\) in the same fixed cutoff support and \(d\perp n\), the tangential gradient at \(x_0\) is bounded away from zero: its component along \(d\) is \(-|\ell_0-d|^2/2\). This bound persists near \(x_0\) at \(x_*\), uniformly by compactness. More explicitly take the normalized tangent projection of \(d\) at \(x_*\) as the first chart direction; it is uniformly close to \(d\). Shrink the fixed analytic chart so its complex first phase derivative has real part bounded above by a fixed negative constant, in these rotated tangent coordinates for every \(d\perp n\) and \(y\) in the cutoff support. Compactness of the directions and the positive distance to \(y\) justify the fixed complex size. The same Gaussian shift with \(m=k\) and a sufficiently small fixed shift gives an exponential bound in (3), absorbing fixed and polynomial factors into the exponent. This one chart, supplied by the first match, works for every subsequent candidate. For the strictly nested assertion the hypothesis is \(\bar B\subset A\), with \(A\) open. Compactness gives \(\tau=\frac12\operatorname{dist}(\bar B,\mathbb R^3\setminus A)>0\). For every unit \(n\) the translate \(\bar B+\tau n\) lies in \(A\), so \(h_A(n)\ge h_B(n)+\tau\).

For truncation use a far exterior annulus of the fixed reference \(A\), enclosing the entire housing. The real-axis ring-to-ring estimate for arbitrary fixed smooth compact obstacles gives \(O(1/k)\) for the outgoing resolvent when both cutoffs are supported sufficiently far out. Apply it to the outgoing zero-wall function \(s_A+\chi_0p\), where \(\chi_0=1\) near \(A\) and vanishes far away, with its transition also in the large ring; its forcing is a commutator of norm \(O(k+1)\). Outside this cutoff, the scattered field is bounded in volume norm on a fixed open far annulus. The gradient costs \(O(1+k)\) on a smaller annulus by the interior energy estimate. The same bounds hold there for the entire total, uniformly in \(d\). Rellich transfers those bounds to \(U_B\) at an exact match. Choose \(\psi=1\) on \(B_{R+2}\) with all derivatives in this smaller annulus and compact support. The commutator \([-\Delta,\psi]U_B\) has norm \(O(1+k)\). Use (1) or the fixed-gap exponential lower bound to normalize \(\psi U_B\). It is in the operator domain of the exterior Dirichlet Laplacian and of the Dirichlet Laplacian with any indicated extra outer boundary, by its smooth traces, compact support, and vanishing on the true wall. The spectral distance estimate for the latter self-adjoint operator is its residual norm. [Bony and Petkov, real-axis annular estimate and references](https://arxiv.org/abs/1201.5573), [complete physical annulus argument](trapping-templates-and-single-column-transverse-extent.md)

Finally hold \(B\) fixed and take \(h=1/k\) along any unbounded sequence of matching parameters in the positive-gap setting. On its fixed exterior Dirichlet space, the compactly supported normalized quasimode of \(-h^2\Delta\) at energy \(1\) has error \(\le e^{-a/h}\) for some \(a>0\), after decreasing \(a\). This smooth fixed Dirichlet exterior is a self-adjoint Euclidean black box, equals the free Laplacian outside a compact ball, and the compact reference eigenvalue counting bound is polynomial by the bounded Dirichlet obstacle in an outer periodic box and min-max against the full torus. Stefanov's single-quasimode resonance theorem (Theorem 3 and the estimate following its proof) applies with an exponential error envelope \(e^{-a' /h}\), \(0<a'<a\), one normalized vector and a fixed compact support. The envelope may be enlarged by taking \(a'\) smaller to satisfy the theorem's exponential floor; the polynomial and logarithmic losses in the resonance rectangle are absorbed by another positive reduction of \(a'\). Thus there is a scattering pole in complex energy at distance \(\le e^{-a''/h}\) from \(1\). Taking its square root near \(1\) and dividing by \(h\) gives a pole of the fixed outgoing problem at distance at most \(e^{-c_Bk}\) from the measured wavenumber. The argument on an arbitrary sequence gives the asserted sufficiently-high-frequency conclusion. A resonance-free polynomial strip excludes such poles. [Stefanov, *The Complex Absorbing Potential Method and its Application to the Resonance Calculations*, Theorem 3 and its one-quasimode refinement](https://www.math.purdue.edu/~stefanop/publications/cap.pdf)
