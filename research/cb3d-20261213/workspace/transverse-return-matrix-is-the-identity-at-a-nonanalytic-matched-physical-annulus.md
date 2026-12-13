# A return matrix forced to be the identity on a nonanalytic physical annulus

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix arbitrary \(k>0,d\in S^2\). Suppose an annulus on a true wall has a smooth field \(v\) satisfying the matching assumptions in the appendix, locally with finitely many contact charts. In particular the chosen simple first ruling roots satisfy
\[
            p=G_\lambda/F_\lambda=\rho=\bar a/a,\qquad
            a=\partial_n U\ne0,\qquad \partial_\theta p\ne0
\]
along this field. Both \(p=\rho\) and the angular derivative condition hold on open patches. Roots and determinations may differ among charts. Assume the annulus is smoothly foliated by circles perpendicular to \(v\), with a smooth transverse interval label. There is no symmetry, analyticity or common-zero condition on these data beyond the stated hypotheses. We give an intrinsic test in the sense that it can be carried out with any of the chart choices and normalizations described below.

Use a central leaf, parametrized by normalized arclength \(u\) modulo \(2\pi\), writing \(Y(u)\) for the curve and \(L(u)\) for the two-column frame consisting of its wall normal and its chosen \(v\). These are analytic by the appendix. In a smaller annulus fix coordinates
\[
            X_0(u,r)=Y(u)+L(u)g(u,r),\qquad g_2(0,r)=r,\qquad
            g(u,0)=0,\qquad v\cdot dX_0=c\,dr,\quad c>0.             \tag{1}
\]
Here \(r\) labels the leaves. The coordinates exist by the tubular coordinate theorem, since the angular tubular projection is a diffeomorphism on the central leaf and on sufficiently close leaves, and the \(v\)-component on the transversal \(u=0\) has nonzero derivative in any regular leaf label. All differentiations below keep the original \(Y,L\) fixed.

Use the following linear calculation on this one wall.

* Vary \(X_0\) by \(L h\), \(h=(h_1,h_2)^t\) real, using the residual \(B=p_X-\rho_X\) of the appendix at the fixed coordinate covector \(dr\) in each chart. Regard each residual as its two real entries. By (2)–(3) of the appendix the coefficient of \(h_u\) in this derivative is a real invertible matrix \(D_i\), shrinking the annulus as needed. Multiply the derivative by \(D_i^{-1}\) and sum with any smooth real partition of unity subordinate to the charts. Denote the result by
\[
                            h_u+P h.                                \tag{2}
\]
Only the order-zero part \(P\) is used in the next calculation. The normalization matrices and partition are fixed at the base.
* Complexify this **real two-component** operator linearly and compute the two columns of
\[
          M(u,r)b=\lim_{N\to+\infty}e^{-i N r}
                      P\big(e^{i N r}\chi(r)b\big)(u,r),            \tag{3}
\]
where \(b\) is a constant column and \(\chi\) is a smooth cutoff equal to one on a neighborhood of the central leaf and supported in the annulus. Use the formula there on a smaller neighborhood. This limit exists, is smooth, and is independent of the cutoff. In particular this is a calculation using the locally determined operator on boundary data, with no new physical incidence.
* Solve the complex two-by-two equation
\[
         T'(u)=-M(u,0)T(u),\qquad T(0)=I_2 .
\]

Then
\[
 \boxed{\quad\text{if the wall is not real analytic near some point of the central leaf, }
                        \quad T(2\pi)=I_2.\quad}                    \tag{4}
\]
One fixed vector of this return matrix is automatic by relabeling. The conclusion requires both columns of the identity, including when the return matrix could have a nontrivial Jordan block. The implication holds for **every** allowed normalization in (2). This result does not assert the existence of a foliated annulus in general or that the return matrix is never the identity.

## Proof

### 1. Linearization and analytic dependence

Write \(I\) for a short transverse interval about zero and \(Q=S^1\times I\) inside the annulus. Let \(m\) be a sufficiently large fixed integer. Use the real Hilbert norm
\[
            \|h\|_E=\|h\|_{H^m}+\|\partial_u h\|_{H^m}               \tag{5}
\]
or its equivalent square-sum version on the cylinder with zero extension in the transverse variable. We take the completion of smooth increments supported in a smaller closed transverse interval inside \(I\). We may shrink that support further. On these increments the map
\[
     \mathcal B(h)=\sum_i \zeta_i D_i^{-1} B_i(X_0+Lh)
\]
is analytic near zero into \(H^m(Q;\mathbb R^2)\), vanishes at zero and has derivative (2). Here \(\zeta_i\) is the stated partition. The real isomorphism assertion follows from (3) of the appendix since \(w=n+i v\) annihilates only the real line of \(X_{0,u}\), transverse to the columns of \(L\).

We detail the localization in applying the appendix. A finite cover of a closed slightly wider cylinder by flow rectangles suffices, and the phase coordinate \(u\) and label \(r\) are the same on overlaps up to adding a period. The proof in Appendix Section 4 of analyticity in (5) uses the derivative formula on a full neighborhood of embeddings. For each chart a low-norm slot needs \(L^2\) on the entire surface and \(\partial_u\) only on the output rectangle. It does not need the increment to vanish elsewhere on the cylinder. Indeed the fixed-target layer and foot operators there act on densities over the whole surface, with bounded smooth off-patch kernels for the direct layer at a simple ordinary contact. Real inverses and trace operators are global. The local relabelings used to differentiate in the base point extend by identity outside the larger chart and translate purely on the output rectangle. On other input patches the resulting factors are bounded in the same Sobolev spaces using the global cylinder coordinates, since for the low slot outside the output only the undifferentiated \(L^2\) norm is used in the first derivative estimate. Hence the argument of that section applies with the full compactly supported increments on the cylinder. Multiplying by \(L\) preserves (5). Applying the bounds on each output rectangle and using the fixed smooth partition proves the assertion.

### 2. The transverse high-frequency limit

