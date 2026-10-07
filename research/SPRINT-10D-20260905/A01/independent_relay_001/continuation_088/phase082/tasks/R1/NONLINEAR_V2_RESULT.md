# R1 nonlinear results D and E — immutable version2 packet

Terminal verdict: CHECKPOINT.

RH_MODE=RETHLAS_ONLY. History-aware author; no independent verification claimed. Original whole problem: UNRESOLVED.

## Exact scoped results

D (`NONLINEAR_RATE_BARRIER_PROOF_V2.md`): at the explicit actual radial same-data pair with the full resonant shell eigenspace retained, no exact full-data graph pair under incidence Iε=(1−ε)I0+εp_d has C^(m,α) size O(|ε|^γ) for any γ>2/3. This excludes static sequences without assuming a differentiable path. The γ>3/4 calculation remains as a valid weaker estimate.

E (`ACTUAL_ONE_STEP_CONTRACTION_PROOF_V2.md`): explicit real finite-harmonic graph corrections have size |ε|^(3/4−o(1)) and ACTUAL complete far-field residual at most |ε|^(3/2−o(1)). The ratio to the undeformed pair's nonzero order-|ε| residual tends to zero. Every incoming plane mode and every actual response mode is retained. The residual is nevertheless nonzero for all sufficiently small ε, by D.

## Dependencies and repair

The proofs give the actual seed fields and normals, full real two-wall modal system, fixed-domain analytic physical solution map, quantitative Taylor remainder, explicit spherical Bessel estimates, factorial cutoff selection, and admissibility of the corrected obstacles. The outer-trace Taylor bound gains one factorial against arbitrary far-field noise, improving D to 2/3.

Both independent reviewers requested that the material/Eulerian identification be explicit. Version2 now proves that the pulled-back derivative dot u has zero inner trace, while the physical derivative w=dot u−(Ef)·∇U0 has trace−fq. The collar extension vanishes near the outer sphere, so w=dot u there; the fixed-outer Taylor remainder and physical modal columns therefore refer to the same derivative. E explicitly cites this exact D version and repeats the bridge.

All version1 bytes are preserved. The build script refuses to overwrite version2 files. Kirsch1993DomainDerivative, Theorem2.1 and Remarks(a),(b), DOI10.1088/0266-5611/9/1/005, was read with its complete primary proof and is precisely stated in D; the stronger analytic remainder is proved directly and is not attributed to the first-derivative theorem. The root unequal-outgoing identity is credited as author input and independently derived; no carrying verdict is used.

## Reproducibility

`nonlinear_exact_checks.py` ran with the existing permitted interpreter, exit0. `nonlinear_exact_checks.log` records 496 exact positive-Hankel coefficient checks, 30 rational two-wall identity/inverse checks, determinant signs, cutoff gaps and exponent arithmetic. These support finite algebra and are not a PDE numerical certificate. Complete analytic proofs are the two version2 Markdown files. No solver, install, service, verifier, Git, Goal or descendant calls were used.

## First open arrow

Control subsequent actual nonspherical two-wall residual corrections so that they remain admissible and converge to full data equality while escaping the excluded graph-size rate. The present construction supplies one nonlinear correction only. No path to ε=1 and no original coefficient-one-plane counterpair or arbitrary-pair uniqueness theorem follows.
