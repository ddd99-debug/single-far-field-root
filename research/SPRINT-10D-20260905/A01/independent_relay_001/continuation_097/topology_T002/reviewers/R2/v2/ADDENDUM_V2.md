# R2 addendum: exact submission02_shifted object

This is a new review of the corrected complete statement and proof in `results/c018_topology/T002/evidence/submission02_shifted/`, in the same R2 nonauthor context. It does not transfer acceptance from an old hash. The original R2 report, code, outputs, BINDING.json and CHECKSUMS.sha256 remain unchanged.

Role: NONAUTHOR_R2; RH_MODE=AUDIT_RH; requested gpt-6-astra / ultra, fork none; backend UNKNOWN. No serving-model attestation is available through this interface. No nested agent, other model, verifier, public retrieval, Git, Goal, Device B, installation, service or outside-workspace action was used.

## Independence and limited metadata exposure

The required REPAIR_DIFF.json and REPAIR_DIFF.md disclose lead metadata containing the two original reviewer-disposition labels. I encountered that metadata while reading these required repair files. This addendum is **not blind to that limited metadata**. I did not consult the other review report or directory, shared memory searches, or any verifier verdict. The labels and lead disposition are not mathematical premises.

The original R2 symbolic reconstruction and sealed report preceded this disclosure: the original R2 seal is dated 2026-10-02T10:22:05.447Z, while the repair packet was created at 10:23:22.587Z. This addendum independently checks the corrected exact object, the completeness of its diff, the repaired claims themselves and the continuing applicability of the full reconstruction. No verifier was called by R2; the user reports that none exists yet.

## Exact object and complete read manifest

All hashes below are SHA256 of exact file bytes. The packet paths are relative to `submission02_shifted/`.

| File | Bytes | SHA256 |
|---|---:|---|
| STATEMENT.md | 2523 | b6a97e59d9e6d53704cd45de9cdf9f55299353b286f6f0e50a9d1b5a464caa8d |
| PROOF.md | 79417 | e30f41ec12c7621acfd5b2eef00265ca3548fac5fb3ad6db2105ac36ca92f841 |
| REQUEST.json | 84044 | c3e800205f5d52438403459fabf31b57f380883384d3139bf9ab96e84a837049 |
| REPAIR_DIFF.json | 3661 | c1ae105e02a7e226a9628a5580ff641c6a7ce03b0d958ee8571bd7ffe7f5aaec |
| REPAIR_DIFF.md | 2647 | 9ba8fc92c7e75f1f2b1a76cb336588bc6cc0e20b523540fb7886c022f90d3de8 |
| BINDING.json | 4140 | 5b9645c054fbd2e47f4c270ab55ccf81b3a957eea698e81f0929898348a13b67 |
| CHECKSUMS.sha256 | 2272 | 7a2aef1d5efd5da9b67c700671a10af48853a584f219f052ebefab394bf86125 |
| C033_COMPLETE_SOURCE.md | 20691 | afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c |

`READ_HASHES_V2.json` records all **68 exact read objects**, including the complete old and new packet inventories and every preserved original R2-bound file, with root, relative path, byte length and SHA256. Its SHA256 is `a7d911b3b90f648f3fd2759a6fcdf0891ccbd5c52b4faa53568bab8bd7a4c39c`. It is an evidence manifest, not a list of imported propositions. Source historical reports and metadata do not become premises by being byte-checked.

The decoded request's statement and proof are byte-equal to the revised files. The final theorem statement inside PROOF.md equals the complete revised STATEMENT.md, apart from surrounding section whitespace. All packet binding entries and checksum entries validate against actual bytes.

## Diff completeness, not only intended edits

The audit script recursively inventories only the two authorized packets and compares actual buffers. There are no deleted files. Exactly five existing files change: STATEMENT.md, PROOF.md, REQUEST.json, BINDING.json and CHECKSUMS.sha256. Exactly two files are added: REPAIR_DIFF.json and REPAIR_DIFF.md. The other eighteen files, including all author code, raw output, source copies and C033_COMPLETE_SOURCE.md, are byte-identical.

For the mathematical core I apply each declared before/after replacement to the actual original UTF-8 contents, require exactly one occurrence for each replacement, and compare the reconstructed bytes with the entire revised file. Every comparison succeeds. This proves that there is no unlisted alteration, inserted hypothesis, omitted paragraph or changed code in the revised statement or proof. Both the JSON and Markdown diff contain the exact before/after text for all five edits.

