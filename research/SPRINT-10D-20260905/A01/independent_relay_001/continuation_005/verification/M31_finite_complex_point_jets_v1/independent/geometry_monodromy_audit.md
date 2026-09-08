# Independent bounded audit: geometry, algebraic exponentials, and monodromy

Run: `20260908T175938Z_014e66aaa827`.

RH_MODE: `AUDIT_RH`.

Allowed history: the supplied statement and proof only; no previous verifier verdict, private archive, other run, or author-side result was used. Scope: Sections 4–7 and 12. The root verifier separately audits all sections in sequence and validates Ax's reference. This document is a bounded audit, not a global verdict or state promotion.

The target retains arbitrary distinct complex centers, complex bilinear squared distances, fixed k>0 and real unit d, the exact connected nonzero outgoing branch domain containing the entire sufficiently distant exterior, embedded C1 two-dimensional patches, and the explicit own-center Laurent amplitudes with uniform decay. No Nash restriction is imposed on the final target.

## Findings

No critical error or gap was found in the assigned sections. No first unsupported implication was identified within this scope.

## Section 4: regularization and extraction of a real polynomial

A nonzero real analytic function on connected Omega has finite vanishing order at every point; infinite order would give a zero local Taylor series and hence a globally zero function. The nonempty collection of its positive vanishing orders on the surface has an attained minimum m. Therefore every derivative of order below m vanishes on the whole surface. Removing one differentiation from an order-m derivative nonzero at the selected point produces a derivative g that vanishes on the surface and has nonzero gradient there.

The analytic implicit function theorem gives a regular analytic level surface for g. The inclusion of the original C1 surface has an injective tangent map into this level surface. Equal dimension makes that map invertible; the C1 inverse function theorem makes the inclusion locally open. Thus the original zero patch contains the new analytic patch. When the original function is polynomial, g is polynomial, and its regular level surface gives a Nash patch. This covers a surface contained in a singular polynomial zero set.

For a nonzero algebraic germ B, the irreducible minimal polynomial over C(x) has a nonzero constant coefficient: otherwise it is divisible by its variable and irreducibility forces B=0. Clearing denominators yields a polynomial identity with a nonzero polynomial constant coefficient. Every term is globally real analytic on Omega, so the cleared identity continues there. Any zero of B is a zero of that constant coefficient P0. The product of P0 with its coefficientwise conjugate is a nonzero real polynomial and equals |P0(x)| squared on real points. Complex values of B, coefficients, and relation constants introduce no defect.

## Section 5: independence of algebraic exponentials

For each nonzero coefficient and nonconstant phase difference, choose the relevant first nonzero homogeneous Taylor polynomial at the common base point. A complex line direction can avoid the zero loci of all members of this finite collection. Coefficients then remain nonzero germs and phase differences remain nonconstant. Adding one nonzero coefficient polynomial from each algebraic defining relation to this avoidance collection ensures that each restricted relation remains a nonzero polynomial relation. The restricted functions are therefore algebraic one-variable germs. This addresses potentially degenerate specialization explicitly.

The finitely many germs generate a finite function-field extension of C(t). Normalizing and compactifying gives a connected compact nonsingular curve on which all are meromorphic. Choose a relation with the fewest terms over its meromorphic function field and divide by its last term. Differentiation gives a relation involving fewer exponentials unless every coefficient differential vanishes. Dividing differential coefficients by the nonzero meromorphic differential dt expresses this as a relation over the same function field. Thus db_j/b_j=-dg_j.

A meromorphic logarithmic derivative has at most simple poles. A nonconstant meromorphic function on a compact curve has a pole, and its differential has pole order at least two there. The displayed identity is impossible. The coefficient differential identity, initially local, extends meromorphically over the connected curve. Additive-constant phase grouping preserves algebraicity because the exponential factors of those constants are simply complex scalars. No repair is needed.

## Section 6: nonreal centers and the incident phase

Expanding Q_a-(z+beta)^2 with a=u+iv and beta=s+it produces exactly the displayed real quadratic F and imaginary affine polynomial L. If L is a nonzero constant, there are no solutions. If L is nonconstant, a two-dimensional C1 patch in its affine plane is locally open there; F must then vanish identically on that plane. The quadratic part of F is the squared perpendicular projection to d-perp. Its kernel is the one-dimensional line spanned by d, so it cannot vanish identically on a two-dimensional tangent plane. A direction with nonzero perpendicular projection supplies the positive quadratic coefficient used in the contradiction.

