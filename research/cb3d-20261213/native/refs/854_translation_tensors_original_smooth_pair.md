# A direction-independent spectral exclusion at a fixed nested pair

## Statement

Each original solid herein is a nonempty bounded path-connected open subset of real three-space. Its entire boundary is a compact connected embedded \(C^\infty\) surface. In local boundary charts the solid occupies one open side, and its own full exterior (the complement of its closure) is connected. All ambient isotopy types are admitted. Use sound-soft scattering in three dimensions with the unit incident plane \(e^{ikd\cdot x}\), \(k>0\), \(d\in S^2\). Write \(F(\theta)\) for the actual complete column in the convention \(s(r\theta)=e^{ikr}F(\theta)/(4\pi r)+O(r^{-2})\). For any original body \(C\), write \(q=\partial_{\nu_C}U_C\) with solid-to-fluid normal and \(P=\int_{\partial C}\nu_C |q|^2\). Then
\[
 P={k^2\over 8\pi^2}\int_{S^2}(\theta-d)|F(\theta)|^2\,d\theta,\qquad
 \int_{\partial C}\nu_C q^2=-2ik\,d\,F(-d),\qquad P\cdot d<0. \tag{1}
\]
For \(X(x)=d\times(x-o)\), every \(o\), one also has \(\int_{\partial C}(X\cdot\nu_C)q^2=0\). These are single-experiment identities.

For a fixed strictly nested original pair \(\bar C\subset D\), let \(W=D\setminus\bar C\). Let \(E\) be the real Dirichlet eigenspace of this shell at \(k^2\); the conclusions apply with arbitrary topology. For \(v\in\mathbb R^3\) and \(f,g\in E\) define the intrinsic symmetric form
\[
 B_v(f,g)=\int_{\partial C}(v\cdot\nu_C)\,\partial_{\nu_C}f\,\partial_{\nu_C}g .
\]
If the pair matches at the specified plane, \(E\) contains a real plane \(L\), with a basis \(u,w\) obtained from the real and imaginary components of one constant rephasing of the actual pressure. In this basis, simultaneously for all \(v\),
\[
 [B_v|_L]=\tfrac12
 \begin{pmatrix}
 v\cdot P+2k|F(-d)|\,v\cdot d&0\\
 0&v\cdot P-2k|F(-d)|\,v\cdot d
 \end{pmatrix}. \tag{2}
\]
The \(F\) in this formula is the common complete column. Both normal conventions on the shell give the same products of normal derivatives. The same basis makes the form with weight \(X\cdot\nu_C\) a scalar matrix. The identities also hold with the outer wall and its solid-to-fluid normal replacing the inner wall.

In particular if \(\dim E=2\), the linear map \(\mathbb R^3\to\operatorname{Sym}(E)\), \(v\mapsto B_v\), has rank at most two. There is a unit \(v\perp d\) such that both eigenvalue branches through \(k^2\) have zero first derivative when only the inner solid translates in direction \(v\). If its rank is three, the pair cannot match at **any** direction at that frequency. Rank and this exclusion are invariant under basis changes. For a higher multiplicity (2) must hold on a compression, without any claim for the other eigendirections.

## Proof

For any outgoing solution \(Z\) in the exterior with boundary data \(b\) and normalized far field \(H\), Green's identity with the true total field gives
\[
 \int_{\partial C} b q=H(-d),\qquad
 \int_{\partial C} b\bar q=H(d)-{ik\over 8\pi^2}\int_{S^2}H\bar F .
\]
Indeed, apply the identity on the domain between the solid and an enclosing sphere, taking the flux \(\partial_rZ\,V-Z\partial_r V\) on the sphere for \(V=U,\bar U\). The wall flux is \(bq\) or \(b\bar q\). The outgoing–outgoing flux vanishes at infinity. The outgoing–incoming spherical flux contributes \(2ik(4\pi)^{-2}\int H\bar F\). The plane contribution for \(e^{-ik\omega\cdot x}\) is \(-H(\omega)\) by the outgoing free-space Green representation on the enclosing sphere (equivalently the plane far-field coefficient of its Cauchy layers). These formulas include the conjugations and signs for the normalization in the statement.

For constant real \(v\), take \(Z=v\cdot\nabla U-ik(v\cdot d)U\). Its plane cancels identically and its remaining differentiated outgoing field is outgoing, with \(H(\theta)=ik\,v\cdot(\theta-d)F(\theta)\). On the wall \(b=(v\cdot\nu_C)q\). Substitution gives both vector identities. The column is nonzero: otherwise Rellich forces \(U=e^{ikd\cdot x}\) in the connected exterior, contradicting its zero boundary trace. Its continuity and \(\theta\cdot d<1\) off \(d\) now give strict negativity. The rotation field \(Z=X\cdot\nabla U\) annihilates the plane, commutes with the Helmholtz operator, and has H equal to the tangential rotational derivative of \(F\) plus the translation term \(-ik(d\times o)\cdot\theta\,F(\theta)\). Both vanish at \(-d\). Consequently the \(q^2\)-integral with this weight vanishes.

At a match Rellich gives the same physical field outside the outer body. Its continuation from the inner solid across the smooth outer wall is the physical inner field throughout \(W\). It vanishes on both boundaries, so belongs to the complexification of \(E\). Its real and imaginary parts on \(W\) are linearly independent. Otherwise the imaginary part of a constant rephasing would vanish on an open set and throughout the inner exterior by unique continuation. The imaginary part of the rephased incident plane there takes values of modulus one arbitrarily far out while the scattered field is \(O(1/r)\). Choose a constant rephasing to make the coefficient \(-2ik F(-d)\) in the complex-square moment real and nonnegative, choosing any rephasing if it vanishes. Separating real and imaginary parts of the complex square and using the absolute-square moment yields (2) and its rotation assertion. On the outer boundary the traces and conormals agree from both sides for the physical continuation. For constant \(v\), equality of the inner and outer forms also follows for *all* pairs of shell eigenfunctions by the translation Rellich identity, applying the second Green identity to \(v\cdot\nabla f,g\) on \(W\).

Choose a unit \(v\) orthogonal to both \(d\) and \(P\). Then the form vanishes on \(L\). At multiplicity exactly two this is the whole eigenspace. Under rigid translation of the inner obstacle the pullback to the fixed domain is a real analytic form family for small real translation time, using a smooth spatial vector cutoff equal to the translation near the inner obstacle and zero near the outer one. The first derivatives of the isolated eigenvalue cluster are the eigenvalues of the Hadamard form on an orthonormal basis of \(E\). The outward normal of \(W\) on the inner solid is \(-\nu_C\), so this form is \(+B_v\). This last formula can also be obtained by differentiating the Dirichlet condition and applying Green's identity against each fixed eigenfunction; no differentiation of a split eigenvalue across distinct directions is assumed. Thus both first derivatives vanish. Formula (2) has image contained in the two-dimensional diagonal subspace in a single basis, with actual rank equal to the dimension of the real span of \(P\) and \(2k|F(-d)|d\), proving the stated spectral exclusion.
