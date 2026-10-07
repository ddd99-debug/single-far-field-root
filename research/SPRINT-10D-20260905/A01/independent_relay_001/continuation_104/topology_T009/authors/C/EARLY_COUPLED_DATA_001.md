# Author C early coupled data — radiation rigidity test

AUTHOR_RESEARCH. Not independently reviewed. RH_MODE=RETHLAS_ONLY.
Requested gpt-6-astra/ultra, backend UNKNOWN; no descendants.

## Actual state and complete equations

Let A compactly contained in B be actual smooth axisymmetric ball-like
materials, with connected exteriors and complete axial shell eigenspace
E=ker(-Delta-1) on H01(B minus closure A) of complex dimension TWO.
The full three-dimensional seed eigenspace has dimension EIGHT. This
statement neither replaces it by two nor applies past an axial crossing
that enlarges E. Let g=(1-t)q_z+t p, c1=c2=0, t>0, and suppose the
ACTUAL fields match: M g=0, M f=Tr_B(f+P_A[-Tr_A f]). At this state
q_B[g]=partial_nuB(g+P_B[-Tr_B g]) is the outer-material normal.

The real functions Re U_g and Im U_g are linearly independent and span
the real E. This follows from actual unique continuation and
U_g=t exp(i y3)+O(1/r) at infinity, for each fixed finite z.

## Complete source-specific result

If h is any entire smooth axisymmetric Herglotz wave and M h=0, then h=0.
Indeed U_h belongs to E, so U_h=a Re U_g+b Im U_g for complex constants
a,b in the shell and then throughout A's connected exterior by unique
continuation. Its incident and outgoing scattered part are O(1/r).
At (R,0,s), R tending to infinity with s fixed, this gives
0=t(a cos s+b sin s). The choices s=0,pi/2 give a=b=0.
Therefore U_h=0 in the exterior and h is an entire outgoing solution,
which is zero by the complete regular/outgoing spherical expansion.
No angular truncation, exterior continuation through A, or free beta
coefficient is used.

In particular q_z is nonzero smooth Herglotz, so

    M q_z != 0,
    t M p=-(1-t)M q_z.

For 0<t<1, M p is nonzero at EVERY such actual state, not just near the
seed. No fixed pair in this class can match two distinct task incidences
by treating the auxiliary coefficient as an independently removable
load. At t=1 the original plane may match, but M q_z is still nonzero.

This is a real source constraint, not a new state or global uniqueness.
The source map is still allowed to be corrected by changing both walls.

## Check of lead J1 and joint feedback

With actual material normals, alpha_j=partial_nuA phi_j,
beta_j=partial_nuB phi_j and U_g=sum c_j phi_j, Green's identity gives

    integral_B beta_j M f=0,
    integral_B beta_j E(a h_A)=integral_A alpha_j a h_A,
    T* (L h+M f)=-D(h)c,
    D_ij=integral_A h_A alpha_i alpha_j-integral_B h_B beta_i beta_j.

Thus the signs in lead JOINT_IDENTITIES_DRAFT_001.md agree with a direct
shell calculation. These are physical integrals; pullback includes the
surface Jacobian, and a normalized-frame change cannot change zero or
rank. At an exact full tangent D=0 follows because [Re c,Im c] is
invertible. Source rigidity above does NOT imply injectivity after
quotienting by the complete real shape range.

## Next tested arrow

Use the actual source density and complete source response to quantify
the necessary joint wall motion, then test whether spectral correction
can change the residual without simply returning to the old high solve.
No source-specific bound beyond old coverage has yet been obtained.

Read provenance: full T009 task and USER_TASK, boundary/manifest;
C103 source proofs and B core/phase/constant rows; C102 source estimate,
lambda closure, reflected multipliers, centered tail and two-wall
ordering; full incremental MATH004_MASTER and C103_CENTER_SIGN_CHECK.
G labels remain a documented source-name limitation, not a missing
theorem to recreate. No reviewer/service call or floating computation.
