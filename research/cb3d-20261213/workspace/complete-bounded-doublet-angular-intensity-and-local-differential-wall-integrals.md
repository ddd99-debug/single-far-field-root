# Scattering intensity from local differential integrals on either wall of a Dirichlet doublet

## Statement

Let \(\overline A\subset B\) be a strictly nested pair of nonempty bounded connected three-dimensional sound-soft materials with smooth compact connected complete walls, one-sided materials in boundary charts, and connected individual exteriors. Allow any genus. Put \(W=B\setminus\overline A\). Suppose at \(k>0\) its real Dirichlet eigenspace for \(k^2\) has dimension two. Fix any ordered real basis \(\phi_1,\phi_2\). On either complete wall \(\Gamma\) use the solid-to-fluid normal of its own material, the jets of the modes from within \(W\), and \(q_i=\partial_\nu\phi_i\). Write \(D=\nabla/(ik)\). For real even sphere polynomials \(P\) and real odd sphere polynomials \(R\) define
\[
 T(P)=-\tfrac12\int_\Gamma[q_1P(D)\phi_2-q_2P(D)\phi_1],\qquad
 C(R)_{ij}=\tfrac1{2i}\int_\Gamma[q_iR(D)\phi_j+q_jR(D)\phi_i].               \tag{1}
\]
Every integral is against surface area. Even and odd mean parity under the central inversion of the argument. Both forms, including the full real symmetric two-by-two matrix \(C(R)\), are independent of which wall is used.

Suppose the two bodies give the same complete complex far field \(F\) for a coefficient-one plane with unknown direction \(d\), in the convention \(e^{ikr}F(\theta)/(4\pi r)\). The numbers and matrices (1) alone yield the following conclusions.

1. The even functional determines the unordered axis \(\{d,-d\}\) and the normalized antipodally even intensity. More explicitly, let \(T_n(e)=T((e\cdot\theta)^{2n})\). Its pointwise limit is zero except at \(d,-d\), where it equals the same number \(s\ne0\). Writing \(M=\int|F|^2\,d\sigma\) and \(g(\theta)=(|F(\theta)|^2+|F(-\theta)|^2)/(2M)\), one has
\[
 g(e)=\lim_{n\to\infty}\frac{2n+1}{4\pi}
       [(e\cdot d)^{2n}-T_n(e)/s]                                                  \tag{2}
\]
in every fixed \(C^j(S^2)\). For all sufficiently large \(n\) the maximizers of \(|T_n|\) are a single antipodal pair. Choose its point \(e_n\) close to \(d\). In the round metric,
\[
 n^2\exp_d^{-1}(e_n)\longrightarrow-\pi\nabla_S g(d).                            \tag{3}
\]
For any \(N\ge1\), the form \((P,Q)\mapsto-T(PQ)/s\) on even sphere polynomials of degree at most \(2N\) has exactly one negative eigenvalue and all remaining eigenvalues strictly positive. An exact kernel in any of these matrices, using a basis of restrictions on the sphere, rules out a match for every incident plane.

2. The real span of all \(C(R)\) has dimension at most two. Those with \(R(d)=0\) are all multiples of a single definite matrix. This includes the possibility that they all vanish. Rank three, or a nonzero nondefinite matrix from such a vanishing test, excludes the corresponding match. If \(F(-d)=0\) the full span has dimension at most one.

3. The local integrals determine the *full* normalized intensity \(h=|F|^2/M\) on the observation sphere, including its odd part. If all \(C(R)\) with \(R(d)=0\) vanish, then \(h=g\). Otherwise, the data also determine the oriented incident direction and the projective complex line of the physical shell field in the chosen real basis. More precisely this latter case occurs exactly when \(h\) has a nonzero odd part. The conclusions require neither an exterior solve nor translated or rotated Cauchy data to evaluate the defining functionals.

These are necessary conditions at an actual match and conditional reconstruction from the eigenspace of the bounded shell. Historically the first translation pressure and the full degree-two current tensor are known. Recovery from a two-dimensional space of solution germs on a separating collar is also known using linear plane tests and the flux of moved fields. Here the all-order real matrix factors, their inertias, the direction asymptotics and the intensity recovery use only equal-point differential integrals (1) of the unlabelled real modes on a wall. No absolute far-field phase is inferred from the scalar intensity. The original conjecture remains open.

