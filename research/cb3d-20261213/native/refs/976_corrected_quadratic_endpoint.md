# Quadratic approach of both physical errors at an exact inner-wall endpoint

## Statement

Fix a smooth outer sound-soft body \(D\) with connected full wall \(\Gamma\), the original \(k>0,d\in S^2,p=e^{ikd\cdot x}\), and its two true exterior-side conormals \(G\). Let \(a\mapsto C_a\Subset D\), \(a\) in an open neighborhood of \(0\in\mathbb R^l\), \(l\ge1\), be a smooth family of original smooth strictly nested inner solids. Assume the full Dirichlet eigenspace of \(D\setminus\bar C_a\) at precisely \(k^2\) has constant dimension \(m\) on this neighborhood. In the case of common rotation symmetry and axial incidence this dimension and every space below may instead refer to the invariant sector. Require the chart to be immersed as a family of inner surfaces at zero: for any nonzero parameter velocity \(v\), the corresponding material-out inner normal velocity \(h_v\) is not identically zero.

Let \({\cal N}_a\subset L^2(\Gamma;\mathbb R)\) be the space of the outer conormals of those real shell eigenfunctions, and \(\Pi_a\) its orthogonal projection. For one fixed sufficiently large finite \(\eta\), use the smooth-wall Robin-to-trace operator \(R_{\eta,a}\) and the two-phase Gram \(K(a)=G^*R_{\eta,a}G\). Shrink the shape neighborhood if necessary. Define also \(L(a)=G^*(I-\Pi_a)G\), the parameter-free squared conormal mismatch.

If the two true complete far fields agree for \(C_0,D\), there are \(r,c,C>0\) with
\[
   c|a|^2 I\ \preceq K(a)\ \preceq C|a|^2 I,\qquad
   c|a|^2 I\ \preceq L(a)\ \preceq C|a|^2 I,\qquad |a|\le r.            \tag{1}
\]
In particular both principal errors have exactly the same order at any such endpoint of a compactly controlled fixed-dimensional immersed chart. A nonzero inner shape velocity makes the conditional directional Hessian of either Gram positive definite in the two actual phase variables. If only one nonzero quadrature \(e\) fits at \(C_0\), the same two-sided quadratic estimates hold for the scalar \(e^T K(a)e\) and \(e^TL(a)e\), with constants permitted to depend on \(e\). No conclusion about the smaller *moving* principal axis is required in this last case.

Suppose a compact parameter set lies in immersed constant-multiplicity charts of this kind at all its full matches, with uniform positive wall gap and with one fixed \(\eta\) in the positive invertible regime across the family. Then a sequence of its positive Gram matrices whose traces tend to zero cannot have unbounded condition numbers. Along a differentiable fixed-outer trace-matching program approaching an interior true endpoint in a single such chart, a target \(K(t)=(1-t)K_1\), \(K_1>0\), forces \(|a(t)-a_*|\asymp\sqrt{1-t}\). A bounded parameter speed all the way to \(t=1\) is incompatible with that exact linear target schedule. The same bounded-speed obstruction holds in any smooth joint inner/outer parameter chart where the Gram is positive semidefinite on an open neighborhood of a full match. A time change \(t=1-(1-s)^2\) prescribes a different schedule, \(K=(1-s)^2K_1\).

## Proof

We use the [constant Robin criterion on the true wall](2026-12-03-constant-robin-positive-gram-on-the-actual-smooth-outer-wall.md). For large finite \(\eta\), \(R_{\eta,0}\ge0\), is compact selfadjoint and has kernel \({\cal N}_0\). At fixed outer wall the constant-multiplicity hypothesis keeps the shell negative count and \(m\) unchanged locally. Invertibility and negative index of the Robin form at that same \(\eta\) persist by pullback and the bounded inverse theorem. The criterion therefore gives \(R_{\eta,a}\ge0\), \(\ker R_{\eta,a}={\cal N}_a\) throughout a neighborhood. The physical conormal matrix \(G\) is fixed.

An isolated contour spectral projection of the Dirichlet Laplacian on the smoothly pulled-back shells supplies a smooth frame \(w_{j,a}\) for the full real eigenspace at \(k^2\), since its multiplicity remains constant. On a collar of the fixed outer wall the eigenfunctions solve the same elliptic equation with zero Dirichlet data. Boundary regularity there gives smooth parameter dependence of \(q_{j,a}=\partial_\nu w_{j,a}|_\Gamma\) in \(L^2(\Gamma)\) and every fixed smooth norm. They are independent: a shell eigenfunction with zero conormal on \(\Gamma\) has zero Cauchy data and is zero on the connected shell. The finite Gram formula for the projection onto their span shows that \(a\mapsto\Pi_a\) is smooth in norm. The ordinary Robin solve and trace \(R_{\eta,a}\) also vary smoothly in operator norm \(L^2(\Gamma)\to L^2(\Gamma)\), by a pullback equal to the identity near \(\Gamma\).

