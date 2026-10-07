# PHYSICS review: R4 actual finite-azimuthal response, v3

Exact statement: tasks/R4/STATEMENT_v3.md, SHA256 53BB4474A960F8201C8A085AF6DF2FCA22618BCD1EB49AB721BBF75CA575E9C4.

Exact proof: tasks/R4/PROOF_v3.md, SHA256 7AFFF0B07B317CE903AF7FA66B7657D6D45B4E68D82C8A0EDA3940FA78145254.

Both were read in full after the independent source attacks and ring review. This is a nonauthor review of physical assumptions, true domains, whole-wall data, outgoing behavior, and the direct original-pair consequence. The resultant/root argument was also checked in context, but the separately assigned geometry/algebra reviewer remains an independent check. No service or verifier was called.

## Review recommendation

No critical physical-domain, incidence, source, regularity, or quantifier gap was found in A--C as stated. The supplied proof supports a precisely scoped submission. It does not establish uniqueness for arbitrary original obstacles or the remaining aligned rotational pair class.

One editorial correction is required before a new frozen integration: the header inside PROOF_v3.md still says "STATEMENT_v2(A)-(C)". This report binds the actual v3 bytes and the v3 A--C statement; the stale header does not change the mathematics but should not enter an ambiguous service packet.

## A: exact differential identity on the actual response

The hypothesis is P_J(L)U=0 on a nonempty open subset of the TRUE connected exterior of an ACTUAL sound-soft obstacle. It is not finite far-field matching, finite multipoles, or an approximate angular truncation. The later projectors act on this exact field, and all radial/polar degrees remain unrestricted.

The local differential operator L=[a cross(x-o)] dot grad commutes with Delta on every open set, irrespective of whether the whole rotation orbit stays fluid. Its iterates use only local actual derivatives. Therefore P_J(L)U solves Helmholtz in G_D, and its open zero propagates through that connected exterior. Nothing is evaluated at a rotated point inside the obstacle.

For a nonaligned incident direction, beta=[a cross(x-o)] dot d is a nonzero linear form in x-o. The top homogeneous term in P_J(L)p is (ik beta)^(2J+1)p. On a suitable ray from o it grows in magnitude as r^(2J+1); lower-degree terms cannot cancel it for all large r. In contrast P_J(L)s=O(r^-1). The latter is legitimate for arbitrarily high FIXED J: outside a sphere centered at o, L is a smooth angular derivative at fixed r, and differentiation of the two-density outgoing Green representation preserves the 1/r order. This proves alignment without replacing, varying or normalizing the original incidence.

After alignment, Lp=0 exactly, even when o is off the origin. For m!=0, Pi_m(0)=0, so v_m=Pi_m(L)s is outgoing; v_0=p+Pi_0(L)s retains precisely the original plane with coefficient one. Every v_m is smooth to every original wall because it is a finite Cartesian differential expression in the actual U, which is smooth from its physical side. The v_m generally do NOT individually have zero wall traces, and the proof never assumes they do.

## The transverse-wall argument remains in genuine fluid

On a physical patch where b dot nu_D!=0, choose the sign of time that enters the exterior. The flow map from a small patch times a sufficiently short one-sided interval is a local diffeomorphism onto an open subset of G_D. Any transport identity is integrated first between positive interior times and then passed to the smooth boundary limit. No continuation through the obstacle is involved.

At the wall, the total sum U=0 gives F(1)=H(1)=0 and hence zero resultant; it does not require a mode-by-mode zero trace or a nonzero physical normal derivative. The resultant is real analytic on G_D and constant along the local rotational flow, so zero on the wall propagates to an open fluid set and then throughout G_D by the ordinary real-analytic identity theorem. This step does not claim the resultant is itself a Helmholtz solution.

The exact extremes M,N are globally retained nonzero modes. At the chosen far-field direction their leading outgoing amplitudes are nonzero. Real analyticity of these amplitudes follows by angular differentiation of the compact-sphere exponential kernel; zero amplitude would force the outgoing eigenfield to vanish by Rellich on the true connected exterior. Thus the common-root interpretation at large radius is not corrupted by artificial zero degree padding or roots at zero/infinity from vanished extreme coefficients.

Most importantly, the original plane survives in

    eta(r)=exp(ikr)/p(o+r theta)
          =exp(ik r(1-theta dot d)-ik o dot d).

Since theta!=d, it assumes every unit complex phase at arbitrarily large radii. Dividing by p at this fixed ray is just algebra with a known nonzero value, not a physical rescaling or new incidence. This variable relative phase is the physical information that makes the resultant contradiction stronger than a bare polynomial common-root statement. The proof expressly treats off-unit-circle roots, both escape directions, both one-sided degree cases, and both exceptional phases. I found no hidden substitution of unit-circle roots for general complex roots.

Once b is tangent to the ENTIRE compact physical boundary, its flow preserves that boundary by uniqueness of the smooth ODE. An interior orbit cannot reach the boundary at a first time, because applying the boundary-preserving reverse flow would put its initial interior point on the boundary. Hence the whole open obstacle is rotation invariant, with all components and topology retained. After this conclusion, and only then, U(R_t x) is compared with U(x) on the same true exterior. Alignment preserves p exactly; the outgoing remainder stays outgoing under this rigid motion. Exterior Dirichlet uniqueness gives LU=0.

