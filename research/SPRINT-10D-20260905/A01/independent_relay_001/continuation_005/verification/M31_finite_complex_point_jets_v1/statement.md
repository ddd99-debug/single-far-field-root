Fix the original \(k>0\) and unit vector \(d\in\mathbb R^3\);
write \(z=d\cdot x\). Let \(a_1,\ldots,a_N\in\mathbb C^3\)
be finitely many distinct points. The dot product in all
complex squared-distance formulas is complex bilinear.
Let \(\Omega\subset\mathbb R^3\) be connected and open, and
suppose it contains \(\{x:|x|>R_0\}\) for some \(R_0\).
For each center assume a nonvanishing complex-valued
real analytic function \(r_j\) on \(\Omega\) such that
\[
 r_j(x)^2=Q_j(x):=(x-a_j)\cdot(x-a_j),\qquad
 r_j(R\theta)=R-\theta\cdot a_j+O(R^{-1})
 \quad(R\to\infty,\ \theta\in S^2).
 \tag{1.1}
\]
The expansion is uniform in \(\theta\). Equivalently, the
root has the positive, outgoing determination near infinity.
We assume that this determination is single-valued,
nonzero, and analytic on the stated \(\Omega\). Existence
of such branches on every conceivable domain is not claimed.

For finite multiindex sets and arbitrary complex constants
\(c_{j,\alpha}\), define
\[
 U(x)=e^{ikz}+
       \sum_{j=1}^N\sum_\alpha c_{j,\alpha}
          \partial_x^\alpha\!\left(\frac{e^{ikr_j(x)}}{r_j(x)}\right).
 \tag{1.2}
\]

**Theorem.** The exact field (1.2) has no nonempty embedded
\(C^1\) two-dimensional zero patch contained in \(\Omega\).
In particular it has no entire nonempty compact smooth
zero boundary contained in this branch domain.

This includes real and nonreal centers, any finite derivative
orders, and mixed configurations. The coefficient of the
fixed incident plane is exactly one. Each scattered term
solves Helmholtz and is outgoing on the stated domain.
A constant \(1/(4\pi)\) can be absorbed into the coefficients.

For the proof we establish the slightly wider explicit class
\[
 U=e^{ikz}+\sum_{j=1}^N A_j(x)e^{ikr_j(x)},\qquad
 A_j\in\mathbb C[x-a_j,r_j,r_j^{-1}],\qquad
 A_j(x)=O(|x|^{-1})\ \hbox{uniformly at infinity}.
 \tag{1.3}
\]
The membership means a fixed finite Laurent expression,
evaluated on the specified branch; it is not an arbitrary
algebraic amplitude supplied by an unspecified specialization.
For real centers this same expression, evaluated at the
positive real distance, is analytic on all
\(\mathbb R^3\setminus\{a_j\}\). No Helmholtz assumption is
needed for the auxiliary class (1.3).

If the branch cuts and real branch-zero loci are hidden
strictly inside an obstacle, so that its boundary and
exterior lie in such an \(\Omega\), the theorem prevents
(1.2) from satisfying the whole-boundary sound-soft
condition. This is an exclusion of an exact finite
representation. It does not cover infinite expansions,
continuous source densities, or arbitrary physical
scattered fields. It does not settle the original
inverse-obstacle uniqueness goal.

Independently verify the complete fourteen-section theorem for arbitrary finite real or complex centers and finite-order point jets on the exact connected outgoing branch domain specified in Section 1. Verify the wider explicit own-center Laurent-amplitude class with uniform decay as stated. Do not weaken the conclusion to Nash surfaces, generic centers or generic phase fibers. No original full inverse-obstacle uniqueness conclusion is asserted.