# Narrow audit of external standard dependencies

This audit was prepared after STATEMENT.md, PROOF.md and AUXILIARY_VORTEX.md were frozen for the parent's fresh-verifier submission. It does not alter those inputs. Public sources were opened and their specified passages read on 2026-09-08. No broad novelty search was performed.

## Rellich and the bounded discrepancy construction

The used Rellich statement is: an outgoing Helmholtz solution outside a ball with zero full complex far field vanishes outside that ball. With the common plane cancelled, it applies to u_1^s-u_2^s.

[Stefanov–Uhlmann, author manuscript, proof of Proposition 1, p.3](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) explicitly invokes this implication and then constructs a bounded Dirichlet discrepancy domain despite trapped components of the common exterior. The same passage flags its potentially nonsmooth boundary and the required H1_0 justification. Thus neither the discrepancy-domain construction nor that regularity concern is claimed new here. Our amplitude-cutoff proof supplies the H1_0 step directly. The paper's local-volume uniqueness theorem is not used as a premise.

## Interior analyticity and regularity at the original boundaries

[Hunter, Notes on Partial Differential Equations](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), Theorem 2.10, printed p.24, states that C2 harmonic functions are real analytic. Corollary 2.11, printed p.25, gives continuation on connected domains. For Helmholtz, the direct lift H(x,t)=exp(kt)U(x) satisfies Delta_(x,t)H=0. Apply the harmonic result to its real and imaginary parts and restrict to t=0; the identity theorem gives the used continuation.

The same notes, Theorems 4.30–4.31 and Corollary 4.32, printed pp.115–116, give higher Sobolev and smooth Dirichlet regularity on smooth bounded domains. To localize our exterior field, multiply it by a smooth radial cutoff equal to one near the original obstacle and zero near a large outer sphere. Its commutator forcing is smooth in the intervening annulus; the remaining forcing is k2 times the cutoff field. Repeated elliptic regularity and Sobolev embedding give bounded first derivatives on compact subsets of the original closed exterior. These theorems are not applied to the rough discrepancy boundary.

## Zero-set and cutoff details proved here

The ancillary analytic zero-set fact needs no additional unexamined theorem. For a nonzero real-analytic scalar function f on a connected domain, every zero has a first nonzero derivative of some finite order m. A derivative g of order m-1 then satisfies g=0 and grad g!=0 at that point. Thus the zero set of f is covered by the regular zero sets of countably many derivatives of f. Each is locally a smooth hypersurface by the implicit function theorem and has measure zero. For complex U, choose a nonzero real or imaginary component. This justifies the negligible zero-set step in the explicit H1_0 approximation.

No external lifting theorem is hidden in the phase argument: local smooth arguments give integral periods in 2 pi Z, and zero periods give a global phase by path integration, as proved in PROOF.md. The amplitude cutoff has compact support on each selected nonzero component separately. The test with T_M(phi) then removes a bounded-phase assumption.

## Scope of the audit

The cited primary paper establishes the standard scattering/discrepancy setup, not our phase-period conclusion. Hunter's author-hosted notes substantiate only the classical regularity and continuation dependencies. The phase-energy and auxiliary-vortex arguments remain the frozen candidate's own proofs and require the parent's fresh check. None of these sources establishes original full uniqueness or the existence of a physical equal-data pair.

## Separate sphere-source search, no imported theorem

A narrow search for physical sound-soft-sphere phase vortices returned mainly changed-incidence, Neumann, electromagnetic, or coherence-singularity models. For example [Schouten–Fischer–Visser (2019)](https://opg.optica.org/josaa/abstract.cfm?uri=josaa-36-12-2005) concerns partially coherent light and scattered-field coherence, so its phase singularities are not imported as pressure-release-sphere total-field zeros. No existence or absence theorem for the physical vortices was extracted from this search.
