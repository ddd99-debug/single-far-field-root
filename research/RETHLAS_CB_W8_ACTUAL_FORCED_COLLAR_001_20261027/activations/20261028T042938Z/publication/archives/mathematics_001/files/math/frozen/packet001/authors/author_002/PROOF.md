# W8 actual forcing, complete matching, and the unsuccessful norm attempt

Author_002. Read with MATHEMATICAL_STATEMENT.md. All calculations below are
author work awaiting root's sole nonauthor review. No verification service
was called. This file proves only its stated component conclusions, within
the inherited source-existence boundary; it does not prove the response
target. W7 is wrong/unaccepted, including its favorable review prose.

Reproduction: read the exact source ranges in SOURCE_READ_LEDGER.json;
the calculations below use change of variables, complete modal energy,
product rules and Green identities. The source/read transcripts are in
logs/source_reads. Running scripts/finalize_w8.ps1 from this workspace
recreates the binding/coverage ledger, integer budget checks and file
manifest; it is not a proof checker or a numerical scattering solver.

## 1. Fixed supports, moments, and admissible geometry

For \(0<z\le\pi\), \(\sin z-z\cos z>0\), since its derivative is
\(z\sin z>0\). At \(3\pi/2\) the numerator is \(-1\); on
\((\pi,3\pi/2)\) it decreases strictly. Consequently
\(\pi<z_1<3\pi/2\). The protected radial source map fixes its centre:
along any angular ray outside the proper protected patch it is the
identity, and continuity at the centre forces \(T_*(x_0)=x_0\).
Integration of \(DT_*\) along a radial segment gives
\[
|T_*x-x_0|\le \tfrac32|x-x_0|\le 3z_1/(2k)<9\pi/(4k),
\qquad x\in\overline K_0.
\]
If \(\varrho_{\mathcal C}\) is distance from the torus core circle,
\(\varrho_{\mathcal C}(T_*x)\le |T_*x-x_0|\). On the support of \(W\),
\[
\varrho_{\mathcal C}=8/k+r>8/k-3\delta/2>29/(4k).
\]
The distance-to-a-set function is 1-Lipschitz, giving precisely the
separation in the statement. A point outside the support is a stationary
trajectory. An open neighbourhood of \(T_*\overline K_0\) is therefore
fixed for every \(\lambda\in[0,a]\), not just to first order.

The radial normalization and
\(\int_{S^2}(3/(4\pi))\omega_i\omega_j\,d\omega=\delta_{ij}\)
give \(\int_{K_0}\phi_i\phi_j=\delta_{ij}\).
Since \(j_1(z_1)=0\), \(\phi_j\in H_0^1(K_0)\), and zero extension is
\(H^1\). The original rounded material is outside \(K_0\); its image
under \(T_*\) is outside \(T_*K_0\). Thus \(R_j\in\mathcal V\).
Change variables \(x=T_*y\) to obtain
\[
m_i(R_j)=
\int_{K_0}\frac{\phi_i(y)}{\det DT_*(y)}\phi_j(y)
                  \det DT_*(y)\,dy=\delta_{ij}.                 \tag{1.1}
\]
This is complex-linear integration against a real density. There is no
conjugation or new normalization. The moment maps and these right
inverses stay fixed. In particular no global complement-inverse claim
has entered this argument.

The geometry needed for the calculations has a direct elementary check.
The smooth compactly supported \(W\) is globally Lipschitz and has a
global smooth flow. Its displacement is at most
\(\lambda\|f\|_\infty\), and its Jacobian is
\(\exp\int_0^\lambda\operatorname{div}W(\Xi_t x)\,dt>0\).
Its support is inside radius \(40/k\), away from \(\partial B_a\);
\(B_a\) is preserved as a set. Transport preserves the complete
material, wall and fluid topology and all positive openings. The old
gap \(\delta-a\|f\|_\infty\) becomes at least
\(\delta-2a\|f\|_\infty>127\delta/128\).
At housing points \(r=-\delta\), the flow stays in the plateau and is
\(r=-\delta+\lambda f(y)\). Elsewhere the exact equation is
\[
\partial_\lambda R_\lambda(y,r)=\chi(R_\lambda(y,r))f(y).
                                                               \tag{1.2}
\]
In particular (1.2), not translation, transports every rounded lip and
terminal channel. Fixed smooth \(h>0\) and compact \([0,a]\) give finite
atlases and positive geometric clearances. No claim of a cheap inverse
or small field follows from these geometric statements.

## 2. Full weak derivative and the actual conormal density

The complete exterior inverse exists for each transported body. The
argument used here is the full-space argument read in BE009 §4, not the
complement argument. Gradient energy minus the exterior Laplace sphere
DtN controls \(H^1\) on the zero-material space: otherwise a normalized
sequence with vanishing gradient and sphere trace would converge in
\(L^2\) to a constant with zero trace. The mass term and the
Helmholtz-minus-Laplace sphere DtN are compact perturbations. All outgoing
Hankel multipliers have positive imaginary part. A kernel element
therefore has zero radiating sphere coefficients, vanishes outside the
sphere, and then vanishes in the connected fluid by unique continuation.
Fredholm index zero gives invertibility. This argument gives no
numerical bound, nor an inverse on the moment nullspace.