| Changed core location | Actual correction | Byte increase |
|---|---|---:|
| Standalone statement | Explicit boundary intersection and positive material overlap | 104 |
| Proof's final theorem statement | Same correction | 104 |
| Lemma R1 statement | Boundary intersection and common open ball | 77 |
| Integrated D0 PDE context | Correct relation between Hankel coefficient and normalized f | 127 |
| D0 source attribution | Discloses the restated convention and unchanged original source | 196 |

Thus the statement grows by 104 bytes and the proof by 504 bytes. Replacing only the two JSON string values for statement and proof reconstructs all 84044 REQUEST.json bytes; nothing else in that request changes. This is stronger than comparing parsed intent. The new binding and checksum changes are the expected new byte metadata. The diff's three-entry `changed` list concerns the mathematical core; the exhaustive inventory above also records these bookkeeping changes.

No `meet only` clause remains in the active revised statement or integrated proof. The original author_sources/PROOF.md intentionally retains the old clause as historical source bytes. This addendum does not certify that historical sentence literally; the submitted geometry assertion is the repaired R1 and final statement, proved directly below. The original C033 source similarly retains its original coefficient convention, while the integrated proof explicitly annotates and corrects the current convention. Neither archived wording is imported as a contrary premise.

## Direct check of the repaired geometry claim

All original quantifiers remain: every finite a>0, k>0, fixed unit d and coefficient-one p; every real tau in [1/40,1/20]; and every real smooth eta supported in |omega1|>=1/4 with sup norm at most 1/10, without a derivative-size bound. Both radial formulas and the reflection rule are unchanged.

Let w=omega1. Directly from the formulas,

    1-|w|+w^2/2 >= 1/2,
    w^2(1-w^2) <= 1/4,
    |w^2 omega2 omega3| <= 1/8.

The negative contributions are at most 1/10 from the -2/5 term, 1/160 from the tau term and 1/10 from eta. Therefore rho_plus,rho_minus >= a(1/2-1/10-1/160-1/10)=47a/160. For every |x|<47a/160, x lies in both open radial materials, including x=0. Thus the asserted **positive material overlap** is literally true. It neither asserts nor requires that the entire material intersection be a ball.

The exact difference of radii is a[2w+eta(omega)-eta(R omega)]. In the belt |w|<1/4 the controls vanish; outside the belt their difference has magnitude at most 1/5, strictly less than 2|w|. Hence the radii coincide exactly when w=0, and then both equal a. Every nonzero point has a unique radial direction, so

    boundary(D_plus) intersect boundary(D_minus)
      = {x1=0, x2^2+x3^2=a^2}.

The two normals there are (omega-e1)/sqrt(2) and (omega+e1)/sqrt(2); their dot product is zero. The circle has no relatively open two-dimensional wall. At +/-e1 the respective radii remain in [12a/5,13a/5] and [2a/5,3a/5], so +/-a e1 remain strict opposite witnesses to nonnesting.

The positive smooth radial profiles give smooth embedded spherical boundaries, actual one-sided material charts and radial contractions to the origin. The upper bound rho<=417a/160<3a gives radial escape paths to a common sphere. Consequently both own exteriors and all common fluid E={r omega:r>max(rho_plus,rho_minus)} are connected. Every seam point is accessible from E. These are properties of the actual overlapping bodies, not of a substituted disjoint pair. The newly explicit overlap is consistent with all later radial-minimum, radial-maximum and lobe constructions.

## Direct check of the normalization repair and dependency boundary

For each outgoing harmonic, h_l^(1)(kr)=(-i)^(l+1)exp(ikr)/(kr)+O(r^-2). Thus a_lm h_l^(1)(kr)Y_lm contributes (-i)^(l+1)a_lm/k to the coefficient of exp(ikr)/r. With the frozen convention s=exp(ikr)f/(4pi r)+O(r^-2), it contributes

    f_lm=4pi(-i)^(l+1)a_lm/k.

The revised sentence gives exactly this factor. The multiplier is nonzero for every l,m,k>0, so zero full far field still forces every coefficient to vanish. Nothing rescales the original plane p or changes the comparison of the two actual far fields. The later full plane expansion and affine load already contain 4pi and remain correct, with

    (b_p)_lm=-4pi i^(l+1) conjugate(Y_lm(d))
                         /[k R0^2 h_l(kR0)].

The Wronskian j_l h_l'-j_l' h_l=i/(kR0)^2 gives this sign directly.

The new source-attribution sentence accurately identifies the restated PDE context. The entire finite-order lemma statement and proof in the integrated object match the unchanged C033 source's lemma. Its dependency remains paper_id=local:C033/phase070, theorem_id=Lemma1, arXiv id=not applicable. No historical verdict, global C033 exposed-contact theorem or unavailable external dependency is needed. The source hash and original text remain unchanged.

