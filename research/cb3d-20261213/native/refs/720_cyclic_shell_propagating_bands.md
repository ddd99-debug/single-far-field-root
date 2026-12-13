# Circulation of the actual field forces propagating branches on the cyclic cover of a comparison shell

## Statement

Use the original three-dimensional sound-soft problem with a single prescribed unit plane at any \(k>0,d\in S^2\), full complex FF4, and the original connected smooth solids, complete connected walls and connected own exteriors of arbitrary topology. Suppose \(\bar A\Subset B\) is a distinct equal-data pair and \(W=B\setminus\bar A\). Write \(U=U_A|_W\), \(J=\operatorname{Im}(\bar U\nabla U)\). Then either \(U\) has a zero in \(W\), or the following assertions all hold on the original shell.

Let \(m\) be the positive generator of the winding numbers of \(U\) on \(W\), \(M=\int_W|U|^2\), and \(P=\int_W |J|^2/|U|^2\). Then \(m\ge1,\ P>0\). Take the connected infinite cyclic cover for the primitive winding character, with Dirichlet condition on the lift of the two complete walls. At the original physical energy \(k^2\) the spectrum on this cover has two oppositely propagating branches. More precisely, with Floquet multiplier \(e^{2\pi it}\) per deck generator, there are real analytic Dirichlet eigenvalue branches of the bounded-cell problem
\[
        \lambda_\pm(t)=k^2\pm v t+O(t^2),\qquad v\ge {2P\over mM}>0 .
\]
The absolutely continuous spectrum on the cyclic cover contains an open interval about \(k^2\), with multiplicity at least two for almost every energy there. For every \(t\notin\mathbb Z\) the twisted problem has at least \(2m\) eigenvalues strictly below \(k^2\). At \(t\in\mathbb Z\) it has at least \(2m-1\) strictly below and \(2m+1\) at or below. Uniformly in \(t\),
\[
       \lambda_1(t)\le k^2-
          \left(1-{\operatorname{dist}(t,\mathbb Z)^2\over m^2}\right){P\over M}.
\]

The same nonzero shell current is visible in an exact first variation of the true exterior scattering problems. Write \(\eta\) for any real smooth closed one-form on a neighborhood of \(\bar W\) representing \(1/m\) times the phase periods on \(W\). Extend it, without changing it near \(\bar W\), to a smooth compact real vector potential \(a\) on \(\mathbb R^3\) using the Euclidean metric. Thus its curl is supported outside the comparison shell. For each body take the mathematical auxiliary exterior operator \((-i\nabla+t a)^2\), retaining the Dirichlet walls, the same plane, and the usual free radiation at infinity. Let \(D=\partial_t(F_A-F_B)|_{t=0}\) denote its angular column derivative, and \(F\) the actual common zero-field measured column. In the convention \(s(r\omega)=e^{ikr}F(\omega)/(4\pi r)+O(r^{-2})\),
\[
              D(d)-{ik\over8\pi^2}\int_{S^2}D\,\bar F
                         =-{2P\over m}.
\]
In particular the purely topological flux perturbation on \(W\) splits the exterior columns at linear order for every such smooth extension. The original measurement is only the unperturbed plane and its ordinary far field.

The twisted eigenvalue counts and the uniform bound on \(\lambda_1(t)\) apply more generally on each bounded connected component \(V\) of \(\{U_C\ne0\}\) in the own exterior of a single true original body \(C\). Here the flat bundle with the stated winding holonomy and its Friedrichs Dirichlet form are used directly on \(V\). This last claim does not require a bounded representative of its cohomology character near irregular nodal boundaries.

## Proof

**Physical fields and winding.** Rellich and exterior uniqueness give equality outside \(B\), zero traces at both walls, and the physical conormal from \(B\) at the outer wall. The shell is connected. A path from any shell point to infinity in the connected own exterior of \(A\) meets the connected inner collar of \(\partial B\) before its first exit from \(B\). In the zero-free case the shell itself is a bounded nonzero component of \(U_A\) in its own fluid. The same local arguments below apply on any bounded component \(V\) specified in the statement. Write \(\rho=|U|\) there. Its boundary values are zero, including where the component approaches the true material. Smooth physical boundary regularity gives bounded \(U,\nabla U\) on the compact part of the closed fluid in question. The current satisfies \(\operatorname{div}J=0\), with \(|J|\le\rho|\nabla U|\). Its phase one-form \(\omega=\operatorname{Im}(dU/U)\) is closed and has periods in \(2\pi\mathbb Z\).

