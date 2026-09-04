# Base toroidal seed

## Statement and provenance

Fix the authority values \(k>0\) and \(d\in\mathbb S^2\). Choose an
orthogonal map \(Q\in SO(3)\) with \(Qe_3=d\). All calculations below are
made with axis \(e_3\), and the final pair is pushed forward by \(Q\). This
is a coordinate rotation, not a change of incident direction, because

\[
 e^{ikd\cdot Qx}=e^{ike_3\cdot x}.
\]

The seed is the exact thin toroidal shell of ROUND013, Section 6 (repeated in
ROUND025, Section 11.3). We re-establish its precise spectral scope here; no
collision statement or embedded status label is imported.

## Exact shell and multiplicity

In cylindrical coordinates \((r,\theta,z)\), choose

\[
 0<a<b,\qquad b\varepsilon<R,
\]

and let the meridian annulus be

\[
 A_\varepsilon=
 \left\{(r,z):a\varepsilon<
 \sqrt{(r-R)^2+z^2}<b\varepsilon\right\}.
\tag{B.1}
\]

Revolving the disks with radii \(a\varepsilon\) and \(b\varepsilon\)
about the \(z\)-axis gives solid ring tori

\[
 \widehat D_-\Subset\widehat D_+,
 \qquad
 \widehat\Omega=\widehat D_+\setminus\overline{\widehat D_-}.
\]

Their boundaries are embedded real-analytic tori and both physical
exteriors are connected.

### Weighted meridian realization

Put \(m_\varepsilon=R-b\varepsilon\) and
\(M_\varepsilon=R+b\varepsilon\). The \(\ell\)-th meridian problem is
realized in

\[
 {\cal H}_\varepsilon=L^2(A_\varepsilon,r\,dr\,dz),
 \qquad
 (v,w)_{{\cal H}_\varepsilon}=\int_{A_\varepsilon}v\bar w\,r\,dr\,dz,
\tag{B.2a}
\]

by the densely defined form

\[
 \mathfrak q_{\ell,\varepsilon}[v,w]
 =\int_{A_\varepsilon}
 \left(\partial_rv\,\partial_r\bar w+
       \partial_zv\,\partial_z\bar w+
       \frac{\ell^2}{r^2}v\bar w\right)r\,dr\,dz,
 \qquad D(\mathfrak q_{\ell,\varepsilon})=H_0^1(A_\varepsilon).
\tag{B.2b}
\]

Because \(0<m_\varepsilon\le r\le M_\varepsilon\), weighted and
unweighted \(L^2\) norms, and their first-order form norms, are equivalent.
Explicitly,
\[
\begin{aligned}
 m_\varepsilon\|v\|_{L^2}^2
 &\le\|v\|_{{\cal H}_\varepsilon}^2
 \le M_\varepsilon\|v\|_{L^2}^2,\\
 m_\varepsilon\|\nabla v\|_{L^2}^2
 &\le\int_{A_\varepsilon}|\nabla v|^2r\,dr\,dz
 \le M_\varepsilon\|\nabla v\|_{L^2}^2,
\end{aligned}
\tag{B.2b1}
\]
and
\[
 0\le\ell^2\int_{A_\varepsilon}r^{-2}|v|^2r\,dr\,dz
 \le\ell^2m_\varepsilon^{-2}\|v\|_{{\cal H}_\varepsilon}^2.
\tag{B.2b2}
\]
Thus the form norm is equivalent to the ordinary \(H^1\) norm. The
potential \(\ell^2r^{-2}\) is bounded and nonnegative, so (B.2b) is
closed, nonnegative, and densely defined. The first representation theorem
gives a unique nonnegative self-adjoint operator
\(L_{\ell,\varepsilon}\). Integration by parts identifies it as

\[
 L_{\ell,\varepsilon}
 =-r^{-1}\partial_r(r\partial_r)-\partial_z^2+\ell^2r^{-2},
 \qquad \ell\in\mathbb Z,
\tag{B.2}
\]

with both meridian circles Dirichlet. More explicitly,

\[
 rL_{\ell,\varepsilon}v
 =-\partial_r(r\partial_rv)-\partial_z(r\partial_zv)+\ell^2r^{-1}v.
\tag{B.2c}
\]

The coefficients in (B.2c) are smooth and uniformly elliptic on the smooth
bounded annulus. Global Dirichlet \(H^2\)-regularity, applied after
multiplication of the equation by the smooth positive weight \(r\), and
the direct converse from (B.2), give the exact operator domain

\[
 D(L_{\ell,\varepsilon})=H^2(A_\varepsilon)\cap H_0^1(A_\varepsilon).
\tag{B.2d}
\]

The compact embedding
\(H_0^1(A_\varepsilon)\hookrightarrow{\cal H}_\varepsilon\) gives compact
resolvent. This supplies the Hilbert, form, and operator levels used by the
angular Fourier decomposition of the three-dimensional Dirichlet
Laplacian. Explicitly,

