# Real factors on the distance cone and the shape of a sextic physical wall

## Statement

Fix any original three-dimensional sound-soft CB experiment with the unit plane \(e^{ikd\cdot x}\) and full complex far field. Suppose the physical outgoing correction has a single-valued continuation to real punctured space with just one genuine singularity \(c\), of unrestricted type. Let a regular open patch of the complete wall of any realization lie on an irreducible complex algebraic hypersurface \(Y\) defined over the reals. Translate \(c\) to zero and put \(Q=z\cdot z\). Then \(\deg Y=2\ell\), and there is a real polynomial in \(z,r\) whose restriction on the positive lift of the physical wall vanishes and whose normal form is
\[
       A(z,r)=r^\ell+\sum_{j+2h<\ell} r^j H_{j,h}(z),\qquad r^2=Q .
\]
Each \(H_{j,h}\) is real homogeneous harmonic of degree \(h\). In the coordinate ring of \(r^2=Q\), a defining polynomial of \(Y\) is proportional to \(A(z,r)A(z,-r)\).

Consequently a sextic patch makes the **whole reference body** a body of revolution about a real line through the singularity. On the complete wall away from the singularity, in the translated coordinates \(x\), its physical equation satisfies
\[
     r^3+a r^2+b r+v\cdot x=0,\qquad
     r=|x|,\qquad v\in\mathbb R^3\setminus\{0\},\quad |b|\le |v| .
\]
If the prescribed incident direction is not parallel to \(v\), this one experiment determines the reference against every original smooth CB competitor. If the all-punctures square-center theorem and its degree-divisibility consequence are used, every finite set of genuine isolated singularities for a sextic-patch realization reduces to this singleton case. The axial case in the displayed coefficient range is left open here.

## Proof

Write \(X=\mathbb C^3\) and \(P\in\mathbb R[z]\) for an irreducible defining equation. A cutoff near the one singularity represents the exact physical far field by a smooth source supported in any ball about zero. The field is nonzero, since a vanishing correction would leave the nonvanishing plane on a sound-soft boundary. The point-support conditions already established in point-core-algebraic-wall-degree-five.md give, after scalar normalization,
\[
     P(z)=Q^\ell+\sum_{j+h<\ell} Q^j K_{j,h}(z),\qquad
                         Q|_Y\in\mathbb C(Y)^{*2}.
\]
The \(K_{j,h}\) are homogeneous harmonic polynomials of degree \(h\). This input came from the Newton polygons at the null conic and the radial square-root continuation and does not assume a finite multipole expansion. The remaining argument factors \(P\) on a different, fixed affine cone.

Let \(R=\mathbb C[z_1,z_2,z_3,r]/(r^2-Q)\). The preimage of \(Y\) has two distinct prime components of codimension one. Indeed the finite free double cover splits generically over \(\mathbb C(Y)\) into its two distinct roots; \(Q\) is not zero there since \(Y\) contains a genuine real disk. A height-one component over \(P=0\) maps onto \(Y\) by finiteness and dimension. Each component has multiplicity one since \(P\) is generically a simple equation and the cover is étale where \(r\ne0\). Each component is individually real. On an open real subdisk with \(Q>0\) either rational root of \(Q\) is real where regular; the subdisk is Zariski dense, as a maximal totally real smooth open piece of the complex surface. Thus either root is fixed by complex conjugation in \(\mathbb C(Y)\). The involution \(\iota:r\mapsto-r\) interchanges the two components.

We give the principality argument explicitly. Identify the distance cone with the rank-at-most-one matrices
\[
             M=\begin{pmatrix}
              r+z_3 & z_1+i z_2\\
              z_1-i z_2 & r-z_3
             \end{pmatrix}.
\]
The real structure is conjugate transpose. The map \((u,v)\mapsto uv^T\) from \(\mathbb C^2\times\mathbb C^2\) onto the matrix cone is, over the nonzero matrices, a locally trivial algebraic \(\mathbb C^*\)-bundle, with action \((u,v)\mapsto(su,s^{-1}v)\). On a chart with a chosen matrix entry nonzero, normalize the corresponding component of \(u\) to one to get an explicit trivialization. The excluded subspaces \(u=0\) and \(v=0\) have codimension two. The closure in \(\mathbb C^4\) of the preimage of either punctured component is therefore an irreducible divisor; it is generically a product with \(\mathbb C^*\), and these local products glue over a dense irreducible base. The polynomial ring in the four coordinates is factorial, so this closure has an irreducible polynomial generator \(B\). Its zero set is invariant under the action, so \(B(su,s^{-1}v)=s^n B(u,v)\) for some integer \(n\), by comparison of monomial weights and the fact that defining irreducible polynomials are proportional. Conjugation upstairs interchanges \(u\) and \(v\) and conjugates coefficients. Its polynomial transform has weight \(-n\) and defines the same divisor. Thus \(n=0\). Each monomial is a product of entries \(u_i v_j\). It follows that \(B\) is the pullback of an element of \(R\), since the image is precisely the determinant-zero cone. It can be made real by multiplying by a constant, since applying the real involution a second time gives the identity. The two generators are interchanged up to scalar by the deck involution downstairs: equivalently the lift of \(M\mapsto M(-r,z)=-\operatorname{adj}(M)\) is a linear swap of the two pairs followed by constant invertible matrices, so it preserves irreducibility of the pulled-back generators. The pullback of \(P\) has precisely these two simple irreducible factors by the bundle charts and the codimension-two exception. Descending their product gives \(P=C A\,\iota(A)\) in \(R\), \(C\) a nonzero constant. Choose the factor that vanishes on a smaller physical subdisk with \(r=+\sqrt{Q}\).

