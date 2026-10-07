# C102 AUTHOR C — early substantive checkpoint

UTC checkpoint: 2026-10-03, after full T007 task/boundary/manifest reads.
RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra / ultra; backend UNKNOWN.
Same lead/Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. No descendants.
Evidence level: AUTHOR_RESEARCH. This is not a carrying theorem submission.

## Chosen mechanism and actual state

Test static rigidity through the boundary phase-current tensor of the ACTUAL
unit-plane sound-soft field. This is independent of tail elimination and does
not presume an exact positive-t double-wall state.

For a bounded nonempty C-infinity material D with connected exterior, fix
k>0, d in S2, p=exp(ik d.x). The actual solution is U=p+s,
(Delta+k²)U=0 in E=R3\closure(D), U=0 on ALL of Gamma=boundary D,
s outgoing. Normalize s(r theta)=exp(ikr) f(theta)/r+O(r^-2).
Let nu point out of D, q=partial_nu U, H=div_Gamma nu,
J_q=Im(conjugate(q) grad_Gamma q).
These are full fields/traces, with no harmonic cutoff or division by q.

The source is already exactly the original endpoint: t=1, auxiliary source
and both real controls absent. A concrete actual state for countertesting is
D=B_R for any R>0; its complete plane series will be retained below.
No second wall is invented.

## First nonautomatic calculation

For a REAL constant vector v perpendicular to d, W_v=partial_v U
=partial_v s is outgoing. On the whole material wall,

W_v=(v.nu)q,
partial_nu W_v=v_T.grad_Gamma q-H(v.nu)q.

The second identity follows from tangential vanishing of U and
partial_nu² U=-H q at the Dirichlet wall, not from continuation through D.
Green's imaginary-flux identity in the actual exterior gives

M_Gamma(v):=integral_Gamma (v.nu) J_q.v_T
 =k³ integral_S2 (v.theta)² |f(theta)|² dtheta.                 (C1)

Both derivatives of s are outgoing and their far fields are ik(v.theta)f.
There are no finite-mode or free-load approximations in (C1).
For every nonzero transverse v, the right side is STRICTLY positive:
if zero, continuity makes f zero off the great circle v.theta=0 and then
everywhere. Exterior outgoing uniqueness yields s=0, contradicting
U|Gamma=p|Gamma!=0. A full elementary exterior uniqueness argument and
all normalization factors will be written in PROOF.md.

Thus connected or spherical topology alone cannot force this moment to
vanish. In particular a boundary constant-phase-normal ansatz fails for
every actual original-plane obstacle, not just a chosen shell eigenmode.

## Nested-wall test underway

For A compactly contained in B, use ONLY U_A in its actual fluid
and set Omega=B\closure(A). If its entire outer trace also vanishes,
the same W_v obeys Helmholtz in Omega. Green's identity, with normals
+nu_B and -nu_A, gives M_boundaryB(v)=M_boundaryA(v).
Both quantities are positive by the common exterior field. Equality is
therefore CONSERVATION, not yet a contradiction.

First open arrow: obtain a sign or strict geometric ordering between the two
individual boundary moments that is not already the above conservation law.
No such ordering has been established. The next step is an actual-source
countertest of that proposed static-rigidity premise.

## Spaces and costs

Smooth real embedded surfaces with positive gap in the nested test;
q is smooth, and the identity is already meaningful for q in H1(Gamma).
It involves every angular mode. No analytic width loss or inverse estimate
has been claimed. No changed-geometry bound uses old 70/20000/20/.04.

The complete C095 central and infinite-inverse originals have been read.
Their source-local analytic widths and shifted-row inverse do not imply an
endpoint ordering of M. No C095 local existence or certificate is a premise
of (C1). No selected lambda branch is used.

## Exposure and requests

Read C101 statement/full proof/state/scope/evidence navigation and C100 C
source pairing/endpoint notes. Old R1/R2 REPORT.md files were not read.
Two generic public theorem searches returned mismatched/background material;
no retrieved paper theorem is imported. No private candidate was queried.
No verification or review request. No numerical scattering or scan.

