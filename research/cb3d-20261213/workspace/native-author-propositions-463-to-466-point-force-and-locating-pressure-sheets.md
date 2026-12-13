# Proposition 463. A measured point force in a positive stress on the whole value plane

## statement

For the one true exterior let \(s=U-p\) and, for any real \(\gamma\), take the real scattered quadrature
\[
 h=\Re(e^{-i\gamma}s),\qquad
 Y=(\Re U,\Im U)/h,\qquad G_D=Y_*[h^2(\nabla Y_i\cdot\nabla Y_j)\,dx]
\]
on \(G_D^{\rm fluid}=\mathbb R^3\setminus\bar D\) where \(h\ne0\). Here \(G_D\) denotes the matrix measure only in this proposition. It is locally finite and absolutely continuous on the entire value plane, positive definite in density almost everywhere on the open image of the regular points. Identifying real vectors with complex numbers,
\[
       \operatorname{div}G_D
       =\tfrac12\big(e^{-i\gamma}F_D(-d)+e^{i\gamma}F_D(d)\big)\delta_0 .
                                                                    \tag{463.1}
\]
One can choose the force nonzero. The same formula holds on the physical filled exterior at a match with its common field, denoting that stress by \(G_E\). For either body there,
\[
       G_D=G_E+
          \tfrac12{\cal J}\,D^2\!\left(\sum_W H_{W,h}\right){\cal J}^t ,
                                                                    \tag{463.2}
\]
where the sum is over the bounded nonzero components of its own field outside \(E\) and \(H_{W,h}\) is exactly Proposition 462. If there is a missing open room on this side the added term is nonzero. Its projections in every unit direction \(\eta\) satisfy
\[
 (\eta\cdot z)_*\big[\eta^t(G_D-G_E)\eta\big]
       =\sum_W {\cal A}_W((\eta\cdot(\Re U,\Im U))\wedge h)\,dt .    \tag{463.3}
\]
The right coefficient is strictly positive in that case and the measure is along the entire real line. Formula (463.3) projects the added part only, without subtracting two individually infinite projected integrals.

## proof

The field \(h\) cannot be identically zero. Otherwise its outgoing asymptotic along each real ray at two radial phase sequences makes \(F_D=0\), impossible for the nonempty sound-soft wall. It is independent of both true quadratures jointly by its decay and their incident-plane behavior. By analytic continuation the same independence holds on every open part of the own fluid. On bounded \(Y\)-sets, \(h\nabla Y_i=\nabla U_i-Y_i\nabla h\) is bounded and the preimage is spatially bounded, since \(|U|\to1\) and \(h=O(1/|x|)\). This gives local finiteness.

For the rank assertion choose \(\omega\) nonparallel to \(d\) with \(F_D(\omega)\ne0\). At \(x=r\omega\) let \(kr+\arg(e^{-i\gamma}F_D(\omega))\) tend to \(\pi/4\) modulo \(2\pi\). The gradients of \(\log|U/h|\) and of the local argument of \(U/h\) tend respectively to \(k\omega\) and \(kd\), by the differentiated outgoing expansion and \(\nabla U/\!U=ikd+O(r^{-1})\). Thus some two-row minor of the spatial differential is nonzero. After clearing \(h\) the minors are real analytic on the entire connected own fluid. Rank two holds almost everywhere there away from the zero set of \(h\), also null. Submersion charts and the positive Gram matrix give the density assertions.

Write \(U_1=\Re U,\ U_2=\Im U\). Each vector \(X_i=h\nabla U_i-U_i\nabla h\) has zero divergence. Test against a compact smooth function \(\psi(Y)\), first cutting off for \(|h|<\epsilon\) with transition through \(2\epsilon\). On its support where \(Y\) is bounded, \(X_i=O(|h|)\). Thus the cutoff derivative costs a bounded integrand on a shrinking set of vanishing volume. Integration by parts and the true frontier values \(U_i=0\) give
\[
          \int \nabla\psi\cdot d(G_D)_{i\bullet}
                      =-\psi(0)\int_{\partial D}h\,\partial_\nu U_i\,dS.
\]
At wall points with \(h=0\) the boundary flux is zero, so no assumption on the area of those points is necessary. Since \(h=-\Re(e^{-i\gamma}p)\) on the wall, the physical layer formula gives (463.1). The optical theorem gives \(\Im F_D(d)>0\), so the force cannot vanish identically as a function of \(\gamma\).

