# Scope and dependency boundary

This is a complete proof of a **scoped necessary-condition and local-uniqueness theorem**, not a resolution of alternatives A or B in the immutable fixed-incidence problem. No simplicity, nesting, size, or topology assumption is added to the necessary-condition part. The final bracketing corollary explicitly has an additional volume hypothesis. No novelty claim is made.

All spaces and eigenfunctions below are real unless complex values are specified. Smooth boundary has its standard domain meaning: locally the open set lies on one side of a smooth graph. In particular, an admissible open set is the interior of its closure. Obstacle and boundary components need not be connected.

# proposition prop:standard_dependencies

## statement

We use the following standard facts in precisely these forms.

1. **Exterior Helmholtz facts.** If (v) solves ((\Delta+k^2)v=0), (k>0), outside a ball in (\mathbb R^3) and satisfies the outgoing Sommerfeld condition, it has the uniform expansion
   \[
   v(r\omega)=\frac{e^{ikr}}r A(\omega)+O(r^{-2}).
   \]
   If (A=0), (v=0) outside the ball. A Helmholtz solution vanishing on a nonempty open subset of a connected open set vanishes throughout that set. A physical Dirichlet solution at a smooth obstacle is smooth up to its boundary locally, on the exterior side.

2. **Variational Dirichlet spectrum.** For any nonempty bounded open (V\subset\mathbb R^3), define (H^1_0(V)) as the closure of (C_c^\infty(V)) in (H^1(V)). The quadratic form (q(f)=\int_V|\nabla f|^2) has discrete positive eigenvalues (\lambda_1(V)\leq\lambda_2(V)\leq\cdots), repeated with their real multiplicities, and the minmax characterization. On connected (V), the first eigenvalue is simple and has a strictly positive interior eigenfunction.

3. **Krahn--Szego inequality.** For every bounded nonempty open (V\subset\mathbb R^N),
   \[
   \lambda_2(V)\geq\lambda_1(B)\left(\frac{2}{|V|}\right)^{2/N},
   \]
   where (B) is a ball of unit (N)-volume. Equality holds exactly for a disjoint union of two equal balls, up to a set of capacity zero. Here capacity zero means zero Sobolev (H^1) capacity. We use only the inequality.

The reference for fact 3 is **Lorenzo Brasco and Aldo Pratelli, Sharp stability of some spectral inequalities**, `paper_id=BrascoPratelli_SharpStabilitySpectral`, `theorem_id=Corollary 3.2`, `arXiv_id=not established/not used`, DOI `10.1007/s00039-012-0148-9`. The author-deposited paper is at <https://cvgmt.sns.it/media/doc/paper/1034/brascopratelli_SI_revised.pdf>. Its Section 2 defines its eigenvalues by the same (H^1_0) minmax construction; its Section 3, Lemma 3.1 and Corollary 3.2 give the proof using positive and negative supports and the Faber--Krahn inequality. In particular, it does not require a smooth boundary for (V).

## proof

We recall why the standard analytic and spectral facts have the scope asserted here. The outgoing Green representation on a sphere gives the stated far-field expansion. Projection onto a spherical harmonic of degree (\ell) gives a radial solution proportional to the outgoing spherical Hankel function (h_\ell^{(1)}(kr)). Its leading coefficient is the same projection of (A), multiplied by a nonzero constant. If (A=0), all projections vanish, so completeness of spherical harmonics gives (v=0). Unique continuation can be seen through the harmonic lift (v(x)e^{kt}) in four variables: it is harmonic, hence real analytic, and the identity theorem applies on each connected domain. For a complex (v), apply this to both real components. Smoothness to a smooth Dirichlet boundary is the standard local boundary regularity theorem for uniformly elliptic equations with smooth coefficients and smooth Dirichlet data, here constant coefficients and zero data. It applies component by component and locally, without a connected-boundary hypothesis.

