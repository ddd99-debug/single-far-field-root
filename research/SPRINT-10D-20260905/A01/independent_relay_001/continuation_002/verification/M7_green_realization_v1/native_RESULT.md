# Scoped proof verification

Run: `20260908T133801Z_518aa30edffb`  
RH_MODE: `AUDIT_RH`  
Terminal verdict: `PROVED`  
Verification JSON verdict: `correct`

This is an independent informal mathematical audit of the submitted M7 source-family exclusion theorem. The terminal verdict applies only to that submitted statement and its far-field appendix. It is not a root promotion of canonical claims, a formal proof-assistant certificate, or a resolution of the unrestricted original problem.

## Statement and hypotheses

The exact submitted statement and proof are preserved in the existing [prompt.md](prompt.md). Fix k>0, a unit vector d, and the coefficient-one incident wave p(x)=exp(ik d·x). The source integral uses the outgoing kernel exp(ik|x-y|)/(4pi|x-y|), the stated closed north hemisphere, and outward spherical normals.

For A and B, a=1/k. A excludes every real scalar lambda. B excludes every complex scalar satisfying -4 Re(lambda)=I|lambda|^2, with q and I exactly as defined in the submission, and verifies I>=4/7 and the stated far-field/optical equivalence. C concerns the stated finite family of north-facing hemispheres centered at b_j d, with positive radii, unchanged incident p in every density, k a_j(sqrt(2)-1)<=pi, and real coefficients whose nonzero members share one sign. Zero coefficients, including the all-zero case, are covered.

Every alleged realization is a bounded open set D containing all its closed source hemispheres in its interior, with the explicit exterior total field admitting the required continuous zero extension to the boundary. No symmetry, smoothness, connectedness or nesting of D is added.

## Dependencies and proof checks

The audit contains 13 ordered statement records and 56 individual deduction checks in [statement_checks.jsonl](../../memory/20260908T133801Z_518aa30edffb/statement_checks.jsonl). Their order is the submitted statement, Sections 1–5, the appendix, and the scope boundary. The dependency graph is [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd).

1. **Green identity and disk.** On the closing disk the outward normal is -d, p=1, partial_n p=-ik, and partial_n_y Phi=partial_z Phi. Radial integration gives S=(exp(ikR)-exp(ik|z|))/(2ik) for z!=0, and v_disk=(partial_z+ik)S. Green's second identity on the piecewise smooth north half-ball gives v_N+v_disk=-p inside and zero outside. Its exact assumptions hold: p is smooth and Helmholtz-harmonic, the outgoing fundamental solution has (Delta+k^2)Phi=-delta, and its singularity is handled by excision or the equivalent distributional identity. The disk rim has surface measure zero. This identity concerns the fixed half-ball; it requires no regularity of the proposed D.

2. **Whole axis.** The piecewise disk derivatives give r=v_N/p=-c exp(i delta) for z<a and r=1-c exp(i delta) for z>a. Smoothness of v_N at the origin supplies z=0, without taking an unjustified disk trace. With ka=1, delta=k(R-z), c=1/(1+delta^2), kz=(1-delta^2)/(2delta), and delta strictly decreases through sqrt(2)-1 at z=a. The north source pole z=a is excluded from the source formula.

3. **Boundary access and A.** K={z:zd belongs to closure(D)} is nonempty and compact. Openness at the north pole makes max K>a, and its maximum lies on boundary(D), approached by a ray contained in the unbounded exterior. Compact containment of the source makes the explicit potential smooth there, so zero extension forces its actual value to vanish. For real lambda!=0, Im(U/p)=-lambda c sin(delta) never vanishes on z>a because 0<delta<sqrt(2)-1<pi. For lambda=0, U=p never vanishes. This proves A for the stated arbitrary open sets.

