# Scoped proof and verification index

Every entry is limited to its exact submitted statement and complete proof. Native verifier acceptance is author-side evidence, not final cross-device certification or a proof of the original terminal alternative. Definitions referenced in a statement are supplied by its linked full proof.

## primary/C10_flat_family_v1

[Full proof](proofs/primary/C10_flat_family_v1/proof.md) · [Exact request](proofs/primary/C10_flat_family_v1/request.json) · [Actual verifier result](proofs/primary/C10_flat_family_v1/verification.json)

Native run: `20260908T022146Z_f16d795387c6`. Accepted without critical errors or gaps: `true`.

With the explicit constants and parametrizations in the accompanying complete proof, the following scoped theorem and hostile construction hold.

Fix the original k>0 and d in S^2. There are epsilon>0, smooth real parameter functions v(t), theta(t), and two smooth-parameter families of distinct strictly nested admissible real analytic obstacles D_a(t),D_b(t), |t|<epsilon, based at the transverse degree-0/3 seed, with the following property. Under the same exact mixed incidence

I_t(x)=(1-t) exp(i theta(t)) q_(0,v(t))(kx)+t exp(i k x dot d),

their actual physical sound-soft far-field patterns A_a(t),A_b(t) satisfy, for every N,m>=0,

||A_a(t)-A_b(t)||_(C^m(S^2)) <= C_(N,m) |t|^N.

The difference is smooth and all of its parameter derivatives at zero vanish. The two boundary families realize all of the formal jets from the preceding theorem; their first graph coefficients are not both zero. For nonzero t, dividing the fields by t yields the same flat estimate (with different constants) for incidence exp(i k x dot d)+(1-t)exp(i theta(t))q_(0,v(t))(kx)/t.

No equality of far fields at any nonzero t is asserted. The finite auxiliary incident part has not been eliminated. This is neither terminal alternative A nor B.

The complete proof also establishes that the auxiliary full-composition equation u(t,z-u(t,z))=t exp(z), u(0,z)=0, has unique entire-coefficient formal jets with identity derivative, divergent parameter series, and no exact entire solution for any fixed nonzero t. Its smooth cutoff realization has a flat but nonzero residual. This hostile example is not a scattering model.

## primary/C11_shape_size_v2

[Full proof](proofs/primary/C11_shape_size_v2/proof.md) · [Exact request](proofs/primary/C11_shape_size_v2/request.json) · [Actual verifier result](proofs/primary/C11_shape_size_v2/verification.json)

Native run: `20260908T023838Z_f958fdfbc25a`. Accepted without critical errors or gaps: `true`.

With all exact annular constants and first-order equations defined in the accompanying complete proof, the following scoped quantitative theorem holds.

Fix the original $k>0$ and $d\in S^2$. For any $v\in J$, any complex phase $\gamma$ of modulus one, and the corresponding exact degree0/3 seed, suppose real smooth first radial displacements $h_a,h_b$ and an outgoing first field correction solve both complete first-order Dirichlet equations for incident derivative $p_d-\gamma q_{0,v}(kx)$. Then

\[
 \left(\frac1{4\pi}\int_{S^2}|h_a(\omega)|^2\,d\omega\right)^{1/2}
 > \frac{5\cdot10^{13}}{k}.
\tag{47}
\]

Moreover the normalized spherical mean has absolute value less than $2\cdot10^6/k$, while

\[
 \max_{S^2} h_a>5\cdot10^{11}/k,
 \qquad \min_{S^2} h_a<-5\cdot10^{11}/k.
\tag{49}
\]

In particular, the compatible C7/C8 displacements and the first derivatives of any actual family with those jets have both positive and negative normal speeds of this size. These inequalities are about the derivative at the seed only. They neither exclude nonlinear bending of the family nor bound its total continuation interval without additional hypotheses.

## primary/C12_phase_geometry_v1

[Full proof](proofs/primary/C12_phase_geometry_v1/proof.md) · [Exact request](proofs/primary/C12_phase_geometry_v1/request.json) · [Actual verifier result](proofs/primary/C12_phase_geometry_v1/verification.json)

Native run: `20260908T030656Z_d65c252475f4`. Accepted without critical errors or gaps: `true`.

Fix the original k>0 and d in S^2. The following two scoped results hold, with normalized wavenumber1 formulas and their exact dilation to the original k supplied in the proof.

(1) A physical coefficient-one plane-scattering family of balls translated along d has scattered traces on a fixed enclosing centered sphere that depend analytically on the translation parameter in every C^m norm. Every Taylor coefficient at zero is entire in centered angular mu and extends as an outgoing coefficient field to every positive centered radius. For every nonzero sufficiently small translation, the exact angular trace is not entire. The balls remain admissible. They are not asserted to have equal far fields.

