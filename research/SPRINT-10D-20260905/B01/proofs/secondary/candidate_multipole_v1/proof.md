# Scope and dependency boundary

This is a complete candidate proof of a scoped obstruction to an exact counterexample construction. It does **not** resolve alternative A or B of `data/fixed-incidence-20260907T223124Z.md`. In particular, an arbitrary physical scattered field need not have a finite multipole expansion about one center.

All lemmas below are proved here. The elementary real/complex analytic implicit function theorem, the identity theorem for holomorphic functions, and elementary field operations are used with their usual hypotheses explicitly indicated. No retrieved research-paper theorem is a proof dependency. No novelty claim is made.

# definition def:finite-multipole

## statement

Fix (k>0), (d\in\mathbb S^2), and (a\in\mathbb R^3). Put (r=|x-a|), (\omega=(x-a)/r). A finite outgoing multipole field about (a) is
\[
w(x)=\sum_{\ell=0}^{L}\sum_{m=-\ell}^{\ell}c_{\ell m}h_{\ell}^{(1)}(kr)Y_{\ell m}(\omega),\qquad x\ne a,
\]
where (L<\infty), the coefficients are complex, and (Y_{\ell m}) are spherical harmonics: restrictions to the sphere of homogeneous harmonic polynomials of degree (\ell). The spherical Hankel functions can equivalently be specified by
\[
h_0^{(1)}(z)=-i e^{iz}/z,\qquad
h_1^{(1)}(z)=-e^{iz}(z+i)/z^2,\qquad
h_{\ell+1}^{(1)}(z)=(2\ell+1)h_\ell^{(1)}(z)/z-h_{\ell-1}^{(1)}(z).
\]
A compact surface means a nonempty compact embedded (C^1) two-dimensional manifold without boundary.

# lemma lem:algebraic-implicit-branch

## statement

Let (F_1,\dots,F_n\in\mathbb C[t,z_1,\dots,z_n]). Suppose an analytic branch (z(t)), defined near a real or complex number (t_0), satisfies (F_j(t,z(t))=0), and the determinant of (J=(\partial F_j/\partial z_l)(t_0,z(t_0))) is nonzero. Each coordinate (z_l(t)) is algebraic over (\mathbb C(t)), as is any rational expression in these coordinates whose denominator is not the zero germ.

## proof

Real analytic germs are complexified on a small disk. Let (K=\mathbb C(t,z_1(t),\dots,z_n(t))), a subfield of the field of meromorphic germs. The determinant of (J) is nonzero in (K). If (K/\mathbb C(t)) had positive transcendence degree, choose a nonempty transcendence basis (b_1,\dots,b_q); (K) is a finite algebraic extension of (F=\mathbb C(t)(b_1,\dots,b_q)), since it is finitely generated.

