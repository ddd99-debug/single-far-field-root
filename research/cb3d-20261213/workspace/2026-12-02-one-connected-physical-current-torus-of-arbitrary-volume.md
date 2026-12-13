# One connected invariant current torus of arbitrary volume for a fixed plane experiment

For every \(k>0\), every \(d\in S^2\), and every \(M>0\), there exists a single real analytic sound-soft solid of revolution with toroidal connected full wall and connected exterior for which the true current of the unit incidence \(e^{ikd\cdot x}\) has one bounded smooth invariant open solid torus of volume greater than \(M\). The core is a regular zero circle and all other trajectories in this open solid torus are periodic. Its boundary has nonzero field. The body can be identifiable against all admissible smooth competitors for every individual positive frequency and direction. Thus a single connected region trapped by the current can exceed any prescribed spectral volume threshold. Its boundary condition differs from that of a second sound-soft wall.

The two-dimensional intermediate problem uses true outgoing scattering at a fixed real wavenumber. A large-radius limit of the three-dimensional physical angular layer kernels then gives a current torus with a meridional cross-section of fixed positive area.

## A planar obstacle with a transverse zero

First work with the unit disk and planar incidence \(e^{i\kappa z}\). Write \(\kappa_0=j_{1,1}\) for the first positive zero of \(J_1\). For nonresonant \(\kappa\) near \(\kappa_0\), the real interior Poisson kernel of the unit disk is
\[
 P_\phi(r,\theta)=\frac1{2\pi}
 \left(\frac{J_0(\kappa r)}{J_0(\kappa)}
   +2\sum_{n\ge1}\frac{J_n(\kappa r)}{J_n(\kappa)}
                                       \cos(n(\theta-\phi))\right).
\]
The functions \(J_1(\kappa)P_\phi\) and \(J_1(\kappa)\partial_\phi P_\phi\) extend in \(C^2\) on a fixed small disk about the origin to \(\kappa=\kappa_0\). Only the \(n=1\) pair remains there. Indeed \(J_0\) and \(J_1=-J_0'\) do not share a positive zero, and the first zeros for orders \(n\ge2\) are strictly higher by the radial Dirichlet min-max formula. The large-order power series for \(J_n\) gives uniform geometric convergence with all fixed derivatives for \(r\) bounded away from one. At \(\kappa_0\) the remaining pair is a common nonzero constant times
\[
 J_1(\kappa_0r)\big(\cos(\theta-\phi),\ \sin(\theta-\phi)\big).
\]
It has invertible differential at its zero at the origin. Hence for each fixed \(\phi\), \(P_\phi\) and \(\partial_\phi P_\phi\) have a transverse common zero in this disk at every sufficiently close nonresonant \(\kappa\). [Bessel zeros](https://dlmf.nist.gov/10.21) and [large-order formulas](https://dlmf.nist.gov/10.19)

Let \(q(\phi;\kappa)\) denote the radial normal derivative of the actual total field of the full sound-soft unit disk. It is analytic in \(\phi\) and continuous in \(\kappa\) with its angular derivatives near \(\kappa_0\), since the exterior scattering problem is uniquely solvable there. At \(\kappa_0\) there is a \(\phi_0\) with
\[
                   \operatorname{Im}(\bar q\,\partial_\phi q)(\phi_0;\kappa_0)\ne0 .
\]
Otherwise \(q\) would have constant phase modulo \(\pi\) on an open arc where it is nonzero. A real quadrature would have zero value and conormal there, contrary to unique continuation and the nonconstant plane phase at infinity. The conormal cannot vanish on an entire arc for the same reason. Fix this \(\phi_0\), then choose one sufficiently close nonresonant \(\kappa\) preserving both the determinant and the Poisson-kernel zero. All aperture limits use this fixed \(\kappa\).

Remove the interval \(|s|<\epsilon\), \(s=\phi-\phi_0\), from the circular sound-soft screen. Let \(X_\epsilon\) be the supported trace subspace of \(H^{1/2}(S^1)\), equivalently the closure in that norm of smooth traces supported in the open interval. Its endpoints have zero planar \(H^1\) capacity. The unknown common trace \(g\in X_\epsilon\) of the two fluid sides satisfies
\[
  \langle (T_i-T_e)g,h\rangle=\int_{-\epsilon}^{\epsilon}q(\phi_0+s)\bar h(s)\,ds,
                       \qquad h\in X_\epsilon ,
\]
where both Dirichlet-to-Neumann maps take radial derivatives, and \(T_e\) is outgoing. This follows by adding the outgoing exterior continuation of \(g\) to the true full-disk field and equating the two radial derivatives on the aperture. The circle multipliers are \(\kappa J_n'(\kappa)/J_n(\kappa)\) and \(\kappa (H_n^{(1)})'(\kappa)/H_n^{(1)}(\kappa)\). Thus the real part \(H\) of \(T_i-T_e\) is a real symmetric operator with principal symbol \(2|\xi|\), its imaginary part is smoothing, and both commute with \(s\mapsto-s\). The principal term follows from the large-order Bessel series or the two radial logarithmic derivatives. The Wronskian gives rapid decay of the imaginary multipliers. On \(X_\epsilon\),
\[
   \|h\|_{L^2}\le C\epsilon^{1/2}\|h\|_{H^{1/2}},
   \qquad \|h\|_{L^1}\le C\epsilon\|h\|_{H^{1/2}} .
\]
For the first inequality, integrate the one-dimensional fractional seminorm between the support and the zero exterior of the double aperture. Gårding's bound then makes \(H|_{X_\epsilon}\) uniformly coercive. The restricted imaginary operator has norm \(O(\epsilon^2)\) by its bounded kernel and the \(L^1\) estimate.

Write \(N_\epsilon=(H|_{X_\epsilon})^{-1}\) in the variational sense, and
\[
 c_0=\langle1,N_\epsilon1\rangle\asymp\epsilon^2,
 \qquad c_1=\langle s,N_\epsilon s\rangle\asymp\epsilon^4 .
\]
These are equivalent to squared dual norms by uniform bounds and coercivity. The upper estimates use the \(L^1\) bound, and the lower ones follow by testing a fixed even bump and a fixed odd bump with nonzero first moment, each rescaled to the aperture with uniformly bounded \(H^{1/2}\) norm. Set \(q_0=q(\phi_0)\), \(q_1=q'(\phi_0)\). Parity gives
\[
 g_{\rm even}=q_0N_\epsilon1+O_{H^{1/2}}(\epsilon^3),
 \qquad
 g_{\rm odd}=q_1N_\epsilon s+O_{H^{1/2}}(\epsilon^4).
\]
The even and odd Taylor remainders in the forcing are \(O(s^2)\) and \(O(s^3)\). The smoothing errors are \(O(\epsilon^2)\) times the orders \(\epsilon\) and \(\epsilon^2\) of the two solutions. Consequently
\[
 M_0=\int g=q_0c_0+O(\epsilon^4),\quad
 M_1=\int s g=q_1c_1+O(\epsilon^6),\quad
 |\alpha_\epsilon|=|\operatorname{Im}(M_1/M_0)|\asymp\epsilon^2.
\]
Also \(\|g/M_0\|_1=O(1)\) and \(\|\operatorname{Im}(g/M_0)\|_1=O(\epsilon)\), by the real leading even term and the \(L^1\) estimate. The true interior field is \(U=\int P_{\phi_0+s}g(s)\,ds\). In \(C^2\) on the fixed target disk,
\[
  \operatorname{Re}(U/M_0)\longrightarrow P_{\phi_0},\qquad
  \operatorname{Im}(U/M_0)/\alpha_\epsilon
                     \longrightarrow\partial_\phi P_{\phi_0}.
\]
In the imaginary Taylor expansion the constant term vanishes exactly, its linear term gives \(\alpha_\epsilon\), and the quadratic remainder before division is \(O(\epsilon^3)\). At fixed sufficiently small \(\epsilon\), this invertible real change of target coordinates preserves a transverse zero of the physical field.

Thicken the remaining circular arc to a small smooth closed planar disk \(B\) with rounded ends, retaining a gap between them. Its exterior is connected. The physical fields converge in \(C^2\) on the target disk as the thickness decreases to zero. On an enclosing circle use the exact outgoing boundary condition. The zero-extended \(H^1\) Dirichlet spaces converge to the arc-screen space: compact tests vanishing near the arc recover the limiting space, and weak limits of functions vanishing on the solid have zero trace on the arc, with its two endpoints polar. Equivalently take nested smooth thickenings, so their union of fluid spaces is dense in the screen space by its definition. The outgoing variational form has a common Gårding inequality. A hypothetical unbounded sequence of solution norms, after normalization and compact \(L^2\) passage, would solve the zero-data limiting screen problem, which has zero solution by radiation, Rellich and connectedness; Gårding contradicts the normalization. Actual fields converge in local \(L^2\), and interior elliptic estimates give the claimed \(C^2\) convergence on the disk. Choose one positive thickness preserving the transverse zero.

## The physical large-radius limit

Use bounded meridian coordinates \(\xi=(x,z)\). Rotate the translate of \(B\) at cylindrical radius \(\rho=R+x\) around the \(z\)-axis. The result is a smooth solid torus \(A_R\) for all sufficiently large \(R\). Illuminate it by \(e^{i\kappa z}\). On every fixed compact set away from \(\partial B\) in the planar exterior, its true total expressed in translated meridian coordinates converges in \(C^2\) to the outgoing planar total for \(B\) and this same plane.

Here are operator estimates that justify the limit. The averaged three-dimensional single-layer kernel including the surface factor \(\rho'=R+x'\) is
\[
 K_R(\xi,\xi')=\frac{\rho'}{4\pi}\int_{-\pi}^{\pi}\frac{e^{i\kappa D}}{D}\,d\varphi,\qquad
 D^2=h^2+4\rho\rho'\sin^2(\varphi/2),\qquad h=|\xi-\xi'|.
\]
Write \(K_2(h)=iH_0^{(1)}(\kappa h)/4\). On fixed compact coordinate sets,
\[
              K_R=\sqrt{\rho'/\rho}\,K_2(h)+E_R,\qquad
              |E_R|+|\nabla_{\xi'}E_R|=o(1)                              \tag{1}
\]
uniformly off the diagonal, even as \(h\downarrow0\). Away from \(h=0\) the same convergence holds for any fixed number of derivatives in both points.

For detail, use a fixed smooth even angular cutoff equal to one near zero and supported in \(|\varphi|<c<\pi\). In the complementary angular integral the phase divided by \(R\) has one nondegenerate stationary point at \(\pi\) on the angular circle and is nonstationary elsewhere on the support. The amplitude \(\rho'/D\) and its fixed-order derivatives are uniformly bounded; after any fixed observation or source derivatives of the oscillatory expression, the additional amplitude factors (derivatives of \(D\) with respect to bounded meridian coordinates) and their angular derivatives are uniformly bounded. One-dimensional stationary phase and integration by parts thus give \(O(R^{-1/2})\).

In the near part set \(T=2\sqrt{\rho\rho'}\), \(s=T|\sin(\varphi/2)|\). Apart from \(\sqrt{\rho'/\rho}/(2\pi)\) the integral is
\[
 \int_0^\infty \frac{e^{i\kappa\sqrt{h^2+s^2}}}{\sqrt{h^2+s^2}}\,F(s/T)\,ds ,
\]
where \(F\) is smooth, supported in \([0,c']\) for some \(c'<1\), and \(F(t)=1+O(t^2)\) at zero. Replacing \(F\) by one gives \(2\pi K_2(h)\) before this prefactor, by the outgoing cylindrical Green integral (or by \(s=h\sinh v\) and the Hankel integral). For \(s<R^{1/3}\), the difference has the factor \(O(s^2/R^2)\); the amplitude and its first \(h\)-derivatives are bounded for \(s\le1\) respectively by \(C/(h+s)\) and \(C[(h+s)^{-1}+(h+s)^{-2}]\). For \(1<s<R^{1/3}\) they are \(O(1/s)\) for bounded \(h\). This part tends uniformly to zero also after a first source derivative, including the derivative of \(T\). For \(s\ge R^{1/3}\), the \(s\)-derivative of \(\sqrt{h^2+s^2}\) is uniformly bounded away from zero. Integration by parts gives \(O(R^{-1/3})\) for the difference. The differentiated amplitudes are bounded by the same estimates there, with \(s\)-derivatives \(O(s^{-2})\) and cutoff derivative contributions \(O(1/(Rs))\) on \(s\le c'T\). All fixed \(h\)-derivatives have the same conclusion if \(h\) is bounded below. This proves (1). [Hankel integral representations](https://dlmf.nist.gov/10.9)

The true meridional double-layer kernel is \(\partial_{\nu'}K_R-(\nu'_\rho/\rho')K_R\), since the Jacobian is not differentiated in a physical double layer. On the smooth fixed source curve the single- and double-layer operators therefore converge in norm on \(C(\partial B)\) to their planar counterparts. Indeed \(|\sqrt{\rho'/\rho}-1|\le Ch/R\) and \(|K_2'(h)|\le C/h\) near zero. The remaining factor \(O(R^{-1})K_2(h)\) has uniformly integrable logarithmic singularity along that curve. Both jump terms for the exterior trace of the double layer are \(+\frac12I\) in the common normal convention. The planar outgoing Dirichlet combined-field operator \(+\frac12I+D-i\eta S\), \(\eta>0\), is invertible on the fixed smooth boundary. This follows from the jump relations, uniqueness of the interior dissipative impedance problem, exterior outgoing uniqueness and compactness of the weakly singular layers on the curve. The meridional three-dimensional combined operators thus have inverses converging in norm. Their right-hand side is the same \(-e^{i\kappa z}\) for every \(R\). Off-wall differentiated kernel convergence gives the claimed physical \(C^2\) limit, using the actual three-dimensional outgoing representation.

## One large connected torus

Near the regular planar zero the planar divergence-free current has a stream function with definite Hessian. For example, for coordinates \((x,z)\) and \(\delta=\det D(\Re U,\Im U)\) at the zero, \(J=(-\delta\,\Delta z,\delta\,\Delta x)+O(|\Delta \xi|^2)\) there. The normalized meridian stream function for the three-dimensional field has derivatives
\[
        \partial_x\psi_R=(\rho/R)J_z,\qquad
        \partial_z\psi_R=-(\rho/R)J_\rho .
\]
These are compatible by axisymmetric current conservation. After fixing its additive constant, \(\psi_R\) converges locally in \(C^2\) to the planar stream function. Choose its sign and a small fixed meridional disk so that the limiting Hessian is uniformly positive definite there. A level between the maximum on a small interior disk and the minimum on the outer boundary encloses that interior disk for every large \(R\). The corresponding sublevel disk in the target chart has smooth boundary, has only its simple physical zero as the stream-function critical point, and contains a fixed area \(a>0\). All of its noncentral level curves are closed smooth stream orbits. Its rotation is one invariant solid torus of physical volume at least \(2\pi(R-C)a\). Its boundary cannot contain a field zero because the stream gradient there is nonzero.

For each large \(R\), the strict disk inequalities and transversality survive small smooth variations of the meridian at this experiment by continuity of the physical scattering problem. The all-experiment density theorem for analytic toroidal profiles allows one to select an identifiable analytic body in this very neighborhood. Finally a similarity of ratio \(\kappa/k\) and a rotation give the specified \(k,d\). The initial \(R\) may be chosen so the strict physical volume bound exceeds \(M\) after this fixed scaling. [Analytic toroidal profile theorem](./analytic-toroidal-references-all-positive-frequencies-all-single-planes.md) and [independent native verification](./analytic-toroidal-all-frequencies-all-single-planes-full-chain-review-01/verification.json)

For any single-valued \(C^1\) scalar \(\Phi\) one has \(\int_TJ\cdot\nabla\Phi=0\) on this one large torus \(T\), by conservation and the tangent boundary. Thus even restricting integral phase tests to a single bounded connected invariant region does not produce a universal Faber–Krahn-sized volume upper bound. The construction supplies an author proof of a physical countertest. General single-plane obstacle uniqueness remains open.
