# Local plane calibration and arbitrary ellipsoidal competitors with no incident power bound

## Statement

Let \(\mathcal K\) be a compact family in the smooth boundary topology of bounded three-dimensional sound-soft solids with nonempty connected material, full compact connected embedded one-sided wall and connected own exterior. Let \(J\Subset(0,\infty)\) be a compact band. Use \(p=e^{ikd\cdot x}\), \(k\in J,d\in S^2\), and the complete complex FF4. A mixed illumination below is any \(I=H_k\mu=\int_{S^2}e^{ik\omega\cdot x}\,d\mu(\omega)\) for a finite complex measure. Its total variation has no common upper bound; retaining the original atom is optional.

(a) Let \(Q_0\) be any open ball containing \(\bigcup_{A\in\mathcal K}\bar A\) compactly. There are \(\epsilon_0>0\) and a finite ball \(H\) such that if \(A\in\mathcal K\) and a solid ellipsoid \(E\) has exactly the same pattern as \(A\) for \(I\), then
\[
               \|I-p\|_{L^2(Q_0)}<\epsilon_0
                       \quad\Longrightarrow\quad \bar E\subset H.       \tag{1}
\]
The position, eccentricity, orientation and all semiaxes of \(E\) can vary. Moreover, after decreasing \(\epsilon_0\), no such distinct ellipsoid can contain \(A\) (as open solids). This last exclusion also applies to a strictly enclosing original smooth competitor with a positive-area portion of its wall on a single ellipsoid.

(b) There exist a fixed finite ball \(Q_1\) and \(\epsilon_1>0\), depending on the compact reference family and band, such that
\[
 \|I-p\|_{L^2(Q_1)}<\epsilon_1,\qquad F_E[I]=F_A[I]
                    \quad\Longrightarrow\quad E=A                     \tag{2}
\]
for every solid ellipsoid \(E\) and \(A\in\mathcal K\). This includes crossed configurations, hidden common fluid, and ellipsoids tending to arbitrarily thin plates, needles or points. No far-field measurement with a second incident wave is assumed. The ball \(Q_1\) can be chosen to contain the output housing from (1) compactly. This theorem controls a proposed limiting construction with auxiliary illumination. Its original pure-plane input includes the previous unrestricted identification theorems for ellipsoids and for flat elliptical screens.

There is an exact local formula behind (1). Write \(E=o+L B_1,\ L=(R^2\mathrm{Id}+C)^{1/2}\), \(R>0\) its shortest semiaxis and \(C\) real nonnegative symmetric with a null direction. Its filled focal set is \(\Sigma_E=o+C^{1/2}\bar B_1\). Fix a real spherical harmonic \(Y_\ell\) of degree \(\ell\). For each such \(E,k\) there is a compactly supported distribution \(T_{E,k,\ell}\) on \(\Sigma_E\) such that
\[
 (1+R)\int_{S^2} I(o+Ln)Y_\ell(n)\,dn
                      =\langle T_{E,k,\ell},I\rangle .                \tag{3}
\]
On every family with \(k\in J\) and \(|o|+\|C\|\) bounded, the distributions for the fixed harmonic have uniformly bounded (finite-order) action on tests supported in a fixed ball, including for \(R\to\infty\) or \(R\downarrow0\). They act on noncompact smooth functions by any cut-off equal to one near their supports. The factor \(1+R\) is important in the escape argument.

## Proof

**The focal trace formula.** Let \(\mathcal Y_\ell\) be the homogeneous harmonic polynomial restricting to \(Y_\ell\) on \(S^2\). For a single real unit direction \(\omega\), Funk–Hecke gives the left of (3) as
\[
  4\pi i^\ell e^{ik\omega\cdot o}(1+R)
  \,\mathcal Y_\ell(L\omega)\,
           {j_\ell(k\sqrt{R^2+\omega^TC\omega})\over
                       (\sqrt{R^2+\omega^TC\omega})^\ell}.             \tag{4}
\]
The identity uses the angular area measure on the unit parameter sphere, without the physical surface Jacobian. Define \(K(\zeta)\) on all of \(\mathbb C^3\) by the same expression without the centering exponential, replacing \(\omega\) everywhere by \(\zeta\). Since \(j_\ell(kz)/z^\ell\) is entire and even in \(z\), \(K\) is single-valued and entire. The term \(R^2\) in (4) remains constant off the real unit sphere. Write \(s^2=R^2+\zeta^T C\zeta\). Regarding \((R,C^{1/2}\zeta)\) as a complex Euclidean vector yields
\[
                   |\Im s|\le |C^{1/2}\Im\zeta|.
\]
In fact \(|v\cdot v|\le|\Re v|^2+|\Im v|^2\) and \(\Re(v\cdot v)=|\Re v|^2-|\Im v|^2\).