The derivation on (F) fixing (\mathbb C(t)) and taking (b_1) to 1 and the other (b_j) to 0 extends to (K). To see this directly, in a simple algebraic adjunction with minimal polynomial (p(X)), assign
\[
\delta\alpha=-\frac{(\delta p)(\alpha)}{p'(\alpha)}.
\]
Here (\delta p) differentiates the coefficients only, and (p'(\alpha)\ne0) in characteristic zero. This makes the defining polynomial relation stable under the derivation, so the derivation descends to the quotient field. Iterating over finitely many adjunctions gives the extension.

Apply this derivation to the polynomial relations (F_j(t,z)=0). Since it fixes (t) and complex constants, (J(\delta z_1,\dots,\delta z_n)^T=0). Invertibility gives (\delta z_l=0) for every (l). These generators and (t) generate (K), so the derivation on (K) is zero. This contradicts (\delta b_1=1). Thus the extension is algebraic. Rational expressions remain in the same algebraic field. ∎

# lemma lem:exponential-not-algebraic

## statement

For (k>0), the analytic function (e^{ikt}) on any nonempty real open interval is not algebraic over (\mathbb C(t)).

## proof

A polynomial relation, after clearing denominators, would give
\[
\sum_{j=0}^{J}p_j(t)e^{ikjt}=0,
\qquad p_j\in\mathbb C[t],\quad p_J\ne0.
\]
The left side is entire and vanishes on an interval, so the identity theorem makes it zero everywhere in (\mathbb C). Substitute (t=-iy), divide by (e^{kJy}), and let (y\to+\infty). All terms with (j<J) tend to zero, so (p_J(-iy)\to0). A nonzero polynomial evaluated on this ray cannot tend to zero. This is a contradiction, including the case (J=0). ∎

# lemma lem:regular-polynomial-patch

## statement

Suppose a nonzero real polynomial vanishes on a (C^1) surface (S\subset\mathbb R^3). Every nonempty relatively open subset (W\subset S) contains a nonempty relatively open subset (V) and a real polynomial (Q) such that (Q=0) on (V) and (\nabla Q\ne0) there. After restricting further near any point of (V), the surface (S) coincides with the smooth analytic hypersurface (Q=0).

## proof

Among nonzero polynomials vanishing on some nonempty relatively open subset of (W), choose one, (Q), of minimum degree, and denote such a subset by (V_0). Its degree is positive. If (\nabla Q=0) throughout (V_0), a nonzero partial derivative of (Q) is a polynomial of strictly smaller degree vanishing on (V_0), a contradiction. Choose a point where (\nabla Q\ne0), and restrict to a neighborhood where it stays nonzero.

The analytic implicit function theorem makes (Q=0) a graph in suitable linear coordinates. The tangent plane of (S), being two-dimensional and contained in the kernel of (dQ), is the tangent plane of this graph. Projection to the two graph coordinates restricts to a local (C^1) diffeomorphism on (S). Thus (S) contains the corresponding open piece of the graph and locally coincides with it. ∎

# lemma lem:rational-radial-amplitude

## statement

Let (r=|x|). Every finite outgoing multipole field about 0 has the form
\[
w(x)=e^{ikr}F(x,r),\qquad F(x,r)=P(x,r)/r^N,
\]
for an integer (N\ge1) and a polynomial (P\in\mathbb C[x_1,x_2,x_3,r]). Moreover (F(x,|x|)=O(|x|^{-1})) uniformly in direction at infinity.

If a set (S\subset\mathbb R^3\setminus\{0\}) satisfies 
\[
e^{ikd\cdot x}+w(x)=0\quad(x\in S),
\]
then some nonzero real polynomial in (x_1,x_2,x_3) vanishes on (S).

## proof

The Hankel recurrence in the definition shows by induction that (e^{-iz}h_\ell^{(1)}(z)) is a finite linear combination of negative powers of (z), with leading order (z^{-1}) at infinity. Write (Y_{\ell m}(x/r)=H_{\ell m}(x)/r^\ell) with (H_{\ell m}) homogeneous harmonic. Clearing powers of (r) in the finite sum gives the asserted form; boundedness of the finitely many spherical harmonics on the unit sphere gives the uniform decay.

On (S), modulus one of the incident plane wave gives (P(x,r)\overline{P}(x,r)-r^{2N}=0), where conjugation means conjugating coefficients and (x,r) are real. Reduce this real polynomial modulo (r^2-q(x)), where (q(x)=x_1^2+x_2^2+x_3^2), obtaining (A(x)+rB(x)) with real polynomials (A,B). They are not both zero: otherwise 
\(|P(x,|x|)|^2=|x|^{2N}\) for every (x\ne0), contradicting the established decay of (F).

Set (N_0(x)=A(x)^2-q(x)B(x)^2). This polynomial vanishes on (S). It is nonzero. Indeed, (q) is irreducible in (\mathbb R[x_1,x_2,x_3]): any nontrivial factorization of this degree-two homogeneous polynomial would be a product of two real linear homogeneous forms, impossible for the positive definite form of rank three. If (B\ne0), equality (A^2=qB^2) contradicts the parity of the multiplicity of the irreducible factor (q) in the unique factorization domain (\mathbb R[x_1,x_2,x_3]). If (B=0), that equality forces (A=0), which was excluded. ∎

# lemma lem:constant-parabolic-phase

## statement

Suppose (S\subset\mathbb R^3\setminus\{0\}) is a connected (C^1) surface, a nonzero real polynomial vanishes on (S), and
\[
e^{ikd\cdot x}+e^{ik|x|}F(x,|x|)=0\quad(x\in S),
\]
where (F=P(x,r)/r^N) is as in the previous lemma. Then (T(x)=|x|-d\cdot x) is constant on (S).

## proof

Assume the tangential differential of (T) is nonzero at some point. It remains nonzero on a nonempty relatively open subset (W\subset S), by continuity. Apply Lemma `lem:regular-polynomial-patch` inside (W). We obtain a point (x_0) and an analytic patch where (S) is precisely (Q(x)=0), (\nabla Q\ne0), and (d_ST\ne0).

Choose a real linear functional (L(x)) whose differential on the tangent plane at (x_0) is independent of (d_ST). Write (r_0=|x_0|>0), (t_0=T(x_0)), and (s_0=L(x_0)). Consider the four polynomial equations in the four unknowns (x_1,x_2,x_3,r), with parameter (t):
\[
Q(x)=0,\qquad r^2-|x|^2=0,\qquad r-d\cdot x-t=0,\qquad L(x)-s_0=0.
\]
Their Jacobian in the four unknowns is invertible at ((t_0,x_0,r_0)). In fact, an element ((v,\rho)) of its kernel satisfies
\[
\nabla Q(x_0)\cdot v=0,\quad
\rho=(x_0/r_0)\cdot v,\quad
d_ST(v)=0,\quad L(v)=0.
\]
The first relation makes (v) tangent to (S). Independence of the last two covectors on that tangent plane gives (v=0) and then (\rho=0).

The analytic implicit function theorem therefore gives a real analytic branch (x(t),r(t)) near (t_0). It stays on our surface patch, has (r(t)>0), and satisfies (r(t)=|x(t)|). Lemma `lem:algebraic-implicit-branch` says every coordinate of this branch is algebraic over (\mathbb C(t)), as is (F(x(t),r(t))). The boundary identity gives
\[
e^{ikt}=-1/F(x(t),r(t)).
\]
The denominator never vanishes on the real interval, since its modulus is one. Thus the right side is algebraic, contradicting Lemma `lem:exponential-not-algebraic`.

Consequently (d_ST=0) at every point of (S). A connected manifold is path connected, and integration along piecewise (C^1) paths gives constancy of (T). ∎

# theorem thm:finite-multipole-obstruction

## statement

For every (k>0), (d\in\mathbb S^2), (a\in\mathbb R^3), finite integer (L\ge0), and complex coefficients (c_{\ell m}), the zero set in (\mathbb R^3\setminus\{a\}) of
\[
U(x)=e^{ikx\cdot d}+\sum_{\ell=0}^{L}\sum_{m=-\ell}^{\ell}c_{\ell m}
h_{\ell}^{(1)}(k|x-a|)Y_{\ell m}\!\left(\frac{x-a}{|x-a|}\right)
\]
contains no nonempty compact embedded (C^1) two-dimensional manifold without boundary.

## proof

Translate (y=x-a) and multiply the entire function by (e^{-ik a\cdot d}\ne0). The incident field becomes exactly (e^{iky\cdot d}), the multipole coefficients are multiplied by the same constant, and the zero set is translated. It suffices to prove the result for (a=0).

Suppose such a compact surface exists. Choose a connected component (S); components of a compact manifold are closed and hence compact, and remain embedded (C^1) surfaces without boundary. Lemma `lem:rational-radial-amplitude` supplies a nonzero polynomial vanishing on (S). Lemma `lem:constant-parabolic-phase` implies that (r-d\cdot x=c) on (S). By Cauchy–Schwarz, (c\ge0).

If (c=0), all points lie on the positive ray in direction (d), which cannot contain a two-dimensional embedded manifold. If (c>0), decompose (x=z d+v), with (v\perp d). The equality (r=z+c), after squaring, is
\[
z=\frac{|v|^2-c^2}{2c}.
\]
Conversely this formula has (z+c=(|v|^2+c^2)/(2c)>0), so it describes the entire level set, a smooth paraboloid that is a graph over the plane (d^\perp).

Projection to that plane restricts to a local diffeomorphism on (S), because the two-dimensional tangent plane of (S) equals the tangent plane of the paraboloid. Its image is therefore nonempty and open in (d^\perp\cong\mathbb R^2). The image is also compact since (S) is compact, and hence closed. No nonempty subset of (\mathbb R^2) is both open and compact. This contradiction proves the theorem. ∎