For fact 2, extend (H^1_0(V)) functions by zero into a larger ball. The Poincare inequality and compactness of the ball's Sobolev embedding give compactness and positivity for the Dirichlet form on (V). The compact self-adjoint spectral theorem gives the eigenvalues and minmax principle. A first minimizer can be replaced by its absolute value, which is again a minimizer and a weak eigenfunction. Interior elliptic regularity and the strong minimum principle make this nonnegative minimizer strictly positive on connected (V): its Laplacian is (-\lambda_1 f\leq0). Any other first eigenfunction also has an absolute value which is a strictly positive interior minimizer. Consequently that eigenfunction cannot change sign. Two independent first eigenfunctions would give a nonzero first eigenfunction orthogonal to a positive one; it would have to change sign, a contradiction. This proves simplicity without a boundary regularity assumption on (V).

Fact 3 is used as the cited theorem with its full statement above. Its proof and its (H^1_0) definitions have been checked in the local copy of the author-deposited source. Specializing it to (N=3), and using (\lambda_1(B_R)=\pi^2/R^2), gives
\[
\lambda_2(V)\geq \pi^2\left(\frac{8\pi}{3|V|}\right)^{2/3}. \tag{1}
\]
The ball formula follows, for example, from the positive Dirichlet eigenfunction (\sin(\pi r/R)/r), extended regularly at (r=0). A positive eigenfunction must correspond to the first eigenvalue by orthogonality to the positive ground state.

# lemma lem:independent_real_components

## statement

Let (D) be admissible, let (G=\mathbb R^3\setminus\overline D) be connected, and let
\[
U(x)=e^{ikx\cdot d}+u^s(x)
\]
be its physical field at the prescribed (k>0,d\in S^2), with incident coefficient one. On every nonempty open subset (V\subset G), the two real functions (\Re U\) and (\Im U\) are linearly independent.

## proof

Suppose (a\Re U+b\Im U=0) on (V), where (a,b\in\mathbb R). This real Helmholtz solution vanishes throughout (G) by unique continuation. For all sufficiently large (t>0), (td\in G). The uniform scattered-field estimate gives
\[
a\cos(kt)+b\sin(kt)=O(t^{-1}).
\]
Taking (t=2\pi n/k\to\infty) gives (a=0), and taking (t=(2\pi n+\pi/2)/k\to\infty) gives (b=0). The lemma follows. This proof uses the actual prescribed plane wave; it does not select a phase or replace the incidence by an arbitrary eigenfunction.

# lemma lem:lipschitz_cutoff

## statement

Let (V\subset\mathbb R^3) be bounded and open, with no boundary regularity assumption. Suppose a function (w) is Lipschitz on a neighborhood of (\overline V), and (w=0) on (\partial V). Then (w|_V\in H^1_0(V)). The assertion also holds for complex (w).

## proof

Let (L) be a Lipschitz constant on a sufficiently large containing ball, or a uniform local constant there. Such a uniform constant suffices for the following estimate near the boundary. For (x\in V), comparison with a nearest boundary point gives
\[
|w(x)|\leq L\,\operatorname{dist}(x,\partial V)
\]
whenever that distance is sufficiently small. Choose a Lipschitz cutoff (\eta_\varepsilon) which is zero when the distance to (V^c) is at most (\varepsilon), one when that distance is at least (2\varepsilon), and has gradient at most (2/\varepsilon). The function (w\eta_\varepsilon) has compact support in (V), is in (H^1(V)), and can be approximated by (C_c^\infty(V)) functions by zero extension and mollification with sufficiently small radius. Thus it belongs to (H^1_0(V)).

The difference (w-w\eta_\varepsilon) is supported in
\[
V_\varepsilon=\{x\in V:\operatorname{dist}(x,V^c)<2\varepsilon\}.
\]
These sets decrease to the empty set as (\varepsilon\downarrow0); their volumes tend to zero because (V) is bounded. The (L^2) norm of the difference tends to zero. Its weak gradient is
\[
(1-\eta_\varepsilon)\nabla w-w\nabla\eta_\varepsilon.
\]
The first term tends to zero in (L^2) by absolute continuity of the integral. The second is bounded in absolute value by (4L\) on (V_\varepsilon), so it also tends to zero in (L^2). Since (H^1_0(V)) is closed, the conclusion follows. Treat the two real components separately if needed.