## Complete proof reassessment on the revised object

I reread the integrated analytical argument and assessed the following entire chain with the corrected literal geometry. The unchanged text was compared by complete bytes to identify precisely which earlier independent algebra applies; that comparison was not used as a substitute for verifying its hypotheses.

**Actual fields and parity.** Reflection interchanges the actual controlled bodies, preserves the original p and outgoingness, and identifies U_minus(x)=U_plus(Rx) on G_minus by exterior uniqueness. Equal data imply equality of the actual fields only on connected E, by the full outgoing harmonic expansion and interior continuation. Since E is R-invariant, differentiating there and approaching the seam yields all even-X true-side jets. Smooth own-wall regularity supplies their limits. There is no evaluation in either field's own solid. Re U_plus is nonzero on every true fluid open set by continuation and its coefficient-one far-ray asymptotic. The explicit material overlap causes no additional extension step.

**Finite boundary order.** Rechecking the weighted identity gives I=4 integral v(X.grad v)w and sH'=(n+2)H+I/2. For the Rellich vector Z=|grad v|^2X-2(X.grad v)grad v, the true graph flux is -(X.nu)|grad v|^2. Hence sI'=(n+2)I+8J+B with the plus sign of B. Shifting the center inward by Ar^2 makes X.nu>=0 throughout the required truncated graph. Cauchy--Schwarz yields monotonicity of I/H and logarithmic convexity of H. The center-weight comparisons have the required directions H(s1)<=G(r/4), H(s2)>=G(r/2), H(s3)<=G(r). The dyadic ratio product is finite because sum_j Ar0*2^(-j) is finite; the resulting power lower bound contradicts a flat jet. The local lift exp(kt)u is harmonic in dimension four. All hypotheses concern a single smooth own wall; no analytic wall, uniform vanishing order or PDE extension through material is assumed. This proof is unaffected by correcting the far-field coefficient used to establish nontriviality and equality.

**Global minimum and full recurrence.** If all transverse coefficient functions on the seam vanished identically, so would all psi derivatives, contradicting finite boundary order. Therefore a least globally nonzero transverse degree N exists, without a constant pointwise-order assertion. Conjugating by sqrt(1+T) yields Delta_XT W+[lambda+(1+T)^(-2)(partial_psi^2+1/4)]W=0. The leading even harmonic zero on T=X is A(psi)H_N with N>=2, N=2 mod 4, and nonzero smooth complex periodic A. The smooth geometric collar is unchanged for every eta in the stated class.

The exact wall five-jet, particular inverse Laplacian, complete even harmonic basis and every free B_j coefficient remain as derived in the original R2 code. The nonzero trace factors at offsets 1,2,3 determine B1,B2,B3; at offset 4, B4 is genuinely free and cannot alter the zero tangent trace. No physical modes have been truncated. The inverse factors and wall substitutions give common denominator Q=(N+1)(N+2)(N+3), no vanishing allowed denominator, and no exceptional N=2 step. The denominator-cleared pre-cancellation degree bound is at most seven, sufficient for the author's thirteen exact samples, although the independent symbolic-in-N calculation requires no interpolation.

I reran the original **standalone R2** algebra without importing author code and saved fresh output solely under v2. Its source SHA256 is `ab5e3859665e22c390c4db4700b5d671648809f69b1d2fcf54128fb9e687bd43`. It again computes exact zero for the full residual minus N/[(N+1)(N+3)] times the claimed operator, with actual Q-cleared degree four. b'', as well as the available higher derivative variables, is retained independently; the actual shifted relation b''=-4(b+2/5) is used only after deriving the general identity. Its output is byte-identical to the prior independent output, SHA256 `4723386727415b0fee4a1975b4aa8d1c6260589772debc0030411f35f44da76b`. This confirms the unchanged code-based part of the full derivation, rather than inheriting the prior report's label.

**Strict energy for every order.** With t=-b in [3/8,17/40], a0=b(1+2b)<0 is bounded away from zero, c=1-b+2b^2>1, and the explicit bounds on b'',b' give

    V_N >=347(N+1)(N+3)/2048-23/640-7(N+1)/200 >12/5

for every N>=2. With q=N-2 the lower bound is (347/2048)q^2+(347/256-7/200)q+122909/51200. The positive periodic weight mu=(-a0)^(-(N+2)) satisfies (mu a0)'=-(N+1)mu a0'. Multiplication of the exact equation by mu conjugate(A), integration over the whole circle and taking real parts gives

    0=integral (-mu a0)|A'|^2
       +integral mu(lambda c+V_N)|A|^2.

