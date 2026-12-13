# A lower bound on the second angular Fourier coefficient for two closed Dirichlet walls

## Statement

Let \(D\) be a smooth bounded original sound-soft obstacle of revolution in \(\mathbb R^3\), with connected material, wall and exterior. Fix \(k>0\) and a prescribed incident unit plane directed along \(d\), nonparallel to the rotation axis \(e\). Let \(C\Subset D\) be a smooth solid of revolution about that same axis. Assume the shell \(\Omega=D\setminus\bar C\) is connected. Write \(R=\max_{\bar D}\rho\) for the largest cylindrical radius from the axis, and \(\lambda=k|d-(d\cdot e)e|\).

Suppose the true exterior total of \(D\) continues through its whole wall into this shell as a smooth complex \(W\), solves \((\Delta+k^2)W=VW\) for a real smooth volume coefficient on \(\bar\Omega\), and vanishes on \(\partial C\). Continuation here requires the same outer Cauchy data. It need only be \(C^1\) across the outer wall. Assume the angular dependence of \(V\) has degree at most two, writing on cylindrical circles
\[
      V(\rho,\phi,z)=\sum_{j=-2}^2 V_j(\rho,z)e^{ij\phi},
      \qquad V_j=(2\pi)^{-1}\int_0^{2\pi}V e^{-ij\phi}\,d\phi .
\]
Then
\[
                 \boxed{\ \|V_2\|_{L^\infty(\Omega)}
                           \ \ge\ \lambda^2/4\ }.                       \tag{1}
\]
In particular no smooth volume reaction with only isotropic and first azimuthal orders can place this second wall, regardless of physical strength. The lower bound permits unrestricted strengths in \(V_0,V_1\), any clearance, arbitrary meridian shapes and arbitrary topology consistent with the assumptions. It also applies to sign-changing real coefficients. There is no existence assertion at or above (1).


## Proof

## The observed outer conormal

Let \(q=\partial_\nu U_D\) for the true exterior field. At any point \((R,z_*)\) attaining the maximum meridian radius, its actual \(m\)-th angular Fourier coefficient satisfies
\[
 q_m(R,z_*)=p_c i^m e^{ik(d\cdot e)z_*}
                 (2m/R)J_m(\lambda R)(1+o(1)),
 \qquad \lim_{m\to\infty}(m!|q_m(R,z_*)|)^{1/m}=\lambda R/2.          \tag{2}
\]
The angle origin is the direction of the horizontal incident component and \(p_c\) is a unit translation factor. The fixed-geometry conormal theorem gives the first equality. Its proof normalizes the incident \(m\)-th coefficient at \(\rho=R\); the rescaled scattered mode tends to the unique bounded modified Helmholtz half-plane solution with constant negative boundary value. The normal derivatives of the incident and scattered coefficients add. The second equality follows from the fixed-argument Bessel power series. [True maximum-radius conormal theorem](high-mode-conormal-and-relaxed-shell-phase.md)

## The interior angular tail

Let \(P_m\) project onto all angular orders \(n\ge m\) and \(B_m=\|P_m W\|_{L^2(\Omega)}\). The rotation-invariant shell and both zero traces give \(P_mW\in H^1_0(\Omega)\). For \(m\ge1\) its Dirichlet energy is at least \(m^2 B_m^2/R^2\). This follows by Fourier expansion of the angular derivative with energy weight \(\rho^{-2}\); the rotation axis has zero volume. Put \(v_j=\|V_j\|_\infty\) and \(v_-=\|\max(-V,0)\|_\infty\). Projection of the equation and integration against the conjugate tail give, whenever the coefficient on the left is positive,
\[
 (m^2/R^2-k^2-v_-)B_m
       \ \le\ (v_1+v_2)B_{m-1}+v_2 B_{m-2}.                           \tag{3}
\]
Indeed the unprojected potential acting on \(P_mW\) has quadratic form bounded below by \(-v_-B_m^2\). From orders \(n<m\), the component of \(P_m(V(I-P_m)W)\) at \(m\) consists of \(V_1W_{m-1}+V_2W_{m-2}\), and its component at \(m+1\) is \(V_2W_{m-1}\). These are all the terms crossing the cutoff. Each single-mode volume norm is bounded by the tail norm with its starting index, using the full circle measure in both norms. Cauchy--Schwarz gives (3), also trivially if \(B_m=0\).

