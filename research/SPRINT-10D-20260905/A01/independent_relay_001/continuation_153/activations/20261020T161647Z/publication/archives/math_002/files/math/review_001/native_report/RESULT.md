# Independent C153 verification

Run: `20261020T165812Z_85d92e266bfe`

Terminal verdict: **PROVED**, restricted to the four submitted C153 claims.

Native JSON verdict: `correct`. Critical errors: none. Gaps: none.

`RH_MODE=AUDIT_RH`. History visibility: the submitted full packet and explicitly permitted source inspection. Historical author and verifier labels were not premises. This is an independent mathematical audit, not a canonical-state promotion or a formal proof.

## Frozen hypotheses

The obstacle is exactly \(K=\{x:\sum_j(x_j^4+x_j^2)<1\}\), with \(D_\rho=\rho K\), \(0<\rho<1\), and the real shell \(K\setminus\overline{\rho K}\). The direction \(\delta\) stays fixed. Each comparison uses the same positive real \(k\), the same coefficient-one incident plane \(e^{ik\delta\cdot x}\), the outgoing normalization \(e^{ikr}A/r\), outward obstacle normals, and the entire complex shell eigenspace.

## Claim assessments

| Claim | Input and dependency sufficiency | Mathematical conclusion | First unsupported line |
|---|---|---|---|
| 1 | The original source, actual-field definitions, convention map, positive curvature and nonzero coefficient check are sufficient. | The fixed-angle complex \(O(1/k)\) asymptotic holds for every fixed nonforward angle. | None within the stated scope. |
| 2 | Claim 1, exact scaling, full trace gluing, the radial spectral bound, and the independently reconstructed small-radius theorem suffice. | A finite fixed-direction threshold excludes every radius and every complete eigentrace block. | None within the stated scope. |
| 3 | Actual shell and exterior Green identities, plus Claim 2, suffice. | The annihilator, negative imaginary pairing, nonzero test trace and positive per-pair distance bound hold. | None within the stated scope. |
| 4 | The reconstructed low-frequency exclusion and compact-band finiteness combine with Claim 2. | The full positive-frequency collision set for this fixed direction is finite, possibly empty. | None within the stated scope. |

Claim 1 closes the expressly identified classical input. Claims 2 and 3 concern the actual physical fields, including all resonant multiplicities. Claim 4 strengthens compact-band finiteness to all positive frequencies without identifying any exceptional pair.

## Source verification