4. **Exact bound and B.** The alternating q series gives q(sqrt(1-mu^2))>=(7+mu^2)/16>0. The even part of (1+mu)^2(7+mu^2)^2 is 49+63mu^2+15mu^4+mu^6. Its integral divided by 256 is exactly 4/7. For nonzero lambda on the scalar circle, r_*=-1/lambda has Re r_*=I/4>=1/7. An upper-axis zero forces s^2>=2/19. The derivative numerator for h(s)=sin(s)/(1+s^2) is bounded below by 1-3s^2/2-s^4/2>0 on (0,1/2). With x=sqrt(2/19), sin x>=x-x^3/6 yields h(x)>=(8/9)x>2/7; the strict rational comparison is 6272>6156. Therefore |r_*|>sqrt(5)/7>4/13, using 845>784. A lower-axis zero of the same r_* would give cos t<0, hence t>pi/2>3/2 and |r_*|=1/(1+t^2)<4/13. Both axis extrema of closure(D) must be zeros, yielding the contradiction. The zero scalar case is treated separately.

5. **C.** Translation of each source supplies exp(ik b_j) in its density, which cancels on division by the unchanged p(zd). For z>Z=max_j(b_j+a_j), every phase satisfies 0<delta_j<k a_j(sqrt(2)-1)<=pi. Thus every c_j sin(delta_j) is strictly positive, even when the radius bound is attained. Nonzero real coefficients of one sign cannot cancel the imaginary parts. A source pole at Z lies inside D, so the last boundary point has coordinate greater than Z. The all-zero coefficient case is again the nonvanishing plane wave.

6. **Far field.** Uniform compact-source kernel expansions, including their derivatives, give F_0=-ik/(4pi) times the stated integral and the Sommerfeld remainder. The divergence of (theta+d)exp(ik(d-theta)·y) is zero because both vectors are unit. The disk normal -d therefore gives the positive hemisphere-to-disk factor 1+mu. Absolute uniform convergence permits termwise disk integration; the even angular and radial moments give exactly 2pi a^2 q(ka sqrt(1-mu^2)). At ka=1 this is the submitted F_0=-i(1+mu)q(sqrt(1-mu^2))/(2k). Consequently F_0(d)=-i/(2k), ||F_0||^2=pi I/(2k^2), and the optical equality is exactly -4 Re(lambda)=I|lambda|^2. The auxiliary inward southern orientation also checks: the exterior full-sphere identity is v_N+v_S,out=0, and v_2=-v_S,out.

## Findings and reference audit

There are no critical mathematical errors and no proof gaps. No first unsupported implication occurs in the submitted mathematical dependency chain.

Two editorial observations are retained in the audit record. At t=0 the series term magnitudes are nonincreasing, rather than strictly decreasing, but the explicitly defined q(0)=1/2 proves the endpoint bound directly. The appendix retains old internal equation labels; the corresponding source formulas and full-sphere identity are unambiguous and reconstructible. Neither observation supplies a missing mathematical assumption or invalidates an inference.

No theorem from an external paper is cited as a dependency. The required external-reference skill was applied to inventory the submission; its arXiv-first search has no external-paper statement to query. Green's identity, the divergence theorem, elementary Taylor bounds and termwise integration were checked with their actual local assumptions. The disk transform is derived in the submission itself. See [reference_checks.jsonl](../../memory/20260908T133801Z_518aa30edffb/reference_checks.jsonl).

## Scope and reproducibility

This audit accepts A, B, C and the appended far-field calculation only. Mixed-sign coefficients, edge asymptotics, the source report's omitted Sections 6–8, arbitrary-obstacle uniqueness and an equal-data physical counterexample are not certified. The unrestricted original goal remains unresolved. No canonical state or submitted source file was changed.

To reproduce, read prompt.md in order and compare each displayed deduction with the corresponding record in statement_checks.jsonl. All supporting calculations are exact identities, series estimates and rational comparisons; no numerical certificate or computational mathematical claim is asserted. There is no numerical program or Lean build underlying the conclusion. The five memory channels preserve the audit and its result. Two independent bounded helpers were explicitly assigned gpt-6-astra with ultra reasoning; the verifier reconstructed their conclusions independently rather than accepting agreement as evidence.

The final output is schema-validated through validate_verification_output and written through write_verification_output. CHECKSUMS.sha256 records the submitted prompt, generated outputs and completed run memory. The runtime-owned log.md is excluded because it can continue changing when the enclosing process records this turn.
