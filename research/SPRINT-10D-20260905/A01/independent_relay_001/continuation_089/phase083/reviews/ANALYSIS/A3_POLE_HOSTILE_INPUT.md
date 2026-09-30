# Exact pole analyticity concern

NONAUTHOR finding prompted by ROOT_CONTROL after the initial tail-modulus review. The prior numerical tail checks establish bounds, not analyticity. No full A3 acceptance has been issued.

The first false literal line in the reviewed A3/PROOF.md section 4 is the phrase: `the analytic square-root chart satisfies`. The preserved exact source is A3/PROOF_v0_prefreeze.md, line 97, SHA256 77627a962a72001c36ea4db6655bd4f506fce02d74fc49a2d684709b4b45449e; a copy is retained in independent_a3/author_PROOF_v0_prefreeze.md. A holomorphic square root of 1-z^2 does not exist in a neighborhood of either z=1 or z=-1, because its zero has odd multiplicity. The meridian Cauchy disks include these poles. Calling this a holomorphic chart cannot justify Cauchy's remainder theorem there.

The finite scalar jet object is explicitly written in terms of regular or outgoing radial functions composed with the polynomial r(z), multiplied by P_n(z). Its analyticity can be checked without a square-root coordinate. The remaining proof obligation is to connect the complete Herglotz modulus estimate to that scalar analytic object across both poles, with the complete omitted tail and radial derivative controlled. Author has been asked to provide its own exact replacement argument. This reviewer is not supplying a coauthored proof repair.

The earlier conclusion that the displayed complex value/radial tail inequalities hold remains an arithmetic finding. It must not be promoted into a completed pole-analyticity proof. The ongoing independent execution likewise cannot resolve this analytic issue.

## Author-owned repair read at 05:04 UTC

The preceding exact phrase belongs to the preserved earlier draft, not the latest repaired text. The author supplied an explicit branch-free passage in PROOF.md section 4, read at SHA256 fd9a3d3162fb15e80632bf2681c54423d2610b64e4dc592cf414bd18a51528cc. The witness has finite global Legendre degree, so its complete Herglotz field is a finite sum of global solid-zonal expressions. The recurrence defines Z_n(Y,T) as a polynomial, and the regular radial power series defines j_n(rho)/rho^n as an entire function of T=rho^2. Substitution of polynomial Y(z),T(z) is therefore analytic across both poles. Differentiation with respect to the independent local radius has the same property.

The finite LOCAL regular sum is directly analytic as j_n(r(z))P_n(z); the outgoing sum is analytic because r(z) stays nonzero. The complete local series converges normally by its factorial estimate and agrees with the global expression by analytic continuation of the real expansion. The square-root values are used only to bound the entire field pointwise. They are not asserted to be an analytic coordinate. This author-owned replacement closes the identified pole gap. The independent physics reviewer has been asked to inspect the same passage. No reviewer-authored repair is being certified.