For \(A_1=\|DW\|_\infty\), put \(K_\lambda=\lambda A_1\).
Singular values of \(M_\lambda\) lie in
\([e^{-K_\lambda},e^{K_\lambda}]\). Differentiating the exact coefficients,
with \(D W\) evaluated at \(\Xi_\lambda x\), gives
\[
j'_\lambda=j_\lambda(\operatorname{div}W)\circ\Xi_\lambda,\qquad
C'_\lambda=j_\lambda M_\lambda^{-1}
[(\operatorname{div}W)I_3-DW-DW^T]\circ\Xi_\lambda
M_\lambda^{-T}.                                                \tag{2.1}
\]
For example,
\[
e^{-5K_\lambda}I_3\le C_\lambda\le e^{5K_\lambda}I_3,\quad
\|C'_\lambda\|_\infty\le5A_1e^{5K_\lambda},\quad
\|j'_\lambda\|_\infty\le3A_1e^{3K_\lambda}.                      \tag{2.2}
\]
These conservative geometric bounds include the derivatives of the
fixed \(f\) and \(\delta^{-1}\widehat\chi'\) in \(A_1\); they are not
smallness assertions involving \(h\).

The original smoothed-min construction lies inside \(C\), and the root
map fixes the housing. Transport gives \(E_\lambda\subset C_\lambda^H\)
and \(A_\lambda^H=\Xi_\lambda(A_0^H)\), including the entire rounded
fringe. The zero extension \(V_\lambda^H\) is \(H^1\), since its housing
trace is zero. It has zero material trace. Exterior integration by parts,
whose inner domain normal is \(-\nu_H\), gives
\[
\mathcal B_\lambda V_\lambda^H=L_p-\mathfrak r_\lambda,\qquad
\mathcal B_\lambda s_\lambda=\mathfrak r_\lambda.                \tag{2.3}
\]
This also proves that \(s_\lambda\) is the complete correction, including
its cavity resonance and exterior receiver, rather than three columns.

On a fixed pullback, local inverse differentiation and smooth housing
regularity justify the following derivative. Define
\[
\beta_\lambda=
J_\lambda^H\left[\partial^\bullet q_\lambda^H+
q_\lambda^H\operatorname{div}_{\Gamma_\lambda^H}W\right]
\circ\Xi_\lambda .
\]
For every \(t\in\mathcal V\),
\[
\mathfrak h_\lambda(t)=
\int_{A_0^H}\beta_\lambda t\,dS
-\int_\Omega C'_\lambda\nabla s_\lambda\cdot\nabla t\,dx
+k^2\int_\Omega j'_\lambda s_\lambda t\,dx,\qquad
\dot s_\lambda=\mathcal B_\lambda^{-1}\mathfrak h_\lambda.       \tag{2.4}
\]
The aperture domain is fixed only after pullback; its area derivative
has not been omitted.

Here is the normal variation explicitly. Write \(H_\lambda=U_{C_\lambda^H}\)
in current coordinates and \(\dot H_\lambda\) for its material derivative.
On the smooth housing,
\[
\partial^\bullet\nu_H=-(I_3-\nu_H\nu_H^T)DW^T\nu_H,\quad
\partial^\bullet q_H=
(\partial^\bullet\nu_H)\cdot\nabla H_\lambda+
\nu_H\cdot(\nabla\dot H_\lambda-DW^T\nabla H_\lambda).            \tag{2.5}
\]
Because \(\nabla H_\lambda=q_H\nu_H\) on this Dirichlet wall, the first
term vanishes and (2.5) becomes
\(\partial_{\nu_H}\dot H_\lambda-q_H\,\nu_H\cdot DW^T\nu_H\).
This simplification follows from the actual boundary condition; it does
not replace the new conormal by a transported old density.

A useful consistency identity follows without a norm:
\[
\mathfrak h_\lambda=-\mathcal B'_\lambda u_\lambda
                         -\mathcal B_\lambda\dot V_\lambda^H.  \tag{2.6}
\]
It is obtained by differentiating (2.3) and using \(s=u-V^H\).
The last term contains the virtual-cap source. Omitting it invalidates
the housing cancellation.

## 3. Complete limiting disk/tube and half-space energy

This section reconstructs, rather than assumes from its title, the
input of BE009 §7. Let \(D\) be the unit disk and
\((\lambda_j,\psi_j)\) its entire real orthonormal Dirichlet basis.
Use the unitary two-dimensional Fourier transform with factor
\((2\pi)^{-1}\). For a smooth compactly supported disk trace \(\varphi\),
the decaying tube extension is
\[
T\varphi(t,z)=\sum_{j\ge1}\varphi_j e^{-\sqrt{\lambda_j}z}\psi_j(t),
\quad z>0.
\]
Direct integration of both the axial and transverse energies gives
\[
\int_{D\times(0,\infty)}|\nabla T\varphi|^2
=\sum_{j\ge1}\sqrt{\lambda_j}|\varphi_j|^2.
\]
The half-space extension of \(E_0\varphi\), its zero extension to
\(\mathbb R^2\), has Fourier transform
\(e^{-|\xi|z}\widehat{E_0\varphi}(\xi)\). Its complete energy is
\(\int|\xi||\widehat{E_0\varphi}|^2\,d\xi\).
Therefore the energy completion \(\mathcal E\) has
\[
\|\varphi\|_{\mathcal E}^2
=\sum_j\sqrt{\lambda_j}|\varphi_j|^2+
\int_{\mathbb R^2}|\xi||\widehat{E_0\varphi}(\xi)|^2\,d\xi.       \tag{3.1}
\]
The real symmetric bilinear form of \(D_0+\Lambda_H\), complexified,
has \(\mathfrak a(\varphi,\bar\varphi)=\|\varphi\|_{\mathcal E}^2\).
Riesz representation, or minimization of the real quadratic energy
followed by complexification, gives for every complex-linear
\(\ell\in\mathcal E'\) a unique solution
\(\mathfrak a(\varphi,t)=\ell(t)\) and
\[
\|\varphi\|_{\mathcal E}=\|\ell\|_{\mathcal E'}.                 \tag{3.2}
\]
In particular \(\|\varphi\|_{L^2(D)}\le
\lambda_1^{-1/4}\|\varphi\|_{\mathcal E}\), so an \(L^2\) cap density
\(b\) has dual norm at most \(\lambda_1^{-1/4}\|b\|_2\).
The entrance load \(1\) and exit load \(2\sqrt{\lambda_1}\psi_1\)
from the source both belong to this dual. Every transverse and
half-space Fourier mode is present.

For physical scaling \(x=x_p+\rho_p t\), field \(v=A_p V\), and a test
whose value is not rescaled,
\[
\int\nabla v\cdot\nabla t_{\rm test}\,dx
=A_p\rho_p\int\nabla V\cdot\nabla\widehat t_{\rm test}\,dt.
                                                               \tag{3.3}
\]
The mass factor is \(A_p k^2\rho_p^3\). A physical surface density \(b\)
on a flat cap induces the normalized load
\((\rho_p/A_p)b(x_p+\rho_p t)\), not \(b\) itself.
For constant \(b\) on a full flat unit-disk chart its dual bound is
\(\sqrt{\pi}\lambda_1^{-1/4}\rho_p|b|/|A_p|\).
This flat calculation is a scaling check, not an assertion that any
actual rounded cap is a flat disk.

## 4. Apply the energy to the actual forcing; first norm attempt

We now use (2.4), not an arbitrary right-hand side. On the fixed reference
fluid write
\[
P_\lambda=-C'_\lambda\nabla s_\lambda,\qquad
q_\lambda=k^2j'_\lambda s_\lambda .
\]
Thus \(\mathfrak h_\lambda(t)=\int P_\lambda\cdot\nabla t+
q_\lambda t+\int_{A_0^H}\beta_\lambda t\).

To avoid pretending that an actual rounded cell is its limit, fix a
bounded reference patch \(D_p\subset\Omega\) containing a complete
entrance or exit neighbourhood. Its artificial boundaries are retained;
its nonempty material-wall part has zero trace. Such patches are
constructed in the existing finite smooth atlas, using the original
straight cuts when they are available. If a nominal \(M\rho_p\) cut is
not known to fit a straight end, one uses the actual atlas cut instead
and retains its constants. The physical reference scale
\(\rho_p=r_p(h,1)/k>0\) is fixed. Transport uses
\(\Xi_\lambda(D_p)\); it makes no new physical geometry.

On \(\widehat D_p=(D_p-x_p)/\rho_p\) use the positive Laplace energy.
Its trace space \(\mathcal E_p^{\rm fin}\) consists of the full compatible
traces on ALL artificial boundaries, with norm
\[
\|\tau\|_{\mathcal E_p^{\rm fin}}^2
=\inf\{\int_{\widehat D_p}|\nabla v|^2:
v|_{\rm art}=\tau,\ v|_{\rm material}=0\}.
                                                               \tag{4.1}
\]
The minimizer \(H_p\tau\) is the harmonic energy extension; this is a
geometric energy norm, independent of observation and of the desired
response. Poincare with the nonempty fixed Dirichlet wall gives a
finite constant \(c_p\) such that \(\|v\|_2\le c_p\|\nabla v\|_2\);
the usual trace inequality on the fixed patch gives
\(\|H_p\tau\|_{L^2(\widehat A_p)}\le d_p\|\tau\|_{\mathcal E_p^{\rm fin}}\)
for its entire cap intersection. Neither \(c_p,d_p\) is declared
uniform in rounding or paid numerically.

Use \(E_p\tau(x)=H_p\tau((x-x_p)/\rho_p)\). Restriction of the ACTUAL
functional to this patch, evaluated on this extension, is
\[
\mathfrak f_{p,\lambda}(\tau)=\frac1{A_p\rho_p}
\left\{\int_{D_p}P_\lambda\cdot\nabla E_p\tau+
q_\lambda E_p\tau+
\int_{A_0^H\cap D_p}\beta_\lambda E_p\tau\right\}.               \tag{4.2}
\]
It satisfies the direct, finite-\(h\) bound
\[
\boxed{\ 
\|\mathfrak f_{p,\lambda}\|_{(\mathcal E_p^{\rm fin})'}
\le\frac1{|A_p|}
\left[
\rho_p^{-1/2}\|C'_\lambda\nabla s_\lambda\|_{L^2(D_p)}
+k^2c_p\rho_p^{1/2}\|j'_\lambda s_\lambda\|_{L^2(D_p)}
+d_p\|\beta_\lambda\|_{L^2(A_0^H\cap D_p)}
\right].\ }                                                   \tag{4.3}
\]
Proof: the gradient, volume and cap \(L^2\) norms of \(E_p\tau\)
scale respectively as \(\rho_p^{1/2},c_p\rho_p^{3/2},d_p\rho_p\);
apply Cauchy–Schwarz separately and divide by \(|A_p|\rho_p\).
All quantities in (4.3) belong to the same actual \(s_\lambda\).
The last density includes the material derivative, normal and area
terms from (2.5). No independent port density is inserted.

For a cutoff extension \(\eta E_p\tau\), the gradient constant is at most
\(\|\eta\|_\infty+\rho_p c_p\|\nabla\eta\|_\infty\).
The volume and trace constants acquire \(\|\eta\|_\infty\).
Thus localization does not silently cost zero. If caps are subdivided
by a partition, the partition is also retained in \(\beta_\lambda\).

The finite energy (4.1) is not identified with (3.1).
The changed gradient form on the SAME finite cell is bounded above
and below by \(e^{\pm5K_\lambda}\) times (4.1). Its dimensionless
Helmholtz term is exactly \(-(k\rho_p)^2j_\lambda\).
An absorption of that term in a positive local problem would require,
for example,
\[
(k\rho_p)^2 e^{3K_\lambda}c_p^2<e^{-5K_\lambda}.                \tag{4.4}
\]
We neither impose (4.4) nor assert it fails. One may simply keep the
mass term. The passage from the old rounded cell to the disk/half-space
limit in BE009 uses vanishing rescaled rounding, compact traces, vanishing
lift forcing and a vanishing incoming high tail. It gives convergence
for that source family, not a calibrated operator-norm comparison for
(4.2). Subtracting the two operators without a trace identification and
the rounded-fringe contribution would not even define a valid estimate.

There is also a zero-artificial-trace volume component. For the positive
gradient problem it solves the Dirichlet energy equation with the
restricted volume forcing. Its boundary-eliminated forcing is (4.2)
because its energy pairing with \(H_p\tau\) vanishes. For the actual
Helmholtz problem, the mass term couples this component to the boundary
trace and must be retained or absorbed with a proved estimate such as
(4.4). The limiting trace inverse alone does not solve away interior
forced modes.

The failure of this first attempt is precise. Equation (4.3) gives no
calibrated price through \(a\) for
\(\rho_p^{-1/2}C'_\lambda\nabla s_\lambda/A_p\), and no bound for the
linked solution cut data. The old \(C^0\) observation error does not
control this local energy. This is not a claim that its actual value is
large. Section 7 makes a different comparison to avoid estimating the
unknown current field by a naked full inverse.

## 5. Complete two-sided cuts, localization, and the common receiver

Let \(v=\dot s_\lambda\). On a reference subdomain away from a cap,
\[
-\operatorname{div}(C_\lambda\nabla v)-k^2j_\lambda v
=-\operatorname{div}P_\lambda+q_\lambda.
\]
Its local weak equation, for a test with arbitrary compatible artificial
trace, is
\[
\mathcal B_{\lambda,D}(v,t)
=\int_D(P_\lambda\cdot\nabla t+q_\lambda t)
+\int_{A_0^H\cap D}\beta_\lambda t+
\langle c_D,\operatorname{Tr}_{\rm art}t\rangle,\quad
c_D=n_D\cdot(C_\lambda\nabla v-P_\lambda).                     \tag{5.1}
\]
The outer sphere term is included in \(\mathcal B_{\lambda,D}\) if
the domain contains that sphere. Conormals are weak boundary
functionals; the classical expression applies wherever regularity
permits. The corrected flux is
\[
c_D=n_D\cdot(C_\lambda\nabla\dot s_\lambda+
                                      C'_\lambda\nabla s_\lambda).
\]
Across an artificial cut not containing a source, both values agree
and \(c_-+c_+=0\). If the cap itself is made a partition interface,
the correct law is \(c_-+c_+=\beta_\lambda\), and that cap load must
then be removed from the two interior integrals in (5.1). These are
two equivalent bookkeeping choices, not two copies of a cap source.

For a scalar cutoff \(\eta\), the exact commutator identity is
\[
\mathcal B_\lambda(\eta v,t)=\mathfrak h_\lambda(\eta t)
+\int_\Omega v C_\lambda\nabla\eta\cdot\nabla t
-\int_\Omega t C_\lambda\nabla v\cdot\nabla\eta,                \tag{5.2}
\]
when the cutoff is constant near the sphere (or its full boundary
commutator is retained). Both terms are necessary. Summing a full
partition of unity cancels them only after reconstruction of a single
common field; taking separate absolute norms loses that cancellation.

At an old straight circular cut, use the entire pulled disk basis.
If \(\tau=\sum\tau_j\psi_j\) and \(c=\sum c_j\psi_j\), the natural
homogeneous value and dual-flux sequence norms are
\[
\|\tau\|_{1/2,D}^2=\sum_j\sqrt{\lambda_j}|\tau_j|^2,\quad
\|c\|_{-1/2,D}^2=\sum_j|c_j|^2/\sqrt{\lambda_j}.                \tag{5.3}
\]
They are the Dirichlet-side-wall trace norms, including edge
compatibility. The bilinear sequence pairing is bounded by their
product. On a deformed cut the exact pulled conormal is used and
generally mixes the old modes; (5.3) is not a diagonal propagation law
for the new tube.

If \(v=A_pV\), the scaled corrected conormal is
\(\widehat c=(\rho_p/A_p)c\).
Thus
\(\int_{\rm cut}c\,t\,dS=A_p\rho_p
\int_{\widehat{\rm cut}}\widehat c\,\widehat t\,d\widehat S\),
with the exact chart Jacobian included for a nonplanar cut.
The raw physical value/conormal pairing has area \(\rho_p^2\);
the flux contributes one inverse length. No factor is lost.

Let the receiver be the union of ALL outer stubs and rounded exits
and the complete exterior to sphere \(45/k\), as in BE009. It remains
one domain. For a real continuous weight \(\psi\), constant at the
sphere, \(z=e^\psi v\) gives
\[
\operatorname{Re}\mathcal B_\lambda(v,e^{2\psi}\bar v)
=\int[C_\lambda\nabla z\cdot\nabla\bar z
-(k^2j_\lambda+\nabla\psi\cdot C_\lambda\nabla\psi)|z|^2]
-\operatorname{Re}\langle\Lambda_{45}^+\operatorname{Tr}z,
                                      \overline{\operatorname{Tr}z}\rangle.
                                                               \tag{5.4}
\]
Its right-hand forcing is \(\operatorname{Re}\mathfrak h_\lambda
(e^{2\psi}\bar v)\), together with the inlet cut pairings if the cavity
is excluded. When assembled, internal corrected conormals cancel by
(5.1). The cap contribution remains once. This is the actual forced
version of the old energy calculation.

The old receiver inequality BE009 (6.2) is proved on homogeneous
outgoing zero-material-wall receiver solutions. Its compactness step
uses homogeneity to make the limiting exterior field zero.
Here a normalized nonvanishing functional in (5.4) leaves a forced
limiting equation. Likewise the Eulerian derivative has boundary
trace \(-(W\cdot\nu_E)q_E\), so declaring it homogeneous does not put
it in the old zero-wall class. A boundary lifting restores zero trace
only with its full new forcing and lifting cost. No homogeneous
receiver estimate has been applied to these forced fields.

For another check, let \(V_+\) be a full comparison field vanishing
on the material side walls of a tube segment and
\(\mathscr L_\lambda=-\operatorname{div}C_\lambda\nabla-k^2j_\lambda\).
Green's identity with the corrected flux gives
\[
\sum_{\rm end\ cuts}\int
[v\,n\cdot C_\lambda\nabla V_+-V_+c_D]
=\mathfrak h_{\lambda,D}(V_+)-\int_Dv\,\mathscr L_\lambda V_+.
                                                               \tag{5.5}
\]
Any cap sources inside the segment are included once in
\(\mathfrak h_{\lambda,D}\).
The BE009 curved comparison cancels its order-\(r^{-1}\) residual
using the entire transverse complement and bounds the second term
at its original homogeneous field. It does not bound the first term
in (5.5) for the present forced field. Its two-end hyperbolic blocks
and vanishing high-tail estimate also need BOTH cut data in (5.3).
Discarding reflected or high modes to close (5.5) would change the task.

## 6. A source-specific cap Wronskian cancellation

This calculation is bilinear. Express the fields in current physical
coordinates and let \(z=z_{\lambda,\zeta}\) solve the full transpose
problem
\(\mathcal B_\lambda(t,z)=\zeta(\mathcal O t)\), \(\zeta\in Y^*\).
It is homogeneous near the housing and collar, since its load acts
through the enclosing sphere. On the cap, interior and exterior
values of \(s\) agree but
\[
\nabla s_{\rm inside}-\nabla s_{\rm outside}=q_H\nu_H.          \tag{6.1}
\]
For locally homogeneous fields \(s,z\), put
\[
\mathcal P=W(\nabla s\cdot\nabla z-k^2sz)
-(W\cdot\nabla s)\nabla z-(W\cdot\nabla z)\nabla s.
\]
Differentiation shows that \(\operatorname{div}\mathcal P\) is the
full strain integrand. At a true zero-trace material wall its flux
with the fluid-domain normal is
\((W\cdot\nu_E)q_s q_z\). Across the cap, using normals \(+\nu_H\)
for the interior and \(-\nu_H\) for the exterior, (6.1) gives
\[
(\mathcal P_{\rm inside}-\mathcal P_{\rm outside})\cdot\nu_H
=-q_H W\cdot\nabla z.
\]
Consequently
\[
\mathcal B'_\lambda(s,z)
=\int_{\partial E_\lambda}(W\cdot\nu_E)q_s q_z\,dS
-\int_{A_\lambda^H}q_H W\cdot\nabla z\,dS.                    \tag{6.2}
\]
Here \(q_s\) is the piecewise physical conormal: on interior material
walls it equals \(q_E\), and on exposed housing walls it includes
the subtraction of \(q_H\). A weak partition/exhaustion interpretation
retains the same formula at the rim.

Let \(H_\lambda^{\rm E}\) denote the Eulerian derivative of the actual
undrilled-housing total field, with boundary
\(H_\lambda^{\rm E}=-(W\cdot\nu_H)q_H\). Write \(W_T\) for its
tangential part and use mean curvature \(\mathsf H=\operatorname{div}_\Gamma\nu_H\).
The boundary equation gives
\(\partial_{\nu_H\nu_H}H_\lambda=-\mathsf Hq_H\).
Expanding (2.5) then gives the exact identity
\[
\partial^\bullet q_H+q_H\operatorname{div}_\Gamma W
=\partial_{\nu_H}H_\lambda^{\rm E}
                         +\operatorname{div}_\Gamma(q_HW_T). \tag{6.3}
\]
Combining the cap part of (2.4) and (6.2), and integrating the
tangential divergence in (6.3), yields
\[
\mathfrak h_\lambda(z)=
\int_{A_\lambda^H}
[(\partial_{\nu_H}H_\lambda^{\rm E})z
                         -H_\lambda^{\rm E}\partial_{\nu_H}z]\,dS
-\int_{\partial E_\lambda}(W\cdot\nu_E)q_s q_z\,dS.             \tag{6.4}
\]
If a chosen cap partition has an artificial edge not on the material,
one must add its edge term
\(\int_{\partial A}q_H(W_T\cdot\mu_A)z\); adjacent pieces cancel it.
For the full physical apertures, the rim is on the zero-trace material
wall, so this term is zero (or follows by an exhaustion with that trace).
It is not discarded on an arbitrary cut.

Equation (6.4) is an actual source-specific cancellation: normal
variation, area variation and cap tangential transport combine into a
Wronskian. It has no positive sign. The remaining material-wall normal
stress is real physical data. Pairing with only three lifts would not
control all \(\zeta\in Y^*\). The calculation proves neither a positive
lower bound nor a useful upper bound for the response.

## 7. Different attempt: old exact interior plus moved housing exterior

The first attempt estimated the actual derivative by absolute local
energies. We now construct a finite comparison using no unknown
\(s_\lambda\). Let \(I=\Omega\cap C\),
\(\Gamma_0=\partial C\), and \(g_0=\operatorname{Tr}_{\Gamma_0}s_0\),
extended by zero over the blocked part of the housing. This is the
actual old trace, including every physical mode and coefficient.
Zero material extension makes it a legitimate \(H^{1/2}(\Gamma_0)\)
trace. It is not freely selectable.

For each \(\lambda\), let \(P_\lambda\) be the complete outgoing
Dirichlet solver outside the smooth undrilled \(C_\lambda^H\), and put
\[
e_\lambda=
\big(P_\lambda[g_0\circ\Xi_\lambda^{-1}]\big)\circ\Xi_\lambda,\qquad
\widetilde s_\lambda=
\begin{cases}
s_0,&x\in I,\\
e_\lambda,&x\in\Omega\setminus\overline C.
\end{cases}                                                   \tag{7.1}
\]
Both traces on \(A_0^H\) equal \(g_0\). The Sobolev gluing theorem
(also obtained by distributional differentiation of two equal-trace
pieces) proves \(\widetilde s_\lambda\in H^1(\Omega)\).
It vanishes on every material wall: interior walls use \(s_0=0\);
exposed housing uses the zero part of \(g_0\). No material lifting is
missing. At zero, exterior uniqueness gives \(e_0=s_0\) outside \(C\);
hence \(\widetilde s_0=s_0\). Its exterior is exactly outgoing and
satisfies the full sphere condition. It matches all cut values, while
the conormal mismatch is kept below.

Define the pulled flux-density map
\[
\widetilde\Lambda_\lambda g=
J_\lambda^H\big[\partial_{\nu_H}P_\lambda
                      (g\circ\Xi_\lambda^{-1})\big]\circ\Xi_\lambda .
\]
This is the EXTERIOR housing DtN, so no inversion of a bounded-fluid
Dirichlet problem is hidden here. Let
\(\kappa_0^I=n_I\cdot\nabla s_0\) on \(A_0^H\), \(n_I=\nu_{H,0}\).
Because \(u_0=H_0+P_0g_0\) outside and \(s_0=u_0\) inside,
\[
\kappa_0^I=\widetilde q_0+\widetilde\Lambda_0g_0.                \tag{7.2}
\]
Interior integration by parts at zero and exterior integration at
\(\lambda\) give
\[
\mathcal B_\lambda(\widetilde s_\lambda,t)
=D_\lambda^I(s_0,t)+
\langle\kappa_0^I-\widetilde\Lambda_\lambda g_0,t|_{A_0^H}\rangle.
\]
Subtract from \(\mathfrak r_\lambda\) to obtain exactly (S).
The brackets are weak boundary pairings wherever needed. This is a
construction, not a definition of \(\widetilde s\) as the unknown exact
solution.

For additional clarity, the same residual has strong piecewise data
\[
f_\lambda=
\operatorname{div}[(C_\lambda-I_3)\nabla s_0]
                       +k^2(j_\lambda-1)s_0\quad\hbox{in }I,
\]
\[
d_\lambda=
\widetilde q_\lambda+\widetilde\Lambda_\lambda g_0
                       -n_I\cdot C_\lambda\nabla s_0
                                      \quad\hbox{on }A_0^H,   \tag{7.3}
\]
so \(\ell_\lambda(t)=\int_I f_\lambda t+\langle d_\lambda,t\rangle\).
When the divergence is integrated back, its boundary flux cancels the
additional \(n_I\cdot(C_\lambda-I_3)\nabla s_0\) in \(d_\lambda\);
one recovers (S). In particular it would be wrong to use the volume
form in (S) together with \(d_\lambda\) without this correction.
Every artificial subdivision of \(I\) must likewise retain both
conormal sides. Smoothness of \(s_0\) on the fluid side justifies
these formulas locally; their distributional version needs only
the stated \(H^1\) formulation.

Let \(\mathcal P_\lambda^Yg=\mathcal O e_\lambda(g)\), and
\(\mathcal G_\lambda=\operatorname{Obs}(U_{B_\lambda}-U_{C_\lambda^H})\).
Since \(s_\lambda-\widetilde s_\lambda=\mathcal B_\lambda^{-1}\ell_\lambda\),
\[
F_\lambda-F_0=
(\mathcal G_\lambda-\mathcal G_0)
-(\mathcal P_\lambda^Y-\mathcal P_0^Y)g_0
                      -\mathcal O\mathcal B_\lambda^{-1}\ell_\lambda .
                                                               \tag{7.4}
\]
The entire zero-point correction is zero. The first two terms form
one explicit exterior comparison, not unrelated arbitrary outputs.
Every mouth uses the SAME \(P_\lambda\). Formula (7.4) is valid on
the whole geometric interval, without a moment-complement assumption.

As a comparison check, the even simpler globally admissible choice
\(\widetilde s_\lambda=u_0-V_\lambda^H\) has
\(\ell_\lambda=-(\mathcal B_\lambda-\mathcal B_0)u_0\).
Its exterior comparison is \(-Q_\lambda\), so it recovers W7 R.1
exactly. It gives no norm gain. The piecewise choice (7.1) differs
substantively: its exterior solves the new homogeneous problem exactly,
and its volume defect is confined to \(I\); it pays for that change
with the explicit full exterior conormal defect (7.3).

## 8. Quantitative screening of the different comparison

The induced dual from (S) on an interior patch is obtained from (4.2)
by replacing
\[
P_\lambda\longmapsto -(C_\lambda-I_3)\nabla s_0,\qquad
q_\lambda\longmapsto k^2(j_\lambda-1)s_0,\qquad
\beta_\lambda\longmapsto
b_\lambda^{\rm comp}:=\widetilde q_\lambda-\widetilde q_0+
                 (\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0.
                                                               \tag{8.1}
\]
For a cap density in \(L^2\) this gives (4.3) with these replacements.
For a general boundary functional the last term is, exactly,
\[
\frac{\|\tau\mapsto\langle b_\lambda^{\rm comp},
                          E_p\tau|_{A_0^H}\rangle\|}
 {|A_p|\rho_p};
                                                               \tag{8.2}
\]
one cannot assert an \(L^2\) density for a generic \(H^{1/2}\) datum.
This qualification matters for a cap trace extended by zero through
the blocked housing. Physical smoothness in the original fluid does
not automatically make that extension a globally smooth housing datum.

Some actual old-field norm information IS supplied. Let
\(\mathcal K=I\cap\operatorname{supp}W\). The supported cavity functions
vanish there. In the original endpoint source representation only,
write \(u_0=v_{{\rm bg},0}+w_0^{\rm phys}\alpha_0\) and
\(\gamma_0=t_h\alpha_0\), \(t_h=h^3e^{-\mu_{\rm ch}/h}\).
BE009 (4.2), (5.4) and AFFC's fixed-box bounds, with their actual
root-map norm conversions, give constants for this old design such that
\[
\|s_0\|_{H^1(\mathcal K)}
\le h^{3/2}\left[C_{\rm bg}
+\sqrt3 C_{\rm lift}\frac{C_c+e_c(h)}{t_h}\right],\qquad
|\gamma_0|\le C_c+e_c(h).                                    \tag{8.3}
\]
Here \(C_c=\sup_{K_\beta\times K_A}|(A-ikG)^{-1}b_{\rm load}|\);
\(e_c(h)=2(\Delta_b+k\Delta_G C_c)/(kg_K)\), exactly as in AFFC (6.6).
For (8.3), the physical lift is compared with the supported physical
mode; that mode is zero on \(\mathcal K\). The three-column bound follows
by Cauchy–Schwarz. The root is \(O(h^3)\), already inside its original
ball. The displayed constants retain \(k\) and the original conversion
factors; they are not new universal constants.

On the OLD receiver, BE009 (6.4) gives the sharper lift bound
\(C h^{3/2}e^{-\mu_{\rm ch}/h}\). After multiplication by
\(\alpha_0=\gamma_0/t_h\), its factor becomes \(C h^{-3/2}|\gamma_0|\),
not \(Ch^{3/2}|\gamma_0|\). The actual \(W\)-band is not proved to lie
entirely in that receiver: it can include earlier terminal or curved
tube portions. Hence this sharper estimate cannot replace (8.3) on
the whole support. Within the old tubes its weighted estimate carries
the actual local weight and inlet/exit normalization, as read in §6.

The old trace itself has the finite bound
\[
\|g_0\|_{L^1(\Gamma_0)}
\le\sqrt3(C_c+e_c(h))M_{\rm TV}+C_{\rm bg,tr}h^3.               \tag{8.4}
\]
This follows from
\(g_0\,dS=\sum_{j=1}^3\gamma_{0,j}\mu_{h,j}+d\nu_{\rm bg}\),
with all three original measures and the background. It is useful
for separated observation, but does not bound the boundary
\((\widetilde\Lambda_\lambda-\widetilde\Lambda_0)g_0\)
in (8.2): the DtN has positive differential order.
Thus neither an aperture mass nor its total variation is silently used
as the needed \(H^{1/2}\) or conormal bound.

Equations (2.2), (8.3) and
\(\|C_\lambda-I_3\|\le e^{5K_\lambda}-1\),
\(\|j_\lambda-1\|\le e^{3K_\lambda}-1\)
give a genuine finite majorant for the interior part of (8.1).
They have not been shown to pay \(S/48\). In particular the selector
does not compare \(a/t_h\), the combined cap/volume defect, or the
transported full cut norm with this budget. A possibly huge upper bound
does not prove the actual quantity large; the cap and volume terms in
(S) may cancel when coupled through the complete receiver.

For separated output the exact cap reconstruction is
\[
\mathcal P_\lambda^Y g_0=
\int_{\Gamma_0}K_\lambda(y)g_0(y)J_\lambda^H(y)\,dS_y,
\quad K_\lambda(y)=\operatorname{Obs}P_{\lambda,\Xi_\lambda y}.
                                                               \tag{8.5}
\]
On a cap chart this has physical factor \(A_p\rho_p^2\), with its
full chart Jacobian, when the trace field is \(A_p\) times its scaled
trace. Thus changing \(A_p\) cancels between (4.2), the solution
reconstruction and (8.5); it is not a new physical attenuation.
All \(Y^*\) functionals may be applied to (8.5), retaining all angular
and annular modes and cross-mouth correlation.

The unproved quantity is consequently more specific than an unspecified
derivative constant: it is the energy-dual size and matched propagation
of the COMBINED vector-gradient, mass, and cap-conormal functional
(8.1), with its common exterior comparison in (7.4), on the frozen
interval. The original selector pays \(E_+(h)\), trace-mass errors,
Gram and source geometry on a fixed-housing retuned box; it neither
contains this functional nor bounds a derivative of its \(C^0\) errors.
No new \(h_0,\delta_0\), or smaller amplitude is substituted.

## 9. Stress tests and limits of the conclusions

Three proposed shortcuts were tested.

1. Dropping the virtual-cap jump is inconsistent with (6.1)–(6.2).
   Its missing term is explicitly \(-\int q_H W\cdot\nabla z\).
   The calculation does not assert that this integral is nonzero for
   the actual frozen parameters; it shows that the derivation must keep it.
2. Matching only values makes (7.1) \(H^1\), but does not make
   (7.3) vanish. Assuming equality of conormals is precisely an extra
   equation. No actual lower bound on that mismatch was found.
3. Using the small cap support twice pays the old complementary
   background. It does not pay (8.3), (8.2), or the full transpose
   field. Normalizing the field by another \(A_p\) cannot alter (3.3)
   and (8.5) jointly.

These checks refute no actual path and establish no certificate-class
impossibility. They leave a lack of a sufficient calibrated estimate.
The current outcome is therefore D, not C. It is also not B: the
local inequalities have remaining field norms and uncalibrated
finite-cell/receiver constants, and no rigorously priced portion of
the total response budget has been obtained.

## 10. Final scoped component proposition and conditional consumer

Under the frozen source, geometry and field hypotheses in
MATHEMATICAL_STATEMENT.md, equations (1.1)–(8.5) establish:
the repaired fixed physical moments and separation; the exact actual
forcing and cap derivative; the complete limiting energy inverse and
the finite-cell induced functional; corrected two-sided cut and
localization laws; the cap Wronskian cancellation; and the explicit
old-interior/moved-exterior comparison with residual (S).
Their proofs are the computations in §§1–8. No complement inverse
on the collar is used.

For any full response certificate obtained later, the downstream
arithmetic is already fixed:
\[
\|F_a\|_X\le S/32+S/48=5S/96,\qquad
e_{\rm in}/2-5S/96\ge S/1280>0.
\]
The complete field varies continuously along the legal compact
source-plus-collar path by local inverse continuity. If the unpaid
response bound held, the first actual half-level would exist and have
\(e_{\rm out}=e_{\rm in}/2\ge203S/3840>0\), with costs charged only
through that level. At intermediate collar parameters the residual is
\(F_\lambda-Q_{\rm tail}(\lambda)\), not \(F_\lambda\).

That implication is conditional. This component package has no
certified half-level, response payment, new endpoint or endpoint
reentry. FIRST_UNPROVED_ARROW.md records the first missing estimate
in the calculation, and RANGE_AND_BUDGET.md records the unpaid
consumer and exact inherited scope.
