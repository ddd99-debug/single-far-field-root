# C2 result

Terminal verdict: CHECKPOINT.

Original full-class fixed-plane problem remains UNRESOLVED. No actual bounded global component or legal distinct equal-far-field pair was constructed. No verifier was called.

## Proved scoped segments

1. The classical rough comparison, hidden-pocket inclusion and H01 step already occur in Stefanov–Uhlmann Proposition 1 and Ikehata arXiv:1912.05139 Section 1.1. Ikehata also explicitly reviews the independent-conjugate/two-real-phase argument. `SHORT_PRIMARY_AUDIT.md` gives exact definitions, hypotheses, proof scope and mapping to C081. There is no novelty claim for these classical entries.
2. Given an ACTUAL bounded global nonzero component V of the original physical U, filling closure(D) union closure(V) and all bounded complement pockets gives a regular-open enlarged D+ with connected exterior H. The restricted actual field U|H preserves the coefficient-one plane, outgoing part, and full complex far field exactly. Whole zero trace and local H01 are proved without assuming a regular new boundary. This is an exact rough enlargement, conditional on actual V.
3. If the filled outer boundary has no critical complex zero, it is automatically one-sided smooth: an interior regular real-phase sheet must be a complete common zero sheet, since any nonzero crossing would join V to H; nonzero old-wall normal derivative supplies a zero-free collar and prevents a seam. Under this explicit condition D+ is a legal original counterpair partner.
4. The entire analytic field J1(a rho)e^(i phi)sin(bz), a=b=k/sqrt(2), has a bounded GLOBAL nonzero punctured-cylinder component but no compact C1 zero hypersurface anywhere. An exact rational series certificate proves existence of the required first Bessel zero. Its filled cylinder has critical cap/side seams, and exact smoothing is impossible. The same entire germ cannot match ANY original fixed-plane/outgoing physical field, by its whole zero plane at infinity. This is a diagnostic counterexample to automatic zero-wall smoothing, not a physical counterpair.

The complete statements, hypotheses, derivations, dependency boundary and failed inference are in `PROOF.md`. Executed exact source and stdout are `bessel_exact_test.py` and `bessel_exact_stdout.txt`. Native search results and primary copies are retained in this task directory.

## Exactly one first open arrow

The actual fixed-plane/outgoing condition controls or excludes the critical-zero separator on the filled outer boundary of a bounded global nonzero component.

For an already actual V, physical matching is inherited by restriction; the unresolved enlargement issue is admissible zero-boundary geometry. For an abstract cavity or eigenfield, complete fixed-plane exterior Cauchy matching remains an earlier requirement and is not supplied by the filling argument.

## Concrete next test

In any proposed actual-field construction, locate the ENTIRE filled outer boundary and test ∇U=0 on its new zero pieces and h=0 on every old-wall contact. A noncritical bound over that whole boundary would finish legal enlargement by Section 3; a finite point sample or local vortex certificate cannot do so. If critical seams occur, inspect their complete analytic branches to seek a smooth exact continuation through the seam. The cylindrical example shows that branch switching cannot simply be smoothed. No numerical physical test has been claimed here.

## Execution boundary

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE; gpt-6-astra/ultra policy; effective backend UNVERIFIED. No descendants, external model calls, verifier, Git/Goal actions, software installation, other-device contact or current-peer-draft reading. Only owned C2 files and append-only native task memory were written.