The filled exterior has the common smooth face traces and, at an exposed crossing, a Lipschitz edge as in Proposition 253. The fields are bounded with bounded first derivatives in each adjoining physical exterior. The divergence calculation therefore applies there too, using the true filled conormal, whose outgoing layer has the same measured FF4. The relative frontier of \(E\) in the own fluid lies on the other wall and has zero total. The part omitted from \(E\), up to null sets, consists of whole bounded nonzero components in the own fluid. Each contributes by (462.1). The number is finite since each contributes a nonzero \(H^1_0\) Dirichlet trial at \(k^2\) supported in a bounded housing, with the trials mutually orthogonal in both norm and energy. This proves (463.2) using each own field on its actual hidden portions.

Finally project a component's \(\eta\)-quadratic form. For \(a=\eta\cdot(U_1,U_2)\), coarea in \(a/h\) gives, at almost every \(t\), the integral of \(|h||\nabla(a-th)|\) over \(a-th=0,\ h\ne0\) in \(W\). For \(t\ne0\) replace \(|h|\) on this surface by \(|a|/|t|\) and use (461.2) on \(a\wedge(a-th)\). The result is the constant \({\cal A}_W(a\wedge h)>0\). This proves (463.3). In particular the missing positive tensor has zero divergence despite its nonzero projection on every line. Neither the point force nor finiteness on compact value sets makes it a finite measure on the plane.

# Proposition 464. The small-value coefficient for decaying real tests separates the complete one-sided wall from two-sided zeros

## statement

In a true original exterior take any smooth real Helmholtz solution \(h\) up to the wall with \(h=O(1/|x|)\). Let \(G_{D,h}\) be the positive measure of Proposition 463 and interpret it as zero for \(h=0\) identically. Let \(S_D\) be the union of regular interior two-dimensional zero patches of \(U\) at which \(|\nabla U|>0\). Write \(\Gamma=\partial D\). One has
\[
 M_D(h):=\lim_{\epsilon\downarrow0}\frac{\operatorname{tr}
                       G_{D,h}(B_\epsilon(0))}{\epsilon}
   =\int_\Gamma |h||\nabla U|\,dS+
                    2\int_{S_D}|h||\nabla U|\,dS.                   \tag{464.1}
\]
Both integrals are finite. Only the true fluid is integrated. In contrast the first angular moment of the same trace has limit
\[
 \lim_{\epsilon\downarrow0}\frac1\epsilon\int_{0<|z|<\epsilon}
          \frac{z}{|z|}\,d\operatorname{tr}G_{D,h}(z)
                    =\int_\Gamma h\,\partial_\nu U\,dS,              \tag{464.2}
\]
using complex notation for the real plane. This latter quantity is the point force obtained by the proof of Proposition 463, and is determined on the free end by the two fields.

## proof

