# Complete operator and physical-range countertest

C111 / T016 / AUTHOR C, HISTORY_AWARE, RETHLAS_ONLY. Requested gpt-6-astra/ultra; backend UNKNOWN. This report uses the actual corrected packet002, not the old centered x3-z error. Author A's new signed trial is explicitly exposed author evidence and has the scoped author check in AUTHOR_C_AUDIT_OF_A_004.md. No independent review or service verdict is asserted.

## Statement and evidence boundary

The actual full-adjoint candidate now excludes C_seed=0 on the whole seed interval, subject to the required independent gates. Its immediate physical consequence is an invertible PHASE direction and an exact remaining scalar compatibility equation. Rank one alone does not give an inverse for both real parameters at a positive-t zero. This report derives that remaining equation from the actual source matrix and identifies precisely what is still needed.

Dependencies read as mathematics: C110 B003-B006, C003-C004; packet002 repair007 and ERRATA; C095 infinite_inverse.tex, certificate.tex, the relevant actual forward/inverse/flux/reconstruction proofs in analytic_foundations.tex; C105_PROOF Parts I-V and VII (including the actual finite-parameter analyticity proof), and C105_B_SEED/C105_B_CHORD. The two author-A scripts and frozen output are audited separately. No history verdict is used as a premise.

## 1. What the fixed-plane adjoints now say

For the actual full high inverse define, on the admissible scalar-output space,

    lambda(r)=P12 r-L T^-1 Dstar^-1 P_high r.

The source is the FULL fixed-plane mismatch f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)]. It has f0=f3=0 but no finite angular cutoff. Let

    Z_j=lambda_j[(alpha+beta conjugate(zeta)M)f].

Then the exact physical real/phase columns satisfy

    (C_j0,C_j1)=gamma^-1(-Im Z_j,Re Z_j).

The old all-regular-source separation argument establishes independence of lambda_1,lambda_2, but cannot by itself evaluate this one fixed source. The NEW actual trial addresses that missing evaluation: N=R22 C12-R12 C22>108.707909 implies that these two complex plane pairings cannot simultaneously vanish. The proof comes from the direct finite dual center and full l1 residual, not from shell Green positivity or source dimension counting.

The operator-order countertest in ACTUAL_INVERSE_ORDER_COUNTERTEST_002 remains a side diagnostic only. It shows that a coefficient positivity shortcut is unavailable for the actual T^-1. It neither replaces nor contradicts A's signed calculation. FIRST_RETURN_001's finite-support obstruction and the predual identities are M0 calibration, not carrying novelty.

## 2. Source-specific phase elimination with a uniform seed margin

Write C0,C1 for the actual two columns and set

    w(u)=(R22(u),-R12(u)),
    B(u)=w(u) C0(u), N(u)=w(u) C1(u),
    S(u)=sqrt(B(u)^2+N(u)^2).

The original R bounds give R22>.045102, while the new candidate gives N>108.707909. Define the actual real phase branch by

    e(chi0(u))=(N(u),-B(u))/S(u),
    chi0(u)=arctan(-B(u)/N(u)) in (-pi/2,pi/2).

This is real analytic on the entire compact interval, because N is positive. Direct calculation, with J(cos chi,sin chi)=(-sin chi,cos chi), gives

    w C e(chi0)=0,
    w C J e(chi0)=S>=N>108.707909,
    (C e(chi0))_2=-R22 det(C)/S.                 (P1)

These are exact identities on the SAME two actual source coordinates. No additional incident field is admitted. They give more than abstract rank one: they identify a source-bound phase projection with a uniform quantitative seed margin.

The old C105 common-domain theorem supplies the ACTUAL analytic d=c_sec/t, with d(0,u,chi)=C(u)e(chi). Define q(t,u,chi)=w(u)d(t,u,chi). The analytic implicit-function theorem, applied with (P1) and compactness of I, gives one sufficiently small common t-neighborhood and an analytic phase chi=varphi(t,u) continuing chi0. Its q_chi stays at least one half of the positive seed lower bound after shrinking. The constants are suprema of derivatives of the actual d on a smaller compact subset of the proved domain; no numerical neighborhood or extension beyond OLD SECTION is asserted.

Set

    g(t,u)=d_2(t,u,varphi(t,u)).

Since the two-row matrix [w;e2] has determinant R22>0, the COMPLETE zero-control equations d=0 are equivalent, on this phase branch, to g=0. At t=0,

    g(0,u)=-R22(u) det C(u)/S(u).                (P2)

