# The opposite side of a connected toroidal scatterer supplies a radial incident channel

**Scope.** Author-side analysis of an integrated material at the original single unit plane. Sweeping a bounded planar Jordan material, including a multi-lobed material with a fixed positive-width passage between its lobes, gives one solid torus with connected smooth boundary and connected full exterior. The entire connected meridian is solved as one scattering problem. The unrestricted CB problem remains OPEN and NOT_LEAN_FORMALIZED.

Rotate the prescribed direction to the \(z\)-axis and retain the prescribed \(k>0\). Write \(s=(x,z)\). For a fixed smooth bounded planar Jordan material \(P\), form
\[
 P_R=\{((R+x)\cos\phi,(R+x)\sin\phi,z):(x,z)\in P,\ \phi\in[0,2\pi)\}.
\]
Take \(R\) large enough that the material stays off the axis. Write \(u_{P,R}\) for the exact three-dimensional axial total field in these meridian coordinates. The only physical illumination is \(p_z=e^{ikz}\). In the planar problem write \(u_P^z,u_P^x\) for the actual two-dimensional outgoing Dirichlet total fields with incident waves \(p_z\) and \(p_x=e^{ikx}\). Normalize the planar scattered asymptotic for \(u_P^z\) by
\[
     u_P^z(r\alpha)-p_z(r\alpha)
        =\frac{e^{i(kr+\pi/4)}}{\sqrt{8\pi k r}}\,
          f_P(\alpha;e_z)+O(r^{-3/2}),\qquad m_P=f_P(-e_x;e_z).
\]
Then on every compact subset of the planar exterior of \(P\),
\[
 u_{P,R}(s)=u_P^z(s)+
 \frac{e^{i(2kR-\pi/4)}}{4\sqrt{\pi kR}}\,m_P\, u_P^x(s)+O(R^{-1}).       \tag{1}
\]
The error is uniform for meridians in a sufficiently small \(C^2\) neighborhood of a fixed smooth parametrized meridian and compacts a positive distance from all those walls. The second planar incident wave in (1) is the calculated return of the original experiment.

## Consequences for an integrated feedback construction

Let \(P,Q\) be two distinct fixed smooth Jordan materials in the meridian. Allow the two complete meridians at radius \(R\) to be arbitrary small smooth \(C^2\) deformations of these templates, of combined \(C^2\) size \(\delta_R\) in fixed parametrizations.

1. If \(\delta_R\to0\) and their actual closed three-dimensional rings have equal original FF4 along \(R\to\infty\), then \(f_P(\cdot;e_z)=f_Q(\cdot;e_z)\) as complete planar far fields. In particular they have a common \(m=m_P=m_Q\).
2. If also \(\delta_R=o(R^{-1/2})\) and \(m\ne0\), then \(u_P^x=u_Q^x\) in the unbounded planar common fluid. Every nonempty bounded comparison chamber of either side then has **at least four independent real Dirichlet eigenfunctions at \(k^2\)**. This excludes the isolated meridional doublet and all eigenspaces of dimension at most three from such a construction, even if the complete planar axial response were matched already.
3. More quantitatively, if the two limiting meridians match the planar \(p_z\) wave with \(m\ne0\) and their planar \(p_x\) patterns differ, there are \(c,\epsilon,R_0>0\) such that any equal-data three-dimensional pair in this construction with \(\delta_R<\epsilon,\ R>R_0\) must have \(\delta_R\ge cR^{-1/2}\). This includes all changes of integrated lobes and connecting walls measured in the indicated norm.