If L is identically zero, v=-td; nonreality forces t nonzero. The constant coefficient gives s=-u_parallel. Substitution into F yields |y-u_perp| squared, whose real zero set is an affine line. This excludes a two-dimensional patch for every complex beta and every root determination. Squaring is used only as a necessary condition, so no converse-root ambiguity occurs.

## Section 7: real paraboloids and the Nash finishing lemma

For a real center the stipulated root is the positive distance on connected Omega. Thus beta is real and gamma=r-(z-a_parallel) is nonnegative. Gamma zero gives only the forward axis ray. For gamma positive, squaring gives the displayed paraboloid graph; its converse follows from the strictly positive expression (|y-b| squared+gamma squared)/(2 gamma). The complete paraboloid is connected, unbounded, analytic, and avoids its center.

If two such paraboloids contain the same embedded two-dimensional patch, that patch is locally open in the first paraboloid and projects onto an open planar set. The two quadratic graph polynomials agree identically. Their quadratic coefficients determine gamma, linear coefficients determine b, and constants determine a_parallel. Consequently an incident phase class contains at most one distinct real center.

Complexifying a Nash chart gives algebraic coordinate germs. The nonzero roots are locally holomorphic and algebraic over their field, and the fixed Laurent amplitudes are holomorphic algebraic there. After deleting identically zero restricted amplitudes, Section 5 applies. The incident phase class must contain a source because its coefficient contains 1. Section 6 removes nonreal centers, and paraboloid uniqueness leaves one real center. Its amplitude equals the nonzero constant -exp(-ik beta) on an open chart.

Only that real center's own fixed Laurent expression is continued. With the positive distance it is real analytic throughout R3 minus its center; the complete paraboloid avoids that point. The identity extends across the connected paraboloid. An unbounded sequence on it eventually lies in the exterior region contained in Omega, so the original uniform decay hypothesis applies to exactly this same amplitude. Its nonzero constant value contradicts decay. No other source, complex branch, or physical field is continued outside Omega.

## Section 12: independent radius sign monodromy

The vector V(t) has complex bilinear square zero and never vanishes. For a distinct center difference b, the polynomial b dot b-2s b dot V(t) is nonzero: if identically zero, the three coefficients of b dot V force every component of b to vanish. The finite product of these polynomials and s is nonzero and has a nonzero evaluation over C. The resulting p is a smooth point of Q_j=0, with all other Q_l nonzero. This remains valid for isotropic differences between complex centers.

The complement of all zero quadrics is path connected: restriction of each Q_l to the complex affine line through two complement points is a polynomial nonzero at its initial endpoint and therefore has finitely many zeros. A path in the complex parameter plane avoids their finite union and joins the two endpoints.

Near the constructed p, the holomorphic implicit function theorem gives coordinates with w1=Q_j. Shrinking the polydisc provides single-valued holomorphic roots of all other Q_l. A meridian w1=epsilon exp(i theta) changes the sign of a root of Q_j and returns all other roots unchanged. Nonzero roots continue along each connecting path through successive local root neighborhoods. Traversing the connecting path backwards cancels its continuation; multiplication by -1 commutes with continuation. Thus the based loop changes precisely the selected root's sign.

An identity holding on real open Omega gives a zero holomorphic germ at a real base point. Continuation preserves this identity, while its polynomial part remains single-valued. Subtracting the continued identity from the initial one yields 2q_j r_j(x_star)=0. The stipulated root is nonzero, forcing q_j=0. Repeating for every center rules out all nontrivial constant-coefficient radius identities, including arbitrary complex B0 in equation (12.1).

## Reproducibility and limitations

These findings are a direct mathematical audit of the supplied text. They do not depend on finite computational certificates, consensus, a previous verifier, or a formal proof assistant. The root's complete audit must also establish the derivative and radiation claims, reduction cases, specialized phase constraints, Ax applicability, synchronization, and final assembly. The finite-source conclusion does not assert unrestricted inverse-obstacle uniqueness.
