# C152 finite activation result

**Terminal verdict: CHECKPOINT.**

Activation C152_20261020T142647Z; RH_MODE=RETHLAS_ONLY;
history visibility V2_FULL_HISTORY. The original fixed-parameter P152
question is unresolved outside the explicit exclusions below. No exact
physical counterexample or surviving match has been constructed.

## Target and strongest completed physical information

For K={sum_j(x_j^4+x_j^2)<1}, D_rho=rho K and the original coefficient-one
plane exp(i kappa delta.x), the datum remains
g_K=partial_nuK U_K for the actual OUTER obstacle K.
The question is whether g_K belongs to the outer normal traces of the
COMPLETE shell eigenspace E_rho,kappa for any 0<rho<1.
All real walls, connected exteriors, Sommerfeld radiation, all modes
and all direction stabilizers are retained.

Put r_*^2=(sqrt(5)-1)/2, c_cube=pi^2/(4r_*^2),
rho_0=sqrt(2)/(5r_*). Native review001 returned correct for exactly
frozen claims1--5:

1. The complete spectral event set is finite, with
   sum_rho dim E_rho,kappa=N_<(K;kappa^2), including all multiplicities.
2. Every collision requires an H-equivariant injection
   2 C[H delta] into E_rho,kappa for the true signed permutation group H.
3. No collision occurs for ANY rho and delta if kappa^2<=19c_cube.
   For body-diagonal delta this extends to kappa^2<=24c_cube.
   The interval [4c_cube,19c_cube] has actual shell resonances at every
   frequency in it; the physical exclusion is not merely nonresonance.
4. For ALL positive kappa and ALL delta, 0<rho<=rho_0 is excluded.
   The actual annihilator ell_rho(h)=int_partialK conjugate(U_Drho)h
   kills the entire trace space and has
   Im ell_rho(g_K)=-kappa||A_Drho-A_K||^2<0.
   The resulting complete trace-distance lower bound is strictly positive.
   Strictness is established independently by the explicit quartic path,
   with the physical source tube and principal roots checked.
5. For each fixed delta, there are only finitely many physical collision
   pairs (rho,kappa) in every compact positive frequency band. Continuous
   collision branches are excluded; possible isolated pairs remain.

See [accepted scope](ACCEPTED_SCOPE_MAP.md) and the immutable
[statement](review_001/STATEMENT.md), [proof](review_001/PROOF.md),
and [acceptance](review_001/ACCEPTANCE.json).

## Historical scope and task-result mapping

The correct gluing interface and single-wave real/imaginary independence
are old G003/G004 and MATH-004/005 material. C143 packet002 already proves
a small-central-source exclusion for obstacles inside B_0.3; the present
small-rho proof is a specialized path and explicit radius increment.
C143 packet007 already implies finite-plane-sum wall rigidity. Its shorter
rederivation is not a new rigidity mechanism. The doubled representation,
sector consequences and joint physical finiteness are the scoped
increments in the supplied history. No worldwide-first claim is made.

| Task obligation | Evidence and outcome |
|---|---|
| Ordered spectrum, multiplicities, capacity, thin shell | RESONANCE_LEDGER.md; frozen claim1 |
| Full physical orbit, all stabilizers, correct incoming/outgoing separation | ATOMIC_AND_TWO_COPY.md; claims2--3 |
| Actual g_K, full trace, genuine nonzero annihilator | PHYSICAL_TRACE_MATCH.md and PHYSICAL_EXCLUSION_SMALL_RHO.md; claim4 only on its declared range |
| Complete analytic resonances and actual residual | JOINT_COLLISION_FINITENESS.md; claim5, compact positive bands only |
| Substantive isolated-survivor attack | ISOLATED_SURVIVOR_ATTACK.md and ACTUAL_OPERATOR_TEST.md; no decision of the surviving trace value |
| High-frequency alternative | HIGH_FREQUENCY_TEST.md; conditional, external actual unfiltered asymptotic unpaid |
| Exact physical realization | None; no fabricated zero, density, auxiliary illumination or geometry |

The main budget reached the complete physical trace after preparation.
Actual energy, shape derivatives, full time reversal and collision-space
operators were tested. Their failures are preserved, not hidden by the
restricted success.

## Exact survivor and single first open arrow

Let R_kappa be the exact finite event set. Remove rho<=rho_0 and every
event violating any doubled isotypic condition
mult_sigma(E)>=2 dim(sigma^Stab(delta)); the accepted frequency bounds
remove the entire family when applicable. Call the remaining finite set S.
If S is empty the original parameter pair is excluded. S is not asserted
nonempty. If it is nonempty, fix

    rho_*=min S,
    I_*={n:lambda_n(Omega_rho_*)=kappa^2},
    E_*=ker(-Delta^D_Omega_rho_*-kappa^2), with ALL modes,
    f_*=U_rho_*K|partial K.

**First unpaid proposition:** establish

    Im int_partialK conjugate(f_*) g_K dS < 0,

equivalently that the full physical residual A_rho_*K-A_K is nonzero.
An exact zero would instead require a full matching/gluing certificate.
Neither alternative is supplied here.

The final operator alternative yields only invariance of the collision
space under corrected time reversal tau=J(I+i kappa F_K/(2pi)), tau^2=I.
It does not prove ordinary reflected-conjugation invariance J C=C.
An exact symmetric-unitary matrix countertest invalidates the inference
from unitarity, reciprocity and one common input. It is a logical
countertest, not a scattering counterexample. The Cayley inverse route
also lacks a proved common domain for an unbounded inverse.
Signed crossings and actual nonzero derivatives do not exclude isolated
returns. No new executable physical input closes these failures.

**Single next recommendation:** reopen the surviving block only when a
new actual-geometry/operator estimate can prove this nonzero pairing (or
provide exact matching). Do not spend another automatic activation merely
iterating the corrected time-reversal involution or signed crossings.

## Acceptance, operational deviation and closeout

Native run20261020T150810Z_7f88a519f936 started at15:08:10 UTC;
its correct return was bound at15:16:19.551187 UTC.
All ten dependency bodies were actually embedded in the consumed proof
field. Frozen bytes remain unchanged. No acceptance extends to later
derivative, operator or high-frequency drafts. No repair/re-review was
requested. No Lean/Horizon build or axiom audit is claimed.

The native verifier internally spawned three supplemental contexts.
The coordinator's execution audit records a peak of at least SIX active
roles against the authorized THREE, an execution violation. All children
completed by15:13:34.096 UTC; the parent completed at15:16:15.307 UTC.
The mathematical correct return is preserved separately from that
noncompliance. This author launched no helper and no additional review.
The coordinator contributed mathematics and is not the independent reviewer.

T0=2026-10-20T14:26:47.139Z; freeze priority22:26:47.139Z;
closeout priority23:56:47.139Z; hard stop2026-10-21T00:26:47.139Z.
Preparation and all work share this clock. Early closeout follows the
user's instruction after the completed alternative assessment, not quota
exhaustion. Requested gpt-6-astra/ultra/priority; backend attestation UNKNOWN.

Native memory was not workspace-safe; append-only proof-facing files in
memory/c152 preserve the actual refusal and fallback. No Goal mutation,
process management, configuration/account change or GitHub write was
performed by this author. Live old Goal status is unqueried/UNKNOWN.
Final remote publication/readback is coordinator-owned and not attested
by this author; local evidence and checksums are provided.

Old Xi remains [b,b+s_tr], C0!=0. This homothetic family has C0=0 and
uses none of that transport theorem. There is no new middle, enlarged
Xi interval, general T_QN/CB decision, canonical promotion or automatic C153.
