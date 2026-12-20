# Local control by a single distant thin sound-soft solid at fixed frequency

## Statement

Fix \(k>0\). Use orthonormal coordinates with the prescribed direction \(d=-e_3\), so the only incident field in the physical experiment is \(p(x)=e^{-ikx_3}\) of coefficient one. Write \(R_0\) for the outgoing inverse of \(-\Delta-k^2\) with kernel \(\Phi(X)=e^{ik|X|}/(4\pi|X|)\). Write \(R_M\) for this inverse outside a compact smooth solid with Dirichlet boundary data zero and \(U_M\) for the total of the physical plane. For any fixed open ball \(B\) about the origin denote by \(H^{-1}_{\bar B}\) the subspace of \(H^{-1}(\mathbb R^3)\) supported in its closure.

Let \(u\mapsto I_u\) be a real affine family of complex entire-space regular Helmholtz solutions, on a compact finite-dimensional parameter ball. Given \(\epsilon>0\), a nonnegative integer \(m\), and any lower bound on \(L\), there are \(L\) above this bound and a continuous family of smooth embedded solid balls \(M_u\) such that
\[
 \begin{split}
 \overline M_u &\subset \{|x_3+L|<\epsilon\},\\
 \|U_{M_u}-I_u\|_{C^m(\bar B)}
  +\|R_{M_u}-R_0\|_{H^{-1}_{\bar B}\longrightarrow C^m(\bar B)}&<\epsilon .
 \end{split}                                                     \tag{1}
\]
The difference of inverses has a smooth kernel near the receiver ball. Its smallness includes the response to additional localized sources, as an operator statement. No such sources are present in the experiment. If all \(I_u\) are invariant under rotations about the third axis the entire construction can have that symmetry. In either case a central patch of the upper face can be taken flat and independent of \(u\), with radius exceeding any specified constant. Each \(M_u\) is an original connected obstacle with connected complete wall and connected exterior. The statement concerns compact observation sets. It gives no estimate on the diameter required and no equality of two complete far fields.

## Proof

All limits below can be taken uniformly in the indicated compact parameter ball. Increase the fixed receiver ball a little in the estimates whenever interior regularity will be used.

### 1. A flat screen exhausting the plane

Use \(X=(y,z)\in\mathbb R^2\times\mathbb R\) with the plane at \(z=0\). We first justify two local limits for the Dirichlet disk \(\{|y|\le R,z=0\}\) as \(R\to\infty\). The functions on its two sides have zero trace on the disk. They are identified with locally \(H^1\) functions across the disk.

