# Concrete failure of the explicit absolute-flux certificate on full U002

AUTHOR diagnostic of a SUFFICIENT ESTIMATE, not of the physical problem.
Same U002 and actual S*. This uses the explicit constants of
FORWARD_FLUX_BOUND_001; no value of an unknown correction is assumed.

## Statement

The absolute-source-variation certificate F10 cannot establish
|beta0(S)-beta0(S*)|<|beta0(S*)|/2 uniformly on the FULL prescribed
t interval [t0/2,(1+t0)/2], even on its fixed-geometry, fixed-lambda,
c=0 slice. This is an exact algebraic failure of THIS majorant.
It is not a statement that beta actually vanishes or loses its
sign, and it does not rule out a sharper signed forward estimate.

## Proof on the actual candidate slice

Keep the actual nonspherical A*,B*, u*,chi*,c=0 fixed and vary only
t over the stated interval. These points satisfy all direct geometry
conditions of U002, and have their own actual full physical response.
They are not asserted to be full zero-wall states. Put

    Aaux=M0+Z M3,
    S*= (1-t0)(M0+|zeta*|M3)+t0 <= (1-t0)Aaux+t0,
    Cflux=|zeta*| A_B* C_b*.

The explicit conormal bound F2 implies

    |beta0(S*)|<=Cflux S*.                              (T1)

On this actual fixed slice the F10 right side specializes to

    B_abs(t)=Cflux (1+Aaux)|t-t0|.                      (T2)

Any larger uniform geometry constants only increase this right
side. The maximal distance to t0 in the candidate interval is

    L=max(t0,1-t0)/2.

For every 0<t0<1 and Aaux>=0,

    (1+Aaux)L >= [(1-t0)Aaux+t0]/2.                    (T3)

If t0<=1/2, subtracting the right numerator from the left numerator
gives 1-2t0>=0. If t0>=1/2, it gives (2t0-1)Aaux>=0.
These are the only cases; no numerical value of the existential
tau or an earlier state is chosen. Equations T1-T3 imply

    sup_t B_abs(t)>=Cflux S*/2>=|beta0(S*)|/2.

The strict half-beta test therefore fails for this majorant on the
entire U002 interval. This conclusion is independent of whether its
explicit constants happen to be numerically favorable locally.

## What a sharper mechanism would have to use

On this SAME fixed geometry, actual forward linearity gives the
exact AFFINE law

    beta0(t)=(1-t)beta_q+t beta_p,
    beta_q=Im[conjugate(zeta*) exp(-i chi*)
                    integral_B* partial_n U_A*[q0(lambda*)]dS],
    beta_p=Im[conjugate(zeta*) exp(-i chi*)
                    integral_B* partial_n U_A*[p]dS].

All modes of both actual responses remain. A signed enclosure for
beta_p-beta_q could improve T2, but neither these actual scalar
values nor their uniform moving-geometry analogues have been
enclosed here. Replacing them by the two seed-sphere coefficients
would change the object. Small beta drift would still not prove
the full complex reciprocal bR or the joint high/core inverse.

The new real forward estimate F2/F4 is therefore useful finite input
for small physical displacements and for the definite mixed term
M3/M5, but cannot itself close the proposed full U002 through F10.
The fixed-projection alternative and the frozen-row quasi-Newton
route remain mathematically possible. Their first carrying gap is
the actual critical-width joint/forward bound, not a demonstrated
nonexistence result. No new state, range, or source removal follows.

Reproduction: substitute F1-F2 into F10 on this exact fixed slice
and check the two cases of T3. No computational experiment or
request was made. This is an append-only failed-path record.
