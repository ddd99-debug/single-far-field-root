# Actual states, geometry, source and endpoint

The original fixed source is p_d(x)=exp(ik d.dot(x)), k>0. We calculate in
y=k O^T x, O e3=d, and restore by x=O y/k. No frequency/amplitude retuning.

Every actual state used has strictly nested analytic ball-like materials A,B,
connected whole boundaries and connected exteriors, with positive gap and no
shared exposed wall. The entire source is
g=(1-t)[q_z(lambda)+c1 Q1,z(lambda)+c2 Q2,z(lambda)]+t p.
All c,z,u,chi are real. U=g-P_A(g|A), with P_A the actual whole outgoing
exterior Dirichlet solver. Its whole outer trace is zero at an exact state.
No field is evaluated inside an opponent material or replaced by shell modes.

State origins:
1. Exact seed t=0 from the radial identities in infinite_inverse.tex.
2. Small positive-t zero-control states from C095's complete selected section
   and winding argument, under the full analytic and interval hypotheses.
   No simple, unique or continuous lambda root is selected.
3. Their plane-preserving translation orbit, used ONLY as an old-chart
   diagnostic. It changes barycenter and is not a centered counterexample.
4. The exact fixed-compatible-first-field augmented germ of C095, re-centered
   by its actual barycenter. It supplies a genuine centered deformed local
   test, with real controls O(t^2)/(1-t). It creates no beyond-local state.

The phase Gram estimate is a necessary physical bound for any actual state
satisfying its stated source/envelope/normal bounds. It does not assert that
such states exist outside items 1-4. No positive-t spherical state is used.

Widths: the old map is controlled with twelve derivatives on the full annulus
A_H, H>log(1/Q)+sigma_star; input width sigma=H-log(1/Q), output H.
Q stays in the old fixed compact interval for every use of its inverse.
The corrected conormal estimate has input order r+1/4 and output r-3/4,
r=0,4. Nonlinear realization costs delta^-15 and residual delta^-40,
with summable total width loss. These constants were not extended.

Endpoint: t=1 must eliminate ALL auxiliary source terms, preserve distinct
legal geometry and complete zero walls, and retain only the actual outgoing
scattered part. No endpoint, cumulative path or vanishing-control proof was
obtained. The translation orbit keeps t fixed and cannot satisfy this duty.

