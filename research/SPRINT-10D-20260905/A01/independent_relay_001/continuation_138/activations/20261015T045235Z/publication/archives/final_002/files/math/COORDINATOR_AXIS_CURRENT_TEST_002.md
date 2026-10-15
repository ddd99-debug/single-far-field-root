# Actual axial-current route for testing; no asserted sign

Status: AUTHOR_RESEARCH / exploratory reduction, not a new exclusion theorem.

Use the exact F_A and G_A of AXIAL_ENTIRE_FUNCTION_001.md. Let z=1/t, f_A(t)=exp(it)F_A(z), and J_A(t)=Im(conjugate(f_A) f_A'). Direct differentiation, retaining the outgoing phase, gives

    J_A(t)=|F_A(z)|^2-z^2 Im(conjugate(F_A(z)) F_A'(z)).

Since F_A(z)=(1-Az)G_A(z), with a real factor on the real axis, this becomes the everywhere-defined identity

    J_A(t)=(1-Az)^2 H_A(z),
    H_A(z)=|G_A(z)|^2-z^2 Im(conjugate(G_A(z)) G_A'(z)).

No division by F_A or G_A is needed. A sufficient, currently unproved, all-A statement is H_A(z)<0 for every real z>1/A. It implies f_A(t) is nonzero on 0<t<A and therefore excludes the positive-axis tip of an enclosing wall. This is stronger than necessary and must be tested for the actual coefficients; it is not a premise. At a nonzero G_A value it is equivalent to Im(G_A'/G_A)>1/z^2. At a zero of G_A the undivided H_A is exactly zero, so a logarithmic derivative inequality must not silently remove that case.

If the outer axial zero is simple, the established outer-wall curvature identity gives Im(G_A'(1/A)/G_A(1/A))=A^2. That is only a boundary equality, not monotonicity or an interior strict sign. Outer critical points require the undivided identity and are not removed.

The all-frequency positivity of an angularly averaged phase current does not prove this axial sign. The small-A countertest in AXIAL_CURRENT_COUNTERTEST_001.md is consistent with negative north-axis current, but is not an all-A result. Stability/Hermite-Biehler properties of G_A, or absence of real zeros of G_A, are likewise unproved; naming such a function class does not establish it.

This test is a possible narrower attack on the full stream-sign gap after the helper's complete average calculation. It retains all modes and the original plane-wave field. Its output must be an actual coefficient estimate or exact countertest, not another equivalent criterion counted as progress.
