# C110 author C: first actual Laurent/domain derivation

AUTHOR_RESEARCH; unreviewed draft 001. Requested model gpt-6-astra, effort ultra; backend UNKNOWN. RH_MODE=RETHLAS_ONLY. Same problem c018_topology/T015 and topology Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611, predecessor T014. No model identity test or role spawn. Draft is append-only; qualifications will be appended or written in subsequent numbered records.

NATIVE_MEMORY_UNAVAILABLE: the root reports two memory_init calls denied with “MCP tool call requires approval, but approval policy is never”. No memory tool was retried by this author. Ordinary authorized results files are the record, not a direct-write replacement for native memory. A public theorem-search request in this author context returned the same approval denial; no endpoint workaround was attempted.

## Actual definitions and first derivation

Use a complete actual C105 zero state, with real t>0, actual field U=g+w, g=(1-t)q_z+t p, p=exp(ix3), and w its outgoing exterior-A solution. On complete walls A and B take material-outward normals and a=exp(-i chi)partial_nuA U, b=exp(-i chi)partial_nuB U. Write zeta=u+iv, v=1/10, R f=Re f-(u/v)Im f, S f=Im f/v. Then a=a_R+zeta a_I, b=b_R+zeta b_I, with the actual real components, not independently selected fields.

Put mu(w)=(w+w^-1)/2, D=log(1/Q)>0, A_alpha={exp(-alpha)<|w|<exp(alpha)}. Let a_R(mu(w)), a_I(mu(w)) be holomorphic on A_alpha, alpha>0, and let b_R,b_I have holomorphic lifts on A_beta, beta>D+alpha, with b_R nonzero throughout A_beta. These are explicit domain premises to be matched to C105, not an assumption that the newer C109 farther foliation is already valid at original S0.

Set M(w)=b_I(mu(w))/b_R(mu(w)). The actual ordered principal bracket is

    F(w)=a_I(mu(w))-M(w/Q)a_R(mu(w)).

It is holomorphic on A_alpha, since log|w/Q| belongs to (D-alpha,D+alpha), a subinterval of (-beta,beta). All lifts are reciprocal under w -> 1/w. If F is identically zero, the equations at w and 1/w give

    a_R(mu(w)) [M(w/Q)-M(Qw)] = 0 on A_alpha.

Provided a_R is not identically zero, the identity theorem removes this factor WITHOUT dividing at any of its zeros. Put v=w/Q. Initially M(v)=M(Q^2 v) on the entire annulus with log-radii (D-alpha,D+alpha). Both sides are holomorphic on the connected larger intersection

    A_beta intersect Q^-2 A_beta,
    2D-beta < log|v| < beta.

This intersection is nonempty because beta>D. Equality extends to it. If M(v)=sum_(n in Z)c_n v^n is its Laurent expansion on A_beta, both expansions converge on that intersection; uniqueness gives (1-Q^(2n))c_n=0 for every n. Thus M is constant. A proven nonconstant actual M therefore implies F is not identically zero.

The initial equality cannot be asserted merely at a circle where only one shifted argument is defined. Nor does a meromorphic quotient suffice for this Laurent proof: the full b_R reciprocal chart is a carrying premise. An a_R reciprocal chart is not needed.

## Actual physical nonconstancy: direct argument to be fully sourced

For the actual C105 q_z, q_z(x)=O(1/|x|) uniformly in real directions as |x| tends to infinity: it is a translated, phase-rotated finite sum of the regular spherical waves j0 and j3 P3. The actual outgoing w is also O(1/|x|). Therefore U=t exp(ix3)+O(1/|x|), with the SAME fixed plane, and t>0.

If b_I=c b_R for a real constant c on the whole real B wall, then its phase-normalized Neumann data lie in the fixed complex line (1+zeta c)R. The Dirichlet datum is zero. Boundary Cauchy uniqueness for the real Helmholtz equation gives that exp(-i theta)U is real in the connected exterior of B for the corresponding fixed theta. The same implication holds if a_R identically vanishes on A (its normal lies in zeta R). This uses the actual exterior field, never evaluation in the opposite solid.

