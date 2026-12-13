# Different components of the exceptional direction set and point inversion

## Statement

Let \(A,B\) be two bounded original sound-soft bodies at a fixed real \(k>0\). Their materials, complete smooth embedded one-sided walls and individual exteriors are connected. Write \(F_C(\theta;d)\) for the full complex FF4 field of the coefficient-one plane in direction \(d\). Assume that \(A,B\) do not agree up to translation. Let \(E\) consist of all incident directions for which \(A\) and a real translate of \(B\) have the same column. Each experiment may use a different translation. Let \(K\) be the set of accumulation points of \(E\).

1. For **all** \(d,e\in K\), even on different connected components, both \(F_A(-e;d)\) and \(F_B(-e;d)\) vanish. Thus \(K\cap(-K)=\varnothing\). For any embedded real analytic open arc \(\Gamma\subset E\), all \(e\in E\) for which \(F_B(-e;d)\ne0\) for at least one \(d\in\Gamma\) lie on a single affine plane. These directions are finite in number and are isolated in \(E\).
2. If the unordered pair of geometric translation classes \(\{[A],[B]\}\) is invariant under \(C\mapsto-C\), then \(E\) is finite on the **whole** sphere. This applies to two individually centrally symmetric bodies with unrelated centers. It also applies to \(B=b-A\) for an arbitrary body \(A\) having no center of symmetry. In the latter case a match between \(A\) and \(b+a-A\) at \(d\) gives a match between the very same positioned bodies at \(-d\). At any one fixed laboratory incidence the exceptional common rotations of the two templates, still with independently unknown locations, lie over finitely many directions under \(R\mapsto R^{-1}d\).
3. For fixed finite lists of genuine templates, allow independent rotations or reflections and positive scales in compact intervals, and \(k\) in a compact positive interval. A single finite bound applies to the number in part 2 for every choice of these parameters satisfying its two geometric hypotheses. No uniform shape regularity over an infinite library is asserted.
4. On a differentiable arc of matches with translation \(a(d)\), every velocity \(v\) of that translation obeys
\[
 v\cdot\int_{S^2}(d-\theta)|F_B(\theta;d)|^2\,dS(\theta)=0.
\]
The vector has strictly positive component along \(d\). On any connected complex analytic continuation of a real matching arc on which \(z\in Q=\{z\cdot z=1\}\) and the translating vector \(a\) are holomorphic and the column identity holds, one has
\[
                 |\,2k\,\Im z\cdot\Im a\,|<\pi .
\]
If the pairwise reverse kernel vanishes on the starting arc, its continuation cannot contain \(z,w\) with \(w=-\bar z\).

## Proof

We include the fixed-frequency translation theorem and the comparison chamber argument below. They give finiteness of \(E\) on every proper real algebraic curve in the unit sphere, compact subanalyticity of \(E\) of dimension at most one, and a common finite upper bound for the circle counts. The matching shift is unique. At any complex direction \(z\), if
\[
              F_A(\theta;z)=e^{ik(z-\theta)\cdot a}F_B(\theta;z)
                                                        \tag{1}
\]
with \(a\in\mathbb C^3\), its coordinates have modulus at most \(\pi R\) when the two template closures fit in \(B_R(0)\). Indeed every complex incident plane is nowhere zero on the wall; if its column vanished identically, Rellich would force the absent scattered field throughout the own connected exterior. The complex shift bound in the accompanying proof then applies. The same proof recovers \(a(d)\) analytically on real arcs using three observation derivatives.

Fix a nonconstant real analytic arc \(\Gamma\) in \(E\) and abbreviate \(x_d=(1,d)\), \(y_d=(d\cdot a_d,a_d)\in\mathbb R^4\), where \(a_d\) is the aligning vector. For a fixed \(e\in E\), if \(F_B(-e;d)\) is nonzero somewhere on the arc, its nonzeros are dense there. On these nonzeros (1) at \(d,e\), together with acoustic reciprocity for each template, gives
\[
          x_e\cdot y_d-y_e\cdot x_d=
          (d+e)\cdot(a_d-a_e)\ \in (2\pi/k)\mathbb Z .
\]
Thus on the connected arc the quantity on the left equals a single constant \(c_e\), even if \(e\) belongs to another component. Suppose the set of all such \(e\)'s contains four affinely independent points. Their \(x_e\)'s form a basis. Solving these four linear equations writes \(y_d=Mx_d\) on the whole arc, with a constant real matrix. Here each \(c_e\) is absorbed in the coefficient of the constant coordinate of \(x_d\). In blocks this says
\[
          a_d=v+C d,\qquad d\cdot(v+C d)=c+w\cdot d
\]
for a real matrix \(C\) and real \(v,w,c\). The last quadratic identity must hold on the full sphere. Otherwise its intersection with the sphere lies in a proper algebraic set of dimension at most one, contrary to the established finiteness there. Evaluating at opposite points gives \(w=v\), and constancy of the quadratic form gives \(C=\lambda I+L\) with \(L\) real skew-symmetric.

