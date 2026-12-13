# A grazing forward bound for all passive planar limits and finite focal-collapse exceptions

Fix a three-dimensional original sound-soft obstacle experiment, with coefficient-one plane \(p=e^{ikd\cdot x}\) and far-field convention \(s=e^{ik|x|}F(\widehat x)/(4\pi|x|)+O(|x|^{-2})\). Let \(P\) be a plane with unit normal \(n\). Suppose a sequence of smooth original Dirichlet obstacles in a bounded housing converges in Hausdorff distance to a compact subset of the union of a planar disk of radius \(R\) in \(P\) and a set of zero Newtonian capacity. Suppose their complete far fields converge in \(L^2(S^2)\) to \(F\), with experimental parameters tending to \(k>0,d\). Then
\[
 \begin{split}
    |F(d)|&\le C\bigl(kR^2|d\cdot n|+\sqrt{k}\,R^{3/2}+R\bigr),\\
    \|F\|_{L^2(S^2)}^2
       &\le C'\bigl(R^2|d\cdot n|+R^{3/2}/\sqrt{k}+R/k\bigr).          \tag{1}
 \end{split}
\]
Here \(C,C'\) are universal constants fixed by a single smooth unit-disk cutoff. The limiting obstacle profile, its capacity distribution, and the polar part do not enter these constants. The limiting far field has a canonical analytic representative, used in the point evaluation in (1).

For fixed tangent \(d\), every such limit with bounded \(R\) has \(\|F\|_2=O(k^{-1/4})\) at high frequency. Let \(E\) be any fixed smooth strictly convex sound-soft reference with positive Gaussian curvature. There is \(k_*(E,d,R)<\infty\) above which its actual data stay at uniformly positive \(L^2\) distance from all these planar limits. This also holds for a sequence of plane normals with \(d\cdot n\to0\). In particular, for a fixed triaxial or oblate ellipsoid and a fixed direction tangent to its positive-area focal disk, the set of \(k>0\) permitting the passive focal collapse considered in [the focal-current theorem](ellipsoid-focus-current-and-passive-collapse.md) is **finite**.

## Energy inherited from the original Dirichlet walls

Use the zero extensions of the true total waves \(U_j\) in each own material. The boundedness and compactness argument in [the focal-current proof](ellipsoid-focus-current-and-passive-collapse.md) applies to any prescribed far-field limit here. The compact limiting set has zero volume and connected complement; away from the planar disk a relatively closed polar set can be bypassed by paths. The enclosing spherical radiation condition supplies the uniform local \(H^1\) bound by the normalized-field contradiction given there. Thus, after extraction, \(U_j\rightharpoonup W\) locally in \(H^1\) and \(U_j\to W\) locally in \(L^2\). The field is the free exterior wave with far field \(F\), is an outgoing perturbation of \(p\), and solves the Helmholtz equation off the limiting compact set.

Write \(q_0=(\Delta+k^2)W\), a compactly supported \(H^{-1}\) distribution. Away from the planar disk it is supported by a relatively closed polar set, so it is zero there. Indeed tests supported off a capacity-zero set are dense in the local \(H^1_0\) space by the capacity-cutoff definition. Thus \(q_0\) is supported on the planar disk. It has the form \(g\delta_P\) with compact \(g\in H^{-1/2}(\mathbb R^2)\). To verify the order, use the expansion of a compact plane-supported distribution into finitely many normal delta derivatives. Its full Fourier transform is a polynomial in the normal frequency \(\zeta\) with entire tangential coefficients. The \(H^{-1}\) condition, integrated with weight \((1+|\xi|^2+\zeta^2)^{-1}\), excludes every positive normal degree. The remaining integral in \(\zeta\) is a constant times \((1+|\xi|^2)^{-1/2}\).

For any nonnegative real smooth compact cutoff \(\eta\), the true variational equation tested against \(\eta U_j\) gives
\[
    \int \eta(|\nabla U_j|^2-k_j^2|U_j|^2)
            +\int \overline{U_j}\nabla U_j\cdot\nabla\eta=0 .
\]
Strong \(L^2\) and weak gradient convergence pass the last term, including its imaginary part. The nonnegative weighted gradient norm is lower semicontinuous. Take \(\eta=1\) near the planar disk and use the \(H^{-1},H^1\) distribution pairing. With \(w=W|_P\) we obtain
\[
                \operatorname{Re}\langle g,\bar w\rangle\ge0,\qquad
                \operatorname{Im}\langle g,\bar w\rangle=0 .             \tag{2}
\]
The compact support of \(g\) permits the local trace in this notation. In particular (2) uses the sign inherited from actual passive Dirichlet materials as well as conservation of current. It requires no description of limiting perforations or a choice of an effective boundary coefficient.

## The two angular spectrum integrals

Translate the origin to the disk center and renormalize the unit incident phase accordingly; the forward far field and the norm in (1) are unchanged. Let \(\xi\in P\cong\mathbb R^2\), \(d_T=d-(d\cdot n)n\), and denote by hats the two-dimensional Fourier transform with kernel \(e^{-i\xi\cdot y}\). The sign convention \((\Delta+k^2)\Phi^+=-\delta\) gives
\[
      W=p-\Phi^+*(g\delta_P),\qquad
      w=e^{ikd_T\cdot y}-Sg,\qquad F(\theta)=-\widehat g(k\theta_T).
\]
The trace \(S\) of the outgoing single layer has tangential Fourier multiplier \(i/(2\gamma)\), where \(\gamma=\sqrt{k^2-|\xi|^2}\) is positive on the propagating disk and has positive imaginary part outside. This is the outgoing solution of the one-dimensional transformed equation in the normal variable, with derivative jump \(-1\). Define
\[
   T=(2\pi)^{-2}\!\int_{|\xi|<k}
          \frac{|\widehat g(\xi)|^2}{2\sqrt{k^2-|\xi|^2}}\,d\xi,\qquad
   E=(2\pi)^{-2}\!\int_{|\xi|>k}
          \frac{|\widehat g(\xi)|^2}{2\sqrt{|\xi|^2-k^2}}\,d\xi .         \tag{3}
\]
Both are finite. At the circle the transform of a compact distribution is smooth and the inverse square-root weight is locally integrable. At infinity use \(g\in H^{-1/2}\). The identity \(\int\bar g\,Sg=E+iT\), interpreted in the compact Sobolev pairing, follows first for a smooth compact density by limiting absorption and Fourier transformation. For general compact \(g\), smooth it in the plane by an approximate identity on a fixed compact neighborhood. It converges in \(H^{-1/2}\), and the cut-off single layer is continuous from \(H^{-1/2}\) to \(H^{1/2}\) (its high-frequency multiplier is of order \(-1\) and its compact frequency part gives a smooth kernel locally). Dominated convergence in (3) gives the same identity.

Set \(A=\widehat g(kd_T)=-F(d)\). Then (2) reads
\[
                   E\le\operatorname{Re} A,\qquad
                   T=-\operatorname{Im} A,\qquad
                   E+T\le\sqrt2\,|A| .                                  \tag{4}
\]
In particular the propagating integral alone would omit the positive evanescent term required below. Choose a real \(\chi_R\in C_c^\infty(P)\) equal to one near the disk and set \(h=\chi_R e^{ikd_T\cdot y}\). Weighted Cauchy–Schwarz in the full Fourier plane gives
\[
       |A|^2\le (E+T)B,\qquad
       B=2(2\pi)^{-2}\int_{\mathbb R^2}
                     |k^2-|\xi|^2|^{1/2}
                     |\widehat{\chi_R}(\xi-kd_T)|^2\,d\xi.              \tag{5}
\]
Thus \(|A|\le\sqrt2 B\), also when \(A=0\). For \(\xi=kd_T+\zeta\) the square-root weight is at most
\[
                      k|d\cdot n|+\sqrt{2k}\,|\zeta|^{1/2}+|\zeta|.
\]
Using \(\chi_R(y)=\chi(y/R)\) for one fixed unit-disk cutoff, the integrals of \(|\zeta|^\alpha|\widehat{\chi_R}|^2\) scale by \(R^{2-\alpha}\). Equations (4)–(5) prove the first inequality in (1).

Projection of the two hemispheres onto the frequency disk yields the exact normalization \(T=k\|F\|_2^2/(16\pi^2)\). In fact each hemisphere has \(d\omega=d\xi/(k\sqrt{k^2-|\xi|^2})\) and \(F=-\widehat g(k\theta_T)\). This identity and (4) give the second inequality. It also shows explicitly why permitting an \(L^2\) limit of far fields is sufficient for the result.

## Consequences for genuine convex bodies

At each fixed nonforward direction \(\theta\), Majda's specular asymptotic for the designated smooth strictly convex body implies \(|F_E(\theta;k,d)|\to a_E(\theta)>0\). On any compact nonforward patch with nonempty interior, \(a_E\) is continuous and positive. Fatou's lemma, applied on that patch to an arbitrary sequence \(k\to\infty\), gives \(\liminf_{k\to\infty}\|F_E\|_2>0\). This and (1) yield the claimed uniformly positive separation by the triangle inequality. [A. Majda, *The inverse problem for convex bodies*, Theorem 1](https://doi.org/10.1073/pnas.73.5.1377)

For the focal disk of an ellipsoid choose \(R=f_1\), its largest semiaxis. At each fixed tangent \(d\), the focal-current theorem already confines possible passive collapses to the zeros of a real analytic scalar in frequency with a nonzero derivative at zero. These zeros are discrete and miss an interval to the right of zero. The high-frequency separation just proved puts the surviving set in a compact interval, hence makes it finite. This statement does not bound the full set of frequencies with pointwise vanishing focal current, which uses only the imaginary equality in (2). The absence of every exceptional frequency and the unrestricted original one-plane obstacle conjecture remain open.
