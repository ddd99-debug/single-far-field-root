# A round2 — exact scope of the researched mechanism

Terminal verdict: CHECKPOINT. No matched pair, nonzero degree, or analytic real-control inverse has been established for the finite P2/P4 box. No exclusion of that box is claimed. CB and SC remain UNRESOLVED; verifier status is NOT_SUBMITTED.

Fix the original k,d,p. The finite-amplitude SC pair, complete parameter box, positive radii, gap >=69/(20k), and non-diagonal witness are defined in GEOMETRY_AND_EQUATIONS.md. The following author-side intermediate conclusions have been derived for the existence attack; they are not a replacement target theorem.

1. The complete actual nonlinear residual has the single-layer and all-order multipole formulas in that file, with the actual physical q1. Its scattered multipole remainder after order N is bounded uniformly by

       C_tail (87/110)^(N+1)/(1-87/110),
       C_tail=A_max Q_max/[4pi(16.5/k)]
                     exp(13.05^2/6+44.95).

   Here A_max bounds the actual inner wall area, and Q_max is the finite compact-family supremum of the actual ||partial_nu U1||_infinity, not a freely selected load. The proof gives the area bound and justifies Q_max. The plane term is retained exactly and the infinite remainder is not set to zero. REAL_CONTROL_COMPATIBILITY.md gives the exact finite-amplitude real phase/magnitude equations, complete geometric zero-tail constraint and a radial-integral response-tail bound; no right inverse or root follows from these formulas.

2. In this even radial family a hypothetical match requires at least two real axisymmetric shell kernel directions in each equatorial parity sector. This follows from the actual source, not from an assumption of simple or symmetric shell eigenvalues. It is only a diagnostic of a proposed even/odd resonance starting seed; a four-dimensional kernel would still not prove matching.

3. For any actual axisymmetric outgoing field with standard spherical coefficients B_l define

       R_c=(1/k) limsup_(l->infinity) [(2l-1)!! |B_l|]^(1/l).

   This is the infimum centered radius outside which that same outgoing field admits a regular Helmholtz continuation. Exact matching with an inner member of the stated box necessarily gives R_c for the outer body's original-plane scattered field <=13.05/k. This is a source-specific all-order condition; smooth or analytic outer trace alone does not prove it.

4. The proposed generic starting step "an analytic outer body with this analytic original plane can automatically be continued to an inner enclosing sphere" is false. For the ACTUAL unit-plane scattering solution of B_(40/k)((20/k)d), the scattered field extends to the punctured space with a nonremovable singularity at its center, and R_c=20/k about the original origin. The ball contains B_(20/k)(0), but its original-plane field has no regular continuation on all {|x|>14/k}. All spherical modes and the phase fixed by the original p are used in the proof. This is a counterexample to that construction premise, not a claim that the P2/P4 family is impossible.

The exact concentric annulus transfer used in testing analytic control spaces consumes analytic width log(8/7) between radii14/k and16/k. Its source-specific plane component DOES lie in its range; generic analytic non-surjectivity cannot be used to reject the actual plane. The remaining real-wall and nonspherical continuation conditions are not bypassed.

5. The requested focused bypass test uses the actual centered sphere R=40/k, whose scattered response has R_c=0. CENTERED_SPHERE_SEED_TEST.md proves that the center has no finite polynomial singularity order, that the complete total-field flux on every sphere is exactly zero, and that any smooth enclosing zero wall would have to be axisymmetric. These facts do not exclude or construct a nonspherical zero wall. Only a spherical inner wall is excluded by the high-order radial energy identity.

First open arrow for the selected continuation-bypass seed test: establish or exclude a smooth closed interior common zero wall of the complete actual complex centered-sphere field (R=40/k) enclosing its center. No spherical-wall assumption is allowed. This work does not resolve that arrow. In the P2/P4 family its own earlier condition R_c<=13.05/k remains unproved; the centered bypass does not transfer that condition or a seed to this family.

The full C033 source with the pinned hash was read. E and the crossing-angle restriction are historical and receive no duplicate submission or new-contribution label. The first confocal packet remains byte-frozen.
