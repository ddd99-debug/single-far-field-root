# Real far-field feedback at two genuine sound-soft walls

## Statement

For a fixed distinct original smooth sound-soft pair, on every compact positive frequency band, only finitely many triples of frequency, prescribed real plane direction and real scalar feedback gain give equal true complete far responses to an incoming unit atom plus the gain times the common scattered pattern as a smooth density. The estimates below count directions, gain roots and their orders using chamber multiplicity. For fixed \(k,d\) and the same nonzero \(F\), even allowing both strictly nested walls to move, there are at most finitely many matching gains on a bounded real interval if the two material convex hulls stay a specified positive Hausdorff distance apart. Across all strictly nested geometries there are then at most countably many gains. No distinct original pure-plane pair is asserted or generally ruled out.

## Proof

## The two choices of fixed data

Fix a unit incident direction \(d\), \(k>0\), and the physical normalization \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). For the actual scattering operator \(T_X\) of a smooth sound-soft body \(X\), and \(Hh(x)=\int e^{ik\omega\cdot x}h(\omega)\,d\omega\), consider the incidence and its own scattered pattern related by
\[
 \alpha=\delta_d+\lambda F\,d\omega,\qquad F=T_X\alpha,\qquad \lambda\in\mathbb R. \tag{1}
\]
A pair matches when the same \(\alpha\) and the same *physical* \(F\) satisfy (1) for both bodies. At \(\lambda=0\) this is precisely the original experiment.

1. **Fixed distinct pair, varying pattern.** Let \(m\) be the complex Dirichlet multiplicity of \(k^2\) in any fixed nonempty bounded comparison chamber, the shell for a nested pair. If \(J\) unoriented incident axes admit a real solution of (1) at this \(k\), then there are at most
   \[
      J(m-2J+1)\le \left\lfloor (m+1)^2/8\right\rfloor \tag{2}
   \]
   triples at this \(k\), counting both orientations and the analytic order of equality in \(\lambda\). If \(m=2\), there is at most one real parameter and one oriented direction, and that root is simple. Across any compact positive frequency interval only finitely many \((k,d,\lambda)\) can match a fixed distinct pair. No continuation in \(\lambda\) through zero with this pair exists, even if the incident direction and frequency are also allowed to vary.
2. **Fixed nonzero pattern, moving nested bodies.** Fix \(k,d,F\), where \(F\) occurs as the physical scattered pattern of at least one realization under (1). For every bounded interval of \(\lambda\) and every \(\eta>0\), only finitely many distinct real \(\lambda\) in that interval can admit a strictly nested pair \(C\Subset D\) satisfying (1) and
   \[
      d_H(\operatorname{conv}\bar C,\operatorname{conv}\bar D)\ge \eta . \tag{3}
   \]
   There is no compactness or curvature hypothesis on the walls. The total parameter set for this one \(F\), allowing all strictly nested original bodies, is at most countable. Every sequence of distinct feasible parameters accumulating at a finite value must have convex-hull Hausdorff distance tending to zero. In particular, keeping the same physical \(F\) while varying both bodies cannot produce an interval of matches crossing \(\lambda=0\).

Neither statement rules out an individual real matching parameter for a general fixed pair.

## Real reaction parameters and time reversal

Put \(c=k/(8\pi^2)\). The genuine scattering matrix \(S_X=I+icT_X\) is unitary, \(T_X\) is compact normal, and \(S_X\mathcal R S_X=\mathcal R\) for the antilinear involution \(\mathcal Rh(\omega)=\overline{h(-\omega)}\). All identities on angular distributions use smooth kernels for the terms beyond the identity or \(\mathcal R\). The flux normalization and a proof appear in [the single-plane commutator theorem](./single-plane-matching-forces-a-scattering-commutator.md). The nonzero eigenvalues \(\tau\) of \(T_X\) satisfy
\[
 \Im(1/\tau)=-c/2 .
\]
Consequently \(I-zT_X\) has a bounded inverse for every \(z\) on either horizontal line \(\Im z=0,-c\), with a holomorphic inverse nearby. The unique self-consistent state of one body there is
\[
 f_X(z,d)=(I-zT_X)^{-1}T_X\delta_d,\qquad
 g_X(z,d)=\delta_d+z f_X(z,d). \tag{4}
\]
These solve \(T_X g_X=f_X\). The expression \((I-zT_X)^{-1}\delta_d\) abbreviates \(g_X\); it is well-defined by the second formula. In particular (1) at a single body is a direct physical experiment under the specified mixed incidence, with no freedom to prescribe \(F\) separately.