At any fixed point of the unbounded common planar exterior a compact path to a region above both materials stays inside the corresponding unbounded common meridian exterior for the sufficiently close deformations and sufficiently large \(R\). Above both materials it continues vertically to spatial infinity. Thus Rellich and continuation for actual equal three-dimensional columns imply equality at this point. Taking the limit in (1) gives the first assertion. The planar fields, their far coefficients and their evaluations away from the walls depend locally Lipschitz-continuously on small \(C^2\) meridian perturbations. This follows also from the integral kernels used below. At any such point the two axial planar terms therefore differ by \(O(\delta_R)\) once their template values agree. Multiply the difference of (1) by \(\sqrt R\,e^{-i(2kR-\pi/4)}\). If \(\delta_R=o(R^{-1/2})\), one obtains \(m(u_P^x-u_Q^x)=0\). When the latter planar difference is nonzero at one fixed point, continuity bounds its perturbed return coefficient away from zero. The unscaled difference there is consequently bounded below by \(c'R^{-1/2}-C\delta_R-CR^{-1}\), giving the third assertion.

For the chamber assertion let \(E\) be the unbounded planar common exterior and take any nonempty bounded component \(W\) of the own exterior of one side with \(\bar E\) removed. At every boundary point of \(W\), each of that side's two matched planar fields has zero trace from its own wall or by the other wall's zero trace approached through \(E\). Their real and imaginary parts restricted to \(W\) belong to \(H^1_0(W)\). Indeed they are continuous with zero boundary values and have bounded gradients on the bounded own fluid up to its smooth wall; truncating a real value at levels \(\pm\varepsilon\) and then approximating the compactly supported truncation proves the trace assertion even at nonsmooth comparison edges. The four restrictions solve the weak Dirichlet eigenproblem. A real dependence would extend across the connected complete planar own exterior and at infinity would force the corresponding real combination of \(\cos(kz),\sin(kz),\cos(kx),\sin(kx)\) to be \(O(r^{-1/2})\). Its squared mean on expanding disks has a positive limit for all nonzero coefficients, by the distinct Fourier frequencies. The four restrictions are independent. Distinct regular open materials have at least one nonempty chamber on a suitable side, since an open point of one material outside the other is separated from \(\bar E\).

## The ring layer and its stationary point

Use the three-dimensional outgoing kernel \(e^{ikr}/(4\pi r)\). Let \(s'=(x',z')\), \(\rho=R+x,\ \rho'=R+x'\), \(b=\sqrt{\rho\rho'}\), \(\delta=|s-s'|\). Integrating over the source azimuth **with the physical surface Jacobian** gives the single-layer kernel per unit meridian arclength
\[
 K_R(s,s')=\frac{\rho'}{4\pi}\int_{-\pi}^{\pi}
       \frac{e^{ikD(\phi)}}{D(\phi)}\,d\phi,\qquad
 D(\phi)=\sqrt{\delta^2+4b^2\sin^2(\phi/2)}.                           \tag{2}
\]
This is the axisymmetric Fourier component of the full three-dimensional Green function. [Conway and Cohl, *Exact Fourier expansion in cylindrical coordinates for the three-dimensional Helmholtz Green function*](https://arxiv.org/abs/0910.1193)

Choose a smooth fixed cutoff about \(\phi=\pi\) on the circle, equal to one on a smaller neighborhood, supported away from zero, and even about \(\pi\). On that support the scaled phase \(D(\phi)/R\) is uniformly smooth in \(\phi,s,s'\) with a single nondegenerate stationary point. There
\[
 D_\pi=\sqrt{(2R+x+x')^2+(z-z')^2}, \qquad D''(\pi)=-b^2/D_\pi.
\]
One-dimensional stationary phase gives its contribution
\[
 \frac{\rho'}{4\pi D_\pi}e^{ikD_\pi-i\pi/4}
       \sqrt{\frac{2\pi D_\pi}{k b^2}}
 =\frac{e^{i(2kR-\pi/4)}}{4\sqrt{\pi kR}}\,
       e^{ikx}e^{ikx'}+O(R^{-3/2}).                                   \tag{3}
\]
The stationary-phase error before the final elementary expansion is also \(O(R^{-3/2})\), including one source derivative. For the latter one may differentiate the integrand first: differentiating the unscaled phase introduces a bounded smooth factor, since each source derivative of \(D\) and its angular derivatives are bounded on this fixed support. Its value at the fixed critical point is the differentiated leading phase. The two representations of \(\pi\) at the endpoints of the displayed integral count one point on the circle.

For the complementary cutoff make the substitution \(q=2b\sin(\phi/2)\) on the positive half. It gives
\[
 \frac{\rho'}{2\pi b}\int_0^\infty
     \frac{e^{ik\sqrt{\delta^2+q^2}}}{\sqrt{\delta^2+q^2}}\ a(q/b)\,dq .
\]
The fixed smooth \(a\) is compactly supported in \([0,2)\), and \(a(t)=(1-t^2/4)^{-1/2}\) near zero. Replacing \(a\) by one gives exactly \((\rho'/b)G_2(\delta)\), where \(G_2=(i/4)H_0^{(1)}(k\delta)\) is the outgoing planar kernel. This follows by integrating the three-dimensional kernel along a straight source line, or by the substitution \(q=\delta\sinh t\) in the Hankel integral. [NIST DLMF §10.9](https://dlmf.nist.gov/10.9)

The replacement error is \(O(R^{-1})\) uniformly for bounded \(\delta>0\), including its first \(\delta,b\) derivatives. Here are estimates at the logarithmic diagonal. Put \(g(q)=a(q/b)-1\) and \(D=\sqrt{\delta^2+q^2}\). On \(0\le q\le1\), \(g=O(q^2/b^2)\); both the integral error and its \(\delta\)-derivative are \(O(b^{-2})\) there. For the derivative use \(\delta q^2(D^{-2}+D^{-3})\), whose integral is bounded uniformly for bounded \(\delta>0\). On \(q\ge1\), integration by parts has boundary multiplier \(g/(ikq)\), since \(\partial_qD=q/D\). The boundary at 1 is \(O(b^{-2})\), and the integral of \(|g'|/q+|g|/q^2\) is \(O(b^{-1})\), using \(a(t)-1=O(t^2)\), \(a'(t)=O(t)\) near zero and the constant tail \(g=-1\). The same bound after \(\delta\)-differentiation follows on this integrated formula from bounded \(\partial_\delta D\). For \(\partial_b g\), direct absolute integration against \(D^{-1}\) gives \(O(b^{-1})\) by scaling and \(a'(t)=O(t)\). All prefactors and their source derivatives are uniformly bounded.

Finally \(\rho'/b-1=O(|x-x'|/R)\), and its first source derivative is \(O(R^{-1})\). The near-diagonal planar logarithm and its \(O(1/\delta)\) first derivative therefore give an integrable error bounded by \(C(1+|\log\delta|)/R\) after a source derivative. The physical source-normal double layer per unit meridian arclength equals \(\partial_{n'}K_R-(n'_x/\rho')K_R\), because differentiating the Jacobian in (2) must be corrected. This last term is within the same \(O(R^{-1})(1+|\log\delta|)\) integrable remainder. The leading opposite-side term in the double layer is thus (3) times \(ik n'_x\). All diagonal estimates integrate uniformly in a fixed small \(C^2\) neighborhood of a smooth embedded meridian.

## The complete physical response

Use the combined potential with kernel \(\partial_{n'}G-i\lambda G\), \(\lambda>0\), outward normal from the material. The exterior trace operator for the planar wall is \(A_P=I/2+K_{2,P}-i\lambda S_{2,P}\). Its usual exterior uniqueness and interior impedance argument give invertibility on continuous boundary densities for the smooth closed curve. The planar densities satisfy \(A_P\sigma_P^\nu=-p_\nu|_{\partial P}\), \(\nu=z,x\). Formula (2) is the exact three-dimensional equation for an invariant density, and axial symmetry plus exterior uniqueness identifies the resulting full physical total field. The estimates above give the complete boundary operator, in \(C(\partial P)\to C(\partial P)\) norm,
\[
 A_{P,R}=A_P+\gamma_R p_x|_{\partial P}\otimes \ell_P+O(R^{-1}),\qquad
 \gamma_R=\frac{e^{i(2kR-\pi/4)}}{4\sqrt{\pi kR}},
\]
\[
            \ell_P(\sigma)=\int_{\partial P}
                (ik n'_x-i\lambda)e^{ikx'}\sigma(s')\,ds'.
\]
The planar far-field representation gives \(\ell_P(\sigma_P^z)=f_P(-e_x;e_z)=m_P\) in the normalization stated above. A Neumann expansion of the *full* inverse yields
\[
         \sigma_{P,R}=\sigma_P^z+\gamma_R m_P\sigma_P^x+O(R^{-1}).
\]
Apply the same kernel expansion on a separated exterior compact. The density correction contributes \(\gamma_Rm_P(u_P^x-p_x)\) and the direct opposite-side evaluation contributes \(\gamma_Rm_P p_x\), proving (1). This inversion includes every repeated interaction between the lobes of \(P\).

For the uniform shape-dependence used above, pull the arclength kernels back to a fixed smooth parametrization. In the single layer the ratio of chord lengths of two nearby \(C^2\) embeddings differs from one by \(O(\|\Delta P\|_{C^2})\) uniformly near the diagonal. In the double layer the normal numerator has a quadratic Taylor cancellation \(n(s')\cdot(\gamma(s)-\gamma(s'))=O(|s-s'|^2)\), and the corresponding difference after that cancellation is \(O(\|\Delta P\|_{C^2}|s-s'|^2)\). Away from the diagonal the kernels and all required loads are smooth. These bounds, arclength-jacobian continuity and uniform logarithmic integrability give local operator Lipschitz continuity and locally uniformly bounded inverse. Evaluation on separated compacts and the far coefficient integral have the same stability.

## What the archived designs already establish

The frozen C095 proof \(\mathtt{aad2488611d5e0b451474284eecbd49bc3db2687}\), Module III equation (2.3), bounds the full ring-kernel error by \(O(R^{-1/2})\). The all-active paired-donor attempt \(\mathtt{cc2862d0d09b7213c8e32018fc3326c47b605ba3}\), §§2–5, retains full feedback for separated units but finds an order-one incident deficit. Its round-tube test finds a nonvanishing Fourier mode on the prospective outer circle in the limiting planar disk field. The finite-curvature study \(\mathtt{76e6be300e4265448129627f7febeb443a73cd20}\), §§2–7, makes an exact meridional doublet and then finds a positive gap in the actual source for its chosen finite torus. The positive-width tree and blind-neck study \(\mathtt{434a12fee051b964a438f1abf4d86901011406df}\), §§1–6, exhibits the nonzero separator and full entrance coupling of its proposed connected material. Here the planar problem already includes an entire connected feedback region, and (3) resolves the leading physical return that the earlier \(O(R^{-1/2})\) estimate absorbs.

The calculation leaves \(m=0\), higher-multiplicity planar chambers and sufficiently large parameter retuning as genuine alternatives. No exact legal pair at a finite radius has been constructed.
