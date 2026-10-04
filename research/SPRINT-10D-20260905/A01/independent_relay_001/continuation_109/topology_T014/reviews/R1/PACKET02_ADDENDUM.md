# R1 immutable packet02 addendum — C109 / c018_topology/T014

Terminal verdict: PROVED

Scope: R1's independent informal mathematical assessment of the complete revised packet02 object, including all five conclusions. The revised object is covered. No remaining unsupported carrying arrow was found. This is not a proof-service verdict, final lead acceptance, or a CB/SC result.

Assessment date: 2026-10-04 UTC.

## Exact binding and complete reading

I read packet02 STATEMENT.md, all 554 lines of PROOF.md, DEPENDENCIES.md, all 170 lines of priors/C037_A.md, and CHECKSUMS.sha256 in full. I also read the specifically authorized lead/PACKET02_CHANGE_RECORD.md. There are no partially read or unread files among these authorized inputs.

The packet02 SHA256 bindings are:

- STATEMENT.md: 8ae865c95e0a9b4d402887c26bf2b20674a019b84edccfcffc260edc23b7f165
- PROOF.md: f8affe01c2b8f5f60bc57fa7d1e05f8be7f88f07059f4407eb408003e6f8ed60
- DEPENDENCIES.md: 4233afca00b0a168b820abfb46e509b5922d0005c93f6cccdd51906fc8ecb348
- priors/C037_A.md: a42d425e9fc44999c5f08afa54e8d3d05a84f33905397581cf89e4d00df249c3
- CHECKSUMS.sha256: 8304558017967bc51021fd7186affd1207fb1d00cb79f19a05cc742df093848e

The authorized change record has SHA256 803b608979f95b9b0d9d044730fd3d38ff9d30f9b145e327a326aabc18d30c11.

The unchanged R1 FIRST_REPORT.md has SHA256 abf3d96ded0446c3f52ab0a807b332076165b58f36ce6b218fc6834b561ff974 and remains read-only. The old packet01 statement hash is 6e82c76d6cf65d1e60b00dd935a1349fd6b276e755ca0241c221a9763f318323; its other three mathematical source hashes are identical to those above. The packet01 manifest hash is d3b66f850f704b5cbf83fe8cde8ce1f9baf2be4282be6962351f9b86f2f08dc2.

Direct full-byte comparison, in addition to SHA256 comparison, verifies that packet02's proof, dependencies, and prior are identical to packet01. Applying the single declared replacement to the original UTF-8 statement bytes reproduces the entire new statement exactly: one occurrence, a nine-byte increase from 5743 to 5752 bytes, and no other byte difference. Both packet checksum manifests validate; their only difference is the statement digest. These are direct checks, not inferences from the lead change record.

## Exact change and its mathematical effect

The old phrase was:

“At any level c with positive width tau=H+c and b-c>tau”

The new phrase is:

“At any level c in [a,b] with positive width tau=H+c and b-c>tau”

The added interval is the already declared real foliation domain. My immutable first report explicitly interpreted “any level c” as a level of that declared foliation. The new wording makes that domain part of the conclusion's explicit quantifier. It does not assert any additional level, enlarge a physical exterior, change an analytic width, or create a new ordinary forward bound.

For any c in the revised quantified set, put ell=b-c and tau=H+c. Then:

1. The complete real shell [c,b] lies within the given [a,b] foliation. Every field in the endpoint argument is the actual exterior-D_c field restricted to its own fluid levels.
2. tau>=H+a=sigma>0, and ell-tau=b-H-2c>0 by the retained strict inequality.
3. In Part II section 6, with its generic inner level renamed c, the lens is theta_c(t)=min(tau+t-c,b-t)=min(H+t,b-t). It is exactly the original coefficient lens restricted to t in [c,b].
4. c-tau=-H. Thus the inner complex radius required by that argument is exp(-H-eta), and the outer radius remains exp(b+eta). No unstated annulus extension is required.
5. At t=c the lens equals tau, and theta_c(t)>=tau-(t-c) on both lens branches because ell>tau. The endpoint representation D5 and estimates D6 therefore apply with the material's own ordinary bound, with unchanged signs, all modes, actual far trace, and constants.

The eligible levels are equivalently c in [a,(b-H)/2); this is a subset of [a,b]. In particular c=b is not an eligible endpoint, since it fails ell>tau. The inner endpoint c=a is included and has positive width sigma. No estimate uniform up to the open upper endpoint is asserted: its epsilon=b-H-2c tends to zero, as already visible in D6.

The inverse application c=0 remains valid because a<0<b and b-H>2delta>0. Its independent F_B input, far-level lens, C_B bound, backward equation, and physical gluing are unchanged. The uniform interval [a,delta] retains its fixed positive lower margin b-H-2delta. This verifies the changed conclusion at every stated eligible level, rather than only at c=0.

No carrying repair or replacement theorem was introduced by R1. This is a check of the existing proof under the explicitly restricted quantifier.

## Coverage of the complete revised theorem