Use the Fourier transform with kernel \(e^{-i\xi\cdot y}\), inverse factor \((2\pi)^{-2}\), and set \(\gamma=\sqrt{k^2-|\xi|^2}\) positive or positive imaginary. The single layer on the plane has multiplier \(i e^{i\gamma |z|}/(2\gamma)\), with \(S\) denoting its trace. This follows by solving the transformed ordinary equation with the derivative jump, first with positive absorption and then by the locally integrable limit. The following argument uses the planar screen energy form, compare Chandler-Wilde and Hewett, [Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens](https://arxiv.org/abs/1407.6863), Theorem 1.7. We give the estimates needed for the growing supports.

Use the Hilbert norm
\[
 \|\sigma\|_X^2=(2\pi)^{-2}\int |\widehat\sigma(\xi)|^2/|\gamma|\,d\xi .
\]
Here \(X\) as a norm subscript denotes the density space. It embeds in \(H^{-1/2}\). The form of \(S\) is bounded and its rotation by \(e^{-i\pi/4}\) has real part \(\|\sigma\|_X^2/(2\sqrt2)\) on the diagonal. Thus the equation with tests and densities in \(X_R=\overline{C_c^\infty(|y|<R)}^X\) is coercive. The form representation gives exactly the trace equation inside the disk. The resulting layer is outgoing, and its values depend continuously on \(X\) in \(H^1\) on fixed bounded boxes. Indeed on bounded frequencies use Cauchy-Schwarz with \(\int 1/|\gamma|<\infty\) there, and on high frequencies integrate the squared decaying exponential in \(z\) and use Plancherel for first derivatives as well. The trace-zero weak equation off the disk follows by approximation of its density in \(X_R\). Uniqueness follows by imaginary Green flux through an enclosing sphere, Rellich and continuation in the connected screen exterior.

First take arbitrary sources \(f\) in \(H^{-1}\) supported in a **fixed** compact box. The disk resolvent tends in operator norm locally in \(H^1\) to the two independent Dirichlet half-space resolvents. Here are details also for sources at the plane. Write the source as a sum of functions and first derivatives with \(L^2\) coefficients in a slightly larger box and norm bounded by \(C\|f\|_{H^{-1}}\), by the dual Sobolev representation and a cutoff. For smooth sources the whole-plane charge cancelling the trace of the free response by subtraction has transform
\[
          \widehat\sigma_\infty(\xi)
             =\int e^{i\gamma |z'|}\widehat f(\xi,z')\,dz' .
\]
It belongs to \(X\) with norm bounded by \(C\|f\|_{H^{-1}}\). On bounded frequencies the integrated coefficients are bounded by their \(L^1\) norms times a constant after integration by parts. On high frequencies the squared \(z'\)-norm of the exponential costs \(O(|\xi|^{-1})\), either derivative costs at most \(O(|\xi|)\), and the weight costs \(O(|\xi|^{-1})\). This proves the estimate by Plancherel and also extends the formula by smooth approximation, with first derivatives acting on the Lipschitz exponential. Subtraction of the layer is precisely reflection in each half-space, by the explicit kernel. For bounded \(H^{-1}\) sources the free outgoing volume potential is bounded into local \(H^1\), by the local fundamental-solution estimate (one can cut the kernel off outside all differences of the boxes, its Fourier transform is \(O((1+|\xi|)^{-2})\) by applying \(-\Delta-k^2\)).

Put \(P_z(y)=-2\partial_z\Phi(y,z)\) for \(z>0\). Its transform is \(e^{i\gamma z}\), and \(P_0=\delta_0\). Away from the source box the density is given by the corresponding integral with \(P_{|z'|}\) and is \(O((1+|y|)^{-2}\|f\|_{H^{-1}})\), also by differentiating this kernel once in the source away from the receiver. The estimate across \(z'=0\) uses weak first derivatives. The \(X\) norm of the tail after smooth spatial cutoff tends to zero uniformly, since
\(\|v\|_X\le C(\|v\|_{6/5}+\|v\|_2)\)
by Hausdorff-Young and local \(L^{3/2}\) integrability of \(1/|\gamma|\). The compact remaining distribution belongs to \(X_R\) if cut off strictly within the disk, by mollification and dominated convergence. Coercivity gives the disk density error bounded by a constant times this tail. This proves the asserted norm convergence.

Next consider the incoming plane \(e^{-ikz}\). Its trace is one. For the disk let \(S\sigma_R=1\) on the disk in the form sense, and subtract the associated layer from the plane. We claim convergence on fixed boxes up to the plane to
\[
                  e^{-ikz}-e^{ik|z|}.                              \tag{2}
\]
The screen equation is meaningful by a compact smooth extension of one. Its solution is not uniformly bounded in \(X\). Choose a radial cutoff \(\chi_R\), one up to \(R-2w\), zero from \(R-w\) on, where \(w=R^{1/4}\), with a fixed smooth nonincreasing rescaled transition. We have
\[
 \| S(-2ik\chi_R)-\chi_R\|_{X^*}\le C R^{5/8},
 \qquad \|\sigma_R+2ik\chi_R\|_X\le C R^{5/8}.                    \tag{3}
\]
For the first norm, integrate \(|k/\gamma-1|^2|\gamma||\widehat\chi_R|^2\) with Fourier normalization. Away from the singular circle the multiplier weight is bounded by \(C|\xi|^2\). Near it use the integrability of \(1/|\gamma|\) and \(|\widehat\chi_R|\le C_N R w^{1-N}\) there by \(N\) integrations by parts. Take \(N\ge7\). For the second estimate use coercivity and add an extension of \(1-\chi_R\) on the disk, cut off by \(R+w\), of \(H^1\) norm \(O((Rw)^{1/2})\), hence of this size in \(X^*\).

For observation in a fixed box above the plane use the bilinear pairing of \(S\sigma_R\) with \(P_z(x'-\cdot)\), \(x'\) the transverse receiver. The desired limiting value of the layer is \(e^{ikz}\), the integral of \(P_z\) in the oscillatory sense. Equivalently this is seen by integrating the explicit radial derivative kernel. Subtracting the desired value, we may multiply \(P_z\) in the difference by \(1-\chi(y/R)\) for a fixed smooth radial \(\chi\) equal to one up to \(1/2\) and zero from \(3/4\) on. Call this tail \(V_R\). The full pairing for \(z>0\) follows by the Fourier multipliers, or spatial convolution with the compact density and the decaying single layer. The compact discarded part gives zero difference by the disk equation.

Uniformly for bounded positive heights and bounded \(x'\),
\[
                         \|V_R\|_X\le C R^{-3/4}.                  \tag{4}
\]
Indeed split into smooth dyadic annuli of radius \(T\gtrsim R\). Each term has squared \(L^2\) norm \(O(T^{-2})\). Its Fourier transform for \(k/2<|\xi|<2k\) is \(O(T^{-1/2})\). In polar coordinates write the kernel as \(e^{ik|y|}\) times an amplitude with its first two angular derivatives \(O(T^{-2})\). The angular integral gains \(C T^{-1/2}\) by splitting off arcs of length \(T^{-1/2}\) at the two stationary points of the cosine phase and integrating by parts on the rest. The band \(||\xi|-k|<T^{-1}\) therefore costs \(O(T^{-3/2})\) in squared \(X\) norm. Outside it use the \(L^2\) estimate with multiplier \(O(\sqrt T)\). Summing the norms proves (4).

By (3) and (4) the pairing of \(S\sigma_R-\chi_R\) with \(V_R\) is \(O(R^{-1/8})\). That of \(\chi_R-1\) with \(V_R\) is \(O(R^{-1})\) by radial integration by parts, using the bounded total variation of the cutoffs and the \(O(r^{-1})\) radial amplitude with derivative \(O(r^{-2})\) after extracting \(e^{ikr}\) and including area. This proves local uniform convergence above the plane. The scattered term is even, so it also proves the lower-side limit. On each side the difference of totals has zero trace on all fixed planar patches for large \(R\) and solves the homogeneous equation. Odd reflection and interior estimates give convergence of all one-sided derivatives on compact sets, proving (2).

### 2. A small height modulation at large distance

Use \(z=x_3+L,\ y=x_\perp\), with \(L\) large. In these coordinates (2) is multiplied by \(e^{ikL}\). Choose a complex smooth function \(a\) compactly supported in a fixed annulus \(0<c<|v|<C\) in the transverse plane. Use bounded finite-dimensional families of such functions. Define
\[
 D(v)=\sqrt{1+|v|^2},\qquad
 h(y)=\frac{2}{L}\Re\{ a(y/L)e^{-ikL(1+D(y/L))}\}.
\]
In particular \(\|h\|_{C^j}=O_j(L^{-1})\) for fixed orders. We first calculate with a perturbed infinite plane and then use Step 1 at fixed \(L\). The outgoing corrections to the reflected wave in the plane calculation are defined using the Dirichlet half-space inverse on compact sources.

Flatten the graph by \((y,z)\mapsto(y,z+\psi(z)h(y))\) with a fixed smooth real cutoff \(\psi\) supported in \((-1,1)\) and equal to one near zero. The pulled-back weak operator is \(H_0+E_h\), where \(H_0=-\Delta-k^2\). For derivative matrix \(J\) of the change of variables the gradient matrix is \(\det J\,J^{-1}J^{-t}\), and the mass coefficient is \(-k^2\det J\). Thus \(E_h\) is supported in a strip patch \(P_L=\{cL<|y|<CL,\ |z|<1\}\). Applied to a field, it is a sum of functions and first derivatives of functions supported there with total coefficient \(L^2\) norms bounded by
\[
           C_1 L^{-1}\|u\|_{H^1(P_L)} .
\]
After subtracting its first variation \(E'_0[h]\), the same holds with \(C_1 L^{-2}\). These weak formulas apply separately on both sides, with zero-trace tests at the plane. Coefficients under the divergence are extended by zero. The constant does not depend on the patch area.

Denote the reflected Dirichlet inverse by \(T\). It maps such strip sources into \(H^1\) in the whole strip with a uniform bound by the coefficient norms. In fact the upper-side transverse multiplier kernel is
\[
 \frac{i}{2\gamma}
        (e^{i\gamma|z-z'|}-e^{i\gamma(z+z')}),\qquad z,z'>0 .
\]
In \(0<z,z'<1\) at bounded frequencies the difference removes the edge singularity. Up to one output and one input derivative are bounded there as well, allowing the bounded identity from the mixed derivative at the diagonal. At high frequencies the non-delta terms with a total of \(j\le2\) derivatives are bounded by
\(C|\xi|^{j-1}e^{-c_1|\xi||z-z'|}\), so integration in either variable gives a uniform bound. The lower side follows by reflection. From the patch to a fixed enlarged receiver ball near \(z=L\) the map is uniformly bounded into any fixed \(C^m\), by the image kernels with derivatives bounded by \(C_m/L\) and patch volume \(O(L^2)\). The reverse map from sources in \(H^{-1}_{\bar B}\) into patch \(H^1\) is likewise bounded, using a cutoff for the source pairing in a slightly larger ball.

With \(u_0=e^{ikL}(e^{-ikz}-e^{ik|z|})\), solve \(u=u_0-TE_h u\) first on the patch by a convergent Neumann series and then at the receiver. Here the norm of \(u_0\) on the patch is \(O(L)\). The output equals \(u_0-TE'_0[h]u_0\) up to \(O(L^{-1})\) in any fixed receiver norm. For a localized source in place of the plane the base patch norm is only \(O(1)\), and the reflected image is \(O(L^{-1})\) back at the receiver, so the perturbed inverse differs there from \(R_0\) by \(O(L^{-1})\) in the stated operator norm.

At the receiver the linear term for the plane is the upper half-space Poisson integral of \(2ik e^{ikL}h\). Indeed differentiate the flattening identity for the smooth local unperturbed solution: \(E'_0[h]u_0+H_0(\psi h\partial_z u_0)=0\) in each open half-space. Subtract \(\psi h\partial_z u_0\) from the pulled-back linear correction. The result is outgoing, has equation zero in the half-space and upper boundary data \(-h\partial_z u_0(0+)=2ik e^{ikL}h\). The Poisson formula follows by the half-space kernel above and uniqueness by odd reflection of the zero-trace difference. The subtracted term vanishes at the receiver.

Using \(P_z=-2\partial_z\Phi\), substitute \(y=Lv\) in this Poisson integral. On the annulus,
\[
 |(x_\perp-Lv,L+x_3)|=L D(v)+\omega(v)\cdot x+O(L^{-1}),\qquad
                    \omega(v)=(-v,1)/D(v).
\]
The expansion holds with all fixed receiver derivatives. The conjugate part of the real height produces the phase \(2kL(1+D(v))\) with no stationary point on this support, so its integral is \(O(L^{-1})\) by integration by parts. The other part gives the following total near the original origin:
\[
          p(x)- e^{2ikL} e^{ikx_3}
          +\frac{k^2}{\pi}\int
                \frac{a(v)}{D(v)^2} e^{ik\omega(v)\cdot x}\,dv
          +O(L^{-1}).                                             \tag{5}
\]
The coefficient follows from the leading Poisson amplitude
\(-ik/(2\pi L D(v)^2)\), the factor \(2ik\), the height amplitude \(1/L\) and area factor \(L^2\).

### 3. Choosing the controls and returning to finite smooth solids

Take \(L\) along positive multiples of \(\pi/k\). The integral term in (5), with arbitrary complex \(a\) in the fixed open annulus, is dense in restrictions of regular entire-space Helmholtz solutions on each fixed ball in every finite \(C^m\) norm. Indeed a continuous complex functional on that norm annihilating these integrals annihilates the plane at each \(\omega(v)\) by testing. Its evaluation on plane waves is analytic in the direction, hence zero on the whole sphere. Integrating against the spherical harmonics yields every regular spherical mode by the plane expansion. Their partial sums for an entire-space solution converge on the ball in the required norm: expand on a larger sphere of nonresonant radius, approximate its smooth trace by partial sums and solve the interior Dirichlet problem. Hahn-Banach proves the claim. If the target is axial, average \(a\) by rotations. Apply this to the constant and the finitely many linear coefficients of \(I_u-p+e^{ikx_3}\), with sufficiently small errors for the parameter ball. We get a real affine family \(a_u\). Choose a sufficiently large finite \(L\), so both the height and the two approximation errors have strict margins.

For this fixed \(L\), take the finite disk of Step 1 with \(R>2CL\), applying exactly the same diffeomorphism. On the fixed patch the disk inverse \(T_R\) converges in the operator norms needed for \(T_R E_h\) by Step 1. The same holds between the patch and receiver, using interior regularity off the source for the receiver and for the difference of the two inverses. The disk total for the plane converges on the patch by (2). Since \(\|TE_h\|\) on patch \(H^1\) is less than \(1/2\) for large \(L\), the perturbed disk construction converges uniformly in the parameters by the same inverse series. The weak perturbation is supported strictly over the disk. Pulling back changes no source at the receiver or incident and radiation conditions at infinity. This proves both approximations with strict margins for one sufficiently large finite perturbed disk.

For clarity we justify replacing the screen by a smooth solid and keeping the source norm. Use thin smooth rotational solid balls containing the closed disk in their interiors, in neighborhoods of the disk shrinking to it, flat on the upper side at \(z=\delta\) on \(|y|<R/2\), with \(\delta\downarrow0\). For example revolve two horizontal segments at heights \(\pm\delta\) from the axis to radius \(R+\delta\) joined by a smooth outward turn of size \(O(\delta)\), obtained by turning the tangent through \(\pi\) with a symmetric positive smooth curvature bump flat at the endpoints and rescaling to vertical span \(2\delta\). Apply the flattening diffeomorphism from the flat to the perturbed geometry.

Here are details of convergence at fixed finite \(R,L\). On a large enclosing ball use \(H^1\) fields extended by zero through the solids with the exact outgoing sphere Dirichlet-to-Neumann condition on the outer sphere, using the incident-wave load there for the total. For a screen the corresponding closed space consists of functions of zero trace on the screen. After pullback, the spaces for the thick solids converge to the disk space in the following two senses. Weak limits have trace zero since the flat disk lies in every solid. Conversely functions vanishing near the disk are dense in that space. First truncate to bounded functions by truncating real and imaginary parts. A logarithmic cutoff near the boundary circle costs arbitrarily little in \(H^1\) for bounded functions: between distances \(\rho^2\) and \(\rho\) the gradient is \(1/(r|\log\rho|)\), with tube volume element bounded by \(C r\,dr\) after angular integration. Away from this circle use a partition and the ordinary zero-trace approximation in the two flat half-balls. The approximants belong to the thick spaces for small thickness.

The weak forms have a common Gårding inequality modulo the compact \(L^2\) norm. Indeed the metric coefficients are uniformly positive and bounded and the negative outgoing sphere map has nonnegative real part. The latter also follows from spherical harmonics: \(|h_l^{(1)}(t)|^2\) is \(t^{-2}\) times a polynomial in \(t^{-2}\) with positive coefficients for \(t>0\), by the finite Hankel formula (the coefficient of \(t^{-2j}\) in that polynomial is \((l+j)!(2j)!/((l-j)!(j!)^2 4^j)\)). Equivalently one can use the usual exterior sphere trace inequality. The zero-load limit problem has uniqueness by the imaginary flux and connected exterior, and existence follows from the coercive shift and compactness. For parameters converging in the compact ball the pulled-back forms converge in operator norm. Unbounded inverse norms would give normalized solutions with vanishing residuals, weakly converging along a subsequence to a solution of the homogeneous screen problem by the two space properties. Strong \(L^2\) convergence to zero then contradicts the inequality. Thus the inverses are uniformly bounded. The same weak limit argument with the actual load gives local convergence, smooth on fixed receiver sets by interior regularity.

For norm convergence in (1), take any sequence of unit-bounded sources and extract a weakly converging subsequence in \(H^{-1}_{\bar B}\). The thick and limiting screen solutions with these same varying sources have identical weak limits by the test approximation. Their difference solves the homogeneous equation near the enlarged receiver set, so compactness and interior estimates give convergence to zero in \(C^m(\bar B)\). This also proves uniformity over the parameters by subsequences. Continuity for fixed thickness follows by the continuous pulled-back forms and invertibility. The same local argument or reciprocity and the free singularity subtraction gives smoothness of the difference kernel. With sufficiently small positive thickness the solids meet (1), including the height and flat-patch requirements. Rotational invariance, when selected, was preserved at each step.