(2) For the exact outgoing spherical Dirichlet-to-Neumann map T_r and any complex polynomial g(mu) nonzero on the real sphere, C_g h=Im(T_r(g h)/g), initially for real smooth axisymmetric h, extends boundedly on real L2 and each fixed Sobolev space with no positive derivative loss. If a Helmholtz seed vanishes on that sphere with radial derivative g and a first total perturbation q+w (q regular, w outgoing) has trace -g h, then the real second-displacement change Htilde=H-2h Re(T_r(g h)/g)-2h²/r transforms its second-order boundary equation exactly into V2+g Htilde+2h Q_r q-2i g h C_g h=0, where Q_r q=partial_r q-T_r q. Its displayed phase source has the stated order-zero product bounds. The same formula applies at each of two seed spheres and leaves their linearized elimination unchanged.

The real change of H contains an order-one operator; no integrated coordinate transformation, nonlinear inverse, exact nonzero-parameter pair, pure-plane continuation, or terminal A/B is claimed.

## primary/C13_phase_chart_obstruction_v1

[Full proof](proofs/primary/C13_phase_chart_obstruction_v1/proof.md) · [Exact request](proofs/primary/C13_phase_chart_obstruction_v1/request.json) · [Actual verifier result](proofs/primary/C13_phase_chart_obstruction_v1/verification.json)

Native run: `20260908T034517Z_d3c1a55aad25`. Accepted without critical errors or gaps: `true`.

For the explicit degree-zero/degree-three annular seed with any fixed real amplitude v and unit complex phase, normalized radii $a=-\pi+\sqrt{\pi^2+P}$, $b=a+2\pi$, $P=(-15+\sqrt{160\pi^2-375})/4$, and its exact dilation to the originally fixed k>0,d, the following scoped conclusions hold.

1. On sufficiently small fixed finite complex radial and angular field neighborhoods, the two real boundary equations have unique real analytic radial roots. The roots and the two remaining imaginary phase residuals depend real analytically on the field, with no angular-domain loss in the root construction. For actual Helmholtz fields on the moving annulus, vanishing of a fixed codimension-one projection of the phase residuals is equivalent to their full vanishing. The candidate graphs are positive, strictly nested, and bound admissible real analytic obstacles. Any given incident/outgoing decomposition is unchanged.

2. For any sufficiently smooth normal motion of a physical zero-Dirichlet boundary with nonvanishing complex normal derivative g, normal speed h, and surface Jacobian J, put $q=\partial_t I$, $Qq=\partial_\nu q-Tq$, $B_g h=\operatorname{Re}(T(gh)/g)$, $C_g h=\operatorname{Im}(T(gh)/g)$, $\mathcal H=\operatorname{div}_\Gamma\nu$, and $m=h|g|^2J$, where T is the instantaneous outgoing Dirichlet-to-Neumann map. With material dots and $V_2=\partial_t^2U$ the Eulerian second derivative, the exact identities are $\dot g=Qq-T(gh)-\mathcal Hgh$, $\dot J=\mathcal HhJ$, $\dot\theta=\operatorname{Im}(Qq/g)-C_g h$, $\dot m/(|g|^2J)=\dot h-2h B_g h-\mathcal Hh^2+2h\operatorname{Re}(Qq/g)$, and $V_2+g\dot m/(|g|^2J)+2igh\dot\theta=0$. At a sphere this identifies the quadratic real displacement change with an actual material density. These identities are conditional on a smooth physical family and do not assert its existence.

3. In the real-root chart at the seed, the actual outgoing zero-incident variations $E_a(-g_a h)$ in rotated coordinates (physical variations $\gamma E_a(-g_a h)$), for real polynomial h, have zero inner phase derivative and outer phase derivative Lh=-Im P(g_a h)+beta Y Re P(g_a h). Use $\|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2$ in the normalized orthonormal Legendre basis. For every real spectral norm pair $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$ with $\tau-\sigma<\log(b/a)$, this operator is compact and has real polynomial unit input sequences with output tending to zero, even after imposing arbitrarily many fixed finite scalar gauges. Consequently finite control columns and bounded invertible coordinate changes cannot yield a bounded left inverse, and a differentiable nonlinear inverse with bounded derivative in those norms is impossible whenever the corresponding nonlinear map is defined and differentiable there. This includes every fixed finite Sobolev loss at equal exponential weights.

These conclusions establish an actual local geometric reduction and an exact physical obstruction to finite-loss coupled inversion. They do not exclude inversion in more singular or geometry-dependent analytic spaces, do not integrate the formal or smooth-flat annular family into an exact nonlinear equal-data family, do not eliminate the auxiliary incident modes, and do not resolve terminal alternative A or B.

## primary/C1_spectral_v1

[Full proof](proofs/primary/C1_spectral_v1/proof.md) · [Exact request](proofs/primary/C1_spectral_v1/request.json) · [Actual verifier result](proofs/primary/C1_spectral_v1/verification.json)

Native run: `20260907T222746Z_46c11fa039a5`. Accepted without critical errors or gaps: `true`.

