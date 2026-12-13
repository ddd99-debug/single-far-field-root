# Proposition 322. The closed outgoing vector sector and the period obstruction for the remaining modes

## statement

On any true exterior use \(D_\pm=\nabla\pm ikd\) with the usual gradient, dot and cross operations. Let \(\mathcal V\) consist of smooth componentwise outgoing Helmholtz vectors with
\[
          \nu\times V=0,\qquad D_+\cdot V=0\quad\text{on }\partial D .
\]
The divergence condition then holds throughout the exterior. The subspace with \(D_-\times V=0\) is exactly the line of \(D_- U_D=D_-s_D\). In particular its far field is \(ik(\theta-d)F_D\) up to the same scalar.

Let \(\mathcal Y\) consist of smooth outgoing vectors with
\[
 D_+\times Y=0,\quad D_-\cdot Y=0\quad\text{in }G_D,\qquad
                                      Y\cdot\nu=0\quad\text{on }\partial D .
\]
For \(Y\in\mathcal Y\) set \(V_0=S_k[\nu\times Y]\), the componentwise outgoing single layer in all of space. Then
\[
 D_-\times:\ \mathcal V/\mathbb C D_- U_D\ \longrightarrow\
 \{Y\in\mathcal Y:\oint_\gamma p^{-1}V_0\cdot dx=0
                 \ \text{for all closed curves }\gamma\subset D\}
\]
is an isomorphism. Within \(\mathcal Y\), vanishing of the periods of \(pY\) on \(G_D\) is equivalent to \(Y=D_+ f\) for an outgoing scalar solving
\[
           (\Delta+k^2)f=0,\qquad \partial_\nu f+ik(d\cdot\nu) f=0.
\]
Such a scalar has zero FF4 in direction \(d\). This test does not assert that the scalar Robin problem is unique.

## proof

Exterior Dirichlet uniqueness applied to \(D_+\cdot V\) proves its vanishing. The derivative of an outgoing solution is outgoing by its differentiated expansion. The elementary vector identities with the commuting derivatives give
\[
 D_+\times(D_-\times V)=D_-(D_+\cdot V)-(\Delta+k^2)V.
\]
The analogous identity interchanges the signs. Also \(D_-\times V\) has zero normal trace by the tangential boundary condition, using \(D_-\times V=p\,{\rm curl}(p^{-1}V)\). This proves that the map lands in \(\mathcal Y\). The same identities show that every \(Y\in\mathcal Y\) solves Helmholtz componentwise.

If \(D_-\times V=0\), extend \(p^{-1}V\) by zero throughout the material. The tangential trace makes its ordinary distributional curl zero globally. It is therefore a gradient, for instance by convolution on balls and the ordinary Poincaré lemma with potentials normalized on a fixed smaller ball. Local \(L^2\) convergence of gradients gives local \(H^1\) convergence of the normalized potentials. Since the material is connected, choose the potential zero on it. Multiplying by \(p\) gives \(U\) with \(D_-U=V\) and zero wall condition. The divergence equation gives the scalar Helmholtz equation. To see the incident part exactly, cut \(U\) to zero in a housing and subtract the outgoing potential of the resulting compact source for \(-\Delta-k^2\). The entire remainder has entire outgoing \(D_-\) derivative, hence that derivative vanishes. Thus the remainder is a constant times \(p\). Exterior uniqueness proves the asserted line, which is nonzero since a transparent unit plane cannot vanish on the wall. The same argument with the signs exchanged for a primitive of \(pY\) yields the scalar \(f\), after removing the constant multiple of \(p^{-1}\). Its Robin condition follows from the normal trace. The plane \(p^{-1}\) satisfies that same Robin condition. Thus the bilinear Wronskian on the true wall vanishes, and at infinity it reads the outgoing amplitude of \(f\) in direction \(d\), as asserted.