For \(h\) nontrivial all preimages used for \(\epsilon\le1\) lie in a fixed bounded housing by decay and the incident plane. Away from \(h=0\),
\[
 h^2|\nabla(U/h)|^2=|\nabla U-(U/h)\nabla h|^2 .
\]
Within \(|U|<\epsilon |h|\) the difference from \(|\nabla U|^2\), after integration and division by \(\epsilon\), tends to zero by bounded derivatives and vanishing volume of the shrinking sets in the fluid. The same holds with the unit angular factor. For small compact charts the remaining measures are bounded by a sum of positive scalar measures
\[
 \epsilon^{-1}\mathbf 1_{\{|f|<C\epsilon\}}|\partial_j f|^2\,dx
\]
for the two real components \(f\) of \(U\), extending smoothly in a wall chart and using a bound \(C\) on \(|h|\). As in the local part of Proposition 299, the scalar measures have weak limits carried by regular zero graphs with \(\partial_j f\ne0\), absolutely continuous there relative to area. On each coordinate line change variables on intervals of nonzero derivative. The sum of the maxima of \(|f'|\) on these intervals is bounded by \(2\|f'\|_\infty+\int |f''|\). This gives domination for the interval sum and transverse integration, and a vanishing limit at a critical endpoint. Thus no mass of the joint test is lost to points with zero gradient of both components.

On an interior regular graph of one component the other component is real analytic along it. Unless zero on a whole local patch it vanishes on an area-null set. Hence only the stated regular common sheets and the regular physical wall contribute. In signed normal distance \(t\), \(U=t b+O(t^2)\), \(b\ne0\), and \(|\nabla U|=|b|\) at zero. On a small regular chart set \(t=\epsilon z'\). The resulting normal interval tends almost everywhere in the scaled variable to \(|z'||b|<|h|\), using one side on the physical wall. Its length is bounded uniformly on smaller regular charts since \(|U|\ge c|t|\). Where \(h=0\) on the sheet the limiting length is zero. Integration gives the two terms in (464.1). The opposite sides have opposite angular factors, whereas the wall gives \(\operatorname{sgn}(h)b/|b|\) with \(b=\partial_\nu U\). This proves (464.2). The scalar majorants justify localization over all regular charts by applying the calculation to any weak subsequential limit on the housing. Taking \(C\) fixed in the same local calculation for the strip \(|U|<C\epsilon\) also gives finiteness of the unweighted surface integrals of \(|\nabla U|\).

The last assertion follows from the second Green identity for \(h,U\) on a truncated own exterior. The flux on a free sphere uses only their free-end germs. It is the unsigned zeroth angular coefficient in (464.1) that retains the interior sheets.

# Proposition 465. Three orders of Euclidean derivatives suffice to locate every pressure sheet from the positive coefficients

## statement

Use the real and imaginary parts of \(s=U-p\), and of all their Euclidean translation and rotation derivatives in ordered words of length at most three. Include the empty word. Write \(J_s(x)\in\mathbb R^m\) for this fixed finite list, using the three translations \(\partial_j\) and three rotations \((e_j\times x)\cdot\nabla\) about a common origin. For real \(c\in\mathbb R^m\) put \(h_c=c\cdot J_s\). These are mathematical tests made from the scattered field of the **one** incident wave. They solve the real Helmholtz equation and decay as \(O(1/|x|)\). Their free-end germs are determined by the original FF4.

For any original body, the function of real coefficients
\[
                       c\longmapsto M_D(h_c)                         \tag{465.1}
\]
determines the whole original wall and solid uniquely. In particular if two different bodies gave the same plane column, some real test built by the same order-three formula on their two actual fields would give different zeroth coefficients (464.1), although every corresponding first coefficient (464.2) would agree. This is a recovery statement from (465.1). Availability of that function from FF4 is a separate issue.

## proof

Each generator commutes with the equation. The usual differentiable outgoing expansion, or the layer representation on a free sphere, shows the decaying property. A rotation differentiates only the angular variables of the expansion and a translation has bounded coefficients on the end. Rellich uniqueness fixes the germs there.