Inside \(Q\) the set of \(z\)'s satisfying (1) with \(a=v+Cz\) for all real receivers is a closed complex analytic subset. Locally a common zero locus of holomorphic functions is analytic, by local Noetherianity and the finite component property of analytic germs. If \(C=0\) the fixed-pair chamber bound already excludes this real arc. Otherwise \(C\) is invertible when \(\lambda\ne0\), since the eigenvalues of \(L\) are zero or pure imaginary. When \(\lambda=0\), the real nonzero skew \(L\) has one-dimensional real kernel with real unit generator \(h\). In the first case the uniform complex shift bound bounds \(z\); in the second it bounds \(z_\perp=z-(h\cdot z)h\), since \(L|_{h^\perp}\) is invertible. Then \((h\cdot z)^2=1-z_\perp\cdot z_\perp\) bounds \(h\cdot z\) as well. In both cases this closed analytic subset is compact, hence finite by the maximum principle on irreducible components in complex affine space. This contradicts the arc. Consequently the set of the tested \(e\)'s has affine span of dimension at most two, and the circle finiteness gives a finite set.

Take any two real analytic exceptional arcs, with separate parameters. If the reverse kernel were nonzero at one pair on their product, an open subarc of the second would contribute infinitely many \(e\)'s to this finite set for the first. Therefore the kernel vanishes on every such product. Curve selection in the compact subanalytic \(E\) approximates every accumulation point by a nonconstant embedded analytic arc, including at singular or endpoint limits. Applying the preceding statement on two arcs and taking limits proves part 1 for \(F_B\); (1) gives it for \(F_A\). A member \(e\) of the finite set for \(\Gamma\) cannot be an accumulation point since every point inside \(\Gamma\) is itself in \(K\). The nonzero forward value \(F_B(d;d)\) follows from the optical identity below, so no two points of \(K\) are opposite.

The orthogonal covariance and translation law send an alignment at \(d\) to one at \(-d\) for the inverted templates. Interchanging the two templates replaces the relative translation by its negative and preserves existence. Under the invariance assumption \(E=-E\), so \(K=-K\). Part 1 forces \(K=\varnothing\), and compactness gives finiteness. When the second positioned body is \(h-A\), the isometry \(x\mapsto h-x\) actually interchanges the two bodies. The common scalar phase of the incident wave under this change of coordinates cancels in comparing their columns. Covariance under common rotations proves the last statement in part 2.

For part 3, on the compact parameter boxes the far kernels depend real analytically on each rotation, scale, direction and frequency, by orthogonal covariance, scaling and the analytic combined-layer inverse for the finitely many fixed templates at positive real frequencies. Use a fixed ball containing all the unshifted, rotated and scaled templates. All aligning shifts lie in the same compact cube by the observation-line estimate, independently of the positive frequency. The squared angular \(L^2\) discrepancy is real analytic in local coordinates on neighborhoods of the boxes. Taking its zero locus and projecting the bounded translations gives a globally subanalytic family of direction fibers. The uniform finite-fiber theorem in the restricted analytic structure gives a common bound for every finite fiber, even if other parameter values have infinite fibers. This follows also by cell decomposition over the parameter space, since a finite fiber contains only point cells. Part 2 gives precisely the finiteness required here.

Finally, for the FF4 convention the lossless scattering map \(I+i\beta F_C\), \(\beta=k/(8\pi^2)\), is unitary. Green's flux identity, or multiplying this operator by its adjoint and using continuity of the kernel, gives
\[
 F_C(e;d)-\overline{F_C(d;e)}
     =i\beta\int F_C(\theta;d)\overline{F_C(\theta;e)}\,dS(\theta).
                                                               \tag{2}
\]
For two real matching directions set \(p=a_d-a_e\). Substitute (1) in (2) for \(C=A\) and divide by \(e^{ik(d\cdot a_d-e\cdot a_e)}\). The resulting identity for \(F=F_B\) has left side \(e^{-ike\cdot p}F(e;d)-e^{-ikd\cdot p}\overline{F(d;e)}\) and right side \(i\beta\int e^{-ik\theta\cdot p}F(\theta;d)\overline{F(\theta;e)}\,dS\). Subtract the unmodulated (2) and differentiate at coincident parameters. Because the subtracted multipliers vanish there, only their derivatives enter. Using (2) on the diagonal gives the asserted moment orthogonality. Its component in direction \(d\) is the integral of \((1-d\cdot\theta)|F(\theta;d)|^2\), strictly positive by nonvanishing of the analytic column.