# lemma lem:filled_disagreement

## statement

Let (D_1,D_2\) be any admissible obstacles and set (G_j=\mathbb R^3\setminus\overline{D_j}). Let (E) be the unbounded connected component of (G_1\cap G_2), and set
\[
\Omega_j=G_j\setminus\overline E,\qquad j=1,2. \tag{2}
\]
If the two full complex far fields agree for the prescribed plane wave, then:

* (U_1=U_2) in (E);
* the sets (\Omega_j) are bounded open sets, and (U_j) vanishes continuously on their boundaries;
* for every connected component (V) of (\Omega_j), (U_j|_V\in H^1_0(V;\mathbb C)) and
  \[
  \int_V\nabla U_j\cdot\nabla\phi=k^2\int_V U_j\phi
  \quad\text{for all real }\phi\in H^1_0(V);
  \tag{3}
  \]
* if (D_1\ne D_2), at least one (\Omega_j) is nonempty.

## proof

Choose a ball whose interior contains both closed obstacles. Its exterior is contained in (G_1\cap G_2), is connected, and lies in its unique unbounded component (E). The difference (u_1^s-u_2^s=U_1-U_2) has zero far field and is outgoing. Proposition prop:standard_dependencies first makes it zero outside this ball, then unique continuation makes it zero throughout (E). Formula (2) makes (\Omega_j) open and bounded.

We verify the boundary assertion for (j=1). If (y\in\partial\Omega_1), then (y\in\overline{G_1}). If (y\notin G_1), it is on (\partial D_1), where (U_1=0). Otherwise (y\in G_1), and (2) implies (y\in\partial\overline E\subset\partial E). Such a (y) is on (\partial D_2). Indeed, (y\) cannot be in (D_2), which is disjoint from (\overline E); and if (y\in G_2), a small ball in (G_1\cap G_2) containing (y) would meet (E), hence belong to the same connected component (E), contradicting (y\in\partial E). Approach (y) by points of (E). Equality of the fields there, smoothness of (U_1) near (y\in G_1), and the exterior continuity and zero Dirichlet data of (U_2) give (U_1(y)=0). The argument for (j=2) is identical.

On a fixed larger ball, extend (U_j) by zero into (D_j). The extension is locally Lipschitz, including across (\partial D_j). One way to see this is to flatten each smooth boundary patch: the exterior function is smooth to the boundary, its first derivatives are locally bounded, and its boundary value is zero. The zero extension has bounded weak first derivatives and no distributional jump term, so is locally (W^{1,\infty}) and has the Lipschitz representative just described. A finite cover of the compact boundary and the compact remaining region gives uniform local constants on the larger ball. The extension agrees continuously with the original (U_j) on (\overline{G_j}).

If (V) is a connected component of the open set (\Omega_j), then (V) is open and (\partial V\subset\partial\Omega_j). To justify the latter inclusion, a small ball about any point of (\Omega_j) lies in (\Omega_j) and is connected; if it meets (V), it lies in (V). Hence a boundary point of (V) cannot be in (\Omega_j). The zero extension above therefore vanishes on (\partial V). Apply Lemma lem:lipschitz_cutoff to get (U_j|_V\in H^1_0(V;\mathbb C)). The pointwise Helmholtz equation gives (3) first for compactly supported smooth tests. Density in (H^1_0(V)) gives it for every stated test. This establishes the variational Dirichlet equation even if (\partial V) is not Lipschitz.

Finally, smooth domains are regular open: (D_j=\operatorname{int}\overline{D_j}). If neither (D_2\cap G_1) nor (D_1\cap G_2) is nonempty, then (D_2\subset\overline{D_1}) and (D_1\subset\overline{D_2}), so their closures, and then their interiors, agree. Thus if (D_1\ne D_2), after possibly exchanging indices choose (x\in D_2\cap G_1). Since the open set (D_2) is disjoint from (\overline E), such an (x\) belongs to (\Omega_1). This proves nonemptiness.

# theorem thm:scoped_multiplicity_volume_obstruction