Fix a unit real phase vector \(e\) that fits at zero and let \(g=Ge\). Then \(g\ne0\) and \(g\in{\cal N}_0\). Define \(r_e(a)=(I-\Pi_a)g\). Since \(\Pi_0\Pi'_0[v]\Pi_0=0\) by differentiating orthogonal projection, \(r'_e(0)[v]\in{\cal N}_0^\perp\). We claim
\[
                            r'_e(0)[v]\ne0\qquad (v\ne0).                  \tag{2}
\]
Lift \(\Pi_a g\) uniquely to the shell eigenfunction \(u_a\) having precisely that conormal on \(\Gamma\). This lift depends smoothly on \(a\) by the same finite Gram inverse in the chosen frame. At zero it is the fitted nonzero real eigenfunction. If \(r'_e(0)[v]=0\), the Eulerian derivative \(\dot u\) has zero Dirichlet and zero Neumann data on the fixed outer wall and solves \((\Delta+k^2)\dot u=0\) in the original shell. The right side is zero because the eigenvalue was kept exactly fixed. Boundary Cauchy uniqueness implies \(\dot u=0\) there. On the initial inner wall its trace satisfies
\[
                         \dot u=-h_v\,\partial_{\nu_C}u_0.
\]
Since \(h_v\not\equiv0\) and is continuous, it is nonzero on an open patch. The true eigenfunction \(u_0\) would then have zero Cauchy data on that patch, hence vanish throughout the shell, contradicting \(g\ne0\). This proves (2). The proof also applies to a nonzero velocity on any one smooth path, without a finite-dimensional chart.

Since \(R_{\eta,a}\) annihilates the range of \(\Pi_a\), exactly
\[
              e^TK(a)e=\langle r_e(a),R_{\eta,a}r_e(a)\rangle,\qquad
              e^TL(a)e=\|r_e(a)\|^2 .
\]
At a fully matched pair all phases fit at zero. Taylor expansion for \(a=\rho v,\ |v|=1\), gives the leading coefficients
\[
  \rho^{-2}e^TK(\rho v)e
        \longrightarrow\langle r'_e(0)[v],R_{\eta,0}r'_e(0)[v]\rangle,
  \qquad
  \rho^{-2}e^TL(\rho v)e\longrightarrow\|r'_e(0)[v]\|^2 .                \tag{3}
\]
These limits are uniform in \(|v|=|e|=1\), by smooth norm dependence in the finite shape dimension and linearity in \(e\). Both are positive for each such \((v,e)\): use (2) and strict positivity of the quadratic form of \(R_{\eta,0}\) on each individual nonzero vector of \({\cal N}_0^\perp\). No uniform spectral lower bound for that compact operator on the full infinite-dimensional complement is used. Compactness of the two unit spheres makes the minima of the coefficients strictly positive. Their maxima are finite as well, proving (1). For a single fixed fitted \(e\) the same proof takes the extrema only over \(|v|=1\).

For a compact-family sequence with vanishing positive trace and unbounded condition number, extract a convergent parameter subsequence. Positivity and continuity give a true zero at its limit, and its immersed local chart now contradicts the unbounded condition number by (1). Applying (1) to the linear schedule gives its square-root displacement. A uniformly bounded speed along a path converging to \(a_*\) would instead give \(|a(t)-a_*|\le{\rm const}\,(1-t)\). This excludes the asserted schedule. More generally, in the stated smooth joint chart let \(f(x)=\operatorname{tr}K(x)\). The nonnegative function has an interior minimum of zero at the full match, so \(Df(x_*)=0\) and \(f(x)=O(|x-x_*|^2)\). A path with all parameter speeds bounded and endpoint \(x_*\) would give \(f(x(t))=O((1-t)^2)\). This contradicts \(f(x(t))=(1-t)\operatorname{tr}K_1\) for positive definite \(K_1\). The displayed time change only changes the prescribed target. It supplies no path realizing it. The fixed-outer lower bound does not extend automatically to joint parameters: translating both bodies of a fully matched pair by the same vector preserves equality by translation covariance for the fixed plane.

The theorem gives a terminal restriction on genuine two-phase designs with a fixed outer wall. It neither supplies a fully matching base geometry nor bounds the condition number for shape spaces of increasing dimension.