We give details of the order-zero assertion, since an order bound alone would not imply (3). Work after cutoffs on a slightly larger cylinder, identifying the label interval with part of a circle of period \(2\pi\) by choosing it small. Cut off the output inside the larger cylinder with cutoff one on \(Q\). For an operator in the argument we use its symbol on Fourier modes, the result of applying it to \(e^{i(k_1 u+k_2 r)}b\), divided by the exponential. Here \(k_1,k_2\in\mathbb Z\) denote Fourier indices only. In the limits all base derivatives up to each prescribed finite order are allowed. We show that for bounded \(k_1\), \(k_2\to+\infty\) and \(k_2\to-\infty\), respectively, the limiting matrices for \(P\) are \(M\) and \(\overline M\), independent of \(k_1\), locally where the input and output cutoffs are one. With varying cutoffs they are multiplied by the two cutoffs. The same holds for local tests (3) with real \(N\).

We record first how ordinary surface operators enter this assertion. In the real trace calculations of Appendix Section 2, the kernels of negative order have smooth polar expansions. Each localized leading homogeneous kernel, transformed in the displacement variable, has a smooth homogeneous symbol off frequency zero of the corresponding order. To see this for the polar terms used here, integrate on dyadic annuli as in that section. Inner annuli converge absolutely with all prescribed frequency derivatives, outer annuli converge after arbitrarily many integrations by parts on compact frequency annuli. Rescaling the resulting distribution gives homogeneity, and truncating the spatial kernel away from the origin changes high frequencies by rapidly decreasing terms. Taylor expansion in the radius gives a remainder of one lower order for every additional power. This applies also to the commutator of a single layer with a smooth multiplier, with an extra vanishing power from the source-target difference. With tangential derivatives and products the leading symbols compose by multiplication modulo one lower order as shown in the appendix. In particular the order-zero commutator of the order-one normal trace with a smooth multiplier has a classical leading symbol, by commuting the three factors separately as in the appendix.

For the Dirichlet trace inverse \(T_X^{-1}\) at the base write \(T_X=I/2+K\). Expanding the inverse finitely gives leading terms \(2I-4K\), and further terms in smooth polar operators with a remainder gaining arbitrarily many derivatives, by taking the expansion long enough. In detail the final remainder has a power of \(K\) followed by the bounded inverse, which commutes with \(K\) on each of the spaces. The inverse is bounded also on negative Sobolev orders, by the same compact-operator proof as for the nonnegative orders, since a null vector gains one order repeatedly. Consequently errors with sufficiently many powers map any prescribed \(H^{-s}\) into any prescribed \(H^t\), and give arbitrarily fast decay at high frequencies in any fixed finite symbol norms, taking account also of the derivatives of the inverse testing exponential. The off-diagonal terms of finite compositions of these ordinary operators are smooth, by partition of unity and localization off the singularity in at least one factor. Thus the real pressure-ratio derivative used in (2) has ordinary order-zero leading symbol, so the asserted limits hold for it. Smooth finite multipliers and pointwise first variation terms without a derivative have the same property.

For the complex contact the only additional operators are the unaveraged layers on the fixed covector, followed or preceded by smooth multipliers and ordinary order-zero operators, with ruling derivatives taken by contour integration as in Appendix Section 3. For a leading kernel there, use the displacement \((a_1,a_2)\) and write
\[
     q=-i a_2+A a_1^2+O(|a_1|^3+|a_1 a_2|+a_2^2),\qquad \Re A>0 .
\]
In the product \(D q^{-1/2}\) under the derivative \(\partial_{a_2}\), replace \(D\) by its value at zero displacement and \(q\) by \(-i a_2+A a_1^2\) with the fixed sign of the branch, keeping a local cutoff. On the annulus of scale \((\delta,\delta^2)\) the product error is now \(O(1)\) in scaled smooth norms, by the weighted Taylor expansion and nonvanishing of the scaled leading form. After the derivative it has summable \(O(\delta)\) masses, hence is integrable with the same true for all fixed base derivatives. There is no point term in this error, since the distributional derivatives of the partitioned products converge in \(L^1\). All integrable local remainders have Fourier transforms tending uniformly to zero with base derivatives by compactness of their \(L^1\) families. Smooth off-diagonal kernels do also.

For the leading derivative of the product the dyadic bound is
\[
         C_l\delta^2 |k_2|(1+\delta |k_1|+\delta^2 |k_2|)^{-l}.
\]
Compare the transform to the full homogeneous distribution
\(\partial_{a_2}(-i a_2+A a_1^2)^{-1/2}\), with the same multiplier and sign. The difference off the cutoff is rapidly decreasing as \(|k_2|\) grows by the same bound on the outer annuli of arbitrarily large scale. Its full transform is continuous at \((0,\pm1)\) by the summable bounds there and uniformly so with base derivatives. The underlying locally integrable product is homogeneous of degree \(-1\) in these dilations, its distributional derivative of degree \(-3\), so the transform has degree zero under \((k_1,k_2)\mapsto(t k_1,t^2 k_2)\). Thus as \(|k_2|\) grows with \(k_1\) bounded the limit is the transform at \((0,\operatorname{sgn} k_2)\). This argument treats the point contribution of the derivative with its actual distributional normalization. The bounds hold uniformly on the fixed parameter contours used for derivatives in \(\lambda\). Arbitrary smooth factors on the output or input side enter these limits by their diagonal values. In the layer response at fixed target \(T_X^{-1}\) on the input side can also be replaced by \(2I\) for this limit. In fact on a localized mode its negative-order part gives the same mode times an amplitude small in every fixed smooth norm, by the ordinary operator estimates above. Such amplitudes remain small in the base symbol norms under application of the order-zero layer, by the same dyadic argument with amplitudes. Equivalently expand them in Fourier series and sum their small rapidly decreasing coefficients against the uniform base symbol bounds for shifted indices.

All arguments apply also to real and imaginary parts taken as real operators and then complexified, by including reflected conjugate symbols. This proves (3), its independence of cutoff near the testing point and the conjugation relation for negative transverse frequency, as (2) is a real matrix operator. In particular for all Fourier indices there are uniform bounds on each finite number of base derivatives of the localized order-zero symbols. For the ordinary operators these were the order estimates in the appendix, and for the contact terms they were the uniform summed dyadic bounds. These facts are independent of the support width subsequently used for the unknowns.

### 3. The vector supplied by relabeling