But imaginary parts at x=r e1 first force sin(theta)=0, since x3=0 and the remainder tends to zero. At x=r e3, the imaginary part is then plus or minus t sin(r)+O(1/r), a contradiction along r=pi/2+2pi n. Thus no complete wall normal has fixed phase. In particular actual m=b_I/b_R is nonconstant on a legal reciprocal chart and a_R is not identically zero.

This proof does NOT call g a real source or a pure plane. It uses the precise decay of the actual auxiliary term and keeps its coefficient 1-t. For general entire auxiliary sources with nondecaying plane atoms, this argument would require a new hypothesis.

## Scope and next test

Nonidentical vanishing does not exclude zeros on the original selected width. To obtain finitely many forbidden radii on a compact width interval, that interval must lie strictly inside one common annulus of holomorphy for the fixed-state symbol, with all geometric prefactors nonzero there. The index, full kernel/cokernel and all low rows still have to be retained after changing width. Width change is not a new state or nonlinear step.

The downstream task is to insert this actual bracket into the exact ordered real Hilbert map, then test its physical source and second-order compatibility. Neither a real inverse nor new range follows here. Original S0's new far-level threshold is not certified. CB/SC remains unresolved.

## Source scope at this early save

Full reads: USER_TASK.md; T015.md; BOUNDARY_C110.json; H-full002 through007; C109 STATEMENT, DEPENDENCIES, ACTUAL_CORE_SOURCE_AND_STEP. Targeted manifest entries were read after an initial oversized manifest print was truncated. C105 STATEMENT / PROOF initial segment was partially displayed in a combined output and will be read separately before relying on the full arc/domain proof. C108 complete ordered derivation, C109 complete PROOF and C037 complete predecessor still need full reads. The absent separate C110_PHASE_SYMBOL_LAURENT_TEST.md is NOT claimed read.

No independent reviewer, proof service, formal proof, computation, numerical state or new source-control column is involved. Reproduce the displayed Laurent calculation on the stated domains and the two-direction physical phase test.

First open arrow: match all fixed-state analytic chart margins and the complete ordered-map realization, then establish source-relative real solvability with its nonlinear residual cost beyond the old arc.

## Additive independent check and predecessor correction

After this first draft was saved, the lead's DOMAIN_AND_CORE_TEST_001.md item3 was read in full. Its overlap (2D-hB,hB), initial subannulus (D-hA,D+hA), and identity-theorem removal of the nonidentically-zero a_R factor agree with the independent derivation above. No pointwise inverse of a_R is needed. This is an AUTHOR cross-check, not independent nonauthor verification.

C108 H003 and its actual C102 author-A PROOF predecessor (blob 7377b840f3691c2e5d778452fd0699ce8c662108) were then read in full. Actual nonconstant phase is OLD COVERAGE. The two-ray argument above is another proof for the narrower finite-solid-wave auxiliary source, not a new phase theorem. C108's repaired full ordered-symbol derivation and H003 countersequence were read in full; their old state scope and failed seed-bound repair are preserved.

The strictly earlier C105 state selection is prospective and remains the same proven arc. On a compact positive sigma interval below a retained inner normal width alpha, choose beta with D+alpha<beta below the retained outer normal width. C105 Part III(U4)-(U5), Part IV endpoint estimates and Part IX.7 fixed-space construction provide these actual normal/reciprocal domains in the old neighborhood. In particular the annulus in this proof is a domain of the actual NORMALS, not merely the geometric map. The newer far-level condition is separate and is not deduced from normal analyticity.

Next-file consequence: the true high operator has a single fixed-state annular symbol Lambda(w); its Fredholm index changes by minus the number of crossed zeros as width increases. That retains rather than removes new kernel/cokernel equations. The physical source and second-order core tests are in PHYSICAL_PHASE_AND_CORE_002.md. No standard Laurent/width lemma is offered as the stage's carrying result.
