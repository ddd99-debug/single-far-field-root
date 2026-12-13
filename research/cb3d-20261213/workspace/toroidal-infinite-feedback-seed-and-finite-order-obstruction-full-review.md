# A toroidal infinite-gain seed and an obstruction to finite-order real feedback

## Statement

For each prescribed frequency and direction the circular layer source construction and phase selection below attain two complete toroidal walls at the singular infinite-feedback endpoint. Under the stated hypotheses every finite-order physical real feedback departure is impossible, and the indicated transverse sequences are also excluded. Exact statements, regularity and quantifiers are spelled out in the four sections below.

## Proof

Fix \(k>0\), \(p=e^{ikd\cdot x}\), and the convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). Write \(Hh(x)=\int_{S^2}e^{ik\omega\cdot x}h(\omega)\,d\omega\). For a physical real feedback gain \(\lambda\ne0\) put \(\tau=1/\lambda\). The normalized total is
\[
             HF+\tau(p+s_F).                                      \tag{1}
\]
Here the outgoing field \(s_F\) has precisely the pattern \(F\). A double-wall realization requires (1) to vanish on two complete walls, with \(s_F\) the actual scattered wave for the inner obstacle and the specified unnormalized incident field \(p+HF/\tau\). The same \(s_F\) then solves the outer problem. The following statements concern the singular endpoint \(\tau=0\).

1. There are nonzero patterns \(F_0\) from compact real-space ring sources for which \(HF_0\) vanishes on two strictly nested regular analytic tori. Its real and imaginary parts are independent. The outgoing wave \(s_{F_0}\) is defined throughout the exterior of the smaller torus. For any nonaxial incident direction one can arrange that \(F_0\) satisfies the exact scalar optical condition.
2. These seeds admit no real-analytic branch of actual nested matches with \(\tau(t)\) of any finite positive vanishing order at zero, even if the inner and outer shapes break every axial symmetry. Analyticity is required of the inner shape and \(F(t)\) in the auxiliary real parameter \(t\). It suffices for the outer wall to contain zeros on a small continuous normal graph over one seed latitude. In particular the conclusion includes convergent Puiseux branches in the inverse gain. 
3. For incidence perpendicular to the ring axis, there is a weaker first-order obstruction. No sequence of such matches with inner graphs \(O(|\tau|)\) in \(C^{2,\alpha}\) and outer graphs tending to zero uniformly can have \(\|F-F_0\|_2=O(|\tau|)\). This requires no differentiability along the sequence.

The seed gives an exact solution of the limiting equation \(HF_0=0\) on both walls. Part 2 excludes regular passage from that endpoint. The original plane experiment has \(\lambda=0\), a different endpoint. The argument gives no general exclusion of isolated finite-gain matches or of the original experiment.

## The source and both complete walls

Fix a positive integer \(m\). In coordinates about the ring axis set \(y(\psi)=(R\cos\psi,R\sin\psi,0)\), and take \(dq=e^{im\psi}R\,d\psi\) on this real circle. The compact-source solution and its pattern are
\[
 s_*(x)=\int\frac{e^{ik|x-y|}}{4\pi |x-y|}\,dq(y),\qquad
 F_*(\vartheta,\phi)=2\pi R(-i)^m e^{im\phi}J_m(kR\sin\vartheta).
                                                                    \tag{2}
\]
Both \(s_*\) and \(HF_*\) transform under axial rotations by \(e^{im\phi}\). Using \(j_0(t)=\sin(t)/t\), one obtains
\[
 HF_*(x)=4\pi R\int_{-\pi}^{\pi} j_0(k|x-y(\psi)|)e^{im\psi}\,d\psi
         =e^{im\phi_x}v_R(\rho,z).
\]
The meridian function \(v_R\) is real by reflection of the angle of integration at \(\phi_x=0\).

