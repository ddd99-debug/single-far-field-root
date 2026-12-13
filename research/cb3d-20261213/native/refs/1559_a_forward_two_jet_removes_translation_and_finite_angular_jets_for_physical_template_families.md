# Removing an arbitrary translation with the forward two-jet

## Statement

At any real \(k>0\) and unit incidence \(d\), let \(F=F_D(k,\cdot;d)\) be the complete complex FF4 column of an original sound-soft obstacle. With the sphere gradient and Laplacian in the *observation* variable define the real vector
\[
 c(F)=\Re\left\{\frac{i}{k}\nabla_S\log F(d)
              +\frac{1}{2ik}d\,\Delta_S\log F(d)\right\}.
                                                               \tag{1}
\]
The forward value is always nonzero. The derivatives in (1) are independent of a local branch of the logarithm. For every real translation \(a\), \(c(F_{D+a})=c(F_D)+a\). Consequently
\[
              F^\circ(\theta)=e^{-ik(d-\theta)\cdot c(F)}F(\theta)
\]
is the column of the translated physical obstacle \(D-c(F)\). Two original columns arise from patterns differing by a translation factor exactly when their normalized patterns agree; in that case the unique shift that aligns the second pattern with the first is \(c(F_1)-c(F_2)\). This conclusion concerns the measured patterns even when the geometric uniqueness problem for a given pattern is open. For a sufficiently large fixed housing ball the vectors \(c(F)\) of genuine bodies in that ball are dense in all of \(\mathbb R^3\).

There is a finite-data statement for physical template families. Fix a finite list of original templates with any allowed topology, a compact positive frequency interval and a compact positive interval of scales. Each of two candidates may have any orientation in \(O(3)\), any scale in its interval and **any translation in space**. Both are tested at the same \(k,d\) while \(d\) may range over the entire sphere. The following constants depend only on the compact parameters and templates. Let
\[
   \delta=\inf_{a\in\mathbb R^3}\|F_1-e^{ik(d-\cdot)\cdot a}F_2\|_2,
                      \qquad h=F_1^\circ-F_2^\circ .
\]
There are \(M<\infty\) and \(C<\infty\) such that, uniformly at every observation point \(\omega\),
\[
 \delta\ \le\ \|h\|_2\ \le C\delta,\qquad
 C^{-1}\|h\|_2
 \ \le\ \max_{0\le j\le M}|\nabla_S^j h(\omega)|
 \ \le C\|h\|_2.                                                 \tag{2}
\]
Furthermore whenever a proposed shift \(a\) gives sufficiently small norm residual \(\epsilon\), then
\[
                 |a-(c(F_1)-c(F_2))|\le C\epsilon .
\]
In particular the raw forward angular derivatives through some fixed finite order determine complete-column equality for every pair in this family, with unbounded locations. Equality of those derivatives includes equality of (1); comparing their normalized derivatives at the same forward direction then tests the whole column. The constants do not require geometric identifiability within the template family.

## Proof

The optical identity \(\Im F(d)=k\|F\|_2^2/(16\pi^2)>0\) follows from energy conservation and the nonzero scattered pattern of a nonempty original obstacle. The shift factor is \(e^{ik(d-\theta)\cdot a}\), and at \(\theta=d\)
\[
 \nabla_S\bigl(-ik\theta\cdot a\bigr)=-ik(I-dd^T)a,\qquad
 \Delta_S\bigl(-ik\theta\cdot a\bigr)=2ik\,d\cdot a .
\]
This gives the claimed translation law and the normalization. For another expression, use the normalized complex wall measure
\(d\mu(y)=-e^{-ikd\cdot y}q_d(y)dS_y/F(d)\), of total mass one, in the material-outward conormal convention. Its first moment is \(m=\int y\,d\mu\). Direct differentiation gives the complex vector within the real part of (1) as
\[
 m+\frac{ik}{2}d\left(\int |P_dy|^2\,d\mu-(P_dm)\cdot(P_dm)\right),
 \qquad P_d=I-dd^T ,
\]
where the second dot product is bilinear. For the density assertion fix any one genuine column \(F_*\). Its arbitrary translates are smooth exact optical patterns, with vectors \(c(F_*)+a\) covering \(\mathbb R^3\). The protected three-room realization theorem reproduced in the accompanying source approximates each of these patterns in \(C^2\) by genuine original obstacles inside the same sufficiently large ball at the same input, without any bound on the desired translation. The forward value in each target is nonzero, so (1) is continuous at it in \(C^2\). This proves density of the directly observed vector in that fixed housing.