At the actual wall, shifts \((u,r)\mapsto(u,r+s f(r))\) for smooth compactly supported real \(f\) preserve the angle choice, since the coordinate covector \(dr\) merely scales by a positive factor in the pullback. Thus all the chart residuals stay zero for small \(s\), using slightly larger chart domains on the compact supports of the partition. The physical determinations and the simple roots move by relabeling as in the appendix. Differentiating gives
\[
              (\partial_u+P)(g_r f)=0.
\]
Complexify and take \(f=\chi e^{iNr}\). Section 2 with smooth amplitude gives
\[
                   (\partial_u+M)g_r=0 .
\]
At \(r=0\) this is a nonzero periodic solution with second component one at \(u=0\) by (1). Hence if \(T(2\pi)\ne I_2\), its fixed space is exactly the complex span of this one initial vector. For periodic \(z\in H^1(S^1;\mathbb C^2)\) with \(z_2(0)=0\) it follows that
\[
      \|z\|_{H^1(S^1)}
           \le C\|\partial_u z+M(u,0)z\|_{L^2(S^1)} .                \tag{6}
\]
Indeed failure gives a sequence normalized in \(H^1\) converging on a subsequence in \(C^0\). Its limit solves the homogeneous equation with the trace condition, hence is zero. The derivatives must then tend to zero in \(L^2\) as well. Conjugating gives (6) also with \(\overline M\).

### 4. An estimate on a small cylinder

Assume henceforth \(T(2\pi)\ne I_2\). We claim that for all sufficiently small fixed support widths in (5), on the closed subspace \(h_2(0,r)=0\), one has
\[
            \|h\|_E\le C\|(\partial_u+P)h\|_{H^m(Q)}.                \tag{7}
\]
If not there are unit vectors \(h_j\) supported in \(|r|\le\epsilon_j\to0\) with these traces and right side tending to zero without the constant. Both \(h_j\) and \(\partial_u h_j\) tend to zero in \(H^{m-1}\) by compactness and support. In the \(H^m\) norm of \(h_j\), every mixed derivative containing a \(u\) differentiation tends to zero by the latter convergence. For \(\partial_u h_j\) the same assertion for its mixed derivatives containing a further \(u\) differentiation follows by differentiating the equation and commuting through \(P\). Indeed commutators with one coordinate derivative have order-zero bounds at all fixed integer Sobolev levels because they differentiate only the base variable of the symbol. More generally commuting \(m\) derivatives gives an \(L^2\) error controlled by \(C\|h_j\|_{H^{m-1}}\), by the same bounds with more base derivatives. These bounds on the torus follow directly by summing the rapidly decreasing base Fourier coefficients of the symbols, uniformly bounded with all fixed base derivatives. The auxiliary cutoffs in these statements equal one on the input supports and on \(Q\) for the respective variables.

Consequently \(w_j=\partial_r^m h_j\) is bounded in \(L^2\) with \(\partial_u w_j\) bounded in \(L^2\), and
\[
       (\partial_u+P)w_j\longrightarrow0\quad\text{in }L^2(Q).
\]
Its second component has trace zero at \(u=0\) in \(L^2_r\), since the trace on \(H^1_u L^2_r\) commutes distributionally with the transverse derivative by testing against smooth transverse functions. All assertions here extend to the completed space by the norm and the derivative estimates.

Let \(\Pi_\pm\) project the transverse Fourier series onto strictly positive and strictly negative frequencies on the larger torus. We show
\[
        \partial_u w_j+M(u,0)\Pi_+w_j+
                  \overline{M(u,0)}\Pi_-w_j\longrightarrow0          \tag{8}
\]
in \(L^2\) on the full torus. On \(Q\) first use the two coefficients \(M(u,r),\overline{M(u,r)}\) from Section 2, using an input cutoff equal to one around zero. More precisely where the cutoff varies use the corresponding cutoff limits there. To see the approximation, inputs with \(|k_1|>R\) contribute \(O(1/R)\) in the order-zero terms by the bound on \(\partial_u w_j\). For bounded \(|k_1|\), bounded \(|k_2|\) terms tend to zero since \(w_j\) is bounded with shrinking supports. For the remaining indices Section 2 gives uniformly small differences of the symbols with each fixed number of base derivatives by taking the lower bound on \(|k_2|\) large. The resulting operators have small \(L^2\) norm there by the base Fourier series estimate just used. This proves the approximation. Moreover outside any fixed neighborhood of \(r=0\) the two projections of \(w_j\) tend to zero in \(L^2\), since the one-sided Fourier projection kernels are bounded off the transverse diagonal (sum the geometric series with Abel factor), and the support has vanishing width. Thus we may replace the coefficients by their values at \(r=0\), first using continuity on a small fixed interval, then taking its width to zero. The same localization gives the asserted convergence outside \(Q\), where \(w_j\) itself vanishes.

Apply the projections to (8). They commute with \(\partial_u\) and the two remaining coefficient matrices. Estimate (6) therefore gives convergence of each projected \(w_j\) to zero in \(H^1_u L^2_r\) by applying it to each transverse mode. The zero transverse mode vanishes for \(m\ge1\) by differentiation. This contradicts normalization and proves (7).

### 5. Recovery of the real wall

Use the closed subspace of (5) with the constraint in (7). By (7) and orthogonal projection onto the closed range, the derivative into \(H^m(Q;\mathbb R^2)\) has a bounded real left inverse \(J\) to this subspace. Choose a real smooth cutoff \(f(r)\) equal to one near zero, supported strictly inside the chosen small interval. Put \(b=(0,1)^t\). The map
\[
                 (s,h)\longmapsto J\mathcal B(s f b+h)
\]
is analytic with derivative in the constrained variable \(h\) equal to the identity at zero. The implicit function theorem gives a unique small analytic solution \(h=h(s)\) with zero right side. But the actual relabeling supplies the solution
\[
            h(u,r)=g(u,r+s f(r))-g(u,r)-s f(r)b ,
\]
since the trace condition follows from (1), and all the residuals vanish as in Section 3. Thus the true translations of \(g\) near \(r=0\) are analytic in \(s\) into (5). This proves uniform analyticity in \(r\) near zero for every \(u\).

By the appendix there is also uniform analyticity in \(u\) for real \(r\) close to zero. To verify this in the tubular angle, use first a local Euclidean projection along the curve as in the appendix. Composing with the analytic angular tubular projection, which has derivative bounded away from zero after restriction, gives the analytic change in the curve parameter with a uniform complex radius by the one-variable inverse theorem and the uniform bounds on a complex disk. The transverse label can be changed smoothly. Recover \(g\) in the analytic tubular coordinates, and use finitely many charts.

