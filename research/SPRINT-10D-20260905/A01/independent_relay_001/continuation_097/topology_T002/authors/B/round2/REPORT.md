# B round2 bounded report

Terminal verdict: CHECKPOINT.

The exact source-work route has been pushed through an actual finite nonsymmetric pair. It produces a strict failure of an unconditional sign shortcut, not a CB/SC exclusion. Both targets remain UNRESOLVED. Complete scoped author proof is in STATEMENT.md/PROOF.md; review and verifier status are NOT_SUBMITTED.

## Physical test and exact new calculation

For every fixed k>0,d, choose the two ellipsoids with centers (3,0,0)/k and (-1,1,1/2)/k and semiaxes (1,2,3/2)/k and (10,12,15)/k. Their walls have gap at least3.5/k; both are smooth SC, and the pair has no common nonidentity rigid symmetry. They are fixed finite geometries, not a perturbative limit or an assumed matched pair. Let their ACTUAL unit-plane fields be Uj and actual densities be qj.

The correct unmatched-pair field is w=V1-V2, where Vj is Uj extended by zero through its OWN zero wall. Thus w is H¹ locally and has exact source q1delta_Gamma1-q2delta_Gamma2. Outside D2 it equals the outgoing difference s1-s2. The shell-only extension with nonzero F is not H¹: its double-layer/jump terms cancel exactly with those of the exterior difference. All terms and q12 versus q2 are written in SCOPE_RESPONSE.md and PROOF.md Lemma1.

Project this globally defined actual difference into character r32 of64 rotations about z, and set R=17/k. With W=P32 w and v=W|Sigma_R, the complete outgoing sphere map yields

    B32=int_Gamma2 q2 conj(W)-int_Gamma1 q1 conj(W)
       =int_BR(|grad W|²-k²|W|²)-<Lambda_out v,v>.

The exact all-order spherical Hankel identity gives Re Lambda_out<=-1/R. Full angular Parseval retains every m=32+64ell and gives

    Re B32 >=(735/289)k²||W||²_L2(BR)+(k/17)||v||²_L2(Sigma_R)>0.

Strictness is physical: an open patch of the original inner ellipsoid avoids every other rotated wall. The ACTUAL q1 cannot vanish on that whole patch, hence the projected source and W are nonzero. There is no freely chosen qj, shell mode or load. The estimate is exact for arbitrary prescribed d; no floating scattering solve was performed.

## What this disproves, and what it does not

It disproves the unconditional proposed shortcut that nesting and original-plane loading alone make the real rotation-source work nonpositive. It does NOT disprove an inequality assuming complete far-field equality as an extra hypothesis. It also does not decide whether the displayed pair's far fields are equal. In particular it is not an actual same-data counterexample.

The radiative component is separately

    Im B_r=-k||P_r(f1-f2)||²/(16pi²).

This has the passivity sign, but it supplies no opposite sign for Re B_r. Moreover

    sum_r B_r=int_Gamma2 q2 conj(F),  F=U1|Gamma2.

At a hypothetical root all B_r are real and their sum is zero. For this geometry29 high sectors have positive real work, requiring exact negative compensation by35 low sectors. Their indefinite Helmholtz energy allows this algebraically; no independent plane-loading estimate rules it out.

The ONE first open arrow is a valid original-plane bound on aggregate low-sector work under actual data equality that prevents this negative compensation. This is sharper than leaving the entire source work uncontrolled, but it has not been closed.

## Historical and evidence boundary

ROOT_CONTRIBUTION_CORRECTION.md and the full pinned C033 proof were read; C033's hash matches the root's pinned value. E/C096 T/exposed rational-angle consequences are historical. The known continuous-axis symmetry theorem is not counted as new. The first B packet is immutable. Round2 uses the same basic projection/Green framework with source terms retained; its outcome is a tested route failure and compatibility requirement, not a new general rigidity claim or worldwide novelty assertion.

SOURCE_SCOPE.md records the exact DLMF formulas and their independent ODE derivation, the original source definitions and limitations. ATTEMPTS_AND_FAILURES.md separates the false unconditional sign claim from the unproved equality-conditioned estimate. All actual mathematical requests have returned, no owned helper/reviewer exists, and no verifier/Goal/Git/service action was taken. The directory is ready for lead comparison at this mechanism boundary.

Reproduction is analytic: follow PROOF.md's six lemmas, use the exact ellipsoid definitions, and check the final source/statement/proof hashes. There are no computational scattering claims requiring a numerical certificate.
