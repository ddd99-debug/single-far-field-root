# A point-centered multiplier rules out the three-lobe test family

Author calculation. No independent review. Use entrance notation and the smooth strict nests constructed in [radial-test.md](radial-test.md). Write $\mathcal T e=S^+_{\partial\Omega}r_e|_\Omega$ to distinguish the layer from the lobe distance $T$. Two logically distinct statements follow.

* Every match requires the strict inequality (P) below at every interior center.
* In the final connected three-lobe geometries, chosen with the parameter order below, the full resonant shell space violates (P) at the origin after the necessary scalar normalization. This uses neither the optical constraint nor a phase restriction. It works even for a neighborhood of each final example. Its scope does not extend here to arbitrary CB geometries.

## The point identity

Put $X=x-o$, $R=|X|$, $Y=X/R$, $a=1/R$, $c=d\cdot Y$, $o\in\Omega$, and
$$
 H_*= \int_{\partial\Omega}Y\cdot n\, |r|^2,\qquad
 L_*=\int_{\partial\Omega}r h,\qquad h=(a+ik(1-c))\bar p.
$$
For a Helmholtz solution $s$ away from $o$, define
$$
 J(s)=2\Re\big(\overline{Y\cdot\nabla s+(a-ik)s}\,\nabla s\big)
 +Y(k^2|s|^2-|\nabla s|^2)-(\nabla a)|s|^2.
$$
Since $\operatorname{div}Y=2a$ and $DY=(I-Y\otimes Y)/R$, the product rule gives
$$
 \operatorname{div}J=2|\nabla_\perp s|^2/R,\qquad
 \nabla_\perp=(I-Y\otimes Y)\nabla.
$$
Here the scalar term contributes $-(\Delta a)|s|^2=0$ off the center and the constant imaginary multiple gives a conserved current. For the physical scattered field on $E$, the outer flux on large centered spheres tends to zero by the differentiable outgoing expansion. Substitution of $s=-p,\ \nabla s=nr-ikdp$ gives
$$
 J\cdot n=Y\cdot n\, |r|^2-2\Re(hr)-2k^2(1-c)d\cdot n-\partial_n a
$$
on the smooth faces. Own-wall regularity controls derivatives through the exposed edges as in entrance. In $\Omega$ the two geometric fluxes use $\operatorname{div}((1-c)d)=-(1-c^2)/R$ and $\int_{\partial\Omega}\partial_n a=-4\pi$, by removing a small ball. The exterior has inner normal $-n$. Thus
$$
 2\Re L_*-H_*=4\pi+2k^2\int_\Omega\frac{1-c^2}{R}
                 +2\int_E\frac{|\nabla_\perp s|^2}{R}.
$$
If the last integral were zero, $s$ would be radial outside a ball and equal to $C e^{ikR}/R$ by radiation. Continuation on $E$ and the boundary modulus require constant radius on every exposed patch. The phase of $p$ cannot be constant on an open spherical patch. Hence a match forces
$$
 \boxed{2\Re L_*-H_*>4\pi+2k^2\int_\Omega(1-c^2)/R.}\tag{P}
$$
This is compatible with the two control examples in the problem history. The mixed outgoing trace must use $-p-\mathcal Hh$, even though it can equal $-p$. A separated common reflector contributes an additional outer density absent from the chamber map.

## Complete cluster and order of limits

Use the construction in the linked note, taking $b$ small first, $T$ large next, then sufficiently small outer tube radius $\epsilon$ and finally sufficiently small inner tube radius $\delta$. In estimates the limits run backwards. In particular no trace estimate uniform on degenerating necks will be assumed. The initial test center $o=0$ lies inside the inner material in the actual nests.

For clarity, the chosen frequency squared is the first eigenvalue in character $\zeta$. Conjugation gives the other character $\bar\zeta$. Each first character eigenvalue converges to $k_0^2$, the first eigenvalue of one isolated perforated ball, and the second in each character converges to the strictly larger second eigenvalue there. This applies also to the trivial character. Indeed the two-dimensional min-max principle uses the same logarithmic cutoffs and projections as in the linked proof. Approximate two limiting trial states by smooth interior functions, cut off the inner tree when necessary, and project, preserving asymptotic mass and energy matrices. Conversely two orthonormal states of bounded energy retain orthonormality under strong $L^2$ convergence of zero extensions. The limit Dirichlet space has one copy of each single-lobe level in each character, counting multiplicities. In each connected shell its global first state is positive and simple, hence invariant. The trivial character first level is therefore strictly below the selected nontrivial level, and all second levels lie above. The full eigenspace has precisely the two conjugate characters.

Along the first limit the outer solid stays fixed. The shell after removing only the three small balls is still connected, and the same spectral separation holds for all sufficiently small fixed $\epsilon$. Thus in this limit every normalized selected state still has vanishing rotational average and in particular $e(0)=0$, since the center now belongs to the shell. Along both limits arbitrary unit $L^2$ eigenstates subconverge strongly in $H^1$ as zero extensions by equality of limiting energies. Their final limits are $\gamma_j f_j$ on the lobes, with $\sum|\gamma_j|^2=1$. The estimates below are uniform for all such coefficients and all directions by compactness. We only work with unit $L^2$ states until the final rescaling.

## The quadratic term