Finally these two uniform analyticity assertions imply joint analyticity. On small compact rectangles rescale both variables affinely to \([-1,1]\) and take the double cosine coefficients after substituting cosines for the two rescaled variables. Shifting one angle at a time into a complex strip bounds the coefficients by \(C e^{-\delta\max(j,l)}\) at nonnegative indices \(j,l\), since the corresponding interval is contained in the uniform domain. Thus the product Chebyshev series converges holomorphically near the central real point of each rectangle by the cosine formula, and equals the given function there on the real set by Fourier uniqueness. Equation (1) now gives analytic wall neighborhoods along the central leaf. This proves (4).

### Appendix. Fixed covector variation and analytic curves


# Analytic leaves on a smooth physical wall at persistent conormal matches

### Appendix statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0,d\in S^2\). On a relatively open patch of any one true wall put
\[
   F=U,\quad G=\overline U,\quad
   a=\partial_n F\ne0,\quad b=\partial_n G,\quad
   \rho=b/a ,
\]
where \(n\) is the normal pointing to the fluid. Let \(v\) be a smooth real unit tangent vector field on that patch. Assume locally in frames near \((y,v(y))\) the following ordinary contact chart.

* There is a disk of finite parameters in \(\Re\lambda>0\). At \(Z=y+\lambda w,\ w=n+i v\), the circle \(\{x\in\mathbb R^3:(Z-x)^2=0\}\) avoids the material and meets its closure only at the indicated foot, with strictly positive second derivative of exterior signed distance in circle arclength. All squared norms on complex vectors are bilinear.
* Take the continuations of \(F,G\) to the adjacent open side \(Z+s n,\ s>0\) small, starting on the real own exterior through targets whose circles miss the closed material, with a consistent square root determination for both layer kernels. Use their limiting jets at \(s=0\). There is a simple root \(\lambda_*\) of \(F\) on the ruling inside this disk. With the root continued in the frame chart, define
\[
              p(y,v)=\left.\frac{G_\lambda}{F_\lambda}
                                      \right|_{\lambda_*}.
\]
* Along the chosen field \(v(y)\) assume
\[
              p(y,v(y))=\rho(y),\qquad \partial_\theta p(y,v(y))\ne0,       \tag{1}
\]
where \(\theta\) is unit angle in the tangent circle at fixed foot.

Then **every integral curve in the wall orthogonal to the chosen \(v\) is a real analytic regular space curve**. In a coordinate along the curve obtained by projection to a fixed Euclidean axis with nonzero derivative, its embedding is locally analytic with values in any prescribed finite smooth norm in a smooth transverse label, when the label is constant along these curves. The same holds for \(n,v,a,b,\lambda_*\), and each fixed finite ambient jet of the field pair at the marked root. In particular it holds at a simple common graph with a nonstationary angular multiplier as in (1). There is no claim here of transverse analyticity or that such a matching family is present for all real walls.

### Appendix proof

We give the details of the parameter argument. Its two cancellations take place at the real wall and at the nonreal contact separately. Both are needed for deformations that need not have any common graph.

### 1. Fixed coordinate covector and a deformation equation

Near a given point straighten the smooth line field perpendicular to \(v\). Take a first Euclidean coordinate \(u\) increasing along the oriented line and a smooth flow label \(r\) constant on these curves. Orient the label so the embedding \(X_0\) and the field satisfy
\[
     X_0=(u,f_0(u,r),g_0(u,r)),\qquad
     v\cdot dX_0=c\,dr,\quad c>0 .
\]
Use small rectangles with space to shrink, and deform the full embedding by smooth three-vector displacements compactly supported in the coordinate patch. For the varied \(X\) use the continued choice of normal and \(v\cdot dX=c\,dr\) with \(v\) unit tangent. Thus the coordinate covector is **fixed** in taking variations. Write \(\omega=(0,1)^t\). The metric \(g=(DX)^t DX\) gives
\[
      c=(\omega^t g^{-1}\omega)^{-1/2},\qquad v=c\,DX\,g^{-1}\omega.
\]
Use a closed rectangle \(Q\) of output points in the original open chart on which all data persist. By shrinking once, a single fixed small contour surrounds just the simple first root and stays separated from zeros on the contour. For each nearby embedding compute the physical pair on it, using the local continuations in the kernels from the base, and put
\[
                  B(X)=p_X-\rho_X
\]
on \(Q\), defined by the same formulas using \(X,x=(u,r),v_X\). Write \(Z=X+\lambda w\). No vanishing of \(G\) at the marked root of \(F\) on deformed walls is needed. On the base \(B(X_0)=0\).

The appendix gives the layer constructions, smooth contact values, ordinary shape derivative and high-regularity analytic dependence used here. For any fixed output \(C^j\) norm, \(B\) depends real analytically on the compactly supported increments in \(H^L\) for a sufficiently large fixed \(L\), by the appendix and simple-root integration of \(\lambda F_\lambda/F\) on the contour. One may shrink to a complex Banach neighborhood. For nonsmooth increments all mapping assertions below can first be made on smooth inputs with bounds, then extended by continuity on the indicated completions.

### 2. The two derivative cancellations

We prove, for real embeddings close to \(X_0\), an identity
\[
          DB(X)h=A_X\partial_u h+P_X h,                              \tag{2}
\]
where \(A_X\) is a smooth coefficient at smooth \(X\) and \(P_X:L^2\to L^2(Q)\) is bounded. The input is the full three-vector. Both the coefficient in \(C^0\) and the operator in this norm depend analytically on the increments in one fixed \(H^L\), increasing \(L\) by a fixed amount if necessary. At \(X_0\), \(P_{X_0}\) also maps \(H^m\) into \(H^m(Q)\) for every fixed integer \(m\ge0\).

First write \(V=n\cdot h,\ h_\parallel=h-V n\). Let \(\Lambda_\pm\) be the exterior normal derivative maps with outgoing or incoming condition respectively. At the foot the varied pressure for the first field is
\[
      \delta a=-\Lambda_+(a V)
                  +\nabla_M a\cdot h_\parallel+V\,\partial_n^2 F .
\]
Indeed the shape derivative at fixed position has data \(-aV\), and the variation of the normal has zero dot product with the normal gradient. The second field has the same formula with \(b,G,-\). The local terms are zero order in \(h\), and \( \partial_n^2 F=-(\operatorname{div}_M n)a\) by the equation and zero trace, likewise for \(G\). For \(\delta\rho\) the remaining terms are
\[
         a^{-1}\big(-\Lambda_-(bV)+\rho\,\Lambda_+(aV)\big).
\]
For the cancellation one may multiply the ratio by a cutoff extending it smoothly by zero from a larger output rectangle where \(a\ne0\). The part of \(bV\) away from that rectangle gives a bounded operator on \(Q\) by spatial separation in the principal term below.