For fixed \(\ell\), bounded \(\|C\|\) and \(k\in J\), there are constants independent of \(R>0\) such that
\[
 |K(\zeta)|\le C_\ell(1+|\zeta|)^{2\ell+1}
                            \exp(k|C^{1/2}\Im\zeta|).                  \tag{5}
\]
To verify this, when \(R\ge2+2(1+\sqrt{\|C\|})|\zeta|\) we have \(|s|\ge cR\). The fixed-order sine and cosine formulas give \(|j_\ell(ks)|\le C_\ell e^{k|\Im s|}/|s|\) on this range, and \(|\mathcal Y_\ell(L\zeta)|\le C_\ell R^\ell|\zeta|^\ell\). On the complementary range \(1+R\le C(1+|\zeta|)\) and \(\|L\|\le C(1+|\zeta|)\). The Poisson integral for \(j_\ell(k s)/s^\ell\), a constant times \(\int_{-1}^1e^{ikst}(1-t^2)^\ell\,dt\), gives the asserted bound there as well.

Use the Fourier–Laplace convention \(T\mapsto\langle T,e^{i\xi\cdot x}\rangle\). The Paley–Wiener–Schwartz theorem applied to \(e^{i\xi\cdot o}K(\xi/k)\) and (5) places the distribution in \(\Sigma_E\). For the plus convention the exponential bound is the support function at \(-\Im\xi\), as required for the indicated translation. Uniform finite-order bounds follow directly from the real-axis estimate in (5) and Fourier inversion: for tests in a fixed ball, integrate their Fourier transforms against the uniform polynomial bound, using a finite number \(>2\ell+5\) of integrations by parts, increased if needed to an even order. Integrating the equality at \(k\omega\) against the finite measure proves (3). Interchanging integration with the compact distribution is valid since all derivatives on its compact support are bounded uniformly over the unit sphere at each fixed experiment. Formula (3) also extends to arbitrary entire Helmholtz fields by approximation on compacts with their regular spherical harmonic truncations, each a smooth Herglotz wave. The statements (1)–(2) use the focal-support input below for finite measures.

**Location of the focal set.** Consider any sequence with \(\|I_j-p_j\|_{L^2(Q_0)}\to0\) and equal patterns, and pass to convergent \(k_j,d_j,A_j\to k,d,A\). Interior elliptic estimates give convergence of the difference in every smooth norm on compacts of \(Q_0\). The physical scattered fields \(v_j\) of \(A_j\) converge to the scattered field \(v\) of \(A\) for \(p\) on exterior compact subsets, and up to the smoothly moving walls in pullback coordinates. Their patterns converge in all smooth angular norms. For example pull back the invertible combined-field boundary equation and its data in fixed boundary charts; the densities and all derivatives of the outgoing potentials on exterior compact sets converge. Boundary elliptic regularity gives the asserted up-to-wall convergence upon pullback. Outside a fixed large sphere, \(|v_j|+|\nabla v_j|\le C/(1+|x|)\) by the common-sphere outgoing representation. Since \(v\) has nonzero pattern, the patterns are nonzero eventually. The previously proved focal-support theorem for any nonzero actual ellipsoid response to a finite incident measure gives
\[
               \Sigma_{E_j}\ \subset\ \operatorname{conv}\overline A_j .
\]
Indeed its convex scattering support is precisely its filled focal set, whereas the true layer on \(\partial A_j\) is an outgoing compact source for that same pattern. In particular \(o_j\) and \(C_j\) are bounded and all focal sets lie in a fixed compact subset of \(Q_0\). Choose one smooth cut-off there equal to one near these sets. By (3) and the uniform finite-order estimates,
\[
 (1+R_j)\int_{S^2}(I_j-p_j)(o_j+L_jn)Y_\ell(n)\,dn\longrightarrow0       \tag{6}
\]
for each fixed harmonic, regardless of the size of \(\mu_j\) elsewhere.