**Analytic families of angular differences.** We need the following fact. Let \(p\) range in a compact globally subanalytic parameter domain (a finite union of chart pieces suffices). Let \(f(p,\theta)\) be real analytic in real parameters and angular coordinates on a neighborhood, holomorphic in the complex observation variables on \(Q=\{\zeta\in\mathbb C^3:\zeta\cdot\zeta=1\}\), jointly locally real analytic also when the observation is complex. All physical families used below have these properties. For each compact coordinate box of complex observations one has
\[
                   \sup_\zeta |f(p,\zeta)|\le C_{\rm box}
                                         \|f(p,\cdot)\|_{L^2(S^2)} .
                                                               \tag{3}
\]
Indeed the squared angular norm is real analytic on a parameter neighborhood by integration on the fixed compact real sphere; the local real analytic extensions are uniform on a finite cover. If (3) failed, compactness and subanalytic curve selection applied to the graph of
\(\|f(p,\cdot)\|_2^2/|f(p,\zeta)|^2\) on the set of nonzero denominator would give a real analytic arc \((p(t),\zeta(t))\) at a limit point along which the quotient tends to zero. Along this arc expand \(f(p(t),\theta)\) in \(t\). There is a first coefficient not identically zero on the real sphere, of some finite order \(j\). Otherwise joint analyticity on a finite cover gives identical vanishing for small \(t\) on the sphere and thus on all \(Q\), contradicting the nonzero denominator. The angular \(L^2\) norm has leading size \(t^j\) times the positive norm of that coefficient, by uniform Taylor expansion. All lower coefficients vanish on all of connected \(Q\), by holomorphic uniqueness on the sphere. Local uniform expansion about the limiting complex observation therefore gives \(f(p(t),\zeta(t))=O(t^j)\). This contradicts the quotient limit and proves (3). The values \(\zeta(t)\) are permitted to vary. Standard real-analytic curve selection permits an analytic parametrization through the limiting endpoint.

The nonzero functions divided by their sphere \(L^2\) norms form a locally bounded holomorphic family on \(Q\) by (3), and thus a normal family. Every locally uniform subsequential limit has \(L^2\) norm one on the real sphere, is holomorphic on \(Q\), and is nonzero. All sphere derivatives of each fixed order are uniformly bounded by Cauchy estimates in finite coordinate covers. There are also a finite \(M\) and a uniform positive lower bound for the maximum of the derivatives of orders \(0,\ldots,M\) at **every** real sphere point. Otherwise one could find normalized functions and points for which the maximum through order \(j\) tends to zero as \(j\to\infty\). Pass to converging points and a normal subsequence. All real tangential derivatives of the limit vanish at the limiting point; real analyticity and connectedness force its restriction to be zero, contradicting norm one. The covariant derivative norm in (2) can use the ordinary round metric. This proves the two finite-jet bounds for any such compactly parametrized angular family.

For canonical representatives without translations, the columns of all templates under the stated rotations, scales, \(k,d\) are a finite union of such real-analytic families. This follows from the exact scaling \(sF_D(sk,O^T\theta;O^Td)\), real frequencies in a positive compact interval, the bounded combined-layer inverse locally in frequency, and entire dependence in the complex angular variables. The vectors in (1) depend real analytically on the real parameters because the forward values stay nonzero. They stay bounded and the forward moduli have a uniform positive minimum. Multiplication by the indicated normalization phases preserves the required analytic properties even for complex observations. The family of differences between two normalized representatives is therefore compactly parametrized in the required sense. The lemma proves the jet inequalities in (2) and applies to all translated bodies since their normalized representatives are unchanged.

**Comparison to the unknown-location residual.** Reduce both candidates separately to their representatives with the template origins placed at zero. This only relabels the relative shift; it preserves \(\delta\), \(\|h\|_2\) and the error in the predicted relative shift. For the compact family now considered, all sufficiently small residuals are attained only at bounded candidate shifts, uniformly. At unbounded shifts the cross inner products tend to zero uniformly by compactness of the unshifted angular columns, \(k\) bounded above and bounded away from zero, and the sphere Riemann–Lebesgue argument. The individual norms have positive minima. On the resulting compact parameter set, apply (3) and Cauchy estimates to the raw difference between the first representative and the second representative multiplied by the proposed shift factor. Its derivatives through order two on the real sphere are bounded by a constant times the residual \(\epsilon\). All individual two-jets are bounded, and their forward moduli stay uniformly away from zero; formula (1), using \(\partial F/F\) and its first derivative, is Lipschitz on this set of jets. Thus the norm of the difference of their vectors (1) is at most \(C\epsilon\). The shift covariance proves the claimed error bound, and lifting back to unbounded locations preserves it exactly.

Using the shift given by the difference of the two vectors instead of the proposed shift changes the \(L^2\) discrepancy by at most \(2k\|F_2\|_2 C\epsilon\), by the real phase factor. Its residual norm is exactly \(\|h\|_2\). Taking a minimizing sequence establishes the upper comparison to \(\delta\) for small \(\delta\); for larger \(\delta\) uniform boundedness of both columns suffices. The lower comparison is the definition of the infimum. If raw forward jets through order \(\max(2,M)\) agree, formula (1) gives identical vectors, and the normalized jets through order \(M\) agree by the product rule. The lower jet bound gives identical normalized patterns, hence identical raw columns with this common vector. The converse follows by differentiation. This treats location and full-column equality throughout the specified family at the single common experiment.