Here are details of the order bound, including dependence on \(X\). In the appendix notation the normal trace of a combined layer consists of a common order-one part \(W\) given by at most one tangential derivative on each side of a single layer, plus operators of order at most zero. The two signs differ there by at most order zero, since the difference of the fundamental solutions is smooth. The Dirichlet inverses are \(2I\) plus \(L^2\to H^1\) bounded remainders analytically in these norms. Thus both \(\Lambda_\pm\) are \(2W\) modulo \(L^2\)-bounded maps. At a smooth base these remainders act at each integer Sobolev order as well. The commutator of \(W\) with a smooth scalar is order at most zero. Indeed one may commute the tangential differentiations individually, and commuting the single layer introduces a source-target difference vanishing to first order, giving order at most \(-2\) by the annular proof in the appendix (also for radial exponent zero at high frequency). All required bounds at the low level require only a fixed finite number of derivatives and are analytic in the high input norm. This proves the assertions for the foot response.

At the root write \(e=X_u/|X_u|\). Dotting \(\delta w\) with \(w,e\) gives
\[
       w\cdot\delta w=0,\qquad e\cdot\delta w=-w\cdot h_u/|X_u|.
\]
Consequently \(\delta w=\sigma w+\tau e,\ \tau=-w\cdot h_u/|X_u|\). Only the term \(\sigma\) may involve \(h_r\). In the derivative of \(p\) at fixed fields the part \(\sigma w\) cancels exactly. Scaling \(w\) scales the inverse root parameter reciprocally without changing the ratio. Equivalently the total displacement of the marked point, writing \(\dot F\) for the field response at fixed ambient target, is
\[
       \delta Z_*=h+\lambda_*\tau e
            -w\frac{\dot F+\nabla F\cdot(h+\lambda_*\tau e)}{F_\lambda}.
\]
The change of the explicit vector \(w\) in \((w\cdot\nabla G)/(w\cdot\nabla F)\) also annihilates \(\sigma w\). Differentiation in the direction \(e\) of the **vector** \(w\), including movement of the root with fixed fields and foot, gives \(p_\theta/i\) when the angular orientation is chosen by \(\partial_\theta v=e\). This follows by the complex linear jet rule, since changing the angle gives \(i e\). In particular
\[
                    A_X h_u=-\frac{p_\theta}{i\,|X_u|}\, w\cdot h_u .      \tag{3}
\]
The other terms involve pointwise multiples of \(h\), and at the marked target the values \(\dot F,\partial_\lambda\dot F,\partial_\lambda\dot G\), with smooth coefficients. At open-side shifts \(s n\) the same differentiation at fixed target is the response of the appendix with respective traces \(-aV,-bV\); the target drift includes \(s\delta n\) which drops out in the limit. For smooth variations one can pass derivatives through this limit by uniform holomorphic dependence or the integral bounds of the appendix. This justifies the chain rule with limiting jets. The low-norm assertion about field responses is proved next.

### 3. The unaveraged response at a fixed covector

It suffices to prove the fixed-target layer bounds on a slightly larger contour neighborhood for each \(\lambda\) near the marked disk, before composition with \(T_X^{-1}\). Cauchy integration then gives also one ruling derivative and evaluation at \(\lambda_*(x)\), using only products with smooth contour coefficients, analytic in the high space. Off the source diagonal the bounds are immediate. Use a local cutoff at the diagonal. With real source displacement \((a_1,a_2)\) in the \(u,r\) coordinates and \(q=Q_t/(2\lambda c)\) of the appendix, one has
\[
       q=-i a_2+O(|a|^2),\qquad |q|\ge c_1 (|a_2|+a_1^2),
       \quad a=(a_1,a_2).
\]
These bounds, with the exact fixed linear term, hold for small complex perturbations of \(X\). After incorporating all smooth factors the only nonintegrable kernel is \(q^{-3/2}\). In the limiting distribution this is
\[
             -2(\partial_{a_2}q)^{-1}\partial_{a_2}(q^{-1/2})
\]
as in the appendix. Thus the kernel is a sum of integrable terms and derivatives \(\partial_{a_2}(D q^{-1/2})\) with smooth compactly supported \(D\). The derivatives here act on products, including at the origin. There is no deletion of an undetermined point mass.

For completeness, localize \(D q^{-1/2}\) by a smooth dyadic partition for the dilations \(a=(\delta A_1,\delta^2 A_2)\), \(\delta=2^{-j}, j\ge0\), after a smooth outer part. For example use differences of nested cutoffs in \(a_1^4+a_2^2\). On the resulting fixed annulus the scaled kernel has \(C^N\) norm \(O(\delta^{-1})\) for any fixed \(N\), also with fixed base derivatives at fixed displacement. This follows from the exact linear term, Taylor expansion in displacement, the lower bound and the branch choice. The volume factor is \(\delta^3\). By integration by parts the Fourier transform in displacement of each such derivative of a product is bounded by
\[
  C_N\,\delta^2|\xi_2|(1+\delta|\xi_1|+\delta^2|\xi_2|)^{-N}.
\]
We differentiated the partitioned product as a distribution so the sum gives precisely the preceding kernel. These bounds sum uniformly for \(N>1\) by splitting at \(\delta^2|\xi_2|=1\), and the integrable terms need only the undifferentiated \(O(\delta^2)\) mass bound. Fixed base derivatives obey the same estimates. Fourier transformation also in the base point after a smooth cutoff equal to one on \(Q\) now gives a frequency kernel bounded by \(C_N(1+|\xi-\eta|)^{-N}\) for arbitrarily large fixed \(N\) at a smooth base. This proves all the stated Sobolev bounds and in particular the low bound for a fixed finite number of derivatives.

All estimates for the latter hold uniformly on a small complex ball of \(H^L\) increments, for \(L\) large fixed. Holomorphic dependence in operator norm follows by the bounds and scalar testing on smooth inputs and outputs. Indeed Cauchy's formula on each complex line gives locally uniformly bounded Taylor coefficients as operators by duality, and polarization gives the Banach power series on a smaller ball. This proves (2) with all asserted mapping properties. In particular there is no need for an average over the direction circle.