## statement

Fix the prescribed (k>0) and (d\in S^2). Let (D_1,D_2\subset\mathbb R^3) be bounded open sets with (C^\infty) boundary and connected exteriors (G_j=\mathbb R^3\setminus\overline{D_j}). Neither the obstacles nor their boundaries are required to be connected. For the same coefficient-one incident plane wave (e^{ikx\cdot d}), suppose their physical sound-soft scattered fields are outgoing and their full complex far-field functions agree, in the same normalization.

Define (E) and (\Omega_j) by (2). For every nonempty connected component (V) of either (\Omega_j), the restrictions of (\Re U_j,\Im U_j) are independent real (H^1_0(V)) eigenfunctions at eigenvalue (k^2). Consequently,
\[
\dim_{\mathbb R}\ker(-\Delta_V-k^2)\geq2,
\qquad \lambda_1(V)<k^2,
\qquad \lambda_3(V)\leq k^2,
\qquad |V|\geq \frac{8\pi^4}{3k^3}. \tag{4}
\]
Each (\Omega_j) has finitely many connected components. If (D_1\ne D_2), at least one such component exists.

In particular, suppose additionally that admissible obstacles (D_-,D_+) satisfy
\[
\overline{D_-}\subset\overline{D_j}\subset\overline{D_+}
\quad(j=1,2),\qquad
|D_+\setminus\overline{D_-}|<\frac{8\pi^4}{3k^3}.
\tag{5}
\]
Then equality of the stated far fields implies (D_1=D_2). The additional bracketing and volume assumptions (5) are part of this last assertion only. The theorem does not establish universal uniqueness without (5), and does not construct a counterexample to it.

## proof

Lemma lem:filled_disagreement provides the variational Dirichlet equation on (V) for both real components of (U_j). They are independent by Lemma lem:independent_real_components, applied to the nonempty open subset (V\subset G_j). This proves the multiplicity claim.

Since (V) is connected, Proposition prop:standard_dependencies supplies a simple first eigenvalue (\lambda_1(V)). It cannot equal (k^2), whose eigenspace has dimension at least two. Since (k^2) is an eigenvalue, (\lambda_1(V)<k^2). Its positive first eigenfunction, together with the two independent (k^2) eigenfunctions, spans a three-dimensional space. Distinct eigenvalues are orthogonal in (L^2(V)), as follows by testing their weak equations against one another. On this three-dimensional space every Rayleigh quotient is at most (k^2). Minmax gives (\lambda_3(V)\leq k^2), so also (\lambda_2(V)\leq k^2).

Apply (1) to this bounded open (V). It yields
\[
k^2\geq\pi^2\left(\frac{8\pi}{3|V|}\right)^{2/3},
\]
which, after raising positive quantities to the power (3/2), is equivalent to the volume bound in (4). This use of Corollary 3.2 of `paper_id=BrascoPratelli_SharpStabilitySpectral` is exactly its (N=3), variational (H^1_0) case; no extra regularity is inferred for (V). Since the disjoint components of the bounded (\Omega_j) each have volume at least the same strictly positive constant, their number is finite (at most (\lfloor3k^3|\Omega_j|/(8\pi^4)\rfloor)). The nonemptiness assertion was proved in Lemma lem:filled_disagreement.

For the final assertion, (G_+=\mathbb R^3\setminus\overline{D_+}) is a connected open subset of (G_1\cap G_2) containing the exterior of a large ball. Therefore (G_+\subset E). Consequently (\Omega_j\subset\overline{D_+}\setminus\overline{D_j}\subset\overline{D_+}\setminus\overline{D_-}). Smooth boundaries have Lebesgue measure zero, so (5) implies
\[
|\Omega_j|\leq|D_+\setminus\overline{D_-}|<\frac{8\pi^4}{3k^3}.
\]
If (D_1\ne D_2), Lemma lem:filled_disagreement gives a nonempty component (V\subset\Omega_j), contradicting (4). Hence (D_1=D_2) under the explicitly additional condition (5). All statements of the scoped theorem are proved.