At any point with \(U=0\) the vector \(J_s\) is nonzero since \(s=-p\). We first recover the point from the real projective class \([J_s]\). Consider gradients of the real words of lengths at most two. Their three components and all three components of \(x\times\nabla f\) for each such word \(f\) are in the list. Two of the gradients are independent. In fact some \(f\) of length at most one has nonzero gradient \(g\), since if the first derivatives vanish the trace of the complex Hessian of \(s\) is \(-k^2s\ne0\). If all the indicated gradients are parallel to \(g\), the rows of \(\nabla^2 f\) are parallel to \(g\). By symmetry its image lies in \(\mathbb Rg\). For a generator \(x\mapsto Bx\) with \(B\) skew and \(B^t g\ne0\) the further gradient
\[
                 \nabla((Bx)\cdot\nabla f)=(\nabla^2 f)Bx+B^tg
\]
is then not parallel to \(g\), a contradiction. These computations hold also at the true wall by smooth one-sided limits. Thus the equations for the two cross products determine \(x\) uniquely, since the kernel of either cross product in the unknown is its gradient line. The equations are unaffected by a common real scaling. On each chart using an independent pair the recovery is continuous. Now \(s(x)=-e^{ikd\cdot x}\) fixes the scale and sign exactly. This gives \(|J_s|\) and \(\nabla U=\nabla s+ikdp(x)\), including at points where \(\nabla s=0\).

Let \(\Gamma_+=\{x\in\partial D:|\nabla U(x)|>0\}\). On \(\Gamma_+\cup S_D\) push the measure
\[
         |J_s||\nabla U|\big(\mathcal H^2|_{\Gamma_+}
                                     +2\mathcal H^2|_{S_D}\big)
\]
to \(J_s/|J_s|\) and symmetrize it equally at opposite unit vectors. This is a finite measure by Proposition 464. Its spherical cosine transform, the integral of \(|c\cdot\omega|\), is precisely (465.1). This determines the entire even measure. For a direct proof take the distributional Fourier transform in \(c\). Off the origin the transform of \(|c\cdot\omega|\) is supported on the line in direction \(\omega\), with common nonzero constant times \(-2/r^2\) in the signed coordinate \(r\) there, by differentiating \(|r|\) twice before the one-dimensional Fourier transform. Test with a smooth radial factor supported on an annulus with nonzero weighted integral and any smooth even angular function. This recovers its integral against the measure. This inversion is also used on a different set of coordinates in native record 52-RL7.

Recover \(x\) on the projective image by the preceding chart formulas, divide by the strictly positive recovered \(|J_s||\nabla U|\) and push to physical space. This yields exactly
\[
                  \mathcal H^2|_{\Gamma_+}+2\mathcal H^2|_{S_D}.       \tag{465.2}
\]
All operations are measurable, using finitely many gradient pair choices. In particular the multiplicities do not require a test of whether a point of analytic continuation is on the fluid side of an unknown sheet. The two sets in (465.2) are disjoint and countably smooth, so the weight-one portion is determined up to area zero. More explicitly, for two reconstructions with equal measure restrict \(\mathcal H^2\) to the union of their four countably smooth sets. This is a sigma-finite dominating measure, and equality of densities forces equality almost everywhere of the two weight-one sets separately. On each true boundary the nonzero conormal is open and dense by Cauchy uniqueness, and every wall neighborhood has a positive-area piece of that set. Its measure support therefore gives the complete smooth wall. The bounded material is fixed by that wall and the one-sided and connected exterior assumptions.

At a column coincidence all the \(h_c\) have matching free ends for the two bodies, so (464.2) agrees by Green's identity. The zeroth coefficient is continuous in \(c\) and is forced to differ on an open set of coefficients for a distinct pair. In particular no inference from the linear first coefficient to the absolute coefficient has been used.

# Proposition 466. What is contained in the constant line projections of the missing stress

## statement

Fix one original field and any collection of its bounded nonzero components \(W\) in the own exterior. Use the tests \(h_c\) of Proposition 465. For almost every real angle \(\eta\) the function
\[
          c\longmapsto
             \sum_W {\cal A}_W(\Re(e^{-i\eta}U)\wedge h_c)           \tag{466.1}
\]
determines the entire continuous function
\[
                    \sum_W|\Re(e^{-i\eta}U)|\,\mathbf 1_W
\]
extended by zero elsewhere in space. In fact the generic exceptional angles can be taken countable for each body. A dense family of good angles recovers the union of the components and the complex field on each up to an overall sign on that component, and determines the quadratic matrix of its two values everywhere. The coefficients in (466.1) are exactly the projection constants in (463.3) for the missing components there, using a real test in place of the single scattered quadrature.