### 4. An analytic map with just one extra directional derivative

Choose the preceding \(L\) once, giving both the original \(H^L\) analyticity into \(L^2(Q)\) and the analytic coefficients of (2) in their stated low norms. The bounded derivative formula uses a full neighborhood of real embeddings. Differentiating (2) there in \(j-1\) slots and using analytic bounds at smooth bases near \(X_0\) gives
\[
  \|D^j B(X)[h_1,\ldots,h_j]\|_{L^2(Q)}
    \le C^{j+1} j!\,
       \big(\|h_i\|_2+\|\partial_u h_i\|_{L^2(Q)}\big)
                                \prod_{k\ne i}\|h_k\|_{H^L},          \tag{4}
\]
for any slot \(i\), by symmetry. Only a slightly enlarged output rectangle is needed in choosing the neighborhoods.

For an integer \(m>2L+4\) take the completion \(E_m\) of smooth vector increments supported in a fixed small closed rectangle \(Q_0\) strictly inside \(Q\), in the norm
\[
                      \|h\|_{H^m}+\|\partial_u h\|_{H^m}
\]
with zero extension. We claim that \(B\) is analytic on \(X_0+E_m\) near \(X_0\) into \(H^m(Q)\). Here simply asking for higher \(L\) after increasing the output norm would not suffice.

To prove this, on a slightly larger patch take real relabelings \(\chi_s(x)=x+\zeta(x)s\) for a fixed smooth cutoff \(\zeta=1\) near \(Q\), extended as identity and with small constant two-vector \(s\). By invariance under change of variables, locally on \(Q\),
\[
 D^j B(X_0)[h_1,\ldots,h_j](x+s)
      =D^j B(X_0\circ\chi_s)
             [h_1\circ\chi_s,\ldots,h_j\circ\chi_s](x).
\]
The chosen frame at the target is unchanged under this pure translation on the larger rectangle. For smooth real inputs the equality follows by relabeling the actual fields and their chosen markings before taking variations. The same holds for nearby real embeddings even if the determinations are specified by perturbation from the base, by continuous choice of the kernel branches. The formula can first be differentiated on smooth data by the high-space results of the appendix.

Differentiate up to \(m\) times in \(s\) at zero. The new slots coming from \(X_0\) are fixed smooth vectors supported inside the original chart with bounded norms depending on \(m\). Each original slot has been differentiated some number \(l_i\) of times with smooth multipliers, \(\sum l_i\le m\). At most one \(l_i\) exceeds \(m/2\). Apply (4) to the original slot with largest \(l_i\) as the low-norm slot. On \(Q\) its additional \(u\)-derivative is bounded by \(\|\partial_u h_i\|_{H^m}\) since \(\zeta=1\) there. The other slots have \(l_i+L\le m\). The number of terms is at most \(C_m(j+m+1)^m\), with the differentiated base slots of order at most \(m\); the factorial in (4) is at most \((j+m)!\). Thus for \(j\ge1\)
\[
     \|D^j B(X_0)[h_1,\ldots,h_j]\|_{H^m(Q)}
                     \le C_m^{j+1} j!\prod_i\|h_i\|_{E_m}.
\]
The Taylor series converges near zero in the required norms and represents \(B\) by the original analyticity into \(L^2\). This proves the claim.

### 5. Analytic dependence on a relabeling of the leaves