\[
 ({\cal U}_\ell v)(r,\theta,z)
 =(2\pi)^{-1/2}v(r,z)e^{i\ell\theta}
\tag{B.2e}
\]

is unitary from \({\cal H}_\varepsilon\) onto the \(\ell\)-th angular
sector of \(L^2(\widehat\Omega)\), and it intertwines
\(L_{\ell,\varepsilon}\) with the restricted Dirichlet Laplacian. Denote
the eigenvalues of this precise realization, increasingly, by
\(\mu_{\ell,j}\). Fix any
\(n\ge1\) and make the annulus thin enough that

\[
 \mu_{0,2}-\mu_{0,1}>
 \frac{n^2}{(R-b\varepsilon)^2}.
\tag{B.3}
\]

Here is a direct proof that such an \(\varepsilon\) exists, with no
norm-resolvent assertion. Let

\[
 A=\{(\xi,\zeta):a<\sqrt{\xi^2+\zeta^2}<b\},
 \qquad w_\varepsilon(\xi)=R+\varepsilon\xi,
\]

and let \(0<\lambda_1(A)<\lambda_2(A)\le\cdots\) be the Dirichlet
eigenvalues of \(-\Delta\) on \(A\). Under
\((r,z)=(R+\varepsilon\xi,\varepsilon\zeta)\),

\[
 \varepsilon^2
 \frac{\mathfrak q_{0,\varepsilon}[v,v]}
      {\|v\|_{{\cal H}_\varepsilon}^2}
 =\frac{\int_Aw_\varepsilon|\nabla V|^2}
        {\int_Aw_\varepsilon|V|^2},
 \qquad V(\xi,\zeta)=v(R+\varepsilon\xi,\varepsilon\zeta).
\tag{B.3a}
\]

The rescaling is a linear bijection between the two \(H_0^1\) spaces.
Applying min--max to the same finite-dimensional subspaces and using
\(m_\varepsilon\le w_\varepsilon\le M_\varepsilon\) gives, for every
\(j\ge1\),

\[
 \frac{m_\varepsilon}{M_\varepsilon}\lambda_j(A)
 \le \varepsilon^2\mu_{0,j}\le
 \frac{M_\varepsilon}{m_\varepsilon}\lambda_j(A).
\tag{B.3b}
\]

The annulus \(A\) is connected. The instantiated principal-eigenvalue
theorem \(\mathrm{PRINCIPAL\text{-}001}\) makes a first eigenfunction
strictly positive and its eigenspace one-dimensional. Hence
\(\lambda_2(A)-\lambda_1(A)>0\). Subtracting the opposite sides of (B.3b)
gives

\[
 \mu_{0,2}-\mu_{0,1}\ge\varepsilon^{-2}
 \left(
  \frac{m_\varepsilon}{M_\varepsilon}\lambda_2(A)
  -\frac{M_\varepsilon}{m_\varepsilon}\lambda_1(A)
 \right).
\tag{B.3c}
\]

The bracket tends to \(\lambda_2(A)-\lambda_1(A)>0\). Choose
\(\varepsilon_1>0\) so it is at least
\(c_A=(\lambda_2(A)-\lambda_1(A))/2\) for
\(0<\varepsilon<\varepsilon_1\), and then decrease \(\varepsilon\) until
\(\varepsilon^{-2}c_A>n^2/m_\varepsilon^2\). This proves (B.3) by a
fixed-annulus min--max estimate.

Let \(F_0\) be the positive ground state of \(L_0\). Its Rayleigh quotient
in the \(n\)-sector gives

\[
 \mu_{n,1}
 \le \mu_{0,1}+
 \frac{n^2}{(R-b\varepsilon)^2}
 <\mu_{0,2}.
\tag{B.4}
\]

For \(0\le \ell_1<\ell_2\), test the \(\ell_2\)-ground state in the
\(\ell_1\) quotient. Since

\[
 \mathfrak q_{\ell_2,\varepsilon}[v,v]
 -\mathfrak q_{\ell_1,\varepsilon}[v,v]
 =(\ell_2^2-\ell_1^2)
   \int_{A_\varepsilon}r^{-1}|v|^2\,dr\,dz>0,
\]

min--max gives
\(\mu_{\ell_1,1}<\mu_{\ell_2,1}\). Form ordering also gives
\(\mu_{\ell,j}\ge\mu_{0,j}\ge\mu_{0,2}\) for every \(j\ge2\). Therefore
\(\mu_{n,1}\) occurs only in the two sectors \(\ell=\pm n\). The meridian
ground state is simple, hence

\[
 \dim_{\mathbb C}\ker(-\Delta^D_{\widehat\Omega}-\mu_{n,1})=2.
\tag{B.5}
\]

Compact resolvent makes this eigenvalue isolated. Scale all lengths by

\[
 s=\frac{\sqrt{\mu_{n,1}}}{k}.
\tag{B.6}
\]

Dirichlet eigenvalues scale by \(s^{-2}\); consequently the scaled shell
\(\Omega_0=D_+^0\setminus\overline{D_-^0}\) has the exact isolated
eigenvalue \(k^2\) with complex multiplicity two.

