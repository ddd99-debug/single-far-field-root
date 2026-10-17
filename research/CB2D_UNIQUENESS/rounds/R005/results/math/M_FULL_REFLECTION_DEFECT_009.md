# M009: full local Schwarz-coordinate reflection defect on the actual outer-wall germ

R005 AUTHOR_RESEARCH. Main's direct continuation of the compact-cycle attempt after C010/C011. This is an exact local PDE computation, not a new reflection theorem for arbitrary smooth inner walls and not M exclusion.

## Hypotheses and objects

Use a regular analytic arc of the physical OUTER zero wall, whose analytic complexification in the actual S is w=phi(z), with phi' nonzero. This is available only locally at the regular outer arc. No Schwarz function is assigned to the original smooth inner source wall, and no compact-side/global univalence assumption is added.

In a sufficiently small simply connected convex z chart put

  F(u,v)=U(u,phi(v)), K(v)=lambda eta phi'(v).

Then, on the actual source-separated fluid chart,

  F_uv=K(v)F, F(t,t)=0.                              (1)

The same transformation applies to the complete U# with its own Cauchy data. All fields here are the original actual source continuations; the coordinate substitution does not replace them by a new physical illumination.

Let a(t)=F_u(t,t), so F_v(t,t)=-a(t). Define the transpose-reflection defect

  D(u,v)=F(u,v)+F(v,u).                              (2)

## Complete Volterra formula

Integrate F_uv=K(v)F first in v, then in u, using the diagonal Cauchy data:

  F_u(s,v)=a(s)+integral_s^v K(t)F(s,t)dt,
  F(u,v)=integral_v^u a(s)ds
       +integral_v^u integral_s^v K(t)F(s,t)dt ds.     (3)

The paths are straight segments inside the small convex chart; all integrands are holomorphic. Equivalently, with the oriented triangular notation v<=t<=s<=u,

  F(u,v)=A(u)-A(v)
       -integral_v^u integral_v^s K(t)F(s,t)dt ds.     (4)

The notation is a parametrized complex triangle, not a real-order assumption on complex u,v. It can be verified first for real u,v in a chart and then by the two-variable holomorphic identity theorem, or directly by the affine segment parametrization. A is any local primitive of a.

Interchanging u and v in (3), reversing the two segment parameters, and adding gives

  D(u,v)=-integral_v^u integral_v^s
       {K(s)D(s,t)+[K(t)-K(s)]F(s,t)}dt ds.           (5)

This retains the nonlocal reflection term exactly. Differential verification is particularly simple:

  D_uv=K(u)D+[K(v)-K(u)]F,
  D(t,t)=0, D_u(t,t)=D_v(t,t)=0.                     (6)

Equations (5)-(6) agree and determine the zero-Cauchy-data defect locally by convergent Volterra iteration. A bound for the n-fold triangular integral is at most C^n |u-v|^(2n)/(2n)! on a fixed small chart, so the usual iteration requires no global continuation assumption.

If K is constant, D=0 follows from the same iteration. Conversely, for nonzero F, the assertion D identically zero would give [K(v)-K(u)]F(u,v)=0. A nonzero holomorphic F is nonzero on an open set, so K(v)=K(u) there and the one-variable identity theorem makes K constant. Thus a plain antisymmetric reflection F(u,v)=-F(v,u) is valid here exactly when phi is affine (apart from the zero-field case). It is not valid for a general curved outer wall, including the non-affine Schwarz map of a circle.

## What is original-source specific, and where the attempted closure fails

The original unit plane transforms to exp(lambda u+eta phi(v)); its transpose is exp(lambda v+eta phi(u)). They are not the same source term. Nor is F(v,u), interpreted back in the physical plane, known to satisfy the original constant-coefficient PDE or the original radiation condition. The coefficient K(u) in (6) records exactly that change.

A compact-side argument could legally propagate (3)-(6) only along charts whose original source-separated domains remain valid. Even if a compact degree-one annular graph were proved, (5) would still include the full actual F in its forcing. The factor K(t)-K(s) has no fixed real sign on a complex triangle, and F has its original two-phase Cauchy data. Neither the physical optical pairing nor q/conjugate(q) turns this integral into a squared modulus.

Therefore the proposed next step 'reflect across the fixed outer oval, identify the two physical fields, and force the compact mixed-cycle source period to vanish' fails at the field-identification step. The exact nonlocal correction is (5), not zero. Its existence is compatible with C010's surviving full composition/arc term and C011's cohomology cancellation. This calculation does not prove that no estimate of the complete correction is possible; it identifies the correction that such an estimate must pay.

## Scope and reproducibility

This is a local formula on the same actual S near a regular OUTER analytic arc. It neither supplies a compact side nor continues through a smooth inner wall. It is not a principal new actual-source exclusion. Dependencies are the original Helmholtz PDE, the already read outer analytic germ, and elementary holomorphic integration; the full source is retained in F. Reproduce (3), the triangular sign in (5), (6), and the affine-only antisymmetry consequence. No external theorem or model verification is used.

M remains UNPROVED. C has its separate frozen complete proof. General N2, X2 and original CB2D remain UNPROVED.