Restrict unknown increments to the closed real Hilbert subspace \(E'_m\) with first component zero. At \(X_0\), (3) acting on the two other components of \(\partial_u h\) is a real isomorphism to \(\mathbb C\) pointwise. Indeed the kernel of \(w\cdot{}\) on real vectors is the line of \(X_{0,u}\) with nonzero first component, and \(p_\theta\ne0\). On a sufficiently small fixed output rectangle the inverse is smooth and bounded in the needed norms. By (2),
\[
       \|\partial_u h\|_{H^m}
          \le C_m\big(\|DB(X_0)h\|_{H^m(Q)}+\|h\|_{H^m}\big)
                            \quad(h\in E'_m).
\]
The norms of the compactly supported derivatives can be taken on \(Q\). For all such increments \(\|h\|_{H^m}\le C_m'|\operatorname{proj}_u Q_0|\|\partial_u h\|_{H^m}\) by the one-dimensional Poincaré inequality on each derivative. We may take \(Q_0\) narrow enough for absorption, since the previous constants use the larger fixed patches. This gives a bounded left inverse \(J:H^m(Q;\mathbb C)\to E'_m\) of \(DB(X_0)|_{E'_m}\) by orthogonal projection onto the closed range and inversion there, taking real spaces.

Choose a smooth real cutoff \(\eta\) supported in the interior of \(Q_0\) and equal to one on a smaller rectangle about the point. For real \(s\) small the embedding
\[
                X_s(u,r)=X_0(u+s\eta(u,r),r)
\]
has \(B(X_s)=0\) throughout \(Q\). In fact the surface is unchanged, and the frame is precisely the old frame at the moved point since \(r\) is unchanged and the first coordinate change is increasing. This holds even where the cutoff varies. Its first component changes by \(s\eta\). The equation
\[
                  J B(X_0+s\eta e_1+h)=0,\qquad h\in E'_m
\]
with \(e_1\) the first coordinate vector has identity derivative in \(h\) at zero. By the analytic implicit function theorem its small solution is analytic in \(s\). The given smooth relabeling supplies that solution by uniqueness. Thus on the smaller rectangle the actual translates \(X_0(u+s,r)\) are analytic in \(s\) with values in the indicated Sobolev norm.

For any fixed desired finite transverse norm take \(m\) sufficiently large. Restriction at a fixed \(u\) and Sobolev embedding yield the asserted local analyticity. The other functions in the statement are analytic functions of the increments in sufficiently high Sobolev norms into each prescribed fixed finite smooth norm by the appendix and the formulas for \(v,n\) and the simple root. On the same relabeling these are their actual translates. This proves the result. A different Euclidean projection with nonzero derivative on a curve can equally be used as first coordinate from the start.

### Appendix. Physical operators and high norms

In the following estimates \(\nu=n,\ Y=(F,G)^t\), and the coordinate covector is the fixed one used above. Label a smooth ambient perturbation by \(h\), and put \(b_X[h]=-(n\cdot h)(a,b)^t\). All real charts use the original coordinate surface as the fixed parameter space. Only the chosen smooth chart is changed. Input orders for any fixed finite high-norm assertion may be increased as needed.


We use the combined layers
\[
 \mathcal L_\pm\varphi(Z)=\int_{\partial H}
    \big(\partial_{\nu_p}\Phi_\pm(Z,p)\mp i\Phi_\pm(Z,p)\big)
                                                 \varphi(p)\,dS_p,
 \qquad \Phi_\pm=\frac{e^{\pm ik\sqrt{(Z-p)^2}}}{4\pi\sqrt{(Z-p)^2}},
\]
with \(H\) here the currently parametrized solid and \(p\) the source. Denote their two exterior Dirichlet traces, pulled back to the fixed surface, by the diagonal operator \(T_X\). Use componentwise \(\mathcal L_X=\operatorname{diag}(\mathcal L_+,\mathcal L_-)\). Put \(\Pi=(e^{ikd\cdot Z},e^{-ikd\cdot Z})^t\) and compute the actual fields by
\[
          Y_X=\Pi+\mathcal L_X T_X^{-1}(-\Pi|_X).
\]
Use the layers on the fixed determinations also at all contacts. For nearby parametrizations it suffices to define the branch locally by the continuation of the kernels in the perturbations from the chosen one at the base. No global complex geometry for perturbed surfaces is required.

### A. Real boundary operators and dependence on the embedding

Here are the operator estimates we use. In a two-dimensional chart a compactly localized kernel in source displacement \(t=\rho\theta\) of the form
\[
                     \rho^{-\alpha} b(x,\theta,\rho),
                          \qquad 0<\alpha<2 ,
\]
with smooth polar amplitude has order \(\alpha-2\), its leading term obtained by taking the amplitude at \(\rho=0\). Indeed on dyadic annuli of radius \(s\le1\) a frequency derivative of order \(l\) of the symbol costs at most
\[
                     C s^{2-\alpha+l}(1+s|\xi|)^{-N}
\]
by scaling and integrating by parts on a fixed annulus. This holds with any fixed number of base derivatives. Summing gives the symbol bounds, and a factor of \(\rho\) gains one order. A homogeneous leading term may be transformed on the whole plane for its high-frequency symbol, since truncation away from the origin changes it by a rapidly decreasing high-frequency term by the same argument on outer annuli. For compactly supported symbols of order \(a\) the frequency kernel is bounded by \(C_N(1+|\xi-\eta|)^{-N}\langle\eta\rangle^a\) by Fourier transformation in the base variable. Thus the operator maps \(H^s\) into \(H^{s-a}\) by convolution bounds. Composition gives the product of leading symbols modulo one lower order: replace the outer symbol at frequency \(\eta+\zeta\) by its value at \(\eta\), using the frequency derivative for \(|\zeta|\le\langle\eta\rangle/2\) and rapid decay of the inner symbol in its base Fourier variable \(\zeta\) otherwise. All estimates at any fixed list of Sobolev orders require only finitely many derivatives of the amplitudes. We will also use them with amplitudes holomorphic in a parameter into a sufficiently high finite \(C^j\) space. The bounded linear operator estimates then give holomorphic dependence into the stated operator norms. Regular kernels away from the diagonal need just the elementary differentiated integral bounds.

By the usual single and double layer trace formulas, with our exterior normal convention, each diagonal entry of \(T_X\) is \(I/2+K_\pm\mp i S_\pm\), where the real boundary kernels of \(K_\pm,S_\pm\) have the preceding form with \(\alpha=1\). The jump \(+I/2\) on the exterior side of the double layer is the limiting plane kernel of mass \(1/2\), \(s/(4\pi(|t|^2+s^2)^{3/2})\), \(s\downarrow0\). The normal numerator in the on-surface kernel vanishes to second order. In polar coordinates the squared difference of embedded points is \(\rho^2\) times a function uniformly near a positive one, and the normal numerator is \(\rho^2\) times a smooth polar function by Taylor's formula. These factorizations depend holomorphically on \(X\) in arbitrarily large fixed finite norms by taking sufficiently many derivatives of \(X\). This proves analyticity of the trace operators on \(L^2\) and any fixed high \(H^s\) near the smooth undeformed wall.

At the real base the \(I/2\) plus compact operators are invertible. Indeed a null density is smooth by the order gain. The potential vanishes outside by radiation uniqueness and its interior trace is the negative density, by the double-layer jump. Its interior normal derivative satisfies a homogeneous impedance condition with coefficient \(i\) or \(-i\) by continuity of the double-layer normal trace and the single-layer derivative jump (interior minus exterior is the density). The imaginary part of Green's identity forces the trace to vanish. In particular the density is zero. The trace formulas used here are the classical Helmholtz jump relations; changing outgoing to incoming changes only a smooth kernel on the real surface. Invertibility on the indicated spaces follows by the Fredholm alternative and persists with analytic inverse on a small complex neighborhood by the Neumann series. At the smooth base \(T_X^{-1}=2I+\mathcal R\) with \(\mathcal R:L^2\to H^1\) bounded by the same order gain.

For completeness \(q_X\) is also analytic into any fixed finite smooth norm on increasing the input regularity. One way to see this directly is to use the identity, with \(N\) a fixed target normal and the source normal held outside the differentiations,
\[
 (N\cdot\nabla_Z)(\nu_p\cdot\nabla_p)\Phi
 = k^2(N\cdot\nu_p)\Phi
       -(N\times\nabla_Z)\cdot(\nu_p\times\nabla_p)\Phi .
\]
It follows from \(\nabla_p\Phi=-\nabla_Z\Phi\) and the equation away from the surface. Each component of \(\nu_p\times\nabla_p\) is a tangential derivative with zero surface divergence of its coefficient field (surface rotation of the gradient of a linear function). Transfer it to the density by integration by parts on the closed surface. At the target take the exterior limit with \(N=\nu\); the cross product differentiates the single-layer trace tangentially. This expresses the double-layer normal trace by single layers and at most one tangential differentiation on each side. The single-layer normal trace itself has a constant jump term and an order \(-1\) boundary kernel as before. These formulas and the incident term give the assertion by Sobolev embedding. For complexified embeddings they define the analytic extensions from real ones.

We also recall the shape derivative at fixed ambient position for a smooth real displacement \(h\), extended by zero. It is the radiating or incoming homogeneous solution of the corresponding sign with trace \(b_X[h]\). To justify differentiating up to the moving wall, extend the displacement to a smooth compactly supported ambient vector field and pull back by the identity plus the small displacement. On the fixed exterior the pulled-back total satisfies the constant Helmholtz equation plus a compactly supported small second-order perturbation, with unchanged Dirichlet trace. The difference from the base total is radiating or incoming and has zero trace. The fixed solution operator for compact sources with this boundary condition is bounded from \(H^s\) sources in a fixed compact region of the closed exterior to \(H^{s+2}\) on each fixed bounded subregion up to the wall, for fixed nonnegative integer \(s\). Indeed extend the sources across the smooth boundary by a bounded Sobolev extension with compact support, take the whole-space volume potential and correct its trace by the fixed Dirichlet solution. The local \(L^2\) bound follows from the integrable volume kernel and the fixed combined layer inverse on smooth enough traces (for the present use take \(s\ge4\)); the layer with bounded density is bounded locally up to the real wall by the integrable curvature remainder and the plane jump bound. The \(H^{s+2}\) bound follows by ordinary interior and smooth Dirichlet elliptic regularity, or by the same estimates for the volume potential and homogeneous correction separately. The perturbation maps this latter space back to the source space with norm tending to zero. A Neumann series on a fixed region containing the perturbation therefore gives differentiability of the pullback there in each required finite norm. Subtracting the material transport term gives the derivative at fixed position, whose boundary trace is \(-\nabla Y_X\cdot h\) as claimed since the total has zero trace. Away from the wall the differentiated layer formula at fixed \(Z\) agrees with this solution. It consequently agrees with \(\mathcal L_X T_X^{-1}b_X[h]\) on the indicated continuations as well: along each compact path of strict circle avoidance the same signs and differentiations of the layer are valid, and the identity propagates.

### B. Smooth traces and analytic dependence at contact

Use \(X\) for the variable embedding, \(t\) for a small source displacement in the real chart, \(Z=X(x)+\lambda(\nu+i v)+s\nu\), and let \(s\ge0\) tend to zero. Other source points off the small neighborhood of \(x\) have squared distances bounded away from zero by the compact single-touch hypotheses. Roots there depend holomorphically on small changes of the embedding, by taking the perturbation of their fixed determinations. Locally, at \(s=0\), put
\[
        Q_t=(Z-X(x+t))^2,\qquad
        q_t=\frac{Q_t}{2\lambda c}
               =-i\omega\cdot t+O(|t|^2).                             \tag{9}
\]
For \(\omega\cdot t=0\) the real part of the quadratic term is positive, uniformly on the compact charts. In fact it is
\[
       \frac{1}{2c}
       \left(\Re(1/\lambda)|DX\,t|^2-\nu\cdot D^2X[t,t]\right)
\]
at the real base. This is strictly positive for those nonzero \(t\) by the ordinary second variation: a real circle displacement \(p\) from the touching point satisfies \(\nu\cdot p=\tfrac12\Re(1/\lambda)|p|^2\), and its tangent there is perpendicular to \(v,\nu\). That identity follows from the circle equation by projecting \(\nu\) onto the circle plane.

For \(s>0\) we add \(s/c+O(s|t|+s^2)\) to (9). In a uniform neighborhood in the complex embedding variables we have
\[
                  |q_t|\ge c_1\big(s+|\omega\cdot t|+|t|^2\big).       \tag{10}
\]
Indeed the coefficient of the linear displacement is exactly fixed by the fixed covector formula, and the perturbation of the rest is small relative to \(s+|t|^2\). Near \(\omega\cdot t/|t|=0\) the real quadratic term has a fixed positive margin; outside such a neighborhood either \(s\) dominates the quadratic term or the imaginary linear term dominates the errors. This proves (10) after shrinking the charts. One may use the square root of \(q_t\) cut along the negative real axis, since whenever its imaginary part vanishes the real part is positive off the singular point by these same bounds, and include a fixed consistent sign and the factor \(\sqrt{2\lambda c}\). This gives the local lift at \(s>0\), up to a constant sign on a connected chart, and the corresponding limits. These statements also give uniform bounds for the perturbed formulas for real \(s\downarrow0\).

For the unaveraged combined layers against smooth densities, split the kernel into the analytic sine part and powers of \(Q_t\) times analytic functions from the cosine. The worst power is \(-3/2\). On a small displacement disk transfer one derivative in \(\omega\cdot\partial_t\) to smooth amplitudes by
\[
       q_t^{-3/2}=-2(\omega\cdot\partial_t q_t)^{-1}
                                      \omega\cdot\partial_t(q_t^{-1/2}).
\]
The denominator is uniformly nonzero. Insert a smooth cutoff in \(t\) first. Only an integrable singularity \(O(|t|^{-1})\) remains by (10), so all these operations from positive \(s\) have the asserted limits. Arbitrary fixed ambient derivatives at the base are treated by repeating the same integration by parts on the more negative powers. For fixed chart derivatives in \(x,\omega,\lambda\) write \(t=t_1\omega+t_2\omega^\perp\) before taking derivatives in the angular variable. At fixed \(t_1,t_2\) every positive-order parameter derivative of \(q_t\) in these variables is \(O(s+|t|^2)\) by the exact leading term. The same is true of variations in \(X\) after normalization. Thus differentiated integrands after transfer remain dominated by \(C|t|^{-1}\) in all fixed parameter norms needed, with appropriate fixed higher input regularity. The holomorphic dependence on \(\lambda\) for the entire disk follows by uniform convergence on subdisks. Uniformity for derivatives and small complex perturbations follows from the formulas by domination, using a small displacement region first, then ordinary convergence off it.

In particular the contact values, considered as maps of the embedding increment, are holomorphic into any prescribed finite \(C^j(x,\omega)\) on each circle after choosing \(M\) sufficiently large. This follows also by local boundedness on a complex Banach ball and the holomorphic dependence along lines given by the integral formulas and the analytic real boundary operators. This argument only differentiates smooth chart functions in their real parameters; it does not require holomorphic angular cutoffs or evaluating an arbitrary Sobolev input at complex coordinates. The denominator on each circle stays separated from zero. 


