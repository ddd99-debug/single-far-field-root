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
