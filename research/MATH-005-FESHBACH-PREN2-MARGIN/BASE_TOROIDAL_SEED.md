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
exteriors are connected. The angular Fourier decomposition reduces the
Dirichlet Laplacian on \(\widehat\Omega\) to the meridian operators

\[
 L_\ell=-r^{-1}\partial_r(r\partial_r)-\partial_z^2+\ell^2r^{-2},
 \qquad \ell\in\mathbb Z,
\tag{B.2}
\]

on \(A_\varepsilon\), with Dirichlet data on both meridian circles. Denote
their eigenvalues by \(\mu_{\ell,j}\), increasingly in \(j\). Fix any
\(n\ge1\) and make the annulus thin enough that

\[
 \mu_{0,2}-\mu_{0,1}>
 \frac{n^2}{(R-b\varepsilon)^2}.
\tag{B.3}
\]

Such an \(\varepsilon\) exists.  Under
\((r,z)=(R+\varepsilon\xi,\varepsilon\zeta)\), the rescaled operator
\(\varepsilon^2L_0\) converges in norm resolvent to the Dirichlet Laplacian
on the fixed planar annulus
\(a<\sqrt{\xi^2+\zeta^2}<b\).  Its first eigenvalue is simple, so its
first spectral gap is positive.  Consequently
\(\mu_{0,2}-\mu_{0,1}=\varepsilon^{-2}(c_A+o(1))\) with \(c_A>0\),
whereas the right side of (B.3) stays bounded as
\(\varepsilon\downarrow0\).

Let \(F_0\) be the positive ground state of \(L_0\). Its Rayleigh quotient
in the \(n\)-sector gives

\[
 \mu_{n,1}
 \le \mu_{0,1}+
 \frac{n^2}{(R-b\varepsilon)^2}
 <\mu_{0,2}.
\tag{B.4}
\]

For \(0\le \ell_1<\ell_2\), the potential difference
\((\ell_2^2-\ell_1^2)r^{-2}\) is strictly positive on the compact meridian,
so the min--max principle gives
\(\mu_{\ell_1,1}<\mu_{\ell_2,1}\). Moreover
\(\mu_{\ell,j}\ge\mu_{0,2}\) for every \(j\ge2\). Therefore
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

The Hopf boundary lemma applied to the positive meridian ground state gives
\(g(\alpha)<0\) at every point of the outer meridian circle. In particular,

\[
 C_+:=\rho_+\int_0^{2\pi}
 g(\alpha)^2(\mathcal R+\rho_+\cos\alpha)\,d\alpha>0.
\tag{B.12}
\]

This is the strictly positive meridional factor used in every Hadamard
control calculation.

## Corrected coefficient-one base margin

For axial coefficient-one incidence \(p(x)=e^{ikx_3}\), rotation covariance
and uniqueness of the exterior sound-soft problem imply that the outer
obstacle total field \(U_{D_+^0}\), and hence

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
Dirichlet and Neumann data on the analytic outer wall; boundary Cauchy
uniqueness and connected exterior continuation would make it zero in the
physical exterior, contradicting a coefficient-one plane wave plus an
outgoing remainder. Thus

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