The second term is strictly positive for any nonzero complex A. Thus the contradiction covers all finite allowed N, every ka>0 and every stated control. No derivative bound on eta or estimate uniform in N is needed. The local five-jet corollary retains the full-circle accessibility and actual-field hypotheses and remains a necessary-response obstruction only.

**All actual regions and the complete matching relation.** The plus lobe is in G_minus and carries U_minus; the minus lobe carries U_plus. Each has the correct own inner zero wall and the outer zero trace supplied from E. Their transverse smooth faces define Lipschitz lobes, and the actual restrictions belong to H0^1. All lobe eigenspaces remain possible intermediate necessities. The material intersection contains the common ball, and the glued domain G_plus union G_minus is its actual exterior; neither the intersection nor union is substituted for an admissible competitor.

Each complete relation C_j is defined through all H1 witnesses, with the entire inner trace zero and the outer conormal defined by the Green form against lifts. Every full Dirichlet kernel h remains as (0,N_j h), including all multiplicities and Fredholm compatibility conditions. For a common g, the outgoing exterior sphere solution with trace g-p has total conormal Lambda_out g+b_p. Equal H^(1/2) traces glue the pieces in H1 locally, and equal radial conormals cancel the interface distribution. Exterior uniqueness identifies the glued fields with the actual U_j. Conversely equal data give the common relation element. This proves the exact equivalence between a nonempty matching set and equal actual far fields at all resonances. The energy contradiction consequently gives the stated emptiness, with all modes and the unchanged affine original-plane load retained.

**Optional moment assertion.** The eta=0 profiles, exact sphere moments and entire real tau interval are unchanged. The independent rerun again produces the exact positive T23 and the two positive coefficientwise interval lower bounds for V(T11-T22-T23)-M1^2 and V(T11-T22+T23)-M1^2. The discrete symmetries place the centroid on e1 and diagonalize the centered tensor in e1,(e2+e3)/sqrt(2),(e2-e3)/sqrt(2). Its three distinct eigenvalues exclude a continuous rotation axis through the centroid, hence any continuous rotation preserving the bounded body. Reflection transfers the conclusion to the other body. This optional claim is made only for eta=0.

These checks prove the corrected submitted statement as written. The previously ambiguous material-only-circle assertion is not reinterpreted or assumed; it has been replaced by two separately verified literal assertions. No additional hypothesis or narrower control class is introduced.

## Finding, limitations and first unsupported implication

No remaining false mathematical assertion or unsupported implication was found in the **revised submitted STATEMENT.md and PROOF.md**, with the dependencies used in their declared scopes. First unsupported implication: **none within this scoped exclusion and its matching/moment conclusions**. The historical uncorrected author-source sentence is preserved as provenance and is expressly outside this literal assertion finding; its replacement in the integrated proof has been checked exhaustively.

The result remains an all-scale exclusion of this specified reflected nonnested radial family. It does not establish general CB/SC uniqueness, construct an equal-data pair, prove sufficiency of a formal jet, or provide a uniform field-stability estimate. This is a scoped informal independent review with exact algebraic evidence, not formal proof-assistant acceptance or a verifier-service verdict. Any later byte changes require a new assessment.

The original R2 report remains at SHA256 `aa05b84860f5eb850139735a4877d7c37802183f3d28af73c9f121d7fd554409`, its BINDING.json at `6d0c6cf11db41acc9caf2d8169b7ecba864e9753e3cf93302000ece5ec3e17a8`, and its CHECKSUMS.sha256 at `f981ff0e20e202ab22f98a7367c69f56c76661aacf75bbdd005fca7dfc4c6b51`. Every original bound artifact was compared before and after this audit. Those historical bytes and findings have not been rewritten.

## Reproducibility and closeout

The read-only mathematical reconstruction can be reproduced using the existing Node installation without packages:

```powershell
node results/c018_topology/T002/reviewers/R2/independent_reconstruction.js
```

`v2/audit_v2.js` is the exact diff, input-binding and preservation audit source. It writes its outputs only under v2; running it again there would replace its run logs, so preserve the present sealed v2 artifacts if reproducing. `AUDIT_LOG_V2.json` records every substitution, changed/added/unchanged file, stable section bindings, the exact reconstruction command, exit code and output hashes. The run exited zero with empty stderr. `READ_HASHES_V2.json` records all bytes read. New BINDING_V2.json and CHECKSUMS_V2.sha256 bind the immutable addendum and evidence without touching the original binding.

All owned work is complete. There are no pending tools, agents, reviewers, model requests or verifier requests. Submission and final adjudication remain with the root.

Terminal verdict: PROVED
