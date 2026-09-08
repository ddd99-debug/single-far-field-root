# Scope and dependency boundary

This candidate proves an obstruction to an **auxiliary exact construction mechanism**. It is not a proof of universal fixed-incidence obstacle uniqueness and does not construct two obstacles with equal data. It shows that a finite outgoing spherical-multipole ansatz at one center cannot even be the exact scattered field of a nonempty admissible sound-soft obstacle for a coefficient-one plane wave.

The proof below uses elementary polynomial algebra, analytic continuation in one complex variable, the implicit/inverse function theorem, and the standard recurrence for spherical Hankel functions. All nontrivial reductions specific to the claim are proved. Retrieved papers about algebraic singularities and semialgebraic stratification supplied background only; no theorem from those papers is used as a black box.

# definition def:algebraic_germ

## statement

An analytic germ (b(t)) is algebraic over (\mathbb C(t)) if a nonzero polynomial (Q\in\mathbb C[T,Z]) satisfies (Q(t,b(t))=0). Real analytic germs are considered through their local holomorphic extensions. The algebraic germs form a field; a finite list generates a finite algebraic extension of (\mathbb C(t)). These assertions follow from the elementary transitivity and finite-degree properties of algebraic field extensions.

# lemma lem:exponential_algebraic_germs

## statement

Let (k\ne0) be real. If (h(t)) and (b(t)) are analytic germs algebraic over (\mathbb C(t)), and
\[
e^{ik h(t)}=b(t), \tag{1}
\]
then (h) is constant.

## proof

