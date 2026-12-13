# The incident wave determines the only possible confocal family, including transparent ellipsoids

## Statement

Fix \(k>0\). A solid ellipsoid has arbitrary positive semiaxes, orientation and center in \(\mathbb R^3\). Write it as \(E=o+(R^2\mathrm{Id}+C)^{1/2}B_1\), where \(R>0,\ C=C^T\ge0\) has a null direction. Its filled focal set is \(\Sigma_E=o+C^{1/2}\bar B_1\). Two such ellipsoids are called confocal when they have the same filled focal set. Let \(I\) be an arbitrary nonzero entire Helmholtz solution, with no growth or radiation restriction on \(I\). Only its scattered part obeys the outgoing condition.

1. If two distinct ellipsoids have identical complete complex Dirichlet far fields for \(I\), they are confocal, whether the common pattern is zero or nonzero. Moreover \(I=H_k\alpha\) for a real-analytic complex angular density \(\alpha\). Its centered density \(e^{ik o\cdot\omega}\alpha(\omega)\) lies in a finite sum of eigenspaces of \(\Delta_{S^2}-k^2\omega^TC\omega\). The convex scattering support of **\(\alpha\) itself**, considered as an FF4 pattern in the original coordinates, is precisely the common filled focal set. Thus \(I\) determines the only family in which it could fail to distinguish a pair. In particular every nonzero entire wave which fails to decay as \(O(1/|x|)\) in real space distinguishes any two ellipsoids. The prescribed single unit plane is included.
2. If \(I\) is transparent on even one complete ellipsoid, the same finite analytic density conclusion holds and its density, considered as a pattern, has convex scattering support exactly that ellipsoid's focal set. More generally a nonzero scattered pattern of any single ellipsoid for any entire \(I\) has convex scattering support precisely \(\Sigma_E\). Consequently the previously proved fixed-ball calibration and exclusion of all moving ellipsoidal rivals of arbitrary smooth original reference families holds for *all entire Helmholtz illuminations*, without even a finite-measure representation. The first, strictly enclosing assertion there uses the originally specified ball \(Q_0\); the arbitrary crossed assertion uses the finite \(Q_1\) constructed there.
3. Every nondegenerate triaxial confocal family actually admits a single nonzero smooth angular density which makes infinitely many of its complete solids transparent, and infinitely many other members produce one and the same nonzero full complex pattern. This illumination uses the lowest angular eigenspace of this family. All its solids are genuine bounded smooth connected three-dimensional materials. The illuminating density is different from a single plane atom.

Here the convex scattering support \(\mathcal C(F)\) is the intersection of the convex hulls of all compact real distribution supports producing the specified outgoing pattern. In using \(\mathcal C(\alpha)\) we use the complex angular density as a function on the observation sphere, with the indicated centering phase, not the support of \(\alpha\,d\omega\) as an incident measure.

## Proof

**Continuation for a general entire illumination.** We first justify the extension of the earlier focal-support input beyond finite angular measures. Any global real-space solution of the constant-coefficient Helmholtz equation has a global holomorphic extension to \(\mathbb C^3\). For a direct proof, the interior Green representation on a real sphere of arbitrary large radius gives a holomorphic continuation to a complex ball of a fixed small fraction of that radius about its center, since the complex squared distance to the integration sphere stays in a right half-plane there. The extensions are consistent by the real identity theorem. In particular \(f(\omega)=I(o+L\omega)\), \(L=(R^2\mathrm{Id}+C)^{1/2}\), is the restriction of an entire function on \(\mathbb C^3\). Its ordinary high-degree spherical harmonic tail decreases faster than every fixed geometric sequence: approximate the entire function by its Taylor polynomial of degree \(m\) on the real unit sphere using Cauchy on arbitrarily large complex polydiscs. A polynomial of degree \(m\) there has only angular degrees at most \(m\).

In the prolate and disk separation systems C141 and C142 the normalized joint angular modes \(\psi_{n,j}\), with degree label \(n\) and at most \(2n+1\) modes at that degree, diagonalize an operator \(-\Delta_{S^2}+V\) with \(V\) a bounded real quadratic spherical polynomial, up to an immaterial scalar shift. Their eigenvalues satisfy \(\lambda_{n,j}=n(n+1)+O_E(1)\). The same supergeometric decay holds for the coefficients \((f,\psi_{n,j})\), uniformly in \(j\) at given \(n\). With \(\Pi_m\) the projection onto ordinary degrees at most \(m\), projection of the eigenvalue equation gives for \(m\le n/2\) and large \(n\)
\[
   \|\Pi_m\psi_{n,j}\|_2\le C_E n^{-2}\|\Pi_{m+2}\psi_{n,j}\|_2 .
\]
Indeed ordinary spherical multiplication by \(V\) increases degree by at most two, and the adjoint gives \(\Pi_m V=\Pi_m V\Pi_{m+2}\). The spectral gap to degrees at most \(n/2\) is bounded below by a multiple of \(n^2\). Iterating from \(\lfloor n/4\rfloor\) to \(n/2\) gives a bound \((C_E/n^2)^{c n}\). Split the scalar product of \(f,\psi_{n,j}\) at degree \(\lfloor n/4\rfloor\) and use the just-proved high-degree tail of \(f\). For every fixed \(B>1\) the trace coefficients are \(O_{I,E,B}(B^{-n})\).

For precision, the earlier finite-measure focal argument uses its factorial input bound only for normal convergence on each fixed compact continuation path and fixed compact angular chart. We spell out why this replacement suffices. The normalized physical radial states at the wall have polynomial growth in \(n\); on each fixed compact complex path in the regular radial coordinate their scaled first-order systems have coefficient norm \(O_{\rm path}(n+1)\). Gronwall gives \(C(n+1)^M e^{C_{\rm path}(n+1)}\). Holomorphic angular modes have compact-chart bound \(C_K(n+1)^M B_K^n\), and their multiplicity is polynomial. Supergeometric decay dominates their product for each such path and neighborhood. The separated outgoing sum is the physical scattered field: the smooth trace coefficients give that solution on the exterior, either by the usual separated solution or by exterior Dirichlet continuity applied to finite sums of the boundary modes. The convergent series continues its germ off the indicated focus. For a sphere the direct regular/outgoing harmonic argument on any punctured radial band applies to every entire incidence.

For a prolate segment the old radial coordinate \(z\) has a branch at \(z=1\); set \(z=1+t^2\). The scaled systems are regular on each compact path of the punctured \(t\)-disc; the physical map \((t,\omega)\mapsto f_0(t\sqrt{2+t^2}\omega_1,t\sqrt{2+t^2}\omega_2,(1+t^2)\omega_3)\), with focal half-length \(f_0\), is analytic at zero. If the outgoing field extends through an open interior segment patch, the monodromy difference on a small circle is zero on an open real angular band. So are all the negative Laurent coefficients. Analytic dependence on angle and connectedness make each vanish for all angles, with uniform boundedness at the segment (endpoints included) from Cauchy's integral on the same circle. For a positive-area disk the signed radial chart is regular through \(t=0\), with analytic physical map \(o+f_0(\sqrt{1+t^2}\omega_1,\sqrt{b+t^2}\omega_2,t\omega_3)\), \(0<b\le1\) in principal axes. The two value and normal-derivative jumps on the disk interior are analytic. If the physical branches glue on an open patch, they glue on the whole interior, with boundedness near the rim from normal convergence on the full angular sphere at \(t=0\). The curve left in either argument is polar: logarithmic tube cutoffs, Caccioppoli for a bounded Helmholtz solution, and the weak equation remove it. One obtains an entire outgoing wave, hence zero. A sphere's isolated focus is likewise nonremovable for its nonzero scattered wave.

Cutoffs give compact sources in arbitrary neighborhoods of the focal set. The convex scattering-support theorem of Kusiak and Sylvester supplies a compact source in arbitrarily thin neighborhoods of \(\mathcal C(F)\). A strict convex-support subset would miss an open relative interior patch of the segment or disk, allowing analytic continuation through the patch from both sides. The complement of the union of the focal set and a small closed convex neighborhood of the nonempty \(\mathcal C(F)\) is connected, since their union is star-shaped about a common point. Rellich identifies the two potentials in that complement. This contradicts the preceding nonremovability unless \(F=0\). For a point focus use nonemptiness of \(\mathcal C(F)\) for nonzero \(F\). Thus every nonzero response has \(\mathcal C(F)=\Sigma_E\) for arbitrary entire input. [Kusiak and Sylvester, *The scattering support*](https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf)

**The finite angular space without an angular representation hypothesis.** Temporarily center coordinates at \(o\), and put
\[
 P_C=\sum_{i<j}(x_i\partial_j-x_j\partial_i)^2+\sum C_{ij}\partial_i\partial_j,
 \qquad Q_C=\Delta_{S^2}-k^2\omega^TC\omega .
\]
They commute with Helmholtz or act on angular variables, respectively. On *every* confocal wall with shortest semiaxis \(r>0\), writing \(L_r=(r^2\mathrm{Id}+C)^{1/2}\), direct differentiation gives
\[
 (P_C w)(L_r\omega)=Q_C[w(L_r\cdot)](\omega).
\]
Indeed the difference between the angular second derivatives and the spatial rotational squares comes from \(r^2\mathrm{Id}+C-xx^T\), with the identical drift \(-2x\cdot\nabla\); substitute \(\Delta w=-k^2 w\). The identity can be iterated on Helmholtz solutions. Moreover \(P_C H_k\alpha=H_k(Q_C\alpha)\), by bilinear integration by parts on the sphere.

If \(I\) vanishes on one ellipsoid, restrict it to the finite-dimensional interior Dirichlet eigenspace at \(k^2\). If two distinct confocal ellipsoids have equal data, use the common inner total restricted to their bounded smooth Dirichlet shell, with the two real walls as its boundary. In either case this eigenspace is preserved by \(P_C\) by the trace identity, commutation and regularity. Cayley–Hamilton supplies a nonzero polynomial \(p_0\). In the first case \(p_0(P_C)I=0\) everywhere by unique continuation. In the second case first continue \(p_0(P_C)U=0\) throughout the inner exterior. Each spatial translation derivative or rotation generator preserves outgoing solutions (differentiate an outgoing compact-source representation). Thus the entire \(p_0(P_C)I\) is outgoing and vanishes everywhere. The zero eigenspace case would give \(I=0\).

Let \(V=\ker p_0(Q_C)\) on the angular sphere. This is a finite sum of eigenspaces of the real self-adjoint elliptic \(Q_C\) with analytic coefficients, hence consists of analytic densities. For every \(r>0\), \(I(L_r\cdot)\in V\). Choose one confocal wall with \(k^2\) outside its interior Dirichlet spectrum. This is possible by strict domain monotonicity of the ordered Dirichlet eigenvalues along strictly nested ellipsoids: the min-max spaces extended by zero and unique continuation give strict decrease for each index, so at most countably many radii are excluded. The map
\[
             V\longrightarrow V,\qquad
           \alpha\longmapsto (H_k\alpha)(L_r\cdot)
\]
is injective. Zero trace gives a zero interior solution, then zero entire wave and zero density. It is an isomorphism by finite dimension. Matching the trace of \(I\) on this confocal wall therefore gives \(I=H_k\alpha_c\) in centered coordinates, by the same interior uniqueness and entire continuation. In physical coordinates \(\alpha=e^{-ik o\cdot\omega}\alpha_c\). Smooth angular stationary phase gives \(H_k\alpha=O(|x|^{-1})\) uniformly at infinity. No Fourier transform of a growing incident solution was needed.

**What the density determines in the transparent case.** On the same nonresonant auxiliary confocal ellipsoid use its *centered* physical far-field operator \(T\) on smooth Herglotz densities. It commutes with \(Q_C\). Namely apply \(P_C\) to a physical total, use the zero wall trace and the incident intertwining above; its scattered part is outgoing with centered pattern \(Q_C F\) by rotation covariance and the translation-derivative far-field formula. Exterior uniqueness gives \(Q_C T=TQ_C\). In particular \(T(V)\subset V\). On \(V\) it is injective: a zero pattern forces the entire incident field to vanish on the nonresonant wall. Hence \(T(V)=V\). In particular the nonzero centered density \(\alpha_c\) just determined is itself the centered FF4 of a true experiment on this auxiliary ellipsoid, with an incident density in \(V\). Returning to absolute coordinates produces the physical FF4 \(e^{-ik o\cdot\theta}\alpha_c(\theta)=\alpha(\theta)\). It follows from the focal-support theorem that
\[
                         \mathcal C(\alpha)=\Sigma_E. 
\]
This holds for each ellipsoid on which \(I\) is transparent. Thus even two ellipsoids with a common **zero** pattern must have equal focal sets for every nonzero entire incident wave. If their common pattern is nonzero, its convex scattering support already gives equality. A compact centered ellipse, segment or point determines its center, and the square of the centered support function is \(\omega^TC\omega\), determining \(C\) by polarization. Thus distinct ellipsoids in either case are strictly nested on a single confocal family, and the finite angular argument also gives \(\mathcal C(\alpha)=\Sigma_E\) in the nontransparent case.

The fixed-ball calibration proof for moving ellipsoids used the finite angular measure assumption only to place \(\Sigma_E\) in the convex hull of the arbitrary reference's physical wall, and to evaluate its focal-supported trace formula. The first now holds for any nonzero response and every entire incident. Formula (3) in that proof holds for arbitrary entire solutions by convergence of their regular harmonic truncations on compacts, at every finite ellipsoid and its focus. All subsequent uniform estimates are on the calibrated compact or on the physical scattered field of the reference. The conclusions therefore extend exactly as stated.

**A check in a genuinely triaxial family.** In a centered frame take the real positive normalized ground eigenfunction \(\phi\) of \(-Q_C\). Its eigenspace is simple by the maximum principle on the connected sphere and \(\phi(-\omega)=\phi(\omega)\) by evenness. Take \(I=H_k\phi\); it is real. The trace identity, intertwining and simplicity give \(I(L_r n)=a(r)\phi(n)\) at every \(r>0\). On a unit shortest-axis vector \(n_0\in\ker C\), \(L_r n_0=r n_0\). Stationary phase at the two poles for this even density gives \(a(r)=4\pi\sin(kr)/(kr)+O(r^{-2})\). At alternate sine extrema there are opposite signs and consequently infinitely many distinct exact confocal zero walls. Their actual scattered fields vanish.