Fix the prescribed (k>0) and (d\in S^2). Let (D_1,D_2\subset\mathbb R^3) be bounded open sets with (C^\infty) boundary and connected exteriors (G_j=\mathbb R^3\setminus\overline{D_j}). Neither the obstacles nor their boundaries are required to be connected. For the same coefficient-one incident plane wave (e^{ikx\cdot d}), suppose their physical sound-soft scattered fields are outgoing and their full complex far-field functions agree, in the same normalization.

Define (E) and (\Omega_j) by (2). For every nonempty connected component (V) of either (\Omega_j), the restrictions of (\Re U_j,\Im U_j) are independent real (H^1_0(V)) eigenfunctions at eigenvalue (k^2). Consequently,
\[
\dim_{\mathbb R}\ker(-\Delta_V-k^2)\geq2,
\qquad \lambda_1(V)<k^2,
\qquad \lambda_3(V)\leq k^2,
\qquad |V|\geq \frac{8\pi^4}{3k^3}. \tag{4}
\]
Each (\Omega_j) has finitely many connected components. If (D_1\ne D_2), at least one such component exists.

In particular, suppose additionally that admissible obstacles (D_-,D_+) satisfy
\[
\overline{D_-}\subset\overline{D_j}\subset\overline{D_+}
\quad(j=1,2),\qquad
|D_+\setminus\overline{D_-}|<\frac{8\pi^4}{3k^3}.
\tag{5}
\]
Then equality of the stated far fields implies (D_1=D_2). The additional bracketing and volume assumptions (5) are part of this last assertion only. The theorem does not establish universal uniqueness without (5), and does not construct a counterexample to it.

## primary/C2_multipoles_v1

[Full proof](proofs/primary/C2_multipoles_v1/proof.md) · [Exact request](proofs/primary/C2_multipoles_v1/request.json) · [Actual verifier result](proofs/primary/C2_multipoles_v1/verification.json)

Native run: `20260907T224003Z_bc4765521f1f`. Accepted without critical errors or gaps: `true`.

For every fixed (k>0) and (d\in S^2), every nonnegative integer (M), and every polynomial (P\in\mathbb C[x_1,x_2,x_3,r]) such that
\[
A(x)=P(x,|x|)/|x|^M\longrightarrow0
\quad\text{as }|x|\to\infty,
\]
the function
\[
W(x)=e^{ikx\cdot d}+e^{ik|x|}A(x),\qquad x\ne0,
\]
does not vanish identically on any nonempty compact (C^1) embedded two-dimensional manifold without boundary in (\mathbb R^3\setminus\{0\}).

Consequently, for a nonempty bounded open obstacle (D\subset\mathbb R^3) with (C^\infty) boundary and connected exterior, the physical sound-soft scattered field for the same coefficient-one plane wave (e^{ikx\cdot d}) cannot agree outside a sufficiently large ball with a finite sum of outgoing spherical multipoles about any center (a\in D). No connectedness of (D) or of its boundary is assumed.

This is a restriction on finite multipole representations. It does not assert that a general outgoing field has no compact nodal surface, and it does not resolve either alternative in the terminal inverse-obstacle problem.

## primary/C3_countable_v1

[Full proof](proofs/primary/C3_countable_v1/proof.md) · [Exact request](proofs/primary/C3_countable_v1/request.json) · [Actual verifier result](proofs/primary/C3_countable_v1/verification.json)

Native run: `20260907T230417Z_02dcd6a9f97b`. Accepted without critical errors or gaps: `true`.

Fix exactly $k>0$ and $d\in S^2$. For a bounded open set $D\subset\mathbb R^3$ with $C^\infty$ boundary and connected exterior $\mathbb R^3\setminus\overline D$, let $U_D=e^{ikx\cdot d}+u_D^s$ be the physical sound-soft total field with outgoing scattered field, and let $U_D^\infty(\widehat x;d,k)$ be its full complex far field in a fixed common normalization. No connectedness of $D$ or its boundary is imposed, and no geometric, size, topology, spectral, or finite-parameter restriction is added.

For every function $F:S^2\to\mathbb C$, the set
\[
\mathcal F_{k,d}(F)=
\left\{D:U_D^\infty(\widehat x;d,k)=F(\widehat x)
\text{ for every }\widehat x\in S^2\right\}
\]
of these admissible obstacles is at most countable.

This is a countability assertion, not a singleton assertion. It does not resolve universal uniqueness or produce a distinct pair with equal far fields.

## primary/C4_angles_v1

[Full proof](proofs/primary/C4_angles_v1/proof.md) · [Exact request](proofs/primary/C4_angles_v1/request.json) · [Actual verifier result](proofs/primary/C4_angles_v1/verification.json)

Native run: `20260907T232106Z_00e5c9ee64ae`. Accepted without critical errors or gaps: `true`.

Fix exactly k>0 and d in S^2, with incident field exp(i k x dot d) of coefficient one. An admissible obstacle D is an arbitrary bounded open subset of R^3 with C-infinity one-sided boundary and connected exterior; D and its boundary need not be connected. Let U_D be its physical outgoing sound-soft total field.