**An escaping ellipsoid would give two angular atoms.** If the ellipsoids have points tending to infinity, a subsequence has \(R_j\to\infty\), because \(o_j,C_j\) are bounded. Then \(E_j\) contains \(\overline A_j\) strictly. Rellich and the two boundary problems give \(I_j+v_j=0\) on \(\partial E_j\). Write \(o_j\to o\) on a subsequence. Since \(L_j-R_j\mathrm{Id}=O(R_j^{-1})\), the normalized difference between the harmonic projections of \(v_j(o_j+L_jn)\) and \(v_j(o_j+R_j n)\), multiplied by \(R_j\), tends to zero by the uniform outgoing gradient bound. The same normalized conclusion holds for \(p_j\). For the plane this last assertion uses (4) on its real direction \(d_j\): the change in the argument of \(j_\ell\) is \(O(R_j^{-1})\), its derivative is \(O(R_j^{-1})\) at these large real arguments, and the harmonic direction \(L_jd_j/|L_jd_j|\) differs from \(d_j\) by \(O(R_j^{-2})\). It follows from (6) that for each fixed harmonic
\[
     R_j\int_{S^2}(p_j+v_j)(o_j+R_j n)Y_\ell(n)\,dn\longrightarrow0 .
\]
Expand the plane in regular harmonics \(a_{j,\ell m}j_\ell\) and the scattered wave in outgoing harmonics \(b_{j,\ell m}h_\ell^{(1)}\) about \(o_j\), using a real orthonormal harmonic basis. For fixed indices the coefficients converge by smooth convergence on a fixed enclosing shell; \(a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}Y_{\ell m}(d)\). Pass also to \(e^{-2ik_jR_j}\to\tau\) with \(|\tau|=1\). Division of the projected trace error by \(h_\ell^{(1)}(k_jR_j)\) gives an error tending to zero. The fixed-order asymptotic gives \(b_{\ell m}=-\tfrac12(1+(-1)^{\ell+1}\tau)a_{\ell m}\). In FF4 the actual centered limit pattern would be the distribution
\[
              {8\pi^2 i\over k}e^{ikd\cdot o}
                          (\delta_d-\tau\delta_{-d}),
\]
by the outgoing factors \(4\pi(-i)^{\ell+1}/k\) and spherical harmonic parity. It is smooth and cannot have those two distinct nonzero atoms. This proves uniform existence of (1): otherwise choose successively errors below \(1/j\) and ellipsoids escaping a centered ball of radius \(j\).

**The enclosing case under calibration on \(Q_0\).** Suppose distinct ellipsoids containing \(A_j\) persisted with calibration error tending to zero. The housing just proved bounds their semiaxes. The inner solids contain a common fixed small ball eventually, so the shortest semiaxes have a positive lower bound. Pass to a nondegenerate smooth ellipsoid limit \(E\) with \(\overline A\subset\overline E\). The zero trace \(I_j+v_j=0\) holds on all of \(\partial E_j\), using the exterior of \(E_j\) and continuity from that side, even at contact. On these walls \(v_j\) has the limit \(v\) from the closed exterior of \(A\), by the up-to-wall convergence and smooth pullbacks. Formula (6) now proves all the harmonic projections of \((p+v)(o+Ln)\) vanish. The trace is continuous, so it vanishes identically. In the exterior of \(E\) this gives the true exterior Dirichlet solution, hence the pure-plane far fields of \(E,A\) agree. The archived original unrestricted ellipsoid theorem gives \(E=A\).

