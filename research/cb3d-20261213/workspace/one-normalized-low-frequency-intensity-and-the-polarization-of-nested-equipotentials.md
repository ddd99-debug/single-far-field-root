# Normalized one-plane intensity and the polarization of nested conducting level sets

## Statement

Take one unit incident plane \(e^{ikd\cdot x}\), the sound-soft original three-dimensional class with smooth compact connected complete wall, connected material and connected own exterior, and the convention \(e^{ikr}F(\theta)/(4\pi r)\). Write \(J=|F|^2/\int_{S^2}|F|^2\). Measured intensities may have any independent positive scalar gains and the bodies may be translated. Normalize each candidate by putting its Newtonian capacitary centroid at the origin.

For any fixed \(d\), measurements along any real sequence \(k_j\downarrow0\) determine a holomorphic function \(K\) on the null cone \(N=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=0\}\), normalized by \(K(0)=1\). It factors as \(K(\zeta)=R_D(\zeta)R_D(-\zeta)\), where \(R_D\) is the Fourier transform of the equilibrium probability measure. Each choice of the zero divisor of \(R_D\) among the factors of \(K\) gives **at most one** centered original material. No convexity or topology condition is added. In particular, if the non-invariant irreducible components of the divisor of \(K\) form \(l<\infty\) antipodal pairs, of multiplicities \(m_1,\ldots,m_l\) in each member of the pair, there are at most \(\prod_{i=1}^l(m_i+1)\) centered materials. Invariant components give no choice. Divisors and multiplicities can be taken on the smooth cone away from its vertex, where \(K\) has no zeros nearby.

Within the class of centrally symmetric materials these measurements determine the material up to translation, even for disconnected joint exterior. Consequently, for two given noncongruent centrally symmetric templates there is a \(\kappa>0\) such that **each single** \(0<k<\kappa\) gives distinct normalized patterns for all independent rigid poses and all common incident directions. Coincidence up to gain on any positive-area receiver aperture is enough for the equality tests. The low-frequency sequence assertion uses a common physical direction for each comparison.

The electrostatic fact used here is independent of scattering. If two smooth, nested, distinct conductors are equipotential solids for the same exterior equilibrium potential normalized to have unit charge at infinity, let \(c_D\) be their capacities and \(P_D=(\langle x_i,S_{D,0}^{-1}x_j\rangle)_{ij}\) in common coordinates. Then \(P_D/c_D\) increases **strictly in every real direction** from the inner to the outer solid. The same strict inequality holds for any common real affine boundary value with nonzero gradient in place of \(d\cdot x\).

## Proof

The Newtonian single layer uses the kernel \(1/(4\pi|x-y|)\). Write \(S_D=S_{D,0}\), \(\rho_D=S_D^{-1}1\), \(c_D=\int\rho_D>0\), \(\mu_D=\rho_D\,dS/c_D\). The single layer is a positive isomorphism \(H^{-1/2}(\partial D)\to H^{1/2}(\partial D)\); equivalently, solve the finite-energy two-sided harmonic Dirichlet problem and use its jump of normal derivative. The exterior potential \(v_D\) of \(\mu_D\) equals \(1/c_D\) throughout the solid and its boundary, tends to zero with monopole \(1/(4\pi r)\), and satisfies \(0<v_D<1/c_D\) in its connected exterior. Its boundary charge is strictly positive by Hopf's lemma. Translate each body so \(\int x\,d\mu_D=0\); translations leave intensities unchanged.

With \(S_{D,k}\) the outgoing single-layer trace, \(q_k=S_{D,k}^{-1} e^{ikd\cdot x}\) exists analytically near \(k=0\). This follows by expanding the kernel in the trace spaces at the invertible \(S_D\), whose first derivative is \(i\int(\cdot)/(4\pi)\) times the constant function. Thus
\[
 q_k=\rho_D+ik\{S_D^{-1}(d\cdot x)-c_D\rho_D/(4\pi)\}+O(k^2),\qquad
 F(\theta;k,d)=-\int e^{-ik\theta\cdot x}q_k(x)\,dS .
\]
For real \(k\), \(\mathcal M=\int|F|^2\,d\sigma=4\pi c_D^2+O(k^2)\), since the linear term of \(F\) is purely imaginary. On \(z\cdot z=k^2\) the unique continuation of the normalized intensity from the real sphere \(\theta=z/k\) is the product of \(\int e^{-iz\cdot x}q_k\) with \(\int e^{iz\cdot x}\bar q_k\), divided by \(\mathcal M\). Any \(\zeta\ne0\) on \(N\) is approached by the points \(\zeta+k^2\bar\zeta/(2\zeta\cdot\bar\zeta)\) on this quadric. Compact support and convergence of \(q_k\) give, after multiplying the limit by \(4\pi\),
\[
       K(\zeta)=R_D(\zeta)R_D(-\zeta),\qquad
                  R_D(z)=\int e^{-iz\cdot x}\,d\mu_D(x).                    \tag{1}
\]
The value at zero equals one. If rotations and directions vary in a compact set, these calculations converge to the corresponding limits on every convergent subsequence.

