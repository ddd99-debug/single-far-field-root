# A period obstruction to rotating a closed physical zero wall with the plane drift retained

## Statement

Use orthonormal coordinates with prescribed plane direction \(d=e_3\), real origin arbitrary, frequency \(k>0\) and incident wave \(p=e^{ikZ_3}\) up to the fixed normalization at that origin. Write \(\pi Z=(Z_1,Z_2)\). Fix an arbitrary angle \(0<\phi<\pi\), \(\sigma=e^{i\phi}\), \(s=\sin\phi\), \(c=\cos\phi\).

Let \(K\subset\mathbb R^3\) be a nonempty bounded smooth domain. Its shape and topology are unrestricted. On the entire closed exterior, including all its components, consider a smooth contour
\[
 Z(Y)=X(Y)+i sY,\qquad X\ \text{real},\qquad
                   J=\partial_Y Z,\quad \det J\ne0 .
\]
Smoothness up to the boundary means smooth one-sided charts admitting smooth local extensions. Take \(X=cY\) outside a compact set. This is a class of deformations described by a graph in the **imaginary** coordinates. More generally the graph admits \(X=cY+o(1)\) at infinity. Suppose
\[
                  b=\sigma^{-2}\det(J)J^{-1}e_3
                       \quad\text{is real}.                         \tag{1}
\]
There is **no** equality of all holomorphic polynomial two-form periods of \(Z(\partial K)\) and a compact oriented real surface cycle in \(\mathbb R^3\), even a finite linear combination with complex coefficients. Only the periods of
\[
             Z_3\bigl(n\cdot\pi Z\bigr)^j\,dZ_1\wedge dZ_2,
                   \qquad j=0,1,\ldots,                             \tag{2}
\]
for a single horizontal real unit vector \(n\) with \(h=\max_{\bar K} n\cdot\pi Y>0\) are needed. Such a vector exists for every nonempty domain.

In particular a smooth complete real zero wall cannot be carried to this boundary by a homotopy through a complex surface, or by a piecewise smooth homology of real dimension three in a complex surface. It suffices that the parametrizing maps of the swept chains have complex differential rank at most two, meaning that the complex span of the real tangent images has dimension at most two almost everywhere. This includes sweeping inside a regular common complex zero hypersurface of the physical field pair on any continuation, with the coordinate map into \(\mathbb C^3\) used on all pieces.

Here is the connection to the actual plane. On any such contour where a holomorphic Helmholtz solution \(U\) is continued put
\[
 w=e^{-ik Z_3}U(Z),\qquad A=\sigma^{-2}\det(J)J^{-1}J^{-t}.
\]
For the fixed normalization at infinity, a current of the form
\[
        \mathcal J=-k^{-1}\Im(\bar w A\nabla w)-C|w|^2              \tag{3}
\]
with \(C\) real divergence free can have nonnegative divergence on every local solution only if (1) holds and \(C=b\). Thus the obstruction applies also if the first-order correction is chosen freely within this class. For the undeformed rotation \(Z=\sigma Y\) this current with \(C=d\) has divergence \(s|\nabla w|^2/k\). Its zero flux at a Dirichlet wall motivates the attempted deformation. The obstruction is geometric. It does not require a size bound, or any hypothesis on the pressure or its zeros, or the existence of a competing wall. It does not settle the original uniqueness problem. In particular it gives no rule keeping only the sign on a single fixed solution, and no obstruction here for a folded imaginary projection.

## Proof

### The drift condition

The identity \(\operatorname{div}_Y(\det(J)J^{-1}a)=0\) for any constant vector \(a\) follows by expressing the three cofactor columns as cross products of gradients. The chain rule therefore takes the equation for the plane-divided field to
\[
           \operatorname{div}(A\nabla w)+2ik b\cdot\nabla w=0 .
\]
For real divergence-free \(C\) this gives
\[
 \operatorname{div}\mathcal J=
   -k^{-1}\Im(\nabla\bar w\cdot A\nabla w)
           +2\Re\bigl(\bar w(b-C)\cdot\nabla w\bigr).
\]
The value and gradient at a fixed point can be prescribed independently as arbitrary complex numbers and a complex three-vector. Indeed the functions \(\cos(k(Z_j-Z_j^0))\) and \(\sin(k(Z_j-Z_j^0))\) are entire solutions, where \(Z^0\) is the fixed point; \(J\) and the incident factor are invertible in the value and first derivative transformation. For a fixed gradient vary the value arbitrarily to conclude \(b=C\). At \(J=\sigma I\), \(b=e_3\) and \(A=\sigma^{-1}I\), proving the stated sign.

