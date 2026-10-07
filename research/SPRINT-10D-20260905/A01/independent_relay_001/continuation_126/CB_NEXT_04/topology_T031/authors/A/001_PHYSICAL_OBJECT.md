# A001 — common-field phase-circulation realization test

Role: independent AUTHOR A, not a final reviewer. Problem c018_topology/T031 / CB-NEXT-04; original lead reference 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. RH_MODE=RETHLAS_ONLY, history visibility=the current task, mandatory baseline, shared object, and explicitly named dependencies. Requested model/effort from assignment: gpt-6-astra/max; fork_context=false; actual backend UNKNOWN. No descendants or model requests are issued here.

## Proposed physical object, available to M/B/C

The shared object remains J031 exactly as in ACTUAL_OBJECT_AND_SPACES.md. This author tests its strictly nested, separated subcase through a **single common exterior Helmholtz field with two complete nodal walls**, with the geometry defined jointly by those walls rather than by choosing an arbitrary shape and postulating an inverse.

Unknowns are two lawful smooth bounded materials with closure(D1) contained in D2, two distinct connected complete boundaries Gamma1/Gamma2, and U=p+s on the true connected G1, where p=exp(ik d.x), coefficient one, and s is outgoing. Require U=0 on all of Gamma1 and all of Gamma2. The actual outer-obstacle field is U restricted to G2. Let Omega=D2 minus closure(D1). No values of an unknown physical field are used in another object's solid: U is the D1 physical field throughout Omega, while its restriction is used for D2 only on G2.

This is a sufficient construction subclass, not a reduction of nonnested CB to nesting. The proposed nonmultiplicative mechanism is to construct the complex amplitude/current in Omega with circulation, and continue its full Cauchy data to the original p plus an outgoing field in G1. Every wall is a whole nodal surface. No old source is multiplied or cut off; q1 and q2 would be obtained from the resulting complete field and the material-to-fluid normals. No pair, inverse, near-root or matching estimate is asserted.

## Complete J031 bookkeeping

If the field/geometry conditions above close, qj=partial_nu_j U on Gammaj are actual normals. Mathematical zero extensions Wj give H_j=p-Wj=S_Gammaj qj, with L Phi=-delta. Thus H_j=p in the entirety of Dj, and H1=H2 on the entire exterior of D2, in particular outside the enclosing sphere. The zero-extension representation is REUSE/IDENTITY, not the mechanism. It retains all densities and modes and deletes no resonance kernel. There is no hidden common fluid in this strict-nesting test; arbitrary hidden fluid in general J031 is not covered.

## First nonautomatic calculation to be tested

Where U is nonzero, write U=a exp(i theta), a=|U|>0. Euclidean Helmholtz gives

    Delta a+(k^2-|grad theta|^2)a=0,
    div(a^2 grad theta)=0.

These equations themselves are REUSE/IDENTITY. The proposed new test is whether a bounded, two-wall chamber can carry the required phase without zeros or topological circulation. If theta is a single-valued real function with sufficient weighted integrability, testing the second equation against theta, with all boundary limits paid, gives integral_Omega a^2|grad theta|^2=0. Then U has constant phase in an open chamber; interior unique continuation makes the whole true exterior field constant phase, contrary to the fixed plane plus a decaying outgoing tail. This would reject an entire irrotational phase-lift construction class without guessing geometry.

The first gap to check is exactly the boundary/zero-set justification: a global phase lift need not be bounded near a zero, and circulation around vortices need not vanish. No exclusion of vortices, multiplicity, or general CB follows merely from the displayed identity. Numbered follow-up derivations will either prove the required limit under explicit assumptions or exhibit its failure.

## State and scope

Correctness: proposed test, not yet a frozen theorem. Targeted novelty: unassessed; amplitude/current equations are standard. Actual state/range: none yet. Terminal contribution: J031 and CB/SC remain unresolved. This file is an early shared physical-object record, not a final result or a review submission.