For any \(L>R\sqrt{v_2}\) with \(L>0\), it follows that
\[
                        B_m\le C_L L^m/m! \qquad (m\ge0).              \tag{4}
\]
In fact the ratios of the right side of (3), with the trial majorant substituted, to that majorant at \(m\) are \((v_1+v_2)m/L\) and \(v_2m(m-1)/L^2\). Their sum divided by the left coefficient tends to \(R^2v_2/L^2<1\). Start induction beyond that index and raise \(C_L\) to cover finitely many initial values. This works for every positive \(L\) when \(v_2=0\).

To retain (4)'s exponential type under evaluation of the conormal, use the rotation-invariant Sobolev norms obtained by averaging the squared norms over rotations. Each \(P_m\) is then bounded by one on every integer \(H^s(\Omega)\), since it is the orthogonal projection onto the indicated characters in this equivalent norm. Also \(P_m(VW)=P_m(VP_{m-2}W)\). Global zero-trace elliptic regularity on the fixed smooth shell, boundedness of multiplication by \(V\), and commutation with \(\Delta\) yield
\[
  \|P_mW\|_{H^{s+2}}
       \ \le\ C_s\big(\|P_{m-2}W\|_{H^s}+B_m\big) .
\]
Here the \(k^2\) multiple of \(P_mW\) in the equation is included in the first term. Twice applying the estimate gives an \(H^4\) bound by a constant times \(B_{m-4}+B_{m-2}+B_m\) for all sufficiently large \(m\). The \(C^1\) norm is controlled by \(H^4\). Rotation preserves the exterior material normal, so the \(m\)-th coefficient of the conormal of \(P_m W\) at the maximum circle is exactly \(q_m(R,z_*)\). Fixed shifts by four in (4) cost a polynomial prefactor. Thus
\[
                 \limsup_{m\to\infty}(m!|q_m(R,z_*)|)^{1/m}
                     \ \le\ R\sqrt{v_2}.
\]
Comparison with (2) proves (1).

## Concentric spheres and quadratic angular anisotropy

For two concentric spheres the rotation axis may be chosen freely. In particular the result excludes arbitrary coefficients of spherical degrees at most one at each radius. More generally let
\[
       V(r,\omega)=a(r)+b(r)\cdot\omega+c(r)\,\omega^TA\omega
\]
with arbitrary smooth real radial profiles \(a,b,c\) of these indicated scalar or vector types and one fixed real symmetric matrix \(A\). If \(A\) has three distinct eigenvalues, this coefficient is excluded for every \(k,d\) and all profile amplitudes. To see this, write \(\alpha_1<\alpha_2<\alpha_3\) for the eigenvalues in an orthonormal eigenbasis \(e_1,e_2,e_3\). The two distinct planes spanned by \(e_2\) and
\[
       n_\pm=
       \sqrt{\frac{\alpha_3-\alpha_2}{\alpha_3-\alpha_1}}\,e_1
       \ \pm\
       \sqrt{\frac{\alpha_2-\alpha_1}{\alpha_3-\alpha_1}}\,e_3
\]
have the restriction of the quadratic form equal to \(\alpha_2\) times the metric. At least one of their normals is nonparallel to \(d\). About that normal, the circle-quadratic part is constant on each perpendicular unit circle, and the mixed term with the axial coordinate has only first angular orders. Therefore \(V_2=0\) on every circle in that frame, violating (1). If \(A\) is uniaxial, the same argument applies whenever its symmetry axis is nonparallel to \(d\). A scalar \(A\) gives no angular quadratic part.

This proof concerns a smooth scalar change of the volume equation between two full walls and exact physical data on the outer wall. Earlier spherical results treat reactive interfaces, with jumps in the normal derivative. Here the collar may contain nonzero \(V\) at every positive depth, including coefficients flat on the whole outer wall. Unrestricted angular couplings and the general single-column homogeneous-obstacle question remain **OPEN / NOT_LEAN_FORMALIZED**. [Reactive interface results](resume-angular-reactive-shell-inverse-design-13.md)