In fixed meridian coordinates \(u=\rho-R\) and \(z\), put \(s=(u^2+z^2)^{1/2}\). On compact \((u,z)\)-sets,
\[
        v_R(R+u,z)\longrightarrow (4\pi^2/k)J_0(ks)
        \quad\text{in }C^1.                                       \tag{3}
\]
Here are details of the distant part of the ring in this limit. Write \(D=(R(R+u))^{1/2}\), so that \(|x-y(\psi)|^2=s^2+4D^2\sin^2(\psi/2)\). Split the integral into a fixed smooth even angular cutoff supported in \(|\psi|<\pi/2\), equal to one near zero, and its complement. On the complement the oscillatory phases \(\pm k|x-y|\) have derivative of size comparable to \(R\) off a fixed neighborhood of the antipode. At the antipode their second derivatives have size comparable to \(R\) throughout a smaller neighborhood. The amplitudes \(R/|x-y|\), with their angular derivatives, are uniformly bounded there. Differentiation in \(u,z\) only multiplies by uniformly bounded smooth amplitudes with bounded first angular derivatives. Integration by parts off the antipodal neighborhood gives \(O(R^{-1})\). In the antipodal neighborhood split at distance \(R^{-1/2}\) from the antipode. The inner integral is \(O(R^{-1/2})\) by length. In the remaining interval \(|\partial_\psi |x-y||\gtrsim R|\psi-\pi|\) and \(|\partial_{\psi\psi}|x-y||\lesssim R\), and one integration by parts gives \(O(R^{-1/2})\). The negative-angle endpoint obeys the same estimates.

In the near part set \(l=2D\sin(|\psi|/2)\). After removing the outer factor \(4\pi\), the integral is
\[
 {2R\over D}\int_0^\infty b_m(l/D)
      {\sin(k\sqrt{s^2+l^2})\over k\sqrt{s^2+l^2}}\,dl .
\]
The smooth function \(b_m\) has compact support in \([0,\sqrt2)\) after choosing the cutoff strictly inside \(|\psi|<\pi/2\). It equals \(\cos(2m\arcsin(v/2))/\sqrt{1-v^2/4}\) near \(v=0\), with \(b_m(0)=1\). The tail \(l>M\) is \(O(M^{-1})\) uniformly for \(D\) large. Indeed the phase derivative is bounded away from zero, the denominator amplitude is \(O(l^{-1})\), and its derivative is \(O(l^{-2})\). The cutoff derivative contributes \(O(\log(D/M)/D)=O(M^{-1})\) when its support reaches \(M\). The same estimate holds for the \(u,z\) derivatives. These differentiate \(s^2\), the bounded prefactor \(R/D\), or the cutoff, with \(\partial_uD=O(1)\). On bounded \(l\)-intervals the integrand and its first parameter derivatives converge uniformly. The limiting integral over the full real line is \((\pi/k)J_0(ks)\). To see the constant, insert \(e^{-\epsilon l^2}\) and use \(j_0(k|x|)=(4\pi)^{-1}\int_{S^2}e^{ik\omega\cdot x}d\omega\). Integration in \(l\) tends to \((2\pi/k)\delta(\omega_{\parallel})\) in the longitudinal angular coordinate. The integral on the equator is \(2\pi J_0(ks)\). The same tail estimate passes to the Gaussian regularization by integration by parts or by the monotone Gaussian weight. This proves (3).

