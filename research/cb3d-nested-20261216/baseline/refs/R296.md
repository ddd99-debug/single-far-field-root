# Translation at the pure-plane endpoint of the physical two-wall continuation

Consider the normalized C095 affine continuation \(I_t=t p+(1-t)Hh\), \(0<t\le1\), with \(p(x)=e^{ikd\cdot x}\) and \(Hh(x)=\int_{S^2}h(\omega)e^{ik\omega\cdot x}\,d\sigma(\omega)\). Its controls are set to zero. The density \(h=h_\lambda\) of the historical seed has degrees zero and three and belongs to a compact family of nonzero smooth functions. All scattering problems below are the genuine homogeneous free-space Dirichlet problems on the full exterior of each material.

Common translation imposes a singularity at any putative regular pure endpoint. At a mixed match the entire outer-wall derivative for common velocity \(v\) is exactly \(1-t\) times the true inner total for the ordinary incidence \(H[ik((\omega-d)\cdot v)h]\), restricted to the outer wall. At a pure match every common translation is an exact null direction. For the axial C095 construction the translation along \(d\) is a nonzero admissible wall variation, even with the same axis and annulus modulus. If the normalized pair tends smoothly to a strict pure match of axial shell multiplicity two, the measured response to unit axial displacement vanishes **exactly to first order** in \(1-t\).

The exact rigid motions allowed at \(t<1\) satisfy an opposite finiteness statement. For a fixed strictly nested pair with shell eigenvalue multiplicity \(m\), at most \(m-1\) distinct relative translation centers can match a unit plane plus **any** nonzero spherical-polynomial correction centered there. The polynomial and its coefficients may change separately at every center. For axisymmetric inputs, walls, and axial translations one may use the axial multiplicity. This multiplicity is exactly two in the C095 seed neighborhood. There the placement and normalized one-forward-atom profile that match are unique whenever they exist. Hence sliding a fixed C095 pair even while rechoosing the two seed coefficients cannot continue the normalized incidence to the pure plane. A continuation by genuinely changing both relative wall shapes remains possible and unresolved.

## Exact measurable and wall residuals

Write \(\mathcal D=\mathcal F_A-\mathcal F_B\) for the actual FF4 difference operator of \(A\Subset B\), with \(\mathcal D\delta_d\) the true pure-plane difference. The normalized scattering matrices are \(S_X=1+ic\mathcal F_X\), \(c=k/(8\pi^2)\); the ordinary real-frequency flux identity gives unitarity on \(L^2(S^2,d\sigma)\). Hence \(\|\mathcal D\|_{2\to2}\le2/c\) for every geometry. This convention and the direct flux proof are also given in [the relative scattering calculation](./nested-relative-phase-turn.md). At an exact match,

\[
 t\mathcal D\delta_d=-(1-t)\mathcal D h,\qquad
 \|\mathcal D\delta_d\|_2\le \tfrac{2}{c}\tfrac{1-t}{t}\|h\|_2 .       \tag{1}
\]

In particular a continued sequence \(t_j\uparrow1\) would necessarily give true near-equality for the specified unit plane independently of any resonances, diameters or curvature blow-up. A smooth strictly nested limiting pair would give equality by continuity of the exterior problems. The actual sphere-seed pure-plane gap \(\eta>0\) persists in a neighborhood of both initial spheres. If the discrepancy in that neighborhood is at least \(\eta\), (1) requires \(t\le2H/(2H+c\eta)<1\), where \(H=\sup_\lambda\|h_\lambda\|_2\). This is a physical exit condition on any continuation.

Let \(a\in\mathbb R^3\) and \(\mathcal D_a=\mathcal F_{A+a}-\mathcal F_{B+a}\). Translation covariance of the whole scattered field gives the exact identity

\[
 \mathcal D_a[t\delta_d+(1-t)h](\theta)=
 (1-t)e^{ik(d-\theta)\cdot a}
 \mathcal D\!\left[(e^{ik(\omega-d)\cdot a}-1)h(\omega)\right](\theta) .        \tag{2}
\]

Indeed the input in material coordinates is \(I_t(x+a)\) and an outgoing translate has the angular phase \(e^{-ik\theta\cdot a}\). Subtract the matched column before taking the difference. In particular (2) is bounded in \(L^2\) by \(4(1-t)\|h\|_2/c\) for **all** \(a\), including arbitrarily large translations.

