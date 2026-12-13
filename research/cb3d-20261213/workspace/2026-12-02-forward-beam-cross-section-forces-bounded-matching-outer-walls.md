# Longitudinal flux forces a bounded outer wall for ordinary collimated beams

## Statement

Use the original fixed \(k>0\) and \(d\in S^2\). Choose orthonormal transverse coordinates \(v\in d^\perp=\mathbb R^2\), write \(x=y+zd\), and put \(D=\{v:|v|\le1\}\). For \(\delta_j\downarrow0\), \(\delta_j<1/2\), take the entire incident fields
\[
 I_j(y,z)=\int_D f_j(v)\,
     \exp\!\left(ik\big[\delta_jv\cdot y+
                  (1-\delta_j^2|v|^2)^{1/2}z\big]\right)\,dv,\qquad
 \int_D f_j\to1,\qquad \|f_j\|_{L^2(D)}\le M.                         \tag{1}
\]
These are ordinary Herglotz waves. The formula specifies the angular measure by pushforward, so no surface area Jacobian is implicit. Complex sign changes and azimuthal variation of arbitrary order are allowed. The fields converge locally smoothly to the unit plane \(p=e^{ikz}\).

Suppose \(A_j\Subset B_j\) are original smooth CB solids and have exactly equal complete far fields for (1). Assume only that the inner bodies \(A_j\) converge smoothly as original bodies to a fixed \(A\). For any subsequence for which \(\sup_{x\in B_j}|x|\to\infty\), and for **every fixed** \(s>0\), the profiles extended by zero to \(\mathbb R^2\) satisfy
\[
             \liminf_j \delta_j^2\log(2+\|f_j\|_{H^s(\mathbb R^2)})>0 .    \tag{2}
\]
The norm takes the value \(+\infty\) when appropriate. In particular if for some \(s>0\)
\[
                   \delta_j^2\log(2+\|f_j\|_{H^s})\longrightarrow0,       \tag{3}
\]
**all exactly matching outer bodies belong to a common bounded housing**. There are no assumptions on their curvatures, genera or distances from \(A_j\). Every fixed smooth compactly supported cap profile with unit mass satisfies (3), as do families of arbitrary such profiles growing only polynomially in \(1/\delta_j\) in one positive-order Sobolev norm. This includes many beams with axial destructive interference and requires neither positivity nor axial symmetry.

For these profiles the bounded-housing conclusions of the inner compactness theorem now apply without assuming an outer housing. Thus the inner limit must trap volume at least \(2|B_{\pi/k}|\) outside its unbounded physical nonzero component. If a positive wall clearance persists, a single accessible point on the inner wall excludes the sequence. If the clearance persists and a Hausdorff limit of outer walls contains no simultaneous complex zero of \(U_A[p]\) and \(\nabla U_A[p]\), it supplies a strictly nested original pair with exactly equal complete far fields for \(p\). [Inner compactness, trapping and smooth recovery](./2026-12-02-inner-compactness-enclosure-dichotomy-and-escaping-beam-volume.md)

## Proof

**A section of the trapped field.** Write \(u_j=I_j+w_j\) for the actual inner total. Since (1) has uniformly bounded angular mass in total variation and its support approaches \(d\), it converges to \(p\) in every smooth norm locally. Smooth convergence of the compact inner solids, the exterior Dirichlet variational problem on a fixed enclosing sphere and its outgoing representation give convergence of \(w_j\) on exterior compact sets and uniform bounds
\[
                |w_j(x)|+|\nabla w_j(x)|\le C/(1+|x|)
\]
outside a fixed ball. In particular the Cauchy data on a fixed sphere outside all inner solids are uniformly bounded in every fixed smooth norm. Choose a fixed horizontal plane \(P=\{z=z_0\}\) strictly above that sphere and set \(r=|y|\). On this entire plane one also has
\[
       |w_j(y,z_0)|\le C/(1+r),\qquad
       |\partial_z w_j(y,z_0)|\le C/(1+r)^2,\qquad
       \int_P |\Im(\bar w_j\partial_z w_j)|\,dy\le C.                    \tag{4}
\]
Indeed the kernel \(\exp(ik|x-a|)/|x-a|\), at sources \(a\) on the fixed sphere, gains a factor \(O(1/r)\) in its leading term on taking the \(z\) derivative, since \(|z_0-a\cdot d|\) is bounded. Its source normal derivative obeys the same \(O(r^{-2})\) bound after the receiver \(z\) derivative. The bounded part of the plane is separated from the sphere.

On an escaping subsequence there exists \(c>0\), independent of \(j\), such that
\[
                    \{(y,z_0): |y|<c/\delta_j\}\subset B_j               \tag{5}
\]
eventually. Here is a direct proof. On the cylinder \(|y|<c/\delta_j,\ |z|<c/\delta_j^2\), the elementary exponential difference bound gives
\[
 |I_j-e^{ikz}|\le\left|\int f_j-1\right|
       +k\|f_j\|_1\bigl(\delta_j|y|+\delta_j^2 |z|\bigr)<1/4
\]
when \(c\) is fixed sufficiently small and \(j\) sufficiently large. Fix \(R\) so large that the inner materials are in \(B_{R/2}(0)\) and \(|w_j|<1/4\) outside \(B_{R/2}(0)\). The entire sphere \(S_R\) lies in this cylinder and has \(u_j\ne0\). Rellich and nesting give \(u_j=0\) on the entire \(\partial B_j\). Connectedness of \(B_j\) and escape guarantee that \(B_j\) meets \(S_R\); the whole sphere is therefore in \(B_j\). Its closed interior also belongs to \(B_j\) since the exterior of \(B_j\) is connected. The part of the cylinder outside \(\bar B_{R/2}(0)\) is connected, meets \(S_R\), and contains no zero of \(u_j\). It therefore lies in \(B_j\), proving (5). On the disk in (5), (1) gives \(|I_j|\ge3/4\).