Identity (2) is holomorphic in its complex incident argument and antiholomorphic under conjugation of the paired incident argument. More explicitly its continuation with independent variables \(z,w\in Q\) reads
\[
 F_C(w;z)-\overline{F_C(\bar z;\bar w)}
 =i\beta\int F_C(\theta;z)\overline{F_C(\theta;\bar w)}\,dS.
\]
The real spheres determine each complex quadric by holomorphic uniqueness. Set \(w=\bar z\). Then \(F_C(\bar z;z)\) has strictly positive imaginary part for every \(z\). In (1) at \(\theta=\bar z\), take the arguments of the two forward amplitudes continuously in \((0,\pi)\). Their difference equals \(-2k\,\Im z\cdot\Im a\) modulo \(2\pi\); the integer is zero on the originating real arc and is constant on the connected continuation. This proves the strict bound. The vanishing of \(F_B(-w;z)\) continues separately in both variables on the product of any such continuation with itself. At \(w=-\bar z\) it would contradict the strict forward optical identity. This last conclusion uses the complex direction only for analytic continuation of the single-plane forward problem.

For the classical lossless scattering map and acoustic reciprocity see [D. Colton, *Inverse acoustic and electromagnetic scattering theory*, §§2–3](https://library.slmath.org/books/Book47/files/colton.pdf). The fixed-pair finite-direction argument is also found in [H. Liu, *Solving Schiffer’s problem in inverse scattering theory almost surely*, §2](https://arxiv.org/html/2408.10132v1).


# Supporting fixed-frequency theorem and comparison-domain proof

# A different unknown translation at each incident direction

## Statement

Fix \(k>0\). Let \(A,B\) be two original three-dimensional sound-soft solids, with connected material, connected complete smooth one-sided boundary and connected own exterior, of arbitrary topology. Define \(E\subset S^2\) by the following property: for \(d\in E\) there exists a real translation \(a(d)\) such that \(A\) and \(B+a(d)\) have identical complete complex far fields at the coefficient-one traveling plane \(e^{ikd\cdot x}\). The translation is allowed to depend arbitrarily on the incident direction.

Unless \(A\) is a translate of \(B\), the following conclusions hold.

* Every real algebraic curve of incident directions contains only finitely many members of \(E\). This includes every great or small circle. For fixed \(A,B,k\) the numbers of exceptional directions on all circles have a common finite upper bound. The whole set \(E\) is compact subanalytic of dimension at most one and has area zero.
* Every accumulation point \(d_0\) of \(E\) has zero monostatic amplitude \(F_B(-d_0;d_0)=F_A(-d_0;d_0)=0\). More precisely on every real-analytic embedded arc of exceptional directions one has \(F_B(-e;d)=F_A(-e;d)=0\) for **all pairs** of directions \(d,e\) in the arc. Thus if either template has only isolated monostatic zeros on the sphere, \(E\) is finite.
* For a countable list of templates in fixed orientations, a direction outside a countable subset of any prescribed incident circle distinguishes simultaneously all different bodies obtained by arbitrary unknown translations of those templates. Common translation-equivalent templates describe the same geometric class. Equivalently one may keep a single preassigned laboratory incidence and apply a common rotation of all the templates about any line whose direction is nonparallel to that incidence. At all but countably many angles the complete data distinguish all their translations.

If the templates are translates, there is exactly one aligning translation and it works at every direction. None of the assertions requires connectedness of the joint fluid. A finite exceptional set on each circle can still contain the initially prescribed direction for a given pair.

## Proof

Write \(F_C(\theta;d)\) in the convention \(e^{ikr}F_C/(4\pi r)\). The parameter equality to be studied is
\[
 F_A(\theta;d)=e^{ik(d-\theta)\cdot a}F_B(\theta;d),\qquad \theta\in S^2.
                                                               \tag{1}
\]
The complete far field of a fixed obstacle is holomorphic on \(Q\times Q\), \(Q=\{\xi\in\mathbb C^3:\xi\cdot\xi=1\}\). Indeed the incident exponential is holomorphic in \(d\) into every fixed smooth wall norm; the fixed exterior Dirichlet solver gives the total conormal \(q_d\) by a bounded linear map from sufficiently high incident norms; and \(F_C\) is its compact-wall Fourier integral against \(-e^{-ik\theta\cdot y}\). In particular for every fixed complex \(d\in Q\), this column is nonzero, since vanishing would by Rellich and the Dirichlet condition make the nowhere-zero complex incident exponential vanish on the wall. For both obstacles housed in \(B_R(0)\) one has
\[
    |F_C(\theta;d)|\le C_C(d)\exp(kR|\Im\theta|),\qquad \theta,d\in Q .
                                                               \tag{2}
\]
The exponential coefficient here is independent of the complex incident parameter. Uniqueness of the translation in (1) for fixed real \(d\) follows since a nonzero analytic column is nonzero on an observation patch, and constancy of \(e^{-ik\theta\cdot(a-a')}\) on that patch forces \(a=a'\).

**A uniform complex bound.** If at any fixed complex \(d\in Q\) identity (1) holds for some \(a\in\mathbb C^3\), then \(|a_j|\le\pi R\) for every Cartesian coordinate. To prove this, extend the observation identity to the connected complex quadric by holomorphic uniqueness on its maximally totally real sphere. Choose \(\theta_0\in S^2\) with \(F_B(\theta_0;d)\ne0\) and any orthonormal real tangent vectors \(u,v\) there. Put \(\eta=u+iv\), \(\theta=\theta_0+t\eta,\ t\in\mathbb C\). This is a line in \(Q\) and \(|\Im(t\eta)|=|t|\). The two entire functions \(g_C(t)=F_C(\theta_0+t\eta;d)\) satisfy \(g_A=e^{\mu+\lambda t}g_B\), \(\lambda=-ik\eta\cdot a\), and (2) holds for each. Consequently
\[
 \log|g_B(t)|\le kR|t|+C-\max(0,\Re(\lambda t)).
\]
The constant may depend on \(d,\theta_0,a\). The circle mean of the left side is at least \(\log|g_B(0)|\) by subharmonicity. The mean of the maximum on \(|t|=r\) is \(r|\lambda|/\pi\), so \(|\eta\cdot a|\le\pi R\) by letting \(r\to\infty\). The possible \(\theta_0\) are dense for each \(d\); approximating any frame by frames at these nonzeros gives the same bound for every \(u+iv\) with \(u,v\) real orthonormal. Applying it to \(e_i+i e_j\) and \(e_i-i e_j\) gives the desired bound. The argument controls complex translations even as the constants \(C_C(d)\) grow.

**An algebraic curve of directions.** It suffices to consider a nonconstant meromorphic direction map \(d:X\to Q\) off finitely many poles, where \(X\) is a connected compact Riemann surface with its real structure and the selected parameters on the real locus have real directions. For an algebraic curve in the real sphere, take complex projective closure and normalization, treating the finitely many components and exceptional singular values separately. Non-invariant complex components contribute only finitely many real intersection points. On components carrying real arcs the equation \(d\cdot d=1\) persists by analytic continuation.

Suppose infinitely many **distinct** selected directions admit translations. A sequence of associated parameters tends to some \(z_0\in X\); it is not a pole of a direction component, since the selected \(d\)'s are real unit vectors. For \(d(z_0)\) choose three real observation points and tangent vectors \((\theta_j,\tau_j)\) such that the vectors \(\tau_j\) form a real basis of \(\mathbb R^3\) and both kernels are nonzero at each \(\theta_j\). This is possible by the open dense nonzero sets and perturbing tangent frames spanning three-space. For all nearby matching parameters (1) gives the three equations
\[
 -ik\,\tau_j\cdot a
     =\frac{\partial_{\tau_j}F_A(\theta_j;d(z))}{F_A(\theta_j;d(z))}
       -\frac{\partial_{\tau_j}F_B(\theta_j;d(z))}{F_B(\theta_j;d(z))}.
                                                               \tag{3}
\]
These define a unique vector \(a(z)\) meromorphically on \(X\) minus the direction poles, initially holomorphic at \(z_0\). On removing the discrete denominator zero sets as well, the remaining Riemann surface is connected. For every fixed real \(\theta\), both sides of (1) with this \(a(z)\) are holomorphic there and coincide at the chosen sequence accumulating at \(z_0\); hence they coincide throughout. The complex bound just proved now bounds \(a(z)\) uniformly. All omitted denominator zeros at ordinary points are removable, and the resulting bounded function extends across the finitely many punctures of \(X\). On the compact surface each coordinate is constant. The common vector is real by the original matches. Thus **one fixed translation** works for infinitely many distinct real incident directions.

For two distinct fixed obstacles this is impossible by the comparison-room argument. Rellich identifies the two totals on the unbounded common exterior. Choose a nonempty bounded component of one own exterior excluding the closure of that unbounded region; at least one side has such a component when the regular open materials differ. The actual total restricts to a Dirichlet eigenfunction there at \(k^2\). The boundary traces and \(H^1_0\) property, including in the presence of hidden common fluid, are proved in the attached comparison argument. Totals for different plane directions restrict linearly independently: any zero combination continues in the connected own exterior, while a finite sum of distinct incident planes cannot decay at infinity by its expanding-ball mean square. The eigenspace is finite-dimensional. This proves the finite intersection assertion. The fixed-pair spectral argument is classical; here the locations initially vary independently with direction. [Liu, *Solving Schiffer’s problem in inverse scattering theory almost surely*, §2](https://arxiv.org/html/2408.10132v1)

**Real geometry of the exceptional set.** The squared \(L^2(S^2)\) norm of the difference in (1) is real analytic in \((d,a)\) on \(S^2\times\mathbb R^3\), by the holomorphic kernel, the compact observation set and local uniform convergence. All real shifts lie in the fixed cube from (2) and the complex bound. Its zero set within that cube is compact semianalytic in finitely many sphere charts, so its projection \(E\) is compact subanalytic. These sets on compact boxes are definable in the restricted-analytic structure. If \(E\) had dimension two it would contain an open patch of the sphere and hence infinitely many directions on a circle. The algebraic-curve result excludes this. To obtain the uniform circle count apply definable uniform finiteness to
\(\{(n,h,d):n,d\in S^2,\ -1\le h\le1,\ d\in E,\ n\cdot d=h\}\). Its direction fibers are finite by the result for circles; at the endpoint heights they have at most one member. Equivalently finite cell decomposition gives a uniform bound.

**Reciprocity on a putative exceptional arc.** On a small real-analytic embedded subarc write \(d(t)\) for its distinct directions. The unique translation is analytic there by (3), using a local choice of the three nonzero observation tests. Suppose the kernel \(F_B(-d(s);d(t))\) is not identically zero on the product of the arc with itself. By analyticity the same holds on every smaller open subarc, and its nonzero pairs are dense. Acoustic reciprocity for each fixed body reads \(F_C(-e;d)=F_C(-d;e)\). Hence (1) implies
\[
         (d(t)+d(s))\cdot(a(t)-a(s))\in (2\pi/k)\mathbb Z
\]
on that dense set and then everywhere. Continuity and the diagonal \(s=t\) make the quantity zero. If the directions lie in an affine plane they lie on a circle, already excluded. Otherwise on every open subarc \((1,d(t))\) spans \(\mathbb R^4\). Set \(x_t=(1,d(t))\) and \(y_t=(d(t)\cdot a(t),a(t))\). The identity says \(x_s\cdot y_t=x_t\cdot y_s\). Select four \(x_s\) forming a basis and prescribe their images \(y_s\). The resulting real linear map \(M\) is symmetric by the pairwise identities on the basis; pairing with those basis vectors gives \(y_t=Mx_t\) for all \(t\). In blocks,
\[
                a(t)=v+C d(t),\quad C=C^T,\qquad d(t)^TC d(t)=c
\]
for constants \(v,C,c\). If \(C\) is nonscalar, the sphere and this quadratic level meet in a proper real algebraic subset of dimension at most one. The algebraic-curve result again excludes the arc. If \(C=0\), the translation is fixed and the fixed-pair spectral argument applies.

The remaining case is \(C=\lambda I,\ \lambda\ne0\). Inside the complex affine quadric take the set of directions \(z\) satisfying (1) with \(a=v+\lambda z\), for all real observations. It is a closed complex analytic subset: it is the common zero set of holomorphic functions, locally analytic by the Noetherian property of holomorphic germs (equivalently intersect the finitely many local components successively). The complex bound makes \(|v_j+\lambda z_j|\le\pi R\), so the subset is compact. A compact analytic subset of a complex affine space has only finitely many points. Indeed each complex coordinate is constant on a compact irreducible component by the maximum principle, and local finiteness of the components and compactness then give finiteness. This precludes an arc. Alternatively on every positive-dimensional continuation component each coordinate would be a nonconstant bounded holomorphic coordinate attaining its maximum modulus. We have exhausted the cases under the supposition of a nonzero kernel on the product. It must vanish on the whole arc product, and the other body's kernel does too by (1).

At any accumulation point of the compact subanalytic set \(E\), real-analytic curve selection supplies a nonconstant analytic arc in \(E\) approaching that point. The just-proved vanishing and continuity give zero backscattering there. A one-dimensional compact subanalytic \(E\) that is infinite contains an arc, so isolated monostatic zeros for either template force \(E\) finite. For the countable library, use a countable union of the finite exceptional sets for pairs of templates not equivalent under translation. Within a translation class, the fixed-direction translation factor in (1) separates every two different locations. For the rotating-library formulation, pull both shapes back by the same rotation: the relative translation remains unrestricted, and the incidence traces a nonconstant circle. Thus the fixed laboratory frequency, unit plane and complete far field are retained.


# A single matched plane forces two-sided reciprocal mismatch on every angular aperture

## Statement

Let \(A\ne B\) be actual three-dimensional smooth sound-soft obstacles in the original CB class, with connected materials, entire smooth one-sided connected walls and connected own exteriors, any topology and possibly bounded common-fluid components. Fix \(k>0\) and a prescribed \(d\in S^2\). On \(Y=L^2(S^2,dS)\) write \(F_C\) for the true FF4 far-field operator, \(S_C=I+i\beta F_C\) for its unitary scattering operator (\(\beta=k/(8\pi^2)\)), and
\[
 D=F_B-F_A,\qquad (Rh)(\theta)=\overline{h(-\theta)}.
\]
Suppose just \(D\delta_d=0\), equality of the complete complex far fields of the unit plane at this one direction. No other incidence is assumed to match. Take \(m\) to be the Dirichlet multiplicity at \(k^2\) in any nonempty bounded component of an own exterior minus the closure of the unbounded common exterior. Such a component exists on at least one side.

1. For some \(1\le j\le m-1\), the finite angular measure \(\psi=S_A^j\delta_d=\delta_d+\text{smooth density}\) satisfies \(D^*\psi=0,\ D\psi\ne0\). Its reversed conjugate satisfies \(D R\psi=0,\ D^*R\psi\ne0\). One can interchange \(A,B\). For \(m=2\), \(j=1\) and \(\psi=\delta_d+i\beta F_A(\cdot;d)\,dS\) uses just the originally measured column.
2. Given **any** input aperture \(I\) of positive surface area, there are ordinary \(L^2\) densities \(h_n\) supported there with \(D^*h_n\to0\) and \(Dh_n\to D\psi\ne0\) in \(L^2(S^2)\). There is a second sequence on the same \(I\) for which \(Dh_n\to0\) and \(D^*h_n\) converges to a nonzero analytic pattern. On any positive-area output aperture a nonzero limiting pattern stays nonzero in restricted norm. Thus neither response can be uniformly bounded by a constant times the other, even with arbitrary positive-area apertures chosen separately. Globally the actual Hilbert-space ranges \(\operatorname{Ran}D\) and \(\operatorname{Ran}D^*\) are incomparable. No uniform bound on the incident powers of these sequences is asserted.
3. On **every** positive-area aperture \(I\), the numerical range of the compression \(D_I=\mathbf1_I D|_{L^2(I)}\) contains an open disk centered at zero. Thus for every real \(\alpha\), the real quadratic form \(\operatorname{Re}(e^{i\alpha}\langle h,Dh\rangle)\) has strictly positive and strictly negative values on \(L^2(I)\). In particular an operator-normal difference, one of the two Hilbert-space range inclusions, or a single semidefinite such form on one positive-area aperture suffices to exclude a distinct pair matching any one prescribed plane. In the range test and the aperture sign test the comparison is a property of the two candidate forward problems.

Conclusions 1–3, with \(\psi=S_A^j\mu\), hold also when the matching incidence is \(\mu=a\delta_d+h\,dS\), \(a\ne0\), \(h\) smooth; the formula involving the uncorrected measured column in the \(m=2\) case is for \(\mu=\delta_d\). This extension specifies one limitation of these necessary conditions for the original problem.

## Proof

We use inner products conjugate-linear in the first slot. The standard acoustic flux identity gives unitary \(S_A,S_B\), and reciprocity gives \(D^*=R D R\), \(S_C^*=R S_C R\). In the FF4 normalization the scattered coefficient is \(F_Ch/(4\pi)\) and the outgoing spherical coefficient of a Herglotz density is \(2\pi h/(ik)\); the flux normalization is precisely \(\beta\) above. These angular kernel identities act on finite measures by duality since \(F_C\) and its adjoint are smoothing.

We give the needed fixed-pair and single-body arguments. Let \(\mathcal N\) denote the complex space of matching finite incident measures. If \(E\) is the unbounded common fluid, actual matching totals coincide on \(E\) by Rellich. After interchanging indices, regular openness of the distinct bodies supplies a ball in one material outside the closure of the other, and hence a nonempty component \(W\) as in the statement. If \(W\) is on side \(C\), the true field \(U_C\) vanishes on \(\partial W\): it vanishes on its own wall, and at a point in \(G_C\cap\partial W\) it vanishes by continuation from \(E\) and the other complete wall. Indeed such a point lies on \(\partial E\), and any connected neighborhood contained in the open common fluid and meeting \(E\) would lie in \(E\). Truncating the real and imaginary parts away from zero gives compactly supported \(H^1\) approximations on \(W\); regularity up to the true smooth wall and the Sobolev chain rule give convergence to the actual restriction in \(H^1_0(W)\). The restriction is a Dirichlet \(k^2\) eigenfunction. If zero, continuation in \(G_C\) makes the whole incident wave outgoing outside a ball; an entire outgoing Helmholtz field is zero by flux and Rellich. Fourier uniqueness on finite angular measures gives zero incidence. Thus \(\dim_{\mathbb C}\mathcal N\le m\) even with hidden common fluid.

For an individual body a wave with one nonzero angular atom and a smooth angular density cannot have identically zero scattering. We recall the underlying complete-wall argument. For
\[
 u(x)=a e^{ikd\cdot x}+\int_{S^2}h(\omega)e^{ik\omega\cdot x}\,dS,\qquad a\ne0 ,
\]
suppose \(u=0\) on the complete boundary of a bounded nonempty open material. Write \(x=b+(s+it)d\), \(b\perp d\) real. As \(t\to-\infty\), the integral divided by the plane factor tends to zero uniformly in \(b,s\): take absolute values inside the integral and use \(e^{kt(1-\omega\cdot d)}\) and dominated convergence. Thus \(u\) has no zeros there. Apply the same argument reflected by holomorphic conjugation \(u^\#(z)=\overline{u(\bar z)}\) to exclude *common* zeros for \(t\to+\infty\). For bounded \(t\) and \(|b+sd|\to\infty\), the smooth angular integrals decay uniformly by the usual sphere Fourier decay, uniformly for the compact family of weighted smooth densities in \(t\). Common zeros above real \(b\) therefore stay in a compact set. Choose a transverse real affine line in \(d^\perp\) passing through the projection of an interior ball. For \(b\) on this line each fiber of common complex longitudinal zeros is finite, since an entire nonidentically-zero \(u(b+\cdot\, d)\) has isolated zeros. The set of real bases supporting common zeros is locally real analytic: around the finitely many common roots use small disjoint disks, Weierstrass preparation in the longitudinal variable, and the holomorphic resultant of the two prepared functions. Both functions are nonidentically zero on each such fiber by the preceding end bounds. Compactness excludes additional roots for nearby real bases. A finite union of the local zero sets is analytic. This projected set is bounded and closed, so it cannot contain an interval (in one real variable, an analytic subset with an interval is the whole connected line). But every longitudinal real line over an interval through the interior ball meets the complete wall. This contradiction proves the one-atom claim.

Let \(S=S_A\), \(F=F_A\) and \(h_0=\mu\) for either allowed matching incidence. The vectors \(h_j=S^j\mu\), \(j=0,1,\ldots\), are complex linearly independent. Otherwise their finite span up to a first dependence contains all subsequent iterates and is \(S\)-invariant. The smooth vector \(F\mu\) would lie in a finite cyclic subspace of the compact normal \(F\) (indeed the nonnegative powers of \(F\) follow from \(S=I+i\beta F\)). It is orthogonal to \(\ker F^*\), by distributional pairing. It is nonzero by the complete-wall argument. The compact normal spectral theorem expresses it as a sum of finitely many nonzero-eigenvalue components, whose eigenvectors are smooth. Dividing those components by the eigenvalues gives a smooth \(g\) with \(F\mu=Fg\), again contradicting the one-atom claim applied to \(\mu-g\,dS\).

The measure \(R S_A\mu=R S_B\mu\) also lies in \(\mathcal N\), since applying either \(S_C\) to it gives \(R\mu\). It has its sole atom at \(-d\), independent of any combination of the \(h_j\), whose singular parts are multiples of \(\delta_d\). Hence \(h_0,\ldots,h_{m-1}\) cannot all belong to \(\mathcal N\). At the first exit \(1\le j\le m-1\), \(h_j=S_A h_{j-1}=S_B h_{j-1}\) and \(D h_j\ne0\). Applying \(S_A^*,S_B^*\) gives \(D^*h_j=0\). Reversal gives the other two claims.

**Limited-aperture illumination.** Consider the bounded map \(h\mapsto (Dh,D^*h)\) from \(L^2(I)\) to \(Y\oplus Y\), using zero extension. A vector \((v,w)\) orthogonal to its range satisfies \(D^*v+Dw=0\) on \(I\) almost everywhere. Both terms are real analytic on the angular sphere; hence their sum vanishes globally by positivity of the aperture measure. Pairing the identity with any finite measure shows that \((D\psi,D^*\psi)\), and likewise the pair from \(R\psi\), lie in the closure of that range. This proves the asserted sequences on the whole output sphere. For an open input aperture one can in addition take smooth densities compactly supported there by ordinary \(L^2\) approximation. A nonzero analytic limiting output cannot vanish on a positive-area subset. A bounded range factorization \(\operatorname{Ran}D^*\subset\operatorname{Ran}D\) would give \(D^*=DC\) with \(C\) bounded by the Douglas range theorem, hence \(\|Dh\|\le\|C\|\|D^*h\|\); the opposite inclusion gives the reversed inequality. The constructed sequences rule out both. A direct proof of the factorization from inclusion takes the unique preimage orthogonal to \(\ker D\) of each \(D^*h\) and applies the closed graph theorem.

**Signs of the Hermitian parts.** For a fixed phase let \(H_\alpha=\operatorname{Re}(e^{i\alpha}D)\). On finite measures its sesquilinear form is well defined using the smooth kernel. With \(u=\psi\),
\[
 \langle u,H_\alpha u\rangle=0,\qquad
 v=H_\alpha u=\tfrac12 e^{i\alpha}D u\ne0,\qquad
 \langle v,H_\alpha u\rangle=\|v\|^2>0 .
\]
The two-by-two Hermitian form on \(u,v\) is indefinite (its determinant is strictly negative). Mollifying the atom in \(u\) preserves that property for sufficiently fine mollification by continuity of the kernel and bounded total variation. Hence \(H_\alpha\) has both signs on \(Y\).

We need the same result on every aperture with the **input and output tested by the same density**. Put \(H=H_\alpha\). Every element of \(\operatorname{Ran}|H|^{1/2}\) is real analytic. Here is a justification that avoids assuming this regularity of an arbitrary abstract square root. For a unit \(h\in Y\), the physical wall conormals for incidence \(h\) have uniformly bounded \(L^1\) norms on both fixed walls by elliptic regularity and the exterior Dirichlet estimate. The measured output of \(D\) is the sum of their signed surface Fourier transforms. In any enclosing ball, the plane expansion and the fixed-argument bound for \(j_l\) give
\[
 |\langle Y_{lm}, D h\rangle|
       \le C(1+l)^c B^l/(2l+1)!! ,
\]
uniformly in \(m,h\), for fixed finite \(B,C,c\). This follows directly from the spherical-harmonic plane coefficient \(4\pi(-i)^l j_l(k|x|)\overline{Y_{lm}(\widehat x)}\) up to conjugation and \(\sup|Y_{lm}|\le \sqrt{(2l+1)/(4\pi)}\). Reciprocity gives the same bound for \(D^*\) since \(R\) preserves the harmonic degree with conjugated orders. It therefore holds for \(H\) and for \( |H|=H\,\operatorname{sgn}H\). Thus \(\||H|^{1/2}Y_{lm}\|^2=\langle Y_{lm},|H|Y_{lm}\rangle\) obeys this bound. The coefficients of each \(|H|^{1/2}g\) consequently decay at least as fast as its square root, uniformly in \(m\). This implies even entire extension to the complex unit quadric: on any compact subset the continued harmonics grow at most exponentially in \(l\), by the complexified addition theorem \(\sum_m|Y_{lm}(\zeta)|^2=(2l+1)P_l(\zeta\cdot\bar\zeta)/(4\pi)\).

If \(g\) is orthogonal to \(|H|^{1/2}L^2(I)\), then \(|H|^{1/2}g\) vanishes almost everywhere on \(I\) and hence globally by this analyticity. Therefore
\[
 \overline{|H|^{1/2}L^2(I)}=\overline{\operatorname{Ran}|H|^{1/2}} .
\]
The sign of the quadratic value is that of \(\langle |H|^{1/2}h,(\operatorname{sgn}H)|H|^{1/2}h\rangle\). By the density just proved, each strict global sign is attained on \(L^2(I)\). This holds for every phase. The numerical range of \(D_I\), using unit vectors, is convex by Toeplitz–Hausdorff. If its closure failed to contain zero in its interior, planar separation would leave some rotated real part semidefinite. A convex subset of the plane contains the interior of its closure when that interior is nonempty. This proves the disk assertion and the aperture sign exclusion. Finally a normal \(D\) satisfies \(\|Dh\|=\|D^*h\|\) identically, already ruled out.

## Scope

The preceding repository argument on the physical commutator \([F_A,F_B]\) established independence of the iterates and that at least one commutator value is nonzero. The new conclusions concern the difference \(F_B-F_A\): incomparability of its two ranges, failure of reciprocal response bounds under arbitrary restricted illuminations, and both signs of every Hermitian part on every common aperture. Matching the prescribed column supplies these restrictions without assuming agreement at any second input. The existence or impossibility of a distinct unrestricted pair at the uncorrected plane remains the original question.