Take the first limit at fixed outer tubes. Both $H_*$ and $L_*$ pass to this limit by smooth convergence on a fixed outer collar, where the origin is absent. Now denote the three fixed interior balls by $A_0$ collectively and use $q=\partial_{\nu_{A_0}}e$ on them. Apply the same divergence identity to $e$ in this intermediate shell, excluding a ball of radius $\rho$ about zero. The flux on its sphere tends to zero because $e(0)=0$ and $e=O(\rho)$ with bounded derivatives for the fixed shell. In particular the term $|\nabla a||e|^2$ remains bounded. On each Dirichlet face the flux equals the normal component of $Y$ times the squared pressure. Consequently
$$
 H_*=\int_{\partial A_0} Y\cdot\nu_{A_0}|q|^2
      +2\int_{B\setminus\bar A_0}|\nabla_\perp e|^2/R
 \ \ge\ \int_{\partial A_0}Y\cdot\nu_{A_0}|q|^2 .
$$
In the second limit the small spheres have fixed smooth collars. On lobe $j$, $Y=u_j+O(1/T)$ and $q$ tends smoothly to $\gamma_j$ times the reference pressure. The lower bound is therefore $-c_b+O_b(T^{-1})$, where $-c_b u$ is the signed vector moment in the linked proof.

In fact $c_b\to0$. The one-hole ground state at the unit ball scale tends strongly in $H^1$ after zero extension to the full ball ground state, by compactness and a cutoff of the hole with energy $O(b)$ giving the matching upper bound. In a fixed outer collar it converges smoothly by local elliptic estimates. The constant translation multiplier $v\cdot\nabla$ has divergence-free stress for any constant vector $v$ (take $Y=v,a=0$ in the stress formula). The signed vector moment on the hole equals the vector pressure moment on the outer unit sphere. The latter tends to zero by radiality of the full ball ground state. This avoids assuming small total squared pressure on a tiny sphere.

## The linear term and the point mass

In the same intermediate shell Green's identity gives
$$
 L_*=\int_{\partial A_0}q h-
 \int_{B\setminus\bar A_0} e\bar p
 \left(\frac{4ik c}{R^2}-\frac{2k^2(1-c^2)}{R}\right)
 +4\pi e(0)\bar p(0).
$$
Indeed $\Delta c=-2c/R^2$ off zero, with no point mass since $c$ is bounded there and has zero radial derivative. Both $\Delta(-ik c)$ and $2\nabla a\cdot\nabla\bar p/\bar p$ contribute $+2ik c/R^2$. They add. The delta term comes from $\Delta a$. Excision also proves the formula directly. The point value vanishes before the second limit. The remaining multiplier is in $L^{6/5}$ on each fixed box, so strong $H^1$ convergence suffices even near zero. It varies continuously in that space with direction and frequency by domination. On the limiting lobes the multiplier is $O(1/T)$ uniformly for small $b$. The inner surface term is $O(Q)$, since the reference pressure is positive with integral $Q=O(\sqrt b)$ as in the linked proof and $h$ is bounded on those spheres. Thus after the two limits $|L_*|\le C(Q+1/T)$.

## Scalar normalization and persistence

As in the linked proof $\|\mathcal T e\|_{L^2(B)}$ passes through both limits, first by fixed outer surfaces and then by fixed inner surfaces using $\mathcal T e=\tilde e+S^+_{\partial A_0}q$. The absolute total inner density in the final limit is at most $\sqrt3 Q$. The layer term is $O(Q)$ in volume $L^2$ by the uniform three-ball kernel bound. Thus $\|\mathcal T e\|\ge1/2$ for the actual unit states after parameter selection. Physical normalization $\|\mathcal T v\|^2=|B|$ allows $v=t e$ only with $|t|\le C_0$ uniformly since volume is bounded. Hence for sufficiently small $b$, sufficiently large $T$ and sufficiently thin successive tubes, uniformly on the full normalized eigenspace,
$$
 2\Re L_*(v)-H_*(v)\le
 2 C_0 C (Q+1/T)+C_0^2(c_b+O_b(T^{-1}))+o_{\epsilon,\delta}(1)
 < 2\pi .
$$
Here the last error tends to zero in the specified successive order, in the upper-bound sense. This contradicts (P) with room to spare. All parameter choices can meet those of the radial test simultaneously. Under rigid rotation and dilation to a prescribed direction and frequency the point inequality is dimensionless and the normalization is preserved for total-field amplitudes.

For each fixed resulting nest this exclusion persists for sufficiently small smooth $C^3$ normal perturbations of both walls and sufficiently close frequencies, for all directions. Keep the origin in the inner material. Indeed along any contrary sequence, normalize the shell states first to unit $L^2$. After pullback by diffeomorphisms converging to identity in $C^3$, uniform Dirichlet elliptic estimates give bounded $H^2$ norms and a subsequence converging strongly in $H^1$ with strong $L^2$ conormal convergence by trace compactness. Its limit is a unit eigenstate at the fixed frequency. Pulled-back layer kernels with surface and volume Jacobians converge in $L^2$ of the fixed product by the uniform bi-Lipschitz bound and integrability of inverse squared distance. The normalization factors converge and remain bounded. The center stays off both walls, so the two left-hand terms converge after extracting a limiting direction. The fixed strict margin contradicts a left side at least $4\pi$. This last argument uses no retained rotational symmetry or prescribed multiplicity.