Thus finite odd multiplicity and the sign changes of the actual determinant are preserved in this scalar equation. The opposite phase gives the analogous branch. Intermediate phase-eliminated points with g!=0 still have diagnostic c_sec!=0; they are NOT legal zero-control states.

## 3. Precise failure of the rank-one-to-inverse implication

At any actual zero on this branch, differentiating the actual phase elimination gives

    det D_(u,chi)d = -q_chi * g_u / R22.         (P3)

Indeed row transformation by [w;e2] has determinant R22. The extra u derivative w' d vanishes at a ZERO. Subtracting the phase multiple of the second row gives the displayed scalar derivative. At a seed root, (P1)-(P2) reduce (P3) to

    det D_(u,chi)d(0,u*,chi*)=(det C)'(u*).

The actual N bound controls q_chi, not g_u. A finite odd determinant root can still have order k>1 and zero derivative. At positive t, knowing g(t,u)=0 still supplies no sign or lower bound for g_u. This is the first unsupported implication in any proposed full transverse inverse based only on rank one.

The two legitimate sufficient mechanisms remain:

1. An ACTUAL simple determinant root, with local derivative/remainder bounds. Then g_u(0,u*)!=0, and the actual two-parameter inverse persists locally.
2. At an actual finite odd root of order k>1, a nonzero ACTUAL g_t(0,u*) (equivalently a nonzero multiple of the projected physical second-order pairing), with bounds for the mixed remainder. Setting t=r^k, u-u*=r v gives the actual analytic reduced equation a v^k+beta+O(r)=0; beta!=0 makes v0!=0 and then |g_u|>=c t^((k-1)/k).

Neither coefficient has been evaluated in this C lane. C110 C004's full quadratic expression must be retained: both radial responses of the SAME first field, both curvature terms, complete transfer, and all center/source terms. Constant flux is zero. Its nonconstant angular-current and propagation-commutator sum does not become positive merely from outgoing DtN positivity. The old conditional quadratic formula is not a new evaluated coefficient.

## 4. Costs that would follow, and costs that do not

Under one of the additional sufficient mechanisms and actual neighborhood estimates, the normalized two-core residual eta would obey, in the ramified case,

    |eta|<=c t  =>  |delta lambda|<=C t^(-(k-1)/k)|eta|.

For the RAW c_sec residual xi=t eta this is

    |xi|<=c t^2  =>  |delta lambda|<=C t^(-(2k-1)/k)|xi|.

Only on the same proved section/domain does G=Gseed+t W_G yield the finite-parameter geometry contribution

    ||delta G||<=C t^(1/k)|eta|
               =C t^(-(k-1)/k)|xi|.

The source varies at order |delta lambda|, since q0 and the seed outgoing field already depend on lambda at t=0. It does not acquire the geometry factor t. Nor does the geometry formula include the direct response to a high residual. The complete residual/PDE interface in TRANSVERSE_RESIDUAL_AND_COST.md retains that response, actual normals, area, center, source and outgoing data.

A future branch from (P2) need not be the specific old arc containing S_base. Its binding must be proved, or it must be transparently designated as a newly selected OLD-SECTION branch. No protected region beyond that section follows from these local constants.

## Scope, first open arrow and reproduction

This report supplies a source-specific phase reduction and a hostile scope check of the actual N candidate. It does not prove M2/M3, advance t to1, or solve original CB/SC. Its physical local comparisons use the correct centered x3 functional; no old centered x3-z line carries a step.

Exactly one first open arrow for the transverse consequence: prove a quantitative nonzero g_u at an ACTUAL positive zero of the scalar reduction, from actual simple-root or signed nonlinear coefficient data. Then the full residual estimates still need to be executed at their correct domains as laid out in the companion interface.

Reproduce (P1)-(P3) by the two-column algebra above and the actual analytic d. The N enclosure's exact source and replay binding are in AUTHOR_C_AUDIT_OF_A_004.md. Review/service for this C report: NOT_SUBMITTED; no nonauthor acceptance is claimed. Corpus novelty beyond the directed predecessors is UNKNOWN.

Terminal verdict: CHECKPOINT.

## Later authorized candidate (chronological update)
The subsequent strict determinant-derivative candidate supplies the previously missing simple-root condition at author level. See AUTHOR_C_DERIVATIVE_AUDIT_005.md and SECTION_RESIDUAL_CORRECTION_BOUNDARY_006.md. The earlier rank-only reasoning and its boundary remain valid at their stated time. Fresh nonauthor review and service gates are not replaced by this update.