Extend \(Y\) by zero, denoting the extension by \(Y^0\). In distributions,
\[
             D_-\cdot Y^0=0,\qquad D_+\times Y^0=(\nu\times Y)dS.
\]
It follows that \(D_-\times V_0=Y^0\) by applying the other curl and using the full-space outgoing fundamental solution, the possible entire outgoing difference being zero. Thus \(p^{-1}V_0\) is closed inside \(D\). In the exterior \(D_-(D_+\cdot V_0)=0\); outgoing decay gives \(D_+\cdot V_0=0\). If the listed interior periods vanish, write \(V_0=D_-\psi\) in \(D\). The primitive is smooth up to the wall by smoothness of the layer on that side. Solve the exterior outgoing Dirichlet problem for \(\phi\) with trace \(\psi\). Continuity of \(V_0\) across the wall makes \(V_0-D_-\phi\) tangentially zero on the exterior side. Its divergence with \(D_+\) vanishes and its indicated curl equals \(Y\). Conversely if \(V\in\mathcal V\) maps to \(Y\), its zero extension has \(D_-\) curl \(Y^0\), so \(p^{-1}(V_0-V^0)\) is a global gradient by the same argument as before. This proves necessity of every material period and completes the proof. The distinction between an outgoing gradient and a divergence-free Maxwell field is essential here, as noted in native 54-outgoing-gradient.

# Proposition 323. An affine boundary operator whose pole records the pure physical column

## statement

For a fixed genuine wall let \(\Lambda_k\) denote the outgoing exterior scalar Dirichlet-to-normal map in the direction \(\nu\) out of the material. Use \(H={\rm div}_\Gamma\nu\). With bilinear transpose, set
\[
 C_k g=\nu\cdot\Lambda_k(\nu g)+H g,\qquad
 B_k(z)=C_k+i(z\cdot\nu)I,\quad z\in\mathbb C^3.
\]
Write \(\mathcal A_k g\) for the FF4 of the outgoing vector of trace \(\nu g\). At each real \(k>0\), \(C_k\) is invertible \(H^{1/2}(\Gamma)\to H^{-1/2}(\Gamma)\). On \(z\cdot z=k^2\) the kernel of \(B_k(z)\) contains the conormal of the total with incident \(e^{iz\cdot x}\). At \(z=kd\) its full kernel is the trace space of Proposition 322. For each fixed real unit \(d\) its dimension is one outside a discrete set of positive wavenumbers for that body. The physical backscatter \(F(-d)\) also has at most discrete zeros in \(k>0\).