Suppose (h) is nonconstant. Move the base point within a sufficiently small neighborhood to a point with (h'\ne0). Put (s=h(t)), and let (t=T(s)) be the local holomorphic inverse. A polynomial relation (Q(t,h(t))=0) becomes (Q(T(s),s)=0), so (T) is algebraic over (\mathbb C(s)). A nonconstant (h) cannot satisfy a nonzero relation involving its value alone, so a nonzero relation can indeed be taken with positive degree in its first variable. Also (T) is nonconstant.

Since (b(t)) is algebraic over (\mathbb C(t)), (b(T(s))) is algebraic over (\mathbb C(T(s))), and therefore over the intermediate field (\mathbb C(s,T(s))). This intermediate field is finite over (\mathbb C(s)), so transitivity makes (b(T(s))) algebraic over (\mathbb C(s)). Substitution in its polynomial relation is legitimate: a nonzero polynomial coefficient in (t) cannot vanish identically after substitution of a nonconstant (T). Equation (1) would therefore make (e^{iks}) algebraic near the base point. There would be polynomials (p_0,\ldots,p_m\in\mathbb C[s]), with (p_m\ne0), such that
\[
\sum_{j=0}^m p_j(s)e^{ikjs}=0
\tag{2}
\]
on a complex neighborhood. The left side is entire, so (2) holds for all complex (s). If (m=0), this already contradicts (p_0\ne0). Otherwise set (s=-iT/k), with (T\to+\infty), and divide (2) by (e^{mT}). This gives
\[
p_m(-iT/k)=-\sum_{j<m}p_j(-iT/k)e^{-(m-j)T}\longrightarrow0.
\]
A nonzero polynomial along that ray is either a nonzero constant or has modulus tending to infinity. This contradiction proves the lemma.

# lemma lem:coprime_no_surface

## statement

Two coprime nonzero polynomials (f,g\in\mathbb R[x_1,x_2,x_3]) cannot both vanish on a nonempty relatively open patch of a (C^1) embedded two-dimensional surface in (\mathbb R^3).

Consequently, if a nonzero polynomial (f) vanishes on such a surface (S), and (f_0) is its squarefree part (the product of its distinct irreducible real factors), then
\[
S_{\rm reg}=\{x\in S:\nabla f_0(x)\ne0\}
\tag{3}
\]
is relatively open and dense in (S). Near each point of (S_{\rm reg}), (S) is an open patch of the regular algebraic hypersurface (f_0=0).

## proof

For the first assertion, apply an invertible affine change of coordinates so that a smaller surface patch is a graph (x_3=\sigma(x_1,x_2)) over a nonempty open set (O\subset\mathbb R^2). Coprimality is preserved by this change. If either polynomial has degree zero in (x_3), its vanishing on this graph forces a nonzero polynomial in (x_1,x_2) to vanish on (O), which is impossible.

Otherwise regard (f,g) as polynomials in (x_3) over the fraction field (K=\mathbb R(x_1,x_2)). They are coprime in (K[x_3]): by Gauss's lemma a common positive-degree factor there would give a common nonconstant factor in (\mathbb R[x_1,x_2,x_3]). Their resultant with respect to (x_3) is thus a nonzero polynomial (R\in\mathbb R[x_1,x_2]). We use the elementary resultant facts in these precise forms: over a field, two positive-degree polynomials have nonzero resultant if and only if they have no common polynomial factor; the Sylvester determinant is polynomial in their coefficients; and specialization of the coefficients at a common root makes that determinant zero. They follow directly from the Sylvester matrix, or the equivalent Bezout relation. For every ((x_1,x_2)\in O), the number (\sigma(x_1,x_2)) is a common root, so (R) vanishes on (O). This contradicts (R\ne0).

For the second assertion, the case of constant (f) is vacuous because it has no zeros. Factor (f_0=q_1\cdots q_N) into distinct irreducible real polynomials. For every nonconstant (q_j), the real vectors (v\in\mathbb R^3) with directional derivative (D_vq_j=0) form a proper linear subspace: at least one partial derivative is nonzero in characteristic zero. Choose (v) outside the union of these finitely many proper subspaces. We claim that (g=D_v f_0) is coprime to (f_0). If (q_j\) divided (g), reduction modulo (q_j) and primality of irreducible factors in the polynomial unique factorization domain would imply (q_j\mid D_vq_j), because none of the other factors is divisible by (q_j). But (D_vq_j\ne0) has smaller degree than (q_j), a contradiction.

The singular points (\nabla f_0=0) on (S) lie in (f_0=g=0). They form a relatively closed subset of (S). By the first assertion this subset has no relative interior, so its complement (3) is open and dense. At a point of (3), the analytic implicit function theorem makes (f_0=0) a smooth analytic hypersurface. The inclusion of the (C^1) surface (S) in that hypersurface is locally an inclusion between manifolds of the same dimension; their tangent spaces agree and the local inverse function theorem makes (S) an open patch of it.

# lemma lem:algebraic_modulus_constraint

## statement

Let (M\) be a nonnegative integer and (P\in\mathbb C[x_1,x_2,x_3,r]). For real (x\ne0), put
\[
r=|x|,\qquad A(x)=\frac{P(x,r)}{r^M}.
\]
Assume (A(x)\to0) as (|x|\to\infty). Then there exists a nonzero real polynomial (f(x_1,x_2,x_3)) vanishing at every point at which (|A(x)|=1).

## proof

Write (q(x)=x_1^2+x_2^2+x_3^2). Complex conjugation of the coefficients of (P) gives a polynomial (\overline P); on real ((x,r)), (P\overline P=|P|^2). Polynomial division in (r) by the monic (r^2-q(x)) gives real polynomials (F_0,F_1\in\mathbb R[x_1,x_2,x_3]) such that
\[
P(x,r)\overline P(x,r)-r^{2M}
\equiv F_0(x)+rF_1(x)\pmod{r^2-q(x)}.
\tag{4}
\]
On (r=|x|>0), the left side is (r^{2M}(|A(x)|^2-1)). Thus every point where (|A|=1) satisfies (F_0+rF_1=0), and hence
\[
f(x):=F_0(x)^2-q(x)F_1(x)^2=0. \tag{5}
\]

It remains to show (f\ne0) as a polynomial. The polynomial (q) is irreducible over the reals: a factorization of a homogeneous quadratic into nonconstant real factors would give real linear factors and hence a plane of zeros, whereas the zero set of this positive definite quadratic is just the origin. Since the real polynomial ring is a unique factorization domain, (q) is prime. If (F_0^2=qF_1^2) and (F_1\ne0), comparison of the powers of the irreducible factor (q) on both sides gives an even power equal to an odd power, a contradiction. If (F_1=0), the same identity implies (F_0=0). Thus an identically zero (f) would force (F_0=F_1=0). Equation (4) would then make (|A(x)|=1) for all real (x\ne0), contradicting the decay assumption. This proves (f\ne0).

# lemma lem:phase_on_regular_patch

## statement

Fix (k>0,d\in S^2), and let (A) be as in Lemma lem:algebraic_modulus_constraint. If a (C^1) embedded surface (S\subset\mathbb R^3\setminus\{0\}) satisfies
\[
e^{ikx\cdot d}+e^{ik|x|}A(x)=0\quad(x\in S),
\tag{6}
\]
then the tangential differential of
\[
H(x)=x\cdot d-|x|
\tag{7}
\]
vanishes everywhere on (S). In particular, (H) is constant on each connected component of (S).

## proof

Taking the modulus in (6) gives (|A|=1) on (S), so Lemma lem:algebraic_modulus_constraint supplies a nonzero real polynomial (f) vanishing there. Use its squarefree part and Lemma lem:coprime_no_surface. There is a dense relatively open subset (S_{\rm reg}\) on which (S) locally equals a regular real-algebraic hypersurface.

Fix a point (p\in S_{\rm reg}). In suitable affine coordinates, a small patch is parametrized by
\[
x=\Phi(y_1,y_2),
\]
where two affine coordinates are (y_1,y_2) and the remaining coordinate (z=\sigma(y_1,y_2)) is the analytic implicit solution of a polynomial equation (f_0(y_1,y_2,z)=0) with (\partial_z f_0(p)\ne0). Suppose the differential of (H|_S) at (p) is nonzero. Choose (v\in\mathbb R^2) for which
\[
h(t)=H\bigl(\Phi(y(p)+tv)\bigr)
\]
has (h'(0)\ne0).

Every coordinate of (x(t)=\Phi(y(p)+tv)) is algebraic over (\mathbb C(t)): the two free affine coordinates are affine in (t), and the third solves the specialized polynomial equation. That polynomial is nonzero, because its derivative with respect to the third coordinate at (t=0,p) is nonzero. The local analytic square root (r(t)=|x(t)|) is also algebraic, by (r(t)^2=x(t)\cdot x(t)); it is nonzero near (0) because (p\ne0). Thus both (h(t)=x(t)\cdot d-r(t)) and (b(t)=-A(x(t))) are algebraic analytic germs. Equation (6) gives
\[
e^{ik h(t)}=b(t)
\]
for real (t) near zero, hence for their holomorphic germs by the identity theorem. Lemma lem:exponential_algebraic_germs contradicts (h'(0)\ne0). Therefore (d(H|_S)=0) at every (p\in S_{\rm reg}).

Since (S) is (C^1) and avoids the origin, its tangent planes and the differential of (H) are continuous. Density of (S_{\rm reg}) extends the vanishing differential to all of (S). A connected (C^1) manifold is connected by piecewise (C^1) paths; integration along these paths makes (H) constant on each component.

# lemma lem:no_compact_phase_level_surface

## statement

No level set of (H(x)=x\cdot d-|x|) in (\mathbb R^3\setminus\{0\}) contains a nonempty compact (C^1) embedded two-dimensional manifold without boundary.

## proof

The Cauchy--Schwarz inequality gives (H\leq0). The zero level is the ray (\{td:t>0\}), which cannot contain a two-dimensional embedded surface. For (c<0), write (x=zd+y), where (y\perp d). The equation (H=c) is equivalent to
\[
z=\frac{c^2-|y|^2}{2c}.
\tag{8}
\]
Indeed, (r=z-c\) is then positive, and squaring (r^2=z^2+|y|^2) gives (8) without extraneous points. Thus the entire level is a connected smooth paraboloid, diffeomorphic to the noncompact plane (d^\perp).

A (C^1) embedded two-dimensional manifold without boundary lying in this regular level is relatively open there by the local inverse function theorem. If it is compact, it is also relatively closed. A nonempty subset both open and closed in the connected paraboloid must be the entire paraboloid, contradicting compactness.

# proposition prop:finite_multipole_form

## statement

A finite outgoing spherical-multipole field about the origin has the form
\[
v(x)=\sum_{\ell=0}^{L}\sum_{m=-\ell}^{\ell}
a_{\ell m}h_\ell^{(1)}(k|x|)Y_{\ell m}(x/|x|)
=e^{ik|x|}\frac{P(x,|x|)}{|x|^M},
\tag{9}
\]
for a polynomial (P\in\mathbb C[x_1,x_2,x_3,r]) and an integer (M\geq0). Its amplitude (e^{-ik|x|}v(x)) is (O(|x|^{-1})), uniformly in direction.

Here (Y_{\ell m}\) is a spherical harmonic of degree (\ell), namely the restriction to the unit sphere of a homogeneous harmonic polynomial (H_{\ell m}\) of degree (\ell). The outgoing spherical Hankel functions satisfy the elementary identities
\[
h_0^{(1)}(t)=-i\frac{e^{it}}t,\quad
h_1^{(1)}(t)=-\frac{e^{it}}t(1+i/t),\quad
h_{\ell+1}^{(1)}(t)=\frac{2\ell+1}{t}h_\ell^{(1)}(t)-h_{\ell-1}^{(1)}(t).
\tag{10}
\]

## proof

The recurrence (10), or direct differentiation of the usual spherical Bessel definitions, shows inductively that (e^{-it}h_\ell^{(1)}(t)) is a polynomial in (1/t) with powers between (1) and (\ell+1). Also
\[
Y_{\ell m}(x/r)=H_{\ell m}(x)/r^\ell.
\]
Putting the finitely many terms over the common denominator (r^{2L+1}) proves the algebraic form (9). For the decay, every (Y_{\ell m}\) is bounded on the unit sphere, and every (h_\ell^{(1)}(kr)) in the finite sum is (e^{ikr}O(r^{-1})). This proves the uniform estimate. Each term is a Helmholtz solution and outgoing away from the center by its defining radial equation and (10).

# theorem thm:scoped_finite_multipole_obstruction

## statement

For every fixed (k>0) and (d\in S^2), every nonnegative integer (M), and every polynomial (P\in\mathbb C[x_1,x_2,x_3,r]) such that
\[
A(x)=P(x,|x|)/|x|^M\longrightarrow0
\quad\text{as }|x|\to\infty,
\]
the function
\[
W(x)=e^{ikx\cdot d}+e^{ik|x|}A(x),\qquad x\ne0,
\]
does not vanish identically on any nonempty compact (C^1) embedded two-dimensional manifold without boundary in (\mathbb R^3\setminus\{0\}).

Consequently, for a nonempty bounded open obstacle (D\subset\mathbb R^3) with (C^\infty) boundary and connected exterior, the physical sound-soft scattered field for the same coefficient-one plane wave (e^{ikx\cdot d}) cannot agree outside a sufficiently large ball with a finite sum of outgoing spherical multipoles about any center (a\in D). No connectedness of (D) or of its boundary is assumed.

This is a restriction on finite multipole representations. It does not assert that a general outgoing field has no compact nodal surface, and it does not resolve either alternative in the terminal inverse-obstacle problem.

## proof

Suppose there were such a compact surface (S) of zeros of (W). Choose a connected component (S_0). It is a compact embedded (C^1) surface without boundary. Lemma lem:phase_on_regular_patch makes (H=x\cdot d-|x|) constant on (S_0), contradicting Lemma lem:no_compact_phase_level_surface. This proves the first assertion with exactly the stated (k,d), and without a Helmholtz assumption on the more general algebraic amplitude.

For the scattering consequence, first take (a=0\in D). If the physical (u_D^s) agreed with a finite multipole field outside a large ball, unique continuation on the connected exterior (G_D) would give equality throughout (G_D): both fields solve the same Helmholtz equation there, and the multipole singularity is hidden inside (D). The field (W=e^{ikx\cdot d}+u_D^s), represented by the finite expression, extends analytically through every boundary point since (0\in D). The physical zero Dirichlet trace implies this expression vanishes on every boundary component. The boundary of a nonempty bounded smooth open set has a nonempty compact smooth connected component (S\), disjoint from the origin and without boundary. Proposition prop:finite_multipole_form puts (W) within the first assertion, a contradiction.

For a general (a\in D), write (x=a+y). Multiply the proposed total field by the nonzero constant (e^{-ik a\cdot d}). Its expression becomes exactly
\[
e^{-ik a\cdot d}W(a+y)
=e^{iky\cdot d}+e^{ik|y|}\widetilde A(y),
\]
where the finitely many coefficients of the multipole amplitude have simply been multiplied by (e^{-ik a\cdot d}). Thus (\widetilde A\) has the same polynomial-over-(|y|^M) form and decay. The translated boundary is smooth, compact, avoids (y=0), and its zeros are preserved by the nonzero factor. The incident coefficient is exactly one after this transformation, and multiplication back by (e^{ik a\cdot d}) returns exactly the original field (e^{ikx\cdot d}+u_D^s(x)). Hence the same contradiction applies for the prescribed incident wave at every center in (D). This completes the scoped proof.
