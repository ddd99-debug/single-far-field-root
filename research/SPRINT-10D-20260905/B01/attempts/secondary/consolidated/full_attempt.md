# Current consolidated research attempt: original terminal unresolved

Twelve own complete scoped candidates have passed the actual verifier with no errors or gaps. The combined toroidal bridge audit is complete, and no verifier remains pending. The full finite-component-fiber candidate passed the actual verifier with no critical errors or gaps. These are author-side scoped checks, not original-terminal certification. The original immutable statement and its unresolved proof obligation appear last.

The earlier annular range discussion below is preserved as historical mathematics. The updated objective assigns its prescribed plane-forcing calculation to the other lead; this lead does not duplicate it or assume an outcome. Current complementary work has reached an exact auxiliary toroidal seed, an all-mode cylindrical first variation, and a detailed hostile audit of the remaining actual-torus and nonlinear range implications.

# Research blueprint: terminal problem unresolved

This is a consolidated substantive attempt, not a complete proof of alternative A or a counterexample for B. The exact input statement is reproduced at the end. Independent verification passed candidate_multipole_v1, candidate_shell_v1 and candidate_angular_v1, each with verdict correct and no errors or gaps. These scoped passes do not certify the terminal problem. Other fresh deductions and auxiliary constructions are explicitly distinguished from those service-checked candidates.



<!-- Source artifact: scoped_multipole_v1.md -->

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


<!-- Source artifact: scoped_shell_v1.md -->

# Scope and external-result boundary

This candidate proves a quantitative obstruction to deforming a radial nonuniqueness example toward the required plane wave. It treats two explicitly separated spherical bands, not alternative A of the original problem.

The following standard results are used with these exact hypotheses.

1. **Exterior scattering and Rellich.** For a bounded smooth sound-soft obstacle with connected exterior and a smooth entire Helmholtz incident field, there is a unique outgoing scattered solution. In three dimensions it is \(O(r^{-1})\) uniformly at infinity. Two outgoing Helmholtz fields whose full complex far fields agree coincide on the unbounded connected component where both are defined. Primary source: Rainer Kress, *Uniqueness and numerical methods in inverse obstacle scattering*, Section 1, equations (1.1)–(1.4) and the named Rellich lemma (citing [7, Theorem 2.13]). paper_id: Kress, Uniqueness and numerical methods in inverse obstacle scattering; theorem_id: Section 1, named Rellich lemma; arXiv id: not applicable. Source: https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf. The extracted local text was read. Here all fields are scalar acoustic fields, all boundary conditions are Dirichlet, and the relevant exteriors are connected.
2. **Unique continuation.** A solution of \((\Delta+k^2)v=0\) on a connected open set is real analytic and, if zero on a nonempty open subset, zero everywhere. This follows from real analyticity of harmonic functions applied to \(e^{ks}v(x)\), which is harmonic in one additional real coordinate \(s\).
3. **Variational Dirichlet spectrum.** On a bounded open set \(O\), the Dirichlet form with domain \(H^1_0(O)\) has discrete eigenvalues counted with multiplicity. Its second eigenvalue is the infimum, over two-dimensional subspaces, of the largest Rayleigh quotient on that subspace. Extension by zero proves \(\lambda_2(O)\ge\lambda_2(A)\) when \(O\subset A\). Equivalently it is the infimum of the Rayleigh quotient on the orthogonal complement of a first eigenfunction when that first eigenvalue is simple. Compactness follows from zero extension into a ball and compact Sobolev embedding there.
4. **Spherical and interval eigenvalues.** For \(f\in H^1(\mathbb S^2)\) with spherical mean zero, \(\int_{\mathbb S^2}|\nabla_{\mathbb S^2}f|^2\ge2\int_{\mathbb S^2}|f|^2\). The spherical harmonic eigenvalues are \(\ell(\ell+1)\), so 2 is the first nonconstant value. The Dirichlet interval eigenvalues for length \(L\) are \(n^2\pi^2/L^2\).

Items 2–4 are elementary standard facts, stated at the strength used. No universal single-incidence uniqueness theorem is assumed.

# definition def:illumination

## statement

For fixed \(k>0\), \(d\in\mathbb S^2\), and \(t\in[0,1]\), define
\[
q_t(x)=(1-t)j_0(k|x|)+t e^{ikx\cdot d},
\qquad j_0(s)=\sin s/s,\quad j_0(0)=1.
\]
These are smooth entire Helmholtz fields. For an admissible obstacle \(D\), write \(U_{D,t}=q_t+w_{D,t}\), with \(w_{D,t}\) outgoing and \(U_{D,t}=0\) on \(\partial D\).

# lemma lem:phase-independence

## statement

For \(t>0\), the real and imaginary parts of \(U_{D,t}\) are real-linearly independent on every nonempty open subset of the connected exterior of \(D\).

## proof

Suppose \(a\operatorname{Re}U_{D,t}+b\operatorname{Im}U_{D,t}=0\) locally, with \(a,b\) real. Unique continuation extends this throughout the exterior. Along \(x=s d\), as \(s\to+\infty\), the spherical incident term and the outgoing field are \(O(s^{-1})\), so
\[
t(a\cos(ks)+b\sin(ks))=O(s^{-1}).
\]
The sequences \(s=2\pi n/k\) and \(s=(2\pi n+\pi/2)/k\) give \(ta=tb=0\). Since \(t>0\), \(a=b=0\). ∎

# lemma lem:annular-second-eigenvalue

## statement

If \(0<a<b\) and \(A_{a,b}=\{x\in\mathbb R^3:a<|x|<b\}\), then
\[
\lambda_2(A_{a,b})\ge
\min\left\{\frac{4\pi^2}{(b-a)^2},
\frac{\pi^2}{(b-a)^2}+\frac2{b^2}\right\}.
\]

## proof

Use the unitary change \(v(r,\omega)=r f(r,\omega)\) to \(L^2((a,b)\times\mathbb S^2,dr\,d\omega)\). Integration by parts, first on smooth compactly supported functions and then by density, gives
\[
\int_{A_{a,b}}|\nabla f|^2=
\int_a^b\int_{\mathbb S^2}
\left(|\partial_r v|^2+r^{-2}|\nabla_{\mathbb S^2}v|^2\right)d\omega\,dr,
\qquad \|f\|_2^2=\|v\|_2^2.
\]
The first interval Poincare inequality gives the ground eigenvalue \(\pi^2/(b-a)^2\), attained by \(v_0(r,\omega)=\sin(\pi(r-a)/(b-a))\). Equality requires angular constancy and the first interval eigenfunction, so this eigenvalue is simple.

For \(v\perp v_0\), split \(v=\bar v+v^\perp\) into the spherical average and a function of zero spherical mean at every radius. Norms and energies split orthogonally. The radial function \(\bar v\) is orthogonal to the first interval eigenfunction, so its quotient is at least \(4\pi^2/(b-a)^2\). For \(v^\perp\), the first interval inequality and the spherical inequality give
\[
\int\left(|\partial_r v^\perp|^2+r^{-2}|\nabla_{\mathbb S^2}v^\perp|^2\right)
\ge\left(\frac{\pi^2}{(b-a)^2}+\frac2{b^2}\right)\|v^\perp\|_2^2.
\]
The variational characterization on the orthogonal complement of the ground eigenfunction proves the bound. ∎

# lemma lem:explicit-shell-gap

## statement

For \(k>0\) and \(\varepsilon=1/100\), put
\[
A=\left\{x:\frac{\pi-\varepsilon}{k}<|x|<
\frac{2\pi+\varepsilon}{k}\right\}.
\]
Then \(\lambda_2(A)>k^2\).

## proof

Scaling the preceding bound reduces this to
\[
\frac{4\pi^2}{(\pi+2\varepsilon)^2}>1,\qquad
\frac{\pi^2}{(\pi+2\varepsilon)^2}+\frac2{(2\pi+\varepsilon)^2}>1.
\]
Since \(3<\pi<4\), \(\pi/(\pi+2\varepsilon)>150/151\) and \(2\pi+\varepsilon<9\). The first expression exceeds \(4(150/151)^2>1\). The second exceeds
\[
(150/151)^2+2/81>1,
\]
where the last inequality is \(2\cdot22801>301\cdot81\), or \(45602>24381\). ∎

# theorem thm:radial-shell-isolation

## statement

Fix any \(k>0\) and \(d\in\mathbb S^2\), and let \(\varepsilon=1/100\). Suppose \(D_1,D_2\) are bounded open sets with \(C^\infty\) boundaries and connected exteriors satisfying
\[
B_{(\pi-\varepsilon)/k}\subset D_1\subset B_{(\pi+\varepsilon)/k},
\qquad
B_{(2\pi-\varepsilon)/k}\subset D_2\subset B_{(2\pi+\varepsilon)/k}.
\]
No connectedness of the obstacles or their boundaries is assumed. For every \(t\in(0,1]\), their physical sound-soft scattered fields for the same incident field
\[
q_t(x)=(1-t)\frac{\sin(k|x|)}{k|x|}+t e^{ikx\cdot d}
\]
(with the continuous value at \(x=0\)) have different full complex far fields. This includes the coefficient-one plane wave at \(t=1\).

In contrast, at \(t=0\) the particular obstacles \(D_1=B_{\pi/k}\) and \(D_2=B_{2\pi/k}\) have exactly the same, identically zero, far field for that common spherical incident wave.

## proof

The radius inequalities imply \(\overline{D_1}\subset D_2\), with positive distance between their boundaries. The common exterior is therefore exactly the connected exterior \(G_{D_2}\). Suppose the far fields agree for some \(t>0\). Rellich gives \(U_{D_1,t}=U_{D_2,t}\) on \(G_{D_2}\).

Put \(O=D_2\setminus\overline{D_1}\), a nonempty bounded open set with smooth boundary because the two smooth compact boundaries are disjoint. It may be disconnected. The total field \(U_{D_1,t}\) solves the homogeneous Helmholtz equation in \(O\). It vanishes on \(\partial D_1\) by its boundary condition and on \(\partial D_2\) by continuity from the common exterior. Its real and imaginary parts therefore belong to \(H^1_0(O)\) and solve the Dirichlet eigenvalue equation at \(k^2\).

They are independent by Lemma lem:phase-independence, since \(O\) is a nonempty open subset of the connected exterior \(G_{D_1}\). Their real span has dimension two and Rayleigh quotient \(k^2\) on every nonzero member. The variational principle gives \(\lambda_2(O)\le k^2\).

The assumed containments imply \(O\subset A\) for the annulus of Lemma lem:explicit-shell-gap. Thus
\[
\lambda_2(O)\ge\lambda_2(A)>k^2,
\]
a contradiction.

For \(t=0\), \(q_0=j_0(k|x|)\) vanishes on both spheres of radii \(\pi/k\) and \(2\pi/k\). The outgoing field \(w=0\) solves either exterior problem, hence is the physical scattered field by uniqueness. Both far fields are identically zero. These balls are distinct and admissible, but their incident wave in this last assertion is spherical, not the terminal plane wave. ∎


<!-- Source artifact: research_core.md -->

# Scope, status, and exact statement audit

The terminal problem remains unresolved. This document records a substantive counterexample attempt, exact obstructions, a proof attack, and their first unresolved implications. No scoped assertion below is alternative A or B.

The fixed quantities are the prescribed \(k>0\), \(d\in\mathbb S^2\), the incident field \(p_d(x)=e^{ikx\cdot d}\) with coefficient one, and the full complex observation-resolved far field. An admissible obstacle is bounded and open, has \(C^\infty\) boundary, and has connected exterior. Neither the obstacle nor its boundary is assumed connected. All geometry and all spectral multiplicities remain allowed.

The initial construction emphasis came from the supplied OBJECTIVE.md. Only the immutable input, that supplied reference, public primary sources, and fresh work in this workspace were used. No other lane, private project history, heavy subagent, model override, or billed API fallback was used. The local independent Rethlas verifier was invoked with its endpoint explicitly set to port 8092 and timeout 3600; the actual request, response, source list, hashes, and execution provenance are preserved for each submitted candidate. These verifier results are author-side evidence with precisely stated scope.

# definition def:standard-analysis

## statement

The elementary scattering facts used below have the following exact meaning.

An outgoing Helmholtz field in the exterior of a ball in \(\mathbb R^3\) has the expansion \(w(x)=e^{ikr}A(\hat x)/r+O(r^{-2})\), uniformly in \(\hat x\), with continuous (indeed analytic) \(A\). If its far field is zero, it is zero outside that ball. Unique continuation then extends this equality through the connected component of any common homogeneous domain containing infinity. The exterior Dirichlet problem for a bounded smooth obstacle with connected exterior has a unique outgoing solution for smooth incident data.

Primary source: Rainer Kress, *Uniqueness and numerical methods in inverse obstacle scattering*, Section 1, equations (1.1)–(1.4) and named Rellich lemma. paper_id: Kress, Uniqueness and numerical methods in inverse obstacle scattering. theorem_id: Section 1, named Rellich lemma (citing [7, Theorem 2.13]). arXiv id: not applicable. URL: https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf. Local PDF and extracted text are in the problem's downloads directory and the relevant text was read. These facts concern the scalar outgoing Helmholtz problem with the same Dirichlet convention as the input.

For completeness, the unique-continuation fact required is: a Helmholtz solution on a connected open set is real analytic and vanishing on an open subset implies identically zero. Analyticity follows from the elementary theorem that harmonic functions are analytic, applied to the harmonic function \(e^{ks}u(x)\) in four real variables. The identity theorem for real analytic functions gives continuation. Smooth elliptic boundary regularity for a smooth boundary and smooth Dirichlet data gives smoothness up to that boundary locally.

# lemma lem:fixed-parameter-transformations

## statement

Let \(R\in SO(3)\) satisfy \(Re_3=d\). A coefficient-one scattering solution \(V(y)=e^{iy_3}+v^s(y)\) for an admissible obstacle \(E\) at unit frequency gives
\[
D=k^{-1}RE,\qquad U(x)=V(kR^Tx),\qquad
A_D(\hat x;d,k)=k^{-1}A_E(R^T\hat x;e_3,1),
\]
in the convention \(w=e^{ikr}A/r+O(r^{-2})\). Distinctness and equality of full complex far fields are preserved under this transformation.

For translations, at the same fixed \(k,d\),
\[
U_{D+a}(x)=e^{ik a\cdot d}U_D(x-a),\qquad
A_{D+a}(\hat x)=e^{ik(d-\hat x)\cdot a}A_D(\hat x).
\]

## proof

The Laplacian under \(y=kR^Tx\) is multiplied by \(k^2\), and \(y_3=kx\cdot d\), so the incident coefficient is exactly one. The boundary condition, outgoing condition and far-field formula follow by substitution using \(|y|=k|x|\). Rigid rotations and positive dilations are smooth diffeomorphisms and preserve boundedness, exterior connectedness and distinctness.

For a translation, the prefactor cancels the incident phase \(e^{-ik a\cdot d}\). The asymptotic expansion \(|x-a|=r-\hat x\cdot a+O(r^{-1})\) gives the displayed far-field phase. Exterior uniqueness identifies the transformed fields as physical solutions. Any other fixed common nonzero far-field normalization preserves equality as well. ∎

# lemma lem:no-distinct-translates

## statement

If \(D\) is nonempty and admissible and \(A_{D+a}=A_D\) at the fixed \(k,d\), then \(a=0\).

## proof

The far field \(A_D\) is not identically zero. Otherwise Rellich and connectedness give \(w_D=0\), contradicting \(e^{ikx\cdot d}=0\) on the nonempty boundary. Thus \(A_D\ne0\) on some open spherical patch. The translation formula makes \(k(d-\hat x)\cdot a\) an integer multiple of \(2\pi\) on that patch. On a smaller connected patch it is constant. Consequently the tangential derivative of \(\hat x\cdot a\) vanishes there, so \(a\) is parallel to every \(\hat x\) in an open patch, forcing \(a=0\). ∎

# lemma lem:independent-real-and-imaginary-parts

## statement

For every admissible \(D\), \(\operatorname{Re}U_D\) and \(\operatorname{Im}U_D\) are real-linearly independent on every nonempty open subset of \(G_D\).

## proof

A real linear relation extends throughout \(G_D\) by unique continuation. Along \(x=s d\) at infinity, \(U_D(sd)=e^{iks}+O(s^{-1})\). Evaluating a putative relation \(a\cos(ks)+b\sin(ks)=O(s^{-1})\) on the sequences \(ks=2\pi n\) and \(ks=2\pi n+\pi/2\) gives \(a=b=0\). ∎

# lemma lem:general-difference-cell

## statement

If distinct admissible \(D_1,D_2\) have equal terminal far fields, then for at least one \(j\in\{1,2\}\) there is a nonempty bounded connected open set \(O\subset G_{D_j}\) on which the real and imaginary parts of \(U_{D_j}\) are independent members of \(H^1_0(O)\) solving the Dirichlet eigenvalue equation at \(k^2\). Thus the real eigenspace at \(k^2\) has dimension at least two. No smoothness of \(\partial O\) is asserted.

## proof

Let \(E\) be the unbounded component of
\(\mathbb R^3\setminus(\overline{D_1}\cup\overline{D_2})\).
Rellich and unique continuation imply \(U_{D_1}=U_{D_2}\) on \(E\). Smooth open obstacles equal the interiors of their closures. Since they are distinct, after possibly interchanging them there is a point of \(D_2\setminus\overline{D_1}\). Such a point lies in the bounded open set
\[
O_1=G_{D_1}\setminus\overline E,
\]
because the interior of \(D_2\) is disjoint from \(\overline E\). Choose a nonempty connected component \(O\) of \(O_1\).

Every point of \(\partial O\) lies on \(\partial D_1\) or on \(\partial E\). Indeed a boundary point of a component of an open set cannot lie inside that open set; and the boundary of \(G_{D_1}\setminus\overline E\) is contained in \(\partial D_1\cup\partial E\). Also \(\partial E\subset\partial D_1\cup\partial D_2\). At a point of \(\partial E\) outside \(\overline{D_1}\), the field \(U_{D_1}\) is smooth through the point and equals \(U_{D_2}\) on a sequence from \(E\), so its value is zero by the latter's boundary condition. At points of \(\partial D_1\), its value is zero by its own boundary condition. Hence \(U_{D_1}=0\) continuously on all of \(\partial O\).

The restriction belongs to \(H^1(O)\), since \(O\) is bounded and \(U_{D_1}\) is smooth up to the smooth obstacle boundary and in the exterior. To justify \(H^1_0\) without a trace theorem for \(\partial O\), take either real component \(f\). For \(\eta>0\), let \(f_\eta=\operatorname{sgn}(f)(|f|-\eta)_+\). Continuity and \(f=0\) on the compact boundary show that \(f_\eta\) has compact support in \(O\). It is in \(H^1(O)\) and can be approximated there by compactly supported smooth functions. As \(\eta\downarrow0\), \(f_\eta\to f\) in \(H^1(O)\): the gradients are \(\mathbf 1_{\{|f|>\eta\}}\nabla f\), and \(\nabla f=0\) almost everywhere on \(\{f=0\}\). For this smooth \(f\), the latter assertion follows because its zero-set points with nonzero gradient lie locally in smooth hypersurfaces, which have measure zero. Dominated convergence completes the argument.

The Helmholtz equation is valid against compactly supported tests; density extends it to \(H^1_0(O)\). Independence follows from the preceding lemma because \(O\) is an open subset of the connected physical exterior. ∎

# example ex:multiple-eigenvalues-do-not-close-the-proof

## statement

For every fixed \(k>0\), smooth bounded domains support independent real Dirichlet eigenfunctions at \(k^2\). Such examples refute any attempt to rule out the preceding cell solely by multiplicity or complex-valuedness.

## proof

Let \(\alpha\in(\pi,3\pi/2)\) be a zero of \(\sin\alpha-\alpha\cos\alpha\), whose existence follows by the intermediate value theorem from its opposite signs at the two endpoints. The spherical Bessel function
\[
j_1(s)=\frac{\sin s-s\cos s}{s^2}
\]
has \(j_1(\alpha)=0\). On the ball \(B_{\alpha/k}\), the three functions
\[
v_j(x)=j_1(k|x|)\frac{x_j}{|x|},\qquad j=1,2,3,
\]
extend smoothly through the origin, solve \((\Delta+k^2)v_j=0\) by direct substitution, and vanish on the boundary. They are independent. Thus \(v_1+i v_2\) has independent real and imaginary parts and a common compact nodal sphere.

This is auxiliary: the incident behavior is not a coefficient-one plane wave plus outgoing radiation. The example defeats the proposed spectral-only bridge, not the terminal uniqueness statement. ∎

# lemma lem:continuous-axis-symmetry

## statement

If the far field of an admissible obstacle is invariant under every rotation about the axis through the origin in direction \(d\), then the obstacle is invariant under these rotations.

## proof

Let \(R_t\) be those rotations. Outside a sufficiently large ball, \(U_D(R_t x)-U_D(x)\) is outgoing because \(p_d(R_t x)=p_d(x)\); its far field is zero by assumption. Rellich gives equality there. Let \(X(x)=d\times x\) be the rotation generator. The differential operator \(X\cdot\nabla\) commutes with \(\Delta+k^2\), and \(X\cdot\nabla U_D\) vanishes outside the ball. Unique continuation gives
\[
X\cdot\nabla U_D=0\quad\hbox{in }G_D.
\]
On the smooth boundary, all tangential derivatives of \(U_D\) vanish, so
\[
(X\cdot\nu)\partial_\nu U_D=0.
\]
The points with \(\partial_\nu U_D\ne0\) are dense in \(\partial D\). Otherwise \(U_D=\partial_\nu U_D=0\) on some open smooth boundary patch. Extending \(U_D\) as zero through that patch produces a distributional homogeneous Helmholtz solution in a small ball: the value and normal derivative eliminate the interface terms in integration by parts. Elliptic regularity and unique continuation make it zero near the patch, and then everywhere in \(G_D\), contradicting the incident asymptotics.

Continuity now gives \(X\cdot\nu=0\) on the entire boundary. The rotational vector field is tangent to the compact smooth manifold \(\partial D\), so its flow \(R_t\) preserves \(\partial D\). A path \(R_t x\) starting in \(D\) cannot cross this invariant boundary, and \(R_{-t}\) gives the reverse inclusion. Hence \(R_tD=D\).

This argument needs the entire one-parameter group; equality under one discrete rotation alone does not give the differential identity. ∎

# lemma lem:resonant-layer-hostile-test

## statement

Exterior equality of two Helmholtz single-layer potentials, even when one extends smoothly through the source interface, does not imply equality inside that interface or vanishing of the other's layer density.

## proof

Use \(\Phi_k(x)=e^{ik|x|}/(4\pi|x|)\). For the sphere \(|s|=a\), let
\[
L(x)=\int_{|s|=a}\Phi_k(x-s)\,dS(s).
\]
Rotational symmetry and the radial Helmholtz equation, or direct angular integration, give
\[
L(x)=
\begin{cases}
a e^{ika}j_0(k|x|),&|x|<a,\\
a^2j_0(ka)e^{ik|x|}/|x|,&|x|>a.
\end{cases}
\]
For direct integration, with \(r=|x|>0\), substitute \(u=\sqrt{r^2+a^2-2ra\cos\theta}\) in the polar integral, obtaining
\[
L(x)=\frac{a}{2ikr}\left(e^{ik(r+a)}-e^{ik|r-a|}\right).
\]
This gives both formulas, with the continuous value at \(r=0\).

Take \(a=\pi/k\). Then \(L=0\) outside the sphere and \(L=-a j_0(kr)\) inside. Compare \(L\) with the identically zero field. The density of \(L\) is the nonzero constant 1. Exterior equality and smooth continuation of the zero field hold, but interior equality fails.

This targets the generic jump/continuation inference in the attempted application of Ramm's lifting argument, not the full physical premise of the terminal problem. There is no terminal obstacle counterexample in this calculation. ∎

# proposition prop:concentric-illumination-classification

## statement

Fix \(0<a<b\), \(k>0\), and a smooth entire solution \(q\) of \((\Delta+k^2)q=0\). Let \(j_\ell,y_\ell\) be spherical Bessel functions and \(h_\ell^{(1)}=j_\ell+i y_\ell\). Define
\[
\mathcal R=\{\ell\ge0:
j_\ell(ka)y_\ell(kb)-j_\ell(kb)y_\ell(ka)=0\}.
\]
The balls \(B_a,B_b\) have equal full complex scattered far fields under the same illumination \(q\) if and only if \(q\) is a finite sum of the regular spherical waves \(j_\ell(kr)Y_{\ell m}(\hat x)\) with \(\ell\in\mathcal R\). The set \(\mathcal R\) is finite. In particular equality is impossible for any coefficient-one plane wave.

## proof

Separation in spherical harmonics and regularity at the origin give coefficients \(a_{\ell m}\) with
\(q=\sum a_{\ell m}j_\ell(kr)Y_{\ell m}\).
An outgoing solution outside \(B_a\) has components \(b_{\ell m}h_\ell^{(1)}(kr)Y_{\ell m}\). These facts follow by projecting the Helmholtz equation onto the complete spherical harmonic basis: the radial equation has independent solutions \(j_\ell,y_\ell\), regularity removes \(y_\ell\), and the Sommerfeld condition selects \(h_\ell^{(1)}\). Projections can be taken on compact spherical annuli, where the fields are smooth.

If the far fields agree, Rellich implies that the total solution outside \(B_a\) also vanishes on \(r=b\). For each mode this gives
\[
a_{\ell m}j_\ell(ka)+b_{\ell m}h_\ell^{(1)}(ka)=0,\qquad
a_{\ell m}j_\ell(kb)+b_{\ell m}h_\ell^{(1)}(kb)=0.
\]
The Wronskian of \(j_\ell,y_\ell\) is \(1/s^2\), as follows from their radial ODE and the normalization at the origin; hence they never vanish simultaneously for positive real \(s\), and \(h_\ell^{(1)}(ka)\ne0\). Eliminating \(b_{\ell m}\) shows \(a_{\ell m}=0\) unless \(\ell\in\mathcal R\).

