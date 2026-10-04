# Controlling precision addendum for the local section lift

This append-only mathematical clarification controls the current reading
of LOCAL_SECTION_TRANSVERSE_LIFT_002 and QUANTIFIED_TWO_BRANCH_LIFT_003.
Their previous bytes are preserved and bound in PRE_ADDENDUM_BINDING_005.
This is an AUTHOR correction, not independent acceptance. The new complete
F' certificate remains a conditional prerequisite here.

## 1. Euclidean finite-vector norms throughout the current claim

Every finite parameter/core vector norm and induced finite matrix norm in
the CURRENT local lifting statement is Euclidean. The entry estimates and
adjugate arithmetic in file003 establish the intermediate estimate
||B_*^-1||_infinity<1/20, from which

    ||B_*^-1||_2 <= sqrt(2)||B_*^-1||_infinity
                 <sqrt(2)/20<1/10.

Use the single SAFE Euclidean constant M=1/10 in file002's contraction.
Take Euclidean balls and derivative suprema, and require

    ||D_lambda d(t,lambda)-B_*||_2<=5,
    L_d(tau+2r)<=5, M B_t tau<=r/4.

These give a contraction factor at most1/2, a root in the radius-r/2
ball, and the Euclidean bounds

    ||(D_lambda d)^-1||_2<=1/5,
    |Delta lambda|_2<=|c|_2/(5t)
                 <=||R_phys||_Y/(5 a_Gamma t),
    |lambda_pm'(t)|_2<=B_t/5.                             (1.1)

The non-strict safe inequalities are sufficient. The stronger infinity
constants in the preserved file003 are not asserted as Euclidean
constants. Its compact-complement argument, two-root conclusion and
unchanged old m hold verbatim with these Euclidean norms and shrinkings.
File002 already uses Euclidean |c|, with the seed lower/upper constants
there; no additional sqrt2 needs to be inserted into its trace equivalence.

## 2. Exactly what the physical norm statement means

Y is the FIXED PULLBACK analytic coefficient norm at positive width rho.
It is NOT equivalent to unweighted physical L2. Its control of reference
L2 is one-way. The only plain surface-norm equivalence used is

    j_min ||f composed X_B||_(L2(S²))²
      <= ||f||_(L2(partial B,dS))²
      <= j_max ||f composed X_B||_(L2(S²))²,

with the actual positive area density and finite bounds 0<j_min<=j_max.
One does not infer analytic width from a small L2 residual.

All primary estimates and R_phys=-Gamma c in files002–003 use the fixed
pullback Y norm, so no density multiplier is needed to compare those
analytic norms. If a density-weighted analytic norm is chosen instead,
the actual analytic multiplier and reciprocal must first be bounded at
the chosen width, using the available spare width and the nonzero
analytic density branch. Neither physical L2 equivalence nor positivity
on the real surface supplies that extra analytic assertion by itself.

## 3. Response to Q_j uses the whole linear forward solver

The columns Gamma_j=Tr_B U_A[Q_j,z] do NOT require Q_j,z to be close to
q0. The outgoing exterior inverse P_A is a linear operator depending on
the actual GEOMETRY. Its invertibility and full propagation estimates on
the admitted geometry neighborhood are independent of the amplitude or
closeness of its boundary data. Applying it to -Q_j,z|A gives estimates
proportional to the actual Q_j,z input norm. These norms and all needed
parameter derivatives are uniformly finite on the fixed entire-input
compact, by the explicit finite regular-wave formulas with their nonzero
denominators.

The same geometry-dependent holomorphic forward inverse, exact trace
composition and full outgoing transfer prove Gamma_j's Banach analyticity
and derivative bounds. The nonlinear section itself retains its required
smallness relative to the auxiliary seed. That nonlinear smallness is not
incorrectly imposed on each separate linear response column. This is why
the norm equivalence in file002 is valid for the ACTUAL complete Q
responses without a new physical incidence or a finite-mode approximation.

## 4. Individual finite-step protection inequalities

Write E=||R_phys||_Y at the starting section parameter, 0<t<=tau. With
the Euclidean bounds above define the actual finite constants

    K_lambda=1/(5 a_Gamma),
    K_G=B_G/(5 a_Gamma), K_z=B_z/(5 a_Gamma),
    K_I=B_I/(5 a_Gamma), K_w=B_w/(5 a_Gamma).

Then the complete correction obeys

    |Delta lambda|<=K_lambda E/t,
    ||Delta G||_XG<=K_G E, |Delta z|<=K_z E,
    ||Delta I||_input<=K_I E/t,
    ||Delta w||_physical<=K_w E/t.                         (4.1)

For individual protection, let d_lambda be the starting parameter's
distance to the boundary of the chosen real parameter/source chart;
g>0 its actual two-wall gap; m_emb>0 a quantified embedding/radius/pole
chart margin; m_I>0 an admitted incident-input margin. Let L_emb turn
the X_G norm into each wall's sup displacement, and let L_chart bound
the change of the chosen embedding/chart margin. Sufficient inequalities
are respectively

    K_lambda E/t <= d_lambda/2,                            (4.2a)
    2 L_emb K_G E <= g/2,                                  (4.2b)
    L_chart K_G E <= m_emb/2,                              (4.2c)
    K_I E/t <= m_I/2.                                     (4.2d)

They have different scales. In particular (4.2d) must NOT be replaced by
a bound K E independent of t. Any further source-parameter bound uses
(4.2a) or its own K_source E/t inequality.

If the old interior generating sphere is being used, keep its radius
fixed and its center at -z e3. For starting clearance g_src>0 the inner
wall and center move by at most (L_emb K_G+K_z)E, so additionally require

    (L_emb K_G+K_z)E <= g_src/2.                           (4.2e)

This position/clearance cost has the geometry scale because z=t W_z;
it does not erase the separate source-amplitude/phase cost (4.2d).
The source-norm condition also retains the uniform input bounds used in
the old convergent generating-sphere representation.

An operator or normal margin depending on BOTH geometry and incident
data must pay both. If its variation is bounded by
L_O,G||Delta G||+L_O,I||Delta I||+L_O,lambda|Delta lambda|,
with positive starting margin m_O, impose

    [L_O,G K_G+(L_O,I K_I+L_O,lambda K_lambda)/t]E<=m_O/2.   (4.2f)

A purely forward exterior inverse depends on geometry only and uses its
geometry term, whereas real matching/normal margins may depend on the
incident field. These are actual continuity constants on the fixed old
compact domain, not global constants for arbitrary geometries.

All these inequalities also hold along the straight parameter segment
when the same derivative suprema are used. That segment has valid real
geometries and sources, but is not claimed to consist of zero-wall states
before its corrected endpoint. The construction remains confined to the
section-generated class and OLD SECTION.

## 5. Unchanged mathematical boundary

The first open input for the complete conditional lift is still the
independently checked full determinant-derivative certificate. A confirmed
simple root makes a beta_* calculation unnecessary for this local route.
The old arc satisfies lambda(s)=lambda_pm(t(s)) on its germ; its chosen
ramified exponent m is not changed. The old finite S_base has not been
placed inside the new boxes. No arbitrary PDE residual theorem, new
protected range or original-p result is asserted.

Terminal verdict: CHECKPOINT. Proof service NOT_SUBMITTED by this author.