## B: whole chamber, multiplicity and actual boundary data

The chamber Omega is a nonempty bounded smooth rotational domain contained in G_D. Its boundary may touch the physical wall, and the given smoothness of U up to the WHOLE boundary and zero trace put U|Omega in H_0^1(Omega). At physical portions this is the original one-sided trace; at interior portions it is the actual field value. No extension through the original solid is needed.

The Dirichlet eigenspace at k^2 is finite dimensional by compact embedding on a bounded smooth domain. Rotations preserve Omega and the Dirichlet energy, so they act unitarily on this entire finite-dimensional space. Their commuting skew-Hermitian generator can be diagonalized; 2pi periodicity gives integer eigenvalues im. This argument includes all eigenspace multiplicities. For every eigenvector,

    ||Lv||_2^2 <= R_perp^2 ||grad v||_2^2
                = k^2 R_perp^2 ||v||_2^2,

so every integer m satisfies |m|<=floor(kR_perp). Thus the exact P_J annihilates the entire eigenspace, not a guessed selected mode. Its open identity on Omega propagates in the actual G_D and invokes A. Internal eigenfrequencies cause no inversion, no DtN single-valuedness assumption, and no failure of this argument.

All chamber walls occur in H_0^1 and in the energy identity. There is no deleted artificial cap or implicit finite intersection decomposition.

## C: direct consequence for the stated original-pair class

The closures are separated: closure(A) lies compactly in B and closure(C) is disjoint from closure(B). Therefore the whole shell Omega=B minus closure(A) is true fluid for D1=A union C and is disjoint from C. Its boundary consists of the complete boundary(A) and boundary(B), with no unresolved touching set.

If the actual U_D1 were zero on all of boundary(B), it would have zero data on both complete shell walls. B would force alignment and rotation invariance of D1. Since A is invariant and C=D1 minus closure(A), this also forces invariance of C. This contradicts exactly the two alternatives in statement C. A continuous trace that is not identically zero on a compact smooth surface has strictly positive L2 norm; no pointwise nowhere-zero conclusion is asserted.

If the far fields were equal, the comparison domain is legally all of G_D2: D1 is contained in D2, G_D2 is connected by original admissibility, and both fields are defined there. Rellich outside a large sphere followed by continuation in G_D2 then forces equal traces on the ENTIRE boundary(B). The zero trace of U_D2 contradicts the preceding result. No bounded hidden common-fluid component is included without justification, and no evaluation in C occurs.

The common C remains a genuine material obstacle with its own actual zero wall and normal source. It is not filled, deleted, made a source-free region, or replaced by a ball. The assumptions allow arbitrary separated C satisfying original admissibility; only continuous rotational invariance is tested.

## Foundation audit, source signs and exposure

I read all of staged_continuation/terminal_stage_20260926d/carrying_inputs/B4_CARRYING_FOUNDATIONS.md, SHA256 A628F01CAB6EFEDDB9D38BC2A651AB164D36BC1B0F923DC4F3AB0A423A2B04FA. F1 supplies actual wall regularity, F2 supplies interior real analyticity on the legal domain, and F3 supplies the complete two-density Green representation, outgoing expansion, Rellich and direct exterior uniqueness. The extension from its explicitly written first derivatives to any fixed angular derivative follows by differentiating the same separated compact-sphere kernel, as reconstructed above.

The historical phase059 file named by R4 was not independently inspected by this reviewer. Its old verdict is not a premise. The reused chamber argument is reproduced completely in R4 section 7 and has been checked above; the needed fixed-obstacle foundations are in the staged full B4 text just identified.

For zero extension of a field with nonzero trace g, the source is integral[partial_nu w psi-g partial_nu psi], with nu from solid into exterior. R4 states this correctly. The actual U has g=0 on every component. The differentiated v_m would retain their value/double-layer terms if extended; no such extension is used. The outer relation remains (partial_r-Lambda_out)U=(partial_r-Lambda_out)p. Hence the proof does not accidentally impose outgoing conditions on the total field.

Native theorem search was actually called for the finite-response rigidity statement. It returned three mismatched results about elasticity, cylindrical Radon transforms and electromagnetic polyhedra. None is imported or used. Raw return is R4_SEARCH_RECEIPT.json. The review relies on the explicit proof and the precisely identified staged foundations, not search snippets.

## Scope and first open arrow

A is conditional on an EXACT differential identity of the actual full field. B derives that identity from a whole rotational zero chamber. C applies it directly to a specified class of original nested pairs with arbitrary separated common C. These are legitimate physical statements and do not replace the full original target by a finite-mode toy problem.

The still-aligned, fully rotational cases are not resolved. No argument here gives every arbitrary original same-data pair a rotational chamber or an exact annihilator. Such an implication must not be appended to the theorem.

First open arrow: the arbitrary original pair admits a complete controlling zero-wall mechanism without the rotational-chamber hypothesis, or can be excluded without that hypothesis.

Terminal verdict for the original-task lane: CHECKPOINT.