The recovery also works by subtraction for the difference of two such functions (466.1), even when the two bodies have different fields in hidden fluid. For a distinct original match this difference cannot vanish for a common good angle when both collections consist of all components omitted by the common unbounded fluid.

## proof

The finiteness of the collections follows as in Proposition 463. Let \(a=\Re(e^{-i\eta}U)\) and
\[
                  \mu=\sum_W(\Delta+k^2)(|a|\mathbf1_W).
\]
By (461.2), twice (466.1) is the cosine transform of the projective evaluation measure obtained from \(|J_s|\mu\) as in Proposition 465. We check the scaling and point recovery on the entire measure, including the interior nodal sets of \(a\).

The real analytic function \(\Im(\bar p U)\) is nontrivial in the connected own fluid. Otherwise fix \(\omega\ne d\) with \(F_D(\omega)\ne0\). Then the imaginary part of \(e^{ikr(1-d\cdot\omega)}F_D(\omega)/(4\pi)\) would tend to zero, impossible. There are at most countably many heights \(t\) for which \(\Im(\bar p U)\) vanishes on an open part of the transverse plane at \(t\). Indeed cover the fluid by countably many open product boxes. In each such box vanishing on an open part of a slice implies vanishing on the whole slice there. These parameters are discrete inside the height interval by analyticity and nontriviality. Exclude all \(\eta\) modulo \(\pi\) having \(\cos(kt-\eta)=0\) at any such height. For every other angle the simultaneous interior zeros of \(a,\Re(e^{-i\eta}p)\) have zero area on the regular nodal surface of \(a\). A positive-area intersection in a lattice plane would make \(a\) vanish on an open part of the plane by analyticity, and there \(a=\pm\Im(\bar p U)\). The remaining interior critical zeros receive no mass by (461.3). On the frontier \(U=0\). At any frontier point where the standing plane also vanishes, the measure requires a separate scale check below.

At interior zeros with \(\Re(e^{-i\eta}p)\ne0\), \(\Re(e^{-i\eta}s)=-\Re(e^{-i\eta}p)\ne0\). At all frontier points \(s=-p\ne0\). Thus throughout a full mass set \(s\ne0\). The position reconstruction by two cross products in Proposition 465 used just this nonvanishing for the rank argument. Once \(x\) is recovered, if the standing plane is nonzero fix the scale by the displayed real equality. If it vanishes, use \(s=-p\), since this case occurs only on the frontier up to measure zero. Both operations depend only on the observed projective vector and \(x,k,d,\eta\), without needing to label the physical branch. Invert the cosine transform, divide by \(|J_s|\) and push forward to recover \(\mu\).

The compact distribution solving \((\Delta+k^2)v=\mu\) is unique, since a compact homogeneous solution is zero by its Fourier transform. It is therefore the stated continuous function. With a dense set of angles the squares give the three entries of the real quadratic matrix by polarization. Its positive trace locates the open union, and the values are fixed up to sign on each connected component by continuity and nonvanishing. In the subtraction assertion apply the same cosine inversion to a signed measure. The common point and scale recovery maps apply on both measures, so their difference gives the signed difference of the compact functions.

Finally relabel a distinct pair \(A,B\) so that \(B\setminus\bar A\) is nonempty. On this open set the function of \(B\) is zero. The \(A\)-field cannot vanish in the chosen real quadrature on that open set. Every nonzero point there belongs to a component omitted by the unbounded common fluid, since its relative frontier in \(G_A\) is a zero of \(U_A\). Thus the compact functions differ. This does not reconstruct the line constants from the outgoing experiment. It identifies precisely one piece of information lost in taking the divergence of the stress.