For \(\ell\in\mathcal R\), there is a nonzero radial solution \(f\) on \((a,b)\) with both endpoint values zero and angular degree \(\ell\). Put \(v(r)=r f(r)\). Integration by parts and the first interval Poincare inequality give
\[
k^2=
\frac{\int_a^b\left(|v'|^2+\ell(\ell+1)r^{-2}|v|^2\right)dr}
{\int_a^b|v|^2dr}
\ge \frac{\pi^2}{(b-a)^2}+\frac{\ell(\ell+1)}{b^2}.
\]
Only finitely many nonnegative integers satisfy this, proving finiteness.

Conversely, for a finite sum supported on \(\mathcal R\), set
\[
b_{\ell m}=-a_{\ell m}\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}.
\]
The finite outgoing sum has zero total trace on both spheres and therefore is the physical scattered solution for both balls. Their far fields coincide.

A finite sum of regular spherical waves is \(O(r^{-1})\) uniformly at infinity; each fixed-degree \(j_\ell(kr)\) has this asymptotic by its elementary recurrence from \(j_0,j_1\). A coefficient-one plane wave has modulus one everywhere. Thus it cannot be an allowed finite sum. ∎

# example ex:exact-radial-control

## statement

For the auxiliary common incident field \(j_0(kr)\), all positive radii \(a+m\pi/k\) have the same full complex far field as radius \(a\).

## proof

The physical total and scattered fields for radius \(a\) are
\[
V_a(r)=e^{-ika}\frac{\sin(k(r-a))}{kr},\qquad
w_a(r)=-e^{-ika}\sin(ka)\frac{e^{ikr}}{kr}.
\]
They satisfy the radial Helmholtz equation, zero total boundary trace, and the outgoing condition. Replacing \(a\) by \(a+m\pi/k\) leaves both expressions unchanged where they are defined. This is an exact counterexample for another illumination, and hence an auxiliary control only. It is also the normalized version of Kress's example (1.5)–(1.8), which uses \(\sin(kr)/r\).

For the statement used from that source: at fixed \(k>0\), incident \(q(x)=\sin(k|x|)/|x|\), and a ball of radius \(a\), the scattered wave is \(-e^{-ika}\sin(ka)e^{ikr}/r\). paper_id: Kress, Uniqueness and numerical methods in inverse obstacle scattering; theorem_id: equations (1.5)–(1.8); arXiv id: not applicable; URL as above. The incident normalization differs from the input, which is precisely why it is not a terminal construction. ∎

# Source audit and failed proof transfers

**Ikehata, 1912.05139.** Theorem 1.2 states: if a common connected open ambient set \(\Omega\) contains the closures of the candidate obstacles and admits real \(v\in C^2(\Omega)\) with \(v>0\) and \(\Delta v+k_0^2v\le0\), then at any \(0<k\le k_0\) the full far field for a fixed direction uniquely identifies the obstacle in this class. paper_id: Masaru Ikehata, *On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*; theorem_id: Theorem 1.2; arXiv id: 1912.05139; URL: https://arxiv.org/abs/1912.05139.

The complete paper was read locally. The proof divides the difference-cell eigenfunction by \(v\), obtaining a divergence equation whose zeroth-order coefficient is nonpositive. The maximum principle then removes the cell. The extra positivity assumption is essential: Proposition 1.1 in the paper states that for bounded connected \(\Omega\), such a positive supersolution at \(k\) exists exactly when \(k^2\le\lambda_1(\Omega)\). Its proof uses exhaustion, the first eigenfunction and the maximum principle. The input imposes no such spectral/geometric bound. The paper also describes Gintides's second-eigenvalue refinement; the two independent phases above reproduce its mechanism instead of treating it as an unrestricted theorem.

**Ramm, 1611.09952v2.** Lemma 4 claims, in the connected \(C^2\) obstacle-boundary setting of that paper: all-incidence far-field equality gives equality of exterior Green kernels; moreover equality for one fixed incidence \(\alpha_0\) gives \(G_1(x,y_0,k)=G_2(x,y_0,k)\) for common exterior \(x\) and \(y_0=-\tau\alpha_0+\eta\) with \(\tau>0\), \(\eta\perp\alpha_0\), and exterior source points. paper_id: A. G. Ramm, *Inverse obstacle scattering with non-over-determined data*; theorem_id: Lemma 4; arXiv id: 1611.09952; URL: https://arxiv.org/abs/1611.09952.

The theorem and proof, especially equations (19)–(20), were read. The all-incidence argument has angular information unavailable here. The one-incidence argument continues an equality of layer potentials through their source surfaces before appealing to a jump. The resonant-layer hostile test above disproves that generic continuation inference. Therefore this proof is not adopted. This identifies an unsupported bridge, not a counterexample to the claimed physical theorem. A further proposed edge argument in the paper assumes every edge forces a singular gradient, which is also false as a generic local Helmholtz assertion: \(\sin(ax_1)\sin(bx_2)\), with \(a^2+b^2=k^2\), is smooth through the perpendicular Dirichlet planes.

**Liu, 2408.10132v2.** Theorem 2.1 says: for each fixed pair of distinct sound-soft obstacles, equality of their complete far fields occurs on a measure-zero exceptional set of randomly chosen frequency or direction in the stated parameter ranges. paper_id: Hongyu Liu, *Solving Schiffer's problem in inverse scattering theory almost surely*; theorem_id: Theorem 2.1; arXiv id: 2408.10132; URL: https://arxiv.org/abs/2408.10132.

Its statement and spectral proof were read. Discreteness of the difference-cell spectrum and finite-dimensionality for fixed eigenvalues concern that fixed pair. The target fixes \(k,d\) first and quantifies over all pairs. No interchange of these quantifiers is justified. In an abstract probability space, every singleton has measure zero while the union of all singletons is the whole space; this is a precise hostile test of the generic quantifier inference, not an obstacle counterexample.

**Kow–Larson–Salo–Shahgholian, 2204.13934.** Proposition 2.1 states: for \(k>0\), bounded open \(D\), and a compactly supported interior distribution \(\mu\in\mathcal E'(D)\), the quadrature identity \(\int_D w=\langle\mu,w\rangle\) for every integrable Helmholtz solution in \(D\) is equivalent to existence of a distribution \(u\) with \((\Delta+k^2)u=\chi_D-\mu\) and \(u=|\nabla u|=0\) outside \(D\). paper_id: Pu-Zhao Kow, Simon Larson, Mikko Salo, Henrik Shahgholian, *Quadrature domains for the Helmholtz equation with applications to non-scattering phenomena*; theorem_id: Proposition 2.1; arXiv id: 2204.13934; URL: https://arxiv.org/abs/2204.13934.

The definitions, Proposition 2.1, Theorem 1.2 and their proofs, and the non-scattering Corollary 1.9 were read locally. Here a non-scattering domain is a penetrable configuration with a chosen contrast \(h\) and an incident wave positive on the boundary. Cauchy–Kowalevski constructs a local field with \((\Delta+k^2)u=1\) and zero value and normal derivative, and a cutoff moves residual forcing to \(\mu\). The volume forcing and adjustable contrast are essential. Removing them while retaining zero Cauchy data forces the homogeneous local field to be zero. Thus this is not a sound-soft construction for the terminal plane wave.

# Mechanism ledger and hostile findings

| Mechanism | Substantive work | Exact boundary of progress |
|---|---|---|
| M1: outgoing-field synthesis and common nodal boundaries | Complete finite-multipole obstruction; complete concentric-illumination classification; explicit radial control; quantitative shell isolation candidate; quadrature transfer audit | No convergent unrestricted outgoing field with two admissible zero boundaries has been constructed. |
| M2: Euclidean symmetry or transplantation | Exact normalization laws; translation exclusion; continuous axial symmetry inheritance | A discrete symmetry or Euclidean transplantation producing identical angular output remains unconstructed. Spectral or matrix-conjugacy data would not suffice. |
| M3: unrestricted uniqueness through difference cells and incoming phase | General bounded-cell reduction without regularity assumptions on the cell; independent phases; hostile degenerate-eigenfunction and layer-jump tests | Multiplicity at least two is permitted. There is no proved argument excluding all such cells for the physical plane wave. |

The proposed implication “an auxiliary radial or eigenfunction construction can be continued to the prescribed plane wave” failed two exact tests: the concentric classification requires only finitely many incident angular degrees, while a plane wave has infinitely many; and the quantitative spherical-band theorem excludes even arbitrarily small nonzero plane-wave components in the stated bands.

The stronger claim “radiation plus a plane wave gives positive forward current everywhere” also fails without obstacle conditions. For \(U=e^{ikz}+C e^{ikr}/r\), at \(x=(r_0,0,0)\) choose \(C=-2r_0e^{-ikr_0}\). Then \(U=-1\), \(\partial_zU=ik\), and \(\operatorname{Im}(\overline U\,\partial_zU)=-k<0\). This is an exact outgoing auxiliary field, but the finite-multipole theorem shows it cannot furnish a compact Dirichlet boundary. It does not refute a claim restricted to physical obstacle fields.

No numerical residual, finite-mode approximation, alternative illumination, spectral simplicity assumption, or unverified literature claim has been promoted to a terminal solution.

# First unresolved implication

**Uniqueness direction, CONJECTURAL:** equality of terminal far fields gives equality of the total fields in the unbounded common exterior and a bounded difference cell with two independent Dirichlet eigenfunctions at \(k^2\). The unproved next implication is that the exact coefficient-one incoming plane-wave behavior prohibits every such cell for arbitrary admissible obstacles, including multiple eigenvalues, strictly nested analytic boundaries, and intersecting smooth boundaries.

**Selected construction direction, CONJECTURAL:** produce a convergent outgoing Helmholtz field \(w\) and two distinct admissible boundaries on which \(e^{ikx\cdot d}+w=0\), with all singularities inside the relevant obstacles. No construction meeting these conditions has been obtained. A finite expansion about one center is now excluded by an independently checked theorem; arbitrary infinite expansions and distributed sources are not covered by it.

The exact next research action is to study the map from a multiple-eigenvalue difference cell's Cauchy data to its incoming angular distribution and determine whether a single Dirac incoming direction can occur with two compact smooth Dirichlet interfaces. Neither finite-dimensional eigenspaces nor flux conservation alone supply that implication. Any proposed realization or obstruction must be tested against the exact nodal-boundary and radiation conditions.


<!-- Source artifact: angular_reduction.md -->

# lemma lem:finite-generalized-incidence-kernel

## statement

Fix distinct admissible obstacles \(D_1,D_2\) and \(k>0\). For a complex distribution \(g\in\mathcal D'(\mathbb S^2)\), define the entire incident wave
\[
H_g(x)=\langle g(\omega),e^{ikx\cdot\omega}\rangle.
\]
Let \(\mathcal N\) be the vector space of distributions for which the two physical scattered far fields for this same incident wave are equal. Then \(\mathcal N\) is finite-dimensional. More precisely, it injects into the complex Dirichlet eigenspace at \(k^2\) of a bounded difference cell depending only on the two obstacles.

This necessary condition does not by itself exclude \(\delta_d\in\mathcal N\), which is the incoming distribution of the terminal coefficient-one plane wave.

## proof

A distribution on the compact sphere has finite order. Differentiating the exponential in the pairing is legitimate on compact sets in \(x\), so \(H_g\) is smooth, entire analytic, and solves the Helmholtz equation. Its boundary data on either compact smooth obstacle is smooth, hence the outgoing exterior problem is defined. These solution and far-field maps are linear.

Construct the fixed geometric difference cell \(O\) and select an index \(j\) exactly as in Lemma lem:general-difference-cell in research_core.md: take the unbounded common exterior \(E\), choose a nonempty component of \(G_{D_j}\setminus\overline E\), and use distinctness of the regular open obstacles to guarantee nonemptiness. This construction is independent of \(g\).

For \(g\in\mathcal N\), Rellich gives equality of the two total fields on \(E\), because their common incident field cancels. The boundary argument and zero-value truncation from that lemma apply without using the particular plane-wave asymptotics. Thus \(U_{D_j,g}|_O\in H^1_0(O)\) and solves the Dirichlet eigenvalue equation at \(k^2\).

The linear restriction map \(g\mapsto U_{D_j,g}|_O\) is injective on \(\mathcal N\). If its value is zero, unique continuation gives \(U_{D_j,g}=0\) throughout the connected exterior. Consequently \(H_g\) agrees there with the negative of an outgoing field, so the entire Helmholtz field \(H_g\) is itself outgoing at infinity.

An entire outgoing Helmholtz field is zero. One way to check this standard consequence of Rellich is to integrate Green's identity on a ball: the imaginary part of the outward flux is zero because the interior energy is real. The outgoing asymptotic then makes that flux limit \(k\int_{\mathbb S^2}|H_g^\infty|^2\), so the far field is zero. Rellich and unique continuation give \(H_g=0\) globally.

Finally \(H_g\) is the Fourier transform, up to the fixed sign convention, of the compactly supported distribution obtained by embedding \(g\) on the sphere of radius \(k\). Injectivity of the Fourier transform on tempered distributions and injectivity of this embedding imply \(g=0\).

The Dirichlet eigenspace in \(H^1_0(O)\) is finite-dimensional even if \(\partial O\) is irregular: zero extension into a containing ball gives compact embedding into \(L^2(O)\), and the Dirichlet form has compact resolvent. Therefore the injection proves the claim. ∎

# Hostile test and dependency boundary

The full auxiliary construction in scoped_angular_v1.md shows that even analyticity, reciprocal symmetry, unitarity, trivial kernel on \(L^2\), and a finite kernel on all distributions permit a kernel equal to \(\operatorname{span}\{\delta_d,\delta_{-d}\}\). Thus the proposed further implication from these abstract properties to smoothness of \(\mathcal N\) is REFUTED.

No operator in that construction is known here to come from a Dirichlet obstacle. The first unresolved physical arrow is a geometric restriction on actual obstacle far-field operators that either rules out such a Dirac-containing kernel or realizes it by an exact admissible pair. This work does not supply that restriction or realization.


<!-- Source artifact: scoped_angular_v1.md -->

# Scope

This is an auxiliary operator theorem testing a proposed uniqueness bridge. These operators are not asserted to be scattering operators of admissible obstacles. The theorem does not resolve either terminal alternative.

The conjectural bridge being tested is: analyticity of the scattering kernel, reciprocity, unitarity, and finite-dimensionality of the difference kernel on distributions force that distributional kernel to contain only smooth functions, excluding a Dirac incoming direction. The construction below disproves that implication at the stated abstract level, even when the difference has trivial kernel on \(L^2\).

We use ordinary spectral calculus for bounded self-adjoint operators, the complete real spherical harmonic basis on \(\mathbb S^2\), convergence of its partial sums in \(C^\infty\) for smooth functions, and the holomorphic Cauchy estimates for polynomials. No external research-paper theorem is needed.

# definition def:adjusted-polynomials

## statement

Fix \(p\in\mathbb S^2\), and write \(M=\mathbb S^2\), with surface measure of total mass \(4\pi\). Let
\[
V=\{f\in C^\infty(M):f(p)=f(-p)=0\}.
\]
From each real spherical harmonic \(Y_{\ell m}\), form
\[
g_{\ell m}(\theta)=
\begin{cases}
Y_{\ell m}(\theta)-Y_{\ell m}(p),&\ell\text{ even},\\
Y_{\ell m}(\theta)-Y_{\ell m}(p)(p\cdot\theta),&\ell\text{ odd}.
\end{cases}
\]
Discard identically zero functions and enumerate the rest as \(g_1,g_2,\ldots\). Each is the restriction of a real polynomial \(G_n\) on \(\mathbb R^3\), extended as a polynomial on \(\mathbb C^3\). Choose such extensions, and put
\[
M_n=\max_{|z|\le n+2}|G_n(z)|,\qquad
\varepsilon_n=\frac{2^{-n}}{1+M_n^2},\qquad
\gamma=\frac1{100\pi}.
\]

# lemma lem:dense-vanishing-polynomials

## statement

Each \(g_n\) lies in \(V\), has definite even or odd antipodal parity, and the complex span of all \(g_n\) is dense in \(V\) for the \(C^\infty\) topology.

## proof

The parity identity \(Y_{\ell m}(-\theta)=(-1)^\ell Y_{\ell m}(\theta)\) proves the first two assertions. For \(f\in V\), let \(P_N\) be its finite spherical harmonic partial sums. They converge to \(f\) in \(C^\infty\). Define
\[
\widetilde P_N(\theta)
=P_N(\theta)-\frac{P_N(p)+P_N(-p)}2
-\frac{P_N(p)-P_N(-p)}2(p\cdot\theta).
\]
The correction terms tend to zero in \(C^\infty\), and \(\widetilde P_N\in V\). Splitting its harmonic expansion into even and odd degrees shows it is exactly the corresponding linear combination of adjusted harmonics \(g_{\ell m}\). Thus \(\widetilde P_N\to f\) in \(C^\infty\). ∎

# lemma lem:analytic-positive-operator

## statement

The kernel
\[
K(z,w)=\gamma\sum_{n=1}^\infty\varepsilon_nG_n(z)G_n(w)
\]
is entire on \(\mathbb C^3\times\mathbb C^3\). Its restriction to \(M\times M\) defines a positive self-adjoint compact operator \(T\) on \(L^2(M)\), of norm at most \(1/25\), with a continuous extension \(T:\mathcal D'(M)\to C^\infty(M)\). It is injective on \(L^2(M)\), while
\[
\ker_{\mathcal D'(M)}T=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]
Its real kernel obeys \(K(\theta,\eta)=K(\eta,\theta)=K(-\theta,-\eta)\).

## proof

On any fixed compact subset of \(\mathbb C^3\times\mathbb C^3\), all sufficiently large \(n\) satisfy \(|G_n(z)G_n(w)|\le M_n^2\). The corresponding weighted terms are bounded by \(2^{-n}\). Locally uniform convergence of the series of polynomials proves that \(K\) is entire, with locally uniform convergence of all derivatives. Its restriction is smooth and so is a smoothing kernel. This defines its action on distributions by pairing in the second variable.

The kernel is real and symmetric on real points. Each term is a positive rank-one operator on \(L^2(M)\), so the sum is positive and self-adjoint. Furthermore
\[
\|T\|\le\gamma\sum_n\varepsilon_n\|g_n\|_2^2
\le4\pi\gamma\sum_n2^{-n}=\frac1{25}.
\]
Compactness follows either from smoothness of the kernel or from norm convergence of the rank-one sums. The parity of each \(g_n\) gives joint antipodal invariance.

For a complex distribution \(u\), let \(\bar u(\phi)=\overline{u(\bar\phi)}\). The following identity is justified by convergence in the smooth test-function topology:
\[
\bar u(Tu)=\gamma\sum_n\varepsilon_n|u(g_n)|^2.
\]
For clarity, every distribution on compact \(M\) has finite order \(m\). Cauchy estimates on a fixed-radius complex neighborhood of the real sphere imply \(\|g_n\|_{C^m(M)}\le C_m M_n\); finitely many initial indices can be absorbed in the constant. Thus the scalar series is absolutely summable, bounded by a constant times \(\sum_n2^{-n}\). This also justifies both distributional pairings and their interchange with the sum.

If \(Tu=0\), positivity of the right side forces \(u(g_n)=0\) for every \(n\). By the preceding density lemma, \(u\) annihilates \(V\). The evaluation map \(f\mapsto(f(p),f(-p))\) from \(C^\infty(M)\) onto \(\mathbb C^2\) is surjective (use \(1\) and \(p\cdot\theta\)), with kernel \(V\). Its annihilator is therefore exactly the span of \(\delta_p,\delta_{-p}\). Conversely each of these point masses annihilates every \(g_n\), hence is killed by \(T\).

No nonzero linear combination of these two distinct point masses is represented by an \(L^2\) function. Therefore the \(L^2\) kernel of \(T\) is zero. ∎

# lemma lem:analytic-unitary-pair

## statement

Set \(S_1=e^{iT}\) and \(S_2=e^{2iT}\). They are distinct unitary operators on \(L^2(M)\). Each \(S_j-I\) has an analytic kernel, symmetric under transposition and invariant under joint antipodal reversal. They extend to distributions by the identity plus this smoothing kernel, and
\[
\ker_{\mathcal D'(M)}(S_1-S_2)
=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]

## proof

Bounded self-adjointness of \(T\) makes both exponentials unitary. To verify analyticity of their smoothing parts, use the series for the exponentials. For \(n\ge2\), the kernel of \(T^n\), continued to complex \(z,w\), can be written by composing the two end kernels of \(T\) with \(T^{n-2}\) on \(L^2(M)\). On each fixed compact set in \(z,w\), its absolute value is at most
\[
C_R^2\|T\|^{n-2},
\]
where \(C_R\) bounds the \(L^2\) norms of the two end kernels there. Hence the exponential kernel series converges locally uniformly in complex \(z,w\), proving analyticity. Powers of the symmetric kernel are symmetric, and \(T\) commutes with the antipodal map, so these properties persist.

Define the entire scalar function
\[
\psi(z)=
\begin{cases}
(e^{iz}-e^{2iz})/z,&z\ne0,\\
-i,&z=0.
\end{cases}
\]
It has no zeros on \([0,1/25]\). Functional calculus therefore makes \(\psi(T)\) boundedly invertible on \(L^2(M)\).

For any distribution \(u\), \(Tu\) is smooth and belongs to \(L^2(M)\). The exponential series gives
\[
(S_1-S_2)u=\psi(T)\,Tu.
\]
This equality is justified by the convergent power series applied after the first smoothing factor \(T\). Since \(\psi(T)\) is invertible on \(L^2(M)\), the left side vanishes exactly when \(Tu=0\). The previous lemma identifies the distributional kernel. It also implies that \(S_1-S_2\) is injective on \(L^2(M)\), and in particular \(S_1\ne S_2\). ∎

# theorem thm:angular-regularity-bridge-fails

## statement

For every \(p\in\mathbb S^2\), there are distinct unitary operators \(S_1,S_2\) on \(L^2(\mathbb S^2)\) such that:

1. \(S_j-I\) has a real-analytic complex-valued kernel \(A_j(\theta,\eta)\) satisfying the reciprocity symmetry
\[
A_j(\theta,\eta)=A_j(-\eta,-\theta).
\]
2. \(S_1-S_2\) is injective on \(L^2(\mathbb S^2)\).
3. Their natural identity-plus-smoothing extensions to distributions have the finite-dimensional nonsmooth kernel
\[
\ker_{\mathcal D'(\mathbb S^2)}(S_1-S_2)
=\operatorname{span}_{\mathbb C}\{\delta_p,\delta_{-p}\}.
\]

Consequently analyticity, this reciprocity symmetry, unitarity, and finite-dimensionality of the distributional difference kernel do not imply that the kernel consists of smooth functions, and do not exclude agreement on a Dirac incoming direction.

## proof

Use the construction and the three preceding lemmas. Symmetry under transposition and joint antipodal reversal imply
\[
A_j(-\eta,-\theta)=A_j(\eta,\theta)=A_j(\theta,\eta).
\]
The other assertions are exactly those of Lemma lem:analytic-unitary-pair. In particular \(S_1\delta_p=S_2\delta_p\) despite \(S_1\ne S_2\) and the trivial \(L^2\) difference kernel. These are auxiliary operators; no realization by physical Dirichlet obstacles has been proved. ∎


<!-- Source artifact: standing_wave_control.md -->

# Scope

This is a fresh exact auxiliary construction. It retains smooth analytic obstacles, the same prescribed \(k,d\), connected exteriors and exact full complex far-field equality, but changes the incident wave. It is therefore not alternative B. It tests the overly broad suggestion that an infinite angular spectrum by itself prevents common compact nodal boundaries.

# proposition prop:nonconcentric-standing-wave-control

## statement

For every \(k>0\) and \(d\in\mathbb S^2\), the real entire incident field
\[
q(x)=j_0(k|x|)+10^{-4}\cos(kx\cdot d)
\]
admits two distinct bounded star-shaped real-analytic sound-soft obstacles with connected exteriors and exactly identical zero scattered far fields. Their boundaries lie respectively in the radial bands
\[
\frac{\pi-10^{-2}}k<|x|<\frac{\pi+10^{-2}}k,\qquad
\frac{2\pi-10^{-2}}k<|x|<\frac{2\pi+10^{-2}}k.
\]
These boundaries are not spheres centered at the origin.

## proof

Put \(\delta=10^{-2}\), \(\eta=10^{-4}\), \(s=k|x|\), and \(\mu=\hat x\cdot d\in[-1,1]\). For \(n=1,2\), consider
\[
f(s,\mu)=\frac{\sin s}{s}+\eta\cos(s\mu),\qquad
|s-n\pi|\le\delta.
\]
At the endpoints \(s=n\pi\pm\delta\), the two values of \(j_0(s)\) have opposite signs and magnitude at least
\[
\frac{\sin\delta}{2\pi+\delta}>\frac{\delta/2}{9}=\frac1{1800}>\eta.
\]
Here \(3<\pi<4\) and \(\sin\delta>\delta/2\) suffice. Adding the cosine term preserves these opposite signs, uniformly in \(\mu\).

On either interval,
\[
j_0'(s)=\frac{s\cos s-\sin s}{s^2}.
\]
Write \(s=n\pi+\tau\), \(|\tau|\le\delta\). Since \(s>2\), \(\cos\tau>1/2\) and \(|\sin\tau|<\delta\), the numerator has sign \((-1)^n\) and magnitude greater than \(s/2-\delta>0.99\). Also \(s<9\), so \(|j_0'(s)|>0.99/81>1/100\). The perturbation has derivative in \(s\) of magnitude at most \(\eta\). Thus \(\partial_s f\) has the same strict sign throughout each band.

The intermediate value theorem and strict monotonicity give a unique root \(s_n(\mu)\) in the interior of each band, for every \(\mu\in[-1,1]\). The analytic implicit function theorem applies uniformly near each root because \(\partial_s f\ne0\). Uniqueness patches these local roots, so \(\theta\mapsto s_n(\theta\cdot d)\) is a real-analytic function on the entire sphere.

Define
\[
D_n=\{r\theta:\theta\in\mathbb S^2,\ 0\le r<k^{-1}s_n(\theta\cdot d)\}.
\]
The lower positive radial bound shows this includes a neighborhood of 0 and is open there; elsewhere openness follows from the strict radial inequality. The positive analytic radial function parametrizes a compact embedded real-analytic boundary. The set is bounded and star-shaped. Its exterior is connected: every exterior point can be moved outward along its ray to a common larger sphere, and that sphere connects all such rays. The two radial bands are disjoint, so \(\overline{D_1}\subset D_2\) and the obstacles are distinct.

By construction \(q=0\) on both boundaries. The incident field is a smooth entire Helmholtz solution, since both \(j_0(k|x|)\) and \(\cos(kx\cdot d)\) are. For either obstacle, scattered field zero solves the exterior equation, radiation condition and Dirichlet condition. Exterior uniqueness identifies it as the physical scattered field, so both full complex far fields are exactly zero.

Finally, if a radial function \(s_n(\mu)\) were constant \(s_*>0\), the equality \(j_0(s_*)+\eta\cos(s_*\mu)=0\) for every \(\mu\in[-1,1]\) would make \(\cos(s_*\mu)\) constant on an interval, which is impossible. Thus neither boundary is an origin-centered sphere. Uniqueness of each root and evenness in \(\mu\) imply \(D_n=-D_n\); a ball with this symmetry has center 0. Therefore neither boundary is a sphere with any center. ∎

# Meaning of the test

The incident angular distribution is the sum of the uniform spherical density for \(j_0\) and two Dirac masses at \(d,-d\), with equal real coefficients. It is not the single coefficient-one Dirac mass of the terminal incident wave. Its real and imaginary total-field components are dependent, so it does not contradict the phase-independence or spherical-band theorem.

This also disproves a stronger potential regularity claim for actual obstacle scattering: a distributional non-scattering incident density need not be smooth, even for bounded real-analytic Dirichlet obstacles. The unresolved issue is the specific single traveling plane wave, not absence of all singular angular distributions or all infinite spherical expansions.


<!-- Source artifact: degenerate_shell_seed.md -->

# Scope and purpose

This is an exact auxiliary seed for the next construction attempt. It supplies two concentric admissible obstacles and a common total field with independent real and imaginary parts. Its incident field is a finite spherical superposition, not the terminal plane wave. It therefore does not resolve B.

# proposition prop:explicit-double-degree-shell

## statement

Define positive numbers
\[
P=\frac{-15+\sqrt{160\pi^2-375}}4,\qquad
a=-\pi+\sqrt{\pi^2+P},\qquad b=a+2\pi.
\]
For the unit-wavenumber annulus \(a<r<b\), the Dirichlet eigenvalue 1 has radial modes of both spherical degrees 0 and 3. Thus its multiplicity is at least eight.

For any fixed \(k>0\), the annulus \(a/k<r<b/k\) has Dirichlet eigenvalue \(k^2\) of multiplicity at least eight. A finite spherical incident field gives exactly identical physical scattered far fields for its two bounding balls, with a common total field having independent real and imaginary parts.

## proof

The number \(P\) is positive because \(\pi>3\) implies \(160\pi^2-375>225\). It obeys
\[
2P^2+15P+75-20\pi^2=0.
\]
The definitions give \(a>0\), \(b-a=2\pi\), and \(ab=P\). Degree 0 has a nonzero radial solution proportional to \(\sin(r-a)/r\), vanishing at both endpoints.

The degree-3 spherical Bessel functions have the explicit form
\[
j_3(s)=\frac{A(s)\sin s-B(s)\cos s}{s},\qquad
y_3(s)=\frac{-A(s)\cos s-B(s)\sin s}{s},
\]
where \(A(s)=(15-6s^2)/s^3\) and \(B(s)=(15-s^2)/s^2\). These follow from the ordinary spherical Bessel recurrence. Because \(b-a=2\pi\), the trigonometric factors at the two endpoints agree. Therefore the determinant
\(j_3(a)y_3(b)-j_3(b)y_3(a)\)
vanishes precisely when \(A(a)B(b)-A(b)B(a)=0\).

Direct polynomial expansion gives
\[
A(a)B(b)-A(b)B(a)
=\frac{3(b-a)}{a^3b^3}
\left(75-5(a^2+b^2)+25ab+2a^2b^2\right).
\]
Using \(a^2+b^2=(b-a)^2+2ab\), the factor in parentheses becomes
\[
2P^2+15P+75-5(2\pi)^2=0.
\]
Thus
\[
f_\ell(s)=j_\ell(s)y_\ell(a)-y_\ell(s)j_\ell(a),
\qquad \ell=0,3,
\]
vanishes at \(s=a,b\). Neither radial solution is zero, by the Bessel Wronskian. Multiplying \(f_3\) by the seven independent real spherical harmonics of degree 3, and taking the independent degree-0 radial function, produces at least eight independent Dirichlet eigenfunctions. Scaling \(s=kr\) gives the stated eigenvalue \(k^2\).

To display a common physical total field, choose any nonzero real degree-3 harmonic \(Y_3\) and put
\[
U_0(x)=f_0(k|x|)+i f_3(k|x|)Y_3(\hat x),\qquad |x|>a/k.
\]
Its real and imaginary parts are independent, by their distinct angular degrees. It vanishes on both spheres. Using \(h_\ell^{(1)}=j_\ell+i y_\ell\), write
\[
f_\ell(s)=\big(y_\ell(a)-i j_\ell(a)\big)j_\ell(s)
+i j_\ell(a)h_\ell^{(1)}(s).
\]
This decomposes \(U_0\) into a smooth entire incident field made from degrees 0 and 3 and a finite outgoing field. The same decomposition is valid outside either ball, and the total trace is zero on either boundary, so exterior uniqueness gives the same physical scattered field for both obstacles. The balls are bounded, distinct and real analytic with connected exteriors. The only terminal condition not met by this pair is the prescribed coefficient-one plane-wave illumination. ∎

# First unresolved continuation step

For this seed, the two boundary normal derivatives have the form
\[
g_a(\theta)=c_a+i d_aY_3(\theta),\qquad
g_b(\theta)=c_b+i d_bY_3(\theta),
\]
with real constants. A real radial displacement of either boundary imposes a first-order trace variation that is a real multiple of the corresponding \(g\). An outgoing perturbation propagates from the inner sphere to the outer sphere through an analytic smoothing operator. After eliminating the outer real displacement, the remaining equation is a compact real operator equation for the inner displacement.

The unproved next implication is solvability of that equation, and then the nonlinear equations, in a convergent function space for the exact plane-wave incoming term. A formal inverse or an implicit-function assertion is not justified: compactness prevents a bounded inverse between the same infinite-dimensional Sobolev spaces, and the relative boundary phases coincide along the nodal curves of \(Y_3\). The earlier real radial seed failed precisely through an outgoing-mode convergence obstruction.

More explicitly, in normalized coordinates let \(\mathcal P\) map outgoing Dirichlet values at radius \(a\) to values at radius \(b\). Its degree-\(\ell\) multiplier is \(h_\ell^{(1)}(b)/h_\ell^{(1)}(a)\). For an incident perturbation \(q\) and real inner displacement \(h\), the first-order outer value is
\[
q_b-\mathcal Pq_a-\mathcal P(g_a h).
\]
It is a real multiple of \(g_b\) exactly when
\[
\operatorname{Im}\!\left(\overline{g_b}\,\mathcal P(g_a h)\right)
=\operatorname{Im}\!\left(\overline{g_b}\,(q_b-\mathcal Pq_a)\right). \tag{L}
\]
Since \(c_b\ne0\), \(g_b\) never vanishes and this condition is equivalent to the existence of a real outer displacement.

Writing \(\mathcal P=D_R+iD_I\), where the two operators have real diagonal spherical multipliers, the left side of (L) is
\[
c_a c_bD_Ih+d_a d_bY_3D_I(Y_3h)
+c_b d_aD_R(Y_3h)-c_a d_bY_3D_Rh.
\]
This is an exact linearization, not a finite-mode truncation. It isolates the range question for the entire incoming perturbation \(q=p_d-q_0\), where \(q_0\) is the auxiliary incident field of the seed. Compactness refutes an unrestricted bounded-inverse claim on one Sobolev space, but does not decide whether this particular right side lies in the range.

This is a concrete next seed and a precise range/convergence problem, not a completed deformation. Any continuation argument must retain the original incident field and show that no unwanted finite spherical incident component remains.




---

ACTUAL SCOPED VERIFIER: correct, no errors or gaps

# Scope and conventions

This is a complete necessary-condition theorem for distinct equal-data obstacles in the original unrestricted smooth class. It does not assert that the condition is impossible and does not resolve either terminal alternative. The proof is independent of the annular plane-forcing calculation. All dot products in the current identity are ordinary real spatial dot products, with complex conjugation displayed explicitly.

# lemma lem:bounded_zero_trace_phase

## statement

Let $W\subset\mathbb R^3$ be a nonempty bounded connected open set. Suppose $U\in C^\infty(W;\mathbb C)$ solves $(\Delta+k^2)U=0$, never vanishes in $W$, and is the restriction of a Lipschitz function on a neighborhood of $\overline W$ which vanishes on $\partial W$. If there is a continuous real function $\theta$ on $W$ with
\[
U/|U|=e^{i\theta},
\]
then $\theta$ is constant and the real and imaginary parts of $U$ are linearly dependent. No smoothness of $\partial W$ and no boundedness of $\theta$ are assumed.

## proof

The phase is smooth: near each point a smooth logarithm of the nonzero smooth function $U$ exists, and the continuous lift differs from its argument by a locally constant integer multiple of $2\pi$. Define the smooth real current
\[
J=\operatorname{Im}(\overline U\nabla U).
\]
The Helmholtz equation, with real $k^2$, gives
\[
\operatorname{div}J=\operatorname{Im}(|\nabla U|^2+\overline U\Delta U)=0,
\qquad J=|U|^2\nabla\theta. \tag{1}
\]
The Lipschitz extension and its zero boundary values give, for some finite $L$,
\[
|U(x)|\le L\operatorname{dist}(x,\partial W),\quad
|\nabla U(x)|\le L
\]
in a sufficiently small interior boundary layer. Uniform local Lipschitz constants suffice; a finite cover of the compact boundary gives the stated uniform bounds in that layer.

Choose a Lipschitz cutoff $\chi_\varepsilon$ equal to zero when $\operatorname{dist}(x,W^c)\le\varepsilon$, equal to one when that distance is at least $2\varepsilon$, with $0\le\chi_\varepsilon\le1$ and $|\nabla\chi_\varepsilon|\le2/\varepsilon$. Its support is compact in $W$. Use $\chi_\varepsilon\arctan\theta$ as a test in (1). This is an allowed compactly supported Lipschitz test; smooth approximation on its compact support justifies integration by parts. It yields
\[
\int_W\chi_\varepsilon\frac{|U|^2|\nabla\theta|^2}{1+\theta^2}
=-\int_W\arctan\theta\,J\cdot\nabla\chi_\varepsilon. \tag{2}
\]
The right side has absolute value at most
\[
2\pi L^2\,\big|\{x\in W:\operatorname{dist}(x,W^c)<2\varepsilon\}\big|.
\]
Indeed $|J|\le2L^2\varepsilon$ on the support of the cutoff gradient and $|\arctan\theta|\le\pi/2$. The layer volumes tend to zero: they are bounded measurable sets decreasing to the empty set. On every compact subset of $W$ the cutoff is eventually one. Nonnegativity in (2) therefore makes the integral of $|U|^2|\nabla\theta|^2/(1+\theta^2)$ vanish on every compact subset. Its smooth nonnegative integrand is zero everywhere. Since $U\ne0$, $\nabla\theta=0$ throughout connected $W$. This proves the lemma.

# lemma lem:phase_lift_and_winding

## statement

Let $W\subset\mathbb R^3$ be connected and open, and let $U$ be smooth and nonzero on $W$. Define the smooth real one-form
\[
\alpha=\operatorname{Im}\left(\frac{\nabla U}{U}\right)\cdot dx.
\]
For every closed piecewise $C^1$ curve $\gamma$ in $W$, $\int_\gamma\alpha\in2\pi\mathbb Z$. If every such integral is zero, there is a smooth global real phase $\theta$ with $U/|U|=e^{i\theta}$. In particular, failure of a global phase implies a closed curve with nonzero integer winding.

## proof

Local smooth logarithms show that $\alpha$ is locally the differential of an argument. Continue that argument along a partition of any piecewise smooth path into finitely many logarithm neighborhoods. Around a closed curve the final argument differs from the initial one by an integer multiple of $2\pi$, and its change is the integral of $\alpha$. This proves the first assertion.

If every loop integral is zero, fix $x_0\in W$ and an argument $\theta_0$ of $U(x_0)$. A connected open subset of Euclidean space is connected by polygonal paths. For any $x\in W$ set $\theta(x)=\theta_0+\int_{x_0}^x\alpha$ along such a path. The loop hypothesis makes this independent of the path. Local integration gives $d\theta=\alpha$, and continuing local arguments along the path gives $e^{i\theta}=U/|U|$. This proves the claim without an external covering-space theorem.

# lemma lem:physical_independence_and_disagreement

## statement

Fix the prescribed $k>0,d\in S^2$. For every admissible obstacle $D$, the real and imaginary parts of its physical coefficient-one total field $U_D$ are linearly independent on every nonempty open subset of its connected exterior.

Suppose two admissible obstacles $D_1,D_2$ have equal full complex far fields. Put $G_j=\mathbb R^3\setminus\overline{D_j}$, let $E$ be the unbounded component of $G_1\cap G_2$, and put $\Omega_j=G_j\setminus\overline E$. Then $\Omega_j$ are bounded open sets, $U_j$ vanishes on their boundaries, and the restriction of $U_j$ to every bounded part of $G_j$ has a Lipschitz extension across $\partial D_j$ obtained by setting it to zero in $D_j$. If $D_1\ne D_2$, at least one $\Omega_j$ is nonempty.

## proof

We use the standard exterior Helmholtz facts in the following exact forms: an outgoing Helmholtz field outside a ball has a uniform $e^{ikr}A(\omega)/r+O(r^{-2})$ expansion; zero far field makes it zero outside the ball; a solution vanishing on an open subset of a connected domain is zero throughout; zero Dirichlet solutions are smooth up to a smooth boundary on the exterior side. The first two follow from outgoing Green representation and its spherical-harmonic projections, whose radial factors are outgoing spherical Hankel functions with nonzero leading coefficient. Unique continuation here also follows by lifting a real Helmholtz solution $u(x)$ to the harmonic function $u(x)e^{kt}$ in four real variables and using harmonic analyticity. The boundary assertion is local smooth elliptic boundary regularity for the constant-coefficient operator and zero smooth data; it imposes no condition on the number of boundary components.

If $b\Re U_D+c\Im U_D=0$ on a nonempty exterior open set, unique continuation makes this identity hold throughout the exterior. Along $x=sd$ for sufficiently large positive $s$, the outgoing estimate gives $b\cos(ks)+c\sin(ks)=O(s^{-1})$. The sequences $ks=2\pi n$ and $ks=2\pi n+\pi/2$ give $b=c=0$.

The difference $U_1-U_2$ is outgoing with zero far field outside a ball containing both obstacles, so it vanishes there and then on $E$. Such a ball also makes both $\Omega_j$ bounded. They are open by definition. If $x\in\partial\Omega_j$ is not on $\partial D_j$, then $x\in G_j\cap\partial E$. It must be on the other obstacle boundary: it cannot be inside that obstacle, whose interior is disjoint from $\overline E$, and if it lay in both exteriors, a small connected ball in their intersection meeting $E$ would lie in $E$. Approaching $x$ from $E$ and using equality there and the other field's zero trace proves $U_j(x)=0$. On its own obstacle boundary the trace already vanishes.

Smooth boundary regularity bounds the exterior gradient uniformly on each bounded region. In a smooth boundary chart the zero extension has bounded weak first derivatives: its zero trace eliminates a jump term. Thus it is locally $W^{1,\infty}$ and has a Lipschitz representative. A finite cover of the compact boundary gives uniform local bounds on a neighborhood of any fixed bounded region. This proves the stated extension assertion.

Finally smooth one-sided open sets are regular open: $D_j=\operatorname{int}\overline{D_j}$. If they differ, after possibly exchanging indices $D_2\cap G_1$ is nonempty. This open set is disjoint from $\overline E$ and is contained in $\Omega_1$, proving nonemptiness.

# theorem thm:disagreement_requires_phase_winding

## statement

At the originally prescribed $k>0,d\in S^2$, let arbitrary admissible smooth sound-soft obstacles $D_1,D_2$ have equal full complex far fields for the same coefficient-one plane wave. No connectedness of the obstacles or boundaries, and no extra geometric or spectral condition, is assumed.

Define $E,\Omega_j$ as in Lemma lem:physical_independence_and_disagreement. For every nonempty connected component $V$ of either $\Omega_j$, and every nonempty connected component $W$ of
\[
\{x\in V:U_j(x)\ne0\},
\]
there is a closed piecewise $C^1$ curve $\gamma\subset W$ with
\[
\frac1{2\pi}\int_\gamma
\operatorname{Im}\left(\frac{\nabla U_j}{U_j}\right)\cdot dx
\in\mathbb Z\setminus\{0\}. \tag{3}
\]
Consequently no such $W$ is simply connected. In particular, if $V$ is simply connected, $U_j$ has a complex zero in its interior. If the obstacles differ, at least one such component $V$ exists. These are necessary conditions, not a uniqueness assertion.

## proof

The preceding physical lemma supplies boundedness, zero boundary traces, the Lipschitz extension, and phase independence on every nonempty exterior open set. A component $V$ of an open set is open, and its boundary lies in the boundary of that open set: an interior ball meeting a component is contained in that component. Thus $U_j=0$ on $\partial V$.

The same observation applied inside $V$ shows that a boundary point of $W$ in $V$ is a zero of $U_j$; all other boundary points lie on $\partial V$. Hence $U_j=0$ on the whole $\partial W$. The smooth physical solution and its zero extension provide exactly the Lipschitz extension required by Lemma lem:bounded_zero_trace_phase. If every loop integral in (3) were zero, Lemma lem:phase_lift_and_winding would provide a global real phase. The bounded-zero-trace lemma would make it constant, contradicting physical phase independence on the nonempty open set $W\subset G_j$. This proves (3).

In a simply connected open set every closed curve contracts; local arguments continued along a contraction have zero total change, so its phase winding is zero. Equivalently the locally exact form in the preceding lemma has zero integrals on contractible curves. Therefore (3) excludes simple connectedness of $W$. If $V$ were simply connected and $U_j$ had no interior zero, $W=V$ would contradict this conclusion. The existence of a component for distinct obstacles was already proved. All conclusions retain the original illumination and all allowed obstacle topologies.


---

ACTUAL SCOPED VERIFIER: correct, no errors or gaps

# Scope

This is a complete auxiliary theorem, not alternative A or B. It addresses one aligned complex-source monopole and a proposed continuation argument. The construction in the last theorem preserves the prescribed coefficient-one plane wave, smooth obstacles with connected exteriors, the exterior Helmholtz equation, and identical outgoing far fields. It deliberately fails the sound-soft boundary condition, and the preceding obstruction proves that this particular monopole cannot be repaired by choosing a compact zero boundary on another branch.

The public background is A. M. Tagirdzhanov, A. S. Blagovestchenskii and A. P. Kiselev, *“Complex Source”: Singularities in Real Space*, PIERS Proceedings, Moscow, 2009, pp. 1527–1529; `paper_id=TagirdzhanovBlagovestchenskiiKiselev2009_ComplexSource`, `theorem_id=equations (1)–(5), Sections 1–3`, `arXiv_id=not applicable`. The primary PDF is <https://www.piers.org/pierspublications/PIERS2009MoscowProceedings04.pdf>, downloaded and read locally. Its complex distance is the square root of a complexified Euclidean quadratic form, not the modulus of a complex vector. Its cut has real distributional sources and is not a source-free sound-soft interface. We use its formula as motivation; all assertions needed here are proved below, without using its distributional-source calculations as a theorem.

# definition def:complex_distance

## statement

Fix the originally prescribed $k>0$ and $d\in S^2$. For a real number $a>0$ write
\[
z=x\cdot d,\quad r=|x|,\quad \rho=|x-zd|,\quad
Q(x)=\rho^2+(z-ia)^2=r^2-a^2-2iaz.
\]
On an open set avoiding the ring $Q=0$, a branch $R$ means a single-valued real-analytic function satisfying $R^2=Q$. Necessarily $R\ne0$. For $C\in\mathbb C$ put
\[
w_R(x)=C\frac{e^{ikR(x)}}{R(x)},\qquad U_R(x)=e^{ikz}+w_R(x).
\]

# lemma lem:complex_distance_helmholtz

## statement

For every such branch, $(\Delta+k^2)w_R=0$ on its domain. If the branch agrees at infinity with the square root having positive real part, then
\[
w_R(r\omega)=\frac{e^{ikr}}r C e^{ka\omega\cdot d}+O(r^{-2}),\qquad
(\partial_r-ik)w_R=O(r^{-2}),
\]
uniformly in $\omega\in S^2$.

## proof

Differentiating $R^2=(x-iad)\cdot(x-iad)$ gives
\[
\nabla R=(x-iad)/R,\quad \nabla R\cdot\nabla R=1,\quad \Delta R=2/R.
\]
The dot products here are complex bilinear. For $f(s)=e^{iks}/s$, direct differentiation yields $f''+2f'/s+k^2f=0$. The chain rule proves the differential equation. At infinity the specified branch has the uniformly convergent square-root expansion
\[
R=r-ia\omega\cdot d+O(r^{-1}),\qquad \partial_rR=1+O(r^{-2}).
\]
Substitution and differentiation prove both expansions, including the outgoing Sommerfeld condition.

# lemma lem:no_compact_complex_source_node

## statement

Let $O\subset\mathbb R^3$ be open, let $R$ be any branch in Definition def:complex_distance on $O$, and let $C\in\mathbb C$. The zero set of $U_R$ contains no nonempty compact embedded $C^1$ two-dimensional manifold without boundary in $O$.

## proof

If $C=0$ the assertion is immediate. Suppose $C\ne0$ and such a surface $S$ exists. A compact boundaryless embedded two-dimensional manifold cannot be contained in the plane $z=0$: its inclusion in that plane would be locally open by the inverse function theorem, and its compact image would also be closed, contradicting connectedness and noncompactness of the plane. Thus $S$ has a point with $z\ne0$. A relatively open surface patch cannot be contained in the one-dimensional axis $\rho=0$, so there is a point of $S$ with both $z\ne0$ and $\rho>0$.

Write $R=\xi+i\eta$ near this point. Its defining equation gives
\[
2\xi\eta=-2az,\qquad z=-\xi\eta/a.
\]
In particular $\xi\ne0$. Local cylindrical coordinates are $(\rho,z,\phi)$. The real Jacobian of $(\rho,z)\mapsto(\Re Q,\Im Q)$ equals $-4a\rho\ne0$, and complex squaring at $R\ne0$ is a real local diffeomorphism. Consequently $(\xi,\eta,\phi)$ are local coordinates.

The zero equation is equivalent to
\[
H:=\frac{e^{ik(R-z)}}R=-1/C.
\]
A local argument of $R$ defines
\[
A(\xi,\eta)=\log|H|=-k\eta-\tfrac12\log(\xi^2+\eta^2),\qquad
B(\xi,\eta)=\arg H=k\xi(1+\eta/a)-\arg(\xi+i\eta).
\]
On $S$, $A=-\log|C|$ and, after shrinking to a connected patch, $B$ is constant modulo a fixed integer multiple of $2\pi$, hence constant. Since $A_\xi=-\xi/(\xi^2+\eta^2)\ne0$, the level surface of $A$ is parametrized by $(\eta,\phi)$ and an analytic function $\xi=\xi(\eta)$. The inclusion of the $C^1$ surface patch $S$ into this regular level surface is locally open, again by the inverse function theorem. Therefore $B(\xi(\eta),\eta)$ is constant on a nonempty open interval of $\eta$.

Put $t=\xi^2+\eta^2$. Direct differentiation gives
\[
A_\xi=-\xi/t,\quad A_\eta=-k-\eta/t,\quad
B_\xi=k(1+\eta/a)+\eta/t,\quad B_\eta=k\xi/a-\xi/t,
\]
and hence
\[
at\det\frac{\partial(A,B)}{\partial(\xi,\eta)}
=a+2ka\eta+k(\eta^2-\xi^2)+k^2(a+\eta)t.
\]
Constancy of both $A$ and $B$ on the analytic curve makes this determinant zero. The modulus equation gives $t=|C|^2e^{-2k\eta}$, so on that interval
\[
a+2ka\eta+2k\eta^2+
k\big(k(a+\eta)-1\big)|C|^2e^{-2k\eta}=0. \tag{1}
\]
The left side is entire as a function of the complex variable $\eta$. The identity theorem makes it zero for every real $\eta$. As $\eta\to+\infty$, its exponential term tends to zero while its quadratic term has positive leading coefficient $2k$. This is impossible. The surface does not exist.

# lemma lem:two_smooth_cut_enclosures

## statement

Set $\varepsilon=\delta=a/10$ and define the smooth function
\[
g(z)=\begin{cases}\exp(1-\delta^2/z^2),&z<0,\\0,&z\ge0.\end{cases}
\]
The following are distinct bounded open sets with $C^\infty$ one-sided boundaries and connected exteriors:
\[
D_1=\{\rho^2/(a+\varepsilon)^2+z^2/\varepsilon^2<1\},
\]
\[
D_2=\{r>0:(r-a)^2/\varepsilon^2+g(z)<1\}.
\]
The flat disk $\Sigma_0=\{z=0,\rho\le a\}$ is compactly contained in $D_1$, and the upper hemisphere $\Sigma_+=\{r=a,z\ge0\}$ is compactly contained in $D_2$. The point $p=(a/2)d$ is in a bounded component of the common exterior.

## proof

$D_1$ is an ellipsoid containing the disk in its interior, and its exterior is connected. The smoothness of $g$ at zero follows from the vanishing of every derivative of $e^{-\delta^2/z^2}$ there. Also $g'(z)<0$ for $z<0$, and $g(-\delta)=1$.

Every point of $\overline{D_2}$ satisfies $a-\varepsilon\le r\le a+\varepsilon$ and $z\ge-\delta$. The origin is consequently disjoint from a neighborhood of its closure. Write $F=(r-a)^2/\varepsilon^2+g(z)$. At a point of $F=1$ with $z\ge0$ the radial derivative is nonzero. At a point with $z<0$, the axis cannot occur because on that axis $r=-z\le\delta<a-\varepsilon$. If $r\ne a$, the horizontal component of $\nabla F$ is nonzero. If $r=a$, then $z=-\delta$ and $g'(z)\ne0$. Thus $1$ is a regular level near the closure, and the boundary is a compact smooth one-sided surface. The hemisphere has $F=0$, so is compactly contained in $D_2$.

To check the connected exterior of $D_2$, any point in it at fixed radius can be rotated toward the negative $d$ axis by a path along which $z$ is nonincreasing. Then $g(z)$ is nondecreasing, so a point with $F>1$ stays outside the closure. Radii outside $[a-\varepsilon,a+\varepsilon]$ are outside the closure in every direction. On the negative axis, radii in this interval have $z<-\delta$ and $g(z)>1$. Therefore each exterior point can reach the negative axis and then infinity without meeting the closed obstacle. The origin is handled by the same negative-axis path. This proves connectedness.

Let $H=\{r<a,z>0\}$. Its boundary is $\Sigma_0\cup\Sigma_+$, contained in $D_1\cup D_2$. The point $p$ is outside both closures, because $a/2>\varepsilon$ and $a/2<a-\varepsilon$. It lies in $H$, so its common-exterior component cannot leave the bounded set $H$. The obstacles are distinct since $0\in D_1$ but $0\notin\overline{D_2}$.

# lemma lem:two_branches

## statement

There are branches $R_1$ on $\mathbb R^3\setminus\Sigma_0$ and $R_2$ on $\mathbb R^3\setminus\Sigma_+$ agreeing outside $\overline H$ and satisfying $R_2=-R_1$ in $H$. The latter identity is asserted away from the removed cuts. Both agree with the outgoing branch at infinity.

## proof

For $R_1$ take the principal square root of $Q$. The preimage of the nonpositive real axis is exactly $\Sigma_0$. Define $R_2=R_1$ outside $\overline H$ and $R_2=-R_1$ in $H$, initially away from both cuts. Across an interior point of $\Sigma_0$, the limits of $R_1$ from $z<0$ and $z>0$ are respectively $+i\sqrt{a^2-\rho^2}$ and $-i\sqrt{a^2-\rho^2}$. Thus the two prescribed values of $R_2$ agree. The local analytic square root with that nonzero value is unique and supplies an analytic continuation through the disk. The rim is excluded by $\Sigma_+$. This constructs $R_2$ on the stated whole domain and verifies every assertion.

# theorem thm:complex_source_continuation_test

## statement

For every originally prescribed $k>0,d\in S^2$ there exist explicit distinct bounded smooth obstacles with connected exteriors, and fields $V_j=e^{ikx\cdot d}+v_j$ smooth up to those exteriors, such that $v_j$ are outgoing exterior Helmholtz solutions with exactly identical full complex far fields, but $V_1\ne V_2$ on a bounded component of their common exterior. Neither field is the physical sound-soft total field of its stated obstacle.

Moreover, on every analytic branch of the aligned complex distance in Definition def:complex_distance, the field $e^{ikx\cdot d}+C e^{ikR}/R$, with any constant $C$, has no nonempty compact embedded $C^1$ boundaryless nodal surface. Thus this single-monopole mechanism cannot be made into a sound-soft counterexample by choosing different compact zero boundaries.

## proof

Take any $a>0$, the explicit $D_j,R_j$ above, and $C=ae^{-ka}/4$. Set $v_j=C e^{ikR_j}/R_j$. Each cut is compactly inside its obstacle, so the fields are analytic on neighborhoods of the closed exteriors locally at every finite point. Lemma lem:complex_distance_helmholtz proves the exterior equations and radiation condition. They agree outside a ball, and their common far field in the $e^{ikr}/r$ convention is $C e^{ka\omega\cdot d}$. Any other fixed common normalization preserves this equality.

At the point $p=(a/2)d$ in the bounded common-exterior component, put $R_*=a/2-ia$. Then $R_1(p)=R_*$ and $R_2(p)=-R_*$. Hence
\[
v_2(p)-v_1(p)=-\frac{2C\cos(kR_*)}{R_*}\ne0.
\]
The cosine is nonzero because its argument has nonzero imaginary part, whereas all zeros of complex cosine are real, as follows immediately from its exponential formula.

At the top boundary point $\varepsilon d$ of $D_1$,
\[
|v_1(\varepsilon d)|=\frac{a}{4\sqrt{a^2+\varepsilon^2}}<\frac14.
\]
At the top boundary point $(a+\varepsilon)d$ of $D_2$,
\[
|v_2((a+\varepsilon)d)|=\frac{a}{4\sqrt{a^2+(a+\varepsilon)^2}}<\frac14.
\]
Since the incident wave has modulus one, neither corresponding total trace is zero. These are not sound-soft fields. The final assertion is exactly Lemma lem:no_compact_complex_source_node and applies to both branches and to every other analytic branch in its stated domain. No rotation, scaling, illumination change, or numerical equality was used.


---

ACTUAL SCOPED VERIFIER: candidate_finite_fiber_v1 correct, no errors or gaps; its preceding contact proof also independently passed as candidate_contact_v1

# Candidate provenance and exact scope

This complete scoped proof extends the explicitly supplied and independently verified C4 boundary-order/angle theorem. Its complete supporting proof is reproduced below, followed by new one-sided contact arguments. The supplied source remains immutable. The primary Garofalo–Lin PDF has also been downloaded and its hypotheses and strong-continuation proof read in this workspace. No analyticity across an obstacle boundary is assumed. The terminal uniqueness/counterexample alternatives remain unresolved.

# Scope and definitions

This is a scoped necessary condition for the original fixed-incidence problem. It does not prove universal uniqueness and does not construct an equal-data pair.

Fix the prescribed $k>0$ and $d\in S^2$, with incident coefficient exactly one. An admissible obstacle is a bounded open set $D\subset\mathbb R^3$ with smooth one-sided boundary and connected exterior $G_D=\mathbb R^3\setminus\overline D$. Its physical total field is $U_D=e^{ikx\cdot d}+u_D^s$, with zero Dirichlet trace and outgoing scattered field. Smooth boundary elliptic regularity gives $U_D\in C^\infty(\overline{G_D})$ locally near every finite boundary point, in the usual one-sided sense.

For two such obstacles define $E$ as the unbounded connected component of $G_{D_1}\cap G_{D_2}$. A common boundary point is called visible here precisely when it belongs to $\partial E$. A transverse common boundary point has two distinct tangent planes. Its unoriented acute dihedral angle $\alpha$ lies in $(0,\pi/2]$. The order of $U$ at a boundary point is the least total derivative order with a nonzero one-sided jet there.

# cited theorem thm:elliptic-strong-continuation

## statement

Let $\mathcal O\subset\mathbb R^n$ be connected and open, with $n\geq3$. Let $A(x)$ be a real symmetric matrix whose entries are Lipschitz continuous, and suppose that some $\lambda\in(0,1)$ satisfies
\[
\lambda|\xi|^2\leq \xi^T A(x)\xi\leq\lambda^{-1}|\xi|^2
\quad(x\in\mathcal O,\ \xi\in\mathbb R^n).
\]
Let $v\in H^1_{\mathrm{loc}}(\mathcal O;\mathbb R)$ be a weak solution of
$\operatorname{div}(A\nabla v)=0$. If at one $z_0\in\mathcal O$
\[
\int_{B_r(z_0)}v^2=O(r^N)\quad\text{as }r\downarrow0
\quad\text{for every positive integer }N,
\]
then $v$ vanishes identically in $\mathcal O$.

## source and context

This is the strong unique-continuation conclusion of Nicola Garofalo and Fang-Hua Lin, *Monotonicity Properties of Variational Integrals, $A_p$ Weights and Unique Continuation*, Indiana University Mathematics Journal 35 (1986), 245–268.

- paper_id: GarofaloLin1986_Monotonicity
- theorem_id: Theorem 1.2(i)
- arXiv id: not applicable
- DOI: 10.1512/iumj.1986.35.35015
- [Primary paper](https://sites.math.washington.edu/~blwilson/Nodal/garafalolin86.pdf)
- Local PDF/text: downloads/fixed-incidence-20260907T223124Z/GarofaloLin1986.pdf and .txt.

The paper's equation (1.3) is the real divergence-form weak equation stated above, with Lipschitz and uniform-ellipticity assumptions (1.1)–(1.2). Its infinite-order definition (1.7) is the displayed local $L^2$ condition. Section 2 proves a corrected-frequency monotonicity estimate; Section 3 derives doubling (Theorem 1.3) and iterates that estimate to prove Theorem 1.2(i). These definitions, the relevant proofs, and the dimension requirement have been checked. We apply the theorem on a small connected ball in dimension four after an explicit reflection construction; no boundary version of the theorem is assumed.

# lemma lem:physical-components-and-common-field

## statement

Neither $\operatorname{Re}U_D$ nor $\operatorname{Im}U_D$ vanishes identically on any nonempty open subset of $G_D$. Equal full complex far fields for $D_1,D_2$ imply $U_{D_1}=U_{D_2}$ in $E$.

## proof

The real and imaginary parts solve the real Helmholtz equation. Interior unique continuation here follows from harmonic analyticity: if $(\Delta+k^2)w=0$, then $w(x)e^{ks}$ is harmonic in the additional real variable $s$, hence real analytic. Vanishing on an open set therefore extends throughout a connected domain.

The outgoing scattered field is $O(1/|x|)$ at infinity. For completeness, outside a sphere containing the obstacle, Green representation by its smooth Cauchy data uses the outgoing fundamental solution $e^{ik|x-y|}/(4\pi|x-y|)$ and its normal derivative on that fixed sphere. Their expansions at infinity give this estimate uniformly in direction. Thus along the ray $x=td$, $t\to+\infty$,
\[
U_D(td)=e^{ikt}+O(t^{-1}).
\]
At $t=2\pi n/k$, the real part tends to one; at $t=(2\pi n+\pi/2)/k$, the imaginary part tends to one. Neither component is identically zero, so interior unique continuation gives the first assertion.

For the second, the difference of scattered fields is outgoing outside a ball and has zero far field. Expanding its smooth trace there in spherical harmonics, the outgoing radial solution in degree $\ell$ is a multiple of the spherical Hankel function $h_\ell^{(1)}(kr)$. Its leading outgoing coefficient is a nonzero constant times that multiple. Orthogonality of the spherical harmonics and zero far field make every multiple zero. The difference therefore vanishes outside the ball, and interior unique continuation extends the equality to $E$. This also explains exactly the Rellich uniqueness fact used here.

# lemma lem:finite-boundary-order

## statement

For each nonempty admissible $D$, the physical field $U_D$ has finite vanishing order at every point of $\partial D$. Moreover, there is a finite integer $M_D$ bounding these orders on the entire boundary.

## proof

It suffices first to show that a nontrivial real Helmholtz solution $u$, smooth up to a smooth boundary patch on which $u=0$, cannot have all jets zero at a boundary point $p$.

Write a boundary normal chart as
\[
x=\Phi(y,t)=\gamma(y)+t\nu(y),\qquad y\in\mathbb R^2,\quad t\geq0,
\]
where $\nu$ points into the local exterior and $t=0$ is the boundary. Shrink the chart so it is a smooth diffeomorphism and all coefficient bounds below are uniform. Introduce another variable $s$ and set
\[
v(y,t,s)=u(\Phi(y,t))e^{ks}.
\]
The function $u(x)e^{ks}$ is harmonic in $(x,s)\in\mathbb R^4$ for $t>0$. Pullback of the Euclidean Dirichlet integral gives
\[
\operatorname{div}(A\nabla v)=0,\qquad
A=|\det J|J^{-1}J^{-T},
\]
where $J$ is the Jacobian of $(y,t,s)\mapsto(\Phi(y,t),s)$.

This is a real symmetric smooth uniformly elliptic matrix on a sufficiently small half-ball. Boundary normal coordinates satisfy
\[
\partial_t\Phi\cdot\partial_{y_a}\Phi
=\nu\cdot(\partial_{y_a}\gamma+t\,\partial_{y_a}\nu)=0.
\]
The added $s$ coordinate is orthogonal to the original coordinates as well. Consequently every entry coupling the normal coordinate $t$ to a different coordinate is identically zero throughout the chart, not merely zero on $t=0$.

Let $R(y,t,s)=(y,-t,s)$. On a small full ball centered at $(y(p),0,0)$ define $A_e(y,t,s)=A(y,|t|,s)$ entrywise, and let $v_o$ be the odd extension of $v$ in $t$. The block property just proved means that this even extension is exactly the reflected divergence coefficient matrix. It is Lipschitz, real symmetric, and uniformly elliptic. Because $v$ has zero trace at $t=0$, $v_o\in H^1$.

Here is also the weak equation across the reflecting plane. For a compactly supported smooth full-ball test function $\psi$, substitution $t\mapsto-t$ in the negative half gives
\[
\int A_e\nabla v_o\cdot\nabla\psi
=\int_{t>0} A\nabla v\cdot\nabla(\psi-\psi\circ R)=0.
\]
The final test has zero trace on $t=0$ and compact support away from the remaining half-ball boundary. It is an allowed test by $H^1_0$ approximation in the half-ball. Thus there is no interface distribution or missing boundary source.

If every one-sided jet of $u$ at $p$ were zero, smooth Taylor estimates would give $|u(x)|\leq C_N|x-p|^N$ on the closed local exterior for every $N$. After the smooth coordinate change, multiplication by $e^{ks}$ and odd extension, the corresponding estimates imply
$\int_{B_r}v_o^2=O(r^N)$ for every $N$. The cited theorem applies with $n=4$ and the checked matrix $A_e$; it gives $v_o=0$ in the full ball. Hence $u=0$ on an open exterior subset. Interior unique continuation then gives $u=0$ throughout its connected exterior, a contradiction for either physical real component by the preceding lemma.

In particular $U_D$ has finite order at each boundary point. To obtain a uniform bound, suppose otherwise and choose $p_j\in\partial D$ with order tending to infinity. Compactness of $\partial D$ gives a subsequence converging to $p$. Work in one smooth boundary chart near $p$. Every fixed derivative of $U_D$ is continuous up to the boundary and vanishes at all sufficiently late $p_j$, so it vanishes at $p$. All jets would therefore vanish at $p$, which was excluded. This proves the finite bound $M_D$.

# lemma lem:two-harmonic-planes

## statement

Let $P$ be a nonzero complex homogeneous harmonic polynomial of degree $m$ in three real variables. If $P$ vanishes on two distinct planes through the origin meeting at acute angle $\alpha$, then
\[
\alpha/\pi=p/q
\]
for relatively prime positive integers $p,q$, and $q\leq m$.

## proof

First consider reflection $\sigma$ across one zero plane. The harmonic polynomial $P+P\circ\sigma$ has zero value and zero normal derivative on that plane. Any harmonic polynomial $H$ with those two properties is zero: writing
$H(y,t)=\sum_{j\geq0}t^j H_j(y)$ gives $H_0=H_1=0$ and the recursion
\[
(j+2)(j+1)H_{j+2}=-\Delta_y H_j.
\]
Every coefficient vanishes. Thus $P\circ\sigma=-P$ for either plane reflection.

The product of the two reflections is a rotation through angle $2\alpha$ about their intersection line. It leaves $P$ invariant. If $\alpha/\pi$ were irrational, iterated rotations would be dense in the full circle of rotations about the line. Continuity would make $P$ invariant under all such rotations. But each plane reflection fixes the axial coordinate and the distance from the axis, so rotational invariance would also make $P$ even under that reflection. Its oddness forces $P=0$, a contradiction.

Write $\alpha/\pi=p/q$ in lowest terms. At fixed axial coordinate and cylindrical radius, the restriction of a degree-$m$ polynomial is a trigonometric polynomial in the azimuthal angle, with frequencies between $-m$ and $m$. Rotation invariance forces each nonzero frequency $j$ to satisfy $e^{2\pi i jp/q}=1$, hence $q$ divides $j$. Reflection oddness excludes a zero-frequency term. Some choice of radius and axial coordinate gives a nonzero trigonometric polynomial because $P\neq0$. It has a nonzero frequency with $q\leq |j|\leq m$, as required.

# proposition thm:visible-crossing-angle

## statement

Fix the prescribed $k>0,d\in S^2$ and the coefficient-one incident plane wave. Suppose two arbitrary admissible obstacles $D_1,D_2$ have equal full complex far fields. Let $E$ be the unbounded component of $G_{D_1}\cap G_{D_2}$.

At every transverse point
\[
p\in\partial D_1\cap\partial D_2\cap\partial E,
\]
the acute dihedral angle $\alpha(p)$ between the two tangent planes satisfies
$\alpha(p)/\pi\in\mathbb Q$. Its reduced denominator is no greater than the vanishing order of either physical field at that point, and hence no greater than
$\min(M_{D_1},M_{D_2})$ for finite integers depending on the two obstacles.

The angle is constant on any connected subset of these visible transverse intersection points. This assertion neither restricts the original class to transverse intersections nor asserts that such an intersection must exist.

## proof

Fix such a point $p$. Smooth defining functions $h_1,h_2$ can be chosen positive on the respective local exteriors. Transversality says their gradients at $p$ are linearly independent. Append one smooth coordinate along the intersection curve; the inverse function theorem gives a local coordinate box in which the common exterior is exactly the connected wedge $h_1>0,h_2>0$. Because $p\in\partial E$, this wedge meets $E$ after the box is shrunk. Being connected and contained in $G_{D_1}\cap G_{D_2}$, the whole local wedge lies in $E$.

The common-field lemma shows $U_{D_1}=U_{D_2}$ in this wedge. Approaching its face $h_2=0,h_1>0$ and using the zero boundary trace of $U_{D_2}$ proves that $U_{D_1}$ vanishes on the adjacent half-patch of $\partial D_2$ lying inside $G_{D_1}$. It also vanishes on its own full boundary patch $\partial D_1$.

Let $m$ be the finite boundary order of $U_{D_1}$ at $p$. Taylor expansion from the exterior gives
\[
U_{D_1}(p+x)=P_m(x)+o(|x|^m),
\]
where $P_m\neq0$ is homogeneous of degree $m$. The Helmholtz equation, differentiated up to the boundary from its valid side, implies $\Delta P_m=0$: the degree-$m-2$ term of $\Delta U+k^2U$ is $\Delta P_m$, and all lower jets of $U$ vanish. For $m=1$ harmonicity is automatic.

Curves in the zero patch of $\partial D_1$ show that $P_m$ vanishes on its tangent plane. Curves in the zero half-patch of $\partial D_2$ show vanishing on an open half of its tangent plane. The restriction of a polynomial to a plane vanishing on a nonempty planar open set is zero on the whole plane. Thus the two-harmonic-planes lemma applies and proves that $\alpha(p)/\pi$ is rational, with denominator at most $m$.

The argument with $D_1,D_2$ interchanged gives the bound by the second field's order. The preceding finite-order lemma supplies the finite uniform integers $M_{D_j}$.

Finally $\alpha(p)$ is a continuous function of the two smooth tangent planes on the transverse set. The continuous image of a connected set in $\mathbb R$ is an interval. An interval contained in $\pi\mathbb Q$ has only one point. Hence the angle is constant on any connected subset as stated.

# lemma lem:tangent_ball_zero_graph

## statement

Let $q$ be a point of a smooth graph $t=f(y)$ in three-dimensional Euclidean coordinates, $y\in\mathbb R^2$. Let $u$ be a complex Helmholtz solution on its upper side, smooth up to the graph and zero on it. Assume that $u$ has finite vanishing order at $q$. There cannot exist a second smooth graph $t=g(y)$ with the following properties: the two graphs are tangent at $q$; a planar open ball $B$ has the projection $q'$ on its boundary; and throughout $B$ one has $g>f$ and $u(y,g(y))=0$. Only a neighborhood of $q'$ in the ball and graphs is required.

## proof

Translate and rotate Euclidean coordinates so $q=0$, the common tangent plane is $t=0$, and $f(0)=g(0)=0$, $df(0)=dg(0)=0$. The graph property is preserved near the point; the open set of directions entering a tangent planar ball is preserved under this smooth change of projected coordinates. Equivalently one may use that open set of inward tangent directions in the following argument, rather than the shape of the transformed ball.

Flatten the first graph by $t=f(y)+s$ and put $v(y,s)=u(y,f(y)+s)$, $s\ge0$. Since $v(y,0)=0$, one-sided differentiation gives
\[
v(y,s)=s\,a(y,s),\qquad a(y,s)=\int_0^1\partial_s v(y,\tau s)\,d\tau.
\]
The function $a$ is smooth on the closed upper side. Let $m$ be the finite order of $u$ at zero, and $P_m$ its first nonzero homogeneous Taylor term. The original Helmholtz equation makes $P_m$ harmonic. The flattening map has identity linear part, so it preserves this first homogeneous term. Thus $a$ has leading homogeneous Taylor term $Q_{m-1}$ with
\[
P_m(y,s)=s Q_{m-1}(y,s).
\]
Write $h=g-f$, so $h(0)=dh(0)=0$. In the part of the tangent ball under consideration, $h>0$ and the second zero trace gives $a(y,h(y))=0$.

There is a nonempty open half-plane of vectors $b\in\mathbb R^2$ such that $y=\tau b$ lies in that tangent ball for every sufficiently small $\tau>0$. Along these directions $h(\tau b)=O(\tau^2)$. Taylor expansion therefore gives
\[
0=a(\tau b,h(\tau b))=\tau^{m-1}Q_{m-1}(b,0)+o(\tau^{m-1}).
\]
The polynomial $Q_{m-1}(y,0)$ vanishes on a planar open set, hence is identically zero. Thus $P_m$ is divisible by $s^2$.

A harmonic polynomial divisible by $s^2$ is zero: writing it as $\sum_{j\ge0}s^jP_j(y)$ gives $P_0=P_1=0$ and $(j+2)(j+1)P_{j+2}=-\Delta_yP_j$, which makes every coefficient zero. This contradicts the definition of $P_m$. The proof used no solution on the lower side of the first graph.

# lemma lem:visible_tangency_is_coincidence

## statement

Under the physical equal-data hypotheses above, suppose
\[
p\in\partial D_1\cap\partial D_2\cap\partial E
\]
and the two tangent planes at $p$ coincide. Then their exterior unit normals agree at $p$, and on a neighborhood of $p$ both obstacles have the same boundary and occupy the same side. Every point of that common local boundary belongs to $\partial E$.

## proof

Let $M=\max\{2,M_{D_1},M_{D_2}\}$. A visible transverse intersection has angle at least $\pi/M$ by the preceding proved angle proposition. Choose a small cylindrical graph box about $p$ in which the boundaries are graphs $t=f_1(y),t=f_2(y)$ over a disk, strictly between its top and bottom, and in which the acute angle between their tangent planes at every common point is less than $\pi/M$. This is possible by their smoothness and tangency at $p$. Consequently every visible intersection in this box is tangent.

First suppose their exterior normals have the same orientation. By a rigid coordinate choice both local exteriors are the upper sides $t>f_j(y)$. Their common exterior in the box is $t>\max(f_1,f_2)$, and is connected: every point can move vertically to a common horizontal level above both graphs and then move horizontally. Since $p\in\partial E$, this connected open set lies in $E$. In particular all common graph points in this box are visible.

Suppose that $f_2-f_1$ has a positive value arbitrarily near the projection of $p$, which we take to be zero. Choose such a point $y_0$ sufficiently close to zero, and let $r_0$ be its distance to the closed zero set of $f_2-f_1$ in a slightly smaller closed projection disk containing both zero and $y_0$. This distance is positive and at most $|y_0|$. The ball $B(y_0,r_0)$ and a nearest zero $q'$ lie strictly inside the graph box if $y_0$ is sufficiently close to zero. The height difference is positive throughout that ball, since it is continuous, nonzero there, and positive at its center. The common point above $q'$ is visible and therefore tangent by the angle choice.

Over the ball, the second graph lies in $G_1$ and is approached from $E$. Thus $U_1$ vanishes there by equality with $U_2$ on $E$. It also vanishes on its own first graph, and has finite boundary order at the tangent point. Lemma lem:tangent_ball_zero_graph gives a contradiction. If there are instead negative values arbitrarily close to zero, interchange the obstacles. Hence the two graphs agree on a neighborhood of zero. The obstacles then occupy the same side, and the connected common exterior just described makes their whole local boundary visible.

Now suppose their exterior normals have opposite orientations. Write the local exteriors as $t>f_1(y)$ and $t<f_2(y)$. Their common exterior is the gap
\[
f_1(y)<t<f_2(y).
\]
Let $O_E$ be the set of projections $y$ for which this nonempty vertical interval lies in $E$. It is enough for one point of the interval to belong to $E$, since the whole interval is connected. Local connected gap boxes show that $O_E$ is open. They also show that an interior boundary point of $O_E$ in the projection disk must satisfy $f_1=f_2$: a positive gap near a limit point of $O_E$ would be connected to $E$ in a small box and hence belong to $O_E$, while a negative gap cannot be approached by positive gaps. Such a zero-gap boundary point is visible, by taking midpoints of intervals with projections in $O_E$ tending to it.

The projection zero of $p$ is not in $O_E$, but is in its closure because $p\in\partial E$. Choose $y_0\in O_E$ sufficiently close to zero. Its distance to the closed complement of $O_E$ gives a tangent planar ball contained in $O_E$ and a contact point $q'$ strictly inside the graph box. At the point above $q'$, both surfaces are visible and therefore tangent. Over the ball, equality in the gap makes $U_1$ zero on the second graph, and the second graph lies above the first. The tangent-ball lemma is again a contradiction. Thus opposite exterior orientations are impossible, completing the proof.

# lemma lem:shared_component_continuation

## statement

If a connected boundary component $S$ of $D_1$ contains a visible tangent contact with $\partial D_2$, then $S$ is an entire connected boundary component of $D_2$, all its points are visible, and the exterior normals of the two obstacles agree on $S$.

## proof

Inside $S$ let $A$ be the points which are visible and at which the two boundaries and obstacle sides coincide locally. The preceding lemma makes $A$ nonempty and relatively open. If $p_n\in A$ tends to $p\in S$, compactness and closedness of $\partial D_2$ give $p\in\partial D_2$. Closedness of $\partial E$ gives visibility at $p$. Continuity of the normals and their equality at $p_n$ gives equality at $p$. Thus the preceding lemma applies again and puts $p$ in $A$. The set $A$ is also relatively closed, so connectedness makes $A=S$.

The compact connected surface $S$ is now a relatively open and closed subset of the connected component of $\partial D_2$ containing it. It equals that whole component. The remaining assertions hold by construction of $A$.

# proposition thm:finite_visible_contact_structure

## statement

Fix exactly the prescribed $k>0,d\in S^2$ and coefficient-one incident plane wave. Let $D_1,D_2$ be arbitrary bounded open smooth sound-soft obstacles with connected exteriors, without requiring their bodies or boundaries to be connected. Suppose their outgoing physical solutions have equal full complex far fields. Let $E$ be the unbounded component of their common exterior and set
\[
K=\partial D_1\cap\partial D_2\cap\partial E.
\]
Then $K$ is the disjoint union of finitely many shared whole connected boundary components, on which the obstacle sides agree, and finitely many smooth embedded closed curves of transverse intersection. Along each of these curves the acute dihedral angle is constant, a rational multiple of $\pi$, and its reduced denominator is at most $\min(M_{D_1},M_{D_2})$ for finite boundary-order bounds as proved above. There are no other visible tangent contacts.

In particular, two nested equal-data obstacles can meet only along shared whole boundary components. If their boundaries are both connected, then a distinct nested pair has disjoint boundaries at positive distance. This is a necessary structure theorem; it does not exclude such a strictly separated pair or transverse intersection curves, and does not resolve terminal A or B.

## proof

The set $K$ is compact. Let $T\subset K$ consist of its tangent contacts. The tangency and shared-component lemmas show that $T$ is a union of shared whole connected boundary components with matching obstacle sides, all visible. A compact smooth manifold has only finitely many connected components: cover it by finitely many connected coordinate neighborhoods. Thus $T$ is such a finite union and is compact. The local coincidence assertion also makes $T$ relatively open in $K$. Therefore $K\setminus T$ is compact.

At every point of $K\setminus T$, the intersection of the two smooth boundaries is a smooth curve by the implicit function theorem. Moreover the local common exterior is a connected wedge in coordinates made from two independent boundary defining functions and an intersection coordinate. Because the point is visible, the whole sufficiently small common wedge belongs to $E$. Thus all nearby points of the intersection curve are visible. This proves that $K\setminus T$ is an embedded smooth one-dimensional manifold without boundary. Its compactness makes it a finite disjoint union of circles (each is a smooth closed embedded curve). The angle statements follow from the fully proved angle proposition. This proves the asserted disjoint decomposition and excludes all remaining visible tangencies.

For $D_1\subset D_2$, the common exterior is the connected set $G_2$, so every common boundary point is visible. Inclusion of two smooth one-sided domains forces their boundaries to be tangent at a contact point, with matching exterior normals: different tangent planes or opposite sides would put interior points of $D_1$ outside $D_2$ arbitrarily close to that point. Hence the preceding shared-component conclusion applies to every contact. If both boundaries are connected and a contact exists, they coincide entirely. Their connected exteriors are the unbounded component of the complement of this same boundary, so the exteriors agree, and regular openness makes the obstacles agree. Thus a distinct nested pair with connected boundaries has disjoint compact boundaries, whose mutual distance is positive. No global uniqueness conclusion is drawn from these necessary conditions.


# Definition and dependency boundary for the fiber extension

Fix the originally prescribed $k>0,d\in S^2$ and coefficient-one plane wave. A fiber $\mathcal F$ is the collection of all admissible smooth obstacles producing one specified full complex far-field function. All exteriors are connected; boundary and body components need not be connected. The complete visible-contact proof, including its analytic and physical dependencies, precedes this extension in the combined candidate. In particular, a shared visible boundary patch extends to a shared whole connected boundary component. No result about the annular plane forcing is used.

# lemma lem:cutoff_and_ball_spectrum

## statement

If a bounded open set $W$ has a function $v$ Lipschitz on a neighborhood of $\overline W$ and zero on $\partial W$, then $v|_W\in H^1_0(W)$. If it also solves $(\Delta+k^2)v=0$ in $W$, its restriction satisfies the variational equation and has Rayleigh quotient $k^2$ when nonzero.

For a ball $B_R$, the Dirichlet form on $H^1_0(B_R)$ has a finite counting function
\[
N_R(k^2)=\#\{j:\lambda_j(B_R)\le k^2\}.
\]
Thus a subspace of $H^1_0(B_R)$ on which every nonzero vector has Rayleigh quotient $k^2$ has dimension at most $N_R(k^2)$.

## proof

Near $\partial W$, $|v(x)|\le L\operatorname{dist}(x,\partial W)$ and $|\nabla v|\le L$ for a uniform local Lipschitz constant. Multiply by a cutoff which vanishes within distance $\varepsilon$ of $W^c$, is one beyond distance $2\varepsilon$, and has gradient at most $2/\varepsilon$. The product is compactly supported in $W$ and can be mollified there. The cutoff error tends to zero in $H^1$: its gradient is bounded on a layer whose volume tends to zero. This proves membership in $H^1_0(W)$ without boundary regularity. The differential equation first holds against compactly supported smooth tests; density gives the variational equation and testing with $v$ gives the energy identity. Real and imaginary parts can be treated separately.

For completeness, the Poincare inequality makes the Dirichlet form coercive, and compactness of the embedding $H^1_0(B_R)\hookrightarrow L^2(B_R)$ gives a compact self-adjoint inverse. The spectral theorem yields positive eigenvalues tending to infinity and the minmax characterization. That characterization proves the last assertion. These are the standard Dirichlet-form spectrum on a ball, with multiplicities included; no boundary spectrum of an irregular set is being assumed.

# lemma lem:uniform_fiber_enclosure_and_chains

## statement

For every nonempty fiber $\mathcal F$ there is $R_0<\infty$ such that $\overline D\subset B_{R_0}$ for every $D\in\mathcal F$. For any larger fixed $R$, an inclusion chain of distinct members of $\mathcal F$ has at most $N_R(k^2)+1$ members. Every nonempty subcollection of $\mathcal F$ consequently has an inclusion-minimal member.

## proof

Choose $D_0\in\mathcal F$ and its field $U_0=p_d+w_0$. Choose $R_0$ so $\overline{D_0}\subset B_{R_0}$ and $|w_0(x)|<1$ for $|x|\ge R_0$. The outgoing decay makes this possible. If another nonempty $D\in\mathcal F$ has maximal radius $r_*\ge R_0$, choose a boundary point $x_*$ of that radius. The outward radial ray from $x_*$ lies outside both closed obstacles and belongs to their unbounded common exterior. Equality of the total fields on that exterior, followed by the zero boundary trace for $D$, makes $U_0(x_*)=0$. But $|U_0(x_*)|\ge1-|w_0(x_*)|>0$, a contradiction. This gives the enclosure; the empty obstacle is already enclosed.

Consider a chain $D_1\subsetneq\cdots\subsetneq D_n$. For each consecutive pair set $W_j=D_{j+1}\setminus\overline{D_j}$. Smooth regular openness makes $W_j$ nonempty. Their common exterior is the connected set $G_{D_{j+1}}$. Equality there and the two zero traces show that $U_{D_j}$ vanishes on $\partial W_j$. Its smooth exterior boundary regularity gives the Lipschitz zero extension across $\partial D_j$ used in the preceding physical proofs. The real part $v_j$ is not identically zero on $W_j$, by unique continuation and its plane-wave values at infinity. The cutoff lemma gives a nonzero real $H^1_0(W_j)$ function with Rayleigh quotient $k^2$.

Extend each $v_j$ by zero into $B_R$. The sets $W_j$ are disjoint. Weak gradients of their zero extensions also vanish almost everywhere outside the corresponding sets, so these functions are orthogonal for both the $L^2$ product and the Dirichlet form. Their $(n-1)$-dimensional span has quotient $k^2$. The spectral bound gives $n-1\le N_R(k^2)$. This also bounds an arbitrary, possibly infinite, chain, since any finite subset can be ordered. Starting with a member of a nonempty subcollection and taking a strict subset whenever it is not minimal must terminate within this finite bound. A minimal member exists.

# lemma lem:finite_real_nodal_chambers

## statement

For a physical total field $U_0=p_d+w_0$ of a fixed admissible obstacle $D_0$, there are arbitrarily large radii $R$ for which the open set
\[
\{x\in G_{D_0}\cap B_R:\Re U_0(x)\ne0\}
\]
has only finitely many connected components.

## proof

Outside a ball containing $D_0$, outgoing Green representation and its first spatial derivatives give
\[
|w_0(x)|+|\nabla w_0(x)|\le C/|x|
\]
with a fixed constant $C$. The derivative bound follows either by differentiating that representation on a fixed enclosing sphere or by its uniform far-field expansion; each derivative of $e^{ik|x-y|}/|x-y|$ is $O(1/|x|)$ for $y$ on that sphere.

Choose $R=2\pi n/k$ large and set $u=\Re U_0$, $z=x\cdot d$. At a zero of $u$ on $S_R$ we have $|\cos(kz)|\le C/R<1/4$. Since $kR=2\pi n$, this implies $R-|z|\ge\pi/(3k)$: otherwise $\cos(kz)=\cos(k(R-|z|))>1/2$. Also $|\sin(kz)|>1/2$. Therefore, with $\omega=x/R$,
\[
|\nabla_{S_R}\cos(kz)|
=k|\sin(kz)|\sqrt{1-(z/R)^2}
\ge\sqrt{\frac{k\pi}{12R}}.
\]
For sufficiently large $R$ this exceeds $C/R\ge|\nabla_{S_R}\Re w_0|$. Thus $u|_{S_R}$ has no critical zero.

At a sphere point where $u\ne0$, a small neighborhood has fixed sign and its intersection with $B_R$ is connected. At a point where $u=0$, the gradients of $u$ and $|x|-R$ are independent by the preceding tangential bound. Complete them with a third smooth coordinate and use the inverse function theorem. In a coordinate box the two sets $u>0,|x|<R$ and $u<0,|x|<R$ are connected. Take smaller boxes whose closures lie in such boxes. Compactness of $S_R$ gives a finite covering by these smaller neighborhoods. Every nodal chamber whose closure meets $S_R$ contains one of the corresponding finitely many connected inner sign pieces of a larger box: a sequence in the chamber approaching a covered sphere point eventually enters that box, and the local sign piece is connected. Consequently only finitely many chambers can have closures meeting $S_R$.

Every remaining chamber $Q$ has compact closure in $B_R$. On its boundary, $u$ is zero: interior boundary points are nodal points, and any boundary point on $\partial D_0$ has the physical zero trace. The Lipschitz zero extension of $u$ across $\partial D_0$ is defined on a neighborhood of $\overline Q$. By the cutoff lemma, $u|_Q\in H^1_0(Q)$ and has quotient $k^2$. Zero extensions of restrictions to distinct such chambers have disjoint supports in $B_R$. Any finite collection therefore spans a space of quotient $k^2$ and has cardinality at most $N_R(k^2)$. There can be no larger, including infinite, collection. Combining both types of chambers proves the lemma.

# lemma lem:regular_open_components

## statement

An open set is called regular open if it equals the interior of its closure. The exteriors of smooth obstacles, their finite intersections, and the connected components of those intersections are regular open. Two such components with the same closure are equal.

## proof

For a smooth one-sided obstacle $D$, $D=\operatorname{int}\overline D$. Consequently, for $G=\mathbb R^3\setminus\overline D$,
\[
\operatorname{int}\overline G
=\mathbb R^3\setminus\overline{\operatorname{int}\overline D}=G.
\]
For two regular-open sets $A,B$,
\[
\operatorname{int}\overline{A\cap B}
\subset\operatorname{int}(\overline A\cap\overline B)
=A\cap B;
\]
the reverse inclusion always holds for an open set. Finally, let $E$ be a component of a regular-open set $A$. Then $\operatorname{int}\overline E\subset A$. Any point of the former has a connected ball in $A$ which meets $E$, since $E$ is dense in its closure. That ball belongs to $E$. Hence $\operatorname{int}\overline E=E$. The last assertion follows immediately.

# lemma lem:finite_filled_unions

## statement

Fix a nonempty fiber $\mathcal F$ and $D_0\in\mathcal F$. As $D$ varies in $\mathcal F$, only finitely many different sets
\[
E(D_0,D)=\text{the unbounded component of }G_{D_0}\cap G_D
\]
occur. In particular, only finitely many members of $\mathcal F$ contain $D_0$.

## proof

Choose a radius $R$ which encloses the entire fiber as above and also satisfies the finite-nodal-chamber lemma for $u=\Re U_0$. Write its finitely many real nodal chambers in $G_{D_0}\cap B_R$ as $Q_1,\ldots,Q_N$. Let $E=E(D_0,D)$. If a point of $\partial E$ lies in $G_{D_0}$, it lies on $\partial D$: otherwise a small common-exterior ball meeting $E$ would be in its same component. Approaching it from $E$ gives $U_0=0$ there. Thus $\partial E\cap G_{D_0}\subset\{u=0\}$.

It follows that each connected $Q_i$ either lies in $E$ or is disjoint from $\overline E$. Indeed $Q_i\cap E$ is relatively open, and the absence of boundary points of $E$ in $Q_i$ makes it also relatively closed. The real analytic function $u$ is not identically zero on any exterior open set; hence its nonzero set is dense in every exterior open set. Since $E$ contains $\mathbb R^3\setminus\overline{B_R}$, we obtain
\[
\overline E=
\overline{\left(\mathbb R^3\setminus\overline{B_R}\right)
\cup\bigcup_{\{i:Q_i\subset E\}}Q_i}.
\]
There are at most $2^N$ choices for this closure. The regular-open lemma says the closure uniquely determines $E$, proving finiteness. If $D_0\subset D$, the common exterior is exactly $G_D$, and it determines $D=\operatorname{int}(\mathbb R^3\setminus G_D)$. The final assertion follows.

# lemma lem:one_new_shared_component

## statement

Let $\mathcal C\subset\mathcal F$ be a nonempty subcollection and $D_*\in\mathcal C$ an inclusion-minimal member. Partition $\mathcal C\setminus\{D_*\}$ by the finitely many values of $E(D_*,D)$. Each nonempty class has a connected boundary component $S$ common to every member of that class and containing a point outside $\overline{D_*}$. In particular, $S$ is distinct from every boundary component prescribed as common to all of $\mathcal C$.

## proof

For a member $D\ne D_*$ of $\mathcal C$, $E(D_*,D)$ is not $G_{D_*}$. Otherwise $G_{D_*}\subset G_D$, so $\overline D\subset\overline{D_*}$ and regular openness would give $D\subset D_*$, contradicting minimality. Fix a nonempty class with common value $E\ne G_{D_*}$. The set $E$ is a nonempty proper open subset of connected $G_{D_*}$, so there is a point $p\in\partial E\cap G_{D_*}$.

For every $D$ in the class, this point is on $\partial D$. In a small ball avoiding $\overline{D_*}$ and giving a smooth boundary chart for that $D$, the local exterior of $D$ is connected and meets $E$, so belongs to $E$. Therefore $\partial D$ and $\partial E$ agree locally at $p$. Any two members of the class consequently share a boundary patch at $p$. They also have the same far field, and their own unbounded common exterior contains $E$. Thus $p$ is visible for that pair. The proved shared-component continuation lemma makes their entire connected boundary components through $p$ identical. Choose one member to define this common component $S$. It contains $p\in G_{D_*}$. A boundary component common to all of $\mathcal C$ would be contained in $\partial D_*$ and could not contain $p$. This proves the last assertion.

# theorem thm:finite_fiber_with_component_bound

## statement

Fix exactly the originally prescribed $k>0,d\in S^2$ and the coefficient-one incident plane wave. For any specified full complex far-field function $F$, consider all bounded open $C^\infty$ sound-soft obstacles with connected exterior which produce $F$ in one common normalization. No geometric, spectral, diameter, symmetry, nesting, or parametrization condition is imposed.

For every integer $m\ge0$, only finitely many obstacles in this fiber have at most $m$ connected boundary components. In addition, the whole fiber is contained in one ball; its inclusion chains have a uniform finite length bound; and, relative to any fixed member $D_0$, there are only finitely many possible unbounded common exteriors $E(D_0,D)$ and finitely many same-data supersets of $D_0$.

These are finiteness assertions. They do not assert that any nonempty fiber is a singleton, do not provide distinct equal-data obstacles, and do not resolve either original terminal alternative.

## proof

An empty fiber is immediate, so suppose it is nonempty. The enclosure, chain, filled-union, and superset conclusions have already been proved. Fix $m$. We prove a slightly stronger induction statement: for any prescribed collection of $r$ distinct connected compact smooth surfaces $S_1,\ldots,S_r$, where $0\le r\le m$, the subcollection
\[
\mathcal F(S_1,\ldots,S_r;m)
\]
of the fiber consisting of obstacles with at most $m$ connected boundary components and having each $S_i$ as an entire connected boundary component is finite. No existence or realizability of the prescribed collection is assumed; it may define an empty subcollection.

For $r=m$, every member has boundary exactly $S_1\cup\cdots\cup S_m$. A bounded smooth obstacle with connected exterior is determined by its boundary: its exterior is the unbounded component of the complement of that boundary, and the obstacle is the interior of the complement of that exterior. Thus the subcollection has at most one member. This also covers $m=r=0$, when a bounded open set with empty boundary is empty.

Suppose the assertion holds for all prescribed collections of $r+1$ surfaces, and consider a nonempty collection with $r$ prescribed surfaces. Choose an inclusion-minimal member $D_*$, whose existence follows from the uniform chain bound. The other members split into finitely many classes according to $E(D_*,D)$. For each nonempty class the preceding lemma supplies a new entire boundary component $S$ shared by that class and distinct from the $r$ prescribed ones. The class is contained in $\mathcal F(S_1,\ldots,S_r,S;m)$, which is finite by the induction hypothesis. There are only finitely many classes, and adding the single reference $D_*$ preserves finiteness. This proves the induction from $r=m$ down to $r=0$ and gives the theorem for the whole fiber with the stated component bound.

All physical steps used the original fixed illumination and outgoing solutions. The remaining possibility of two or more isolated members, even with one boundary component each, is not removed by this proof.


---

COMPLETE DIRECT PROOFS: no separate service check

# Scope: two exact obstructions to proposed transplantation shortcuts

These results concern the discrete-transplantation mechanism for the unchanged fixed-incidence problem. They do not realize an obstacle pair, and they do not exclude all possible transplantation constructions. The original prescribed $k,d$ and coefficient-one illumination remain the target.

# lemma lem:input_fixing_conjugacy_does_not_fix_output

## statement

There are analytic, reciprocal, unitary operators $S_1,S_2$ on $L^2(S^2)$, each differing from the identity by a finite-rank analytic smoothing operator, and a real unitary involution $T$ with the same smoothing property, such that
\[
S_2=T S_1T^{-1},\qquad T\delta_d=\delta_d,
\qquad S_2\delta_d\ne S_1\delta_d.
\]
Their Fredholm determinants are equal. Thus conjugacy of scattering operators, even by an operator fixing the prescribed incoming Dirac distribution, does not imply equality of the entire outgoing angular field for that input. No physical obstacle realization of these operators is asserted.

## proof

Choose a unit vector $e\perp d$, and use surface area measure on $S^2$. The functions
\[
f(\omega)=(4\pi)^{-1/2},\qquad
g(\omega)=\sqrt{15/(4\pi)}(\omega\cdot e)(\omega\cdot d)
\]
are real analytic, even under the antipodal map, and orthonormal. The normalization follows from
$\int_{S^2}\omega_1^2\omega_3^2\,dS=4\pi/15$ after an orthogonal change of coordinates; symmetry gives orthogonality. Also $g(d)=0$ and $f(d)\ne0$.

Let $P_g h=g\langle h,g\rangle$, let $T=I-2P_g$, and put
\[
Kh=f\langle h,g\rangle+g\langle h,f\rangle.
\]
Take a real $\alpha$ with $\sin\alpha\ne0$, and set $S_1=\exp(i\alpha K)$ and $S_2=T S_1T$. On the ordered basis $(f,g)$ of their only nontrivial block,
\[
T=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
S_1=\begin{pmatrix}\cos\alpha&i\sin\alpha\\i\sin\alpha&\cos\alpha\end{pmatrix},\quad
S_2=\begin{pmatrix}\cos\alpha&-i\sin\alpha\\-i\sin\alpha&\cos\alpha\end{pmatrix}.
\]
On the orthogonal complement all three operators are the identity. These formulas prove unitarity and the claimed finite-rank analytic kernels. The kernels of $S_j-I$ are symmetric in their two arguments and even in each argument. In particular they satisfy the reciprocal convention
$A(\omega,\theta)=A(-\theta,-\omega)$. This also expresses reciprocity as $S_j=R S_j^{\mathsf t}R$, with $Rh(\omega)=h(-\omega)$ and transpose taken without conjugation.

Finite-rank analytic kernels act on distributions by the same formulas. Since $g(d)=0$, $T\delta_d=\delta_d$. But
\[
(S_2-S_1)\delta_d=-2i\sin\alpha\,f(d)g\ne0.
\]
Both nontrivial two-dimensional blocks have determinant one, so their Fredholm determinants agree. All calculations are exact.

The missing condition in the proposed inference is explicit: from $S_2=T S_1T^{-1}$ and $T\delta_d=\delta_d$, equality of the two measured columns is equivalent to
\[
T(S_1\delta_d)=S_1\delta_d.
\]
That is an independent restriction on the output.

# lemma lem:almost_conjugacy_in_finite_planar_groups

## statement

Let $G$ be a finite subgroup of $O(2)$. If subgroups $H_1,H_2$ meet every conjugacy class of $G$ in the same number of elements, then $H_1,H_2$ are conjugate in $G$.

## proof

The orientation-preserving subgroup is cyclic: among the finitely many positive rotation angles choose the least; division with remainder shows that every rotation angle is an integer multiple of it. If there is no orientation-reversing element, $G$ is cyclic and its conjugacy classes are singletons, so $H_1=H_2$.

Otherwise choose a reflection $s$ and a generator $r$ for the rotations, of order $n$. Every other orientation-reversing element differs from $s$ by a rotation. Thus
\[
G=\langle r,s:r^n=s^2=1,\ srs=r^{-1}\rangle.
\]
Every subgroup contained in $\langle r\rangle$ is uniquely determined by its order. Every subgroup not contained in the rotations has the form
\[
H(q,a)=\langle r^q,r^a s\rangle,
\qquad q\mid n,\quad a\in\mathbb Z/q\mathbb Z.
\]
Indeed its rotational intersection is $\langle r^q\rangle$, and its other elements are the corresponding coset of any one of its reflections. Almost conjugacy preserves the number of rotational and reflection elements, because these two sets are unions of conjugacy classes. Hence either both subgroups are the same rotational subgroup, or both have the above form with the same $q$.

Conjugation by $r^j$ changes $a$ to $a+2j$ modulo $q$. If $q$ is odd, this acts transitively on the possibilities. If $q$ is even, then $n$ is even. The reflections of $G$ have exactly two conjugacy classes, those with even and odd exponents in $r^a s$: conjugation changes the exponent by an even number, and all such changes occur. Every reflection in $H(q,a)$ has parity $a$. Almost conjugacy therefore forces the two parameters to have the same parity. The congruence $2j=a_2-a_1\pmod q$ is then solvable, proving conjugacy. This covers all cases, including the small cyclic or dihedral groups.

# proposition prop:plane_preserving_finite_sunada_obstruction

## statement

Let a finite group $G$ act faithfully by Euclidean isometries of $\mathbb R^3$, and suppose every element preserves the prescribed coefficient-one plane wave pointwise. Then $G$ is conjugate by a Euclidean translation to a finite subgroup of $O(2)$ fixing the $d$ axis pointwise. In particular, an almost-conjugate subgroup pair in this group is conjugate. Such an action supplies no nonconjugate almost-conjugate pair for a Sunada construction.

The hypothesis that every group element preserves the plane wave is part of this scoped proposition. It is not inferred from an intertwiner merely fixing one incoming distribution.

## proof

Write an element as $x\mapsto A x+b$, with $A$ orthogonal. Pointwise equality of the plane waves gives
\[
e^{ik[x\cdot(A^{\mathsf t}d-d)+b\cdot d]}=1
\quad\hbox{for every }x.
\]
Differentiation in $x$ gives $A^{\mathsf t}d=d$, equivalently $Ad=d$. A finite group of affine isometries has a common fixed point: average the orbit of any point. Let this average be $c$. Translation by $c$ conjugates every group element to its orthogonal part $A$, since $Ac+b=c$. Every such part fixes $d$, and its faithful action on $d^\perp$ embeds the group in $O(2)$. In fact $b\cdot d=0$ follows from the fixed-point identity; no nonzero longitudinal translation survives in a finite group. The preceding lemma proves the last assertion.

# Primary-source diagnostic and failed transfer

The downloaded Gordon--Perry--Schueth paper, *Isospectral and isoscattering manifolds: a survey of techniques and examples*, was read at Sections 2.3, 3 and 5.3. Source: https://www.math.hu-berlin.de/~schueth/gps.pdf; `paper_id=GordonPerrySchueth_IsoscatteringSurvey`; `arXiv id`: not identified; `theorem_id=Definition 3.1, Theorem 3.3, equation (3.1)`.

Its Theorem 3.3 states: almost-conjugate subgroups $H_1,H_2$ of a finite isometry group of a compact Riemannian manifold give isospectral quotient manifolds if both subgroup actions are free. Almost conjugacy means equal intersection counts with every group conjugacy class. The displayed transplantation sums pullbacks by group isometries. Its scattering adaptation concerns hyperbolic surfaces with cusps or funnels and intertwines incoming-to-outgoing operators on their ends. Scattering phase is defined through the determinant of a scattering matrix.

These geometric quotients and end data are not the prescribed Euclidean Dirichlet obstacle exterior. Moreover, even operator conjugacy would leave the separate output-fixing condition above. The source supplies background terminology and a proof pattern only; none of its research theorems is a black-box dependency of the three elementary proofs here. Its historical open-problem discussion is not used to infer a current nonexistence theorem.

# First remaining implication for this mechanism

Construct an intertwining operation on genuine bounded smooth Euclidean obstacle exteriors which preserves the exact plane-wave input, fixes the complete outgoing field for that input, and yields distinct admissible obstacles. The two lemmas refute convenient stronger shortcuts; they do not refute that remaining construction problem. Piecewise transplantation, nontrivial cancellation among an orbit of incident directions, and constructions outside a globally plane-preserving finite group remain unconstructed here.


---

# Hostile findings and their exact dependency boundaries

The original terminal problem remains unresolved. Every example below tests a stated intermediate implication; none is substituted for alternative B. Earlier full hostile calculations remain in research_core.md and the unchanged checkpoint_v1.

# example ex:toroidal_phase_circulation

## statement

A bounded smooth Dirichlet Helmholtz chamber can have a complex eigenfunction with independent real and imaginary parts, no interior complex zeros, and nonzero phase winding.

## proof

In cylindrical coordinates $(\rho,\phi,z)$ choose a disk $B$ of radius $b$ centered at $(R,0)$ in the $(\rho,z)$ half-plane, with $R>b>0$. Fix an integer $m\ne0$. On $L^2(B,\rho\,d\rho\,dz)$ consider the Dirichlet quadratic form
\[
\int_B\left(|\partial_\rho f|^2+|\partial_z f|^2+\frac{m^2}{\rho^2}|f|^2\right)\rho\,d\rho\,dz.
\]
Because $\rho$ stays bounded above and away from zero, this is a uniformly elliptic Dirichlet problem on a smooth connected disk with positive potential. The variational first eigenfunction can be taken nonnegative by replacing it with its absolute value; the strong maximum principle makes it strictly positive in $B$. Smooth boundary regularity gives a smooth eigenfunction $f$ up to the boundary and a positive eigenvalue $\lambda$.

Revolve $B$ around the $z$ axis to obtain a solid torus $V$. Then
\[
U(\rho,\phi,z)=f(\rho,z)e^{im\phi}
\]
satisfies $(\Delta+\lambda)U=0$ in $V$ and $U=0$ on its smooth boundary. It never vanishes inside $V$. Its real and imaginary parts are independent, and a longitudinal circle has winding $m$. Its current is
\[
\operatorname{Im}(\overline U\nabla U)=\frac{m f^2}{\rho}e_\phi.
\]
Dilation by $\sqrt\lambda/k$ gives the originally prescribed wavenumber. This is an interior auxiliary eigenfunction, with no required plane-wave exterior attached. It refutes any assertion that Dirichlet walls alone prohibit circulating current, or that phase independence always forces an interior complex zero without a topology condition.

# example ex:target_plane_wave_with_vortex_ring

## statement

The exact coefficient-one incident plane wave plus an outgoing monopole can have a transverse complex vortex ring. Thus the incident and radiation conditions alone do not preclude winding.

## proof

Fix $R>0$, write $r=|x|$ and $z=x\cdot d$, and let
\[
U(x)=e^{ikz}-R e^{-ikR}\frac{e^{ikr}}r.
\]
It solves Helmholtz outside the origin and has precisely the required incident wave plus an outgoing correction. On the equatorial circle $r=R,z=0$ it vanishes. In the two transverse coordinates $(r,z)$,
\[
U_r=R^{-1}-ik,\qquad U_z=ik.
\]
The real Jacobian of $(\Re U,\Im U)$ is $k/R>0$. Therefore small positively oriented transverse loops have winding one. The already verified finite-multipole theorem proves that this field cannot vanish on any compact closed $C^1$ surface. It supplies a radiation-compatible vortex, not a physical obstacle example.

# example ex:annular_vortex_control

## statement

The preserved auxiliary degree-zero/degree-three annular seed supports interior vortex rings even though its complex normal derivative never vanishes on either spherical boundary. It retains the wrong illumination and is not terminal B.

## proof

Use exactly $a,b=a+2\pi$, $f_0,f_3$ and the auxiliary field from degenerate_shell_seed.md and the authorized frozen supplied annular proof. In its normalized $k=1$ variables,
\[
U=f_0(r)+i f_3(r)P_3(\mu),\qquad
f_0(r)=-\frac{\sin(r-a)}{ar},\qquad \mu=\widehat x\cdot d.
\]
The supplied first-ground-radial property makes $f_3$ nonzero inside $(a,b)$. At $r_0=a+\pi$,
$f_0(r_0)=0$ and $f_0'(r_0)=1/(ar_0)>0$. The polynomial $P_3(\mu)=(5\mu^3-3\mu)/2$ has exactly the three simple roots $0,\pm\sqrt{3/5}$. Hence $U$ has three transverse zero circles at those latitudes on $r=r_0$: the Jacobian in $(r,\mu)$ is $f_0'(r_0)f_3(r_0)P_3'(\mu)\ne0$. Each circle carries nonzero transverse winding. On the two boundary spheres the real part of $\partial_r U$ is $f_0'(a)$ or $f_0'(b)$, both nonzero; thus the complex derivative is nowhere zero there.

This is a check of the already constructed auxiliary field, not the annular prescribed plane-forcing calculation assigned to the other lead. It shows that interior phase vortices and nonvanishing boundary normal derivatives are compatible with two smooth closed zero boundaries under an altered incoming field.

# example ex:physical_boundary_need_not_admit_analytic_continuation

## statement

Analytic continuation of a physical total field through an arbitrary smooth obstacle boundary cannot be assumed. This remains a false shortcut even with the exact original incident plane wave and connected exterior.

## proof

For a small $\varepsilon>0$ put
\[
\beta(t)=\begin{cases}e^{-1/t^2},&t>0,\\0,&t\le0,\end{cases}
\qquad h(\omega)=1+\varepsilon\beta(\omega\cdot d),
\]
and define the star-shaped obstacle $D=\{r\omega:0\le r<h(\omega)\}$. Its boundary is a smooth embedded radial graph and its exterior is connected. At every equatorial point this graph is nonanalytic: it agrees to infinite order with the sphere but differs on the northern side. If the surface itself were analytic, its locally invertible radial projection would make the radial graph function analytic, contradicting that flat nonconstant perturbation.

The external statement used here is Lebl's Theorem 2.1: a $C^\infty$ embedded submanifold $Y\subset\mathbb R^N$ contained in a subanalytic set $S$ of the same dimension is real analytic. `paper_id=Lebl2008_LeviFlatAnalyticBoundary`; `theorem_id=Theorem 2.1`; `arXiv id=0710.3801v3`; source https://arxiv.org/pdf/0710.3801. The paper's embedded manifold need not be globally closed; its assertion is local. Real analytic zero sets are subanalytic, and dimension is their local real geometric dimension. The full statement, definitions and proof through the Puiseux lemmas were read locally.

If the physical $U_D$ admitted an analytic continuation through an equatorial boundary point, at least one real component of the continuation would be a nonzero real analytic Helmholtz function. Its zero set near that point would contain the smooth boundary patch and have dimension exactly two: it has dimension at least two because of that patch, and at most two because a nonzero analytic function on a three-dimensional open set has no open zero set. Lebl's theorem would make the patch analytic, a contradiction. Nontriviality of the real components follows from unique continuation to the prescribed incident behavior at infinity, as in the physical independence lemma.

This refutes a general continuation assumption, not a claim of nonuniqueness. The verified contact proof uses one-sided boundary jets and reflected strong unique continuation instead.

# Summary of the failed universal bridges

- Spectral multiplicity permits two independent real Dirichlet eigenfunctions; it does not exclude a physical disagreement cell.
- Current conservation forces nontrivial phase topology in such a cell; the torus and annular controls show that such topology is possible in auxiliary fields.
- Sommerfeld radiation and the prescribed traveling wave permit vortices; the point-source control lacks a compact zero boundary.
- A smooth-obstacle covering does not alone justify global gluing: the complete verified complex-source branch example preserves outgoing exterior Helmholtz behavior while violating the physical zero trace.
- Analytic reciprocal unitary angular operators do not force a smooth distributional kernel, or a fixed outgoing column merely because an intertwiner fixes its input.
- Visible tangency rigidity and finiteness under a component bound still allow isolated candidates with separated or transverse boundaries.

The first original-terminal implication remains unchanged: either exclude every distinct admissible physical pair sharing the single traveling plane-wave input and full output, or construct and check one exact pair. None of the auxiliary hostile tests supplies that pair.




---

ACTUAL SCOPED VERIFIER: candidate_multicenter_v1 correct, no errors or gaps.

# Scope and external dependencies

This is a complete candidate obstruction for finitely many real point-source monopoles. It is not a uniqueness proof for arbitrary outgoing fields and supplies no obstacle counterexample. The wavenumber and incident direction are exactly the prescribed $k>0,d\in S^2$, with incident coefficient one.

# cited theorem cite:analytic_containment

## statement

If a $C^\infty$ embedded submanifold $Y\subset\mathbb R^n$ is contained in a subanalytic set $A\subset\mathbb R^n$ of the same dimension, then $Y$ is real analytic.

Source: *Levi-flat hypersurfaces with real analytic boundary*; `paper_id=Lebl2008_LeviFlatAnalyticBoundary`; `theorem_id=Theorem 2.1`; `arXiv id=0710.3801v3`; https://arxiv.org/pdf/0710.3801. The downloaded definitions and proof of Theorem 2.1 were read.

## applicability

Embedded submanifolds are used locally and need not be closed in the ambient open set. A real analytic zero set is subanalytic. Below a nonzero real analytic scalar function has a zero set of dimension at most two in three-dimensional space; a contained smooth surface gives the reverse inequality locally. Thus the dimensions agree. This theorem is used only where the explicit field is analytic on both sides of the candidate surface; no analytic continuation through an unknown physical obstacle is assumed.

# cited theorem cite:ax_schanuel_rank

## statement

Let $f_1,\ldots,f_n\in\mathbb C[[t_1,\ldots,t_m]]$ be power series linearly independent over $\mathbb Q$ modulo the constant series. Write $e(f)=\exp(2\pi i f)$. Then
\[
\operatorname{trdeg}_{\mathbb C}
\mathbb C(f_1,\ldots,f_n,e(f_1),\ldots,e(f_n))
\ge n+\operatorname{rank}\left(\frac{\partial f_i}{\partial t_j}\right).
\tag{AS}
\]
The rank is computed in the fraction field of the power-series ring.

Source with a primary alternate proof: *Ax-Schanuel and o-minimality*; `paper_id=Tsimerman2013_AxSchanuel`; `theorem_id=Theorem 1.1` (equivalent formulations 1.2--1.3 and their proof in Section 2); `arXiv id`: none identified; https://www.math.utoronto.ca/~jacobt/ASsketch.pdf. The entire downloaded four-page proof was read. Original attribution: James Ax, *On Schanuel's conjectures*, Annals of Mathematics 93 (1971), 252--268; `paper_id=Ax1971_OnSchanuel`; `theorem_id=Theorem 3`; `arXiv id`: not applicable; DOI 10.2307/1970774. The original Ax PDF was not obtained, so it is the primary alternate proof that was read. The rank statement is also recorded in arXiv:2403.09304, Theorem 2.10, with that original attribution.

## applicability

All applications use convergent holomorphic germs, hence power series. Independence modulo constants means that no nonzero rational combination is constant. The functions inserted into (AS) are $k\phi/(2\pi)$, so that its exponential is exactly $e^{ik\phi}$. Transcendence degree is field-theoretic; the Jacobian rank is local complex analytic dimension. No arithmetic Schanuel conjecture is used.

# lemma lem:distance_cover_and_independence

## statement

For distinct real points $a_1,\ldots,a_N\in\mathbb R^3$, put
\[
Q_j(x)=\sum_{\ell=1}^3(x_\ell-a_{j,\ell})^2,
\qquad L=\mathbb C(x_1,x_2,x_3)(r_1,\ldots,r_N),
\qquad r_j^2=Q_j(x).
\]
This is the function field of an irreducible three-dimensional algebraic finite cover $X$ of $\mathbb C^3$. Away from the branch quadrics, the projection is locally biholomorphic. Put $z=x\cdot d$. The $N+1$ functions $z,r_1,\ldots,r_N$ are linearly independent over $\mathbb Q$ modulo constants in $L$.

If a two-dimensional complex analytic surface germ $M\subset X$ is Zariski dense in $X$, restriction injects $L$ into its meromorphic germs. For
\[
K=\mathbb C(z,r_1,\ldots,r_N),\qquad t=\operatorname{trdeg}_{\mathbb C}K,
\]
the restricted phase map has generic Jacobian rank at least $t-1$.

## proof

Each $Q_j$ is irreducible over $\mathbb C$: its quadratic homogeneous part has rank three, whereas a product of two affine linear polynomials has quadratic rank at most two. The polynomials are distinct and nonassociate, since their quadratic parts coincide and their linear parts determine the centers. Their classes are independent modulo squares in $\mathbb C(x)^\times$: a nonempty product of distinct $Q_j$ has odd valuation at each of its corresponding prime divisors and cannot be a square. The resulting multiquadratic extension has degree $2^N$ and independent sign automorphisms $r_j\mapsto-r_j$. Equivalently the equations $r_j^2=Q_j$ give the irreducible finite cover, with the asserted dimension and unramified local charts where all $r_j\ne0$.

If $q_0z+\sum q_jr_j=c$, apply the automorphism changing only the sign of $r_j$ and subtract. It gives $2q_jr_j=0$, so every $q_j=0$ for $j\ge1$. Since $z$ is nonconstant, $q_0=0$ as well. This proves even complex-linear independence modulo constants, and in particular the required rational independence.

A nonzero rational function on $X$ cannot vanish identically on a Zariski-dense germ. Hence restriction is injective wherever the rational expression is defined. In characteristic zero the generic differential rank of the rational map
$\Phi=(z,r_1,\ldots,r_N)$ equals $t$: choose a transcendence basis among its coordinate functions, whose differentials are generically independent, and differentiate the algebraic equations of the remaining coordinates to get the reverse rank bound. Thus rank $t$ holds on a nonempty Zariski-open subset of the smooth part of $X$. A dense $M$ meets that subset. At such a point its tangent plane has codimension one in the three-dimensional tangent space of $X$. Restricting a linear map of rank $t$ to a codimension-one subspace lowers the rank by at most one. This gives the last assertion for the germs and their Jacobian matrix.

# lemma lem:two_independent_laurent_relations

## statement

Let $K$ be a characteristic-zero field, $N\ge2$, and $a_j,b_j\in K^\times$. If nonzero elements $E_0,\ldots,E_N$ in a field extension satisfy
\[
E_0+\sum_{j=1}^N a_jE_j=0,
\qquad E_0^{-1}+\sum_{j=1}^N b_jE_j^{-1}=0,
\tag{1}
\]
then
\[
\operatorname{trdeg}_K K(E_0,\ldots,E_N)\le N-1.
\]

## proof

Eliminate $E_0$ using the first identity. The second gives a rational relation in the remaining $N$ elements, obtained from the formal rational function
\[
-\frac1{\sum_{j=1}^N a_jT_j}
+\sum_{j=1}^N\frac{b_j}{T_j}.
\tag{2}
\]
This function is not identically zero. Regard it as a function of $T_1$ over $K(T_2,\ldots,T_N)$. The sum $A=\sum_{j=2}^N a_jT_j$ is nonzero. The first term is regular at $T_1=0$, while the second sum has the nonzero pole $b_1/T_1$ there. Thus clearing denominators in (2) gives a nonzero polynomial relation in $E_1,\ldots,E_N$. The actual denominators are nonzero by (1) and the hypotheses. Their transcendence degree is at most $N-1$, and $E_0$ already belongs to their field.

# lemma lem:algebraic_exponential_relation_matches_a_phase

## statement

Let $Y$ be an irreducible complex algebraic surface, with rational functions $\phi_0,\ldots,\phi_N$ and $A_0,\ldots,A_N$, where $A_0\ne0$. Suppose on a nonempty analytic open subset of its smooth part, away from poles,
\[
\sum_{j=0}^N A_j e^{ik\phi_j}=0.
\tag{3}
\]
Then $\phi_j-\phi_0$ is constant in $\mathbb C(Y)$ for at least one $j\ge1$ with $A_j\ne0$.

## proof

Discard identically zero coefficients. Suppose, for contradiction, that every difference $\phi_j-\phi_0$, $j\ge1$, is nonconstant. Their differentials are then nonzero on a common nonempty Zariski-open set in characteristic zero. Choose a point of the analytic open subset in this set, away from every coefficient zero and pole. Choose a tangent vector on which all these finitely many differentials are nonzero. A generic affine hyperplane section through this point, in an affine embedding, has an irreducible algebraic curve component $\Gamma$ smooth at the point with this tangent line. Thus all the differences remain nonconstant on $\Gamma$, and the restricted coefficients remain nonzero rational functions. Restrict (3) to its curve germ.

Choose a rational basis $g_1,\ldots,g_s$ for the span modulo constants of the finitely many restricted functions $k\phi_j/(2\pi)$, and divide all basis functions by a common positive integer so that
\[
\frac{k\phi_j}{2\pi}=c_j+\sum_{\ell=1}^s n_{j\ell}g_\ell,
\qquad c_j\in\mathbb C,\quad n_{j\ell}\in\mathbb Z.
\]
Here the basis functions are rational functions on $\Gamma$; $s\ge1$ because the displayed differences are nonconstant. They are rationally independent modulo constants and their one-variable Jacobian has rank one. Theorem (AS) gives
\[
\operatorname{trdeg}_{\mathbb C}
\mathbb C(g_1,\ldots,g_s,e(g_1),\ldots,e(g_s))\ge s+1.
\]
The field $\mathbb C(g_1,\ldots,g_s)$ has transcendence degree one. Thus its $s$ exponential elements are algebraically independent over it. The curve function field $\mathbb C(\Gamma)$ is a finite algebraic extension of that subfield: it is finitely generated of transcendence degree one and contains a nonconstant basis function. Algebraic independence remains true after an algebraic extension of the coefficient field. Consequently $e(g_1),\ldots,e(g_s)$ are algebraically independent over $\mathbb C(\Gamma)$.

Equation (3) now becomes a Laurent-polynomial relation in these independent elements. The monomial belonging to $\phi_0$ is distinct from every other monomial, since each $\phi_j-\phi_0$ remains nonconstant on $\Gamma$. Its coefficient is $A_0e^{2\pi i c_0}\ne0$. This is impossible. Hence the required constant difference exists on $Y$.

# lemma lem:compact_zero_surface_forces_algebraicity

## statement

Let $N\ge2$, let $a_j$ be distinct real centers and $C_j\in\mathbb C^\times$. Write $r_j(x)=|x-a_j|$ for real $x$ off those centers. If a connected compact embedded smooth surface without boundary $S$, disjoint from the centers, satisfies
\[
e^{ikz}+\sum_{j=1}^N C_j\frac{e^{ikr_j}}{r_j}=0
\quad\hbox{on }S,
\tag{4}
\]
then $S$ has a real analytic patch whose lift to the distance cover is an analytic open subset of an irreducible complex algebraic surface in $X$.

## proof

The real part of the left side of (4) is real analytic off the finite set of centers and is not identically zero on any nonempty open set. Indeed that complement is connected, analytic unique continuation applies, and along large points $x=sd$ the outgoing sum is $O(1/s)$ while $\cos(ks)$ takes the value one along an unbounded sequence. Near each point of $S$, the real zero set is therefore a subanalytic set of dimension two containing its smooth surface patch. The analytic-containment theorem makes $S$ real analytic.

Complexify a small real analytic surface chart to a complex surface germ $M$ in $\mathbb C^3$. Every positive distance branch extends holomorphically near that chart and lifts $M$ into $X$ away from the branch quadrics. Both (4) and its real conjugate extend as holomorphic identities there. Set
\[
E_0=e^{ikz},\qquad E_j=e^{ikr_j}.
\]
The two identities have precisely the form (1), with $a_j=C_j/r_j$ and $b_j=\overline{C_j}/r_j$.

Let $Y$ be the Zariski closure of the lifted irreducible germ. Its dimension is at least two and at most three. Suppose it is three. Then $Y=X$ and the germ is Zariski dense. Use $K,t$ from the distance-cover lemma, now embedded in the meromorphic germ field. The Laurent-relations lemma gives
\[
\operatorname{trdeg}_{\mathbb C} K(E_0,\ldots,E_N)
\le t+N-1. \tag{5}
\]
The $N+1$ phases $kz/(2\pi),kr_1/(2\pi),\ldots,kr_N/(2\pi)$ are rationally independent modulo constants on this germ. Their Jacobian rank is at least $t-1$. Theorem (AS) gives instead
\[
\operatorname{trdeg}_{\mathbb C} K(E_0,\ldots,E_N)
\ge (N+1)+(t-1)=t+N, \tag{6}
\]
a contradiction.

Thus $\dim Y=2$. The germ is dense in $Y$ and meets its smooth locus. At such a point, inclusion of complex manifolds of the same dimension makes it analytically open in $Y$. Shrinking to that patch proves the statement. All occurrences of Zariski density concern this explicit finite algebraic cover; no algebraicity of an arbitrary physical scattering solution has been inferred.

# lemma lem:no_compact_parabolic_phase_surface

## statement

For a real center $a$ and a real constant $c$, the level set
\[
|x-a|-x\cdot d=c
\]
contains no nonempty compact embedded two-dimensional $C^1$ manifold without boundary.

## proof

Let $y=x-a$, $s=y\cdot d$, and $\rho=|y-sd|$. Put $\beta=c+a\cdot d$. Then the equation is $\sqrt{\rho^2+s^2}-s=\beta$. If $\beta<0$ the set is empty. If $\beta=0$ it is the ray $y=sd$, $s\ge0$, which has no two-dimensional submanifold. If $\beta>0$, it is exactly the paraboloid
\[
s=\frac{\rho^2-\beta^2}{2\beta},
\]
a smooth graph over the whole plane $d^\perp$. An embedded surface of the same dimension contained in this graph is relatively open by the inverse function theorem in local charts. If compact it is relatively closed. A nonempty such surface would therefore be the entire connected paraboloid, which is not compact. This is a contradiction.

# theorem thm:finite_real_monopoles_cannot_support_a_boundary

## statement

Fix exactly the prescribed real $k>0$ and $d\in S^2$. Let $a_1,\ldots,a_N\in\mathbb R^3$ be any finite collection of centers and $C_1,\ldots,C_N\in\mathbb C$ any coefficients. The field
\[
U(x)=e^{ikx\cdot d}+\sum_{j=1}^N C_j\frac{e^{ik|x-a_j|}}{|x-a_j|}
\]
has no nonempty compact embedded $C^\infty$ two-dimensional manifold without boundary in its zero set away from the centers.

Consequently a finite collection of outgoing real point-source monopoles cannot provide even one smooth compact sound-soft obstacle boundary for the exact coefficient-one incident plane wave, and cannot yield alternative B by choosing two such boundaries. This theorem does not constrain arbitrary infinite expansions or distributed outgoing sources and is not alternative A.

## proof

Combine coincident centers and discard zero resulting coefficients. If none remain, the plane wave never vanishes. If exactly one remains, taking moduli on a putative surface gives $r=|C|$. On this sphere the outgoing term is constant, so (4) makes $e^{ikz}$ constant on the surface. A connected component has $z$ constant, because $k>0$ and a continuous function with values in a discrete level set is constant. The intersection of a sphere with a plane has dimension at most one, a contradiction.

Suppose at least two centers remain, and take a connected component $S$ of a putative compact smooth zero surface. The preceding algebraicity lemma gives a lifted analytic patch open in an irreducible algebraic surface $Y\subset X$. On it, equation (4) is an exponential relation of rational functions on $Y$, with plane-phase coefficient one and all $C_j/r_j$ nonzero. Lemma lem:algebraic_exponential_relation_matches_a_phase gives an index $j$ such that $r_j-z$ is constant on $Y$. Hence it is constant on a nonempty open real patch of $S$.

The full connected surface $S$ is real analytic by the same analytic-containment argument. The function $r_j-z$ is real analytic on a neighborhood of $S$, since the real center is disjoint from it. The identity principle on a connected real analytic manifold makes $r_j-z$ constant on all of $S$. Its constant is real. Lemma lem:no_compact_parabolic_phase_surface rules out such a compact surface. This completes the proof.

Each summand is an outgoing Helmholtz monopole at the original wavenumber, and its far field in a common normalization is its constant coefficient times $e^{-ik\widehat x\cdot a_j}$. The obstruction uses the exact functions and exact target plane wave; no finite numerical matching or change of incident illumination is involved.




---

ACTUAL SCOPED VERIFIER: candidate_finite_sources_v1 correct, no errors or gaps.

# Extension to finitely many outgoing multipoles at finitely many real centers

The complete cited results and proofs in multicenter_monopole_obstruction.md precede this extension in the combined candidate. In particular, the rank form of Ax--Schanuel, its exact source and hypothesis mapping, the distance-cover lemma, the Laurent-relations lemma, algebraic exponential phase matching, and the parabolic-level obstruction are included in full. No conclusion about infinite outgoing expansions is claimed.

# lemma lem:finite_derivatives_have_finite_angular_amplitudes

## statement

For a real center $a$, put $r=|x-a|$ and $\omega=(x-a)/r$. Every finite linear combination of Cartesian derivatives of $e^{ikr}/r$ has the form $e^{ikr}A(x,r)$, where
\[
A(x,r)=\sum_{n=1}^{M} r^{-n}P_n(\omega)
\tag{7}
\]
for finitely many complex polynomials $P_n$. In particular, $A$ is rational on the distance cover and is $O(r^{-1})$ uniformly in real directions. The same holds for its coefficientwise conjugate on the real branch.

If $a$ lies on a line parallel to $d$, averaging such an amplitude over rotations around that line gives an amplitude rational in $z=x\cdot d$, $\rho^2$ (squared distance to the line), and $r$. Its uniform decay is preserved.

## proof

The zeroth derivative has this form. For an ambient coordinate index $j$, direct differentiation gives
\[
\partial_{x_j}\big(e^{ikr}r^{-n}P(\omega)\big)
=e^{ikr}\left[
ik\omega_jr^{-n}P(\omega)
+r^{-n-1}\left(-n\omega_jP(\omega)
+\nabla P(\omega)\cdot(e_j-\omega_j\omega)\right)
\right].
\]
The expression in parentheses is a polynomial in $\omega$. Induction proves (7) and its decay, since every polynomial is bounded on the real unit sphere. Rationality follows from $\omega=(x-a)/r$.

For the averaging assertion choose coordinates $(X,Y,Z)$ relative to the line, with $Z$ its axial coordinate. The distance $r$ is invariant under these rotations. Expand each polynomial numerator into monomials in $X,Y,Z$. Averaging a monomial in $X,Y$ around its circle gives zero if its total degree is odd, and a constant times $(X^2+Y^2)^{q}$ if the total degree is $2q$. Thus the average is polynomial in $\rho^2=X^2+Y^2$ and $Z$, with the same distance denominators. An affine shift between $Z$ and $z$ only changes constant coefficients. Averaging also preserves the uniform $O(r^{-1})$ bound.

# lemma lem:rank_of_the_distance_phase_map

## statement

For finitely many distinct real centers the map $\Phi=(z,r_1,\ldots,r_N)$ on the distance cover has generic rank three unless all centers lie on a single affine line parallel to $d$. In that exceptional case its generic rank is two. Away from that line, its kernel is the line spanned by the infinitesimal rotation vector field about it.

## proof

The squared distances give
\[
r_j^2-r_1^2=-2(a_j-a_1)\cdot x+|a_j|^2-|a_1|^2.
\]
If some $a_j-a_1$ is not parallel to $d$, the two independent linear functions $z$ and $(a_j-a_1)\cdot x$, together with $Q_1(x)$, have independent differentials on a nonempty Zariski-open set: the gradient $2(x-a_1)$ of $Q_1$ does not generically lie in the span of the two fixed independent linear gradients. These three functions belong to the phase field. Its rank is therefore three.

If all centers lie on a line $\ell$ parallel to $d$, choose perpendicular coordinates $(X,Y)$ measured from that line. Each distance satisfies
\[
r_j^2=\rho^2+(z-a_j\cdot d)^2,\qquad \rho^2=X^2+Y^2.
\]
Thus the phase field has generic rank two, attained by $z$ and $\rho^2$. Off the complex critical locus, and in particular at every real point off the axis, its kernel is spanned by
\[
\mathcal X=-Y\partial_X+X\partial_Y.
\]
This is exactly the infinitesimal rotation field around $\ell$.

# lemma lem:nonalgebraic_rank_one_surface_is_rotation_invariant

## statement

Suppose $S$ is a connected compact real analytic embedded surface, its lifted complexification is Zariski dense in the three-dimensional distance cover, all centers lie on a line $\ell$ parallel to $d$, and the restricted phase map has generic rank at most one. Then $S$ is invariant under every rotation around $\ell$.

## proof

Density lets us work on a real patch off the axis and the proper algebraic exceptional sets. To justify the real choice, a polynomial or rational function vanishing on an open real patch would vanish on its complexification, contradicting density unless it were identically zero. At a generic point the ambient phase map has rank two, so restriction to the tangent plane has rank at least one and hence exactly one. Its one-dimensional kernel equals the ambient kernel, which is spanned by $\mathcal X$. Thus this real vector field is tangent to $S$ on a nonempty open patch.

Tangency extends to all of connected $S$ by the real analytic identity principle: in analytic surface charts the normal component of $\mathcal X$ is an analytic section, and a section zero on an open patch is zero throughout the connected analytic manifold. At axis points the vector field is zero anyway. The restriction of this smooth vector field to compact $S$ has a flow for all real times. Uniqueness of the ambient ordinary differential equation identifies it with the usual rotation flow. Hence all rotations preserve $S$.

# lemma lem:finite_angular_sources_force_algebraicity

## statement

Let $a_1,\ldots,a_N$ be distinct real centers, and let each nonzero $A_j(x,r_j)$ have the finite angular form (7). If
\[
U(x)=e^{ikz}+\sum_{j=1}^N e^{ikr_j}A_j(x,r_j)
\tag{8}
\]
vanishes on a connected compact embedded smooth surface without boundary, disjoint from the centers, then a complexified surface patch is analytically open in an irreducible algebraic surface in the distance cover.

## proof

As in the preceding monopole proof, the real part of $U$ is a nonzero real analytic function on the connected complement of the centers: its outgoing amplitudes are $O(1/|x|)$, while its plane part has real value one along an unbounded axial sequence. The cited analytic-containment theorem makes the whole surface $S$ real analytic.

Let $M$ be a lifted irreducible complexification germ. Suppose for contradiction that its Zariski closure is the whole three-dimensional distance cover $X$. Then its meromorphic germs contain an injected copy of the full function field $L$, of transcendence degree three. None of the nonzero rational amplitudes can restrict to zero identically. Complexification of the zero identity and its real conjugate gives
\[
E_0+\sum A_jE_j=0,\qquad E_0^{-1}+\sum B_jE_j^{-1}=0,
\tag{9}
\]
where $B_j$ denotes coefficientwise conjugation of the rational amplitude and $E_0=e^{ikz},E_j=e^{ikr_j}$. Each $B_j$ is nonzero in $L$.

If $N=1$, elimination gives $A_1B_1=1$ on $M$. This is a nontrivial algebraic relation on $X$: on the real branch $A_1B_1=|A_1|^2\to0$ at infinity, so $A_1B_1-1$ is not the zero rational function. Density is contradicted. The case $N=0$ would be the nonvanishing plane wave alone.

For $N\ge2$, the Laurent-relations lemma over the coefficient field $L$ gives
\[
\operatorname{trdeg}_{\mathbb C}L(E_0,\ldots,E_N)\le3+N-1=N+2.
\tag{10}
\]
The phases remain rationally independent modulo constants, by the distance-cover lemma and density. Applying the cited Ax rank theorem to them shows that the subfield $\mathbb C(z,r_1,\ldots,r_N,E_0,\ldots,E_N)$ has transcendence degree at least $N+1+q$, where $q$ is their restricted Jacobian rank. Since this is a subfield of that in (10), we must have $q\le1$.

If the centers do not all lie on one line parallel to $d$, their ambient phase map has rank three. Its restriction to a tangent plane has rank at least two, contradicting $q\le1$. We are left with aligned centers and rank one. The preceding lemma makes the full real surface rotation invariant around that line.

Average the zero identity (8) over these complete rotation orbits. The plane wave and all the distances are invariant, so
\[
e^{ikz}+\sum_j e^{ikr_j}\widetilde A_j=0\quad\hbox{on }S.
\tag{11}
\]
The averaged amplitudes are rational in $z,\rho^2,r_j$. Discard averages that are identically zero as rational functions. If none remain, (11) is impossible. If exactly one remains, the preceding modulus argument contradicts density, because its real decay is preserved.

Suppose $J\ge2$ averaged centers remain. Write $K'=\mathbb C(z,r_j:\ j\hbox{ retained})$. The squared distance of any retained center expresses $\rho^2$ in this field, so all $\widetilde A_j$ and their coefficientwise conjugates lie in $K'$. This field has transcendence degree two. The nonzero averages stay nonzero on $M$ by density. Equation (11) and its conjugate, continued to the complexified patch, give two Laurent relations over $K'$, and hence
\[
\operatorname{trdeg}_{\mathbb C}K'(E_0,E_j:\ j\hbox{ retained})\le2+J-1=J+1.
\]
The retained $J+1$ phases are still rationally independent modulo constants. Their ambient rank is two and their restricted rank is at least one, by the same codimension-one argument on the dense surface. The cited Ax theorem gives the contradictory lower bound $J+2$.

Every case contradicts three-dimensional Zariski closure. Its dimension is therefore two. Meeting the smooth locus and comparing dimensions, exactly as in the full monopole proof, gives an algebraic surface containing the lifted patch as an analytic open subset.

# theorem thm:no_finite_real_point_source_multipoles

## statement

Fix exactly the prescribed real $k>0,d\in S^2$. Let $a_1,\ldots,a_N\in\mathbb R^3$ be finitely many centers. For each center choose a finite set of multi-indices $\alpha\in\mathbb N^3$ and complex constants $c_{j,\alpha}$. Then
\[
U(x)=e^{ikx\cdot d}+
\sum_{j=1}^N\sum_\alpha c_{j,\alpha}
\partial_x^\alpha\left(\frac{e^{ik|x-a_j|}}{|x-a_j|}\right)
\]
has no nonempty compact embedded $C^\infty$ two-dimensional manifold without boundary in its zero set away from its centers.

Thus no finite collection of outgoing real point-source multipoles can support a smooth compact sound-soft obstacle boundary for the required coefficient-one incident plane wave. This is an exact obstruction to that entire finite-source class, not universal fixed-incidence uniqueness and not a counterexample. Infinite expansions and general distributed sources remain outside the statement.

## proof

Combine coincident centers, write each group using the finite-angular-amplitude lemma, and discard groups whose amplitude is identically zero. If all groups vanish, the plane wave never vanishes. Otherwise suppose a compact smooth zero surface exists and choose a connected component $S$.

The preceding lemma produces an algebraic surface $Y$ containing an analytic open lifted patch. On $Y$, all amplitudes and all phases $z,r_j$ are rational functions. The zero trace is therefore an algebraic-function exponential relation with plane coefficient one. The full phase-matching lemma proved earlier applies, including its curve reduction and exact Ax-Schanuel hypotheses. It supplies an index $j$ for which $r_j-z$ is constant on $Y$ and hence on an open real patch of $S$.

The surface is real analytic, and this identity extends over its connected component by the analytic identity principle. Since $r_j$ is the positive real distance on $S$, the constant is real. The already proved parabolic-level lemma excludes a compact boundaryless surface in this level set. This contradiction proves the theorem.

Every displayed differentiated kernel solves the homogeneous Helmholtz equation away from its real center and obeys the outgoing Sommerfeld condition; its finite-amplitude derivative formula proves the required uniform asymptotics. The target input is unchanged throughout the argument.




---

ACTUAL SCOPED VERIFIER: candidate_toroidal_seed_v1 correct, no errors or gaps. Auxiliary Herglotz illumination only.

# Auxiliary toroidal seed: exact construction at the prescribed wavenumber

The illumination in this construction is a specified smooth Herglotz wave, not the required coefficient-one plane wave. The obstacles are admissible for the original geometric class, but the construction is not alternative B. Its purpose is to test a mechanism with phase winding and no complex zeros inside the disagreement shell.

# definition def:toroidal_herglotz_field

Choose an orthonormal coordinate system with its third axis equal to the originally prescribed $d$, and write $(\rho,\phi,z)$ for cylindrical coordinates. Fix an integer $m\ge1$. For $R>0$ and $\eta\in[-k,k]$ put $\kappa(\eta)=\sqrt{k^2-\eta^2}$. Define
\[
F_R(\rho,z)=R\int_{-k}^{k}
J_m(R\kappa)J_m(\rho\kappa)e^{i\eta z}\,d\eta,
\qquad q_R=e^{im\phi}F_R(\rho,z).
\tag{T1}
\]
Here $J_m$ is the usual Bessel function of integer order, defined by its entire series.

# lemma lem:torus_field_is_entire_herglotz

## statement

The function $q_R$ is an entire Helmholtz solution at the prescribed $k$. It is the Herglotz wave with real analytic angular density
\[
g_R(\omega)=\frac{kR}{2\pi i^m}
J_m\!\left(kR\sqrt{\omega_1^2+\omega_2^2}\right)
e^{im\phi_\omega},
\qquad q_R(x)=\int_{S^2}g_R(\omega)e^{ikx\cdot\omega}\,dS(\omega).
\tag{T2}
\]
The apparently undefined polar factor extends real analytically at the poles. For real $\rho,z$, $F_R$ is real.

## proof

The series for the product in (T2) is a locally uniformly convergent series of polynomials of the form
\[
\frac{(-1)^j(kR/2)^{2j+m}}{j!(j+m)!}
(\omega_1+i\omega_2)^m(\omega_1^2+\omega_2^2)^j.
\]
It gives the claimed analytic extension. Integrating the plane wave in its azimuthal variable uses the exact identity
\[
\int_0^{2\pi}e^{im\psi}e^{it\cos(\psi-\phi)}\,d\psi
=2\pi i^m e^{im\phi}J_m(t).
\]
With $\eta=k\omega_3$ and $dS=d\psi\,d\eta/k$, this proves (T1)--(T2), including their constants. Differentiation under the integral makes $q_R$ entire and gives $(\Delta+k^2)q_R=0$. Finally the integrand's Bessel product is even in $\eta$, so the sine part of $e^{i\eta z}$ integrates to zero. Hence $F_R$ is real.

# Standard Bessel facts and source boundary

The integer-order integral identity above is equivalent to NIST DLMF 10.9.2. For fixed integer $m$ and real $t\to+\infty$, with $\alpha_m=m\pi/2+\pi/4$, the complete estimates used below are
\[
J_m(t)=\sqrt{\frac2{\pi t}}\cos(t-\alpha_m)+O_m(t^{-3/2}),
\qquad
J_m'(t)=-\sqrt{\frac2{\pi t}}\sin(t-\alpha_m)+O_m(t^{-3/2}).
\tag{T3}
\]
In particular $|J_m(t)|+|J_m'(t)|\le C_m\min(1,t^{-1/2})$ for $t>0$.

`paper_id=NIST_DLMF_Chapter10`; `theorem_id=10.9.2, 10.17.3, 10.17.9`; `arXiv id`: not applicable. Sources: https://dlmf.nist.gov/10.9 and https://dlmf.nist.gov/10.17, saved locally and read with their fixed-order and positive-real-argument hypotheses. These are standard special-function formulas. They also follow directly by applying the one-dimensional stationary-phase expansion at the two nondegenerate critical points of the displayed integer-order Fourier integral; differentiation inserts its smooth cosine amplitude. The bounds near zero follow from the entire series. No large-order or complex-argument uniformity is needed for this seed construction.

# lemma lem:large_ring_tube_limit

## statement

For every fixed $B>0$, uniformly for $|s|,|z|\le B$,
\[
F_R(R+s,z)\longrightarrow J_0\!\left(k\sqrt{s^2+z^2}\right)
\quad\hbox{in }C^1\quad(R\to\infty).
\tag{T4}
\]

## proof

Set $\eta=k\cos\theta$, so $\kappa=k\sin\theta$. Then
\[
F_R(R+s,z)=R\int_0^\pi\kappa
J_m(R\kappa)J_m((R+s)\kappa)e^{ikz\cos\theta}\,d\theta.
\tag{T5}
\]
Take $R>2B+1$. The integrand and its first derivatives in $s,z$ are uniformly bounded on this whole interval, independently of $R$. For example, when $R\kappa\ge1$ the two Bessel bounds in (T3) give $R\kappa|J_m(R\kappa)J_m((R+s)\kappa)|\le C$; the $s$ derivative inserts another factor $\kappa$ and a bounded derivative with the same decay. When $R\kappa<1$, boundedness of the Bessel functions and derivatives gives the same conclusion. Thus the two endpoint intervals of length $R^{-1/2}$ contribute $O(R^{-1/2})$ in $C^1$.

On the remaining interval both arguments tend uniformly to infinity. Multiplying (T3), including its derivative estimate, gives the following expression up to an error bounded in $C^1_{s,z}$ by $C/(R\kappa)$:
\[
\frac1\pi\sqrt{\frac R{R+s}}
\left\{\cos(s\kappa)+\cos\big((2R+s)\kappa-2\alpha_m\big)\right\}
e^{ikz\cos\theta}.
\tag{T6}
\]
The error integral is $O((\log R)/R)$, since $\int_{R^{-1/2}}^{\pi-R^{-1/2}}(\sin\theta)^{-1}\,d\theta=O(\log R)$. The first-derivative estimates can be obtained either by differentiating (T5) and using both formulas in (T3), or by the product rule in (T6); the prefactor derivative is $O(R^{-1})$.

The integral of the oscillating second cosine in (T6) is $O(R^{-1/2})$, also after a first $s$ or $z$ derivative. Here the amplitudes in the expressions $a(\theta;s,z,R)e^{2ikR\sin\theta}$ have uniformly bounded first two derivatives on $[0,\pi]$. One elementary estimate is to remove $|\theta-\pi/2|<R^{-1/2}$, whose integral has that bound, and integrate by parts on its complement using phase derivative $2kR\cos\theta$. The boundary terms and the derivative of $1/\cos\theta$ give $O(R^{-1/2})$; the remaining amplitude term is $O((\log R)/R)$. Adding back the endpoint intervals changes the estimate by the same permitted error.

The nonoscillating term converges in $C^1$ to
\[
\frac1\pi\int_0^\pi
\cos(ks\sin\theta)e^{ikz\cos\theta}\,d\theta
=J_0\!\left(k\sqrt{s^2+z^2}\right).
\]
The equality is the circular plane-wave integral: pairing opposite signs of the sine coordinate in its full $2\pi$ integral gives the left side. This proves (T4).

# lemma lem:two_analytic_toroidal_zero_boundaries

## statement

Let $a<b$ be two consecutive positive zeros of $r\mapsto J_0(kr)$. For all sufficiently large $R$, the zero set of $F_R$ has two real analytic simple closed curves in the meridian plane, one close to the circle $(\rho-R)^2+z^2=a^2$, the other close to its counterpart of radius $b$. They bound nested disks contained in $\rho>0$, and $F_R$ is nonzero in the annulus between them. Its normal derivative is nonzero on both curves.

## proof

Positive zeros of $J_0$ exist by its fixed-order oscillatory asymptotic. They are simple, since the Bessel ordinary differential equation and uniqueness would otherwise force $J_0$ to vanish identically. Choose a small $\varepsilon>0$ with disjoint bands $[a-\varepsilon,a+\varepsilon]$ and $[b-\varepsilon,b+\varepsilon]$, with $a-\varepsilon>0$, on each of which the radial derivative of $J_0(kr)$ is bounded away from zero. Its endpoint signs are opposite on each band, and it is bounded away from zero between the bands.

In polar meridian coordinates $(\rho-R,z)=(t\cos\vartheta,t\sin\vartheta)$, the uniform $C^1$ convergence proves, for every sufficiently large $R$, the same endpoint signs and radial derivative bounds. For each $\vartheta$ there is exactly one root $t_{1,R}(\vartheta)$ in the first band and one $t_{2,R}(\vartheta)$ in the second. The real analytic implicit function theorem makes them real analytic periodic functions. The resulting polar graphs are embedded simple closed curves and bound star-shaped disks around $(R,0)$. They are nested because their radial bands are disjoint. Take also $R>b+\varepsilon$, so their disks lie strictly in $\rho>0$.

There are no other zeros between the curves: away from the bands this follows from the uniform sign bound, and inside either band from strict radial monotonicity. On each zero curve the nonzero radial derivative implies nonzero full meridian gradient and hence a nonzero normal derivative.

# theorem thm:auxiliary_toroidal_pair_with_zero_free_disagreement

## statement

At the originally prescribed $k>0$, and for every fixed integer $m\ge1$, there are sufficiently large radii $R$ for which the explicitly defined entire Herglotz field $q_R$ in (T1)--(T2) has two distinct nested bounded real analytic solid-torus obstacles $D_{1,R},D_{2,R}$ with connected exteriors and with $\overline{D_{1,R}}\subset D_{2,R}$, such that:

1. $q_R$ vanishes on both obstacle boundaries, so both obstacles have exactly zero scattered field for this same auxiliary illumination.
2. $q_R$ never vanishes in $V_R=D_{2,R}\setminus\overline{D_{1,R}}$.
3. Its phase winds by $m$ along a longitudinal circle in $V_R$, and its real and imaginary parts there are independent Dirichlet eigenfunctions at $k^2$.
4. Its complex normal derivative is nowhere zero on either boundary, and $\lambda_1(V_R)<k^2$.

The illumination $q_R$ is a smooth Herglotz superposition and is not the required coefficient-one traveling plane wave. This is an auxiliary starting construction, not alternative B.

## proof

Revolve the two meridian disks from the preceding lemma around the axis $d$ to obtain $D_{1,R},D_{2,R}$. Their closures avoid the axis. The polar-graph construction and revolution give bounded real analytic embedded torus boundaries and the strict inclusion of closures. Each exterior is connected: the complement of its meridian disk in the half-plane $\rho\ge0$ is connected and has access to the axis, since the closed disk lies strictly within $\rho>0$. A meridian path at fixed azimuth connects any exterior point to the axis, and the axis connects to infinity. The obstacle interiors are also connected solid tori.

The Herglotz field is entire and has zero trace on both surfaces. Taking scattered field zero therefore gives the sound-soft solution for this auxiliary incident field; the zero field satisfies Sommerfeld radiation exactly. Between the two boundaries $F_R$ has one fixed nonzero real sign, while $e^{im\phi}$ is nonzero. This proves the absence of complex zeros. A circle at fixed meridian point has $q_R=F_R e^{im\phi}$ and winding $m$.

On either boundary the normal is meridional. Consequently $\partial_\nu q_R=e^{im\phi}\partial_\nu F_R$ is nonzero. In $V_R$, the two real functions $F_R\cos(m\phi)$ and $F_R\sin(m\phi)$ satisfy Helmholtz and zero Dirichlet boundary conditions and are linearly independent. Smoothness gives their $H^1_0$ membership.

Finally, the real function $F_R$, viewed as azimuthally constant on $V_R$, is also a nonzero $H^1_0(V_R)$ function. The separated equation for $q_R$ gives
\[
\left(\Delta+k^2-\frac{m^2}{\rho^2}\right)F_R=0.
\]
Integration by parts yields its Rayleigh quotient
\[
\frac{\int_{V_R}|\nabla F_R|^2}{\int_{V_R}F_R^2}
=k^2-m^2\frac{\int_{V_R}\rho^{-2}F_R^2}{\int_{V_R}F_R^2}<k^2.
\]
The variational principle gives the last assertion. For fixed $R$, the smooth spherical density in (T2) gives $q_R(x)=O(1/|x|)$ by stationary phase at the two stationary points of the spherical plane-wave phase, uniformly in observation direction. Thus it cannot equal the target plane wave, whose modulus is one. The representation (T2) specifies the altered illumination exactly; none of these conclusions asserts continuation to the original plane wave.


# Toroidal continuation attempt: original terminal unresolved

The exact auxiliary seed is in toroidal_seed.md. No target-plane pair or nonlinear continuation is claimed here. This calculation concerns that toroidal seed, not the spherical-annular plane-forcing calculation assigned to the other lead.

# Exact first-variation equation

Write $S_a,S_b$ for its inner and outer boundaries. Their normal traces are
$g_a=e^{im\phi}a$ and $g_b=e^{im\phi}b$, where $a,b$ are real, nowhere-zero meridian functions. Let $T$ take Dirichlet data on $S_a$ to the trace on $S_b$ of the unique outgoing exterior Helmholtz solution. The actual connected exterior of the inner solid torus defines this operator, without truncation.

For the illumination path $q_t=q_R+t(p_d-q_R)$ and real normal displacements $h_a,h_b$, equality of the first scattered far-field variations gives a common outgoing variation. Its boundary trace on $S_a$ is $-p_d-g_a h_a$, since $q_R=0$ there. The total first variation on $S_b$ is therefore
\[
p_b-Tp_a-T(g_a h_a)=-g_b h_b.
\]
Eliminating the real $h_b$ gives the necessary and sufficient trace-reality equation at this linear level:
\[
\operatorname{Im}\left[e^{-im\phi}T(ae^{im\phi}h_a)\right]
=\operatorname{Im}\left[e^{-im\phi}(p_b-Tp_a)\right].
\tag{TL}
\]
After solving (TL), the preceding boundary identity recovers a real $h_b$ by division by $g_b$. This is a first-variation statement only.

The axisymmetric surfaces make $T$ diagonal in azimuthal Fourier modes. Write $T_j$ for its meridian action in mode $j$ and define $\overline T_jf=\overline{T_j\overline f}$. For a real displacement, $h_{-n}=\overline{h_n}$. The $n$th Fourier coefficient of the left side of (TL) is
\[
\frac1{2i}\big(T_{m+n}-\overline T_{m-n}\big)(a h_n).
\tag{TS}
\]
The prescribed plane wave has azimuthal mode zero. Hence the right side of (TL) has only the modes $n=\pm m$. In particular, if $P=p_b-T_0p_a$, the $n=m$ equation is
\[
\big(T_{2m}-\overline T_0\big)(a h_m)=-\overline P.
\tag{TP}
\]
This differs from the zero sector $T_m-\overline T_m$, whose cancellation can be much more severe.

# Cylindrical auxiliary model and its limitation

This model is not a bounded three-dimensional obstacle and does not supply Sommerfeld admissibility for the original task. It is used only to inspect the transfer in (TS).

In a straight cylindrical model with longitudinal modes $j/R$, put $\kappa_j^2=k^2-j^2/R^2$. When both effective wavenumbers are positive, the transfer between transverse circles of radii $a<b$ in meridian angular mode $\ell$ is
\[
\tau_{j,\ell}=\frac{H_\ell^{(1)}(\kappa_j b)}{H_\ell^{(1)}(\kappa_j a)}.
\]
For fixed positive effective wavenumbers and $\ell\to\infty$, the integer-order Bessel series gives
\[
\tau_{j,\ell}=(a/b)^\ell
\left(1+\frac{\kappa_j^2(b^2-a^2)}{4\ell}+O(\ell^{-2})\right)
+i\,\hbox{a factorially smaller term}.
\]
Consequently, for fixed $mn\ne0$,
\[
\tau_{m+n,\ell}-\overline{\tau_{m-n,\ell}}
=(a/b)^\ell
\left(-\frac{mn(b^2-a^2)}{R^2\ell}+O(\ell^{-2})\right).
\tag{TC}
\]
The implied remainder here is for fixed $R,m,n,a,b$; it is not a uniform estimate when those parameters vary. For $n=0$ the displayed real leading terms cancel to all orders and the remaining imaginary transfer has factorially small size. Thus a nonzero azimuthal winding can change the large-meridional-order linear inversion problem in the plane-forced sectors.

The exact series normalization, full remainder audit, all low modes and convergent inversion for the plane-forced sectors are now proved in `cylindrical_first_variation.md` and have passed the actual verifier in `candidate_cylindrical_linear_v1`. This completes the cylindrical first-order calculation. It does not solve (TP) on the actual Euclidean torus.

# Hostile tests against premature continuation

1. The all-mode inverse and the low modes are now checked for the cylinder. Bounded invertibility for the actual curved-torus transfer remains unproved.
2. The plane forcing lies in $n=\pm m$ only at first order. The exact second-order zero-sector equation is derived in `toroidal_hostile_attack.md`; its constant compatibility cancels by flux conservation. An explicit real entire zero-mean forcing nevertheless has no distributional preimage. The special plane-forced higher coefficients need an additional range argument.
3. Exact local conjugation removes the common first-derivative curvature, but the actual outgoing Green kernel has the explicitly computed diametric contribution in (H7). Controlling the full global transfer relative to the small mode-potential difference requires more than local coefficient convergence.
4. Even a convergent local deformation would start from the wrong illumination. A terminal pair must reach $t=1$, retain two distinct smooth admissible boundaries with connected exteriors, and satisfy the exact coefficient-one plane-wave and outgoing conditions.

# Exact next mathematical obligation

Establish or refute the full range condition (TP) for the explicit finite-$R$ toroidal seed in a convergent function class. For the exact second-order forcing now written in the auxiliary model, control its nonconstant Fourier coefficients after division by (H5); ordinary analyticity and the verified mean cancellation do not suffice. These remaining implications are unproved. The original terminal first gap remains exclusion or realization of a distinct physical equal-data pair.


<!-- Added source artifact: finite_limit_hostile_test.md -->

# example ex:finite-source-obstruction-does-not-pass-to-limits

## statement

The absence of a compact smooth zero surface for the target plane wave plus finite outgoing multipoles is not preserved by locally smooth convergence of the total fields. Thus approximating an arbitrary physical scattered field by finite sources does not turn the verified finite-source theorem into alternative A.

## proof

Take a physical sound-soft ball of radius $a>0$ centered at the origin and put $\mu=\widehat x\cdot d$. Separation into Legendre harmonics gives its outgoing field
\[
w(r,\mu)=-\sum_{\ell=0}^{\infty}i^\ell(2\ell+1)
\frac{j_\ell(ka)}{h_\ell^{(1)}(ka)}h_\ell^{(1)}(kr)P_\ell(\mu).
\tag{FL}
\]
Here $j_\ell,h_\ell^{(1)}$ are spherical Bessel and outgoing Hankel functions. This normalization follows by expanding the coefficient-one plane wave as $\sum i^\ell(2\ell+1)j_\ell(kr)P_\ell(\mu)$ and canceling each boundary coefficient at $r=a$. The nonzero real-argument Hankel denominator follows from the radial Wronskian. These are the same separated functions used in the existing single-center and concentric-ball arguments.

Let $w_N$ be the finite partial sum in (FL). Each $p_d+w_N$ is the target plane wave plus finitely many outgoing multipoles at the origin, so the already actually verified finite-multipole obstruction excludes a compact smooth zero surface for it.

For fixed positive $r$, the large-order spherical Bessel series gives
\[
j_\ell(ka)=\frac{(ka)^\ell}{(2\ell+1)!!}(1+O(\ell^{-1})),\qquad
\frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(ka)}
=(a/r)^{\ell+1}(1+O(\ell^{-1})),
\]
uniformly on a fixed positive radial compact interval. Consequently the series in (FL) and every spatial derivative converge uniformly on a small closed annular neighborhood of $r=a$: differentiation only contributes a polynomial factor in $\ell$ and fixed powers of the positive lower radius, while $(2\ell+1)!!$ dominates every fixed exponential. Thus $p_d+w_N\to p_d+w$ in $C^\infty$ near the sphere. The exact sum vanishes on that sphere by the boundary coefficient identity. In particular it has the compact zero surface that every finite partial sum lacks.

The usual outgoing separated ball solution (FL) is also a physical example with the stated incident wave; only its one boundary is needed for this hostile test. No second equal-data obstacle has been constructed. The conclusion refutes the limiting inference about zero surfaces, not the finite-source obstruction itself.


<!-- Added source artifact: cylindrical_first_variation.md -->

# Complete auxiliary cylindrical first-variation calculation

This is an auxiliary theorem on a flat product, not an obstacle theorem in the original Euclidean three-dimensional setting. It audits an infinite-mode mechanism suggested by `toroidal_continuation_attempt.md`. No nonlinear continuation is claimed.

# definition def:cylinder-model

## statement

Fix the prescribed $k>0$, an integer $m\ge1$, and a sufficiently large $R$. Work on $M=\mathbb R^2\times(\mathbb R/2\pi\mathbb Z)$ with metric
\[
dr^2+r^2d\theta^2+R^2d\phi^2.
\]
Let $0<\alpha<\beta$ be consecutive positive zeros of $J_0$. Put
\[
\kappa_j=(k^2-j^2/R^2)^{1/2},\quad
a=\alpha/\kappa_m,\quad b=\beta/\kappa_m,
\quad q_0=e^{im\phi}J_0(\kappa_m r),\quad p=e^{ikr\cos\theta}.
\]
We only use longitudinal modes $j=0,m,2m$, for which $\kappa_j>0$. The two model obstacles are $\{r<a\}$ and $\{r<b\}$ times the periodic circle. In each such mode, outgoing means the transverse Hankel solution $H_\ell^{(1)}(\kappa_j r)$. Thus the model trace-transfer operator $T_j$, from $r=a$ to $r=b$, has multiplier
\[
\tau_{j,\ell}=\frac{H_{|\ell|}^{(1)}(\kappa_jb)}{H_{|\ell|}^{(1)}(\kappa_ja)},\qquad \ell\in\mathbb Z.
\tag{C1}
\]
Let $\gamma_a=\kappa_mJ_0'(\alpha)$ and $\gamma_b=\kappa_mJ_0'(\beta)$, both real and nonzero. Conjugation of an operator means $\overline T f=\overline{T\overline f}$.

## proof

Separation of variables in $\Delta_M+k^2$ gives Bessel's equation with effective wavenumber $\kappa_j$. The real Bessel functions have Wronskian $J_\ell Y_\ell'-J_\ell'Y_\ell=2/(\pi x)$, so $J_\ell$ and $Y_\ell$ do not vanish simultaneously on $x>0$; the denominator of (C1) is nonzero. The Wronskian follows by Abel's identity and the small-argument series stated below. Simplicity of the positive zeros of $J_0$ follows from uniqueness for its second-order ODE. Both model boundary traces of $q_0$ are zero. These statements concern the defined product metric and outgoing convention only.

# lemma lem:cylinder-all-multipliers

## statement

For all sufficiently large $R$ (depending on $k,m,\alpha,\beta$), every multiplier of
\[
A=T_{2m}-\overline T_0
\]
is nonzero. In addition, for some $c>0$ depending on these fixed parameters,
\[
|A_\ell|\ge c\,(a/b)^{|\ell|}/(1+|\ell|),\qquad \ell\in\mathbb Z.
\tag{C2}
\]
No estimate uniform as $R\to\infty$ is asserted.

## proof

Set
\[
\varepsilon=\frac{m^2}{k^2R^2-m^2},\qquad
t_0=\frac{\kappa_0}{\kappa_m}=\sqrt{1+\varepsilon},\quad
t_2=\frac{\kappa_{2m}}{\kappa_m}=\sqrt{1-3\varepsilon},
\]
and define $\tau_\ell(t)=H_\ell^{(1)}(t\beta)/H_\ell^{(1)}(t\alpha)$ for $\ell\ge0$. Thus $A_\ell=\tau_{|\ell|}(t_2)-\overline{\tau_{|\ell|}(t_0)}$.

First handle every order $\ell\ge1$ without an asymptotic exception. On $(\alpha,\beta)$, $J_0$ has one sign and is a radial Dirichlet eigenfunction of $-r^{-1}(r\partial_r)'$ with eigenvalue $1$. It is the ground state: writing a compactly supported test function as $J_0v$ and integrating its ODE gives
\[
\int_\alpha^\beta r\bigl(|(J_0v)'|^2-|J_0v|^2\bigr)dr
=\int_\alpha^\beta rJ_0^2|v'|^2dr\ge0.
\]
Density extends the lower bound to $H_0^1(\alpha,\beta)$, while $J_0$ attains it. The first radial Dirichlet eigenvalue in order $\ell$ is consequently at least $1+\ell^2/\beta^2$, by the extra potential $\ell^2/r^2$.

The imaginary part of the transfer is
\[
B_\ell(t):=\operatorname{Im}\tau_\ell(t)
=\frac{J_\ell(t\alpha)Y_\ell(t\beta)-Y_\ell(t\alpha)J_\ell(t\beta)}{|H_\ell^{(1)}(t\alpha)|^2}.
\tag{C3}
\]
The numerator vanishes exactly when $t^2$ is a radial Dirichlet eigenvalue on $(\alpha,\beta)$ in order $\ell$: its associated solution has a nonzero derivative at $\alpha$ by the Wronskian. For $\ell\ge1$, the small-$t$ leading terms give the positive numerator
\[
\frac1{\pi\ell}\bigl((\beta/\alpha)^\ell-(\alpha/\beta)^\ell\bigr)+o(1).
\]
It follows by continuity and the absence of zeros that $B_\ell(t)>0$ below the first radial eigenvalue. Choose $0<\varepsilon<\min(1/3,1/(2\beta^2))$. Both $t_0^2$ and $t_2^2$ are below $1+\ell^2/\beta^2$ for every $\ell\ge1$. Therefore
\[
\operatorname{Im}A_\ell=B_\ell(t_2)+B_\ell(t_0)>0,\qquad \ell\ge1.
\tag{C4}
\]

For $\ell=0$, $\tau_0(1)$ is real because both $J_0(\alpha)$ and $J_0(\beta)$ vanish. Moreover $B_0'(1)\ne0$. Here is a direct justification of simplicity in the parameter, not just simplicity of the zeros of $J_0$. Normalize the real radial solution $f_t$ by $f_t(\alpha)=0$, $f_t'(\alpha)=1$. It satisfies
\[
(rf_t')'+t^2rf_t=0,\qquad
f_t(\beta)=\frac{\pi\alpha}{2}\bigl[J_0(t\alpha)Y_0(t\beta)-Y_0(t\alpha)J_0(t\beta)\bigr].
\]
Differentiate in $t$ and use the Lagrange identity at $t=1$, where $f_1(\beta)=0$:
\[
-\beta f_1'(\beta)\,\partial_t f_t(\beta)|_{t=1}
=-2\int_\alpha^\beta r f_1(r)^2dr.
\]
The integral and $f_1'(\beta)$ are nonzero. Hence the determinant in (C3) has nonzero derivative, proving $B_0'(1)\ne0$. Taylor expansion now gives
\[
A_0=-\varepsilon\bigl[2\operatorname{Re}\tau_0'(1)+i\operatorname{Im}\tau_0'(1)\bigr]+O(\varepsilon^2)\ne0
\tag{C5}
\]
for all sufficiently small positive $\varepsilon$.

For completeness, we derive a uniform large-order bound instead of inferring an inverse estimate from nonvanishing. The external formulas used here are the following exact statements from the [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/10.8), `paper_id=NIST_DLMF_Chapter10`, `theorem_id=10.2.1, 10.2.2, 10.2.3, 10.8.1`, `arXiv id=not applicable`. For integer $n\ge0$ and real $x>0$,
\[
J_n(x)=(x/2)^n\sum_{j=0}^\infty\frac{(-x^2/4)^j}{j!(n+j)!},
\tag{C6}
\]
\[
\begin{split}
Y_n(x)={}&-\frac{(x/2)^{-n}}\pi\sum_{j=0}^{n-1}\frac{(n-j-1)!}{j!}(x^2/4)^j
+\frac2\pi\log(x/2)J_n(x)\\
&-\frac{(x/2)^n}\pi\sum_{j=0}^\infty
\frac{[\psi(j+1)+\psi(n+j+1)](-x^2/4)^j}{j!(n+j)!}.
\end{split}
\tag{C7}
\]
The empty finite sum is zero. Here $\psi=\Gamma'/\Gamma$, with $\psi(n+1)=\sum_{j=1}^n1/j-\gamma$. These are the first and second real Bessel solutions of $x^2y''+xy'+(x^2-n^2)y=0$, and $H_n^{(1)}=J_n+iY_n$. The second-kind definition is the limit of $(\cos(\pi\nu)J_\nu-J_{-\nu})/\sin(\pi\nu)$ at $\nu=n$. Expanding the defining series in this limit gives (C7); hence its meaning and logarithm branch agree with the positive-real outgoing solution here. The useful information is this local Frobenius expansion, not any general assertion about inverse scattering.

For $x$ in a fixed positive compact interval, (C6) gives
\[
J_n(x)=\frac{(x/2)^n}{n!}\bigl(1+O(n^{-1})\bigr).
\]
In the finite sum of (C7), divide by $(n-1)!$. Its first two terms are $1+x^2/[4(n-1)]$. The remaining terms are $O(n^{-2})$ uniformly in that interval. Indeed, with $C$ bounding $x^2/4$, the terms with $2\le j\le n/2$ sum to at most $\sum_{j\ge2}(2C/n)^j/j!=O(n^{-2})$. For $j>n/2$, the factorial ratio $(n-j-1)!/(n-1)!$ is at most $1$, and the bound $\sum_{j>n/2}C^j/j!$ is smaller than every inverse power of $n$. The two remaining terms of (C7), relative to $(n-1)!(2/x)^n$, are bounded by a constant times
\[
\frac{C_1^n(1+\log(n+1))}{n!(n-1)!}.
\]
For the infinite sum this follows from $n!/(n+j)!\le1$, the factorial $j!$, and $|\psi(j+1)|+|\psi(n+j+1)|\le C_2[1+\log(n+1)+j]$. The logarithmic term is covered by the same bound. Thus
\[
Y_n(x)=-\frac{(n-1)!}{\pi}(2/x)^n
\left(1+\frac{x^2}{4(n-1)}+O(n^{-2})\right).
\tag{C8}
\]
The $J_n/Y_n$ ratio is factorially small. Taking the quotient at $x=t\beta$ and $x=t\alpha$ in the Hankel ratio consequently yields, uniformly for $t$ in a fixed positive compact interval,
\[
\tau_n(t)=(\alpha/\beta)^n\left(1+\frac{t^2(\beta^2-\alpha^2)}{4n}+O(n^{-2})\right)
+i\,o\bigl((\alpha/\beta)^n n^{-N}\bigr)
\tag{C9}
\]
for every fixed $N$. In particular, for the fixed positive $\varepsilon$ already chosen,
\[
A_n=(\alpha/\beta)^n
\left(-\frac{\varepsilon(\beta^2-\alpha^2)}n+O(n^{-2})\right).
\tag{C10}
\]
This gives (C2) for all sufficiently large $n$. Equations (C4)--(C5) and a minimum over the finitely many remaining orders give it for every order, including negative orders by (C1). The constants may deteriorate as $\varepsilon\downarrow0$.

# lemma lem:cylinder-real-shape-equation

## statement

Let $P=p|_{r=b}-T_0(p|_{r=a})$. There are real functions $h_a(\theta,\phi)$ and $h_b(\theta,\phi)$, with only longitudinal Fourier modes $\pm m$ and entire $2\pi$-periodic dependence on the complexified variable $\theta$, satisfying the exact first-variation trace equations for the illumination $q_t=q_0+t(p-q_0)$ and the two radial graph boundaries $r=a+th_a$, $r=b+th_b$. Equivalently, there is a common outgoing first scattered variation $w_1$, containing only longitudinal modes $0$ and $2m$, such that
\[
p+w_1=-e^{im\phi}\gamma_a h_a\quad(r=a),\qquad
p+w_1=-e^{im\phi}\gamma_b h_b\quad(r=b).
\tag{C11}
\]
The boundary value $-q_0$ in $\partial_tq_t$ vanishes on both reference surfaces, so (C11) is the full first shape boundary equation.

## proof

Write $h_a=h(\theta)e^{im\phi}+\overline{h(\theta)}e^{-im\phi}$ on real angles. After solving the inner trace equation for $w_1$, the outer one becomes
\[
P-T(\gamma_ae^{im\phi}h_a)=-\gamma_be^{im\phi}h_b.
\]
Dividing by $e^{im\phi}$, its being real is equivalent, by its two longitudinal coefficients, to
\[
(T_{2m}-\overline T_0)(\gamma_a h)=-\overline P.
\tag{C12}
\]
This also follows by directly comparing the coefficients of $e^{im\phi}$ and $e^{-im\phi}$, so no independent reality equation has been discarded.

The Fourier expansion of the plane wave is
\[
p(r,\theta)=\sum_{\ell\in\mathbb Z}i^\ell J_\ell(kr)e^{i\ell\theta}.
\tag{C13}
\]
For specificity this identity follows by multiplying the two exponential series in $\exp[(ikr/2)(e^{i\theta}+e^{-i\theta})]$ and collecting Fourier coefficients; thus it needs no additional external theorem. Formula (C6) gives a bound $C C_0^{|\ell|}/|\ell|!$ for the coefficients of each fixed-radius trace. The multipliers $\tau_{0,\ell}$ are bounded, as follows from (C9) and finitely many remaining orders. The same factorial bound therefore holds for $P_\ell$ and for the coefficients of $\overline P$.

Set
\[
h_\ell=-\frac{(\overline P)_\ell}{\gamma_a A_\ell}.
\tag{C14}
\]
Using (C2), these satisfy $|h_\ell|\le C(1+|\ell|)C_3^{|\ell|}/|\ell|!$. The full Fourier series and every derivative converge uniformly in every fixed complex strip $|\operatorname{Im}\theta|\le L$. Hence $h$ has the asserted entire periodic extension and solves (C12) exactly, with no truncation. This defines a real $h_a$ on real angles. The preceding outer identity defines a real $h_b$; its coefficients satisfy the same kind of bound because the transfer multipliers are bounded and $\gamma_b\ne0$.

The common scattered variation is the outgoing separated solution with inner trace $-p-e^{im\phi}\gamma_ah_a$. Its only longitudinal modes are $0$ and $2m$, and its transverse series converges smoothly on compact exterior sets, including the inner boundary. For example the Hankel ratios to a radius $r\ge a$ behave as $(a/r)^{|\ell|}(1+O(|\ell|^{-1}))$ on fixed radial compact sets. Differentiation introduces polynomial factors, which the factorial boundary decay absorbs. At infinity the same series defines the usual transverse outgoing solution in these two propagating modes. This proves (C11).

# theorem thm:cylinder-first-variation

## statement

For the flat product model in Definition def:cylinder-model and every fixed $k>0$ and integer $m\ge1$, sufficiently large $R$ gives an exact real analytic first-order deformation of both concentric model boundaries that preserves equality of their scattered variations while the auxiliary incident field $e^{im\phi}J_0(\kappa_mr)$ is perturbed toward the coefficient-one transverse plane wave $e^{ikr\cos\theta}$. The construction solves every transverse Fourier mode, and the coupled transfer inverse satisfies (C2). This is solely a first-variation theorem for the flat periodic product model: it does not assert a nonlinear family, a three-dimensional Euclidean torus transfer estimate, or either alternative of the original obstacle problem.

## proof

Lemma lem:cylinder-all-multipliers supplies nonvanishing and the required infinite-tail inverse estimate. Lemma lem:cylinder-real-shape-equation constructs the convergent real boundary velocities and their common outgoing first scattered variation. These establish exactly the stated first-order assertion. The ambient manifold, radiation condition and linearization are those in the definition; no substitution for the original terminal assumptions is made.


<!-- Added source artifact: toroidal_hostile_attack.md -->

# Substantive hostile attack on the toroidal continuation bridge

The exact Herglotz seed has passed the actual scoped verifier. The cylindrical first-variation theorem is separately frozen. This document investigates the next implications, including their failures. Author-derived statements here are not silently promoted to independently verified results.

# lemma lem:cylinder-second-variation-equation

## statement

Use the notation of `cylindrical_first_variation.md`. Choose its first-order velocities
\[
h_j(\theta,\phi)=f_j(\theta)e^{im\phi}+\overline{f_j(\theta)}e^{-im\phi},\qquad j=a,b.
\]
For radial graphs $r=j+t h_j+t^2H_j$ and scattered field $t w_1+t^2w_2+O(t^3)$, a necessary second-order zero-longitudinal-sector condition is
\[
\operatorname{Im}T_m(\gamma_a H_{a,0})
=\mathcal R:=\operatorname{Im}(C_b-T_mC_a),
\tag{H1}
\]
where $H_{a,0}$ is real and
\[
C_j=f_j\partial_r A|_j+\overline{f_j}\partial_r B|_j-\frac{\gamma_j}{j}|f_j|^2.
\tag{H2}
\]
Here the first total variation is
\[
V_1=p-q_0+w_1=A(r,\theta)-e^{im\phi}J_0(\kappa_m r)+e^{2im\phi}B(r,\theta),
\]
and $A|_j=-\gamma_j\overline{f_j}$, $B|_j=-\gamma_j f_j$. The radial fields satisfy $(\Delta_{\mathbb R^2}+\kappa_0^2)A=0$ and $(\Delta_{\mathbb R^2}+\kappa_{2m}^2)B=0$ in the annulus; $A$ is a plane wave plus outgoing field, and $B$ is outgoing.

## proof

Taylor expansion at each fixed reference radius gives, with no factorials in the definitions of $H_j,w_2$,
\[
w_2|_j+\gamma_je^{im\phi}H_j+F_j=0,\qquad
F_j=h_j\partial_rV_1|_j+\tfrac12h_j^2\partial_r^2q_0|_j.
\]
Since $J_0(\kappa_mj)=0$, the radial ODE gives $\partial_r^2q_0|_j=-(\gamma_j/j)e^{im\phi}$. The coefficient of $e^{im\phi}$ in $F_j$ is exactly (H2). The derivative of the middle mode $-q_0$ only produces longitudinal modes $0,2m$ after multiplication by $h_j$, so it makes no contribution to (H2). Eliminating $w_2$ with the outgoing transfer from the inner boundary gives
\[
F_b-TF_a-T(\gamma_ae^{im\phi}H_a)=-\gamma_be^{im\phi}H_b.
\]
Taking the imaginary part after multiplication by $e^{-im\phi}$, and then taking its zero longitudinal coefficient, gives (H1). Other longitudinal sectors impose additional equations. Thus (H1) is necessary, not by itself sufficient for the full second variation.

# lemma lem:cylinder-constant-compatibility

## statement

The zeroth meridian Fourier coefficient of the actual forcing $\mathcal R$ in (H1) is exactly zero. Consequently the kernel at the constant meridian mode does not obstruct this second variation.

## proof

For a transverse Helmholtz solution $Z$ at a real effective wavenumber, the radial flux $r\int_0^{2\pi}\operatorname{Im}(\overline Z\partial_r Z)d\theta$ is independent of $r$ in the annulus. This follows by multiplying its PDE by $\overline Z$, taking imaginary parts and integrating over a subannulus. Put
\[
\mathcal F=r\int_0^{2\pi}\operatorname{Im}(\overline A\partial_r A+\overline B\partial_r B)d\theta.
\]
Each summand is constant in $r$, even though their real wavenumbers differ. The boundary identities and (H2) give
\[
\frac1{2\pi}\int_0^{2\pi}\operatorname{Im}C_jd\theta=-\frac{\mathcal F}{2\pi j\gamma_j}.
\tag{H3}
\]
The remaining term in (H2) is real. At meridian order zero, the transfer $T_m$ is the real number $\tau=Y_0(\beta)/Y_0(\alpha)$. The Wronskian at the two zeros of $J_0$ gives
\[
a\gamma_a=-\frac2{\pi Y_0(\alpha)},\qquad b\gamma_b=-\frac2{\pi Y_0(\beta)},\qquad
\frac1{b\gamma_b}=\frac{\tau}{a\gamma_a}.
\]
Substituting (H3) in $\operatorname{Im}(C_{b,0}-\tau C_{a,0})$ proves the assertion. This argument uses the actual plane-forced first variation, not an arbitrary replacement forcing.

# proposition prop:analytic-range-counterexample

## statement

In the same cylindrical model, there is a real entire periodic, zero-mean function $F(\theta)$ for which
\[
\operatorname{Im}T_m h=F
\tag{H4}
\]
has no real distributional periodic solution $h$. Here $\operatorname{Im}T_m h$ means the imaginary part of the output for real input; equivalently it is the real operator $(T_m-\overline T_m)/(2i)$. In particular, analyticity of the second-order forcing together with its constant compatibility condition is insufficient to solve (H1).

## proof

The integer-order Bessel series, with their normalization and remainder proof in Lemma lem:cylinder-all-multipliers, give for $n\to\infty$
\[
\sigma_n:=\operatorname{Im}\frac{H_n^{(1)}(\kappa_mb)}{H_n^{(1)}(\kappa_ma)}
=\frac{\pi}{n!(n-1)!}\left(\frac{\kappa_m^2ab}{4}\right)^n(1+O(n^{-1})).
\tag{H5}
\]
Indeed the numerator of its imaginary part is
\[
\frac1{\pi n}\bigl((b/a)^n-(a/b)^n\bigr)(1+O(n^{-1})),
\]
and the denominator is $[(n-1)!/\pi]^2(2/(\kappa_ma))^{2n}(1+O(n^{-1}))$. This proves (H5). At order zero $\sigma_0=0$; at every positive order it is positive by the radial ground-state argument already given.

Let $F=e^{\cos\theta}-(2\pi)^{-1}\int_0^{2\pi}e^{\cos s}ds$. Multiplying the convergent series of $\exp(e^{i\theta}/2)$ and $\exp(e^{-i\theta}/2)$ gives for every $n\ge1$
\[
F_n=\sum_{j=0}^\infty\frac{(1/2)^{n+2j}}{j!(n+j)!}\ge\frac{(1/2)^n}{n!}>0.
\]
The function is real on real $\theta$, entire and periodic, and has zero mean. Any solution of (H4) would satisfy $h_n=F_n/\sigma_n$. Formula (H5) forces
\[
|h_n|\ge c\,(n-1)!\left(\frac{2}{\kappa_m^2ab}\right)^n
\]
for all large $n$. These coefficients grow faster than every polynomial, whereas the Fourier coefficients of a distribution on the circle have polynomial growth (apply its finite-order continuity bound to $e^{-in\theta}$). Thus no such real distribution exists. The same coefficient obstruction applies to complex distributions if the left side is explicitly interpreted as the complex-linear operator $(T_m-\overline T_m)/(2i)$.

This is a counterexample to the universal range implication. It does not say that the actual special function $\mathcal R$ of (H1) equals this $F$, or that $\mathcal R$ lies outside the range. Testing its exact high-order coefficients remains necessary.

# lemma lem:local-torus-reduction

## statement

For an actual axisymmetric Euclidean geometry, the longitudinal Fourier mode $e^{ij\phi}u_j(\rho,z)$ satisfies
\[
\left(\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2+k^2-j^2/\rho^2\right)u_j=0.
\]
Putting $s=\rho-R$ and $u_j=\rho^{-1/2}v_j$ transforms this, exactly, into
\[
\left(\partial_s^2+\partial_z^2+k^2+\frac{1/4-j^2}{(R+s)^2}\right)v_j=0.
\tag{H6}
\]
On any fixed bounded tube in $s,z$, the difference between the $2m$ and zero potentials is $-4m^2R^{-2}+O(R^{-3})$. Common first-derivative curvature is absent after this conjugation.

## proof

Differentiate $\rho^{-1/2}v$ twice and collect terms. The coefficient of $\partial_\rho v$ cancels, and the remaining additional zeroth-order coefficient is $1/(4\rho^2)$. Expanding $(R+s)^{-2}$ on bounded $s$ proves the local estimate. This exact cancellation repairs the overly crude thought that an unavoidable local $O(R^{-1})$ drift automatically dominates the potential splitting. It gives no global exterior transfer estimate: the true half-plane reaches the axis $s=-R$, and its outgoing Green function includes distant parts of the torus.

# lemma lem:diametric-green-term

## statement

Fix a smooth even cutoff $\chi(t)$ supported in $(-\delta,\delta)$ with $0<\delta<\pi$ and equal to one near zero. For the outgoing three-dimensional fundamental solution $\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)$, take $x=(R,0,0)$ and $y(\phi)=(R\cos\phi,R\sin\phi,0)$. Define the explicitly localized difference of even azimuthal modes
\[
K_R=R\int_0^{2\pi}\chi(\phi-\pi)\,[\cos(2m\phi)-1],\Phi_k(x,y(\phi))d\phi.
\]
Then
\[
K_R=-\frac{m^2}{\sqrt\pi}\,(kR)^{-3/2}
e^{i(2kR-3\pi/4)}+O(R^{-5/2}).
\tag{H7}
\]
This is a nonzero distant contribution larger in magnitude than $R^{-2}$. It is a claim about the displayed Green integral, not about the complete Dirichlet transfer or its inverse.

## proof

Write $t=\phi-\pi$. The distance is $2R\cos(t/2)$, and the integral becomes
\[
\frac1{8\pi}\int\chi(t)\frac{\cos(2mt)-1}{\cos(t/2)}e^{i2kR\cos(t/2)}dt.
\]
Its amplitude is $-m^2t^2/(4\pi)+O(t^4)$. Make the smooth odd change $y=4\sin(t/4)$ on the support. The phase is exactly $2kR-(kR/4)y^2$, and the transformed compactly supported smooth even amplitude $b(y)$ satisfies $b(y)=-m^2y^2/(4\pi)+O(y^4)$.

For such an amplitude and $\lambda>0$, elementary Gaussian integration gives
\[
\int b(y)e^{-i\lambda y^2}dy
=\sqrt\pi e^{-i\pi/4}\lambda^{-1/2}
\left[b(0)-\frac{i}{4\lambda}b''(0)+O(\lambda^{-2})\right].
\]
One direct remainder proof is to Fourier-invert $b$, use the regularized Gaussian integral
$\int e^{-i\lambda y^2+i\xi y}dy=\sqrt\pi e^{-i\pi/4}\lambda^{-1/2}e^{i\xi^2/(4\lambda)}$, and expand the last exponential through its linear term. The remainder is bounded by $C\lambda^{-2}\int(1+|\xi|^4)|\widehat b(\xi)|d\xi$, which is finite. The Gaussian identity follows from completing the square with a positive Gaussian damping and then letting the damping decrease to zero. Thus no retrieved stationary-phase theorem is needed as an unexamined dependency.

Here $b(0)=0$, $b''(0)=-m^2/(2\pi)$ and $\lambda=kR/4$. Substitution gives precisely (H7), including its phase and constant.

The factor $R$ is the circle's source arclength weight. The cutoff stays away from the local source singularity. Consequently the calculation is an explicit part of the actual Euclidean outgoing Green kernel that a global cylindrical approximation must handle. It does not preclude cancellation with other contributions in a derived boundary operator; such cancellation must be proved, not assumed.

# What the hostile attack establishes and what remains

1. The scalar mean compatibility at second order is automatic by an exact flux identity. It does not refute the continuation mechanism.
2. Entire analyticity and that compatibility are jointly insufficient for the remaining zero-sector range. The counterexample above has no distributional preimage. The actual plane-forced $\mathcal R$ needs a special cancellation or a proof that the required Fourier ratios have controlled growth; neither has been proved.
3. The local toroidal operator admits a favorable exact conjugation, so a crude local curvature objection is not decisive. The global outgoing problem nevertheless contains the explicit diametric term (H7). A direct perturbation argument based only on the local $R^{-2}$ potential difference does not control it.
4. The actual first-order equation remains
\[
(T_{2m}^{\mathrm{torus}}-\overline T_0^{\mathrm{torus}})(a_{\mathrm{seed}}h_m)=-\overline{(p_b-T_0^{\mathrm{torus}}p_a)}.
\]
The full cylindrical theorem does not prove this equation solvable on either explicit finite-$R$ seed surface. Even such solvability would precede the nonlinear range problem and continuation all the way to $t=1$.

These are precise investigated barriers, rather than a terminal impossibility theorem. The original alternative A/B remains unresolved.


# theorem thm:original-fixed-incidence-target

## statement

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.


## proof

No complete universal uniqueness proof or exact admissible counterexample has been obtained. The verified spectral, phase-winding, visible-contact and component-bounded fiber restrictions still permit two isolated equal-data obstacles. The verified finite-real-source obstruction cannot be passed to infinite expansions, as the physical ball limit shows. The exact verified Herglotz toroidal pair has the wrong illumination. Its verified cylindrical first variation and full second-order/Green audit leave the actual Euclidean torus transfer range and nonlinear continuation to the coefficient-one plane wave unresolved. These are the explicit first construction obligations in consolidated/ASSESSMENT.md. The annular prescribed plane-forcing calculation remains assigned separately under the objective, with no unprovided outcome assumed. Neither alternative A nor B is claimed.