For the stronger physical wall residual write \(V_A[J]\) for the total of the inner body with incoming entire \(J\). On the fixed outer-wall coordinates \(x\in\partial B\),

\[
 e^{-ikd\cdot a} V_{A+a}[I_t](x+a)=
 (1-t)V_A\!\left[H\{(e^{ik(\omega-d)\cdot a}-1)h\}\right](x).            \tag{3}
\]

This uses exact nested matching \(V_A[I_t]=0\) on \(\partial B\). Differentiating at zero gives

\[
 \dot{\mathcal D}(v)=(1-t)\mathcal D h_v,\qquad
 \dot{\mathcal R}(v)=(1-t)V_A[Hh_v]|_{\partial B},\qquad
 h_v(\omega)=ik((\omega-d)\cdot v)h(\omega).                              \tag{4}
\]

The first expression is the derivative of the actual full measured difference, holding the original \(I_t\) fixed. The second is the derivative of the full wall trace. Its demodulation in (3) contributes zero at the matched trace. In particular \(\|\dot{\mathcal D}(v)\|_2\le (4k/c)(1-t)|v|\|h\|_2\). At \(t=1\), (2) and (3) vanish identically for every \(a\). The normal variation of each wall is \(v\cdot\nu\), of supremum norm \(|v|\): a support point for the linear coordinate in direction \(v\) has that normal. In the historical axial meridian map the axial translation is an additive real constant, so it preserves the common real-symmetric meridian parametrization and modulus.

In any geometric class where the three direct traces on the right of (4) are bounded in a common output norm, an ungauged estimate bounding the size of all normal variations and controls by the full wall residual must have constant at least \(c_0/(1-t)\), or else already fail on translation. A projected residual obeys the same consequence if the projection norms remain uniform. Bounds on real \(C^j\) traces follow from smooth compact families with a positive wall gap, by pullback of the exterior Dirichlet problem to a fixed truncated exterior and interior estimates. A bound in a particular analytic-output norm requires its corresponding uniform analytic geometry and direct-trace bounds. At the exact endpoint the null derivative holds in every such norm. This distinguishes loss of the existing two-sided inverse from loss of a right inverse after a gauge choice. If an augmented continuation derivative remains Fredholm of index zero up to that endpoint, its ungauged cokernel also has dimension at least its translation-kernel dimension. In the full shape space there are three independent translational normal pairs, while a chart restricted to a fixed axial revolution line contains the axial one. Fixing an axial center removes that one input coordinate and changes the index by minus one. Any proposed range argument for that gauge must account for the additional compatibility condition.

## Finite placement below the pure endpoint

Let \(E\) be the complex Dirichlet eigenspace of \(B\setminus\bar A\) at \(k^2\), of dimension \(m\). Every matching entire angular illumination has a shell eigenfunction given by its true inner total. On the linear span of the incident laws in this argument the restriction is injective. A total vanishing on the shell vanishes on the whole connected inner exterior. Its incoming entire field would equal a radiating solution there, so is an entire outgoing solution and is zero. Compact angular Fourier injectivity then gives the zero incident law.

For distinct centers \(a_j\), choose arbitrary spherical polynomials \(h_j\ne0\), of arbitrary finite degrees. The functions \(e^{ik\omega\cdot a_j}h_j(\omega)\) are linearly independent. To check this, realize each as the far field of a finite linear combination of derivatives of the outgoing fundamental solution at \(-a_j\). All nonzero constants and derivative signs can be absorbed in the polynomial symbols. If a combination vanished as an angular function, Rellich and continuation in the complement of the isolated centers would make its outgoing field zero throughout that complement. Near any one center, its own term would have a real analytic extension across the point from the other regular terms. Extended there it would be an entire outgoing solution, hence zero, contradicting its nonzero angular polynomial if its coefficient were nonzero.

Suppose that for each of \(N\) distinct centers a normalized law \(\delta_d+e^{ik\omega\cdot a_j}h_j\) matches. The angular distributions are independent by their smooth parts, so their totals give \(N\) independent vectors in \(E\). The conjugate of one total gives one further independent shell eigenfunction. In fact a relation in the shell would extend into the entire inner exterior; at real infinity the conjugate has leading term \(e^{-ikd\cdot x}\), the others have leading terms \(e^{ikd\cdot x}\), and every other contribution is \(O(|x|^{-1})\). The two opposite planes are independent modulo functions tending to zero, as follows by averaging their squared combination along the axis over an increasing interval. Hence \(N+1\le m\). The phase \(e^{-ikd\cdot a}\) in moving the incident center in (2) only rescales \(h_j\). This proves the finite-placement assertion with arbitrary complex coefficients at all centers.