The carrying source is Andrew Majda, *The inverse problem for convex bodies*, PNAS 73(5) (1976), 1377–1378, Theorem 1 and its preceding definitions on p.1377: [original article](https://www.pnas.org/doi/pdf/10.1073/pnas.73.5.1377).

The required arXiv theorem search came first and returned unrelated results. Built-in web search then located the primary source. I read the publisher-parsed text and visually inspected the supplied full original page and definition/formula crops. Direct retrieval of the [public original image](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4828/430295/e625b0a63d0b/pnas00035-0007.png) produced 102280 bytes and SHA-256:

`6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5`

This matches both the local image and the supplied binding. The conjugation, negative incident exponent, outgoing limit, normal numerator, positive theorem phase and complex error estimate are present. The Dirichlet coefficient is nonzero off the diagonal. The map \(\omega=-\delta,\alpha=-\theta\), followed by conjugation, yields the submitted physical phase.

The announced theorem is accepted as the expressly permitted classical dependency. Its full CPAM proof was not independently reverified. No filtered-kernel theorem, approximate-field correction, or secondary convention is substituted for it.

## Sequential reconstruction

1. **Physical foundation.** The all-mode outgoing expansion and imaginary flux establish uniqueness at every positive frequency. The combined-field kernel argument uses the correct jumps, an interior impedance identity and UCP; no interior Dirichlet eigenvalue is excluded. Fixed-boundary operator analyticity supplies the complete Banach-valued far field. Exact three-dimensional scaling supplies the factor \(\rho\).

2. **Trace interface.** Equal far fields identify the fields outside \(K\), and restriction supplies a shell eigenfunction. Conversely, zero value and matching outer normal traces glue a shell eigenfunction to \(U_K\). The interface term is \(T_\rho w-g_K\). The trace map is injective by Cauchy uniqueness. Gram positivity is used only for projection, never to infer positive distance.

3. **Complete shell spectrum.** Form comparison proves ordered continuity. The finite-dimensional intersection argument proves strict domain monotonicity with multiplicity. The cutoff estimate pays the small-hole limit in dimension three. The substitution \(v=ru\) gives the exact weighted radial inequality and hence
   \[
   k(1-\rho)\ge \pi/R_{\max}
   \]
   at every collision. No branch simplicity or mode truncation enters.

4. **Finite atomic and doubled-orbit arguments.** The complex quartic graph and explicit root paths remain regular. Distinct real directions admit distinct exponential growth rates on an open family of paths. This proves finite-atomic wall rigidity. Cauchy uniqueness, spherical averaging and two radial radiation phases then prove independence of the outgoing traces and their incoming conjugates. The cube-sector counts \(11,11,19,19\) and \(12,24\), together with strict domain comparison, give the stated all-radius low-frequency exclusion.

5. **Small radii.** The formula \(U_D=p-S_k\gamma_D\) uses the actual density. The tube inequality excludes the square-root cut for every real source. The exact polynomial estimate places the entire quartic path inside that tube, including \(\rho=\rho_0\). A hypothetical collision propagates zero along the paid path; the actual source integral decays while the original plane has limiting inferior modulus at least one. This is an independent contradiction for every positive frequency.

6. **Compact bands.** Analytic fixed-domain operators, complete Riesz clusters and analytic symmetric matrices give all local spectral branches. The inner-wall Hadamard form is positive definite on the whole eigenspace. A branch extends to a smaller positive radius because its eigenvalue remains bounded and only finitely many ordered indices can occur. The exact physical residual is analytic and cannot vanish identically there, by small-radius exclusion. Isolated zeros on finitely many local branches, followed by compactness, prove joint compact-band finiteness.

7. **Provenance appendices.** The C143 bodies and SRC_080 were read in their supplied order. Their restricted conclusions and explicit limitations are consistent with their use as provenance. No omitted C048 proof, historical verdict, general cycle classification, or global continuation theorem is required by the reconstructed C153 dependency chain.

8. **High frequencies.** The support phase is smooth off the forward point and nonconstant, so a nonstationary patch exists. An unbounded collision sequence has \(\rho_j>\rho_0\), hence both \(k_j\) and \(\rho_jk_j\) diverge. The reverse triangle inequality at one fixed angle gives \(\rho_j\to1\). The exact collision equality then gives
   \[
   e^{-iq_j\phi(\theta)}\longrightarrow1,\qquad
   q_j=k_j(1-\rho_j)\ge\pi/R_{\max},
   \]
   for every fixed angle in the same patch. A bounded subsequence contradicts the nonzero differential of the phase. Otherwise dominated convergence on the modulus-one phases gives an integral limit of one, while integration by parts makes it tend to zero. This proves boundedness of collision frequencies.

9. **Physical separation and finiteness.** The shell identity annihilates all eigentraces. The exterior difference is outgoing because the incident waves cancel exactly. The exterior inner normal is \(-\nu_K\), giving the claimed negative imaginary pairing. Claim 2 makes it strict, and Cauchy–Schwarz gives the per-pair distance estimate. Low- and high-frequency exclusions place every remaining collision in one compact positive band, where the independently reconstructed finiteness theorem applies.

## Hostile checks

| Checks | Assessment |
|---|---|
| 1–6 | Actual original theorem and physical amplitude checked; no filtered-tail or approximate-to-physical gap. |
| 7–10 | Incidence, outgoing convention, conjugation, translation law and normal signs agree. The illuminated stationary point has positive definite two-dimensional phase Hessian, consistent with the source's Dirichlet sign. Scaling is an identity, not additional observations. |
| 11–14 | Complete shell resonance forces the positive lower bound on \(q\). Both frequency arguments diverge. The factor \(\rho\) remains in the remainder; a fixed-angle quantitative bound would give \(C_\theta/k+\rho C_\theta/(\rho k)=2C_\theta/k\). |
| 15–18 | These quantitative \(L^2\) tests are not invoked by this qualitative proof. A nonnegative smooth normalized \(\chi\) and \(d\phi\ne0\) suffice. No \(M,\eta,d_0\), angular-uniform remainder or numerical threshold is asserted. |
| 19–20 | Dominated convergence is confined to bounded phase factors. Both sequence alternatives are covered. An existence threshold is not presented as a numerical certificate. |
| 21–24 | The inner actual total field tests the outer actual normal trace. Strictness is independently proved. All radii and complete eigenspaces are covered; the distance bound remains per pair. |
| 25–30 | Finiteness uses all three required ingredients. It neither proves emptiness nor locates exceptions, varies the original direction, decides arbitrary fixed frequency, or solves general \(T_{QN}\)/CB. Historical and formal-evidence limits are preserved. |

The failed shape-derivative, antiunitary, Cayley-domain and single-angle shortcuts listed in the task are not used.

## Scope and one remaining arrow

No unsupported deduction remains within the four submitted claims. No numerical \(H(\delta)\), uniform positive far-field or trace-distance gap, angular-uniform remainder, frequency derivative, all-direction threshold, formal proof, or worldwide novelty result is established.

The one first open arrow for the stronger problem is: **decide whether an isolated intermediate-frequency actual collision exists**. Finiteness alone does not decide this.

The old Xi interval and its \(C_0\ne0\) condition are unchanged. General \(T_{QN}\) and CB remain outside this result.

## Reproduction

Read `memory/statement_checks.jsonl` in order, then `memory/reference_checks.jsonl`, and the final `verification.json`. Recheck the original scan and its public/local byte equality. Reproduce the displayed root-path polynomial inequality, the radial integration by parts, cube-sector counts, analytic branch continuation, phase-sequence contradiction and Green signs. No numerical scattering or spectral approximation is part of the evidence.

`VERIFY_SOURCE_HASH.ps1` reproduces only the source-provenance byte check. It is not a mathematical numerical certificate. `SOURCE_HASH_LOG.json` records its result. `CHECKSUMS.sha256` binds this run's delivered artifacts.

The launcher-owned `log.md` is still open for writing during this invocation and is excluded from the immutable checksum manifest. The manifest includes the frozen prompt, delivered results and copied memory snapshot.

## Execution boundary

No agent was spawned, resumed, forked or delegated. No other verification, Horizon, Pharos, LLM API or model subprocess was launched. Reference comparison stayed in this verifier context. The inspected native theorem-search implementation performs an ordinary HTTP retrieval request.

No shared configuration, permissions or canonical control files were changed. Writes were confined to this run's native memory/results. The native MCP implementation writes beneath `C:/Users/dell/src/Rethlas/agents/verification`; the same final JSON and a memory snapshot are delivered in this workspace's requested run directory.

The required model/effort policy remains `gpt-6-astra`/`ultra`; no downgrade or alternate helper model was requested. This audit does not independently attest the serving backend or enforceable global concurrency settings. Observed non-delegation and mathematical correctness are separate from those deployment facts.