Two distinct simple positive zeros of \(J_0\) give two disjoint regular circles in the limiting meridian. On disjoint thin annuli the limiting radial derivative has a fixed nonzero sign and the values on the endpoints have opposite signs. By (3), every meridian polar ray has exactly one simple zero in each of these annuli for large \(R\). The resulting analytic closed curves are radial graphs. Their rotations give two strictly nested analytic solid tori \(C_0\Subset D_0\), each with connected wall and connected exterior. The original ring lies in \(C_0\). The conormal of \(HF_*\) at either wall is \(e^{im\phi}\) times a nowhere-zero real function of its meridian position. The two real quadratures are independent since \(m>0\). The Bessel series, angular expansion and simplicity of the two positive zeros used here are recorded in the [NIST series definition](https://dlmf.nist.gov/10.2), [angular expansions](https://dlmf.nist.gov/10.12) and [zero theorem](https://dlmf.nist.gov/10.21).

Put \(c=k/(8\pi^2)\). At any real finite gain the physical optical identity is \(\Im F(d)=c\|F\|_2^2/2\), since the additional incident pairing contributes the real number \(\lambda\|F\|_2^2\). For \(d\) not parallel to the axis choose a sufficiently large \(R\) with \(J_m(kR|d_\perp|)\ne0\). Then
\[
  F_0=A F_*,\qquad A={2i\overline{F_*(d)}\over c\|F_*\|_2^2}
                                                                    \tag{4}
\]
satisfies this identity exactly. Either wall remains a regular zero wall of \(HF_0\). For axial \(d\), (2) gives \(F_0(d)=0\), so any nonzero such seed fails the scalar optical condition.

## The first-order equation

Suppose initially that the physical outgoing expansion extends to the seed and the walls are differentiable in \(\tau\). Let \(h=\dot F\) and let \(a\) be the real normal velocity of a wall with solid-outward normal \(\nu\). Differentiating (1) at zero on the wall gives
\[
 Hh+p+s_{F_0}+a q_0=0,\qquad q_0=\partial_\nu HF_0.               \tag{5}
\]
For each wall separately there are necessary integrated identities
\[
 \int a|q_0|^2=-\|F_0\|_2^2,\qquad
 \int a q_0^2=-\int_{S^2}F_0(\omega)F_0(-\omega)\,d\omega=0.     \tag{6}
\]
Indeed the entire fields \(Hh,p\) pair to zero with \(q_0,\bar q_0\) by Green's identity inside the wall. Since \((\Delta+k^2)s_{F_0}=-Aq\), the corresponding pairings of \(s_{F_0}\) are \(\int HF_0\,A\,dq\) and \(\int\overline{HF_0}\,A\,dq\). Formula (2) gives the two angular integrals in (6). The integral without conjugation vanishes by azimuth. A negative constant velocity on each wall, chosen separately, satisfies (6). These integrated conditions retain a degree of freedom which (5) rules out.

Fix one latitude \(x_0(\phi)=(\rho\cos\phi,\rho\sin\phi,z)\) of a seed wall and write \(w=e^{i\phi}\). Its normal is a fixed meridian vector rotated with this circle. On the circle \(q_0=A w^m q_{\rm mer}\) with \(q_{\rm mer}\in\mathbb R\setminus\{0\}\), and \(w^{-m}s_{F_0}/A\) is constant. Thus (5) requires
\[
    \Im\!\left[w^{-m}(Hh+p)/A\right]\ \text{to be constant on the circle}.
                                                                    \tag{7}
\]
This condition holds for an arbitrary real normal velocity, including velocities with infinitely many azimuthal components.

Write \(\widehat u_\ell\) for the azimuth coefficient of \(u\) on this latitude. With \(a_0=k\rho\), every \(h\in L^1(S^2)\) satisfies
\[
                  \widehat {Hh}_{\pm n}=o(J_n(a_0)),\qquad n\to\infty .
                                                                    \tag{8}
\]
In fact the absolute value of either coefficient is bounded by \(\int_{S^2}|h(\omega)|\,|J_n(a_0\sin\vartheta)|\,d\omega\). Uniformly for \(0\le v\le1\),
\[
 J_n(a_0v)={(a_0/2)^n v^n\over n!}\,[1+O_{a_0}(n^{-1})].
\]
Dominated convergence in \((\sin\vartheta)^n\) proves (8), since the equator has area zero. For \(d\) perpendicular to the axis the absolute values of the plane coefficients at \(\pm n\) are exactly \(J_n(a_0)\) for large \(n\). The \(n\)-th coefficient of the imaginary part in (7) contains the coefficients of \(Hh+p\) at \(n+m\) and \(m-n\), respectively with scalar factors \(1/(2iA)\) and \(-1/(2i\bar A)\) after conjugating the latter coefficient. Since \(J_{n+m}(a_0)/J_{n-m}(a_0)\to0\), its magnitude divided by \(J_{n-m}(a_0)\) tends to \(1/(2|A|)\). This contradicts (7). The perpendicular-incidence first variation therefore fails even for an arbitrary \(L^1\) far-pattern derivative.

## Physical finite-order branches

More generally let \(C(t)\) be real analytic in a \(C^{2,\alpha}\) normal chart about \(C_0\), \(F(t)\) real analytic in \(L^2(S^2)\) with \(F(0)=F_0\), and \(\tau(t)=a_Lt^L+O(t^{L+1})\) real analytic with \(L\ge1\) and \(a_L\ne0\). Suppose actual inner scattering produces \(F(t)\) for all small nonzero positive \(t\). For the additional outer zeros it suffices that along a sequence \(t_j\downarrow0\) every normal line of the chosen seed latitude contains a zero of (1) at a signed distance tending uniformly to zero, for the actual inner solution. Either a convergent small normal graph of outer walls, or the same graph only on this circle, has this property.

The normalized outgoing wave \(W(t)\) for the inner obstacle with incidence \(HF(t)+\tau(t)p\) is analytic in \(t\) on fixed compact subsets of the common fluid close to the outer wall and in the far exterior. One direct justification uses a large fixed ball and its exact exterior outgoing Dirichlet-to-Neumann operator. Pull the annular Dirichlet problem back by the identity plus a tubular extension of the normal graph, equal to the identity outside a small inner collar. The bounded operator on the fixed \(H^1\) space with zero inner trace varies analytically in operator norm. The exterior Dirichlet problem gives invertibility at zero, hence an analytic inverse near zero by the norm-convergent Neumann series. A lifting supplies the analytic incident boundary data. Interior estimates in regions where the change of variables is the identity give the assertion in fixed \(C^j\) norms there. At the housing sphere the outgoing extension, its Cauchy data, and its far field depend continuously linearly on the Dirichlet trace.

By the actual matching equation the far field of \(W(t)\) is \(\tau(t)F(t)\). Its Taylor coefficients of orders smaller than \(L\) have zero far field, so each outgoing coefficient vanishes by Rellich and continuation on the common exterior. One may use a connected outer subdomain containing the chosen latitude and infinity, separated by positive distance from \(C_0\) and hence all sufficiently small \(C(t)\). Division by \(\tau(t)\) now produces an analytic physical outgoing \(s(t)\) on that subdomain with far pattern \(F(t)\). The same Rellich argument at order zero identifies \(s(0)\) with the ring wave \(A s_*\). In particular each Taylor coefficient \(F_j\) is itself the far field of an outgoing coefficient \(s_j\) with smooth Cauchy data on the housing sphere. An \(L^2\)-analytic hypothesis on \(F(t)\) alone would not give this conclusion without the inner scattering equation.

For such a genuine coefficient \(F_j\), its angular Fourier coefficients about the ring axis satisfy, uniformly over all real latitudes on the observation sphere,
\[
             |(F_j)_{\pm n}(\vartheta)|\le C B^n/n! .              \tag{9}
\]
Indeed the fixed-sphere Green representation is an integral of \(e^{-ik\omega\cdot y}\) and its first \(y\) derivatives against smooth data. For each \(y\) in the housing sphere the azimuthal coefficients of the exponential are phases times \(J_n(k|y_\perp|\sin\vartheta)\). A source derivative only multiplies the exponential by a degree-one angular polynomial. The Bessel power series then gives (9) with possibly larger constants. On a real-space circle of fixed positive radius, the regular Herglotz transform supplies a second Bessel factor, giving
\[
           |(\partial_{\rm mer}^{b}HF_j)_{\pm n}|
                       \le C_b B_b^n/(n!)^2                        \tag{10}
\]
for every fixed meridian derivative along the chosen normal line. Differentiating the plane kernel along that line multiplies it by a degree-\(b\) trigonometric polynomial in the relative azimuth and shifts finitely many Bessel indices. Polynomial factors in \(n\) are absorbed by increasing \(B_b\).

Let \(\mathscr A\) consist of Laurent functions on \(\mathbb C^*\) satisfying a bound \(C\exp(C\sqrt{|w|}+C/\sqrt{|w|})\) with constants depending on the function. A two-sided coefficient bound as in (10) implies membership by summing the series, using \(\sum x^n/(n!)^2\le e^{2\sqrt x}\). The class is closed under addition, multiplication, multiplication by Laurent monomials, and the reflection \(f(w)\mapsto \overline{f(1/\bar w)}\). Consequently real and imaginary parts on the unit circle have extensions of this class whenever the original function does.

On the real normal line parameterized by \(x_b(\phi)=x_0(\phi)+b\nu(\phi)\), define
\[
       V(t,b,\phi)={w^{-m}\over A}
       [HF(t)(x_b(\phi))+\tau(t)(p(x_b(\phi))+s(t,x_b(\phi)))] .
\]
At \(t=b=0\), \(V=0\), and \(\partial_b V=q_{\rm mer}\) is a nonzero real constant on this circle. The real equation \(\Re V=0\) therefore has a unique small real root \(b=b(t,\phi)\), analytic in \(t\) for each real \(\phi\). The neighborhood can be chosen uniformly by compactness. The actual zeros at the sequence \(t_j\) must lie at these roots, so the analytic function \(\Im V(t,b(t,\phi),\phi)\) vanishes identically in \(t\) for each \(\phi\).

Write \(b_j(\phi)\) for the Taylor coefficients of this uniquely determined real root. For \(j<L\), the implicit real equation at order \(j\) is \(q_{\rm mer} b_j\) plus a polynomial in the preceding \(b_i\)'s and the meridian derivatives of \(w^{-m}HF_i/A\) at \(b=0\), with real parts taken. Equation (10), the fact that \(q_{\rm mer}\) is constant here, and the closure properties give \(b_j\in\mathscr A\) by induction. At order \(L\) in the imaginary equation the contribution \(q_{\rm mer} b_L\) is real. The contribution from \(s(0)\) is a constant in the demodulated variable. All lower-order terms and the \(HF_L\) term belong to \(\mathscr A\). It follows that
\[
                \Im\!\left[w^{-m}p(x_0(\phi))/A\right]\in\mathscr A .
                                                                    \tag{11}
\]
For \(d_\perp\ne0\) this is false. Write \(a=k\rho|d_\perp|>0\). The plane on the complex azimuth circle is
\[
  e^{ikd_3z}\exp\{ia(e^{-i\phi_d}w+e^{i\phi_d}/w)/2\}.
\]
Along \(w=-i e^{i\phi_d}r\), \(r\to\infty\), its modulus is \(\exp(a(r-1/r)/2)\). The reflected conjugate has reciprocal exponential modulus. In the imaginary part one term therefore grows like \(r^{-m}\exp(a(r-1/r)/2)\), with nonzero coefficient, and the reflected term decays exponentially times \(r^m\). Uniqueness of Laurent continuation from the unit circle contradicts (11). For axial incidence the analytic physical \(F(t)\) converges at the point \(d\) by its fixed-sphere representation, so the optical identity passes to the limit and contradicts \(F_0(d)=0\). This proves part 2 for every direction. Real scalar changes of \(\tau\) with higher finite tangency are covered by arbitrary \(L\).

## A sequence with only first-order bounds

Assume \(d\perp e_3\), \(\tau_j\to0\) real and nonzero, and the actual inner obstacles are \(C^{2,\alpha}\) normal graphs over \(C_0\) of size \(O(|\tau_j|)\). Suppose \(h_j=(F_j-F_0)/\tau_j\) is bounded in \(L^2\). Pass to a weakly convergent subsequence \(h_j\rightharpoonup h\). Then \(Hh_j\to Hh\) in every fixed compact \(C^b\) norm by the smooth plane kernel and compactness. The unnormalized physical outgoing \(s_j\), of far field \(F_j\), has inner Dirichlet data
\[
                 -p-Hh_j-HF_0/\tau_j .
\]
The last trace is uniformly bounded in \(C^1\) after pullback to \(\partial C_0\), because \(HF_0=0\) there and the inner normal graph is \(O(|\tau_j|)\) in \(C^2\). Uniform solvability of the perturbed fixed-domain Dirichlet problems now gives bounded exterior \(H^1\) norms up to a fixed housing sphere. The outgoing extensions are compact in each fixed interior \(C^b\) norm on the common open fluid, by interior estimates. On a subsequence their limit has far field \(F_0\), by the bounded outgoing fixed-sphere map and \(F_j\to F_0\) in \(L^2\). Rellich gives \(s_j\to s_{F_0}\) locally at the outer latitude, along this subsequence.

Let true normalized zeros on its real normal lines have offsets tending uniformly to zero. Since \(w^{-m}HF_0(x_b)/A\) is real at every real \(b\), its contribution to the imaginary part of (1) vanishes exactly before division by \(\tau_j\). Passing to the limit leaves (7) with this \(L^2\) function \(h\). Equation (8) contradicts it. Thus no subsequence with both stated first-order bounds exists. Only the inner displacement is assigned a rate. The outer graph need only converge.

The actual outgoing realization provides the second small angular factor in (10). An arbitrary smooth spectrum need not obey (9). For an oblique incident direction, (8) alone does not separate \(J_n(k\rho |d_\perp|)\) from \(o(J_n(k\rho))\). These distinctions leave room for singular nonanalytic feedback sequences and for limiting patterns with other angular structure.