Assume at the prescribed \(k,d\) that the dimension is one and \(F(-d)\ne0\). As a meromorphic operator along \(z=s d\), the residue at \(s=k\) of
\[
                          \mathcal A_k B_k(s d)^{-1}\mathcal A_k^{\,t}
\]
is the full angular tensor
\[
 \frac{J(\theta)\otimes J(\theta')}{2k F(-d)},\qquad
                   J(\theta)=ik(\theta-d)F(\theta).
\]
Equality of these residues for two bodies satisfying the hypotheses is equivalent to equality of their full original columns. If instead \(F(-d)=0\) and the kernel has dimension one, the inverse has pole order at least two; the first generalized trace equation \(B_k(kd)g=-i(d\cdot\nu)q_d\) is then solvable. Here \(q_d\) denotes the physical conormal.

## proof

The maps are bilinearly symmetric by Green's identity and radiation. The scalar map \(-\Lambda_0\) at zero is positive and coercive on \(H^{1/2}\) by the exterior harmonic Dirichlet energy. For clarity the local \(H^1\) norm near the boundary is controlled by this energy: on a large enclosing sphere the exterior energy controls the \(L^2\) trace by the radial fundamental theorem and \(\int_R^\infty r^{-2}dr=1/R\); the bounded annulus up to that sphere has the Poincaré estimate with this additional trace. The trace theorem gives coercivity, and a bounded collar extension and minimization give boundedness. The vector restriction to \(\nu g\) preserves coercivity, since \(g=\nu\cdot(\nu g)\). The difference \(\Lambda_k-\Lambda_0\) is compact to \(H^{-1/2}\). In a smaller collar the solution difference solves a zero Dirichlet equation with bounded \(L^2\) forcing and bounded local \(H^1\) norm for unit \(H^{1/2}\) data, so its normal derivative is bounded in \(H^{1/2}\) by the local \(H^2\) estimate. Multiplications in \(B_k\) are compact into the negative space as well. Thus all the operators have Fredholm index zero.

The boundary identity for a trace \(\nu g\) is
\[
        ((\nabla+iz)\cdot V)|_\Gamma=B_k(z)g .
\]
Kernels in the weak spaces used here are smooth. One justification is that the boundary system prescribing zero tangential components and \(\nu\cdot\partial_\nu V=-(H+iz\cdot\nu)V_\nu\) becomes in a local smooth normal frame two Dirichlet conditions and a scalar Robin condition. The rotated component equations have only first-order coupling. Applying local scalar Dirichlet and Neumann regularity starting at \(H^1\) gives \(H^2\) and then every order by iteration. For real positive \(k\),
\[
           \Im\int_\Gamma \bar g C_k g
                   =\frac{k}{16\pi^2}\|\mathcal A_k g\|^2 .
\]
This follows by summing the three scalar outgoing fluxes. It implies injectivity of \(C_k\) by Rellich and hence invertibility. For \(z^2=k^2\), apply \(\nabla-iz\) to the total of incidence \(e^{iz\cdot x}\). Its incident part cancels, it has vector trace \(\nu q\), and the indicated divergence vanishes. Zero conormal would contradict Cauchy uniqueness and nonradiation of a nonzero entire incident. This proves the kernel inclusion and, using the boundary identity, the description at \(kd\).

At zero frequency and \(z=0\) the kernel has dimension one. The corresponding exterior harmonic vector decays as \(O(1/r)\), has divergence zero by the boundary condition and harmonic uniqueness, and has zero curl by integrating the curl-curl equation against its conjugate. The wall term vanishes by its tangential trace and the large-sphere term is \(O(1/r)\). Its gradient primitive exists by zero extension as in Proposition 322. The leading \(1/r\) vector coefficient must vanish because a constant vector divided by \(r\) has nonzero divergence at order \(r^{-2}\) unless the coefficient is zero. Thus the primitive tends to a constant at infinity and is constant on the material. It is a linear combination of one and the equilibrium potential, giving the claimed dimension.

For fixed \(d\) the family \(B_k(kd)\) is locally holomorphic in \(k\) along the nonnegative real axis. This follows by truncation to a fixed sphere and the outgoing sphere map, including the harmonic decaying map at zero. In the spherical harmonic expansion the latter maps have scalar factors \(k(h_l^{(1)})'(kR)/h_l^{(1)}(kR)\) regular near each such \(k\), with the static values \(-(l+1)/R\). The uniform large-degree expansion in Proposition 317 after factoring out the leading power holds on complex compact sets as well, and gives local holomorphy into the boundary operator space by differentiation on slightly larger disks. Invertibility of the truncated direct problem at each real value follows by exterior uniqueness and the usual compact perturbation of the static Dirichlet form. Add a fixed rank-one operator making \(B_0(0)\) invertible, possible by index zero and the one-dimensional kernel. The resulting family is invertible off a discrete set by analytic Fredholm reduction. Explicitly, locally a finite-dimensional kernel and cokernel splitting gives an invertible complementary block and an analytic square Schur matrix. Its determinant cannot vanish on a real interval adjoining invertible points. Propagating this property along the axis proves the discreteness. A kernel of dimension at least two survives any rank-one addition. Finally the physical backscatter is analytic along the same axis, with value \(-\mathrm{cap}(D)\ne0\) at zero from the static exterior problem.

For the residue, use the true bilinear trace response \(v^\infty(\theta)=\int_\Gamma v|_\Gamma\,q_{-\theta}\) for an outgoing scalar \(v\), by Green's formula. On \(V=(\nabla-ikd)U_D\) this gives
\[
              \int_\Gamma \nu q_d^2=J(-d)=-2ik d F(-d).
\]
In particular the left and right kernel pairing of \(B'_k(sd)=i(d\cdot\nu)\), where the prime is differentiation in \(s\), equals \(2k F(-d)\). With one-dimensional kernel the cokernel is evaluation against \(q_d\) by bilinear symmetry. Splitting both spaces along kernel and range, the scalar Schur complement has this derivative at \(k\), using kernel vector \(q_d\) and output coordinate given by pairing with it. A nonzero derivative gives inverse residue \(q_d\otimes q_d/(2kF(-d))\). Composing with the two angular maps gives the stated residue. Zero derivative gives the displayed solvability by the range criterion and a zero of order at least two. The Schur complement cannot vanish identically because the affine Fredholm family is invertible at \(s=0\). Equality of two nonzero tensors makes their \(J\)'s proportional. The same proportionality holds for their full \(F\)'s by continuity, so substituting in the denominators forces the factor to be one. The simple-kernel and backscatter qualifications have not been removed at the prescribed value.