Now assume (1). Since \(J b=\sigma^{-2}\det(J)e_3\), its imaginary part gives \(s b\) parallel to \(e_3\). As \(b\) is nonzero this yields
\[
               \partial_{Y_3}\pi X=0 .                             \tag{4}
\]
Only (4) and the transverse limit at infinity will be used henceforth.

### Flatness at the support plane

Use the notation \(y=\pi Y,\ t=Y_3,\ V=\pi X-cy,\ \delta=h-n\cdot y\). Every vertical line with \(\delta<0\) is unobstructed on its whole length. By (4) and the end condition \(V=0\) on this open half-space, so all its derivatives vanish on the support plane from the exterior, also at the boundary by smoothness. In particular on \(\partial K\), uniformly,
\[
                  |V|\le C_0\delta^4,\qquad
                     |D V|\le C_0\delta^3.                          \tag{5}
\]
Indeed at points near the plane use smooth extensions on a finite cover of the compact contact set, taking finitely many smaller balls so the segment to the orthogonal projection on the plane lies within an extension chart. The projected point lies in the closed exterior and the extension there has zero derivatives through every order by agreement with the open half-space nearby. Taylor's formula on the segment gives (5). Off this neighborhood \(\delta\) on the compact surface is bounded away from zero. This proof assigns no common value to \(V\) on different bounded vertical intervals over the same base.

### A Cauchy integral at the extreme projection

Orient \(\partial K\) by the outward normal. If all periods in (2) were those of a real cycle \(S\), then for sufficiently large positive \(r\) one would have
\[
 I(r)=\int_{Z(\partial K)}
   \frac{\sigma^{-2}Z_3\,dZ_1\wedge dZ_2}
                  {(r-\sigma^{-1} n\cdot \pi Z)^3}
 =\int_S\frac{\sigma^{-2}x_3\,dx_1\wedge dx_2}
                  {(r-\sigma^{-1} n\cdot\pi x)^3} .               \tag{6}
\]
This uses the absolutely uniformly convergent expansion in reciprocal powers of \(r\) on both compact sets. On \(S\) the projected coordinate is in \(\sigma^{-1}\mathbb R\), disjoint from the positive ray. On the other cycle
\[
             \sigma^{-1}n\cdot\pi Z=n\cdot y+\sigma^{-1}n\cdot V.
\]
Its value can be real only when \(n\cdot V=0\), hence then is at most \(h\). Both sides of (6) are accordingly holomorphic near each point of the full interval \(r>h\). Equality continues down this interval, the right side staying bounded at \(h>0\).

In the left side let \(\epsilon=r-h>0\). On \(\partial K\) near \(\delta=0\), (5) gives
\[
 \begin{split}
  \sigma^{-2}dZ_1\wedge dZ_2&=dy_1\wedge dy_2+O(\delta^3),\\
  \left|(r-\sigma^{-1}n\cdot\pi Z)^{-3}
               -(\epsilon+\delta)^{-3}\right|
                        &\le C_1\delta^4(\epsilon+\delta)^{-4}.
 \end{split}
\]
The first error is measured in Euclidean area norm on the parametrizing surface. The second follows by comparison along a segment, taking \(\delta\) small so that \(|V|\le\delta/2\). Away from this region both integrands are uniformly bounded near \(r=h\) by compactness and the real-value test. The integrated error is therefore bounded. Taking the imaginary part and using Stokes in the **real** domain gives
\[
 \Im I(r)
      = s\int_{\partial K}\frac{t\,dy_1\wedge dy_2}{(\epsilon+\delta)^3}
                  +O(1)
      = s\int_K\frac{dY}{(\epsilon+\delta)^3}+O(1).                 \tag{7}
\]
There is an interior ball of fixed positive radius tangent at any chosen support point, by smoothness. Its slices at distance \(\delta\) from the supporting plane have area at least a positive constant times \(\delta\) for small positive \(\delta\). The last integral in (7) thus tends to positive infinity, for example already on \(\epsilon<\delta<2\epsilon\). This contradicts (6).

Finally, each form in (2) has exterior derivative a holomorphic three-form on \(\mathbb C^3\), vanishing upon pullback to every rank-at-most-two chain as in the statement. Stokes gives equality of the periods under the proposed homology. This proves the obstruction, including for multiple intervals of material or fluid on vertical lines and smooth support sets with no strict curvature hypothesis.