For a single fixed nonzero \(h\), the identical argument proves finite contact order along any fixed nonzero translation \(v\). A zero of order \(q\) of (2) along such a line supplies the matching base illumination and \(q-1\) regular inputs with smooth parts proportional to \(((\omega-d)\cdot v)^j e^{ik\omega\cdot a}h\), \(1\le j<q\): lower derivative terms from the observation phase vanish inductively. For spherical-polynomial \(h\), the same isolated-center proof across the different chosen centers applies to their polynomial combinations. At one center the powers of the nonconstant linear function on the sphere are independent on the open set where \(h\ne0\). Thus the sum of such contact orders over distinct centers, with a nonzero direction chosen separately at each, is at most \(m-1\). No derivative of a Dirac angular distribution is used.

## What the seed multiplicity permits

For axisymmetric materials and axial incidence, the preceding dimension bounds hold in the axial eigenspace whenever the centers and translation velocities are axial and the corrections zonal. At the C095 concentric seed its dimension is exactly two. Separation gives one independent radial solution per resonant angular order and the archived complete radial test excludes every order except zero and three (Git blob **4378530e017f8df8e0ded43b02977083837fb541**). Under small axisymmetric \(C^2\) deformations the upper multiplicity bound persists by min-max and continuity of the isolated two-eigenvalue cluster, using equivariant diffeomorphisms of the shell. On any mixed exact double wall with a nonzero plane coefficient the actual total and its conjugate are independent by the opposite incident phases. Thus the multiplicity there is still exactly two.

In any axial multiplicity-two shell, whenever one normalized incidence \(\delta_d+h\) with smooth zonal \(h\) matches, it is the only normalized law with the same atom and a smooth zonal remainder that matches. In fact a nonzero matched smooth remainder would give a third shell eigenfunction: it has zero plane coefficient in both directions, while the first total and its conjugate have one each. Subtract two proposed normalized laws to apply this fact. The same argument uses no axial symmetry when the full shell multiplicity is two. In particular at a mixed match of this type (4) is nonzero in both the measured and whole-wall forms in the axial direction for \(t<1\). Its smooth zonal density \(h_d=ik(\omega\cdot d-1)h\) is nonzero. Vanishing of its full measured difference and of its outer total trace are equivalent by Rellich and exterior uniqueness.

Suppose a sequence of genuine C095-type matches has \(t_j\uparrow1\), \(\lambda_j\to\lambda_*\), and both walls approach a smooth strictly nested pair in a \(C^2\) geometric chart. Equation (1) then gives a genuine pure match in the limit. If the limiting axial multiplicity is two, the same independence argument at that pure match shows \(\mathcal D_* (h_{\lambda_*})_d\ne0\). Smooth exterior scattering continuity now gives

\[
 \lim_{j\to\infty}\frac{\|\dot{\mathcal D}_j(d)\|_2}{1-t_j}
       =\|\mathcal D_* (h_{\lambda_*})_d\|_2>0 .                           \tag{5}
\]

There is also a symmetry restriction on such a limiting construction. If the finite multiplicity-two axial branch were to restore a common reflection interchanging \(d,-d\) at a pure endpoint, its axial shell multiplicity would have to jump to at least four there. Reflection covariance gives both pure matches. Let \(P\) be the span of the two opposite planes and \(W\) the restrictions of their true totals to the shell. Then \(W\cap\overline W=0\). Indeed \(V_A[I]=\overline{V_A[J]}\) on the shell extends throughout the exterior of \(A\); taking leading plane terms gives \(I=\bar J\). The remaining scattered field would be both incoming and outgoing and hence zero. A nonzero combination of the two opposite planes cannot vanish on the entire boundary of \(A\): its roots lie in parallel planes, whereas the height coordinate on the connected wall takes a nontrivial interval. Thus \(I=J=0\). The four-dimensional sum \(W+\bar W\) lies in the axial eigenspace. The identical reasoning applies to any Euclidean symmetry preserving the four relevant axisymmetric fields and exchanging the two directions.

The regular translation bounds identify a missing endpoint condition in the historical local-inverse proof. They allow a separate continuation after quotienting translations and solving its range condition. No global shape compactness, range condition, or counterpair for the prescribed pure plane has been established here. The original CB problem remains **OPEN / NOT_LEAN_FORMALIZED**.