## Proof

Use polynomial representatives with the indicated parity, obtained by symmetrizing in the variables. These definitions factor through sphere restrictions. A polynomial zero on the unit sphere is divisible by \(X_1^2+X_2^2+X_3^2-1\): divide as a monic quadratic in \(X_3\), then evaluate the linear remainder at both real roots over the open unit disk. The corresponding operator vanishes on every Helmholtz mode. Even representatives act by real operators and odd representatives by purely imaginary ones. Green's formula on \(W\), where every \(\phi_i\) has zero Dirichlet trace, gives \(\int_{\partial W}(\partial_{n_W}\phi_i)P(D)\phi_j=0\) for every polynomial. The two physical normals on the walls have opposite signs relative to \(n_W\), proving wall independence. Smooth boundary regularity gives all the one-sided jets in (1).

At a match Rellich's lemma identifies the two physical fields outside \(B\). The total field \(U\) of \(A\) vanishes on both walls and restricts to \(z_1\phi_1+z_2\phi_2\) on \(W\). Its real and imaginary parts there are independent. Otherwise a constant rephasing would be real throughout the connected exterior of \(A\) by unique continuation, whereas its incident plane has nonvanishing imaginary part along a sequence to infinity, where the scattered field decays. In particular \(\Delta=\operatorname{Im}(\bar z_1z_2)\ne0\). Set \(Q=(\operatorname{Re}(\bar z_i z_j))_{ij}\). It is positive definite and \(\det Q=\Delta^2\). The physical column is nonzero for a nonempty sound-soft body, by Rellich and the fact that the incident plane never vanishes. It is analytic on the observation sphere. Hence \(M>0\) and \(g>0\) on a dense open set.

For completeness, for outgoing \(Z\) with trace \(b\) on \(\partial A\) and far amplitude \(H\), the two wall identities are
\[
 \int bq=H(-d),\qquad
 \int b\bar q=H(d)-\tfrac{ik}{8\pi^2}\int H\bar F\,d\sigma,\qquad q=\partial_\nu U.
\]
They follow by pairing \(Z\) with \(U,\bar U\) by the bilinear Green formula in the truncated exterior. The outer outgoing-outgoing Wronskian vanishes. Pairing the incident planes gives the evaluation at \(-d,d\) by the exterior Green representation. With \(\bar U\) the incoming-outgoing flux gives \(2ik/(16\pi^2)\) times the angular pairing, with the displayed sign on solving for the inner wall integral. The full first-pressure derivation with these conventions is supplied in the accompanying proof. For any real polynomial \(L\), apply these identities to \(Z=(L(D)-L(d))U\): the plane cancels exactly, derivatives commute with Helmholtz, and differentiated outgoing asymptotics give \(H=(L(\theta)-L(d))F\). The power asymptotics can also be differentiated via the smooth-layer representation on an enclosing sphere. In particular \(H(d)=0\). Put \(\gamma=k/(16\pi^2)\), \(s=-\gamma M/\Delta\). On expanding the wall pairings in the real basis, one obtains
\[
 \begin{split}
 T(P)/s&=P(d)-\int P h\,d\sigma &&(P\text{ even}),\\
 z^t C(R)z&=2iF(-d)R(d),&
 \int Rh\,d\sigma-R(d)&=\frac{\operatorname{tr}(C(R)Q/\Delta)}{2s}
       &&(R\text{ odd}).
 \end{split}                                                                    \tag{4}
\]
Indeed \(\operatorname{Im}\int\bar q P(D)U=-2\Delta T(P)\) and \(\operatorname{Im}\int\bar q R(D)U=\operatorname{tr}(C(R)Q)\). The bilinear odd pairing is \(i z^t C(R)z=-2F(-d)R(d)\). This fixes the signs independent of the choice or scaling of the real modes.

For \(P=(e\cdot\theta)^{2n}\) denote the convolution of its kernel with \(g\) by \(K_n g(e)\). Its mass is \(4\pi/(2n+1)\) and, off any fixed neighborhoods of the two poles, its normalized kernel decays exponentially. The normalized kernels therefore approximate the identity on continuous even functions, uniformly by uniform continuity. They commute with rotation vector fields, which span tangent spaces and generate all \(C^j\) norms on the compact sphere, so the convergence applies to all the derivatives in (2). In particular \(K_ng=O(1/n)\) in every fixed \(C^j\). This proves the claimed point limits, (2), and \(\|T_n\|_\infty\to|s|\).