The normalized first odd coefficient on real receivers also determines \(P_D d/c_D\). Indeed centering gives \(\int x\,\rho_D=0\), and the sine difference in the two far amplitudes gives
\[
 F(\theta)-F(-\theta)=-2k^2\theta\cdot P_Dd+O(k^3).
\]
The far sum is \(-2c_D+O(k)\), so
\[
      J(\theta)-J(-\theta)
           =\frac{k^2}{\pi c_D}\,\theta\cdot P_Dd+O(k^3).                  \tag{2}
\]
The errors are uniform in receiver and incidence and under rigid rotations of either fixed body. Equality on a positive-area aperture extends by real analyticity to all receivers.

Suppose candidates \(A,B\) have the same zero divisor of their respective factors \(R\) in (1). Locally off zero the quotient and its inverse are holomorphic, since the smooth cone is a complex surface and multiplicities agree; near zero both functions are nonvanishing. On every complex line \(t\zeta\subset N\) the two entire functions of \(t\) then have the same zeros with multiplicity, including tangencies. Neither vanishes identically since both equal one at \(t=0\). They have exponential type by compact support. Their quotient is \(e^{a+bt}\) by Hadamard factorization; the common value at zero fixes \(e^a=1\) and the zero first derivative of both factors there gives \(b=0\). Thus \(R_A=R_B\) on \(N\).

This equality fixes the entire remote Newtonian potential. For each \(n\), the homogeneous polynomial \(\int(\zeta\cdot x)^n\,d(\mu_A-\mu_B)(x)\) vanishes on the null cone, hence is divisible by \(\zeta\cdot\zeta\). One can divide in the third variable by the monic quadratic and evaluate the remainder on its two roots for generic first two coordinates. In the polynomial differential pairing (evaluation at zero of \(h(\partial)\)), multiplication by this quadratic is adjoint to the Laplacian. Pairing with any homogeneous harmonic polynomial \(h\) consequently gives \(n!\int h\,d(\mu_A-\mu_B)=0\). The convergent Newtonian multipole expansion outside a common ball, whose degree-\(n\) source terms are these harmonic polynomials, gives \(v_A=v_B\) near infinity and on the unbounded common fluid \(E\) by harmonic continuation.

If \(c_A=c_B\), every point of \(\partial E\) lies on both boundaries. In fact it lies on at least one, belongs to neither open solid, and equality on \(\bar E\) together with the strict exterior maximum principle forces it onto the other as well. Then \(E\) is relatively closed and open in each connected own exterior, hence equals both; the solids coincide. If \(c_A<c_B\), a point of \(\partial E\) cannot lie on \(\partial A\), because \(1/c_A>1/c_B\) and \(v_B\le1/c_B\) everywhere. Thus \(\partial E\subset\partial B\), and \(E=G_B\) by relative closedness and connectedness. It follows \(\bar A\subset\bar B\), and there is no contact with \(\partial B=\partial E\). We have \(\bar A\Subset B\), with \(v_A=1/c_B\) on \(\partial B\). Inside \(B\setminus\bar A\) the potential is strictly between \(1/c_B\) and \(1/c_A\) by the maximum principle. For the strict lower inequality each component touches \(\partial A\): from any point join a point of \(A\) by a path inside \(B\) and consider its first contact with \(\bar A\). Thus the outer solid is exactly the corresponding superlevel of \(v_A\). The reverse ordering of capacities interchanges the bodies. This argument made no connectedness assumption on the entire common fluid.