The reread included the whole proof, not just the edited conclusion or its local paragraph. The detailed independent reconstruction in FIRST_REPORT.md continues to describe these same proof bytes, and I checked each conclusion against the revised statement:

- Conclusion 1: the metric and regular gauge, both pole continuations, actual full spherical radiation, ordinary A-forward estimate, complete multiplier sum, bounded capped weights, physical low-output estimate, high-output absorption, and monotone limit are all unchanged. The finite cap is applied before analytic norm finiteness is inferred.
- Conclusion 2: the exact reference Green representation still retains the actual remote trace. The principal diagonal tends to sqrt(Q), the remote exponent is b-H>0, and the integral gains one polynomial order by the Lipschitz lens bound. All angular degrees remain; the incoming companion is obtained by coefficient reflection. The result remains one order and compactness, with no stronger gain asserted.
- Conclusion 3: the real variational inverse is still constructed with the whole outgoing spherical DtN. Moving-domain inverse differentiation, the material-outward conormal sign, area r^2 M sqrt(J), and the r^(-1) factor in the gauged DtN are unchanged. Restriction of the actual outgoing solution gives both Riccati identities on the stated Sobolev domains. No Riccati branch is independently selected.
- Conclusion 4: the explicit level-domain check above supplies precisely the real shell and longer complex annulus already used in D4–D6. Differentiation at the inner endpoint still includes the far trace. The independent B-forward bound is retained. The backward Volterra kernel retains degree zero, is bounded in the changing-width spaces, and has factorial Picard bounds after conjugation to fixed l2. Positive remaining width supplies real regularity. Both physical value and normal derivative still match at X_1, so the joined field is an actual outgoing A-exterior solution. The inverse bound and inverse-remainder mapping property are unchanged.
- Conclusion 5: the Joukowski spheroids still satisfy the real and complex domain conditions when sigma+eta<(log 2)/2. Their inner axis ratio remains three. The explicit interval wording adds no constraint that invalidates this example.

The constants and endpoint inequalities therefore retain their original scope. No field is evaluated in another material before the independently constructed shell has been glued by both Cauchy traces. No physical shell resonance, finite degree, normal factor, or ordinary B-forward input is deleted.

## Dependencies, prior comparison, and scope limits

I reread the complete C037 prior, including the complex-rotated inverse hypothesis, T_old<H_old restriction, interpolation/compactness route, actual transfer inverse, entire-incidence correction, and conditional quadratic-source/flux calculation. Its role is unchanged: a scope comparator, not a premise for packet02.

C037 already supplies a non-small actual complex transfer inverse under its certified complex-rotated exterior-width hypotheses. The present proof uses farther real fluid levels and the longer holomorphic meridian annulus with ordinary real A/B bounds, obtains the full one-order remainder, and gives an explicit Volterra inverse majorant. The new interval phrase changes none of those comparisons. No admissible-class inclusion, worldwide novelty, or new real zero-control state is inferred.

Remaining gap inside the declared revised theorem: none identified.

First unsupported implication outside its scope: complex transfer invertibility does not establish solvability of the real two-wall shape/control equation. The longer actual domain budgets, real controls, compatibility conditions, and original-plane endpoint cannot be inferred from this forward theorem. This addendum does not promote a CB/SC conclusion or an enlarged attained branch.

## Exposure and operational limits

This is a continuing R1 addendum, not a fresh outcome-blind repeat. The authorized lead change record necessarily exposed a peer-outcome summary before this addendum. Its exact sentence was:

“R2 covered that contextual domain and suggested explicit wording; neither reviewer found a carrying error or authored a replacement proof.”

I did not open any peer review, ask any peer, or use that sentence as mathematical evidence. The comparison and domain calculation above follow directly from packet02 and packet01. The original first report was frozen before this exposure and has not been modified. PACKET02_EXPOSURE.md records the additional operational statements and the labels already present in the unchanged authorized packet.

Requested configuration remains gpt-6-astra / ultra, fork_context=false; backend UNKNOWN. No configuration lookup or change was made, and no independent active-model or context-creation attestation is claimed.

There was no new reviewer, descendant, verifier, public-search, private-search, or other model/service request. No memory history was read; no new memory append was made for this addendum. No packet, prior review artifact, source, Goal, Git, configuration, service, account, or canonical state was edited. Only new PACKET02-prefixed evidence files in R1's own output directory are written.

No pending mathematical or source requests remain. The lead owns subsequent evidence handling and context closure.

## Reproducibility and immutability

Recompute the five packet02 hashes; compare all source bytes against packet01; verify that the single phrase substitution reproduces the new statement; read the full proof and prior; and substitute c, ell=b-c, tau=H+c into Part II section 6 as above. No numerical or symbolic computation is used as mathematical evidence; the executed checks concern byte identity and manifests.

PACKET02_ADDENDUM.md is frozen separately, with its own hash and read-only attribute. FIRST_REPORT.md and the original review manifest remain unchanged. This assessment is bound to the complete exact packet02 object and is not inherited by later edited bytes.