For every \(j\), the vector field \(J_j=\Im(\bar u_j\nabla u_j)\) on the bounded shell \(B_j\setminus\bar A_j\), extended by zero off the shell, is continuous and distributionally divergence free. The two smooth disjoint boundary walls have zero total Dirichlet trace, hence \(J_j=0\) there. Integrate the divergence against a function of \(z\) only to obtain
\[
         \int_{E_j}\Im (\bar u_j\partial_z u_j)(y,z_0)\,dy=0,\qquad
         E_j=\{y:(y,z_0)\in B_j\}.                                      \tag{6}
\]
For detail, the slice integral of the zero-extended continuous compactly supported current is a continuous function of \(z\), has zero distributional derivative and vanishes outside a bounded interval. The plane \(P\) contains no inner material, so the stated section is exactly \(E_j\). This argument also covers a cut tangent to a wall.

**The incident flux.** Set \(D_j=(\partial_z-ik)I_j\) on \(P\). Plancherel in \(y\), the dilation by \(k\delta_j\), and \(0\le 1-\sqrt{1-\delta_j^2|v|^2}\le \delta_j^2\), give
\[
               \int_P|D_j|^2\,dy\le C\delta_j^2\|f_j\|_2^2.              \tag{7}
\]
Pointwise, \(\Im(\bar I_j\partial_z I_j)\ge k|I_j|^2/2-|D_j|^2/(2k)\). Consequently (5) and (7) imply
\[
             \int_{E_j}\Im(\bar I_j\partial_z I_j)\,dy
                         \ \ge\ c_1\delta_j^{-2}-C\delta_j^2             \tag{8}
\]
with \(c_1>0\). Negative local incident current elsewhere on the cut is already accounted for in (7).

**The two interference terms.** With Fourier convention \(\widehat g(X)=\int e^{iX\cdot v}g(v)\,dv\), the traces \(I_j\) and \(\partial_z I_j\) on \(P\) equal \(\widehat g_j(k\delta_j y)\) for the two respective multipliers
\[
        g_j=e^{ikz_0\mu_j}f_j,\qquad
        g_j=ik\mu_j e^{ikz_0\mu_j}f_j,\qquad
        \mu_j(v)=\sqrt{1-\delta_j^2|v|^2}.
\]
These smooth multipliers, restricted to \(D\), extend to a common slightly larger disk with uniform bounds in every fixed derivative for all sufficiently large \(j\). Multiplication by a fixed cutoff equal to one on \(D\) thus gives
\[
   \|g_j\|_1+\|g_j\|_2\le C,\qquad
   \|g_j\|_{H^s(\mathbb R^2)}\le C_s\|f_j\|_{H^s(\mathbb R^2)}.
\]
For \(g\) with these fixed \(L^1,L^2\) bounds the borderline two-dimensional estimate is
\[
  \int_{\mathbb R^2}\frac{|\widehat g(X)|}{|X|}\,dX
          \le C_s\bigl[1+\sqrt{\log(2+\|g\|_{H^s})}\bigr].                \tag{9}
\]
Use \(|\widehat g|\le\|g\|_1\) for \(|X|<1\). On \(1<|X|<L\), Cauchy–Schwarz gives \(C\|g\|_2\sqrt{\log L}\). On \(|X|>L\) it gives \(C_sL^{-s}\|g\|_{H^s}\). Set \(L=(2+\|g\|_{H^s})^{1/s}>1\).

By (4), both absolute interference integrals over \(E_j\) are bounded by the corresponding full-plane integrals with weight \(C/(1+|y|)\). Scaling \(X=k\delta_j y\) gives
\[
 \int_P\frac{|\widehat g_j(k\delta_j y)|}{1+|y|}\,dy
      \le \frac1{k\delta_j}
             \int_{\mathbb R^2}\frac{|\widehat g_j(X)|}{|X|}\,dX.
\]
Equations (4), (6), (8) and (9) therefore imply for each fixed \(s>0\)
\[
      c_1\delta_j^{-2}-C\delta_j^2
          \le C_s\delta_j^{-1}
             \bigl[1+\sqrt{\log(2+\|f_j\|_{H^s})}\bigr]+C .
\]
For all sufficiently large indices with finite \(H^s\) norm this gives \(\log(2+\|f_j\|_{H^s})\ge c_s\delta_j^{-2}\). The same inequality holds with the extended infinite norm, proving (2). An unbounded sequence of circumradii has a subsequence tending to infinity, so (3) implies the asserted common housing.

The angular scale in this proof controls single-beam concentration, not movement of the bounded material. If both inner and outer bodies grow, estimate (4) can lose its uniform constant. If the angular profiles develop sufficiently large Sobolev norms, (2) is only a necessary condition for escape. The result does not assert existence of exact matches in the common housing.