For the conjugate physical total field the incident measure is \(\mathcal R S_Xg_X=\delta_{-d}+(\bar z-ic)\mathcal R f_X\). Its scattered pattern is \(\mathcal R f_X\), since \(S_X\mathcal R S_Xg_X=\mathcal R g_X\). Thus
\[
 g_X(\bar z-ic,-d)=\mathcal R S_Xg_X(z,d),\qquad
 f_X(\bar z-ic,-d)=\mathcal R f_X(z,d). \tag{5}
\]
Time reversal sends a real reaction parameter to the line \(\Im z=-c\).

For completeness the free-space kernel giving the total for (1) has a real regular addition. With the solid-outward physical conormal \(q_X\), \(s=-S^+q_X\), \(F(\theta)=-\int_{\partial X}e^{-ik\theta\cdot y}q_X(y)\,dS_y\). If \(\Phi^\pm=e^{\pm ikr}/(4\pi r)\), then \(\Phi^+-\Phi^-=ic\int_{S^2}e^{ik\omega\cdot(x-y)}\,d\omega\). Hence \(U=p-S_\lambda q_X\), with kernel
\[
 \Phi_\lambda=\Phi^++\frac{\lambda}{ic}(\Phi^+-\Phi^-)
 =\Re\Phi^++(2\lambda/c+i)\Im\Phi^+ .
\]
Its imaginary part stays unchanged for real \(\lambda\). In operator language \(T_{X,\lambda}=(I-\lambda T_X)^{-1}T_X\) is again compact normal and \(I+icT_{X,\lambda}\) unitary since the reciprocal of each nonzero eigenvalue has the same imaginary part as before. In particular the usual optical identity for the effective plane column survives.

## Independence and finite counting at a fixed actual pair

The single-atom no-wall theorem implies \(T_X\delta_d\) has nonzero projections on infinitely many distinct nonzero eigenvalues \(\tau\) of \(T_X\). Indeed \(T_X\delta_d\) is orthogonal to \(\ker T_X^*\). Finite spectral support would allow division by those nonzero eigenvalues, giving a smooth \(h\) such that \(T_X h=T_X\delta_d\). Rellich would make \(p-Hh\) vanish on the entire physical wall, violating the one-atom theorem proved in [the commutator proof](./single-plane-matching-forces-a-scattering-commutator.md).

For distinct parameters \(z_j\) in the resolvent region and positive integers \(r_j\), all measures \(\partial_z^\ell g_X(z_j,d)\) for \(0\le\ell<r_j\) are linearly independent. Applying \(T_X\) to a possible relation and taking its projections on those infinitely many eigenvalues gives a rational identity in \(\tau\) whose summands are
\[
     \ell!\,\frac{\tau^\ell}{(1-z_j\tau)^{\ell+1}}.
\]
The active \(\tau\)'s accumulate at zero. The pole at \(1/z_j\) distinguishes the highest remaining order for every \(z_j\ne0\), and the terms at \(z_j=0\) are distinct monomials. Thus all coefficients vanish. This also makes \(z\mapsto f_X(z,d)\) injective for a single fixed body.

For a fixed pair put \(D_T=T_A-T_B\), and \(E=\ker D_T\) on complex finite measures. As proved in the [fixed-pair argument](./collimated-angular-measures-and-pure-plane-cost.md), restriction of the common total field to any nonempty bounded comparison chamber is injective into the \(k^2\) Dirichlet eigenspace. Thus \(\dim E\le m\). For \(z\) used here,
\[
 f_A(z,d)-f_B(z,d)=(I-zT_A)^{-1}D_T g_B(z,d). \tag{6}
\]
It follows that equality through order \(r-1\) in \(z\) gives \(\partial_z^\ell g_B(z,d)\in E\) for \(0\le\ell<r\). In particular no difference can vanish identically as a germ, by the preceding independence. A root of order \(r\) gives \(\|f_A-f_B\|\asymp |z-z_0|^r\) near that root.

Each oriented axis that occurs contributes a singular class \([\delta_d]\) to \(E\) modulo smooth densities. Equation (5) supplies the opposite class also, even if no real parameter at the opposite direction occurs. Distinct point masses are linearly independent modulo smooth functions, so \(J\) axes occupy \(2J\) dimensions and \(\dim(E\cap C^\infty)\le m-2J\). Fix one orientation on each axis. Via (5), the real roots at both orientations are now distinct roots at that chosen orientation, on disjoint horizontal lines. The holomorphic orders are preserved by (5). For any finite collection of total order \(n\) there, take the \(n\) independent Hermite measures just proved. Higher derivatives are smooth and all zeroth derivatives have the same unit atom. Their span therefore contains \(n-1\) smooth dimensions. Thus \(n\le m-2J+1\), proving (2) on summation over axes. The chamber has compact Dirichlet resolvent, so only finitely many \(k\)'s occur on the given compact interval.