At a maximizer in the hemisphere about \(d\), \(T_n/s\) is positive for large \(n\) because of its value at \(d\) and the uniform smallness of \(K_ng\). If \(\alpha\) is its distance to \(d\), comparison with \(d\) yields \(\cos^{2n}\alpha\ge1-O(1/n)\). The critical point equation then gives \(2n\cos^{2n-1}\alpha\sin\alpha=O(1/n)\), so \(\alpha=O(n^{-2})\). In normal coordinates of this cap the Hessian of \((e\cdot d)^{2n}\) is \(-2nI+o(n)\) uniformly and that of \(K_ng\) is \(O(1/n)\). Strict concavity gives at most one maximizing point there. Antipodal symmetry supplies the other. The gradient equation in the same coordinates is \(2n\exp_d^{-1}(e_n)=-\nabla K_ng(d)+o(1/n)\). To see the error at this precision, use \(\nabla_y \cos^{2n}|y|=-2ny+O(n^2|y|^3)\) for \(|y|=O(n^{-2})\), and the \(O(1/n)\) Hessian bound for \(K_ng\). Since \(n\nabla K_ng(d)\to 2\pi\nabla g(d)\), (3) follows.

On each finite even polynomial space the form in part 1 equals the positive definite Gram form \(\int PQg\) minus \(P(d)Q(d)\). The constant function has square zero and pairs nontrivially with \((d\cdot\theta)^2\), since its \(g\)-mean is strictly less than one. Hence the form has both signs. It is positive definite on the codimension-one space \(P(d)=0\). Dimension counting for inertia now gives exactly one negative and all other eigenvalues positive.

For a real symmetric matrix \(S\), writing \(z=a+ib\) and \(V=[a\ b]\), the kernel of \(S\mapsto z^tSz\) consists exactly of \(S\) for which \(V^tSV=\lambda I\). Since \(V\) is invertible and \(Q=VV^t\), these are multiples of \(Q^{-1}\). The second identity of (4) gives part 2 by factoring odd polynomials modulo the codimension-one subspace \(R(d)=0\). If the matrices of all vanishing tests are zero, the last identity gives \(\int Rh=0\) on that subspace. Continuous odd tests vanishing at \(\pm d\) are uniform limits of such polynomials: approximate by odd polynomials and subtract their value at \(d\) times \(d\cdot\theta\). Thus the odd part of \(h\,d\sigma\) is supported on the pair, and continuity of its density forces it to vanish. Conversely, when the odd part vanishes, the trace of \(C(R)Q\) is zero for every vanishing test. It lies on the line \(\mathbb R Q^{-1}\) before taking the trace, which forces \(C(R)=0\).

Otherwise choose one nonzero matrix from a vanishing test and select its sign to obtain \(S>0\). Both the space of vanishing odd tests and the even scalar \(s\) are independent of the choice between the two poles. The local integrals now give
\[
 G=\sqrt{\det S}\,S^{-1}=Q/|\Delta|,\qquad J=-\operatorname{sign}(s)\,G=Q/\Delta .
\]
The known odd functional \(R\mapsto\operatorname{tr}(C(R)J)/(2s)\) is represented by a unique odd signed measure, by (4) and density of the odd polynomials in the continuous odd functions. Its smooth density is \((h(\theta)-h(-\theta))/2\) and its two atoms are \(-1/2\) at \(d\) and \(+1/2\) at \(-d\). Here we use the odd representative of a functional on odd tests. Its Lebesgue decomposition therefore recovers the orientation and the missing smooth density. Finally a positive definite real two-by-two \(S\) has two conjugate isotropic lines over \(\mathbb C\); these have opposite nonzero signs of \(\operatorname{Im}(\bar z_1z_2)\), unchanged by multiplying a representative by a nonzero complex number. The sign \(-\operatorname{sign}(s)\) selects the physical line. Changes of real basis act by congruence on the odd forms and by determinant on the alternating one, preserving the recovered geometric data.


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