Choose \(r_0\) with \(a(r_0)\ne0\). Scattering on that confocal ellipsoid is nonzero. The complete physical total still satisfies \(P_CU=\lambda U\), with \(\lambda\) the eigenvalue of \(Q_C\) for \(\phi\), by equality of the incident eigenrelation, the Dirichlet condition, outgoing radiation and uniqueness. Thus \(U(L_r n)=b(r)\phi(n)\) for \(r\ge r_0\), and \(b(r_0)=0\). Its derivative at \(r_0\) cannot vanish, because \(\partial_r L_r n\) is transverse to the surface everywhere and the full Dirichlet trace is zero; vanishing Cauchy data would contradict the nonzero incident field. Multiply by a constant phase so that \(b'(r_0)\) is real. Then the imaginary quadrature has zero Cauchy data on that wall, so \(b\) is real at every \(r\ge r_0\) in this phase. On the ray \(rn_0\), the incoming \(r^{-1}e^{-ikr}\) coefficient is nonzero by \(\phi(n_0)>0\). Realness forces the outgoing coefficient to be its conjugate (compare the two leading coefficients along subsequences of radii with different \(kr\bmod 2\pi\)). Thus \(b(r)\) changes sign arbitrarily far out. Each zero gives another complete confocal wall on which the same nonzero scattered wave solves the exterior problem for \(I\). Translation replaces the incident density by its indicated center phase. These exact examples also explain why prescribing the angular law matters in the general CB problem.



# Supporting derivations and earlier calibrated estimate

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



# Supporting original proof ellipsoidal-focal-support-and-analyticity-of-every-indistinguishable-illumination.md

# A single far field distinguishes every pair of ellipsoids for illumination with a singular angular component

## Statement

Fix \(k>0\) in \(\mathbb R^3\). For a finite complex Borel measure \(\alpha\) on \(S^2\), write \(H_\alpha(x)=\int e^{ik\omega\cdot x}\,d\alpha(\omega)\). Every body below is a genuine solid sound-soft ellipsoid, with arbitrary center, orientation and positive semiaxes. Its response is the full complex far field of the unique outgoing scattered wave for this incidence.

1. Whenever this response is nonzero, its convex scattering support is the entire closed focal set of the ellipsoid. In principal coordinates with squared semiaxes \(a_1^2\ge a_2^2\ge a_3^2\), the focal set is the image of the closed unit ball under \((A-a_3^2I)^{1/2}\), translated by the center, where \(A=\operatorname{diag}(a_1^2,a_2^2,a_3^2)\). It is a disk (including a circular one), a segment, or a point.
2. If two distinct ellipsoids give exactly the same response to \(\alpha\), the measure \(\alpha\) has a real analytic density with respect to spherical area. In particular any incident finite measure with a nonzero singular part distinguishes every two ellipsoids. No bound is required on an added absolutely continuous illumination, and its density can be merely \(L^1\). The conclusion also holds for an absolutely continuous illumination whose density has no real analytic representative. If the common scattered field is nonzero, the two ellipsoids must furthermore be confocal.
3. For two nonconcentric balls, equality of their responses implies \(\alpha=0\), even when \(\alpha\) has analytic density.

These assertions concern comparisons of ellipsoids. The pure-plane problem for an unrestricted pair of smooth CB bodies remains open.

## Proof

Write a centered ellipsoid, after translation to its center \(c\), as \(x=A^{1/2}t,\ |t|<1\), with \(A\) positive definite symmetric. First consider the differential operators in the centered spatial and angular variables
\[
 P_A=\sum_{i<j}(x_i\partial_j-x_j\partial_i)^2+
                   \sum_{i,j} A_{ij}\partial_i\partial_j,\qquad
 Q_A=\Delta_{S^2}-k^2\omega^TA\omega .
\]
Rotations and translations commute with the Laplacian and preserve outgoing solutions outside a ball, as follows by differentiating their outgoing free-layer representation there (or rotating its source distribution). The same holds for their finite linear combinations and products. For any smooth \(u\), at \(x=A^{1/2}t,\ |t|=1\), direct differentiation gives
\[
        (P_Au-|x|^2\Delta u)(x)
                     =\Delta_{S^2}\big[t\mapsto u(A^{1/2}t)\big](t).
\]
In fact both sides equal \((A-xx^T):D^2u-2x\cdot\nabla u\). Thus \(P_A\) takes smooth Helmholtz solutions with Dirichlet trace zero on the ellipsoid to solutions with that same trace. On a confocal ellipsoid with matrix \(A+\tau I\) the conclusion is identical, since \(P_{A+\tau I}-P_A=\tau\Delta\). Centered incidence has angular measure \(\alpha_c=e^{ik\omega\cdot c}\alpha\). Acting on that entire field with \(P_A\) is the same as acting on its angular distribution with \(Q_A\), by simultaneous rotational covariance or integration by parts in angular variables. The angular distribution is paired linearly with the plane kernel; the second-order operator is real and formally self-adjoint.

Suppose one ellipsoid has zero response. Its scattered field vanishes by Rellich, and \(H_\alpha\) belongs inside to the finite-dimensional Dirichlet eigenspace at \(k^2\). For two distinct confocal ellipsoids giving the same response, they are strictly nested. The total solution for the inner ellipsoid equals the outer physical solution outside the outer ellipsoid and has zero trace on both walls of the smooth bounded shell. In this case take its restriction to the shell eigenspace. In either case elliptic boundary regularity gives \(C^\infty\) up to each wall, and the trace formula proves that \(P_A\) acts on this finite-dimensional space. Cayley–Hamilton gives a nonzero polynomial \(p\) such that the corresponding incident or total field is annihilated by \(p(P_A)\) there. For an empty eigenspace take \(p=1\). In the interior non-scattering case the field in question is entire, so the identity holds everywhere by unique continuation. In the shell case continue the identity throughout the exterior of the inner ellipsoid. Its scattered part remains outgoing after applying \(p(P_A)\). The entire function \(p(P_A)H_\alpha\) then agrees outside a ball with an outgoing solution and vanishes by entire outgoing uniqueness. In either case Fourier injectivity for distributions on the frequency sphere gives
\[
                            p(Q_A)\alpha_c=0.                 \tag{1}
\]
If \(p\) is constant this already gives zero. Otherwise \(p(Q_A)\) is elliptic with analytic coefficients on the analytic compact sphere. Smooth elliptic regularity and the spectral resolution of the real self-adjoint \(Q_A\) put \(\alpha_c\) in the finite sum of its eigenspaces with eigenvalues among the roots of \(p\). Each eigenfunction is real analytic by analytic elliptic regularity. Multiplication by the inverse center phase preserves analytic densities. This proves the needed conclusion in the transparent and confocal cases.

We prove the assertion about focal sets also for arbitrary finite incident measures. We record the separated-solution inputs and how the illumination enters them. For a sphere, the scattering coefficients relative to its center contain the factors \(-j_n(ka)/h_n^{(1)}(ka)\). The plane coefficients in its regular harmonic expansion grow at most polynomially in \(n\), uniformly over the direction, by the spherical addition identity. Fixed-argument large-order spherical Bessel estimates then give normal convergence of the outgoing series on compact real analytic charts away from the center. For example on a compact radial band bounded away from zero its terms, after the sum over degree \(n\), are bounded by \(C(n+1)^M B^n/n!\), and the same bound with new \(C,B,M\) holds on a smaller complex neighborhood. This follows by combining the regular factor \(j_n(ka)=O((ka)^n/(2n+1)!!)\) with the ratio of the two outgoing radial functions at \(kr,ka\), bounded there by a polynomial times \(B_1^n\). Integrating over incidence costs only \(\|\alpha\|_{\rm TV}\). A nonzero response cannot continue through its center, since the resulting solution would be entire and outgoing.

For a solid prolate spheroid take focal half-length \(f>0\), center zero, major axis \(e_3\), and \(q=kf\). With \(P(z)=z^2-1\),
\[
 X(z,\omega)=f(\sqrt{z^2-1}\,\omega_1,\sqrt{z^2-1}\,\omega_2,z\omega_3),
 \qquad z>1,\quad \omega\in S^2.
\]
This parametrizes the complement of the closed focal segment. We use the following previously proved quantitative separation inputs from C141, full proof blob c95b1ec5ac00e6fba3118c9bd938912aa2bf6f47 in the source archive, §§2–5. Coordinates and radial separation agree with [NIST DLMF §30.13](https://dlmf.nist.gov/30.13). At the physical wall \(z=z_0>1\) the plane trace has coefficients \(|a_{nm}|\le C B^n/n!\) in the orthonormal angular joint modes \(Y_{nm}\), \(n\ge0,\ |m|\le n\). The displayed constants in C141 (2.7) depend on the incident direction only through the bounded real length \(q|\operatorname{diag}(\sqrt{P(z_0)},\sqrt{P(z_0)},z_0)d|\). Hence the same estimate multiplied by \(\|\alpha\|_{\rm TV}\) holds for the integrated trace. The angular modes extend holomorphically to the complex unit quadric, with bounds \(C_K(n+1)B_K^n\) on each compact \(K\) by C141 (2.6). The outgoing radial functions \(r_{nm}\) are normalized to one at the wall. With \(1\le\sigma_{nm}=\sqrt{1+\Lambda_{nm}}\le n+C\) and \(m^2\le\Lambda_{nm}\), the state \((r,Pr'/\sigma_{nm})\) initially has size at most \(1+C\sigma_{nm}\), by C141 (4.2). Its differential system in complex \(z\) is
\[
 \frac{d}{dz}\binom r{Pr'/\sigma}=
 \begin{pmatrix}0&\sigma/P\\(\Lambda_{nm}+m^2/P-q^2 z^2)/\sigma&0\end{pmatrix}
 \binom r{Pr'/\sigma}.                                               \tag{2}
\]
The physical scattered wave is \(-\sum a_{nm}r_{nm}(z)Y_{nm}(\omega)\), with any centering phase absorbed into its coefficients. Normal convergence and separation on the exterior follow from these estimates and the outgoing expansion in C141 §5. They persist for the finite angular integral, because the degree multiplicity is \(2n+1\).

We claim that analytic continuation through any relatively open interior piece of this segment forces the whole scattered field to vanish. Put \(z=1+t^2\) and write the physical map for small positive \(t\) as
\[
 X(t,\omega)=f\big(t\sqrt{2+t^2}\,\omega_1,\ t\sqrt{2+t^2}\,\omega_2,\
                          (1+t^2)\omega_3\big).
\]
It is analytic at \(t=0\) as a map, whether or not the physical wave is analytic on the axis. On the universal cover of \(0<|t|<r_0<1\), continue the sum from a positive base point by continuing (2). On every compact family of paths of bounded length staying a positive distance from \(t=0\), the scaled system matrix including \(dz/dt\) is bounded by \(C_{\rm path}(n+1)\). Gronwall bounds the continued radial functions by \(C(n+1)e^{C(n+1)}\). Finite paths joining the physical wall to the positive base point satisfy the same estimate. Together with the factorial trace bound this gives normal convergence, including all angular variables in a common neighborhood of the real angular sphere, on compact parts of the cover. It does not assert uniform radial control as \(t\to0\).

If the field has an analytic extension near an interior axial point \(f\eta_0e_3\), the composite with \(X(t,\omega)\) is regular at \(t=0\) for real directions in a nonempty open band \(\omega_3\) about \(\eta_0\), with one small common disk in \(t\) after shrinking the band. It agrees with the physical sum for positive \(t\). Going once around a sufficiently small circle in \(t\) must leave the resulting germ fixed for directions in the band. The monodromy difference is analytic in \(\omega\), hence vanishes on the connected entire real sphere, for \(t\) in a base neighborhood. By uniqueness of analytic continuation and the cyclic fundamental group of the punctured disk the sum descends to a single-valued holomorphic function there for all real directions. For every \(j\ge0\), the integral of \(t^j\) times the sum around that same circle is also analytic in \(\omega\) and vanishes on the band. It vanishes on all of \(S^2\). All negative Laurent coefficients therefore vanish for all real directions. The Cauchy integral on a common circle bounds the extension uniformly for \(|t|\) less than half its radius and all \(\omega\in S^2\), since the circle times sphere is compact. Thus a single axial continuation patch would bound the real physical outgoing field in a full neighborhood of the entire segment, including its endpoints.

For clarity, a bounded Helmholtz solution off a finite smooth compact curve or segment extends across it in three dimensions. Logarithmic transverse cutoffs around the curve, with shrinking core, have Dirichlet energy tending to zero and converge to one off the curve. For a segment one can first lengthen the segment for the tube cutoff near the endpoints, or use distance tubes with hemispherical caps. Testing the equation with a fixed larger cutoff times the squared tube cutoff times the conjugate solution gives a uniform local energy bound by Caccioppoli. Weak \(H^1\) compactness extends the solution. Testing with the same cutoffs times smooth tests passes the homogeneous equation through the curve by the vanishing cutoff energy. Elliptic regularity and entire outgoing uniqueness now give zero. This proves the claim for the segment.

For the positive-area focal disk (triaxial or oblate), use the signed-chart estimates of C142 (full proof blob c466ae4eac3653b03fb737d5d8f8d77c54ec2354, (2.1), (2.2), (2.5), (2.7), (3.6)) and the archived endpoint calculation in *Exact recovery of the focal disk and both sheet sources of a triaxial ellipsoid*, §§ A regular variable and Analytic faces. In a principal frame take \(f=\sqrt{a_1^2-a_3^2}\), \(b=(a_2^2-a_3^2)/f^2>0\). The physical map is
\[
 X(t,\omega)=c+f\big(\sqrt{1+t^2}\,\omega_1,\sqrt{b+t^2}\,\omega_2,t\omega_3\big).
\]
Each degree has \(O(n+1)\) angular modes, with eigenvalue parameters \(\lambda=O((n+1)^2)\), \(|\beta|\le C(1+\lambda)\), angular compact-chart bounds \((n+1)^MC_K^{n+1}\), and integrated plane trace coefficients bounded by \(C\|\alpha\|_{\rm TV}B^n/n!\). For the last bound the plane direction enters the exponential trace only through a bounded transformed vector at the fixed outer wall, by C142 (2.7). For \(z=\sqrt{1+t^2}\), \(\sigma=\sqrt{1+\lambda}\), the two off-diagonal entries of the signed radial system for the scaled outgoing state are \(\sigma/(z\sqrt{b+t^2})\) and \((\lambda z^2-\beta-q^2z^4)/(\sigma z\sqrt{b+t^2})\), with \(q=kf\). They are \(O(n+1)\) on a fixed complex neighborhood of the real interval from the wall to \(t=0\). The initial normalized state grows polynomially, so the factorial bound gives normal convergence at and across zero, and uniform boundedness for all real directions. These estimates hold also for \(b=1\). At an open disk point the two preimages at \(t=0\) have \(\omega_3\ne0\) of opposite signs; both coordinate maps have invertible Jacobian. The two physical face germs are therefore analytic, and so are their value and normal-derivative differences on the connected disk interior. If both germs glue on one open patch, both differences vanish everywhere there by analyticity. Cauchy uniqueness glues the fields across the whole open disk. The signed chart gives boundedness up to the rim, so the removability argument just given extends the field across that curve. Entire outgoing uniqueness again gives zero.

To identify the convex scattering support, the physical outgoing germ for each type continues outside its indicated focal set \(L\) by the same convergent expansions. Cutting it off near the compact convex \(L\) puts a source with the measured far field in any neighborhood of \(L\). Thus the intersection \(C_F\) of the convex hulls of all compact sources for the data is contained in \(L\). Kusiak and Sylvester's Theorem 5 provides a smooth source with that far field in any neighborhood of \(C_F\). [The Scattering Support](https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf). For a nonzero response \(C_F\) is nonempty by that result. If the containment were strict, choose a relatively open interior patch of the disk or segment at positive distance from the compact convex \(C_F\), and take a sufficiently thin closed convex neighborhood \(N\) of \(C_F\) disjoint from the patch and supporting such a source. The potentials agree off \(L\cup N\) by Rellich and unique continuation. Indeed \(L\) and \(N\) meet, so their union is star-shaped about any common point, and every point of its complement has a ray away from this point to a large sphere. Thus the complement is connected. The new potential extends through the patch and agrees on both local faces in the disk case and on the punctured physical tube in the segment case. The preceding arguments force the scattered field to vanish. For a point focus the only nonempty compact subset is the point itself. This proves assertion 1.

If two nontransparent ellipsoids give equal responses they consequently have identical focal sets. Each bounded centrally symmetric focal set determines its unique center (also for a segment or a point). Its support function squared in the centered coordinates is \(\omega^T(A-a_3^2I)\omega\). Equality implies equality of these symmetric matrices by polarization, even at repeated eigenvalues. The two ellipsoid matrices differ by a scalar multiple of \(I\), so they are confocal. The argument giving (1) now proves assertion 2 in all cases.

Finally, for two distinct centers the point supports of nonzero ball responses differ. Equal responses must therefore both be zero. For a single ball of radius \(a\) with center \(c\), the wall harmonic expansion of the entire incidence then gives \(j_n(ka)(\alpha_c)_{nm}=0\) for every \(n,m\); this follows directly from the spherical plane expansion. Only finitely many degrees have \(j_n(ka)=0\) at fixed \(ka>0\), by the fixed-argument large-degree asymptotic. Thus \(\alpha_c\) is a spherical polynomial density. For two centers \(c_1,c_2\), two spherical polynomials would satisfy
\[
                Q(\omega)=e^{ik(c_2-c_1)\cdot\omega}P(\omega).
\]
If \(P\ne0\), choose a real great circle on which \(P\) is not identically zero and onto whose plane \(c_2-c_1\) has nonzero projection. For instance choose it through a point of the nonvanishing open set and include a direction ensuring the latter projection. In the variable \(w=e^{i\theta}\), both restricted polynomials are Laurent polynomials. The exponential is \(\exp(A_0 w+B_0/w)\) with \(A_0\ne0\), since the projected vector is real and nonzero. It has an essential singularity at infinity, contradicting equality to the rational function \(Q/P\) on the circle and analytic continuation. Hence both densities vanish. This proves assertion 3.


# Supporting original proof ellipsoid-hard-realizers-and-convex-stability-v2.md

# Hard realizers of an ellipsoid column and stability against all convex competitors

## Statement

Let \(E\) be any solid ellipsoid in three dimensions, of any positive semiaxes, placement or orientation. At a prescribed \(k>0,d\in S^2\) take its true sound-soft complete complex far field for the unit plane \(p=e^{ikd\cdot x}\). Let \(K\) be **any compact set with connected complement**, with the ordinary variational Dirichlet condition (the zero-extended total is locally \(H^1\) and vanishes quasi-everywhere on \(K\)). Then
\[
 F_K(\cdot;d,k)=F_E(\cdot;d,k)
 \quad\Longleftrightarrow\quad
 \bar E\subset K,\qquad \operatorname{cap}_N(K\setminus\bar E)=0.       \tag{1}
\]
This includes screens of arbitrary placement or shape, singular solids, disconnected compact materials, and compact sets with empty interior. Any closed regular solid in (1) equals \(\bar E\).

The following is an open-neighborhood result for the original pure-plane problem. Suppose the original smooth reference bodies \(A_j\) stay in a fixed ball and their local hard Dirichlet spaces converge in the Mosco sense to the hard ellipsoid. Let \(k_j\to k>0,d_j\to d\). For all sufficiently large \(j\), **no distinct convex original obstacle of any size** can have the same column as \(A_j\). In particular this holds for all convex reference obstacles sufficiently close in Hausdorff distance to a given ellipsoid, against all convex original competitors, uniformly on compact frequency bands in \((0,\infty)\) and all directions. More generally, any sequence of distinct original matching competitors \(B_j\), regardless of shape, has no subsequence with a hard Mosco limit \(K\) having connected complement. No smooth-wall norm bound, common far-field limit rate or interior-volume coverage assumption is placed on the two sequences. A general sequence can have a relaxed capacitary measure or a hard limit with disconnected fluid. The original unrestricted conjecture remains open.

## Proof

**The actual analytic wave and its exceptional set.** We use the full fixed-plane geometric and spectral inputs for the ellipsoid from the frozen repository: C142 proof blob c466ae4eac3653b03fb737d5d8f8d77c54ec2354, §§1–9; C141 proof c95b1ec5ac00e6fba3118c9bd938912aa2bf6f47, §§6–8, and the sphere calculation in C142 §9.3 with C139 final proof fa0f19f0edd7bb0c12aa9c95128b6c926b7b0b87. The use below is of their local regular-sheet proof, not merely their smooth-obstacle identification statement. In the principal frame there is a focal set \(\Sigma\) strictly inside \(E\); a filled planar focal ellipse for the triaxial and oblate cases, a line segment for the prolate case, and a point for the sphere. There is a real analytic continuation \(W\) of the physical total throughout \(\mathbb R^3\setminus\Sigma\). Outside the original wall its zero set has no real analytic surface patch except portions of that wall, and the same is true inside the wall off \(\Sigma\). Indeed on any analytic zero surface of the continuation, points with nonzero complex differential are relatively open and dense. If all differentials vanished throughout a surface patch, both real Cauchy data there would vanish and Helmholtz continuation would give the zero field. At a regular point the real surface tangent kills the complex differential, which is thus a complex scalar times a real conormal. Away from the at most one-dimensional exceptional angular coordinate curves this is exactly the local hypothesis of C142 §7.3: the real surface fills the regular real hypersurface of a quadrature, complexifies, and both complex ruling directions give a whole confocal zero level. C142 §8.1 excludes every such level other than the given one. The prolate and sphere passages use their corresponding everywhere-off-focus analytic continuations and ruling arguments. They require no trace hypotheses on the eventual compact \(K\).

Consequently the common zero set \(Z=\{W=0\}\) in \(\mathbb R^3\setminus(\Sigma\cup\partial E)\) is locally a real analytic set of dimension at most one, by real analytic stratification: a two-dimensional stratum would be the forbidden analytic patch. It has Newtonian capacity zero there. Each smooth curve is covered by countably many compact Lipschitz arcs of zero capacity in three dimensions (logarithmic cutoffs on thin tubes), and the point strata are polar. Both \(\mathbb R^3\setminus\bar E\) and \(E\setminus\Sigma\) are connected open sets. In the disk case the inner open set is connected around the rim since \(\Sigma\Subset E\). Removing the relatively closed union of curve and point strata leaves each open set path connected. For example a polygonal path in finitely many small balls can be perturbed off countably many smooth arcs by generic choices of intermediate vertices: the cone over each arc from a fixed point outside it has three-dimensional measure zero.

**A compact set without a boundary chart.** Assume equality in (1) and let \(U\) be the zero-extended true field of \(K\). Write \(P\) for the unbounded component of \(\mathbb R^3\setminus(K\cup\Sigma)\). Rellich and continuation give \(U=W\) throughout \(P\). On every ball compactly away from \(\Sigma\), the function \(\mathbf1_P U\) is locally \(H^1\) with its quasi-continuous representative zero quasi-everywhere on \(K\). Indeed first multiply by a smooth cutoff supported off \(\Sigma\). The product belongs to the hard Dirichlet space of the open complement of \(K\cup\Sigma\). Its restriction to one component, extended by zero, belongs to that same space: approximate by smooth functions compactly supported in the open complement and restrict each to the component; the restriction with zero extension acts contractively in the energy norm. Thus wherever \(W\ne0\) we can divide by \(W\), and obtain the locally \(H^1\) indicator of \(P\). An \(H^1_{\rm loc}\) indicator is constant almost everywhere on a connected open set (its gradient is zero by the Sobolev chain rule). This also shows that on the side where the indicator equals one the continued field \(W\) vanishes quasi-everywhere on the portion of \(K\) there.

Apply the argument first on the exterior of \(E\) with \(Z\) removed. The constant is one by the germ at infinity. Thus the exterior part of \(K\) is polar, also after adding back \(Z\). Apply it next on \(E\setminus(\Sigma\cup Z)\). If the constant is zero then \(P\) has no point in \(E\setminus\Sigma\), by openness and density. Every point of \(\partial E\) must then belong to \(K\): a ball about any missing point avoiding \(K\cup\Sigma\) intersects \(P\) on the outer side by the exterior conclusion, and would include points of \(P\) on the inner side. Since \(\mathbb R^3\setminus K\) is connected, containment of the whole separating wall implies \(\bar E\subset K\). This is (1).

It remains to exclude the other constant, one on the inner side. Then \(U=W\) almost everywhere off \(\Sigma\), since the entire missing strata and the regular wall have zero volume and \(P\) fills both open regions almost everywhere. In particular \(W\) has a genuine \(H^1_{\rm loc}\) continuation across the focal set in the sense of this zero-extended physical field. If \(K\cap\Sigma\) is polar, the field solves free Helmholtz throughout space: away from \(\Sigma\) use \(W\); away from \(K\) use the true field; then remove \(K\cap\Sigma\) by testing with capacitary cutoffs in \(H^1\). The entire outgoing scattered part is zero by Rellich and regularity at every point, which would make the unit plane vanish on \(\partial E\). This already excludes the sphere and prolate cases, since points and compact line segments are polar.

**A hard subset of the positive-area focus.** For the remaining cases write the squared eccentricity parameter as \(0\le\alpha<1\), the focal scale as \(f>0\), \(q=kf\), and the reference ellipsoidal level as \(b>1\). We recall the analytic endpoint fact and its proof from [the focused sheet calculation](resume-ellipsoid-focal-disk-recovery-10.md). In the signed coordinate \(t=\sqrt{z^2-1}\), the actual ellipsoidal expansion of C142 §§1–4 extends analytically to \(t=0\) locally uniformly in the angular variables and their complex neighborhoods. Indeed the radial equation \(P r''+(P'/2)r'+(q^2z^4-\lambda z^2+\beta)r=0\), \(P=(z^2-1)(z^2-\alpha)\), is ordinary at \(t=0\) after this change. On a fixed tube along \(0\le t\le\sqrt{b^2-1}\) its first-order system with derivative divided by \(1+n\) has coefficient norm \(O(1+n)\) for angular block \(n\), since \(0\le\beta\le\lambda=O((1+n)^2)\). The wall value and exterior radial derivative bounds in C142 §3, and the factorial decay of the incident angular coefficients, absorb this \(e^{C(1+n)}\) propagation and the exponential angular eigenfunction bound. The incident plane is itself analytic in \((t,\omega)\). Above and below the interior of the elliptical disk the analytic maps at \(t=0\) using \(\omega_3>0\) and \(\omega_3<0\) have nonsingular Jacobian (the normal derivative of position is \(f\omega_3\)). Thus each face has a locally real analytic continuation of the total on a neighborhood of that face and gives the \(t=0\) trace on the corresponding hemisphere.

If \(K\cap\Sigma\) is nonpolar its portion on a compact subset of the relative open disk has positive capacity: the rim is a polar smooth curve and the open disk is countably exhausted. Each analytic face trace vanishes quasi-everywhere on this portion. To justify the trace for possibly area-zero subsets, in a small ball compare \(U\in H^1\) to the analytic one-face extension; their difference is zero on the corresponding open half-ball. Its quasi-continuous representative is then zero quasi-everywhere on the flat face as well. This is also the zero-trace characterization on the opposite Lipschitz half-ball after applying a compact cutoff: the Sobolev function vanishing on one open half is the zero extension of an element of \(H^1_0\) on the other. Use separately the upper and lower face. A nonidentically-zero real analytic scalar on a connected planar disk has a zero set locally covered by countably many arcs and points, hence a polar zero set also in three dimensions. Apply this fact to the real and imaginary parts that are not identically zero. Both complex face traces must vanish identically on the whole open disk. Therefore the \(t=0\) trace is zero on the entire angular sphere by continuity.

In the genuine angular eigenbasis each radial coefficient \(r_\ell(z)\) of the total vanishes at \(z=1\) and at \(z=b\). The bounds \(0\le\beta_\ell\le\lambda_\ell\) and compact resolvent, with multiplicities, are C142 (2.1)–(2.2). Put \(S(z)=\sqrt{(z^2-\alpha)(z^2-1)}\) and \(s=\int_1^z dz'/S(z')\), with \(s_b=s(b)<\infty\). This variable is analytic in \(t\) with nonzero derivative at zero. In the resulting regular interval a radial coefficient \(r\) satisfies
\[
 -r''(s)+(\lambda z(s)^2-\beta)r=q^2 z(s)^4 r,\qquad r(0)=r(s_b)=0.
\]
There is \(c>0\) with \(z(s)^2-1\ge c s^2\) on the closed interval (by the positive quadratic leading term at zero and continuity). Completing the square \(\int|r'+\sqrt{c\lambda}\,s r|^2\ge0\), with both endpoints zero, shows
\[
 \sqrt{c\lambda}\int |r|^2\le
 \int (|r'|^2+c\lambda s^2|r|^2)\le q^2 b^4\int |r|^2 .
\]
Thus only finitely many angular modes survive. Continue them to all \(z>1\) by their ordinary equations. Each individual radial mode is \(O(1/z)\) at infinity by the real integrable radial potential and the energy bound in C142 §8.1. Their finite sum cannot equal the actual \(p+O(1/|x|)\). This proves the contradiction at the focal disk for every incidence, including those tangent to the disk. It closes necessity of (1). Conversely adding a polar set to \(\bar E\) leaves its variational energy space, and hence its scattering solution, unchanged.

**Stability with respect to hard limits.** Work on fixed balls containing the bodies with clearance, in the usual local Mosco definition for hard Dirichlet sets: strong recovery of compactly supported energy tests and vanishing of weak limits of hard tests on the limiting compact set. At a compact hard limit \(K\) with connected exterior the true Dirichlet fields converge locally in \(L^2\), weakly in \(H^1\), and in all smooth exterior annuli away from the common housing. For completeness the boundedness argument uses the physical problem on a fixed enclosing ball with spherical outgoing map \(T_k\). Its real-part form bound and the trace inequality bound \(H^1\) by a constant times \(1+\|U_j\|_{L^2}\). If the latter diverges, normalize; compactness yields a unit \(L^2\) limit, Mosco weak admissibility and strong test recovery pass to the variational equation, and the exterior DtN load from the incident plane tends to zero. The homogeneous outgoing Dirichlet solution for a compact hard set with connected complement is zero by Green flux, Rellich and unique continuation, a contradiction. For bounded fields the same passage identifies the physical limit; outside the housing fixed smooth Helmholtz estimates and exterior ball representation give uniform outgoing \(O(1/r)\) scattered fields. The variational scattering formulation for arbitrary compact sets is the one in [Caetano et al.](https://arxiv.org/abs/2309.02184).

These uniform exterior estimates also prevent a matching competitor from escaping to infinity when only the reference housing is prescribed. Outside a fixed large ball the actual reference total has modulus at least \(1/2\), uniformly in \(j\). If a competitor extended outside this ball its farthest point from the center has an outward ray in the unbounded common fluid. Continuity and equal data would force the reference field to vanish there. Thus all competitors lie in a common housing.

If \(B_j\) has a hard Mosco limit \(K\) with connected complement, the preceding convergence and Rellich imply (1). Hence the two limiting hard spaces equal that of \(\bar E\). For each compact \(L\) of its exterior,
\(\operatorname{cap}_N(L\cap(\bar A_j\cup\bar B_j))\to0\); to see this recover a smooth test equal to one on a neighborhood of \(L\), separately for the two hard spaces, and use the \(H^1\) error as a capacity test. The unbounded common fluids then fill that exterior in local measure. One proof covers any exterior compact by finitely many thin tubes of paths coming from outside the housing in the connected exterior. Each tube is swept by a smooth nonsingular two-parameter transverse family of paths meeting a terminal ball, with bounded distortion; the measure of the set of parameters whose paths hit either hard set tends to zero as \(j\to\infty\). Indeed apply the one-dimensional \(H^1\)-to-supremum inequality on each path to capacity tests equal to one at hits and integrate across fibers. This bounds the measure of bad parameters by the total local capacity on the tube; bounded Jacobians convert the measure of bad parameters into an upper bound tending to zero for the volume they sweep, and a short terminal cylinder covers a ball. Equivalently one may use the detailed argument in [the visible flux proof](visible-flux-capacitary-reconnection.md).

For distinct smooth matching bodies at least one comparison region \(W_{ij}=G_{ij}\setminus\bar E_j\) is nonempty (\(E_j\) here denotes the unbounded common fluid of the pair). If both were empty, the open own fluids would agree with that common fluid up to their boundaries and the regular closed solids would coincide; more directly any interior part of one material outside the closure of the other belongs to the latter's \(W_{ij}\). On a nonempty region the true field supplies a nonzero real Dirichlet eigenfunction with eigenvalue \(k_j^2\), zero-extended globally, by the original C023 chamber restriction proof. Normalize it to have \(L^2\) norm one. Its squared gradient norm is \(k_j^2\) and its support lies in the fixed housing. Pass to a common side subsequence; compactness gives a strong \(L^2\) unit limit. Mosco weak admissibility for that side makes it zero in \(\bar E\). On compacts of the exterior the comparison region has volume tending to zero by the preceding access-in-measure argument. The uniform \(L^6\) bound makes the limit zero there too. The wall of \(E\) has volume zero. This contradicts its unit norm. Thus even an arbitrary singular hard connected-fluid limit for the competitors is impossible.

Finally any sequence of convex compact bodies in the common housing has a Hausdorff convergent subsequence, whose limit is a possibly degenerate convex compact \(K\) with connected complement. The convergence is hard Mosco even in the dimension-lowering cases. Recovery follows by first using tests a positive distance from \(K\). For nonempty interior, convex Hausdorff convergence covers every interior compact eventually, forcing weak limits to vanish in the interior, with the zero-trace property on the Lipschitz convex wall. A limit of dimension zero or one is polar. For dimension two, on every compact subdisk of its relative interior, normal fibers intersect the convex approximants at distance at most \(\epsilon_j\to0\) from the plane. The projections of those approximants contain the subdisk in their interiors for large \(j\), by convex Hausdorff convergence of the projections. On almost every such fiber use one-dimensional continuity of the zero-extended hard test and Cauchy–Schwarz from an intersection point to the plane. The squared \(L^2\) trace over the subdisk is at most \(2\epsilon_j\|\partial_n u_j\|_2^2\). The limiting trace is zero. This implies quasi-everywhere vanishing on the relative open disk by the local half-space zero-trace characterization; the boundary of the bounded planar convex body is rectifiable and polar. These facts give weak admissibility. Applying the just-proved hard-limit exclusion proves the claimed convex conclusions, also for changing \(k,d\) in compact parameter sets by extraction.


# Supporting original proof an-elliptical-dirichlet-screen-and-arbitrary-three-dimensional-solids-close-to-it.md

# An elliptical screen and the single-plane identification of smooth three-dimensional bodies close to it

## Statement

Let \(K\) be any bounded filled planar ellipse in \(\mathbb R^3\), with both semiaxes positive, arbitrary orientation and eccentricity. At any prescribed \(k>0,d\in S^2\) let \(W_K\) be its true finite-energy sound-soft screen total for \(p=e^{ikd\cdot x}\).

1. The complete complex zero set of \(W_K\) in \(\mathbb R^3\setminus K\) contains no open real surface patch. It is locally of real dimension at most one and has zero Newtonian capacity there. The nonzero part of that fluid is connected.
2. For any compact hard Dirichlet set \(H\) with connected complement, in the variational sense,
\[
 F_H(k,d)=F_K(k,d)\quad\Longleftrightarrow\quad
          K\subset H,\qquad \operatorname{cap}_N(H\setminus K)=0 .
\]
In particular no solid of positive volume, smooth or nonsmooth, can realize this screen column.
3. For every \(k_{\max}>0\), there is \(\epsilon>0\) depending on \(K,k_{\max}\) such that all original smooth sound-soft solids \(A\) with
\[
 \bar A\subset\{x:\operatorname{dist}(x,K)<\epsilon\},\qquad
        |K\setminus\pi(\bar A)|_2<\epsilon
\]
are individually uniquely determined **among all original competitors** by the full complex far field of their single prescribed unit plane, uniformly for \(0<k\le k_{\max}\) and all \(d\). Here \(\pi\) is the orthogonal projection onto the ellipse plane. The bounded material, complete smooth embedded one-sided wall and own exterior are connected as in the original problem, and arbitrary topology is allowed. The competing obstacle has no thinness, projection, housing, symmetry or topology bound beyond the original hypotheses.

The comparison screen is variational; the materials identified in assertion 3 are ordinary legal three-dimensional bodies. The unrestricted CB conjecture remains open. In the convex mixed-incidence compactness construction, assertion 2 specifically prevents an arbitrary elliptical planar inner limit from producing the same pure column as a full-dimensional convex outer limit, without imposing any common axis or incident alignment.

## Proof

### The angular system and the degenerate level at the physical screen

Center the screen at the origin and align axes with its semiaxes \(a\ge b>0\). Translation introduces the same harmless incident phase and observation translation factor. Put \(f=a,\ \alpha=1-b^2/a^2\in[0,1),\ q=kf\),
\[
 D(z)=\operatorname{diag}(z,\sqrt{z^2-\alpha},\sqrt{z^2-1}),\qquad
 X(z,\omega)= fD(z)\omega,\qquad \Omega=\mathbb C\setminus[-1,1].
\]
Roots are normalized by division by \(z\) tending to one at infinity. The real coordinates \(z>1,\omega\in S^2\) parametrize precisely \(\mathbb R^3\setminus K\). At \(z=1\), \(X=(a\omega_1,b\omega_2,0)\), with opposite \(\omega_3\) lying on opposite faces.

We use the following established coordinate and complex-curve results with their hypotheses. Their complete proofs are C142, Git blob c466ae4eac3653b03fb737d5d8f8d77c54ec2354 in trees.git, §§1,2,5–7. The coordinate calculation depends on \(f,\alpha\) and real \(z>1\), never on whether an obstacle occupies a positive coordinate level.
The commuting selfadjoint angular operators are
\[
 L=-\Delta_{S^2}+q^2(1+\alpha-\alpha\omega_2^2-\omega_3^2),\qquad
 T=-L_{12}^2-\alpha L_{13}^2+q^2\alpha\omega_1^2,\quad
 L_{ij}=\omega_i\partial_j-\omega_j\partial_i.
\]
There is a complete real orthonormal joint basis \(Y_j\) with eigenvalues \(\lambda_j,\beta_j\), \(0\le\beta_j\le\lambda_j\), indexed in degree groups \(n\) of size \(2n+1\), with \(\sqrt{1+\lambda_j}\le n+C\). Both operators commute with \(\omega_3\mapsto-\omega_3\); choose the simultaneous basis diagonalizing this reflection as well. The degree-projection estimates in C142 §2 hold for each such normalized eigenvector; the finitely many low indices can be absorbed in their constants. Each \(Y_j\) is holomorphic on the affine quadric \(\mathcal Q=\{\omega\cdot\omega=1\}\) with
\[
 |Y_j(\omega)|\le C(n+1)[2(1+|\omega|)]^n\exp(C(1+|\omega|)).
\]
For any fixed real \(v\) the coefficients of \(\exp(iqv\cdot\omega)\) satisfy \(|a_j|\le C^{n+1}/n!\), C142 Lemma 2.3 (its proof uses only the fixed vector \(v\), including \(v=0\)). For the actual screen trace \(v=(d_1,(b/a)d_2,0)\). Only the even basis vectors contribute. For each of them the face value \(g_j(x')=Y_j(x_1/a,x_2/b,\omega_3)\) is independent of the two roots of \(\omega_3^2=1-(x_1/a)^2-(x_2/b)^2\). In fact it descends holomorphically to \(\mathbb C^2\). Off the branch conic use either root; on the smooth branch conic use a tangential coordinate and \(\omega_3\) as coordinates of \(\mathcal Q\), and use the even power series in \(\omega_3\). On each fixed compact complex neighborhood of the real screen its size and first spatial derivatives are bounded by \(C_0^{n+1}\), by the angular bound on the bounded inverse image and Cauchy estimates. Thus \(g_j\) has planar \(H^{1/2}(K^\circ)\) norm at most \(C_1^{n+1}\), by extending with a smooth cutoff in a fixed surrounding plate chart. No smooth-solid normal derivative at \(z=1\) is assumed.

For fixed \(k\), the screen single layer is invertible from \(\widetilde H^{-1/2}(K^\circ)\) to \(H^{1/2}(K^\circ)\); this is the planar open Lipschitz screen variational result of S. N. Chandler-Wilde and D. P. Hewett, *Wavenumber-explicit continuity and coercivity estimates in acoustic scattering by planar screens*, https://arxiv.org/abs/1407.6863. Let \(V_j\) be the outgoing field with prescribed trace \(g_j\) on the two faces. It is a physical single layer with density of norm at most \(C_2^{n+1}\), is even in the screen normal, and has finite local \(H^1\) energy, including the rim.

### Exact separated outgoing modes and the continuation estimate

Write \(P(z)=(z^2-\alpha)(z^2-1)\), \(S(z)=\sqrt{z^2-\alpha}\sqrt{z^2-1}\). Project \(V_j(X(z,\cdot))\) on any joint \(Y_l\). Its coefficient \(v_l(z)\) satisfies
\[
       (Sv_l')'+(q^2z^4-\lambda_l z^2+\beta_l)v_l/S=0,\qquad z>1 .
\]
This follows from the metric identity of C142 Lemma 1.1, by integration on the full smooth angular sphere at every \(z>1\). The same metric gives the finite radial energy \(\int_1^{1+h} S(z)\|\partial_zV_j(X(z,\cdot))\|_{L^2(S^2)}^2\,dz<\infty\), with the derivative acting on the composite field. As \(S(z)\asymp\sqrt{z-1}\), \(\int_1^{1+h}dz/S(z)<\infty\). Cauchy–Schwarz thus gives an \(L^2(S^2)\) trace at \(1\). Away from \(\omega_3=0\), the two open face coordinates, using \(\sqrt{z-1}\) as transverse variable, are regular; the true Dirichlet trace identifies this limit with \(Y_j\). The equator has sphere measure zero. Therefore \(v_l(1)=\delta_{lj}\).

In \(t=\int_1^z ds/S(s)\), near \(z=1\) this is the ordinary regular equation \(v_{l,tt}+(q^2 z^4-\lambda_l z^2+\beta_l)v_l=0\). Indeed \(z(t)\) is even analytic there, by first using \(\sqrt{z-1}\). Every solution extends with finite derivative in \(t\). At real infinity, projection of the physical layer gives the outgoing radial condition: \(X(z,\omega)=fz\omega+O(1/z)\) with uniform angular and differentiated radial control, and the compact layer has its usual differentiable outgoing expansion. For fixed \(l\) the outgoing radial solution is a multiple of the \(R_l^+(z)\) of C142 Lemma 3.1. That lemma follows from the scalar Volterra equation at infinity and gives \(S\Im(\overline{R_l^+}(R_l^+)')=q>0\). Equivalently \(R_l^+,\overline{R_l^+}\) have nonzero Wronskian; the incoming coefficient of the physical projection is zero. In the regular \(t\) coordinate the same flux prevents \(R_l^+(1)=0\). Hence all coefficients \(l\ne j\) vanish and
\[
           V_j(X(z,\omega))=r_j(z)Y_j(\omega),\qquad
                    r_j=R_j^+/R_j^+(1),\quad z>1 .
\]
This identifies the separated solution with the actual screen field and deals explicitly with degeneration at the rim.

Fix a real \(\omega_j\) with \(|Y_j(\omega_j)|\ge1/\sqrt{4\pi}\). On a real positive radial tail \(r_j(z)=V_j(X(z,\omega_j))/Y_j(\omega_j)\). Uniformly in \(\omega_j\) the function \(z e^{-iqz}\Phi_k(X(z,\omega_j)-y)\) is holomorphic in \(1/z\) on a common infinity disk including zero, with bounded \(H^{1/2}(K^\circ)\) norm as a function of \(y\). Indeed the squared distance is \(f^2z^2(1+O(1/z))\) for \(y\) in a fixed bounded real planar neighborhood. Its root divided by \(fz\) has the branch \(1+O(1/z)\); the correction to \(fz\) and its fixed \(y\)-derivatives are bounded holomorphic functions there. A smooth planar cutoff extends the kernel for the Sobolev norm. Pairing with the actual single-layer density proves that \(z e^{-iqz}r_j(z)\) is holomorphic with bound \(C_3^{n+1}\) on a common smaller disk. The radial equation has no finite singularities off \([-1,1]\). The germ continues single-valuedly on \(\Omega\), since a generator around the segment can be taken in the infinity annulus of the single-valued germ. On each radial compact, \(r_j\) and its fixed derivatives satisfy exponential-in-\(n\) bounds \(C_L^{n+1}\). Start at a fixed positive point in the infinity disk using its Cauchy bounds, and integrate the scaled state \((r_j,Sr_j'/\sqrt{1+\lambda_j})\) along finitely many compact paths. Its matrix norm is \(O_L(n+1)\) by \(0\le\beta_j\le\lambda_j\); this is the Gronwall calculation of C142 §4.4 with the initial data just obtained.

The physical total and its conjugate-reflected analytic function are therefore defined on all of \(\Omega\times\mathcal Q\) by
\[
   W=\exp(iq\,d\cdot D(z)\omega)-\sum_j a_jr_j(z)Y_j(\omega),\qquad
   W^\sharp(z,\omega)=\overline{W(\bar z,\bar\omega)}.
\]
The series on compact sets, also after each fixed derivative, converges normally by factorial decay. The equality to the physical solution follows by convergence of the prescribed face traces in \(H^{1/2}\), boundedness of the screen inverse and the single-mode identification. There is no incoming Herglotz correction.

### Ruling lines and the exclusion of every real zero sheet

For \(|z|\) large the outgoing sum after multiplication by \(e^{-iqz}\) is bounded by \(C\exp(C(1+|\omega|))/|z|\). Indeed the three preceding bounds give a constant to the power \(n\), a polynomial multiplicity, \([2(1+|\omega|)]^n/n!\), and a common exponential in \(|\omega|\). The conjugate-reflected sum satisfies the corresponding estimate after removing \(e^{-iqz}\) from its incoming radial phase, that is, after multiplying the reflected sum by \(e^{iqz}\). At joint zeros the two plane exponentials after removal of radial phases are inverses. With \(\mu=d\cdot\omega\) and \(\|D(z)-zI\|\le1\) on \(\Omega\), this gives
\[
 |z|\ \hbox{bounded over bounded angular sets},\qquad
           |\Im(q(\mu-1)z)|\le C(1+|\omega|).
\]
These are exactly the compact-cut hypotheses of C142 §§5.2,6. Specifically for a real \(\omega_0\ne\pm d\) and a real orthonormal tangent basis \(u,v\), restrict **both already defined holomorphic functions to the same** affine quadric line in each direction \(u\pm i v\), parametrized by \(\mu=d\cdot\omega\). The line has \(|\omega|\le C_{\rm line}(1+|\mu|)\). The common zero set on that line times \(\Omega\) is proper since \(\omega_0\) real and \(z\to+\infty\) gives plane modulus one and decaying scatter. C142 Lemma 6.1, the compact-segment analytic-curve law, now states that each common curve germ through a real \(z>1\) is at constant \(z\) (its same-line consequence, Lemma 6.2). This step uses the real segment cut and the phase bounds, independent of the physical boundary datum at the inner endpoint.

For clarity, if a real two-dimensional smooth wall patch were zero, it would have regular points with \(dW\ne0\); otherwise both Cauchy data on an open smooth disk vanish and extension by zero through the disk gives local unique continuation. The directions \(\omega=\pm d\) account for at most two spatial curves. At a remaining regular point the tangent annihilates \(dW\), making it a complex scalar times a real conormal. The zero surface of a real quadrature with nonzero gradient is analytic there and contains the given patch as a relatively open set. Its complexification is a smooth complex hypersurface on which both \(W\) and \(W^\sharp\) vanish by analytic identity. Locally it is all of \(\{W=0\}\). If \(W_z=0\), one ruling direction has nonzero angular derivative and its line would give a common curve with nonconstant \(z\). Thus \(W_z\ne0\), and the graphs of \(\{W=0\}\) along both ruling lines have constant \(z\); both angular derivatives vanish. This holds throughout a smaller real regular patch, so it has constant \(z=z_1>1\). By analytic identity in the angles, \(W(z_1,\omega)=0\) for **all** \(\omega\in S^2\).

The full ellipsoid \(X(z_1,S^2)\) would consequently have the column of the true elliptical screen, since the screen lies strictly inside it. This is impossible by the hard-realizer theorem for the actual ellipsoid column, ellipsoid-hard-realizers-and-convex-stability-v2.md, native verification 20261129T144309Z_19cbe822eb46: any compact hard realizer with connected complement must contain the solid ellipsoid. The screen is planar and its complement connected. This is an application of the independently established positive-volume ellipsoid result; it does not assume a uniqueness result for the limiting screen. Thus no real zero sheet exists. Real analytic stratification gives local zero-set dimension at most one. Its countable union of smooth curve pieces and isolated points has zero three-dimensional Newtonian capacity (logarithmic tube cutoffs on compact Lipschitz arcs). Removing this locally stratified subset from the connected three-dimensional screen fluid leaves it path connected, for instance by perturbing any compact path off a locally finite stratification of codimension at least two.

### Identification among all compact hard realizers

Let \(U_H\) be the variational total of a compact equal-data hard set with connected complement, locally \(H^1\) after zero extension. Let \(P_\infty\) be the unbounded component of \(\mathbb R^3\setminus(H\cup K)\). Exterior uniqueness gives \(U_H=W_K\) there. Locally off \(K\), the zero extension of \(U_H|_{P_\infty}\) across the other components and \(H\) is \(H^1\) and zero quasi-everywhere on \(H\). To check it, use a cutoff supported away from \(K\), approximate in the hard space by smooth functions vanishing near \(H\), and restrict each to \(P_\infty\); the restriction followed by zero extension is smooth for the approximants and contracts the energy norm. This \(H^1\) function is \(W_K\mathbf 1_{P_\infty}\) off \(K\). On the connected open nonzero part of that fluid, its quotient by \(W_K\) is an \(H^1_{\rm loc}\) indicator. Its weak gradient is zero since its square equals itself and its values are zero or one. It equals one near infinity, and hence everywhere almost surely in the volume sense on this connected set. As the zero set is locally polar, the restricted function agrees with \(W_K\) throughout the screen fluid in \(H^1_{\rm loc}\) and quasi-everywhere. It follows that \(\operatorname{cap}_N(H\setminus K)=0\); use an exhaustion away from \(K\). Also no other open joint fluid component can exist: it would contain a positive-volume open nonzero set on which the indicator was zero.

If \(H\) missed a relative interior point of \(K\), its open fluid would contain a ball about that point. There \(U_H\) would analytically continue \(W_K\) across both faces and the screen source density would vanish on an open face disk. On the connected relative interior of \(K\) the normal derivative jump of \(W_K\) is analytic: on each side odd reflection through the flat face continues the homogeneous Helmholtz total analytically because its Dirichlet data are zero. The jump would therefore vanish on the entire relative interior. The remaining distributional source \((\Delta+k^2)W_K\), locally in \(H^{-1}\) by finite screen energy, would be supported solely on the smooth rim curve. Such a distribution is zero, since the rim has Newtonian capacity zero and tests vanishing near it are dense in local \(H^1\). The entire scattered field would then be smooth, globally outgoing and homogeneous, hence identically zero. The resulting plane cannot have zero Dirichlet trace on the positive-area screen. Thus \(K^\circ_{\Pi}\subset H\), and closure gives \(K\subset H\). Conversely a polar addition does not change the local Dirichlet spaces or the scattering solution. This proves assertion 2.

### Passage to legal smooth three-dimensional obstacles

Suppose assertion 3 failed along \(\epsilon_j\downarrow0\). By compactness take \(d_j\to d,\ k_j\to k\in[0,k_{\max}]\). For \(k=0\) the established small-capacity singleton theorem (absolute-capacity-singleton.md) applies eventually since all materials lie in a fixed ball of bounded capacity. If \(k>0\), their local hard spaces Mosco-converge to those of \(K\). The proof for the circular case in flat-solids-over-circular-disk.md, native verification 20261129T131654Z_c8331cc63314, uses only the flat projection estimate at this stage: on covered projections integrate the normal derivative from the screen plane to a material point within distance \(\epsilon_j\), obtaining the squared planar trace bound \(\epsilon_j\|\partial_3 v_j\|_2^2\) first for smooth hard tests and then by density. On uncovered projections the planar \(L^4\) trace bound and their vanishing area suffice. The smooth ellipse rim is polar, and recovery follows by approximating functions by smooth ones vanishing near \(K\). The outer-sphere radiation formulation and the Gårding inequality then give uniform local energy, convergence in \(L^2\) on the housing and smooth convergence off \(K\) to \(W_K\), as well as uniform real scattered \(O(1/|x|)\) decay outside a common ball. This part of the variational proof uses only the connected screen fluid and outgoing uniqueness.

Every point of the limiting nonzero screen fluid has a compact path in it to the remote exterior. It eventually belongs to the unbounded nonzero component of the fields of \(A_j\), by smooth convergence on the path and uniform far decay. If a bounded nonzero component existed for infinitely many \(j\), a chosen sequence of such components would have volumes tending to zero by dominated convergence, since \(K\) and the complex zero set are volume-null. But the true field on such an open component has zero Dirichlet trace, is a nonzero eigenfunction at \(k_j^2\), and gives a uniform positive volume lower bound by zero extension and the three-dimensional Sobolev inequality. Membership in \(H^1_0\) follows by value truncations of real and imaginary parts, using continuity and zero boundary values. Thus the fields of the legal \(A_j\) eventually have connected nonzero fluid.

If a competing original material protrudes outside \(\bar A_j\), the nonzero set of the field in that open protruding material cannot reach infinity. Indeed the field is zero on the relative boundary, inside \(G_{A_j}\), of the unbounded joint-fluid component, by equality there, continuity and the competitor's zero wall condition. Interior analyticity precludes the entire protruding open piece being zero. This contradicts the preceding connectedness and does not assume equal fields in any hidden joint fluid. Hence the competitor is contained in \(\bar A_j\). A contact of nested legal walls forces equality, either by the original exposed-contact theorem or the moving-center harmonic polynomial proof in nearest-points-of-enclosing-physical-zero-walls-contact-curvature-and-quadratic-jets.md applied with the competing inner wall. Strict nesting would give a nonzero physical Dirichlet shell eigenfunction at \(k_j^2\), while the containing slab of thickness \(2\epsilon_j\) has Dirichlet Poincaré lower bound \(\pi^2/(4\epsilon_j^2)\) by zero extension and the one-dimensional inequality. This is impossible for large \(j\). The subsequence contradiction proves the uniform assertion.



# Supporting original proof 2026-12-02-inner-compactness-enclosure-dichotomy-and-escaping-beam-volume.md

# Limits of exactly matching double walls when only the inner body is compact

## Statement

Fix \(k>0\), \(d\in S^2\), and \(p(x)=\exp(ikd\cdot x)\). An original body is a bounded path-connected smooth solid with compact connected entire boundary and connected exterior, as in CB.md. Let \(A_j\Subset B_j\) be original bodies and let \(I_j\) be entire complex Helmholtz solutions. The sound-soft scattered fields of \(A_j\) and \(B_j\), for the same \(I_j\), have exactly equal complete complex far fields. Assume \(A_j\to A\) smoothly as original bodies, for example by smooth normal graphs over \(\partial A\) with their bounded material sides. Write \(U=U_A[p]\), \(G_A=\mathbb R^3\setminus\bar A\),
\[
  N_\infty=\text{unbounded component of }\{x\in G_A:U(x)\ne0\},
  \qquad T_A=G_A\setminus N_\infty,\qquad
  v_k=\frac{4\pi}{3}\left(\frac{\pi}{k}\right)^3 .
\]
All distances and volumes below are Euclidean. The assumptions on the illumination are stated separately in each case.

1. Suppose all \(\bar B_j\) lie in a compact set \(K\) contained in an open ball \(Q\), and \(I_j\to p\) in \(L^2(Q)\). Then
   \[
     2v_k\ \le\ \liminf_j|B_j\setminus\bar A_j|
          \ \le\ \limsup_j|B_j\setminus\bar A_j|
          \ \le\ |T_A\cap K|.                                             \tag{1}
   \]
   Also
   \[
      \limsup_j\operatorname{dist}(\bar A_j,\partial B_j)
                    \le\operatorname{dist}(\bar A,N_\infty).               \tag{2}
   \]
   In particular a limit \(A\) with connected physical nonzero set rules out the entire bounded construction. A single point of \(\partial A\) in \(\overline{N_\infty}\) rules out uniformly positive clearance in that construction. The exterior bodies need no uniform geometric regularity for (1) or (2).

2. Under the same bounded-housing hypotheses, assume \(\operatorname{dist}(\bar A_j,\partial B_j)\ge\delta>0\). Take any Hausdorff-convergent subsequence of the compact outer walls and call its limit \(M\). Then \(M\Subset G_A\). If
   \[
               (U(x),\nabla U(x))\ne(0,0)\qquad(x\in M),                  \tag{3}
   \]
   \(M\) is the compact connected real-analytic boundary of an original body \(B\), the outer walls on this subsequence converge smoothly to \(M\), \(A\Subset B\), and \(A,B\) give **exactly equal complete complex far fields for the prescribed single unit plane**. A sufficient condition for (3) is a uniform positive lower bound on the absolute values of the actual complex normal derivatives on the approximating outer walls. In particular failure to yield a smooth outer wall on a given Hausdorff subsequence requires at least one point of \(M\) where the full complex first jet vanishes. This statement applies to arbitrary genera and nonconvex solids.

3. Now assume \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), with no common housing assumption on \(B_j\). On any subsequence on which \(\sup_{x\in B_j}|x|\to\infty\), every fixed centered closed ball is contained in \(B_j\) eventually. Thus, if \(|T_A|<2v_k\), every exactly matching sequence must exhaust space in this sense. The same conclusion holds if there is a uniform positive clearance and \(\operatorname{dist}(\bar A,N_\infty)=0\).

   There is a quantitative version for \(I_j=H\alpha_j=\int_{S^2}e^{ik\omega\cdot x}\,d\alpha_j(\omega)\), where \(\alpha_j\) are finite complex measures. Assume \(\alpha_j(S^2)\to1\) and both absolute moments
   \[
      s_j^\perp=\int_{S^2}|\omega-(\omega\cdot d)d|\,d|\alpha_j|,\qquad
      s_j^\parallel=\int_{S^2}(1-\omega\cdot d)\,d|\alpha_j|
   \]
   tend to zero. On every such escaping subsequence, all sufficiently large \(B_j\) contain the cylinder
   \[
      |x-(x\cdot d)d|<\frac1{16k s_j^\perp},\qquad
      |x\cdot d|<\frac1{16k s_j^\parallel}.                              \tag{4}
   \]
   A zero denominator means the corresponding extent is infinite and therefore prevents escape through such indices. If \(\|\alpha_j\|_{\rm TV}\le M_0\) and the supports lie in forward caps of half-angle \(\delta_j\downarrow0\), the required transverse radius and axial half-length are respectively at least \(c/(M_0 k\delta_j)\) and \(c/(M_0 k\delta_j^2)\). The required outer volume is at least \(c'/(M_0^3 k^3\delta_j^4)\), with absolute positive constants. The mass hypothesis remains in force.

4. Under \(I_j\to p\) in \(L^2_{\rm loc}(\mathbb R^3)\), even escape through **exact spherical** outer walls is impossible if their centers stay bounded. More generally take \(I_j=H\alpha_j\) with finite complex measures. Suppose \(R_j\to\infty\), the centers \(o_j\) stay bounded, and each point of the sphere \(S(o_j,R_j)\) is within distance \(\eta_j\) of \(\partial B_j\), where
   \[
                        R_j\eta_j(1+\|\alpha_j\|_{\rm TV})\to0.            \tag{5}
   \]
   Such a sequence is also impossible. The condition is one-sided in the distance from the comparison sphere. For exact spheres no bound on the growth of the entire incident fields at infinity is needed.

## Proof

**Convergence from the inner body.** Let \(u_j=I_j+w_j\) be the total field for \(A_j\). The functions \(I_j-p\) solve the Helmholtz equation. Interior estimates give smooth convergence on compact subsets of every open set on which the stated local \(L^2\) convergence holds. On any fixed housing ball compactly containing the inner solids this gives convergent Dirichlet data, with every derivative, after pullback to \(\partial A\). The usual exterior Dirichlet solution then gives \(w_j\to w_A[p]\) smoothly on compact subsets of \(G_A\) and convergence of the far fields in every smooth norm. One way to see this is to truncate outside the inner solids at a fixed sphere inside the calibration ball. Pull back by diffeomorphisms equal to the identity near the sphere and use its exact outgoing exterior Dirichlet-to-Neumann map. The pulled-back variational operators converge in norm \(H^1\to (H^1)^*\) on the subspace with zero inner trace. The limiting operator is invertible by exterior uniqueness and the Fredholm alternative, so the inverses converge as well. Subtracting smooth lifts of the inner data gives \(H^1\) convergence. Interior elliptic regularity gives convergence in all smooth norms on interior compact sets. The outgoing representation on a slightly larger, fixed sphere also gives this convergence on arbitrary compact exterior patches and
   \[
            |w_j(x)|+|\nabla w_j(x)|\le C/(1+|x|)
                       \quad\text{outside a fixed ball}.                   \tag{6}
   \]
   The second assertion concerns the scattered fields, whose entire exterior propagation is determined by their Cauchy data on the fixed sphere. To choose this sphere for an arbitrary calibration ball \(Q\), use its own center and a slightly smaller radius enclosing the compact housing. Relation (6) does not require \(\|\alpha_j\|_{\rm TV}\) to be uniformly bounded.

Rellich's lemma and connectedness of \(G_{B_j}\) give equality of the two total fields in \(G_{B_j}\). Strict nesting and continuity give \(u_j=0\) on the entire \(\partial B_j\), inside \(G_{A_j}\). The unit modulus of \(p\) and the outgoing decay give \(U\ne0\) outside a fixed ball, so \(N_\infty\) is well defined and \(T_A\) is bounded.

**Trapped volume and clearance.** A fixed point \(x\in N_\infty\cap K\) can be joined inside \(N_\infty\) to a point outside \(K\) by a compact path inside \(Q\). Indeed, start with a path to the unbounded region and stop it at its first hit on a sphere compactly contained in \(Q\) and enclosing \(K\). The minimum of \(|U|\) on the path is positive. The \(u_j\) converge uniformly there and hence the path meets no \(\partial B_j\) eventually. Its endpoint lies outside \(\bar B_j\), so \(x\) also lies outside \(\bar B_j\). Every fixed interior point of \(A\) lies inside \(A_j\) eventually. Integrating the resulting upper bound for the pointwise upper limit of \(\mathbf 1_{B_j\setminus\bar A_j}\) on \(K\), using that \(\partial A\) has measure zero, gives the upper bound in (1).

For any \(x\in N_\infty\), the preceding argument applies if \(x\in K\), and \(x\notin\bar B_j\) holds automatically if \(x\notin K\). For \(y\in\bar A\), choose \(y_j\in\bar A_j\) tending to \(y\). The segment from \(y_j\) to \(x\) must meet \(\partial B_j\). Taking the limiting upper bound and then the infimum over \(x,y\) proves (2).

No real phase multiple of \(U\) is real-valued on an open fluid ball. Such real-valuedness would extend through connected \(G_A\) by unique continuation of the missing quadrature, whereas evaluating \(p+O(|x|^{-1})\) along \(x=td\) arbitrarily far away gives every phase. Consequently for large \(j\) no real linear combination of the two quadratures of \(u_j\), with unit coefficient vector, vanishes identically in its own fluid. Otherwise extract a limiting real unit vector and pass to the limit on a fixed fluid ball in \(Q\). Unique continuation also gives independence on every nonempty open subset of that fluid. The real and imaginary parts on \(W_j=B_j\setminus\bar A_j\) are therefore independent, vanish on the whole boundary and are Dirichlet eigenfunctions at \(k^2\). Choose a nonzero real combination with integral zero over \(W_j\). Both its positive and its negative parts have nonzero \(L^2\) norm. Each belongs to \(H^1_0\) of its respective sign domain, by truncating at positive levels and using the zero trace on the smooth shell walls. Testing the eigenfunction equation on the signed parts gives Rayleigh quotient \(k^2\) for both. The Faber–Krahn inequality in dimension three gives volume at least \(v_k\) for each sign domain. This proves the lower bound in (1). If the nonzero set is connected then \(T_A\) is a zero set of a nonidentically vanishing real-analytic function, for instance \(|U|^2\), and has volume zero.

**Smooth recovery of a bounded outer wall.** The positive clearance, smooth inner convergence and uniform housing imply \(M\Subset G_A\cap Q\), with \(\operatorname{dist}(M,\bar A)\ge\delta\). The Hausdorff limit of nonempty connected compact sets is nonempty, compact and connected. For every \(x\in M\) choose \(x_j\in\partial B_j\) tending to \(x\). Smooth local convergence gives \(U(x)=0\). Equation (3) gives a real quadrature \(f\) with nonzero gradient at \(x\). In a small coordinate cylinder around \(x\), \(\{f=0\}\) is a single real-analytic graph over a disk. Choose its smaller concentric disks and its top and bottom so that \(f\) has fixed opposite signs on the two faces and its vertical derivative is bounded away from zero in the closed cylinder. The corresponding quadrature \(f_j\) of \(u_j\) then has exactly one smooth graph in this cylinder, converging to the graph of \(f\) in every smooth norm after restricting to a smaller disk.

Every point of \(\partial B_j\) in the open cylinder lies on this graph. The set of graph points belonging to \(\partial B_j\) is relatively closed and relatively open. Openness follows since two embedded surfaces of equal dimension, one locally contained in the other, agree locally by the inverse function theorem. The graph is connected and the chosen \(x_j\) intersect it for all sufficiently large \(j\). Thus the **whole graph** belongs to \(\partial B_j\). Hausdorff passage shows the same whole graph belongs to \(M\); every point of \(M\) in the smaller cylinder belongs to that graph by the limit equation. These neighborhoods prove that \(M\) is a compact connected embedded real-analytic surface without boundary. A finite cover and the local smooth graph convergence imply that, for large \(j\), the nearest-point projection makes \(\partial B_j\) a single global normal graph over \(M\), converging smoothly. In detail, Hausdorff convergence puts all of \(\partial B_j\) in a tubular neighborhood; any two points above the same base point of \(M\) would eventually lie in one of these smaller cylinders, in which the normal projection of the converging single graph is locally injective with a uniform inverse neighborhood. Surjectivity follows by compactness and openness of the projection on the connected \(M\).

Jordan–Brouwer separation gives a bounded inside \(B\) and connected unbounded outside. The sidedness of the convergent graphs identifies the inside as the limit of \(B_j\): exterior points far from the housing are outside all bodies, and a small ambient isotopy supported in the tubular neighborhood carries \(M\) onto \(\partial B_j\) and thus carries its bounded side onto \(B_j\). Smooth convergence of \(A_j\) and the clearance give \(A\Subset B\). The zero trace \(U|_M=0\) and the same incident and outgoing conditions identify \(U\) in \(G_B\) as the physical field of \(B\). Its complete far field agrees with that of \(A\). Finally \(\nabla u_j\) on \(\partial B_j\) is the complex scalar normal derivative times the real unit normal. A positive uniform lower bound there passes to \(|\nabla U|\) on \(M\), proving the sufficient condition and its contrapositive.

**Escape and the angular moments.** Fix any sufficiently large \(R\) with \(U\ne0\) on \(S_R=\partial B_R(0)\) and \(\bar A_j\subset B_R(0)\) for large \(j\). Local convergence gives no zeros of \(u_j\) on \(S_R\) for all sufficiently large \(j\). On a subsequence escaping in circumradius, \(B_j\) has a point outside \(S_R\) eventually. A material path from \(A_j\) to this point gives \(B_j\cap S_R\ne\varnothing\). Since \(S_R\) is connected and misses \(\partial B_j\), it lies entirely in \(B_j\). If a fluid point were inside \(S_R\), it could not reach infinity in the connected open \(G_{B_j}\). No boundary point can be inside the sphere either, since every boundary point has fluid points arbitrarily close. This proves \(\bar B_R(0)\subset B_j\). Apply this to every fixed sufficiently large \(R\). Under either extra hypothesis in part 3, (1) or (2) forbids every bounded subsequence, so the full sequence escapes.

For the angular version write \(x_\perp=x-(x\cdot d)d\). Factoring out \(p(x)\) and using \(|e^{it}-1|\le|t|\) yields
\[
  |I_j(x)-p(x)|\le|\alpha_j(S^2)-1|
           +k s_j^\perp |x_\perp|+k s_j^\parallel|x\cdot d| .             \tag{7}
\]
This implies local convergence and is \(<1/4\) on (4) for large \(j\). Take a fixed \(R\) so large that \(|w_j|<1/4\) outside \(B_R(0)\), by (6). The part of the cylinder (4) outside the closed ball is connected for large \(j\); every radial direction contains its segment of radii between \(R\) and \(2R\), and each other point can be joined to the sphere of radius \(3R/2\) along its ray. The whole connected set misses \(\partial B_j\) by (7), and it meets \(B_j\) since \(\bar B_{2R}(0)\subset B_j\) eventually. The portion inside the closed ball already lies in \(B_j\). This proves (4), including the infinite-extent interpretation. The cap estimates follow from \(s_j^\perp\le M_0\sin\delta_j\) for small \(\delta_j\), \(s_j^\parallel\le M_0(1-\cos\delta_j)\), and the cylinder volume formula.

**Large spherical walls.** Pass to a subsequence on which \(o_j\to o\) and \(e^{-2ikR_j}\to\tau\), \(|\tau|=1\). Use orthonormal complex spherical harmonics \(Y_{\ell m}\). The regular expansion of \(I_j\) about \(o_j\) has coefficients \(a_{j,\ell m}\) multiplying \(j_\ell(kr)Y_{\ell m}(\theta)\). For each fixed \(\ell,m\), convergence on a fixed ball about the moving centers yields
\[
    a_{j,\ell m}\longrightarrow
       a_{\ell m}=4\pi i^\ell e^{ikd\cdot o}\overline{Y_{\ell m}(d)}.
\]
For example, project onto that spherical harmonic at one fixed radius with \(j_\ell\ne0\). The scattered expansions outside a common large sphere about those centers have coefficients \(b_{j,\ell m}\) multiplying \(h_\ell^{(1)}(kr)Y_{\ell m}\), and each converges to \(b_{\ell m}\), the corresponding coefficient of \(w_A[p]\) about \(o\). This follows by the same projection at a fixed radius, using smooth scattered convergence and the nonvanishing of \(h_\ell^{(1)}\) on positive real arguments.

For exact spheres \(u_j(o_j+R_j\theta)=0\). Under (5), a segment of length at most \(\eta_j\) joins each sphere point to a wall point in the far fluid of \(A_j\), where \(u_j\) is smooth. The full gradient is bounded there by \(k\|\alpha_j\|_{\rm TV}+C/R_j\). Hence the trace on the sphere is uniformly \(o(1/R_j)\). Project it at each fixed \(\ell,m\) and use the fixed-order asymptotic \(h_\ell^{(1)}(z)\sim(-i)^{\ell+1}e^{iz}/z\). In both cases
\[
  b_{\ell m}=-\tfrac12 a_{\ell m}\bigl[1+(-1)^{\ell+1}\tau\bigr],
\]
since \(j_\ell=(h_\ell^{(1)}+\overline{h_\ell^{(1)}})/2\) on the positive axis. In the specified \(e^{ikr}/(4\pi r)\) convention the centered far-field coefficient is \(4\pi(-i)^{\ell+1}b_{\ell m}/k\). All these coefficients together are those of the distribution
\[
       \frac{8\pi^2 i}{k}e^{ikd\cdot o}
                   \bigl(\delta_d-\tau\delta_{-d}\bigr).
\]
Here \(Y_{\ell m}(-d)=(-1)^\ell Y_{\ell m}(d)\). The true centered far field is \(e^{ik\theta\cdot o}F_A(\theta)\), a smooth function. It cannot equal a distribution with two distinct nonzero atoms. This contradiction proves part 4.

The bounded recovery criterion isolates the remaining existence step. It requires actual exact matches calibrating throughout a housing of the inner body and the prospective second wall. The compact double-wall construction with calibration on a slit exterior does not supply that hypothesis. The unbounded estimates allow outer walls departing sufficiently from spheres, and they do not control families in which the inner body also escapes.


# Supporting original proof CB.md

# 三维固定单位平面波声软障碍的 CB 唯一性问题

任意预先固定实数 \(k>0\) 和方向 \(d\in S^2\)。唯一物理入射是系数严格为一的 \(p(x)=e^{ikd\cdot x}\)。

障碍 \(D\subset\mathbb R^3\) 是非空、有界、路径连通的开集。它的整个边界是一侧嵌入的紧致连通 \(C^\infty\) 曲面，自身的完整外域 \(G_D=\mathbb R^3\setminus\overline D\) 连通。允许一切符合这些条件的嵌入和拓扑。两个物体的共同流体可以有有界分支。

在整个 \(G_D\) 上取声软总场 \(U_D=p+s_D\)，满足 \((\Delta+k^2)U_D=0\) 和 \(U_D|_{\partial D}=0\)。散射场 \(s_D\) 满足出射 Sommerfeld 条件。固定远场约定
\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}),\qquad \theta\in S^2 .
\]

解决以下数学问题。证明对于每对这样的障碍，在所有观察方向上 \(F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\) 推出 \(D_1=D_2\)，或构造满足上述全部条件、在同一预设入射下有完全相同复远场的两个不同障碍。若使用标准化频率和方向，须给出返回给定 \(k,d\) 的精确变换。两种结论都要求完整论证和独立的全链核验。


# Archived separated-system proof c95b1ec5ac00e6fba3118c9bd938912aa2bf6f47

# C141 — the complete prolate response for one arbitrary real incident direction

Complete author candidate for T_pro_all, pending the coordinator's independent
native review. RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
No historical axial acceptance is interpreted as an all-order theorem.
The exact final target and complete original task appear last.

## 1. Coordinates, conventions and the fixed forward problem

Fix the original k>0, center c, axis b and direction d independently, with
|b|=|d|=1 and a_parallel>a_perp>0. Choose an orthonormal coordinate frame
whose third axis is b. This does not change d or its angle with b. Put

    f=sqrt(a_parallel^2-a_perp^2), q=kf>0,
    x0=a_parallel/f>1, P(z)=z^2-1,
    Omega=C\[-1,1], Q={omega in C^3: omega.omega=1}.

Dot products on complex vectors are bilinear; ||omega|| is the Hermitian
norm. The Joukowski map z=(zeta+zeta^-1)/2 is a biholomorphism from
|zeta|>1 to Omega. Indeed its quadratic roots have product 1; neither lies
on the unit circle unless z lies in [-1,1], and exactly one root has modulus
greater than 1. Its derivative does not vanish there. Thus

    s(z)=(zeta-zeta^-1)/2, D(z)=diag(s(z),s(z),z),
    h(z)=s(z)-z=-zeta^-1, |h(z)|<1.                    (1.1)

This fixes s/z->1 at infinity, s^2=P, and s^sharp=s. The domain Omega has
fundamental group Z, generated by a sufficiently large circle around the cut.

On real coordinates set

    X(z,omega)=c+f D(z)omega, z>1, omega in S^2,
    Sigma={c+t b: |t|<=f}, Phi(z,omega)=q d.D(z)omega.

X is a real analytic diffeomorphism onto R^3\Sigma, including both exterior
axis rays. Its inverse is

    z=(|x-c-fb|+|x-c+fb|)/(2f),
    omega_perp=(x-c)_perp/(f s(z)),
    omega_3=(x-c).b/(fz).

These formulas are analytic off Sigma, and z extends continuously to all
R^3, with z=1 on Sigma. The original plane is exactly
exp(ikd.c) exp(iPhi), with coefficient one.

For eta=omega_3 and longitude phi the metric calculation gives

    f^2(z^2-eta^2)(Delta+k^2)
      =partial_z(P partial_z)+Delta_S2+P^-1 partial_phi^2
         +q^2 z^2-q^2 eta^2.                          (1.2)

It also gives volume f^3(z^2-eta^2) dz d omega and gradient energy

    f integral [P|v_z|^2+|grad_S2 v|^2+P^-1|v_phi|^2] dz d omega. (1.3)

The identity (z^2-eta^2)/(P(1-eta^2))=1/P+1/(1-eta^2) verifies the extra
longitude term. The longitude vector field is smooth on S^2 and vanishes
at its poles; the formulas hold globally in sphere charts. These are the
full-mode formulas reconstructed in C048_P.md §§1–2, with its focal distance
renamed f and its nonnegative eigenvalue convention retained.

We use the following fixed-domain forward foundation from the complete
C048_P.md Appendix F, at its exact binding in DEPENDENCIES.md. For a fixed
bounded smooth obstacle with connected exterior, every real k>0, and an
enclosing sphere, the exact outgoing spherical Dirichlet-to-Neumann operator
T_k is bounded H^(1/2)->H^(-1/2). On H1 functions with zero inner trace the
form integral(grad u.grad conjugate(v)-k^2u conjugate(v)) minus the outer
T_k pairing is a bounded isomorphism to the dual. The outgoing exterior
Dirichlet solution is unique, has smooth one-sided traces for smooth data,
and is O(1/r); zero full complex far field implies zero in the connected
exterior. The supplied foundation proves this at every k>0 by explicit
spherical outgoing multipliers, coercive reference form, compact perturbation,
positive imaginary flux and continuation. No interior-eigenfrequency
exclusion or inverse uniform over different obstacles is used.

## 2. All angular orders: uniform tails and the actual plane coefficients

Let H_lm be an orthonormal complex spherical harmonic basis. For M=|m| and
l>=M choose

    E_l^M(t)=N_lM P_l^M(t),
    N_lM=sqrt((2l+1)(l-M)!/[2(l+M)!]),
    H_lm(omega)=E_l^M(eta) exp(im phi)/sqrt(2pi).

P_l^M uses the Condon–Shortley convention. Each H_lm is the restriction of
a homogeneous harmonic polynomial, used below to extend it to Q. The
negative-order phases chosen here only change the usual basis by unit
constants. In each m-sector the operator

    A=-Delta_S2+q^2 eta^2

has the complete real radial-angular eigenbasis S_nm and eigenvalues Lambda_nm,
n>=M. Write

    Y_nm=S_nm(eta) exp(im phi)/sqrt(2pi),
    S_nm=sum_(l>=M) c_nl^M E_l^M, sum_l |c_nl^M|^2=1.

The coefficients can be real. The compact form construction of C048_P.md
§2 applies on each invariant sector; min-max gives

    n(n+1)<=Lambda_nm<=n(n+1)+q^2,  m^2<=Lambda_nm.     (2.1)

This uses the ordered eigenvalue n-M in that sector, not a global simple
spectrum. Multiplication by eta has off-diagonal coefficients

    alpha_l=sqrt((l^2-M^2)/[(2l-1)(2l+1)]), alpha_M=0,
    eta E_l^M=alpha_l E_(l-1)^M+alpha_(l+1) E_(l+1)^M.

Consequently V=eta^2 has norm at most 1 and bandwidth two, with only degree
differences 0,+2,-2. All these assertions are uniform in M. Set

    N=max(2,ceil(q^2)+2), d_l=l(l+1).

### Lemma 2.1. Uniform compressed-resolvent leakage

For n>=N and 1<=j<=floor((n-M)/2),

    ||Proj_(l<=n-2j) S_nm||_2 <=(q^2/n)^j/j!.          (2.2)

For p>=max(n,N) and every j>=0,

    ||Proj_(l>=p+2j) S_nm||_2
      <=(q^2/2)^j/[j!(p+1)...(p+j)]
      <=(q^2/2)^j/(j!)^2.                             (2.3)

**Proof.** The low compression of A is bounded above by d_a+q^2. Project
the eigen-equation and use the bounded inverse below Lambda_nm to obtain
E_a<=q^2 E_(a+2)/(Lambda_nm-d_a-q^2). At a=n-2j the denominator is at least
2j(2n-2j+1)-q^2>=nj. Iterate from E_n<=1. The high compression is bounded
below by d_a and gives F_a<=q^2 F_(a-2)/(d_a-Lambda_nm). At a=p+2j, j>=1,
the denominator is at least 2j(2p+2j+1)-q^2>=2j(p+j). Iteration proves
(2.3). Missing degrees below M contribute zero. Neither estimate depends
on a fixed-M constant, and no tail is discarded. ∎

### Lemma 2.2. Reduced endpoint regularity, simplicity and parity

For each fixed n,M, the function

    F_nm(t)=sum_(l>=M) c_nl^M N_lM (-1)^M P_l^(M)(t)  (2.4)

is entire, satisfies S_nm(t)=(1-t^2)^(M/2)F_nm(t) on -1<t<1, and obeys

    (1-t^2)F''-2(M+1)tF'
       +[Lambda_nm-M(M+1)-q^2t^2]F=0.                 (2.5)

F_nm(1) and F_nm(-1) are nonzero. The eigenspace in a fixed m-sector is
one dimensional. For n>=N, c_nn^M is nonzero and c_nl^M=0 unless l≡n mod 2.

**Proof.** For fixed M, Cauchy estimates on Legendre polynomials bound
P_l^(M) on any disk by C_(M,K) A_K^l times a fixed polynomial in l; even
the larger Cauchy bound with no polynomial would suffice. Estimate (2.3)
on the two chains p,p+1 gives normal convergence of (2.4) with every fixed
derivative. The real angular equation therefore gives the entire identity
(2.5). At t=1 the coefficient determining the (j+1)st Taylor coefficient
from preceding ones is -2(j+1)(j+M+1), nonzero for j>=0. Thus F(1)=0
would force every coefficient zero. The same holds at -1. Any two regular
eigenfunctions with the same Lambda are scalar multiples, by matching their
nonzero F(1) values and this recurrence, followed by uniqueness. Reflection
t->-t must therefore act by a sign.

For n>=N, the diagonal operator d_l-Lambda on degrees l!=n is invertible
with inverse norm at most 1/n: below n the gap is at least 2n and above n
it is at least 2n+2-q^2>=n. The eigen-equation gives
||Proj_(l!=n) S_nm||<=q^2/n<1. Hence c_nn!=0, and reflection has the parity
of E_n^M, namely (-1)^(n-M). Orthogonality then removes the opposite parity
coefficients. This proves only sector simplicity; collisions across different
m are allowed. ∎

### Lemma 2.3. Holomorphic full angular functions and uniform growth

Each Y_nm extends holomorphically to Q. There are fixed constants C_S,a>0,
depending on q only, such that for all n and -n<=m<=n,

    |Y_nm(omega)|<=C_S(n+1) M_omega^n exp(a M_omega),
    M_omega=2(1+||omega||).                            (2.6)

One can take C_S=6(N+2), a=N+2+2q.

**Proof.** The spherical addition identity, continued as a polynomial
identity in two independent complex sphere variables, gives

    sum_(m=-l)^l |H_lm(omega)|^2
      =(2l+1)P_l(||omega||^2)/(4pi), omega in Q.

To justify continuation, first fix one real sphere variable and use local
real-form uniqueness in the other, then interchange them. The identity
extends on the connected quadric; equivalently it is the harmonic-polynomial
addition identity restricted to omega.omega=zeta.zeta=1. Since
||omega||^2>=|omega.omega|=1 and

    P_l(t)=pi^-1 integral_0^pi(t+sqrt(t^2-1)cos v)^l dv
       <=(t+sqrt(t^2-1))^l<=(2t)^l, t>=1,

we have |H_lm(omega)|<=sqrt(l+1) M_omega^l, uniformly in m. The integral
formula itself follows by summing its generating function:
pi^-1 integral[1-u(t+sqrt(t^2-1)cos v)]^-1 dv
=(1-2tu+u^2)^-1/2 for small u; coefficient comparison gives P_l.

For fixed n,M, (2.3) on two parity chains now proves normal convergence
of sum c_nl H_lm on Q, and therefore holomorphy in every chart. For n>=N,
the head l<=n has modulus at most (n+1)M_omega^n by Cauchy–Schwarz. The
remaining single parity chain is bounded by

    sqrt(n+1) M_omega^n
      sum_(j>=1) sqrt(2j+1)(q^2 M_omega^2/2)^j/(j!)^2
       <=sqrt(n+1)M_omega^n exp(2q M_omega),

using sqrt(2j+1)<=2^j and sum x^j/(j!)^2<=exp(2sqrt(x)). For n<N keep
the head through N+1 and use (2.3) on the two tails starting at N,N+1.
Their polynomial head factors are absorbed using M_omega^(N+1)
<=exp((N+1)M_omega). The displayed C_S,a dominate both cases. This is a
joint estimate, including M comparable to n. No complex longitude chart or
square-root angular branch is used in the extension to Q. More explicitly,
for m!=0 the same function on Q is

    Y_nm(omega)=(omega_1+i sign(m)omega_2)^M
                   F_nm(omega_3)/sqrt(2pi),

and for m=0 it is F_n0(omega_3)/sqrt(2pi). The equality holds first on
the real sphere and then by holomorphic continuation. Thus odd angular
orders have an actual polynomial factor, not an unchosen square root. ∎

### Lemma 2.4. Factorial coefficients of the one prescribed boundary plane

Set v0=D(x0)d, t0=q|v0|, and define the actual coefficients

    a_nm=integral_S2 exp(iq v0.omega) conjugate(Y_nm(omega)) d omega.

There exist fixed C_I,B>0 such that

    |a_nm|<=C_I B^n/n! for every -n<=m<=n.              (2.7)

For example take B=exp(t0+q^2),
C_I=sqrt(4pi)e^t0[1+e^t0 max(1,t0)]+sqrt(4pi)N!.

**Proof.** The ordinary harmonic coefficients b_lm of the same plane obey

    |b_lm|<=sqrt(4pi)e^t0 t0^l/l!                     (2.8)

uniformly in m. Indeed the Taylor polynomial of degree l-1 is orthogonal
to degree l harmonics, and its exponential remainder on the real sphere
has modulus at most e^t0 t0^l/l!. This argument uses v0 real and fixed and
does not introduce another incident field. Since a_nm=sum_l c_nl^M b_lm,
for n>=N the low same-parity part, after the prefactor in (2.8), is bounded by

    sum_(j=0)^floor(n/2) (q^2/n)^j t0^(n-2j)/[j!(n-2j)!]
      =[z^n]exp(t0 z+q^2 z^2/n)
      <=n^-n exp((t0+q^2)n)<=B^n/n!.

Terms with degree below M are only added as positive upper bounds. For
l>n, use |c_nl|<=1 and sum_(l>n)t0^l/l!
<=e^t0 t0^(n+1)/(n+1)!<=e^t0 max(1,t0)B^n/n!.
For n<N, Cauchy–Schwarz gives |a_nm|<=sqrt(4pi). The stated constant covers
them all. No a_nm is divided by or presumed nonzero. ∎

## 3. Convergent outgoing radial construction, all orders and both cut ends

For each n,m the required radial equation is

    (P R')'+[q^2 z^2-Lambda_nm-m^2/P]R=0.              (3.1)

This follows from (1.2) and the full angular equations. We construct its
outgoing solution rather than substitute a formal asymptotic series.

### Lemma 3.1. Weighted Hankel transform and holomorphy at infinity

For every n,m there is a nonzero R_nm^+ satisfying (3.1) such that

    R_nm^+(z)=e^(iqz)/z [1+O_nm(1/z)].                 (3.2)

Its amplitude z e^(-iqz)R_nm^+ is holomorphic in |z|>sqrt(8), including
infinity. The radius is common to every n,m; no uniform constant is claimed
from the individual series in this lemma.

**Proof.** The exact outgoing spherical functions are

    h_l(w)=(-i)^(l+1)e^(iw) Q_l(i/w)/w,
    Q_l(v)=sum_(j=0)^l (l+j)!v^j/[2^j j!(l-j)!].       (3.3)

Substitution verifies the spherical equation and the finite coefficient
recursion. The same coefficients give, for l>=1,

    h_l'(w)=[l h_(l-1)(w)-(l+1)h_(l+1)(w)]/(2l+1),
    h_l(w)/w=[h_(l-1)(w)+h_(l+1)(w)]/(2l+1).

For l=0 the only admissible order is M=0 and h_0'=-h_1 is used directly;
the second recurrence is not needed at l=0. Put M=|m| and

    w_l=sqrt((2l+1)(l+M)!/[2(l-M)!]),
    J_l(z)=i^l w_l h_l(qz),
    g_M(z)=(1-z^-2)^(M/2), g_M(infinity)=1,
    D_M=partial_z-M/z.

The precise recurrence is

    D_M J_l=iq[alpha_l J_(l-1)+alpha_(l+1)J_(l+1)].    (3.4)

Indeed D_M h_l(qz)=q[(l-M)h_(l-1)-(l+M+1)h_(l+1)]/(2l+1).
The weight ratio w_l/w_(l-1)
=sqrt((2l+1)(l+M)/[(2l-1)(l-M)]) converts the lower coefficient to
i q alpha_l, and the upper ratio converts its minus sign, together with
i^l/i^(l+1)=-i, to +i q alpha_(l+1). At l=M the lower coefficient is
zero. Thus D_M^2 J_l=-q^2 sum_a V_al J_a, for exactly the symmetric
matrix V of multiplication by t^2 in the normalized E_l^M basis.

Define L_M R=(P R')'+(q^2z^2-M^2/P)R.
Since g_M'/g_M=M/(zP), direct differentiation
and the spherical equation give

    g_M^-1 L_M(g_M J_l)=d_l J_l-D_M^2 J_l
       =d_l J_l+q^2 sum_a V_al J_a.                   (3.5)

For clarity the expression before using the spherical equation is
P J_l''+(2z+2M/z)J_l'+[q^2z^2-M(M+1)/z^2]J_l.
Now define

    H_nm(z)=g_M(z) sum_(l>=M) c_nl^M J_l(z).           (3.6)

We prove the convergence needed for every manipulation. Fix r>sqrt(8).
Comparison of each term of Q_l at |z|>=r with its top term gives

    |Q_l(i/(qz))|<=e^(2qr)(2l-1)!!/(qr)^l
                     <=e^(2qr)2^l l!/(qr)^l.          (3.7)

For the term j=l-p in (3.3), its ratio to the top term at |z|=r is at most
(2qr)^p/p!, proving the first inequality by summation, including l=0.
For fixed M, w_l<=C_M(l+1)^(M+1/2). On a high chain l=p+2j with
p>=max(n,N), (2.3) and (3.7) bound the amplitude summand by a fixed n,M,p,r
constant times

    (p+2j+1)^(p+M+1) (8/r^2)^j.                     (3.8)

Here (p+2j)!/(j!)^2<=(p+2j)^p 4^j for j>=1, with the finite initial
terms treated directly. The bound is summable, on both parity chains.
In w=1/z, the amplitude z e^(-iqz)H_nm is a normally convergent sum of
polynomials times (1-w^2)^(M/2), which is holomorphic near |w|<=1/r.
It is holomorphic at w=0. Cauchy estimates on slightly larger disks in w
justify every fixed derivative; on ordinary exterior compact sets they
justify (3.4)–(3.6) termwise and all reindexings. The exact eigenvector
equation d_a c_na+q^2 sum_l V_al c_nl=Lambda_nm c_na proves (3.1) for H_nm.

Its amplitude at infinity is

    lim_(z->infinity) z e^(-iqz)H_nm(z)
       =-i/q sum_l c_nl^M w_l
       =-i/q (-1)^M 2^M M! F_nm(1) !=0.              (3.9)

The endpoint identity uses P_l^(M)(1)=(l+M)!/[2^M M!(l-M)!], obtained by
differentiating the Legendre generating function (or Rodrigues formula).
Both endpoint evaluation and the limit in (3.9) are justified by the normal
convergence already proved, not by termwise formal asymptotics. Lemma 2.2
proves nonvanishing. Divide H_nm by the constant (3.9) to obtain R_nm^+.
No quantitative lower bound on F_nm(1) is needed. ∎

### Lemma 3.2. Single-valued outgoing continuation on Omega

R_nm^+ continues single-valuedly and holomorphically to Omega. Odd M is
included. For real z>1,

    P(z) Im(conjugate(R_nm^+)(R_nm^+)')=q,
    R_nm^+(z)!=0.                                    (3.10)

**Proof.** A solution of the nonsingular linear ODE (3.1) continues along
every path in Omega. Subdivide a compact path into ODE disks to see existence;
uniqueness gives homotopy invariance. The large-circle generator of
pi_1(Omega) fixes the full outgoing germ and its derivative because (3.6)
is already single-valued on an entire outer annulus. Every loop therefore
fixes this germ. Continue from a large positive base point to x0 and apply
the monodromy principle. This proves precisely the outgoing solution needed
here. It does not presume trivial monodromy for arbitrary radial solutions.

For odd M the factor (1-z^-2)^(M/2) was the Taylor branch at infinity.
Continuing the resulting solution around the combined cut is justified by
the preceding generator argument; no individual endpoint loop is a loop
in Omega. Neither endpoint is asserted removable, and fractional-power or
logarithmic behavior at either endpoint is not excluded.

On z>1 the ODE is real, so differentiation makes the flux in (3.10)
constant. Equation (3.2) and its differentiated, convergent asymptotics fix
that constant to q. A zero of R would force zero flux. Hence

    r_nm(z)=R_nm^+(z)/R_nm^+(x0)                       (3.11)

is well defined. This is not a uniform denominator bound. ∎

## 4. Actual normalized derivative and the joint exterior amplitude bound

Choose h0=1/2, x1=x0+h0, Rphys=f(x1+1), and
X_R=B_Rphys(c)\closure(E). Let a_k be the fixed-domain form of §1 on H1(X_R),
and V0 the space with zero inner trace. Choose C_a>=1 so that

    |a_k(u,v)|<=C_a ||u||H1 ||v||H1,
    beta=inf_(0!=u in V0) sup_(0!=v in V0)
       |a_k(u,v)|/(||u||H1 ||v||H1)>0.                (4.1)

Both constants are independently finite by C048 Appendix F. Define

    C_E^2=f^3 x1^2 h0/3+f P(x1)/h0
             +f h0(1+P(x0)^-1)/3,
    C_*=C_a(1+C_a/beta)C_E^2/f,
    sigma_nm=sqrt(1+Lambda_nm), gamma=q+2.

### Lemma 4.1. Full-order physical lift bound

For all n,m,

    P(x0)|r_nm'(x0)|<=C_* sigma_nm^2.                 (4.2)

**Proof.** The single-mode field u_nm=r_nm(z)Y_nm(omega) is smooth on the
physical exterior, solves Helmholtz by (1.2), has datum Y_nm on its whole
inner wall, and is outgoing. For the last assertion use Lemma 3.1 and the
real-coordinate asymptotics, uniformly in physical direction theta:

    z=|x-c|/f+O(|x-c|^-1),
    partial_|x-c| z=1/f+O(|x-c|^-2),
    omega=theta+O(|x-c|^-2),
    partial_|x-c| omega=O(|x-c|^-3).

The smooth angular function and differentiated radial expansion give the
Sommerfeld condition. Therefore u_nm is the actual outgoing Dirichlet solution
for this datum by fixed-domain uniqueness.

Take chi(z)=1-(z-x0)/h0 on [x0,x1], zero above x1, and
G_nm=chi Y_nm. The lift is H1, has the correct inner trace, and zero outer
trace. Its norm, using (1.3), is bounded by

    ||G_nm||H1^2
      <=f^3 x1^2 h0/3+f P(x1)/h0
          +f h0[Lambda_nm+m^2/P(x0)]/3
      <=C_E^2 sigma_nm^2.                             (4.3)

We used integral|grad_S2 Y|^2<=Lambda_nm, integral|Y|^2=1 and
m^2<=Lambda_nm. In particular the extra metric term m^2/P is retained.
Write u_nm=G_nm+w with w in V0; (4.1) gives
||u_nm||H1<=(1+C_a/beta)||G_nm||H1. Green pairing against the same lift is

    a_k(u_nm,G_nm)=-fP(x0)r_nm'(x0),                  (4.4)

because the inner normal of X_R points toward decreasing z and
dS/h_z=fP(x0)d omega. Combining (4.3),(4.4) proves (4.2). This uses no
unknown norm of the all-mode analytic continuation. ∎

### Lemma 4.2. Uniform compact propagation and exterior bound

For a family of paths from x0 in Omega, each of length at most ell and
lying in |z|<=rho, |P(z)|>=delta>0, put
b_path=1+delta^-1+q^2rho^2. At every endpoint,

    |r_nm(z)|<=(1+C_* sigma_nm)exp(b_path ell sigma_nm). (4.5)

Every radial compact is covered by finitely many such paths followed by
small endpoint disks. Consequently all fixed radial derivatives have bounds
of the form C_K,j(n+1)H_K^n, uniformly in m. Furthermore, for fixed

    r=max(4,x0+1), ell=r-x0+2pi r,
    b0=1+P(x0)^-1+q^2r^2,
    H=exp(b0 ell),
    C_R=r exp(qr)(1+C_*gamma)exp(b0 ell gamma),

one has for every n,m and |z|>=r

    |z e^(-iqz)r_nm(z)|<=C_R(n+1)H^n.                 (4.6)

**Proof.** The scaled state (r_nm,P r_nm'/sigma_nm) has derivative matrix

    [0, sigma_nm/P;
     (Lambda_nm+m^2/P-q^2z^2)/sigma_nm, 0].

Its induced l1 norm is at most b_path sigma_nm, since m^2<=Lambda_nm and
sigma_nm>=1. Its initial l1 norm is bounded by 1+C_*sigma_nm. Gronwall
along arc length gives (4.5). From (2.1), 1<=sigma_nm<=n+gamma. This gives
the stated exponential-in-n bounds. Use Cauchy estimates on an enlarged
compact for derivatives, not repeated unscaled ODE estimates.

For |z|=r travel from x0 to r on the real axis and then around that circle.
Throughout these paths |P|>=P(x0), their lengths are at most ell, and
|z e^(-iqz)|<=r e^(qr). Thus (4.5) gives (4.6) on the circle. By Lemma 3.1
the same normalized amplitude is holomorphic at infinity in the whole
exterior of that circle. The maximum principle in w=1/z proves (4.6)
throughout |z|>=r. This step is where the fixed-index convergent construction
is combined with the genuinely joint estimate. All factorial weights and
possibly small endpoint normalizations have been replaced by the actual
fixed-boundary estimate (4.2). ∎

## 5. The complete actual field, all derivative tails and both phases

Define on Omega x Q

    S_out(z,omega)=sum_(n>=0) sum_(m=-n)^n
                    a_nm r_nm(z)Y_nm(omega),
    W(z,omega)=exp(iPhi(z,omega))-S_out(z,omega).        (5.1)

### Lemma 5.1. Complete normal convergence and physical identification

The sum in (5.1) is holomorphic, with every fixed mixed derivative normally
convergent on compact subsets of Omega x Q. Its physical realization

    U_tilde_E(x)=exp(ikd.c)W(z(x),omega(x))             (5.2)

is real analytic and Helmholtz on R^3\Sigma, and equals the actual total
field for E and the original coefficient-one exp(ikd.x) in E's exterior.

**Proof.** On a radial compact K, (4.5) gives
|r_nm|<=D_K(n+1)H_K^n. On an angular compact take M>=sup M_omega and set
X_K=B H_K M. The complete degree-n sum is bounded by

    2 C_I D_K C_S e^(aM)(n+1)^3 X_K^n/n!.

Since (n+1)^3<=8^n for n>=0, the entire tail from degree J satisfies

    Tail_J<=2 C_I D_K C_S exp(aM+8X_K)(8X_K)^J/J!.     (5.3)

There are 2n+1 orders; none are dropped. For any fixed mixed derivative,
apply this bound on enlarged radial/angular coordinate neighborhoods and
multiply by the corresponding Cauchy factor alpha! epsilon^-alpha in each
of the three complex coordinates. A finite chart cover gives uniform
derivative tails on each specified compact. This includes poles of real
longitude coordinates, since Q charts rather than longitude are used.

Termwise second derivatives and (1.2),(3.1) show the Helmholtz equation
on real product coordinates. At z=x0 the complete L2 eigenbasis gives
sum a_nm Y_nm=exp(iqv0.omega); normal convergence upgrades this to a
pointwise identity on the whole S^2. Thus W has zero trace on the entire
reference wall. Its real-coordinate analyticity includes both axes by the
analytic inverse X, and the PDE holds there by continuation.

For radiation, (4.6) and the same summation show that
z e^(-iqz)S_out is holomorphic also at z=infinity, normally in the angular
variables on every compact. In w=1/z, Cauchy estimates give a bounded
amplitude and its z derivative O(z^-2), uniformly for real omega in S^2;
the angular derivatives are bounded too. Hence S_out=O(1/z) and
(partial_z-iq)S_out=O(z^-2). The coordinate asymptotics in §4 give
(partial_|x-c|-ik)S_out=O(|x-c|^-2). The full scattered field is outgoing.
Exterior uniqueness now identifies (5.2) with U_E, restoring the exact
incident coefficient, phase, direction and frequency. ∎

### Lemma 5.2. Full reflected field and the sufficient linear growth bound

On the entire conjugation-invariant domain Omega x Q define

    F^sharp(z,omega)=overline(F(bar z,bar omega)),
    A_out=e^(-iqz)S_out.

This definition is made before any complex line is selected. There exist
fixed C>=1,B1>0 such that for |z|>=r and all omega in Q,

    max(|A_out(z,omega)|,|A_out^sharp(z,omega)|)
       <=C exp(B1(1+||omega||))/|z|.                  (5.4)

At common zeros W=W^sharp=0, let mu=d.omega and

    g=Phi-qz=qz(mu-1)+q h(z)d_perp.omega_perp.

Then exactly

    exp(ig)=A_out, exp(-ig)=A_out^sharp.               (5.5)

There is L0>0 such that all such common zeros obey

    |Im(qz(mu-1))|<=L0(1+||omega||),                  (5.6)

and |z| is bounded over every bounded angular subset of Q.

**Proof.** Sum (2.6),(2.7),(4.6), including the 2n+1 orders as in (5.3).
The bound is at most 2 C_I C_R C_S exp((a+8BH)M_omega)/|z|. Thus, for
example, C=max(1,2 C_I C_R C_S), B1=2(a+8BH) work. Conjugation preserves
the domain, |z| and ||omega||, so the reflected amplitude has the identical
bound. Since Phi^sharp=Phi, the two zero equations give (5.5). Therefore

    |z| exp(|Im g|)<=C exp(B1(1+||omega||))            (5.7)

for |z|>=r. Dropping the exponential yields local radial boundedness;
small |z| are already bounded by r. Taking logarithms and using |h|<1
gives (5.6) for large |z|, with the correction bounded by q||omega||.
For |z|<r, directly bound |qz(mu-1)|<=qr(1+||omega||). Increase L0 to
cover both cases. The nonzero h phase is retained throughout; no value or
removability of the field at the cut has been assumed. ∎

## 6. The exact compact-segment curve law on each of the two rulings

We use the following precise general lemma, C140_PROOF.md Lemma 5.2, with
its Lemma 5.1 and C139_PROOF.md §2.2 local-branch foundation. Its source is
the actual C140 candidate_001 at c7189317c2cfe897a3077d80c41489dd2d02114f,
not an inferred final copy. Its statement has no spheroidal-mode hypothesis.

### Lemma 6.1. Compact-segment curve law (the exact imported statement)

Let C be a closed connected pure one-dimensional analytic subset of
C_mu x (C_z\[-1,1]). Suppose |z| is bounded on C over each bounded mu disk,
and for some q>0, r0>=4 and L>=qr0,

    |Im(q(mu-1)z)|<=L(1+|mu|) on C.                   (6.1)

If C contains a point with z a real number greater than 1, then z is
constant on C. No proper projection, finite global sheet number, radial
graph, or removability at either endpoint is assumed.

**Dependency and retained-end proof audit.** We state the full argument
needed at the interface. Over a closed bounded base disk the closure of
the curve in C^2 is compact by local radial boundedness. Any added point
has z in [-1,1], by closedness in C x Omega. A holomorphic comparison F,
continuous on that compact closure, is bounded by its bounds on the base
circle and all these added ends. To see this, an alleged larger interior
value gives an interior maximum of log|F|+epsilon(|mu|^2+|z|^2), after
choosing epsilon small. On each nonconstant local analytic branch its
Laplacian is 4epsilon(|mu'|^2+|z'|^2), not identically zero, a contradiction.
This also covers ramified and vertical branches.

Over |mu-1|<=R>1 put L_R=L(R+2) and

    F_R=tanh(pi q(mu-1)z/(8L_R))/(mu-1),
    F_R(1,z)=pi qz/(8L_R).

The strip bound (6.1) makes the tanh argument have imaginary part at most
pi/8, so |tanh|<=1 and there is no pole on the actual compact curve.
On the base circle |F_R|<=1/R. At an added segment end, |z|<=1 gives
|pi q(mu-1)z/(8L_R)|<=pi/32<1/2 and thus

    |F_R|<=pi q/(4L_R)<=1/R.                           (6.2)

Here |tanh w|<=2|w| for |w|<=1/2 follows from the power-series bounds
for sinh and cosh. The quotient at mu=1 is removable. Its poles also
avoid the added ends, so compact comparison applies. Letting R grow at
each fixed curve point gives the global bound |z|<=8L/(pi q).

Define u(mu)=log max(1,sup{|z|:(mu,z) in C}), empty fibers contributing 1.
It is finite, upper semicontinuous and bounded above: any positive limiting
supremum is attained outside the deleted segment. If a harmonic majorant
v dominates u on a disk circle, v>=0 inside. Choose holomorphic V with
Re V=v and compare z exp(-V) on the compact curve. At every added end
its modulus is <=1, since |z|<=1 and v>=0. The same is true on the base
circle. Thus u<=v inside; the floor 1 is also <=exp(v). Approximate a
harmonic majorant continuous only up to the circle by inward dilations to
obtain the full disk comparison criterion. Hence u is subharmonic on C.
The one-variable bounded-above subharmonic Liouville theorem makes it
constant. This follows, for example, because any positive Laplacian mass
would force logarithmic growth of circle means; the remaining harmonic
function bounded above is constant. The constant is positive because a
given fiber contains real z>1. A fiber maximum is therefore attained in
Omega. The coordinate z has a global maximum modulus there. The maximum
principle makes it constant on every local branch through that value;
the locus of that value is open and closed in the connected curve. It is
all of C. This is the nonzero-segment-end and floored-envelope argument
of the exact cited C140 lemma, with no zero boundary value assigned to
the cut. ∎

### Lemma 6.2. Every same-line common germ through real z>1 has constant z

Fix real omega0 in S^2 with omega0!=+d,-d. Choose any real orthonormal
basis u,v of its tangent plane and put ell_+=u+iv, ell_-=u-iv. Each line

    L_±={omega0+t ell_±:t in C}

lies in Q, and d.ell_±!=0. Parameterize it by mu=d.omega:

    omega_±(mu)=omega0+ell_±(mu-d.omega0)/(d.ell_±).     (6.3)

For either sign, any nonconstant holomorphic germ in Omega x C satisfying

    W(z,omega_±(mu))=W^sharp(z,omega_±(mu))=0           (6.4)

and passing through real z>1 has constant z.

**Proof.** The equations omega0.ell_±=ell_±.ell_±=0 give the line inclusion.
If d.ell_±=d.u±i d.v=0, both real components vanish and d=±omega0,
excluded. Thus (6.3) is a global affine parameter, with
||omega_±(mu)||<=A_line+B_line|mu| for finite line-specific constants.
Equations (5.6),(5.7) give local radial boundedness over bounded mu disks
and (6.1) with one finite L_line; increase it to at least 4q. No uniform
constant as omega0 approaches ±d is required.

The common zero set in (6.4) is proper. At mu=d.omega0 and real z tending
to +infinity, Phi is real, so |exp(iPhi)|=1, whereas S_out=O(1/z). Thus
W on this line is not identically zero. The nonconstant germ lies in the
closed pure one-dimensional part of that analytic zero set, and in a
closed connected analytic component C. The exact local-branch statement
used here is C139_PROOF.md §2.2: a proper zero set in a complex surface
has a locally finite decomposition into curve branches and isolated
points; its pure curve part and its connected components are closed
analytic, with local parametrizations after finite power substitutions.
It is obtained there from Weierstrass root polynomials, finite local
monodromy and bounded root removability. Only local, never global, finiteness
is used. Apply Lemma 6.1 to this C.

Both equations in (6.4) restrict the already-defined full functions to the
SAME line. In general (W restricted to L_+)^sharp is a restriction to the
conjugate line, and is not substituted for W^sharp restricted to L_+. ∎

## 7. The actual common wall gives a complex hypersurface, then both rulings

### Lemma 7.1. Physical comparison and dense regular points

Assume the full complex far fields of D and E agree for the same original
plane. Then U_D=U_tilde_E on G_D\Sigma, where G_D=R^3\closure(D).
At every point of partial D away from Sigma,

    U_tilde_E=0, grad U_tilde_E=q_D nu,
    q_D=partial_nu U_D,                               (7.1)

with nu pointing into the actual exterior. Points of the wall where q_D!=0,
away from Sigma and with omega!=±d, form a relatively open dense set.

**Proof.** A connected open subset O of R^3 remains path connected after
removing a closed line segment. To prove this, cover a polygonal connecting
path by finitely many convex balls compactly inside O, choose intermediate
points in their overlaps outside the segment, and within each ball join its
two points via a further point. For each fixed endpoint, the bad further
points whose segment meets Sigma lie in the affine span of that endpoint
and Sigma, of dimension at most two. Two such sets cannot cover a ball.
Choosing the further point outside them gives the required detour.

Rellich equality gives U_D=U_E in the far region. Lemma 5.1 and continuation
on the connected G_D\Sigma give the asserted equality there. One-sided
smooth exterior traces across a small wall neighborhood avoiding Sigma give
(7.1). This uses U_D only in its own actual exterior, without assuming any
focal containment or relative position of D and E.

If q_D vanished on a nonempty open wall patch, extend U_D by zero through
that patch. Its two zero Cauchy traces cancel both distributional interface
terms in (Delta+k^2). Interior elliptic regularity makes the extension
smooth; the harmonic lift exp(kt)U_D(x) makes it real analytic. Zero on
one open side therefore forces zero in a ball, and throughout connected
G_D. This contradicts U_D=exp(ikd.x)+O(1/|x|). Thus nonzero q_D points
are open dense, including near any possible focal wall point.

The exceptional physical set is

    T=Sigma union {X(z,+d):z>1} union {X(z,-d):z>1}.

It is closed: a bounded convergent sequence on either curve has bounded
z by |X-c|^2=f^2(z^2-1+omega_3^2), and an endpoint z->1 has its limit
in Sigma. Off Sigma these are two disjoint smooth coordinate curves. T
cannot contain an open two-dimensional smooth wall patch. Otherwise an
open subpatch away from Sigma would lie in these one-dimensional embedded
curves, contradicting its tangent rank; Sigma alone cannot contain a
surface patch either. Hence the complement of T is also relatively open
dense on the wall. Intersect these two open dense sets. ∎

### Lemma 7.2. The actual regular wall complexifies to the full local {W=0}

At every point from Lemma 7.1's dense regular set, the actual wall in
real product coordinates is locally a real analytic surface. Its two-parameter
complexification is a smooth complex two-dimensional hypersurface H in
Omega x Q on which both W and W^sharp vanish. Locally H is precisely the
smooth hypersurface {W=0}, not just a curve inside it.

**Proof.** By (7.1) and the invertible real coordinate Jacobian, the real
differential of W at the point is a nonzero complex scalar times a nonzero
real conormal. Choose a constant phase theta so that
F=Re(e^(-i theta)W) has nonzero real differential there. Its real analytic
zero surface contains the smooth actual wall. Both have dimension two,
and the implicit-function graph over their common tangent plane makes them
equal on a smaller neighborhood. Thus the actual wall has a real analytic
two-parameter graph in a real sphere chart and the real z coordinate.

Complexify this graph in BOTH parameters. Its holomorphic graph H is a
smooth complex surface. On its real two-parameter part W=W^sharp=0.
Fixing one real parameter and applying the one-variable identity theorem,
then doing the same with the other parameter, proves both identities
everywhere on the local complex graph. Since dW!=0 at the original point,
shrink so {W=0} is a smooth complex hypersurface. H lies in it and has the
same dimension; the holomorphic graph/implicit function theorem makes their
germs equal. This equality is what permits arbitrary local ruling sections
of {W=0} to use the sharp equation. No global analyticity of D is assumed. ∎

### Lemma 7.3. Two independent ruling sections force a whole confocal wall

At every regular point of Lemma 7.1,

    W_z!=0 and d_omega W=0.                           (7.2)

On a small connected actual wall patch around that point, z is constant.
For its value b0>1, the whole trace W(b0,omega) vanishes for omega in S^2.

**Proof.** The two vectors ell_+,ell_- in Lemma 6.2 are linearly independent
over C and span T_omega0 Q. Suppose first W_z=0. Since dW!=0, at least one
of them, ell, has d_omega W(ell)!=0. In the complex surface Omega x L,
the equation W=0 is then a regular curve, locally a graph mu=psi(z);
in particular z is its nonconstant local parameter. By Lemma 7.2 this
curve is contained in H={W=0} and W^sharp vanishes on it as well. Lemma
6.2 forces z constant, a contradiction. Hence W_z!=0.

Now restrict to each of L_+ and L_- in turn. The implicit function theorem
gives a regular common-zero curve z=psi_±(mu); the curve is nonconstant
as a curve in the product because mu varies. Lemma 6.2 makes its z
coordinate constant. Differentiating its equation at the original point
gives d_omega W(ell_+)=d_omega W(ell_-)=0, and therefore d_omega W=0.

The regularity and exceptional-set exclusions are open on the real wall.
Repeat this argument at every point of a sufficiently small connected wall
patch, not only at its center. For a real tangent vector tau, the identity
dW=W_z dz and W_z!=0 imply dz(tau)=0. Hence z is constant b0 on the patch.
Projection to omega is a local diffeomorphism of this two-dimensional patch
onto an open subset of S^2, since X is a diffeomorphism and z is constant.
Thus W(b0,omega) vanishes on a real sphere open set. Its real analytic
restriction to the connected sphere vanishes on all S^2 by continuation.
Alternatively, two real parameters and successive holomorphic identities
give local zero on Q, then global zero on the connected Q. Only now has
a second complete confocal zero wall been obtained. No individual Fourier
projection was assumed zero on the unknown wall. ∎

## 8. Arbitrary-direction confocal classification and complete material closure

### Lemma 8.1. Two entire confocal zero walls are impossible for this plane

For the full W of §5, if W(a,omega)=W(b,omega)=0 for all real omega, with
1<a<b, there is a contradiction. This assertion is for the arbitrary fixed
real direction d, independent of the axis b in §1.

**Proof.** We reconstruct the short full-mode argument of C048_P.md §§3–4;
we do not invoke its axial statement (A) as a stronger theorem. On the
closed shell define the complete angular coefficients

    rho_nm(z)=integral_S2 W(z,omega) conjugate(Y_nm(omega)) d omega.

Smoothness and (1.2) give

    (P rho_nm')'+[q^2z^2-Lambda_nm-m^2/P]rho_nm=0,
    rho_nm(a)=rho_nm(b)=0.

Multiplying by the conjugate and integrating yields the exact identity

    integral_a^b P|rho_nm'|^2
      +integral_a^b[Lambda_nm+m^2/P]|rho_nm|^2
       =q^2 integral_a^b z^2|rho_nm|^2.               (8.1)

Every coefficient with Lambda_nm>q^2 b^2 is identically zero. By (2.1)
only finitely many (n,m) remain. Completeness gives the exact finite
identity W=sum rho_nm Y_nm on the open shell, first in L2 and then
pointwise by smoothness. This is full-order exact elimination after two
entire zero walls; it is not a truncation of a one-wall scattering field.

Continue each remaining scalar solution by its nonsingular real ODE to
z>1. Set v=sqrt(P)rho_nm. Direct removal of the first derivative gives

    v''+[q^2+V_nm(z)]v=0,
    V_nm=(q^2-Lambda_nm)/P+(1-m^2)/P^2.               (8.2)

The real potential V_nm is integrable on every [z1,infinity), z1>1.
For complex v, E_v=|v'|^2+q^2|v|^2 obeys
|E_v'|<=|V_nm|E_v/q. Gronwall makes v bounded on that half-line, hence
rho_nm=O(1/z), for all fixed surviving modes, regardless of radial phase.
Their finite sum V therefore is O(1/|x-c|) in physical space, uniformly
in direction, and solves Helmholtz off Sigma.

To state the domain of continuation precisely, the field (5.2) on z>a
has zero inner trace at z=a, the same prescribed plane at infinity and
an outgoing scattered part. The fixed forward uniqueness identifies it
as the actual total field of the smaller confocal spheroid E_a. Both it
and exp(ikd.c)V are smooth Helmholtz fields in that connected actual
exterior. They agree in the open shell, so continuation makes them equal
there all the way to infinity. But the former is exp(ikd.x)+O(1/|x|),
with incident modulus one, whereas the latter is O(1/|x|). Contradiction.
No alignment of d with the reference axis, nonzero individual incident
coefficient, or spectral simplicity enters (8.1)–(8.2). ∎

### Proposition 8.2. The whole competitor boundary and material coincide

Under the equal-far-field hypothesis, D=E.

**Proof.** Lemma 7.3 gives an entire confocal zero trace at the radius of
every regular point in Lemma 7.1. There is already the full trace z=x0.
Lemma 8.1 therefore forces that radius to equal x0. The regular points
are dense on the entire wall, and the focal-distance coordinate z(x)
is continuous on all space. Thus partial D is contained in {z=x0},
the reference ellipsoid boundary. This also excludes any focal wall
point: on Sigma the same continuous coordinate is 1, whereas x0>1.

The inclusion of the nonempty compact embedded smooth full boundary
partial D into the connected ellipsoid surface has an invertible tangent
derivative at every point, since both tangent spaces have dimension two.
Its image is therefore open, and by compactness closed, in that surface.
Consequently partial D=partial E. An invertible affine map from the sphere
shows that the complement of partial E consists precisely of its bounded
inside E and its unbounded outside. The open set D has no relative boundary
in either component, so contains all or none of each. Boundedness excludes
the outside and nonemptiness forces E. Hence D=E, with every stated CB
hypothesis retained. ∎

## 9. Scope, dependency boundary and reproduction

The argument covers all real k>0, all prolate reference semiaxes, every
axis b and the independently fixed arbitrary real direction d, including
perpendicular and axial incidence, for the one coefficient-one plane and
its complete complex far field. It adds no relative-position, focal
inclusion, symmetry, smallness, convexity, star-shapedness, analyticity or
simple-spectrum assumption on the task-defined CB competitor.

The new carrying work is §§2–5 (the full joint n,m estimates, correctly
weighted convergent outgoing construction and actual field) and §§6–8
(same-line two-phase payment, two-dimensional actual wall complexification,
both ruling directions and reconstructed arbitrary-d confocal exclusion).
C140's abstract compact-segment curve law is imported with its exact
hypotheses and fixed source; its m=0 response bounds are not imported as
all-m facts. C048's full fixed forward foundation is used, and C139's local
analytic-set and wall arguments are used only in their explicitly stated
forms. DEPENDENCIES.md gives complete used statements and immutable bindings.

NIST DLMF §30.11, especially equation 30.11.3, supplies a public consistency
check for the radial prefactor and spherical-function series; §30.13 checks
the separated coordinate convention. Their fixed-index asymptotics supply
no estimate in this proof. Equations (3.3)–(3.9) derive the normalization,
recurrence and convergence needed here. No external research-paper theorem
is a black-box dependency; no uninspected source or unavailable C136 is used.

Reproduction is analytic: verify the degree gaps and exact bandwidth;
the harmonic growth and one-plane Taylor remainder; the two signed ladder
coefficients in (3.4); the g_M conjugation in (3.5); the common exterior
radius and nonzero endpoint normalization; outgoing-germ monodromy; the
extra m^2/P lift and scaled ODE; the joint tail (5.3); the retained h phase;
the exact compact-segment interface and every real-to-complex dimension;
then the full-order identity (8.1) and actual exterior continuation.
SOURCE_CHECK.json and its source script check local source identity, not
the mathematics. No numerical scattering, optimization, scan, interval
exhaustion, or formal proof is used.

The author currently identifies no unproved mathematical arrow in this
complete candidate. This is not independent acceptance. Its first open
validation arrow is the exact frozen full T_pro_all packet -> the
coordinator-owned independent native review of those bytes and all carrying
sources. General N/X/CB beyond this reference family remain unresolved.



# Archived separated-system proof c466ae4eac3653b03fb737d5d8f8d77c54ec2354

# C142 — arbitrary ellipsoid reference, complete author candidate

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Author research, not independent acceptance.
The unchanged target is T_ell in STATEMENT.md. The webpage MATH_NOTE is a
candidate independently checked below, not a premise. PROOF.md is the one
main manuscript; the review snapshot and blueprint.md are byte-identical
delivery copies. No numerical scattering or finite-mode surrogate is used.

## 1. Actual coordinates and the complete differential identity

Work in the given orthonormal principal frame, without rotating the incident
direction relative to the ellipsoid. For a1>a3 put

    f=(a1^2-a3^2)^(1/2), alpha=(a1^2-a2^2)/f^2,
    q=kf, z0=a1/f>1, Omega=C\[-1,1],
    Q={omega in C^3: omega.omega=1},
    D_alpha(z)=diag(z,sqrt(z^2-alpha),sqrt(z^2-1)),
    X(z,omega)=c+f D_alpha(z)omega.

All square roots have quotient by z tending to 1 at infinity. For alpha=0
the middle entry is exactly z. Initially 0<=alpha<1; alpha=1 and the sphere
will be treated in their precise historical scope. Complex dots are bilinear;
norms of complex vectors are Hermitian.

For 0<a<=1 the infinity-normalized root on C\[-sqrt(a),sqrt(a)] exists
by the Joukowski map. On Omega its difference from z has modulus less
than sqrt(a), since sqrt(z^2-a)-z=-a/(z+sqrt(z^2-a)). In particular

    ||D_alpha(z)-zI||<=1.                              (1.1)

For real z>1, X is a real analytic diffeomorphism onto R^3\Sigma, where

    Sigma={y3=0, y1^2/f^2+y2^2/[f^2(1-alpha)]<=1}, y=x-c.

Write tau=(0,-alpha,-1) for the coordinate shifts, distinct from the
physical positive semiaxes. Then sum y_i^2/[f^2(z^2+tau_i)] is strictly
decreasing in z>1. At infinity it is zero. At 1 its
limit is infinite if y3!=0, and greater than 1 exactly at the points of
the plane outside the displayed closed disk. There is therefore exactly
one solution of the level equation with right-hand side 1 at some z>1
for every y outside Sigma. The derivative there is negative. The implicit
function theorem and omega_i=y_i/[f sqrt(z^2+tau_i)] give the inverse and
its analyticity. Extending z by 1 on Sigma is continuous: any bounded
sequence has bounded z, and a subsequential limit greater than 1 would
give a level equation at a point in Sigma, which is impossible. The wall
of E is z=z0 and is a positive distance from Sigma.

### Lemma 1.1. Metric identity, including every first-order term

Set u=z^2, s_i=u+tau_i, D=s1 s2 s3, h=sum omega_i^2/s_i, and
L_ij=omega_i partial_j-omega_j partial_i. On real u>1 the exact identity is

    f^2 D h (Delta_x+k^2)
      =4D partial_uu+2D' partial_u+q^2 u^2-u A+B,       (1.2)
    A=-Delta_S2+q^2(1+alpha-alpha omega2^2-omega3^2),
    B=-L_12^2-alpha L_13^2+q^2 alpha omega1^2.           (1.3)

Proof. A tangent vector v at omega satisfies omega.v=0. Direct
differentiation of X gives g_uu=f^2 h/4, g_u,v=0, and
g(v,w)=f^2 sum s_i v_i w_i. On the tangent plane the determinant of
diag(s_i) is omega.cof(diag(s_i))omega=Dh, so the volume density is
f^3 sqrt(D)h/2 relative to du dOmega. Its radial divergence gives exactly
(4D partial_uu+2D' partial_u)/(f^2 Dh).

The inverse angular tensor multiplied by Dh is

    K=sum_{i<j} s_k (omega_i e_j-omega_j e_i)
                         tensor (omega_i e_j-omega_j e_i),
    {i,j,k}={1,2,3}.

To check it, on the tangent plane the cofactor of the restricted matrix S
is (tr(S|T))I_T-S|T. Its quadratic form is
(sum s_i-omega.S omega)|v|^2-v.Sv, which expands into
sum s_k(omega_i v_j-omega_j v_i)^2. This is precisely K. In the
Laplace divergence expression the factor h cancels against the volume
density and sqrt(D) is angularly constant. Since each rotation L_ij is
divergence-free for dOmega, the full angular operator is sum s_k L_ij^2.
In ambient derivatives, explicitly,

    L_ij^2=omega_i^2 partial_jj+omega_j^2 partial_ii
            -2omega_i omega_j partial_ij
            -omega_i partial_i-omega_j partial_j.

Thus no first-order drift has been suppressed. The angular sum equals
u Delta_S2-L_12^2-alpha L_13^2. Finally

    Dh=u^2+u(alpha omega2^2+omega3^2-1-alpha)
                      +alpha omega1^2.

Multiplying k^2 by f^2 Dh and collecting proves (1.2). As an independent
first-order check, the right-hand side with k=0 annihilates each physical
coordinate sqrt(s_i)omega_i: its coefficient is
-D/s_i^(3/2)+D'/sqrt(s_i)-(s_j+s_k)sqrt(s_i)=0.
The identity is first a real-coordinate identity. Holomorphic coefficient
continuation does not authorize division at a complex Jacobian zero. QED.

### Lemma 1.2. Full commutator and quadratic forms

On C-infinity(S^2), [A,B]=0 and 0<=B<=A as quadratic forms.

Proof. Write V=sum tau_i omega_i^2, s=sum tau_i and
T=sum tau_j tau_k omega_i^2. Then A=-Delta+q^2(V-s),
B=sum tau_k L_ij^2+q^2 T. The Casimir Delta commutes with each rotation
and hence its square. For each pair, L_ij T=-tau_k L_ij V, and consequently
L_ij^2 T=-tau_k L_ij^2 V. For every smooth F,

    [L_ij^2,F]=(L_ij^2 F)+2(L_ij F)L_ij.

It follows, retaining both displayed terms, that
[Delta,T]+sum tau_k[L_ij^2,V]=0. Substitution gives [A,B]=0.
The skew symmetry of each real rotation follows by its measure-preserving
flow. Integration by parts therefore gives

    <BY,Y>=||L_12 Y||^2+alpha||L_13 Y||^2
                       +q^2 alpha||omega1 Y||^2>=0,
    <(A-B)Y,Y>=(1-alpha)||L_13 Y||^2+||L_23 Y||^2
           +q^2 integral[1-(1-alpha)omega3^2]|Y|^2>=0. (1.4)

These assertions include alpha=0 directly. No limiting spectrum is used. QED.

## 2. The entire joint spectrum, with multiplicities

Put H=A-q^2 alpha=-Delta+V0, where
V0=q^2[omega1^2+(1-alpha)omega2^2] and 0<=V0<=q^2.
The closed H1 form defines a selfadjoint operator with compact resolvent:
in the complete spherical harmonic decomposition, the H1 unit ball has
L2 tail bounded by 1/[1+L(L+1)] above degree L, and finite heads are
compact. A bounded real potential preserves the form construction and
compact embedding. Elliptic regularity makes its eigenfunctions smooth.

For each eigenvalue of A, Lemma 1.2 maps its finite-dimensional smooth
eigenspace into itself by B. The restriction of B is real symmetric.
Diagonalize it there, simultaneously with antipodal parity, which commutes
with both A and B. This produces a complete real orthonormal joint basis
Y_j, with

    AY_j=lambda_jY_j, BY_j=beta_jY_j,
    0<=beta_j<=lambda_j.                               (2.1)

This argument does not require B to have compact resolvent. Order the
A spectrum with multiplicity, labeling positions n^2+1 through (n+1)^2
by (n,rho), 1<=rho<=2n+1. Min-max on the full sphere gives

    n(n+1)+q^2 alpha<=lambda_(n,rho)
                       <=n(n+1)+q^2(alpha+1).         (2.2)

Overlapping low clusters and every eigenspace multiplicity remain present.
No m-sector, simple spectrum or preferred direction of d has been assumed.

### Lemma 2.1. Compressed full-degree tails and parity

Let Pi_l denote the entire degree-l spherical harmonic projection, d_l=l(l+1),
nu_j=lambda_j-q^2 alpha, and N=max(2,ceil(q^2)+2). For every joint
eigenfunction indexed by (n,rho),

    ||Pi_(<=n-2r)Y_j|| <= (q^2/n)^r/r!,
       n>=N, 1<=r<=floor(n/2),                         (2.3)
    ||Pi_(>=p+2r)Y_j||
       <=(q^2/2)^r/[r!(p+1)...(p+r)]
       <=(q^2/2)^r/(r!)^2,
       p>=max(n,N), r>=0.                              (2.4)

For n>=N, Y_j has parity (-1)^n. These are full-degree block estimates,
not estimates on a fixed azimuthal order.

Proof. Multiplication by a quadratic polynomial on the sphere has only
degree differences 0,+2,-2. For completeness, a harmonic homogeneous
polynomial H_l times omega_i omega_j decomposes into harmonic homogeneous
degrees l+2,l,l-2 by successively subtracting multiples of |omega|^2;
parity excludes the other degrees. Thus V0 has this bandwidth and operator
norm at most q^2, even though it mixes the components within degree l.

For a low cutoff a, the compressed H is at most d_a+q^2. Project
(H-nu_j)Y_j=0 and invert the low compression whenever its gap is positive.
The cross block sees only the part of Y_j of degrees <=a+2, giving
E_a<=q^2 E_(a+2)/(nu_j-d_a-q^2), E_a=||Pi_(<=a)Y_j||.
For a=n-2r the denominator is at least
2r(2n-2r+1)-q^2>=nr. Iterating from E_n<=1 gives (2.3).
For a high cutoff a, its compressed H is at least d_a and similarly
F_a<=q^2 F_(a-2)/(d_a-nu_j). At a=p+2r, r>=1, the denominator is at
least 2r(2p+2r+1)-q^2>=2r(p+r). This proves (2.4), including its empty
product at r=0. The resolvents are bounded inverses of the corresponding
compressed closed forms, not a finite truncation of the eigen-equation.

For n>=N the diagonal operator d_l-nu_j on all l!=n has inverse norm
at most 1/n: below n the gap is >=2n and above n it is >=2n+2-q^2>=n.
Consequently ||Pi_(l!=n)Y_j||<=q^2/n<1. Its degree-n projection is nonzero.
The previously chosen parity eigenvector must therefore have parity (-1)^n.
This uses no simplicity of its A or joint eigenspace. QED.

### Lemma 2.2. Entire angular continuation and joint growth

Every Y_(n,rho) has a single-valued holomorphic extension to Q. With

    M=2(1+||omega||), C_S=6(N+2), a_S=N+2+2q,

one has

    |Y_(n,rho)(omega)|<=C_S(n+1)M^n exp(a_S M).         (2.5)

All fixed derivatives of each angular expansion converge normally on
compact subsets of Q.

Proof. For any real orthonormal spherical harmonic basis H_lm, the
polynomial addition identity continued in its two independent sphere
arguments gives

    sum_m |H_lm(omega)|^2
                  =(2l+1)P_l(||omega||^2)/(4pi).

One can continue first in one variable from the totally real sphere and
then in the other; Q is connected. The elementary generating function
gives P_l(t)=pi^(-1) integral_0^pi(t+sqrt(t^2-1)cos v)^l dv for t>=1.
Thus P_l(t)<=(2t)^l. Since ||omega||>=1, Cauchy-Schwarz within the entire
degree block gives

    |(Pi_lY_j)(omega)|<=||Pi_lY_j|| sqrt(l+1) M^l.      (2.6)

For n>=N the head through n is at most (n+1)M^n. Its remaining degrees
have the single parity n, and (2.4) bounds their sum by

    sqrt(n+1)M^n sum_(r>=1) sqrt(2r+1)
                       (q^2 M^2/2)^r/(r!)^2
       <=sqrt(n+1)M^n exp(2qM).

Here sqrt(2r+1)<=2^r and sum x^r/(r!)^2<=exp(2sqrt(x)); the latter
follows by comparing with the even terms of exp(2sqrt(x)), since
(2r)!/(r!)^2<=4^r. For n<N retain the head through N+1 and use (2.4)
on both tails starting at N,N+1. Their sum is bounded by
3(N+2)M^(N+1)exp(2qM), absorbed by the displayed constants. The same
bounds prove normal convergence on every angular compact. Derivatives
follow by Cauchy estimates on slightly enlarged Q charts. Their real L2
sum is the original Y_j. No angular square-root or longitude branch was
introduced. QED.

### Lemma 2.3. Factorial coefficients for the one actual incident plane

Put v0=D_alpha(z0)d, t0=q|v0|, B0=exp(t0+q^2), and

    a_j=integral_S2 exp(iq v0.omega)Y_j(omega)dOmega.

Then for every n and 1<=rho<=2n+1,

    |a_(n,rho)|<=C_I B0^n/n!,                         (2.7)
    C_I=sqrt(4pi)e^t0[1+e^t0 max(1,t0)]+sqrt(4pi)N!.

Proof. The complete degree-l projection b_l of the same plane has norm
at most sqrt(4pi)e^t0 t0^l/l!. Subtract its Taylor polynomial of degree
l-1, whose degree-l projection is zero, and bound the remainder on the
real sphere to prove this estimate. There is no multiplicity factor:
this is the norm of the entire degree-l projection, not a scalar bound
summed over individual m. For n>=N, (2.3) and parity bound the low-degree
part of a_j, after the common prefactor, by

    sum_(r=0)^floor(n/2) (q^2/n)^r t0^(n-2r)/[r!(n-2r)!]
      =[s^n]exp(t0 s+q^2 s^2/n)
      <=n^(-n)exp((t0+q^2)n)<=B0^n/n!.

For l>n use ||Pi_lY_j||<=1 and
sum_(l>n)t0^l/l!<=e^t0 t0^(n+1)/(n+1)!
<=e^t0 max(1,t0)B0^n/n!. For n<N the L2 norm of the plane gives
|a_j|<=sqrt(4pi), covered by the last term of C_I. All sums converge
absolutely. No incident coefficient is presumed nonzero or divided by. QED.

## 3. Actual radial modes and the fixed physical inverse

Write P(z)=(z^2-alpha)(z^2-1), S(z)=sqrt(z^2-alpha)sqrt(z^2-1).
Thus S^2=P, S is nonzero and single-valued on Omega, and S>0 on z>1.
Changing u=z^2 in (1.2) gives exactly

    P r''+(P'/2)r'+(q^2z^4-lambda_j z^2+beta_j)r=0.   (3.1)

Indeed 4D partial_uu becomes (D/z^2)partial_zz-(D/z^3)partial_z,
and 2D'partial_u contributes (D'/z)partial_z; since D=z^2P,
the combined first derivative is P'/2. All finite singularities lie in
[-1,1]. In particular alpha=0 gives P=z^2(z^2-1), with no singularity
on Omega or the real interval z>1.

### Fixed forward foundation used in this section

The complete used statement from C048_P.md, Appendix F, is: for a fixed
bounded smooth sound-soft obstacle with connected exterior, real k>0 and
an enclosing sphere, the exact outgoing DtN T_k:H^(1/2)->H^(-1/2) is
bounded; on H1 functions with zero whole inner trace, the form

    a_k(u,v)=integral(grad u.grad conjugate(v)-k^2u conjugate(v))
                         -<T_k gamma_R u,gamma_R v>

is an isomorphism onto the dual. It yields the unique outgoing Dirichlet
solution, smooth one-sided traces for smooth data, O(1/r) decay and the
full complex far-field Rellich implication. There is no interior-frequency
exclusion and no assertion of a uniform inverse over changing obstacles.
The complete source proof was read: its Wronskian, coercive reference form,
compact perturbation, positive outgoing flux and continuation establish
this statement independently of all the new continuation estimates.
Source identifier C048, Appendix F, fixed commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; exact path and hash in
DEPENDENCIES.md. paper_id/arXiv_id: not applicable (local proof artifact).

### Lemma 3.1. Real outgoing existence, flux and physical single-mode identity

For every j there is a unique outgoing solution normalized by

    R_j^+(z)=e^(iqz)z^(-1)(1+O_j(z^(-1))),
    (R_j^+)'=e^(iqz)(iq/z+O_j(z^(-2)))                (3.2)

on the real positive half-line. Its conserved flux is

    S(z) Im(conjugate(R_j^+)(R_j^+)')=q.              (3.3)

Hence R_j^+(z0)!=0 and r_j=R_j^+/R_j^+(z0) is well defined. The real
field u_j(X(z,omega))=r_j(z)Y_j(omega), z>=z0, is exactly the outgoing
Dirichlet solution for whole-wall datum Y_j on Gamma=partial E.

Proof. On z>1 set v=P^(1/4)R. Direct differentiation, including the
first derivative removal, gives

    v''+(q^2+V_j)v=0,
    V_j=(q^2z^4-lambda_jz^2+beta_j)/P-q^2
                     -P''/(4P)+3(P')^2/(16P^2).      (3.4)

For each fixed j, this real smooth potential is O_j(z^(-2)). The Volterra
equation

    v(z)=e^(iqz)-q^(-1) integral_z^infinity
                       sin(q(t-z))V_j(t)v(t)dt       (3.5)

has a convergent successive-substitution series. Its term of order h is
bounded by [q^(-1) integral_z^infinity |V_j|]^h/h! on every sufficiently
far real half-line. Thus v=e^(iqz)+O_j(1/z); differentiating the integral
gives v'=iqe^(iqz)+O_j(1/z). The integral equation differentiated twice
gives (3.4); its derivative sign is consistent with (D^2+q^2) of the
integral kernel being V_jv. Real ODE continuation reaches every z>1.
As P^(1/4)=z(1+O(z^(-2))), this gives (3.2). Uniqueness with the two
outgoing asymptotics follows from the same Volterra equation, or the
constant Wronskian and its zero asymptotic. Equation (3.1), in the form
(S R')'+(q^2z^4-lambda_jz^2+beta_j)R/S=0, makes the flux constant.
Its limit from (3.2) is q, proving (3.3) and nonvanishing.

The coordinate identity and smooth Y_j show that u_j solves Helmholtz
and has datum Y_j. If rphys=|x-c| and theta=(x-c)/rphys, direct expansion
of the inverse coordinate equation, uniformly for theta in S2, gives
z=rphys/f+O(rphys^(-1)), omega=theta+O(rphys^(-2)),
partial_rphys z=1/f+O(rphys^(-2)), partial_rphys omega=O(rphys^(-3)).
Using (3.2) and the fixed smooth Y_j gives the Sommerfeld condition and
O(1/rphys) decay. Fixed exterior Dirichlet uniqueness identifies the
solution. This is only fixed-j existence; no joint estimate was inferred
from the O_j constants. QED.

### Lemma 3.2. Independent source bounds and normalized radial initial trace

Use the full fixed smooth-obstacle foundation stated above Lemma 3.1.

Choose delta=1/2, z1=z0+delta and Rphys=f(z1+1). On the fixed shell
X_R=B_Rphys(c)\closure(E), let C_a>=1 bound the form on H1 x H1 and
beta>0 be its inf-sup constant on the zero-inner-trace subspace. These
constants exist independently of any analytic continuation by that theorem.
Set sigma_j=sqrt(1+lambda_j), and

    C_E^2=f^3 z1^2 S(z1) delta/[3(z0^2-1)]
                          +f S(z1)/delta
                          +f z1^2 delta/[3S(z0)],
    C_*=C_a(1+C_a/beta) C_E^2/f.

Then

    S(z0)|r_j'(z0)|<=C_* sigma_j^2,                   (3.6)
    ||t_j||H^(-1/2)(Gamma)+||Y_j||H^(1/2)(Gamma)
                         <=C_src sigma_j,             (3.7)
    t_j=partial_nu u_j,

where nu points from E into its exterior, and C_src depends only on the
fixed physical shell and k. In the trace norm, Y_j denotes its pullback to
Gamma by X(z0,omega).

Proof. The metric calculation also gives the exact real volume and energy

    dx=f^3 z^2 S(z)h dz dOmega,
    integral|grad G|^2 dx
      =f integral [S|G_z|^2
              +S^(-1)sum_(i<j)(z^2+tau_k)|L_ij G|^2] dz dOmega. (3.8)

Let chi(z)=1-(z-z0)/delta on [z0,z1], zero above z1, and G_j=chi Y_j.
Since h<=1/(z0^2-1) in this collar, z^2+tau_k<=z1^2,
sum||L_ijY_j||^2=||grad_S2Y_j||^2<=lambda_j, and ||Y_j||2=1,
(3.8) proves ||G_j||H1<=C_E sigma_j. The piecewise linear lift is H1
and vanishes near the outer sphere. Writing u_j=G_j+w_j in the fixed
variational problem gives ||u_j||H1<=(1+C_a/beta)C_E sigma_j.

The exact area and normal scale satisfy dS/h_z=f S(z0)dOmega. Green
pairing against G_j, with the inner normal of X_R equal to -nu, gives

    a_k(u_j,G_j)=-f S(z0)r_j'(z0).

The form bound proves (3.6). For arbitrary psi in H^(1/2)(Gamma), choose
a fixed bounded trace extension E_Gamma psi in H1(X_R) with inner trace
psi and outer trace zero. Fixed smooth charts, half-space trace extension
and a partition of unity give its norm bound C_ext||psi||H^(1/2).
The weak normal identity
<t_j,psi>=-a_k(u_j,E_Gamma psi) gives
||t_j||H^(-1/2)<=C_a C_ext(1+C_a/beta)C_E sigma_j.
The trace of G_j bounds ||Y_j||H^(1/2) by C_trace C_E sigma_j.
Their sum supplies the explicit permissible C_src. Thus both physical
layer sources, not just a Dirichlet datum, have independently paid norms.
QED.

## 4. Both actual Green layers on one common complex infinity disk

The following derivation independently checks MATH_NOTE (14)-(15) and the
new COORDINATOR_GREEN_KERNEL_001.md, including its signs and explicit disk.
Neither note is an accepted premise.

### Lemma 4.1. Exact two-layer identity

With Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|), nu directed out of E, and the
actual traces of Lemma 3.2,

    u_j(x)=integral_Gamma Y_j(y) partial_nu_y Phi_k(x-y)dS_y
                                      -<t_j,Phi_k(x-.)>_Γ. (4.1)

The pairing here is the complex-bilinear distribution/test pairing. The
norm estimates in section 3 use conventional sesquilinear duality; passing
to the bilinear test convention here leaves their norm bounds unchanged
and makes holomorphy in the kernel parameter explicit.

Proof. Apply Green's second identity in B_R\closure(E), punctured at x,
using (Delta+k^2)Phi=-delta_x. Equivalently,
-u_j(x)=integral_boundary(u_j partial_n Phi-Phi partial_n u_j).
The domain normal on Gamma is -nu, giving the signs in (4.1). On the outer
sphere the leading outgoing terms cancel: both fields are O(R^(-1)) and
their radial derivative minus ik times the field is O(R^(-2)), so the
integral is O(R^(-1)) and tends to zero. This proves the formula first
with the smooth traces already available for each j and then also as the
weak Sobolev pairing. Both layers remain present. QED.

### Lemma 4.2. Explicit analytic distance branch and uniform kernel bounds

Let w0=1/[16(1+z0)], v=(y-c)/f, and, for real omega in S2, set

    s(w,omega)=(omega1,sqrt(1-alpha w^2)omega2,
                               sqrt(1-w^2)omega3),
    H(w,omega,y)^2=s.s-2w s.v+w^2 v.v,
    H(0,omega,y)=1, Psi=f(H-1)/w.

The roots in s are their power-series branches at zero. Uniformly for
omega in the real sphere, y in Gamma and |w|<=w0, these functions are
holomorphic in w, including at zero, and

    |H|>=1/sqrt(2), |H+1|>=1,
    Psi(0)=-omega.(y-c), |Psi|<=6a1.                  (4.2)

The exact normalized kernels, with z=1/w, are

    K_S:=z e^(-iqz)Phi_k(X(z,omega)-y)
                   =exp(ikPsi)/(4pi f H),             (4.3)
    K_D:=z e^(-iqz)partial_nu_y Phi_k(X(z,omega)-y)
       =exp(ikPsi)/(4pi f H) [ik-w/(fH)]
                             [-(s-wv).nu_y/H].        (4.4)

They extend holomorphically, as H^(1/2)(Gamma)-valued functions, to a
neighborhood of the closed disk |w|<=w0. Their norms there are bounded
uniformly in the real omega. In particular a fixed finite constant

    C_ker=sup_(|w|<=w0,omega in S2)
                   (||K_S||H^(1/2)+||K_D||H^(-1/2))  (4.5)

is paid by the displayed elementary kernels and fixed smooth Gamma chart
norms; it is not a continued-field norm.

Proof. On |w|<=w0, ||s||<=2 and s.s=1-w^2(alpha omega2^2+omega3^2).
Since |v|<=z0,

    |H^2-1|<=|w|^2(1+z0^2)+4|w|z0
                              <1/256+1/4<1/2.

The square-root series centered at 1 therefore defines H with Re H>0,
and supplies the two lower bounds. In fact the same inequality with
|w|<=5w0/4 has upper bound 25/4096+5/16<1/2. Thus there is a strict,
common margin past the closed disk. The numerator H-1 vanishes at zero;
division by w is removable. Rationalizing it gives

    |Psi|<=f[|w|+4z0+|w|z0^2]<=6fz0=6a1,

also on a slightly larger disk. Differentiation at zero gives its stated
value. For positive real w small, rho=fH/w is precisely the positive
Euclidean distance |X(1/w,omega)-y|. This fixes the outgoing complex
bilinear distance branch, with rho=fz+Psi. It is not a Hermitian norm at
complex z. Formula (4.3) follows exactly.

Differentiating the squared distance in the source variable gives
partial_nu_y rho=-(s-wv).nu_y/H. Since
partial_rho Phi=(ik-1/rho)Phi, (4.4) follows with its negative sign.
For the source bounds note also the nonsingular identities

    partial_y_l H=-w(s_l-wv_l)/(fH),
    partial_y_l Psi=-(s_l-wv_l)/H.

All further fixed source derivatives are rational expressions with powers
of H in their denominators and bounded s,v,w in their numerators, with
only fixed powers of f^(-1). Differentiating nu adds only the fixed smooth
normal derivatives of Gamma. For example |K_S|<=sqrt(2)e^(6ka1)/(4pi f).
These formulas give uniform bounds on K_S,K_D and every fixed source-chart
derivative, using only f,z0,k and the finitely many chart and normal bounds.
In particular uniform C1 bounds give uniform H1 and hence H^(1/2) bounds
on the fixed compact surface. Cauchy's formula in w on the larger disk,
valid also for these chart derivatives, proves Banach-valued holomorphy.
The continuous inclusion into H^(-1/2) gives the second norm in (4.5).
This proves all its finiteness and uniformity claims from explicit kernels.
QED.

### Lemma 4.3. Common-radius actual radial amplitude and outgoing monodromy

Set R_*=1/w0=16(1+z0). For every j the actual normalized radial solution
has a single-valued holomorphic continuation on Omega, and

    g_j(w):=z e^(-iqz)r_j(z)

is holomorphic on a common neighborhood of |w|<=w0, including w=0, with

    |g_j(w)|<=C_G sigma_j, |w|<=w0,
    C_G=sqrt(4pi) C_ker C_src.                         (4.6)

Proof. Choose a real point omega_j maximizing |Y_j|. Its L2 normalization
implies |Y_j(omega_j)|>=1/sqrt(4pi). On the positive real tail, (4.1),
after multiplication by z e^(-iqz), says exactly

    g_j(w)=[integral_Gamma Y_j K_D(w,omega_j,.)dS
                          -<t_j,K_S(w,omega_j,.)>]/Y_j(omega_j). (4.7)

Both physical source norms were bounded in (3.7) before any continuation.
The right side of (4.7) is holomorphic on the common disk by Lemma 4.2,
and its norm is bounded by (4.6). It agrees with the actual radial solution
on a real open interval, so is its holomorphic germ near infinity. The
choice omega_j is a test evaluation of a mathematical Dirichlet mode,
not an additional physical illumination or a change to the prescribed
incident plane. No small angular value is divided by.

Equation (3.1) has holomorphic nonsingular coefficients on Omega. Its
solution and derivative continue along every compact path by successive
linear ODE disks, with uniqueness giving homotopy invariance. A large
circle enclosing [-1,1] fixes the outgoing germ and derivative because
(4.7) is already single-valued on that entire outer annulus. The Joukowski
map identifies Omega with the exterior of the unit disk, so this circle
generates its fundamental group. Every loop fixes this particular germ.
The monodromy principle therefore gives the asserted single-valued r_j.
This does not assert trivial monodromy of arbitrary solutions, or any
removability at individual radial endpoints. QED.

### Lemma 4.4. Joint compact propagation and fixed derivative bounds

On any radial compact K contained in Omega there are finite D_K,H_K>=1
such that, for all 1<=rho<=2n+1,

    |r_(n,rho)(z)|<=D_K(n+1)H_K^n, z in K.             (4.8)

Every fixed radial derivative has the analogous bound on K, with its
explicit Cauchy factor on a chosen larger compact.

Proof. Use the scaled state (r_j,S r_j'/sigma_j), whose derivative matrix
is exactly

    [0, sigma_j/S;
       (lambda_j z^2-beta_j-q^2z^4)/(sigma_j S), 0].

On paths of length <=ell in |z|<=rho0, |S|>=delta0>0, its induced l1 norm
is <=b_path sigma_j, where
b_path=(1+rho0^2+q^2rho0^4)/delta0. This uses 0<=beta_j<=lambda_j,
and sigma_j>=1. Its initial norm is <=1+C_*sigma_j by (3.6). Gronwall
along the path gives (1+C_*sigma_j)exp(b_path ell sigma_j).
From (2.2), sigma_j<=n+gamma, gamma=2+sqrt(2)q, valid for 0<=alpha<=1.
Take D_K=(1+C_*gamma)exp(b_path ell gamma), H_K=exp(b_path ell).
A finite collection of paths and endpoint disks covers K; maximize the
resulting constants. All paths stay in Omega and so have positive delta0.
Cauchy estimates on the slightly enlarged endpoint disks prove the fixed
derivative bounds. No formal radial asymptotic controls this joint limit.
QED.

## 5. Complete actual field, every fixed derivative tail and both phases

Define on Omega x Q, before making any line restriction,

    S_out(z,omega)=sum_(n>=0) sum_(rho=1)^(2n+1)
                                a_(n,rho) r_(n,rho)(z)Y_(n,rho)(omega),
    Phi(z,omega)=q d.D_alpha(z)omega,
    W(z,omega)=exp(iPhi(z,omega))-S_out(z,omega),
    F^sharp(z,omega)=overline(F(bar z,bar omega)),
    A_out=e^(-iqz)S_out.                               (5.1)

### Lemma 5.1. Full normal convergence and physical identification

W and W^sharp are holomorphic and single-valued on Omega x Q. Their
series have all fixed mixed derivatives normally convergent. On a radial
compact with constants D_K,H_K from (4.8), and angular compact with
M>=sup 2(1+||omega||), put X_K=B0 H_K M. The entire tail starting at n=J
obeys

    Tail_J<=2 C_I D_K C_S exp(a_S M+8X_K)(8X_K)^J/J!.  (5.2)

For a fixed mixed multi-index m=(m_z,m_1,m_2) in product charts, the same
tail on smaller polydisks is bounded by the right side on the enlarged
compact multiplied by m! epsilon^(-m). A finite chart cover proves the
corresponding bound on any specified compact, including all real axes.

The function

    U_tilde_E(x)=exp(ikd.c)W(z(x),omega(x))             (5.3)

is real analytic and Helmholtz on R3\Sigma and equals the actual total
field of E for the original coefficient-one exp(ikd.x) in its exterior.

Proof. The complete degree-n sum has modulus at most
2 C_I D_K C_S e^(a_S M)(n+1)^3 X_K^n/n!, including every one of its
2n+1 indices. Since (n+1)^3<=8^n,
sum_(n>=J)(8X_K)^n/n!<=e^(8X_K)(8X_K)^J/J!, proving (5.2).
Cauchy's formula in enlarged product charts gives the derivative claim.
Each separated term satisfies the real Helmholtz equation (1.2); the
normally convergent second derivatives pass it to the full sum.
At z=z0 the L2 expansion of the actual boundary plane gives
sum a_jY_j=exp(iq v0.omega). Normal convergence upgrades equality to every
point of S2. Thus W has zero trace on the whole reference wall.

By (4.6), sigma_j<=gamma(n+1), the amplitude z e^(-iqz)S_out also
converges normally including w=0, on |w|<=w0 and every angular compact,
with the bound obtained from (5.2) by D_K=C_G gamma and H_K=1.
Cauchy estimates in w and angular charts imply, uniformly for real omega,
S_out=O(1/z), (partial_z-iq)S_out=O(1/z^2), and angular derivatives
of the amplitude are bounded. The coordinate asymptotics in Lemma 3.1
give the physical Sommerfeld condition. The real analytic inverse X
establishes regularity on all R3\Sigma. Fixed exterior uniqueness
identifies (5.3) with the actual field. The prefactor restores exactly
the original plane, its phase, direction, frequency and unit coefficient.
The reflected series has the same normal convergence by conjugation.
QED.

### Lemma 5.2. Linear angular growth and the two retained phase corrections

For |z|>=R_* and every omega in Q,

    max(|A_out|,|A_out^sharp|)
              <=C_A exp(B_A(1+||omega||))/|z|,         (5.4)
    C_A=max(1,2 C_I C_G gamma C_S),
    B_A=2(a_S+8B0).

At every common zero W=W^sharp=0, put mu=d.omega and

    g=Phi-qz=qz(mu-1)
       +q d2[sqrt(z^2-alpha)-z]omega2
       +q d3[sqrt(z^2-1)-z]omega3.                    (5.5)

Then exactly

    exp(ig)=A_out, exp(-ig)=A_out^sharp.               (5.6)

Consequently |z| is bounded over each bounded angular subset of the
common zero set, and a fixed L0>0 satisfies

    |Im(qz(mu-1))|<=L0(1+||omega||).                  (5.7)

Proof. Sum the three bounds (2.5),(2.7),(4.6) including the complete
multiplicities, as in (5.2). This gives (5.4). Conjugation preserves
Omega,Q and both norms, so the bound for A_out^sharp is identical.
Because D_alpha^sharp=D_alpha and q,d are real, Phi^sharp=Phi; (5.6)
follows from the two zero equations and the full-field definition (5.1).
Taking the larger of their moduli yields

    |z| exp(|Im g|)<=C_A exp(B_A(1+||omega||))         (5.8)

when |z|>=R_*. Dropping the exponential proves local radial boundedness;
smaller z are already bounded. The sum of the two corrections in (5.5)
is bounded in modulus by q||omega||, using the operator norm in (1.1)
and Cauchy-Schwarz, not by declaring either correction zero. Taking
logarithms in (5.8), and increasing a fixed constant, gives (5.7).
For |z|<R_* bound |qz(mu-1)| directly by qR_*(1+||omega||).
For example L0=qR_*+log C_A+B_A+q is a valid fixed choice.
At alpha=0 the middle correction is exactly zero by its definition;
the last correction is still retained. For 0<alpha<1 both are retained.
QED.

## 6. The compact-cut curve theorem and the two same-line restrictions

### Lemma 6.1. Exact compact-segment curve law

Let C be a closed connected pure one-dimensional analytic subset of
C_mu x (C_z\[-1,1]). Assume that |z| is bounded on C over every bounded
mu disk, and that q>0, r0>=4 and L>=qr0 satisfy

    |Im(q(mu-1)z)|<=L(1+|mu|) on C.                   (6.1)

If C contains a point with real z>1, then z is constant on C. No proper
projection, finite global sheet number, radial graph, endpoint removability
or field trace on the segment is assumed.

This is exactly C140_PROOF.md Lemma 5.2, with its Lemma 5.1. The complete
carrying proof was read, not just its verdict. Source identifier C140,
Lemmas 5.1-5.2, commit c7189317c2cfe897a3077d80c41489dd2d02114f;
full path and hash in DEPENDENCIES.md; paper_id/arXiv_id not applicable.
We reconstruct its proof to expose every cut-end hypothesis here.

Proof. Over a bounded closed base disk, the closure K of the relevant
curve portion in C2 is compact, by local radial boundedness. Every added
point has z in [-1,1], since C is closed in C x Omega. If F is holomorphic
near the actual curve and continuous on K, bounds |F|<=b on the base
circle and all added segment ends imply the same bound inside. Indeed an
alleged larger value would force an interior maximum of
log|F|+epsilon(|mu|^2+|z|^2), for sufficiently small positive epsilon.
On any nonconstant local analytic branch its Laplacian is
4epsilon(|mu'|^2+|z'|^2), not identically zero. The subharmonic maximum
principle forbids that maximum. This covers vertical and ramified branches.

The local branch fact used here is C139_PROOF.md section 2.2 in its exact
scope: a proper common holomorphic zero set in a complex surface has a
closed pure one-dimensional part, with finitely many parametrized analytic
branches at each point; its connected components are closed analytic.
The construction chooses a transverse variable, fixes the root count by
a contour, obtains its monic root polynomial from contour power sums,
removes repeated factors over meromorphic germs, and makes the finite
local monodromy single-valued by a power substitution. Bounded roots then
remove at the origin. Restricting other equations retains whole branches
or only isolated points. This is local finiteness, not a global covering
assumption. Its exact source identifier is C139, section 2.2, commit
6a5d2a2dc566e78aaf92dfedae0cbd329ba58848; path and hash are in
DEPENDENCIES.md, paper_id/arXiv_id not applicable.

For R>1 put L_R=L(R+2) and consider over |mu-1|<=R

    F_R=tanh(pi q(mu-1)z/(8L_R))/(mu-1),
    F_R(1,z)=pi qz/(8L_R).

The argument has imaginary part at most pi/8 on the curve, so there is
no tanh pole and |tanh|<=1 there. This follows from
|tanh(x+iy)|^2=(sinh^2 x+sin^2 y)/(sinh^2 x+cos^2 y).
On the base circle |F_R|<=1/R. At every added segment end |z|<=1 and
the argument has modulus <=pi qR/(8L_R)<=pi/32<1/2. Using
|tanh w|<=2|w| for |w|<=1/2, obtained from the sinh and cosh series,
gives the retained nonzero-end cost

    |F_R|<=pi q/(4L_R)<=1/R.                           (6.2)

The quotient at mu=1 is removable. Poles avoid both the actual curve and
the added ends, so F_R is continuous on K. Compact comparison applies.
Letting R tend to infinity at any fixed curve point gives
|z|<=8L/(pi q) globally on C.

Now set u(mu)=log max(1,sup{|z|:(mu,z) in C}), with empty fibers
contributing 1. This is finite, nonnegative and bounded above. Whenever
its supremum is positive it is attained outside the segment; the same
compactness for a converging sequence of base points proves upper
semicontinuity, including at empty fibers. If a harmonic h majorizes u
on a disk circle, then h>=0 inside. With H holomorphic and Re H=h,
compare F=z exp(-H(mu)) on the compact curve over the disk. Its modulus
is at most 1 on the base circle and on every added end, because |z|<=1
and h>=0 there. Compact comparison gives u<=h throughout, including the
floor 1. For harmonic h continuous only up to the circle, inward dilation
plus its uniform boundary error supplies the same comparison in the limit.
Thus u is subharmonic on the whole plane. A bounded-above subharmonic
function there is constant: any positive Laplacian mass forces logarithmic
growth of circle means, and zero mass leaves a bounded-above harmonic
function. The constant is positive because a given fiber has real z>1.

An attained fiber maximum is therefore a global maximum of |z| on C at
an actual point of Omega. The maximum modulus principle makes z equal to
that value on every local branch through it. By finite local branches,
the locus of this value is open in C as well as closed. Connectedness
extends it to all C. This proves the lemma with every finite and infinite
radial end paid, and without assigning any field value on the cut. QED.

### Lemma 6.2. Same-line common germs through a real radius are constant-radius

Fix real omega0!=+d,-d. Let u,v be a real orthonormal tangent basis to S2
there, ell_+=u+iv, ell_-=u-iv. The two complex lines through omega0 are
contained in Q and have affine parameterizations

    omega_±(mu)=omega0+ell_±(mu-d.omega0)/(d.ell_±).     (6.3)

Every nonconstant holomorphic common-zero curve germ of
W(z,omega_±(mu)), W^sharp(z,omega_±(mu)) through real z>1 has constant z.

Proof. The identities omega0.ell=ell.ell=0 put each complete line in Q.
Because d is real, d.ell_±=0 would give both d.u=d.v=0, hence
d=±omega0, excluded. Thus (6.3) is legitimate. Its norm is bounded by
A_line+B_line|mu|. Equations (5.7)-(5.8) pay both local radial boundedness
and (6.1), with one finite line-specific L, enlarged to at least 4q.
Uniformity as omega0 tends to ±d is not claimed or needed.

The same-line common zero set is proper: at mu=d.omega0 and real
z tending to infinity, |exp(iPhi)|=1 while S_out=O(1/z). It has no
two-dimensional component. The pure curve part and a closed connected
analytic component carrying the given germ exist by the local branch
construction in Lemma 6.1. Apply its compact-cut theorem to that component.
Both functions were defined on the entire product in (5.1) before being
restricted to this same line. Reflecting a restricted function would in
general switch to the conjugate line, and is not what is done here. QED.

## 7. Only the infinity-accessible fluid and its actual wall

Write G_D=R3\closure(D) and

    O_infinity=the unbounded component of G_D\Sigma,
    M=partial D.

It is the unique unbounded component, since the complement of a sufficiently
large ball is contained in G_D\Sigma and is connected. Define A_acc to be
the points x in M\Sigma for which a sufficiently small one-sided wall
chart has its whole connected exterior half-neighborhood in O_infinity.
No assertion that removing Sigma leaves G_D connected is made.

### Lemma 7.1. Nonempty relatively clopen accessible wall

A_acc is nonempty, relatively open and relatively closed in M\Sigma.
It is also open in M. If A_acc is proved contained in partial E, then
A_acc=M.

Proof. For openness, a smaller chart around any neighboring wall point
has its connected exterior half contained in the same original exterior
half-neighborhood. For relative closedness, let x_l in A_acc tend to
x in M\Sigma. Choose one wall chart at x avoiding Sigma. Its exterior
half-neighborhood is connected and lies in G_D\Sigma. For sufficiently
large l it intersects the exterior collar of x_l, hence O_infinity.
It is therefore wholly in that component, showing x in A_acc.
Since M\Sigma is open in M, A_acc is open in M as well.

For nonemptiness, Sigma lies in the plane (x-c).e3=0. The nonempty open
material D has a point off this plane. Choose v=e3 or -e3 so that some
point has positive v.(x-c). The maximum h of that linear function on
the compact closure(D) is positive and attained at a wall point x_*.
For every t>0, x_*+tv has height greater than h, hence lies outside
closure(D), and its height stays positive so it avoids Sigma. This ray
connects to infinity. Its initial portion belongs to the local exterior
half-neighborhood at x_*; that connected neighborhood consequently lies
in O_infinity. Thus x_* is accessible.

The final assertion is deliberately conditional on actual containment:
partial E is compact and has positive distance from Sigma. If
A_acc subset partial E, its closure in M cannot meet Sigma. Relative
closedness then makes A_acc closed in all M. It is a nonempty open and
closed subset of the stipulated connected full boundary M, so A_acc=M.
The containment will be proved below, before this last inference is used.
QED.

### Lemma 7.2. Actual comparison and dense accessible regular points

Equality of the stipulated complete complex far fields gives

    U_D=U_tilde_E on O_infinity.                       (7.1)

At each x in A_acc the actual exterior traces give

    U_tilde_E(x)=0, grad U_tilde_E(x)=q_D(x)nu_D(x),
    q_D=partial_nu_D U_D.                             (7.2)

Points in A_acc with q_D!=0 and omega(x)!=±d are relatively open dense
in A_acc. These assertions make no comparison in any hidden component
of G_D\Sigma.

Proof. Outside a large ball, the outgoing difference of scattered fields
has zero full far field, hence is zero by the precise Rellich implication
of Appendix F. Both total fields solve Helmholtz on O_infinity, and
unique continuation from that far open region proves (7.1). A wall chart
in the definition of A_acc avoids Sigma; U_tilde_E is analytic through
it and equals the actual smooth exterior field on its exterior side.
Taking traces and first derivatives gives (7.2), with zero tangential
derivatives from the Dirichlet condition.

The actual q_D cannot vanish on any nonempty open wall patch. If it did,
extend U_D by zero through that patch. Both interface terms in the
distributional Helmholtz equation vanish because both Cauchy traces
vanish. Interior elliptic regularity and the harmonic lift e^(kt)U_D(x)
make the extension real analytic. Vanishing on the material side forces
vanishing in a ball, then in connected G_D, contradicting the original
plane plus O(1/r). Thus {q_D!=0} is open dense on M, also in its open
subset A_acc. This is the exact local physical argument reconstructed
in C139_PROOF.md sections 3-4; it uses the actual field, including at
potential focal wall points, not an assumed value of its continuation.

Off Sigma, the inverse coordinate diffeomorphism makes omega=±d two
embedded one-dimensional coordinate curves. Their union is closed
locally off Sigma and cannot contain a two-dimensional wall patch.
Its complement is therefore relatively open dense in A_acc. Intersect
the two open dense conditions. QED.

### Lemma 7.3. The whole local complex wall, and both ruling directions

At every regular point from Lemma 7.2, a sufficiently small actual wall
patch has constant z=b>1 and W(b,omega)=0 on the entire real S2.

Proof. In real product coordinates, the differential of W at the point
is a nonzero complex scalar times a nonzero real conormal by (7.2) and
the invertible real Jacobian of X. A constant phase rotation makes
F=Re(e^(-i theta)W) have nonzero real gradient. Its real analytic zero
surface contains the smooth actual wall. Both are two-dimensional;
their implicit graphs over the common tangent plane agree locally.
The wall is consequently real analytic in this neighborhood, without a
global analyticity assumption on D.

Complexify this real graph in both of its parameters. It gives a smooth
complex two-dimensional hypersurface H in Omega x Q. On its real part
W=W^sharp=0. Fixing one real parameter and then the other, the holomorphic
identity theorem proves both vanish on H. Since dW!=0, the complex
implicit function theorem makes H exactly the local hypersurface {W=0}.
The complex coordinate Jacobian is invertible on this sufficiently small
neighborhood of the real point; no assertion about it everywhere in Q
is used.

The vectors ell_+,ell_- in (6.3) span the complex angular tangent plane.
Suppose W_z=0. Then at least one of these vectors has nonzero angular
derivative of W, because dW!=0. On Omega x that line, W=0 is locally a
curve mu=psi(z) with z nonconstant. It lies in H and hence also satisfies
W^sharp=0. Lemma 6.2 makes its z constant, a contradiction. Thus W_z!=0.
Now each of the two line restrictions yields a regular curve z=psi_±(mu).
Each is a common-zero curve, and each has constant z by Lemma 6.2.
Differentiating gives d_omega W(ell_+)=d_omega W(ell_-)=0, hence
d_omega W=0. These arguments apply at every point of a small connected
regular accessible wall patch. On its real tangents dW=W_z dz=0, so
dz=0 there and z is a constant b>1 throughout the patch.

The angular projection of this patch is an open real sphere patch,
because X is a diffeomorphism and z is constant. The real analytic
function W(b,.) vanishes on that open set and hence on connected S2.
Equivalently its holomorphic extension vanishes on connected Q by
real-form uniqueness. Only at this point has a whole confocal zero wall
been obtained. No projection of the unknown nonconfocal wall condition
onto individual modes was made. QED.

## 8. Current-coordinate full confocal exclusion, then whole material

### Lemma 8.1. No second whole confocal zero wall for the actual plane

For the full W of (5.1), two identities W(a,.)=W(b,.)=0 on S2 with
1<a<b are impossible.

Proof. On the closed shell set rho_j(z)=integral_S2 W(z,omega)Y_j dOmega.
Smoothness, (1.2), selfadjointness of A,B and (2.1) give exactly

    (S rho_j')'+(q^2z^4-lambda_jz^2+beta_j)rho_j/S=0,
    rho_j(a)=rho_j(b)=0.

Integrate against conjugate(rho_j), retaining both zero endpoints:

    integral_a^b S|rho_j'|^2
      +integral_a^b (lambda_j z^2-beta_j)|rho_j|^2/S
                =q^2 integral_a^b z^4|rho_j|^2/S.      (8.1)

Since 0<=beta_j<=lambda_j,
lambda_j z^2-beta_j>=lambda_j(a^2-1). Every coefficient with
lambda_j>q^2b^4/(a^2-1) is identically zero. Compact resolvent leaves
only finitely many indices below this threshold, with all multiplicities.
The complete basis therefore gives an exact finite representation of W
on the open shell, first in L2 and then pointwise by smoothness. This is
exact elimination after two whole zero walls, not an approximation to
the original single-wall field.

Continue the finitely many remaining rho_j by their nonsingular real
ODE to every z>1. With v_j=P^(1/4)rho_j, equation (3.4) holds. Its
potential is real and integrable on each [z1,infinity), z1>1. The energy
E_j=|v_j'|^2+q^2|v_j|^2 satisfies
|E_j'|<=|V_j|E_j/q. Gronwall bounds v_j and hence rho_j=O(1/z).
The finite sum is a smooth Helmholtz field off Sigma and is O(1/rphys)
uniformly in physical direction. No radial phase assumption is needed
for these finitely many solutions.

On z>a the original W has whole zero inner trace, the same coefficient-one
plane at infinity and an outgoing scattered part. Thus (5.3) is the
actual total field of the smaller confocal obstacle E_a by fixed forward
uniqueness. Sigma is strictly inside E_a. Both this field and the finite
continued sum solve Helmholtz on its connected actual exterior; their
equality on the open shell continues to infinity. One is p+O(1/rphys),
with |p|=1, and the other is O(1/rphys), a contradiction. This proves
the current-coordinate exclusion without importing C136 or widening the
axial statement C048(A). QED.

### Proposition 8.2. Accessible wall containment precedes whole-boundary closure

Under the equal-far-field hypothesis, D=E for 0<=alpha<1.

Proof. Every regular accessible point of Lemma 7.2 gives a whole confocal
zero trace at its radius b by Lemma 7.3. The original whole trace z=z0
already vanishes. Lemma 8.1 forces b=z0. The regular points are dense
in A_acc, and X has continuous inverse there, so

    A_acc subset partial E.                           (8.2)

Now, and only now, the positive distance between partial E and Sigma,
the relative closedness in Lemma 7.1 and the original boundary
connectedness give A_acc=M. Thus the whole boundary M is contained in
partial E. There was no need to compare fields inside a hidden fluid
component, or to assume that deleting the disk preserves connectedness.

The inclusion of the compact smooth full boundary M into the connected
ellipsoid surface has an invertible tangent derivative, since both
tangent spaces have dimension two. The inverse function theorem makes
its image open, and compactness makes it closed. It is nonempty, hence
M=partial E. An invertible affine map from a sphere shows that the
complement has exactly the bounded component E and the unbounded outside.
D is disjoint from its own boundary; its intersection with either
component is both open and closed. Boundedness excludes the outside and
nonemptiness forces the inside. Therefore D=E. This last material argument
is precisely the local full-boundary closure of C139 section 6, with
the new accessible-wall step paid before it. QED.

## 9. Endpoints and the exact historical scope

### 9.1 The oblate endpoint is already included directly

For a1=a2>a3, alpha=0. The actual formulas are

    D_0(z)=diag(z,z,sqrt(z^2-1)),
    A=-Delta+q^2(1-omega3^2), B=-L_12^2,
    P=z^2(z^2-1), Sigma={y3=0,y1^2+y2^2<=f^2}.

Every computation and estimate in sections 1-8 applies with these values.
The repeated radial zero at 0 lies in the deleted cut. B need not have
compact resolvent or simple spectrum; the finite A-eigenspace construction
retains its full multiplicities. The real metric on z>=z0>1 is uniformly
nondegenerate on the fixed collar, the Green kernels have the same disk,
and the accessible wall proof uses the circular focal disk exactly as it
uses an elliptical one. No passage to alpha=0 by continuity is invoked.

### 9.2 The prolate endpoint, and consistency with the precise C141 theorem

The already established historical theorem C141 T_pro_all states: for every
k>0, center c, real unit axis b and independently fixed real unit direction
d, with a_parallel>a_perp>0, the same coefficient-one plane exp(ikd.x)
and equality of complete complex far fields between its prolate reference
E and any TASK-defined smooth CB competitor imply D=E, without direction
exceptions, nesting, focal inclusion, symmetry or simple-spectrum conditions.
Its full PROOF, DEPENDENCIES, actual native return and acceptance have been
read. The source is C141_PROOF.md at commit
83e882173d92252065ae4c7838258b69c2acd679, with its exact binding in
DEPENDENCIES.md. The actual correct response is a distinct scoped evidence
record, not a premise for the triaxial estimates.

The current proof also has a direct endpoint check. For alpha=1 use
D_1=diag(z,sqrt(z^2-1),sqrt(z^2-1)) and
Sigma={c+t e1:|t|<=f}. Its real inverse is
z=(|x-c-fe1|+|x-c+fe1|)/(2f), with the displayed coordinate divisions
giving omega. Thus it is a real analytic diffeomorphism off the segment.
The metric calculation, full joint spectral construction and every bound
above hold directly for alpha=1; S=z^2-1 and P=(z^2-1)^2 on Omega.
The segment is contained in the plane y3=0, so the nonempty-accessible-wall
and closure proof in section 7 is still valid. One need not assume or use
connectedness after segment deletion. The confocal energy proof is unchanged.

For an exact convention check against C141, with its symmetry axis relabeled
e1 and angular eigenvalues Lambda and azimuthal order m, our joint values
are lambda=Lambda+q^2 and beta=Lambda-m^2. Substitution into (3.1) yields

    (z^2-1){[(z^2-1)r']'+(q^2z^2-Lambda)r}-m^2r=0,

which is precisely its full-order prolate radial equation after division
by z^2-1. This is a check of accurate reuse, not an assumption of m
conservation when 0<alpha<1, and prolate coverage is not counted as new.

### 9.3 Sphere: the exact C139 scope and a complete interface reconstruction

C139 B_all is the precise sphere theorem: for every k>0, d in S2, radius
a>0 and center c, equality of the same coefficient-one plane's complete
complex far field between B_a(c) and any TASK-defined smooth CB competitor
implies D=B_a(c), without a center-location or relative-position assumption.
Its local-wall and material proofs, its full displayed reconstruction,
DEPENDENCIES and actual response have been read. Its source identifier
is C139 B_all, commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848,
exact path and hash in DEPENDENCIES.md. It is not a triaxial theorem.

For completeness the exact sphere interface needed here can be reconstructed
from the current lemmas and C048's explicit outgoing functions, so no
unprovided older C138/C059 text is needed for a step of this manuscript.
Set z=|x-c|/a>0, q=ka and X=c+az omega. The angular basis is the full real
degree-n harmonic basis, with lambda=n(n+1), multiplicity 2n+1. Its
evaluation bound is (2.6) and the actual incident coefficients satisfy
|a_nm|<=sqrt(4pi)e^q q^n/n! by the same whole-block Taylor argument.
The normalized radial solution is

    r_n(z)=h_n(qz)/h_n(q),
    h_n(t)=(-i)^(n+1)e^(it)t^(-1)
                 sum_(j=0)^n (n+j)!(i/t)^j/[2^j j!(n-j)!]. (9.1)

Substitution gives (z^2 r_n')'+(q^2z^2-n(n+1))r_n=0. The real/imaginary
Wronskian of h_n is t^(-2), as proved in C048 Appendix F from its l=0
initial value and recurrence; hence h_n(q)!=0 at every real q>0.
Each r_n is single-valued and holomorphic on C*, and z e^(-iqz)r_n is
a finite polynomial in 1/z times a fixed constant. This is an exact
convergent expression, not an asymptotic ansatz.

The fixed-sphere inverse and collar lift give the same source bounds
||t_nm||H^(-1/2)+||Y_nm||H^(1/2)<=C sqrt(1+n(n+1)) and
|r_n'(1)|<=C(1+n(n+1)). To check the metric explicitly, volume is
a^3 z^2 dz dOmega and gradient energy is
a integral[z^2|G_z|^2+|grad_S2G|^2]dz dOmega, while dS/h_z=a at z=1.
Thus the lift, inverse, Green pairing and weak trace proof of Lemma 3.2
apply with these coefficients. Its compact scaled system is

    (r_n,z^2r_n'/sigma_n)'=
    [0,sigma_n/z^2;(n(n+1)-q^2z^2)/sigma_n,0]
                              (r_n,z^2r_n'/sigma_n).

Gronwall on compact paths in C* supplies D_K(n+1)H_K^n and Cauchy
derivative bounds. In the two Green kernels use f=a, s(w,omega)=omega,
|v|=1 and w0=1/32; then H^2=1-2w omega.v+w^2 v.v. Every branch,
source derivative and Sobolev bound in Lemma 4.2 holds, with an even
simpler polynomial H^2. Maximum real evaluation and the actual two-layer
identity give |z e^(-iqz)r_n(z)|<=C(n+1) on |z|>=32. This supplies
the joint infinity bound independently of the individual denominator
in (9.1).

The same sum and explicit derivative-tail argument as in section 5 now
construct the entire actual sphere field W(z,omega) on C* x Q, including
all n,m. Its two-phase estimate has g=qz(d.omega-1), with no correction,
and |A_out|,|A_out^sharp|<=C exp(B(1+||omega||))/|z| at infinity.
At a real wall point of radius b>0, choose epsilon<min(b,1) and restrict
the same-line common-zero set to C_mu x (C_z\[-epsilon,epsilon]).
In t=z/epsilon it satisfies Lemma 6.1 with positive q'=q epsilon,
local radial boundedness and a suitable L. Its initial t is >1. That
lemma forces constant t and hence constant z. This restriction introduces
no assumed field behavior at the artificial cut; the proof pays its
coordinate ends exactly as before. Both rulings and the two-parameter
wall complexification consequently give a whole spherical zero trace
at each accessible regular radius.

Two such whole traces at 0<a0<b0 give, in the complete harmonic basis,

    integral_(a0)^(b0) z^2|rho_nm'|^2
      +n(n+1) integral_(a0)^(b0)|rho_nm|^2
                      =q^2 integral_(a0)^(b0)z^2|rho_nm|^2.

Thus all degrees with n(n+1)>q^2 b0^2 vanish exactly. Each remaining
solution has v=z rho satisfying v''+[q^2-n(n+1)/z^2]v=0, whose real
integrable potential bounds its energy and gives rho=O(1/z). Continuing
this finite field in the actual smaller-ball exterior contradicts the
coefficient-one plane, exactly as in Lemma 8.1. The radius must therefore
be 1. Finally apply Lemmas 7.1-7.2 with Sigma={c}, which lies in a plane:
the same support ray proves nonempty accessibility, the same connected
local half-neighborhood proves relative clopenness, and containment in
the sphere gives positive distance from c before boundary connectedness
closes all M. The full material argument then gives D=B_a(c).
This reconstructs precisely C139's scope; it claims no new sphere result.

## 10. Dependency, reproduction and candidate boundary

All axes, the original real d and every real k>0 are retained. The proof
uses the given CB hypotheses; it adds no nesting, focal-disk containment,
competitor symmetry, analyticity, convexity, star shape, smallness, handle
restriction or simple spectrum. The new reference scope is strict triaxial
and oblate; sphere and prolate remain the accurate C139/C141 old scope.
The assertion is not general uniqueness for two arbitrary nonellipsoids.

Analytic reproduction: verify the tangent metric cofactor and its drift;
the full commutator identity and form inequalities; finite A-eigenspace
joint diagonalization; the block compressed gaps and parity; whole-block
plane Taylor remainder; real Jost normalization and its flux; the fixed
metric lift and both weak source norms; signed two-layer Green formula;
the common distance branch and source derivatives; outgoing-only monodromy;
all-degree normal tails and fixed derivative factors; whole-field sharp
and both phase corrections; compact-cut comparison with nonzero end costs;
both actual wall parameters and both ruling directions; the complete
two-wall energy identity; then accessible containment before whole-boundary
clopenness and material closure. The oblate and sphere/prolate checks are
direct, not parameter-continuity assertions.

No large numerical search, optimization, finite scattering truncation,
formal proof, or external research-paper theorem supplies a missing step.
NIST DLMF 29.18(ii) and 29.11 were read only as terminology/separation
consistency sources (paper_id DLMF29.18/DLMF29.11, theorem_id not applicable,
arXiv_id not applicable). They are not quantitative premises. The exact
local carrying statements and immutable source bindings are in DEPENDENCIES.

The author self-audit identifies no remaining mathematical gap in the
assembled full T_ell candidate. This is not an independent verdict.
The single first open validation arrow is: the exact frozen full target,
proof and carrying sources -> coordinator-owned independent native review.
No review, Horizon or GitHub write is dispatched here, and no extension
has started. General CB remains unresolved beyond this reference class.