If the two physical \(T\)'s commute, (6) equals \((I-zT_A)^{-1}(I-zT_B)^{-1}D_T\delta_d\). The existing commutator theorem excludes \(D_T\delta_d=0\) for distinct bodies, so in this whole class there is no real feedback parameter at all. This includes the separated concentric seed spheres. For any compact real parameter interval, continuity and compactness give a uniform positive difference for nearby actual pairs of smooth normal graphs of these two spheres, uniformly over \(d\) at fixed \(k\). Such continuity follows by the physical combined-field integral equation and continuity of the resolvents in (4); the plane and its scattered patterns are continuous in the direction uniformly on the compact sphere. For any relative gain approaching zero, a sequence of exact matches with smoothly convergent distinct admissible limits would necessarily give a pure-plane match for the limiting bodies. Indeed \(D_T\delta_d=-\lambda D_TF\), \(\|D_T\|\le2/c\), and \(\|F\|\le(1+2|\lambda|/c)\|T_A\delta_d\|\) by \( (I-\lambda T_A)^{-1}=I+\lambda T_{A,\lambda}\) and unitarity.

## A fixed nonzero physical pattern allows only finitely many gains at a positive convex-hull discrepancy

Write \(p=e^{ikd\cdot x}\), \(v=HF\), and \(s=s_F\) for the unique outgoing germ near infinity having pattern \(F\). This germ exists because at least one true realization was stipulated. A genuine nonempty body in (1) cannot have \(F=0\), since then its incident law is \(\delta_d\) and the outgoing field would be zero. On any shared real continuation of \(s\), every outer wall at real gain \(\lambda\) satisfies
\[
 p+s+\lambda v=0,\qquad
 V=\Im((p+s)\bar v)=0 . \tag{7}
\]
The real analytic function \(V\) is not identically zero on a connected continuation extending to the actual germ at infinity. Indeed, stationary phase for the smooth \(F\) gives
\[
 v(r\theta)=\frac{2\pi}{ikr}\big[e^{ikr}F(\theta)-e^{-ikr}F(-\theta)\big]+O(r^{-2}).
\]
If \(V\) vanished, multiplication by \(r\) and the bound \(s=O(1/r)\) would give a sum of four temporal exponentials tending to zero, at frequencies \(\pm k(1-d\cdot\theta)\) and \(\pm k(1+d\cdot\theta)\). They are all distinct for \(0<|d\cdot\theta|<1\). Averaging against each opposite exponential gives \(F(\theta)=F(-\theta)=0\). Continuity would force \(F=0\). This proof also works if (7) is known only on a fixed nonempty open halfspace extending to infinity, using an open set of ray directions there and then real analyticity of the physical \(F\).

On the complete wall of any one realization under (1), \(v\) cannot vanish identically. Otherwise \(T_XF=0\) and \(F=T_X\delta_d\). Normality and duality make the latter orthogonal to \(\ker T_X=\ker T_X^*\), contradicting \(F\ne0\). In a strictly nested match the outer wall is real analytic since the inner total is a nontrivial analytic Helmholtz solution on a neighborhood of that complete smooth nodal wall. This is the smooth nodal-wall regularity result applied in [the strict-nesting spectral proof](./third-spectral-threshold-and-two-enclosed-nodal-domains.md), with critical points covered by the smooth-submanifold theorem of Malgrange (historical M32, blob prefix 0577da7f2). Its local hypotheses only concern the analytic solution and the zero trace. The incident \(p+\lambda v\) has nonzero point mass, hence the inner total cannot vanish identically. Connectedness and analyticity of the outer wall now show that \(v\) does not vanish on any of its open patches.

For bounded \(\lambda\), all realizing outer bodies are contained in one ball \(B_R(0)\). In the original true far exterior both \(s\) and \(v\) are \(O(1/r)\), hence \(|p+s+\lambda v|\ge1/2\) beyond some common radius. If a proposed outer wall reached a larger radius, approach a point of maximum radius radially from infinity. Throughout this ray the actual scattered wave coincides with the known germ by continuation (all points above the maximum radius are in a common complete annulus). Its limiting zero value would contradict this bound.