For each nonempty admissible D, U_D has finite Taylor vanishing order at every boundary point, bounded uniformly by a finite integer M_D depending on D.

Suppose two such obstacles D1,D2 have equal full complex far fields at this fixed k,d, in the same normalization. Let E be the unbounded connected component of their common exterior. At every point p in boundary(D1) intersect boundary(D2) intersect boundary(E) where the two boundary surfaces meet transversely, the acute dihedral angle alpha(p) between their tangent planes is a rational multiple of pi. The reduced denominator of alpha(p)/pi is at most the vanishing order of each U_Dj at p, hence at most min(M_D1,M_D2). The angle is constant on every connected subset of the visible transverse intersection set.

This is a scoped necessary condition, not a universal uniqueness theorem or a counterexample. It makes no claim that any transverse visible intersection exists.

## primary/C5_range_index_v1

[Full proof](proofs/primary/C5_range_index_v1/proof.md) · [Exact request](proofs/primary/C5_range_index_v1/request.json) · [Actual verifier result](proofs/primary/C5_range_index_v1/verification.json)

Native run: `20260908T000841Z_2050937e746b`. Accepted without critical errors or gaps: `true`.

With all constants, basis, operators and incident forcing explicitly defined in the supplied full proof, the following exact scoped theorem holds:

For the explicit degree-0/degree-3 annular seed above and $Y=P_3(\omega\cdot d)$, the full real shape operator (1), reweighted as (6), defines a bounded closed-range operator on real $\ell^2$ with finite kernel and cokernel and index $-3$. Thus its cokernel has dimension at least three.

The constant cokernel condition is automatically satisfied by every finite entire incident perturbation. After this automatic condition is removed, at least two linearly independent real compatibility conditions remain on finite incident perturbations. In particular, there exist finite entire incident perturbations whose forcing (9) is outside $\operatorname{Ran}\mathcal A$.

Every real smooth axisymmetric inner displacement satisfying the physical first-order equation (4) must satisfy all these weighted range conditions. These conclusions do not decide membership for the particular coefficient-one plane-wave forcing and do not establish nonlinear continuation to that plane wave.

## primary/C6_plane_range_v1

[Full proof](proofs/primary/C6_plane_range_v1/proof.md) · [Exact request](proofs/primary/C6_plane_range_v1/request.json) · [Actual verifier result](proofs/primary/C6_plane_range_v1/verification.json)

Native run: `20260908T002732Z_19c896b48edc`. Accepted without critical errors or gaps: `true`.

With the explicit constants, functions and derivative equations defined in the accompanying full proof, the following scoped theorem holds.

Let the original prescribed wavenumber be $k>0$ and incident direction be $d\in S^2$. Let $a,b,f_0,f_3,Y$ be the explicit constants and functions defined and proved above at dimensionless wavenumber1. Put
\[
 U_0(x)=f_0(k|x|)+i f_3(k|x|)P_3(\widehat x\cdot d),
\]
and let $q_0$ be its finite entire incident part, with outgoing remainder, in the exterior of the ball of radius $a/k$. Both spheres of radii $a/k,b/k$ are zero surfaces.

For the first-order incident perturbation $q(x)=e^{ikx\cdot d}-q_0(x)$, there are no real smooth radial boundary displacements on these two spheres and outgoing Helmholtz field perturbation satisfying both first-order Dirichlet trace equations. This holds without imposing axisymmetry on the displacements. Equivalently, the prescribed-plane forcing fails the exact full weighted range condition at this axis-aligned degree0/3 seed. In particular no differentiable deformation with these boundary and field derivatives can start from this seed with incident derivative $e^{ikx\cdot d}-q_0$.

This is a scoped obstruction to one explicit construction path. It proves neither terminal A nor terminal B; other seeds, other incident paths and nondifferentiable or global constructions are not resolved.

## primary/C7_seed_repair_v1

[Full proof](proofs/primary/C7_seed_repair_v1/proof.md) · [Exact request](proofs/primary/C7_seed_repair_v1/request.json) · [Actual verifier result](proofs/primary/C7_seed_repair_v1/verification.json)

Native run: `20260908T005328Z_358653a3b7e9`. Accepted without critical errors or gaps: `true`.

With all constants, fields and derivative equations defined explicitly in the accompanying full proof, the following exact scoped theorem holds.

Fix the original $k>0$ and $d\in S^2$. With the explicit constants $a,b$ and radial functions $f_0,f_3$ defined above, there exist
\[
 5.8658<v_*<5.8660,\qquad \gamma\in\mathbb C,\quad|\gamma|=1,
\]
such that the auxiliary seed
\[
 U_0(x)=\gamma\big(f_0(k|x|)+iv_* f_3(k|x|)P_3(\widehat x\cdot d)\big)
\]
vanishes on both spheres of radii $a/k,b/k$ and has a finite entire incident part $q_0$ plus an outgoing remainder. For the exact incident derivative
$q(x)=e^{ikx\cdot d}-q_0(x)$, there exist real analytic radial boundary displacements $h_a,h_b$, not both zero, and an actual outgoing Helmholtz perturbation $w$ satisfying both first-order Dirichlet equations
\[
 (q+w)|_{r=a/k}+h_a\partial_rU_0|_{r=a/k}=0,\qquad
 (q+w)|_{r=b/k}+h_b\partial_rU_0|_{r=b/k}=0.
\]
The displacements are axisymmetric about $d$.