For later use, two distinct smooth bodies converging smoothly to this same ellipsoid cannot continue to match under the above local calibrations if their totals are nontrivial. For one of their fluids there is a bounded nonempty open component of \(G_i\setminus\bar E_\infty\), with \(E_\infty\) the unbounded joint fluid, since one material protrudes into the opposite fluid. In this component its total has zero boundary values from its own wall or from the exposed other wall by the common exterior field. Some real quadrature is a nonzero weak Dirichlet eigenfunction. One can truncate its values at absolute size \(\varepsilon\) and pass to the limit in \(H^1\) to obtain its zero Sobolev trace on the possibly rough component. Its smoothness up to its own wall suffices; the component is bounded and its boundary values are zero. Faber–Krahn gives volume at least \((4\pi/3)(\pi/k_j)^3\). Both bodies lie between slightly enlarged and slightly eroded copies of their common limiting ellipsoid and contain the eroded copy. All such components lie in the vanishing-volume difference of these two copies, a contradiction. The fields cannot vanish identically since \(I_j\) approaches the nonzero prescribed wave on \(Q_0\) and a nonzero entire field cannot be outgoing. This finishes the enclosing case. In strict enclosure the smooth outer wall lies in the analytic zero set of a nontrivial real quadrature of the inner total in a free neighborhood. Malgrange's equal-dimension theorem makes it analytic throughout. Positive-area vanishing of the ellipsoid's defining polynomial makes the whole connected wall the indicated ellipsoid by analytic continuation and openness and closedness in that ellipsoid.

**Crossing and collapsing candidates.** Choose \(Q_1\) large enough to contain \(\bar H\) and the closure of a smaller calibration ball of the type \(Q_0\) in its interior. Were (2) false for every positive tolerance, take a sequence with its error on \(Q_1\) tending to zero. The ellipsoids are all housed in \(H\) eventually. On this housing \(I_j-p_j\) now tends to zero in every interior smooth norm. A nondegenerate ellipsoid subsequential limit \(E\) has smoothly convergent exterior solution operators. The limiting pure-plane patterns of \(E\) and \(A\) agree even if the original pair crosses. Original ellipsoid uniqueness gives \(E=A\); the same vanishing-volume argument excludes distinct bodies for large \(j\).

A degenerate convex Hausdorff limit \(K\) is a filled flat ellipse of positive area, a segment or a point. The hard Dirichlet spaces converge in the Mosco sense on a common spherical truncation. For detail, recovery follows by approximating hard-space tests by smooth functions missing \(K\), then using Hausdorff convergence. A segment or point has zero Newtonian capacity. For a planar ellipse, on interior subdisks its normal fibers intersect the approximating convex solids within a height \(h_j\to0\) over the whole subdisk. This follows because the planar projections converge in convex Hausdorff distance and eventually contain each interior subdisk. For an \(H^1\) sequence bounded in the truncation, vanishing on the solid, the squared \(L^2\) trace on the subdisk in the limiting plane is bounded by \(h_j\|\nabla u_j\|_2^2\) using absolute continuity on almost every normal segment. The intersection is an interval with positive length for interior projected points of a full-dimensional convex solid. Thus the limiting trace is zero there and the rim is polar; the hard trace on the screen vanishes quasi-everywhere.

For these convergences, the truncated outgoing variational Dirichlet problems converge for incident data converging smoothly near the housing. One verification uses the exact exterior outgoing map on the common spherical truncation: its negative real part is bounded below by a coercive boundary form modulo a compact trace term, uniformly in the compact frequency band. Weak compactness, the Mosco recovery tests and strong \(L^2\) compactness identify any bounded sequence of solutions with the unique limiting hard solution. The same Gårding estimate applied after normalization precludes unbounded \(H^1\) norms, since the normalized weak limit with vanishing forcing is zero. The incident boundary forcing can be taken on that sphere strictly inside \(Q_1\), enlarging \(Q_1\) once if necessary, so it converges. A concentric observation sphere in the free annulus then gives convergence of the outgoing far fields. This is the hard convex convergence argument in the attached original proof.

For a polar limit the scattered pattern tends to zero, impossible for \(A,p\). For a positive-area planar ellipse the limit is its true finite-energy screen column for \(p\). The previously checked elliptical-screen theorem bars every solid of positive volume from realizing that column, at all prescribed \(k,d\), including tangential incidence. The compact nonempty smooth limit \(A\) has positive volume. This excludes the last possibility and proves (2).

The original focal-support theorem for arbitrary finite measures, C139/C141/C142 pure-plane ellipsoid proofs, elliptical-screen theorem, and bounded-center spherical limit are supplied in the supporting materials. The trace identity uses [NIST formulas for spherical Bessel functions](https://dlmf.nist.gov/10.54) and the compact convex support form of the [Paley–Wiener–Schwartz theorem](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5966-11511_2006_Article_BF02391861.pdf).