Filter \(R\) by weights \(w(r)=1,\ w(z_j)=2\). Its associated graded ring is \(\mathbb C[r,z]/(Q)\), because the highest weight part of the single defining relation \(r^2-Q\) is \(-Q\) and polynomial initial parts multiply. This graded ring is a domain and \(r\) is prime in it. The highest weighted part of \(P\) in \(R\) is exactly \(r^{2\ell}\), since each other term \(r^{2j}K_{j,h}\) has weight \(2j+2h<2\ell\). The involution preserves weights. Therefore the initial forms of \(A,\iota(A)\) have weight \(\ell\) and their product is proportional to \(r^{2\ell}\). Primality of \(r\) and constancy of the units (positive grading) imply each is proportional to \(r^\ell\). Normalize \(A\) to be monic in this leading term. For any representative of its lower terms of weighted degree strictly below \(\ell\), apply the usual homogeneous Fischer decomposition to the coefficients in \(z\) and replace factors \(Q\) by \(r^2\). Each replacement lowers the weight. This gives the normal form in the statement with real coefficients.

Off the singularity the connected smooth boundary is locally real analytic. One can use the smooth graph theorem of Malgrange on a nontrivial analytic real component of the continued total field vanishing there, as in one-spherical-real-phase-determines-every-physical-obstacle-with-an-algebraic-wall-patch.md. A component cannot vanish identically on a three-dimensional open set if chosen nontrivial; the far exterior contains the nondecaying plane. Rellich and unique continuation identify the continued germ with the physical field throughout the connected own exterior. Removing at most one point leaves the connected smooth two-manifold connected. The identity \(A(x,|x|)=0\) therefore extends over the entire punctured boundary, and \(P(x)=0\) extends over the whole boundary by continuity.

For \(\ell=3\) the only possible terms below \(r^3\) give
\[
          A(x,r)=r^3+a r^2+b r+c_0+v\cdot x .
\]
If \(v=0\), a physical wall disk has constant positive radius, so \(P\) vanishes on a real open sphere patch. The complex sphere is irreducible and such a patch is Zariski dense, which would force degree two. Thus \(v\ne0\). The ambient rotation group about the line through \(0\) in direction \(v\) preserves both factors' product, and hence the Cartesian equation \(P\). Its infinitesimal rotation field is tangent to the actual boundary at every regular point of \(Y\) on the boundary, since the tangent plane there is \(\ker dP\). Such points are dense in the punctured boundary, by real analyticity and the given regular disk. Tangency extends everywhere by smoothness, including a possible removed point. The flow of this vector field preserves the entire compact boundary, and therefore also the bounded material, by the connected exterior and the one-sided embedded boundary. In particular a true meridian disk away from the axis is available. Nonaxial single-plane uniqueness for any such reference and every original competitor was proved in nonaxial-body-of-revolution-singleton.md, native return 20261129T093242Z_511638d98218. The incident plane here is the prescribed plane of that theorem.

In meridian coordinates \(\mu=v\cdot x/(|v|r)\), on a nonempty regular arc of nonconstant radius,
\[
             \mu=-\frac{r^3+a r^2+b r+c_0}{|v|r}.
\]
A constant-radius arc generating an open wall disk would again force degree two. The rational graph has a radial-zero place with a pole of \(\mu\) when \(c_0\ne0\). When \(c_0=0\), the value there is \(-b/|v|\). The independently checked result in small-source-balls-algebraic-meridians.md excludes a source in a sufficiently small ball for either a pole or a value outside the closed interval \([-1,1]\), for every angle of the prescribed plane. The single genuine singularity supplies such a source for every radius, so \(c_0=0\) and \(|b|\le|v|\). The last conditional deduction uses \(4\nmid6\) and divisibility-of-an-algebraic-wall-degree-by-the-real-directions-between-physical-punctures.md. It requires no further restriction on the unknown competitor.