This is exact linear compatibility at a modified auxiliary seed. It is not an integrated deformation, equality of actual far fields for distinct obstacles under the pure plane, or either terminal alternative A or B. Nonlinear solvability and continuation to pure coefficient-one plane incidence remain unresolved.

## primary/C8_transversality_v1

[Full proof](proofs/primary/C8_transversality_v1/proof.md) · [Exact request](proofs/primary/C8_transversality_v1/request.json) · [Actual verifier result](proofs/primary/C8_transversality_v1/verification.json)

Native run: `20260908T012159Z_a05c3b66e369`. Accepted without critical errors or gaps: `true`.

With all explicit annular constants, operators, finite charts and exact infinite Schur corrections defined in the accompanying full proof, the following scoped theorem holds.

For the explicit annular degree0/3 seed, direction $d$ and amplitude interval $J=[5.8658,5.8660]$ defined above, the true infinite plane-forcing compatibility matrix $\widehat R_v$ has exactly one zero of its determinant in $J$. That amplitude $v_*$ lies in the interior and satisfies
\[
 (\det\widehat R)'(v_*)>0,\qquad \operatorname{rank}\widehat R_{v_*}=1.
\]
For either unit kernel vector $(\cos\theta_*,\sin\theta_*)$ at that amplitude, the map
\[
 (v,\theta)\longmapsto
 \widehat R_v(\cos\theta,\sin\theta)^t
\]
has an invertible real2 by2 derivative at $(v_*,\theta_*)$. Thus amplitude and overall incident phase give transverse control of the two exact linear compatibility conditions.

The corresponding analytic first-order boundary perturbation exists by the preceding complete repair theorem, for every original fixed $k>0$ after its exact scaling. This result establishes transversality only. It does not integrate the physical nonlinear deformation, continue a mixed incident field to the pure coefficient-one plane, or resolve terminal A or B.

## primary/C9_formal_jets_v1

[Full proof](proofs/primary/C9_formal_jets_v1/proof.md) · [Exact request](proofs/primary/C9_formal_jets_v1/request.json) · [Actual verifier result](proofs/primary/C9_formal_jets_v1/verification.json)

Native run: `20260908T015146Z_41e578f9cbbb`. Accepted without critical errors or gaps: `true`.

With all explicit annular constants, entire angular spaces, field and radius parametrizations defined in the accompanying full proof, the following scoped formal-series theorem holds.

Fix the original $k>0$ and $d\in S^2$. At either phase of the unique transverse amplitude seed from C8, with a fixed real representative of that initial phase, there exist unique real formal amplitude and phase series $v(t),\theta(t)$, formal radial graph series about radii $a/k,b/k$, and a common formal Helmholtz field whose incident part is exactly
\[
 (1-t)e^{i\theta(t)}q_{0,v(t)}(kx)+t e^{ikx\cdot d},
\]
with outgoing remainder coefficient by coefficient, such that every coefficient of both composed Dirichlet boundary traces vanishes. All angular boundary coefficients are entire in $\mu=\omega\cdot d$ and real on the real line. Every outgoing coefficient is an actual outgoing Helmholtz solution, smooth at all positive radii after the appropriate scaling. The first boundary coefficients are not both zero.

Uniqueness means uniqueness of these formal coefficients for the chosen initial phase and the specified radius/field parametrization(39)--(40). For each finite truncation order, the boundary graphs are actual real analytic, strictly nested admissible surfaces for sufficiently small real $t$, and the common field's boundary traces vanish to that finite order.

No convergence of the full series in $t$ is claimed. The theorem does not give a nonlinear exact pair with equal pure-plane far fields and does not resolve either terminal alternative A or B.

## secondary/candidate_angular_v1

[Full proof](proofs/secondary/candidate_angular_v1/proof.md) · [Exact request](proofs/secondary/candidate_angular_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_angular_v1/verification.json)

Native run: `20260907T231545Z_eb7621e49562`. Accepted without critical errors or gaps: `true`.

For every \(p\in\mathbb S^2\), there are distinct unitary operators \(S_1,S_2\) on \(L^2(\mathbb S^2)\) such that:

