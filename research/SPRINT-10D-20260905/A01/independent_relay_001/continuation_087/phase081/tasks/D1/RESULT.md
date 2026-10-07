# C087 D1 focused author result

Terminal verdict: CHECKPOINT

Original target status: UNRESOLVED. RH_MODE=RETHLAS_ONLY. HISTORY_AWARE NEW_CONTEXT. Configured gpt-6-astra/ultra; effective backend UNVERIFIED. AUTHOR_RESEARCH, NOT_FORMALIZED, no independent verifier called.

## Claim and hypotheses

This packet tests a full counterpair construction mechanism: two hybrid Helmholtz quadrature domains with a common compact source might supply one outgoing field and two complete physical zero walls. Throughout the target remains the fixed positive k, fixed direction d, coefficient-one plane, full complex far field, every smooth boundary component, and connected true exteriors. No geometric restriction is imposed on the original claim.

The following route statements have complete author derivations in DERIVATION.md:

1. Exact positive hybrid quadrature domains can share a full outgoing exterior potential without supplying even one physical complex zero wall. An explicit two-ball construction uses one positive point measure and positive whole-surface densities. It is an auxiliary construction test, not a sound-soft pair.
2. Returning to the exact original plane and fixing C=256, a complete analytic zero wall of the imaginary part exists, but the full field has modulus greater than 251/5 everywhere on it. The candidate's entire complex zero set is only finitely many circles/poles. This rejects the attempted one-phase repair globally for this candidate.
3. For any compact distribution mu inside a proposed solid and any real vector a, the free-space field q=-Phi_k*((partial_a-ik a.d)mu) has zero forward amplitude. The optical identity therefore forbids this field from being the response of ANY nonempty actual admissible sound-soft obstacle. All source terms are retained.
4. For a nonempty actual background C, the outgoing Dirichlet Green response instead has forward coefficient (4pi)^(-1)<mu,(partial_a+ik a.d)u_C^s(.;-d)>. For nonzero a the retained function is nonzero somewhere in every exterior open set. This proves that the free-space obstruction does not extend by erasing the background response.

Items 1-2 are exact auxiliary global fields and walls. Item 3 is an obstruction to a proposed physical realization for arbitrary geometry. Item 4 uses an actual physical background and an auxiliary source correction; it does not realize added obstacle walls.

## Full proof, failures, and dependencies

DERIVATION.md contains the spherical layer integration, compact distribution identity, exact conversion back to fixed k,d, whole-wall implicit-function proof, global zero-set classification, interior eigenfield density correction, complete differentiated surface/dipole sources, optical obstruction, and exact retained-background Green calculation with nonvanishing proof.

The first false conversion is:
    w=0 on the quadrature wall => p-Phi*mu=0 on that wall.
The explicit construction disproves it, with trace modulus lower bounds 255 and 127 on the proposed two walls.

The first repair obtains an entire one-phase wall and fails the second phase by an exact lower bound. The next derivative repair both creates a dipole jump on the actual hybrid potential and fails the physical optical identity when used as a free-space source alone. Retaining the real physical background removes that forward-zero obstruction, but does not solve its new wall traces.

Dependencies are elementary Helmholtz layer calculations, analytic implicit function theorem, interior Helmholtz analyticity, direct exterior uniqueness/Rellich, and the exact sound-soft Green/optical/mixed-reciprocity identities. SOURCE_SCOPE.md gives the primary proof reading and exact scope. The quadrature papers' penetrable-medium theorems are diagnostic; no existence theorem for sound-soft walls is imported.

## Exact old-to-new scope

ATTEMPTS.md records the independently derived time-reversal closure and its subsequent deduplication against phase_078/tasks/R3. That mechanism is OLD, not C087 progress. Phase/vortex, complex-angle ball indicators, and transplantation were screened narrowly in memory and not claimed as new. No current sibling author draft was read.

The new main work here is the explicit common-source hybrid construction, exact original-plane return test, whole one-phase repair with uniform failure of its complex trace, and all-source physical conversion audit. Section 10 follows a disclosed root proposal; its retained-background nonvanishing proof is the executed follow-through. No priority claim beyond this packet is made.

## Exactly one first open arrow

Construct one common outgoing source response (with any physical background retained) and two distinct complete admissible new walls on which the SAME fixed-plane total field has zero COMPLEX trace.

Sections 7 and 10.3 state this as an exact sufficient counterpair criterion. They do not assert every original same-data pair has that common-source representation. No arbitrary source is pushed into a solid without a continuation proof.

## Reproducibility and terminal effect

Run the installed interpreter from the workspace:
    & 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/c018_original/C018_NATIVE_LEAD_001/phase_081/tasks/D1/exact_bounds.py'

The actual exact rational output is retained in exact_bounds.json and exact_bounds_stdout.txt. It audits constants in the analytic proof only. No discretized PDE, finite-mode equality, numerical certificate, or counterpair is claimed.

All cited PDFs, extracted texts, and the actual useful native theorem-search response are retained in this directory. CHECKSUMS.sha256 binds the packet. No child/model/verifier/control/Git/Goal/service/configuration/installation operation was called by this role.

The route reaches a researched new physical trace-realization impasse after executed repairs and exact hostile tests. It neither proves alternative A nor constructs alternative B.
