# MATH-003 result

```text
TASK_ID = MATH-003-PLANEWAVE-ANNIHILATOR
VERDICT = CHECKPOINT
FINAL_OUTCOME = PLANEWAVE_ANNIHILATOR_ROUTE_REDUCES_TO_FROZEN_WARD_GRAMIAN
NEW_THEOREMS = NONE
NEW_EXPLICIT_COROLLARIES = NONE
FIRST_UNPROVED_IMPLICATION = CO1-ANN-AFFINE-SEPARATOR
RETHLAS_REQUIRED_NEXT = FALSE
TERMINAL_UNIQUENESS_PROVED = FALSE
TERMINAL_COUNTEREXAMPLE_CONSTRUCTED = FALSE
```

## Decisive result

For
\[
D_b=b\cdot\nabla-ik(b\cdot d),
\]
the incident plane wave is annihilated and the exact outgoing far field is
\[
(D_bu)^\infty
=ik\,b\cdot(\widehat x-d)f.
\]
However, \(-D_bu\) is exactly the constant-translation shape derivative.
The positive matrix
\[
\mathcal G_{\rm ann}
=k^2\int_{\mathbb S^2}
(\widehat x-d)(\widehat x-d)^T|f|^2\,dS
\]
is therefore the polarized frozen translation-response Gramian.  Its trace
is only the frozen axial component
\(\operatorname{tr}\mathcal G_{\rm ann}=-2d\cdot P_D\) of the ROUND009
radiation-force cone.

On a regular zero wall, the complete annihilator jet is
\[
D_bu=(b\cdot\nu)q,\qquad
\partial_\nu D_bu
=b_T\cdot\nabla_\Sigma q-H(b\cdot\nu)q-ik(b\cdot d)q.
\]
The imaginary flux retains
\[
(b\cdot\nu)b_T\cdot
\operatorname{Im}(\overline q\nabla_\Sigma q)
-k(b\cdot d)(b\cdot\nu)|q|^2.
\]
After vector summation, an isolated source-free pocket
\(\Sigma=\partial G,\overline G\Subset X_D\) gives the frozen zero
translation Ward balance.  A strictly nested outer zero wall instead has
the positive obstacle axial flux by the exact shell balance.  Neither case
gives a pointwise sign or affine separator.  Convexity signs a real boundary
term whose interior Helmholtz energy is indefinite; it does not yield a
contradiction.

The exact simultaneous trace operator is
\[
B^+q=(V_{\partial D,\partial D}^+q,V_{\Sigma,\partial D}^+q).
\]
On the resonance quotient, \(T\ker V=0\), so resonance does not tune the
cross trace.  Hahn--Banach converts coefficient-one nonmembership into the
existence of a combined incoming adjoint-kernel field with nonzero
anti-incident sample:
\[
\Sigma\text{ is an admissible distinct separated regular candidate surface}
\Longrightarrow
\exists Z^-\in\mathcal Z^-_{\partial D,\Sigma}
\quad Z^{-,\infty}(-d)\ne0.
\]
The word “candidate” does not assume the second zero trace: the conclusion
would exclude it.  This implication is not proved.  A positive full-aperture
quadratic Gramian cannot by itself furnish that linear fixed-direction
separator.

## Scope of the checkpoint

- The MATH-002 Herglotz pocket is smooth but its spherical zero walls are
  regular only away from the angular nodal set; it is also not a singleton
  matched countermodel because applying the annihilator does not produce an
  outgoing field.
- The exact physical sphere checks the constants but has no second
  concentric zero wall.
- Cylinder and torus eigenfields test complex phase and flux only; they lack
  physical coefficient-one provenance.
- No exact physical pocket, terminal theorem, or new scoped theorem is
  claimed.

## Frozen or repackaged content

- annihilator far fields = negative constant-translation shape derivatives;
- vector norm = axial \(d\)-component of the ROUND009 radiation-force cone;
- weighted matrix = translation-derivative Gramian;
- regular-wall jets = standard Dirichlet boundary calculus;
- pocket/obstacle fluxes = frozen translation Ward/force identities;
- affine quotient, \(T\ker V=0\), and Schur residual = ROUND027;
- stress, phase, frequency, and conditional slice limitations = MATH-001,
  MATH-002, ROUND024, and ROUND026.

The complete derivation, independent lane reports, primary-source scope map,
hostile audit, dependency graph, and machine-readable state are the other
nine files in this directory.