If all periods vanished, a real smooth phase \(\varphi\) would give \(J=\rho^2\nabla\varphi\). Test the divergence by \(\chi_\epsilon(\rho)\arctan\varphi\), where \(\chi\) rises from zero to one on \([\epsilon,2\epsilon]\), with slope at most \(2/\epsilon\). The cutoff error is bounded by a constant times \(\int_{\epsilon<\rho<2\epsilon}|\nabla U|^2\), which tends to zero. The test is supported compactly in \(V\) since the boundary values are zero. The limit of the main term gives \(\int\rho^2|\nabla\varphi|^2/(1+\varphi^2)=0\). A constant phase on an open fluid region would make a real quadrature vanish throughout the connected own exterior by interior unique continuation, contradicting \(U=e^{ikd\cdot x}+O(1/|x|)\) on rays of arbitrarily chosen fixed \(d\cdot x\) going transversely to infinity. Thus \(P>0\), the winding subgroup is \(m\mathbb Z\) with \(m>0\), and the covering criterion gives a smooth circle-valued \(\tau\) such that \(U=\rho e^{im\tau}\) and \(m\,d\tau=\omega\). The periods of \(d\tau/(2\pi)\) generate \(\mathbb Z\).

**All twists.** In \(V\) the amplitude and current equations are
\[
  \Delta\rho+k^2\rho=m^2\rho|\nabla\tau|^2,\qquad
                  \operatorname{div}(\rho^2\nabla\tau)=0 .
\]
Testing the latter against \(\chi_\epsilon(\rho)b(\tau)\) for all smooth periodic \(b\) and taking the same cutoff limit shows that the pushforward under \(\tau\) of \(\rho^2|\nabla\tau|^2dx\) is \(c\,ds\) on the circle, \(2\pi c=P/m^2>0\). On the winding cover lift \(\tau\) to a real function with deck increment \(2\pi\). For any smooth \(f(s+2\pi)=e^{2\pi it}f(s)\), let \(u_f=\rho f(\tau)\) be a section of the flat character bundle. Its norm and the norm of its covariant gradient descend. The bound \(|u_f|\le C\rho,\ |\nabla u_f|\le C|\nabla U|\) and the same amplitude cutoff approximate it in the twisted Dirichlet form by compactly supported sections (then smooth locally in a finite trivializing cover). Indeed the extra gradient cost is bounded by \(C\int_{\epsilon<\rho<2\epsilon}|\nabla U|^2\). In a parallel local frame
\[
 |\nabla u_f|^2=\nabla\rho\cdot\nabla(\rho |f|^2)
                        +\rho^2|f'|^2|\nabla\tau|^2 .
\]
Here \(|f|^2\) is single valued. Test the amplitude equation against \(\chi_\epsilon(\rho)\rho|f|^2\) and remove the cutoff. The exact twisted form difference is
\[
   \int_V(|\nabla u_f|^2-k^2|u_f|^2)
                 =c\int_0^{2\pi}(|f'|^2-m^2|f|^2)\,ds .
\]
The map from the selected trigonometric-polynomial spaces to sections is injective by the positive Haar pushforward. Use the span of \(e^{i(\ell+t)s}\), \(\ell\in\mathbb Z\), with \(|\ell+t|<m\) or \(\le m\). The variational principle gives the two stated counts. Compactness of the twisted form embedding on a bounded possibly irregular \(V\) follows directly: the moduli of a bounded form sequence have bounded ordinary \(H^1_0(V)\) norms by the pointwise diamagnetic inequality; their zero extensions have bounded \(L^6\) norms by Euclidean Sobolev. On each compact subset, diagonal Rellich in finitely many smooth flat frames gives a subsequence converging in local \(L^2\). The \(L^2\) tails of the sections have norm squared at most \(C|V\setminus K|^{2/3}\) as compact sets \(K\) exhaust \(V\). This gives global compactness. For the nearest-integer frequency \(|\ell+t|=\operatorname{dist}(t,\mathbb Z)\), \(\|u_f\|^2=\int\rho^2=M\). This gives the displayed upper bound.

**Smooth shell and opposite nonzero group velocities.** For the zero-free \(W\), collar extension and smooth de Rham representation on the compact manifold with boundary furnish a smooth real closed \(\eta\) on a larger neighborhood representing \([d\tau]\) on \(W\). One can push the neighborhood into the interior using collars and pull back a smooth representative there. Consequently \(d\tau-\eta=dh\) for a real smooth \(h\) in \(W\). Although \(h\) need not be bounded at the wall, \(\rho|\nabla h|\in L^2\). Testing \(\operatorname{div}J=0\) by \(\chi_\epsilon(\rho)\max(-L,\min(L,h))\), letting \(\epsilon\) go to zero first and then \(L\) to infinity, yields \(\int_W J\cdot\nabla h=0\) by the preceding cutoff estimate and Cauchy–Schwarz. Therefore
\[
                   \int_W J\cdot\eta=\int_W J\cdot d\tau=P/m .
\]

On the cyclic cover an integral of the pullback of \(\eta\) has deck increment \(2\pi\). Gauge multiplication by the exponential of \(it\) times this primitive identifies the character-\(t\) form with the ordinary common-domain Dirichlet family \(H_t=(-i\nabla+t\eta)^2\) on \(W\). This family has compact resolvent and real analytic finite-dimensional reduction at the isolated eigenvalue \(k^2\) of \(H_0\). In detail the forms are polynomial with common domain and bounded coefficients, so local resolvents, the isolated cluster's contour projection and an analytic orthonormal identification along real \(t\) are available by convergent perturbation and Gram normalization. The compressed matrix is Hermitian analytic in one real parameter. Rellich's analytic eigenvalue theorem gives analytic eigenbranches, with slopes the eigenvalues of the compressed form derivative at zero (differentiate the projected eigenvalue equations). For a normalized eigenstate \(u\) its diagonal value is \(2\int\eta\cdot\operatorname{Im}(\bar u\nabla u)\). At \(u=U/\sqrt M\) this is \(2P/(mM)>0\). Conjugation fixes the zero-parameter eigenspace and negates that derivative form, so its maximal and minimal eigenvalues are opposite, of magnitudes at least this value. This proves the two branches.

For the cyclic cover, Fourier series in the deck index on a measurable fundamental domain are a unitary map onto the direct integral of the character spaces. Applied first to compactly supported smooth functions and their weak gradients this intertwines the Dirichlet forms. Conversely smooth character packets in local trivializations and finite Fourier approximations in the deck variable give the form closure, or use periodization of compactly supported tests in an evenly covered cover of the base. Thus the cover Dirichlet Laplacian is the direct integral of the \(H_t\), \(t\) modulo one. On two eigenbundle branches in a sufficiently small interval centered at zero the corresponding eigenvalues have nonzero opposite derivatives. Restrict in their direct-integral coordinates to these eigenprojections and change variable from \(t\) to energy on each branch. This yields two absolutely continuous spectral contributions on their common open image about \(k^2\), independent away from their single crossing at \(t=0\).

**Exterior splitting.** Extend \(\eta\) by multiplying its neighborhood representative by a smooth cutoff equal to one near the closed shell. Around \(t=0\) both exterior Dirichlet problems for this compactly supported smooth vector potential and the unchanged input are differentiable. Indeed truncate at a sphere beyond the obstacles and the support, impose the exact outgoing Dirichlet-to-Neumann condition for the scattered field, and use the bounded inverse at zero plus a first-order operator perturbation on the bounded fluid. For either body let \(V=\partial_t U_t|_0\); it is outgoing with zero wall values and satisfies
\[
       (\Delta+k^2)V=-i(2a\cdot\nabla U_D+(\operatorname{div}a)U_D).
\]
Multiply by \(\bar U_D\) and use Green on the fluid inside a large sphere. Both Dirichlet traces at the wall vanish. In the resulting volume integral the real-gradient part is \(-i\int\operatorname{div}(a|U_D|^2)=0\), so the surface flux is \(2\int a\cdot J_D\). On this enclosing sphere pairing the outgoing \(V\) with \(\bar p\) gives exactly \(-\dot F_D(d)\) by the exterior Green representation for the FF4 coefficient. Pairing with the conjugate scattered wave gives \(ik/(8\pi^2)\int_{S^2}\dot F_D\bar F_D\) on passing to infinity by the outgoing asymptotics. Subtract the two identities. The fields agree in the complete exterior of \(B\); only the shell contribution from \(A\) remains. The resulting coefficient is \(-2\int_W a\cdot J=-2P/m\), as claimed.

The phase-cutoff and untwisted circle form are also derived in the native 42-schwarz record. The arguments above use the bounded-shell topology to pass to a smooth flat flux, the entire winding-character family, and the actual exterior column derivative at the original experiment. No comparison at nonzero magnetic strength is assumed.