We prove the claimed strict monotonicity for these two endpoint solids. For \(\tau\in[c_A,c_B]\) put \(K_\tau=\{v_A\ge 1/\tau\}\). The endpoints are precisely the closed inner and outer solids. Fix a real affine \(g\) with nonzero gradient. Define \(P(\tau)\) by minimizing \(\int_{\mathbb R^3}|\nabla f|^2\) over the homogeneous energy space \(\dot H^1\) with \(f=g\) almost everywhere on \(K_\tau\). The admissible sets are nested, nonempty by a common smooth cutoff, so \(P\) is nondecreasing and bounded. At every regular level the boundary \(\Gamma\) is a compact smooth surface. The minimizing potential \(\phi\) is \(g\) inside and the decaying harmonic solution with prescribed trace \(g\) outside. Its full single-layer charge is \(q_g=\partial_\nu g-\partial_\nu\phi|_{\rm ext}\), the normal pointing out of the solid. The equilibrium potential \(u\) equals 1 on \(K_\tau\), \(\tau v_A\) outside; hence its capacity is \(\tau\) from its monopole. Denote its charge by \(q_1=-\partial_\nu u>0\). We have
\[
   P(\tau)=\int_{\Gamma}g q_g\,dS,\quad
   d\mu=\frac{q_1}{\tau}dS,\qquad V_n=\frac{1}{\tau q_1},
\]
where \(V_n\) is the normal velocity of increasing \(\tau\), from differentiating the level equation. The geometry and harmonic Dirichlet solution vary smoothly in a neighborhood of each regular level: the gradient flow gives fixed-domain smooth diffeomorphisms, and the coercive pulled-back energy inverse differentiates there. In particular the Eulerian derivative of \(\phi\) in the exterior has trace \(V_n(\partial_\nu g-\partial_\nu\phi)\). Differentiating the two energies, their domain terms are \(\int_\Gamma V_n(|\nabla g|^2-|\nabla\phi|^2)\) and the interior integrand is fixed. For the differentiated exterior integrand, integration by parts gives \(-2\int_\Gamma \partial_\nu\phi\,V_n(\partial_\nu g-\partial_\nu\phi)\); the boundary at infinity vanishes by harmonic decay. Cancellation of the equal tangential gradients yields
\[
                     P'(\tau)=\int_\Gamma V_n q_g^2\,dS
                                 =\int (q_g/q_1)^2\,d\mu .                   \tag{3}
\]

In the exterior use \(\nabla\phi=\nabla(u(\phi/u))\) and harmonicity of \(u\). Integration by parts gives
\[
            \int_{\rm ext}|\nabla\phi|^2
             =\int_\Gamma g^2 q_1\,dS+
                      \int_{\rm ext}u^2|\nabla(\phi/u)|^2 .
\]
Indeed the omitted divergence is \(\operatorname{div}((\phi^2/u)\nabla u)\). At infinity \(\phi=O(1/r)\), \(u\sim\tau/(4\pi r)\), \(\nabla u=O(r^{-2})\), so its flux tends to zero. Add the positive interior energy \(|\nabla g|^2|K_\tau|\). Thus \(P(\tau)/\tau>\int g^2 d\mu>0\). But \(P(\tau)/\tau=\int g(q_g/q_1)\,d\mu\); Cauchy–Schwarz in (3) gives
\[
                P'(\tau)\ \ge\
                    \frac{(P(\tau)/\tau)^2}{\int g^2 d\mu}>P(\tau)/\tau.    \tag{4}
\]
Sard's theorem for the smooth harmonic potential in the compact shell shows that regular \(\tau\)'s have full measure in the open interval (reciprocal of the level value is smooth there). To pass critical levels, \(P\) is a bounded increasing function, so its distributional derivative is a positive measure. The absolutely continuous derivative of \(P/\tau\) is strictly positive almost everywhere by (4), and its singular derivative is the nonnegative singular part of \(dP\) multiplied by \(1/\tau\). This proves strict increase between the two endpoints. More explicitly one may take one-sided interior traces at the endpoints; monotonicity of \(P\) ensures its endpoint values can only enlarge the resulting difference in \(P/\tau\). This also covers topology changes of intermediate levels. At either regular endpoint the endpoint energy is the affine single-layer quadratic form as asserted directly by the harmonic Dirichlet solution. Applying (4) to \(g(x)=d\cdot x\) gives a strict inequality for the two normalized quadratic forms in the common direction \(d\). This contradicts (2). Thus equal-divisor candidates coincide.

Each non-invariant antipodal pair of irreducible divisor components of \(K\) has equal multiplicity \(m_i\) on both components. An allocation to \(R(\zeta)\) chooses an integer between zero and \(m_i\) on the first component; the opposite multiplicity in that same factor is then fixed. An invariant component in \(K\) must have even multiplicity, half contributed by \(R\). Counting these possibilities proves the bound even when the invariant components are infinite in number. These are upper bounds on realizable assignments.

If \(D\) is centrally symmetric, its capacitary centroid is its symmetry center and \(\mu_D\) is invariant under \(x\mapsto-x\) there. Then \(K=R_D^2\) on \(N\). The square root normalized to one at zero is unique by the one-variable identity theorem on each line. The argument above therefore applies to any two centrally symmetric candidates. For two fixed noncongruent templates, failure of the single-frequency conclusion would give \(k_j\downarrow0\) and choices of poses, common directions and gains with coinciding \(J\). Remove translations, and take convergent subsequences of rigid orthogonal maps and common unit directions. Formula (1) for the limiting templates fixes their positive-at-zero square roots, and (2) fixes \(P d/c\) in the limiting common direction. Strict nesting has just been excluded, so the limiting posed templates coincide, contrary to noncongruence. ∎

The leading real-sphere odd coefficient was obtained in [the six-receiver direction calculation](recovering-an-unknown-plane-direction-from-six-intensities-and-a-capacitance-tensor.md). Here it is used in comparison with the complex null-cone limit and the strict normalized polarization order along a common electrostatic potential.