1. \(S_j-I\) has a real-analytic complex-valued kernel \(A_j(\theta,\eta)\) satisfying the reciprocity symmetry
\[
A_j(\theta,\eta)=A_j(-\eta,-\theta).
\]
2. \(S_1-S_2\) is injective on \(L^2(\mathbb S^2)\).
3. Their natural identity-plus-smoothing extensions to distributions have the finite-dimensional nonsmooth kernel
\[
\ker_{\mathcal D'(\mathbb S^2)}(S_1-S_2)
=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]

Consequently analyticity, this reciprocity symmetry, unitarity, and finite-dimensionality of the distributional difference kernel do not imply that the kernel consists of smooth functions, and do not exclude agreement on a Dirac incoming direction.

## secondary/candidate_complex_source_v1

[Full proof](proofs/secondary/candidate_complex_source_v1/proof.md) · [Exact request](proofs/secondary/candidate_complex_source_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_complex_source_v1/verification.json)

Native run: `20260908T010512Z_572b24ae1d08`. Accepted without critical errors or gaps: `true`.

For every originally prescribed $k>0,d\in S^2$ there exist explicit distinct bounded smooth obstacles with connected exteriors, and fields $V_j=e^{ikx\cdot d}+v_j$ smooth up to those exteriors, such that $v_j$ are outgoing exterior Helmholtz solutions with exactly identical full complex far fields, but $V_1\ne V_2$ on a bounded component of their common exterior. Neither field is the physical sound-soft total field of its stated obstacle.

Moreover, on every analytic branch of the aligned complex distance in Definition def:complex_distance, the field $e^{ikx\cdot d}+C e^{ikR}/R$, with any constant $C$, has no nonempty compact embedded $C^1$ boundaryless nodal surface. Thus this single-monopole mechanism cannot be made into a sound-soft counterexample by choosing different compact zero boundaries.

## secondary/candidate_contact_v1

[Full proof](proofs/secondary/candidate_contact_v1/proof.md) · [Exact request](proofs/secondary/candidate_contact_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_contact_v1/verification.json)

Native run: `20260908T011459Z_287d2a3f71d7`. Accepted without critical errors or gaps: `true`.

Fix exactly the prescribed $k>0,d\in S^2$ and coefficient-one incident plane wave. Let $D_1,D_2$ be arbitrary bounded open smooth sound-soft obstacles with connected exteriors, without requiring their bodies or boundaries to be connected. Suppose their outgoing physical solutions have equal full complex far fields. Let $E$ be the unbounded component of their common exterior and set
\[
K=\partial D_1\cap\partial D_2\cap\partial E.
\]
Then $K$ is the disjoint union of finitely many shared whole connected boundary components, on which the obstacle sides agree, and finitely many smooth embedded closed curves of transverse intersection. Along each of these curves the acute dihedral angle is constant, a rational multiple of $\pi$, and its reduced denominator is at most $\min(M_{D_1},M_{D_2})$ for finite boundary-order bounds as proved above. There are no other visible tangent contacts.

In particular, two nested equal-data obstacles can meet only along shared whole boundary components. If their boundaries are both connected, then a distinct nested pair has disjoint boundaries at positive distance. This is a necessary structure theorem; it does not exclude such a strictly separated pair or transverse intersection curves, and does not resolve terminal A or B.

## secondary/candidate_cylindrical_linear_v1

[Full proof](proofs/secondary/candidate_cylindrical_linear_v1/proof.md) · [Exact request](proofs/secondary/candidate_cylindrical_linear_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_cylindrical_linear_v1/verification.json)

Native run: `20260908T030953Z_98c50e33aeb2`. Accepted without critical errors or gaps: `true`.

For the flat product model in Definition def:cylinder-model and every fixed $k>0$ and integer $m\ge1$, sufficiently large $R$ gives an exact real analytic first-order deformation of both concentric model boundaries that preserves equality of their scattered variations while the auxiliary incident field $e^{im\phi}J_0(\kappa_mr)$ is perturbed toward the coefficient-one transverse plane wave $e^{ikr\cos\theta}$. The construction solves every transverse Fourier mode, and the coupled transfer inverse satisfies (C2). This is solely a first-variation theorem for the flat periodic product model: it does not assert a nonlinear family, a three-dimensional Euclidean torus transfer estimate, or either alternative of the original obstacle problem.

## secondary/candidate_finite_fiber_v1

[Full proof](proofs/secondary/candidate_finite_fiber_v1/proof.md) · [Exact request](proofs/secondary/candidate_finite_fiber_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_finite_fiber_v1/verification.json)

Native run: `20260908T013415Z_b42b22bb0e07`. Accepted without critical errors or gaps: `true`.

Fix exactly the originally prescribed $k>0,d\in S^2$ and the coefficient-one incident plane wave. For any specified full complex far-field function $F$, consider all bounded open $C^\infty$ sound-soft obstacles with connected exterior which produce $F$ in one common normalization. No geometric, spectral, diameter, symmetry, nesting, or parametrization condition is imposed.

For every integer $m\ge0$, only finitely many obstacles in this fiber have at most $m$ connected boundary components. In addition, the whole fiber is contained in one ball; its inclusion chains have a uniform finite length bound; and, relative to any fixed member $D_0$, there are only finitely many possible unbounded common exteriors $E(D_0,D)$ and finitely many same-data supersets of $D_0$.

These are finiteness assertions. They do not assert that any nonempty fiber is a singleton, do not provide distinct equal-data obstacles, and do not resolve either original terminal alternative.

## secondary/candidate_finite_sources_v1

[Full proof](proofs/secondary/candidate_finite_sources_v1/proof.md) · [Exact request](proofs/secondary/candidate_finite_sources_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_finite_sources_v1/verification.json)

Native run: `20260908T023700Z_b51c9e0ca7ee`. Accepted without critical errors or gaps: `true`.

Fix exactly the prescribed real $k>0,d\in S^2$. Let $a_1,\ldots,a_N\in\mathbb R^3$ be finitely many centers. For each center choose a finite set of multi-indices $\alpha\in\mathbb N^3$ and complex constants $c_{j,\alpha}$. Then
\[
U(x)=e^{ikx\cdot d}+
\sum_{j=1}^N\sum_\alpha c_{j,\alpha}
\partial_x^\alpha\left(\frac{e^{ik|x-a_j|}}{|x-a_j|}\right)
\]
has no nonempty compact embedded $C^\infty$ two-dimensional manifold without boundary in its zero set away from its centers.

Thus no finite collection of outgoing real point-source multipoles can support a smooth compact sound-soft obstacle boundary for the required coefficient-one incident plane wave. This is an exact obstruction to that entire finite-source class, not universal fixed-incidence uniqueness and not a counterexample. Infinite expansions and general distributed sources remain outside the statement.

## secondary/candidate_multicenter_v1

[Full proof](proofs/secondary/candidate_multicenter_v1/proof.md) · [Exact request](proofs/secondary/candidate_multicenter_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_multicenter_v1/verification.json)

Native run: `20260908T022401Z_2e8e63058d6a`. Accepted without critical errors or gaps: `true`.

Fix exactly the prescribed real $k>0$ and $d\in S^2$. Let $a_1,\ldots,a_N\in\mathbb R^3$ be any finite collection of centers and $C_1,\ldots,C_N\in\mathbb C$ any coefficients. The field
\[
U(x)=e^{ikx\cdot d}+\sum_{j=1}^N C_j\frac{e^{ik|x-a_j|}}{|x-a_j|}
\]
has no nonempty compact embedded $C^\infty$ two-dimensional manifold without boundary in its zero set away from the centers.

Consequently a finite collection of outgoing real point-source monopoles cannot provide even one smooth compact sound-soft obstacle boundary for the exact coefficient-one incident plane wave, and cannot yield alternative B by choosing two such boundaries. This theorem does not constrain arbitrary infinite expansions or distributed outgoing sources and is not alternative A.

## secondary/candidate_multipole_v1

[Full proof](proofs/secondary/candidate_multipole_v1/proof.md) · [Exact request](proofs/secondary/candidate_multipole_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_multipole_v1/verification.json)

Native run: `20260907T224525Z_89a811cc0b7c`. Accepted without critical errors or gaps: `true`.

For every (k>0), (d\in\mathbb S^2), (a\in\mathbb R^3), finite integer (L\ge0), and complex coefficients (c_{\ell m}), the zero set in (\mathbb R^3\setminus\{a\}) of
\[
U(x)=e^{ikx\cdot d}+\sum_{\ell=0}^{L}\sum_{m=-\ell}^{\ell}c_{\ell m}
h_{\ell}^{(1)}(k|x-a|)Y_{\ell m}\!\left(\frac{x-a}{|x-a|}\right)
\]
contains no nonempty compact embedded (C^1) two-dimensional manifold without boundary.

## secondary/candidate_phase_v1

[Full proof](proofs/secondary/candidate_phase_v1/proof.md) · [Exact request](proofs/secondary/candidate_phase_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_phase_v1/verification.json)

Native run: `20260908T005442Z_f911e8444e5a`. Accepted without critical errors or gaps: `true`.

At the originally prescribed $k>0,d\in S^2$, let arbitrary admissible smooth sound-soft obstacles $D_1,D_2$ have equal full complex far fields for the same coefficient-one plane wave. No connectedness of the obstacles or boundaries, and no extra geometric or spectral condition, is assumed.

Define $E,\Omega_j$ as in Lemma lem:physical_independence_and_disagreement. For every nonempty connected component $V$ of either $\Omega_j$, and every nonempty connected component $W$ of
\[
\{x\in V:U_j(x)\ne0\},
\]
there is a closed piecewise $C^1$ curve $\gamma\subset W$ with
\[
\frac1{2\pi}\int_\gamma
\operatorname{Im}\left(\frac{\nabla U_j}{U_j}\right)\cdot dx
\in\mathbb Z\setminus\{0\}. \tag{3}
\]
Consequently no such $W$ is simply connected. In particular, if $V$ is simply connected, $U_j$ has a complex zero in its interior. If the obstacles differ, at least one such component $V$ exists. These are necessary conditions, not a uniqueness assertion.

## secondary/candidate_shell_v1

[Full proof](proofs/secondary/candidate_shell_v1/proof.md) · [Exact request](proofs/secondary/candidate_shell_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_shell_v1/verification.json)

Native run: `20260907T230145Z_fbd1a5ea0aed`. Accepted without critical errors or gaps: `true`.

Fix any \(k>0\) and \(d\in\mathbb S^2\), and let \(\varepsilon=1/100\). Suppose \(D_1,D_2\) are bounded open sets with \(C^\infty\) boundaries and connected exteriors satisfying
\[
B_{(\pi-\varepsilon)/k}\subset D_1\subset B_{(\pi+\varepsilon)/k},
\qquad
B_{(2\pi-\varepsilon)/k}\subset D_2\subset B_{(2\pi+\varepsilon)/k}.
\]
No connectedness of the obstacles or their boundaries is assumed. For every \(t\in(0,1]\), their physical sound-soft scattered fields for the same incident field
\[
q_t(x)=(1-t)\frac{\sin(k|x|)}{k|x|}+t e^{ikx\cdot d}
\]
(with the continuous value at \(x=0\)) have different full complex far fields. This includes the coefficient-one plane wave at \(t=1\).

In contrast, at \(t=0\) the particular obstacles \(D_1=B_{\pi/k}\) and \(D_2=B_{2\pi/k}\) have exactly the same, identically zero, far field for that common spherical incident wave.

## secondary/candidate_toroidal_bridge_audit_v1

[Full proof](proofs/secondary/candidate_toroidal_bridge_audit_v1/proof.md) · [Exact request](proofs/secondary/candidate_toroidal_bridge_audit_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_toroidal_bridge_audit_v1/verification.json)

Native run: `20260908T031711Z_9314f141dde9`. Accepted without critical errors or gaps: `true`.

Fix $k>0$ and an integer $m\ge1$. On the flat product $\mathbb R^2\times(\mathbb R/2\pi\mathbb Z)$ with metric $dr^2+r^2d\theta^2+R^2d\phi^2$, take two transverse radii $a=\alpha/\kappa_m$, $b=\beta/\kappa_m$, where $\alpha<\beta$ are consecutive positive zeros of $J_0$ and $\kappa_j^2=k^2-j^2/R^2$. For sufficiently large fixed $R$:

1. The entire-mode first-variation construction in (C11)--(C14) exists for the incident path from $e^{im\phi}J_0(\kappa_m r)$ toward $e^{ikr\cos\theta}$, with real analytic boundary velocities and the inverse bound (C2).
2. Its exact second-order phase-preserving trace condition is (H1)--(H2), and the constant meridian Fourier coefficient of its actual forcing is zero by flux conservation.
3. Nevertheless, the real entire zero-mean forcing $F(\theta)=e^{\cos\theta}-(2\pi)^{-1}\int_0^{2\pi}e^{\cos s}ds$ has no real periodic distributional preimage under $h\mapsto\operatorname{Im}(T_mh)$. Thus analyticity and the constant compatibility condition alone do not imply the required range condition.
4. In the actual Euclidean azimuthal Helmholtz equation the substitution $u_j=\rho^{-1/2}v_j$ gives (H6). The explicitly cutoff diametric Green-mode difference defined in Lemma lem:diametric-green-term has the nonzero asymptotic (H7).

These are auxiliary first-variation and bridge-audit assertions. They neither establish that the special actual second-order forcing is outside the range, nor determine invertibility of the complete Euclidean torus transfer, nor produce a nonlinear family or a resolution of the original alternative A/B.

## secondary/candidate_toroidal_seed_v1

[Full proof](proofs/secondary/candidate_toroidal_seed_v1/proof.md) · [Exact request](proofs/secondary/candidate_toroidal_seed_v1/request.json) · [Actual verifier result](proofs/secondary/candidate_toroidal_seed_v1/verification.json)

Native run: `20260908T025406Z_67412d9cea02`. Accepted without critical errors or gaps: `true`.

At the originally prescribed $k>0$, and for every fixed integer $m\ge1$, there are sufficiently large radii $R$ for which the explicitly defined entire Herglotz field $q_R$ in (T1)--(T2) has two distinct nested bounded real analytic solid-torus obstacles $D_{1,R},D_{2,R}$ with connected exteriors and with $\overline{D_{1,R}}\subset D_{2,R}$, such that:

1. $q_R$ vanishes on both obstacle boundaries, so both obstacles have exactly zero scattered field for this same auxiliary illumination.
2. $q_R$ never vanishes in $V_R=D_{2,R}\setminus\overline{D_{1,R}}$.
3. Its phase winds by $m$ along a longitudinal circle in $V_R$, and its real and imaginary parts there are independent Dirichlet eigenfunctions at $k^2$.
4. Its complex normal derivative is nowhere zero on either boundary, and $\lambda_1(V_R)<k^2$.

The illumination $q_R$ is a smooth Herglotz superposition and is not the required coefficient-one traveling plane wave. This is an auxiliary starting construction, not alternative B.