Suppose infinitely many distinct feasible real gains in a bounded interval meet (3). The support functions \(h_X(e)=\sup_{x\in\bar X}e\cdot x\) are uniformly \(R\)-Lipschitz on \(S^2\). Since the convex bodies are nested, their Hausdorff distance is \(\max_{e\in S^2}(h_D(e)-h_C(e))\); this follows also from the supporting-halfspace characterization of inclusion in a Euclidean parallel body. After taking a subsequence there is a fixed \(e\) with \(h_{D_j}(e)-h_{C_j}(e)\ge\eta/2\). Choose outer support points \(x_j\to x_*\) on a further subsequence. All inner bodies avoid the same open halfspace \(\mathcal H=\{x:e\cdot(x-x_*)>-\eta/4\}\) for sufficiently large \(j\). Their *actual* scattered waves all coincide on \(\mathcal H\) by exterior Rellich in the unbounded common region and analytic continuation in this connected halfspace. They provide one real analytic \(s\), and hence one nonidentically zero real analytic \(V\), on that whole open set.

Every sufficiently small fixed ball about \(x_*\) meets an open patch of each sufficiently late outer wall, including a subpatch where \(v\ne0\). In that ball \(V=0\) and \(p+s+\lambda_j v=0\) on the subpatch. Only finitely many different \(\lambda_j\) can occur locally. One proof uses a locally finite real analytic stratification of the fixed zero set \(V=0\): its two-dimensional strata capture an open piece of every smooth surface subpatch, each connected stratum permits at most one parameter whenever \(v\) is nonzero there, and only finitely many such strata meet a smaller relatively compact ball.

Here is an alternative local proof by Weierstrass preparation. Complexify the real analytic functions \(V,G=p+s,v\) near \(x_*\). Choose a real vertical coordinate on which the restriction of \(V\) on the line through \(x_*\) is not identically zero, using the first nonzero Taylor homogeneous term. If \(V(x_*)\ne0\) there are no late walls in a small ball. Otherwise prepare \(V\) up to a unit as a monic polynomial \(P(y,t)\) in that coordinate, \(y\) denoting the two transverse coordinates. Divide \(G,v\) by \(P\), obtaining remainders \(G_0,v_0\). Over the field of meromorphic germs in \(y\), factor \(P\) into its finitely many distinct monic irreducible factors. After shrinking a common neighborhood their coefficients are meromorphic there. Each smooth wall patch with \(v\ne0\) has a smaller patch projecting openly to the \(y\)-plane: otherwise its tangent plane would everywhere contain the fixed vertical vector, hence contain local intervals in individual vertical fibers, whereas the monic polynomial has finite fibers. On a further projected subpatch avoid the poles of the coefficient germs, the discriminant of the square-free part and intersections of the distinct factors. These exceptional sets have empty interior in the real base. There a single branch of a single factor \(P_i\) contains an open wall graph. Its resultant against \(G_0+\lambda_j v_0\) vanishes on an open real base set, hence identically as a meromorphic germ. Irreducibility gives \(P_i\mid G_0+\lambda_jv_0\). Also \(P_i\nmid v_0\), because \(v\ne0\) on the graph. A given factor has this divisibility for at most one \(\lambda_j\), by subtraction. This contradiction proves finiteness under (3).

Every individual strict inclusion has positive convex-hull distance, since \(\bar C\) has a positive distance from the complement of \(D\). Taking countably many bounded parameter intervals and thresholds \(\eta=1/n\) gives the countability assertion and the convex-hull collapse at every finite accumulation point. The observable \(F\) is fixed throughout this argument. If both \(F\) and the geometry change with \(\lambda\), the analytic function \(V\) in (7) changes too.

## Existing physical mixed examples

The actual belt-supported added incidences of [the C095 forward-band construction](./resume-forward-aperture-07.md) cannot satisfy (1) for any nonzero \(\lambda\), since their correction vanishes on an open angular cap and their true nonzero \(F\) is analytic. Likewise, in [the finite-interval angular construction](./audit-20261202-incoming-atom-finite-moment-test-and-separated-double-walls.md) the harmonic expansion origin belongs to the connected exterior of both bodies. If its nonzero finite harmonic correction equaled \(\lambda F\), the actual outgoing field of either would be a finite outgoing multipole at that exterior point. Rellich and continuation in the punctured own fluid would make its singularity removable, so its entire outgoing continuation and \(F\) would be zero. For the directly centered C095 affine family at small \(t\), in its unnormalized incidence \((1-t)q_0+t p\) both the smooth seed density and the physical outgoing pattern stay bounded in \(L^2\), and the latter stays bounded below by its nonzero monopole at the seed. An identity \(h=\lambda F\) after division by \(t\) would therefore keep \(\lambda\) bounded uniformly. The compact-parameter exclusion near the concentric seed spheres just proved then excludes that identity for all sufficiently small \(t\).

The two finiteness results use genuine forward fields and actual whole sound-soft walls. They rule out parameter continuation with either the physical pair fixed or the full nonzero physical pattern fixed. They leave open isolated real self-consistent matches for general connected pairs and the original \(\lambda=0\) assertion.
