# Failed stronger endpoint construction: the four half-arcs matter

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Status of the tested endpoint assertion: inconclusive. This record preserves attempts that do not meet its hypotheses.

## Exact assertion being tested

At a transverse switch there are two complete smooth original wall germs, hence four half-arcs. The actual field glued on the union of the two fluid sides vanishes on all available traces of both complete wall germs. The union has angular opening greater than pi. Two independent real phases have distinct finite vanishing orders. The desired endpoint conclusion is a full analytic Helmholtz germ through the omitted sector. A construction retaining only the two half-arcs bounding the common exterior sector does not test this assertion.

## Attempt A: solve in a flatly perturbed right-angle sector, then reflect

1. Choose two curves bounding a quadrant, analytic away from the vertex but with a nonanalytic flat perturbation at it.
2. Seek two Dirichlet Helmholtz solutions in the quadrant, with leading orders two and four, using corner regularity and chosen outer boundary data.
3. Continue each field across either analytic positive half-arc into the two neighboring sectors.
4. Declare that the continuations vanish on the same two negative half-arcs, producing the required complete walls.

First unpaid line: step 4. Even if steps 2 and 3 were supplied with all regularity estimates, Helmholtz reflection across a curved analytic arc is not the harmonic pointwise odd-reflection formula. A common zero arc on one side is not thereby mapped to a common zero arc for both continued fields. Their negative-branch zero curves can separate by flat terms. The argument must establish the full four-half-arc matching, rather than infer it from common leading jets. No theorem about corner expansions was imported, and no existence claim for this proposed construction is asserted.

## Attempt B: conformally transplant a harmonic example

Write physical z=Z(w), with a conformal map close to a linear map by a sector-holomorphic flat perturbation. The transformed Helmholtz equation is

    Delta_w U+k^2 |Z'(w)|^2 U=0.

The harmonic common-factor construction ignores this variable coefficient. Its preservation under holomorphic composition is specific to the zero potential. Making the potential separable is an extra restrictive equation on Z, and making it symmetric across both straightened axes is likewise an extra equation. Neither follows from conformality or flatness. The exact transmutation defect in COMMON_FACTOR_DRAFT_003.md exhibits the failure concretely.

## Attempt C: solve the quotient equation independently

Given one real Helmholtz solution u with two zero curves, solve div(u^2 grad r)=0 and put v=ur. This does produce a second Helmholtz solution wherever the product is smooth and the equation is valid. However, a weighted weak solution constructed separately in the nodal sectors need not have matching smooth traces and derivatives across the zero curves. The vanishing weight does not enforce this matching. The full original problem requires one smooth v on each original fluid side, so independently assigned weighted sector solutions are not admissible. The first unpaid line is global smooth matching of r across both complete zero curves, including the critical vertex.

## Attempt D: infer analyticity from formal common-factor identities

At a right-angle switch, writing u=rho_1 rho_2 a and v=rho_1 rho_2 b is legitimate only after proving the smooth divisibility and controlling any additional nodal factors. Even if a is nonzero and all Taylor coefficients of a,b and the walls are compatible with the Helmholtz equation, a flat change of the walls is invisible to those coefficient relations. Formal compatibility does not prove convergence of the jets, or eliminate the flat remainder. A proof would need a quantitative continuation or unique-continuation theorem for this coupled free-boundary system. Regular-zero quotient estimates do not provide it.

## Scope and next executable attack

None of A--D refutes or proves the positive-k endpoint assertion. They identify the same exact missing condition: simultaneous smooth matching of both phases on all four wall half-arcs. A meaningful next local probe is to derive the coupled reflection/quotient compatibility operator and test whether a nonzero flat perturbation can satisfy it. A meaningful independent global probe retains the compact actual difference and all hidden cross traces, rather than assigning eigenfunctions to individual cells.

## Reproducibility

Draw the two crossing original wall germs and mark the four rays and three available fluid sectors. Track which zero traces have actually been constructed after each continuation. In the conformal attempt, apply the two-dimensional conformal Laplacian transformation directly. In the quotient attempt, compute L(ur)=u Delta r+2 grad u dot grad r and inspect the missing interface matching.