## Normalized real basis and outer traces

Let \(F_n(r,z)>0\) be the scaled \(L_n\) meridian ground state, normalized so
that

\[
 \phi_c=F_n(r,z)\cos(n\theta),\qquad
 \phi_s=F_n(r,z)\sin(n\theta)
\tag{B.7}
\]

are real \(L^2(\Omega_0)\)-orthonormal. Then

\[
 E_k(\Omega_0)
 =\operatorname{span}_{\mathbb C}\{\phi_c,\phi_s\}
 =\operatorname{span}_{\mathbb C}
 \{F_ne^{in\theta},F_ne^{-in\theta}\}.
\tag{B.8}
\]

Write the outer torus in the form

\[
 X_+(\alpha,\theta)=
 ((\mathcal R+\rho_+\cos\alpha)\cos\theta,
  (\mathcal R+\rho_+\cos\alpha)\sin\theta,
  \rho_+\sin\alpha),
\tag{B.9}
\]

where \(\mathcal R>\rho_+>\rho_->0\). Its obstacle normal, which is also
the shell outward normal, is

\[
 \nu_+=(\cos\alpha\cos\theta,
         \cos\alpha\sin\theta,\sin\alpha).
\tag{B.10}
\]

For \(g(\alpha)=\partial_{\nu_+}F_n|_{\Gamma_+^0}\),

\[
 \partial_{\nu_+}\phi_c=g(\alpha)\cos(n\theta),\qquad
 \partial_{\nu_+}\phi_s=g(\alpha)\sin(n\theta).
\tag{B.11}
\]

The instantiated full-trace theorem gives
\(\partial_{\nu_+}\phi_c=g(\alpha)\cos(n\theta)\in
H^{1/2}(\Gamma_+^0)\subset L^2(\Gamma_+^0)\); the product surface measure
and Fubini therefore give \(g\in L^2\) on the outer meridian circle.
It cannot vanish in this trace space. Indeed, if \(g=0\), then
\(\phi_c\) has both zero Dirichlet and zero Neumann trace on the whole
outer torus. Its zero extension through that torus is an
\(H^1_{\mathrm{loc}}\) distributional Helmholtz solution in a connected
collar and vanishes on the exterior side. The already accepted imported
UCP component `UCP-SELF-001` then forces \(\phi_c=0\) in the shell,
contrary to its normalization. Since
\(\mathcal R+\rho_+\cos\alpha\geq\mathcal R-\rho_+>0\), it follows that

\[
 C_+:=\rho_+\int_0^{2\pi}
 g(\alpha)^2(\mathcal R+\rho_+\cos\alpha)\,d\alpha>0.
\tag{B.12}
\]

This is the strictly positive meridional factor used in every Hadamard
control calculation.

## Corrected coefficient-one base margin

For axial coefficient-one incidence \(p(x)=e^{ikx_3}\), rotation covariance
and the exterior sound-soft uniqueness proved by the transparent problem
(C.7a)--(C.7d) imply that the outer obstacle total field \(U_{D_+^0}\),
and hence

\[
 q^+_{+,d}(0)=
 \partial_{\nu_+}U_{D_+^0}|_{\Gamma_+^0},
\tag{B.13}
\]

has angular weight zero. By (B.11), the trace plane
\(T_+E_k(\Omega_0)\) has only weights \(\pm n\). Exact angular integration
therefore gives

\[
 q^+_{+,d}(0)\perp T_+E_k(\Omega_0)
 \quad\hbox{in }L^2(\Gamma_+^0).
\tag{B.14}
\]

The trace in (B.13) is nonzero. Otherwise the total field would have zero
Dirichlet and Neumann traces on the outer wall. Its zero extension into
\(D_+^0\) is \(H^1_{\rm loc}\); equality of both traces removes the
distributional interface term, so it remains Helmholtz across a wall
collar. The imported \(\mathrm{UCP\text{-}SELF\text{-}001}\) makes it
zero throughout the connected physical exterior. This would say that the
outgoing scattered field equals \(-e^{ikx_3}\). But the latter is not
outgoing: along, for example, the ray \(x=-re_3\), its Sommerfeld residual
\((\partial_r-ik)(-e^{ikx_3})=2ik e^{-ikr}\) does not decay. Thus

\[
 \delta_0:=\operatorname{dist}_{L^2(\Gamma_+^0)}
 (q^+_{+,d}(0),T_+E_k(\Omega_0))
 =\|q^+_{+,d}(0)\|_{L^2(\Gamma_+^0)}>0.
\tag{B.15}
\]

This uses the outer-obstacle physical trace \(q^+\), never the artificial
outer-wall derivative of \(U_{D_-}\).

## Exact scope

The seed supplies an analytic, strict-nested, symmetry-protected spectral
doublet and the positive corrected base margin. It is not a collision and
does not satisfy symmetry neutrality. The remaining files construct an
accidental exact doublet curve through it, break every common Euclidean
symmetry, and transport (B.15).
