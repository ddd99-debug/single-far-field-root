# Independent verification result

Run: `20260917T200130Z_900e98431c6c`

Terminal verdict: `PROVED`, confined to the supplied scoped theorem (A)-(C), by mathematical proof audit. The required verifier JSON verdict is `correct`.

RH_MODE: `AUDIT_RH`. Allowed history: this user-supplied statement and complete proof, local verification instructions/tool configuration, and the cited primary mathematical literature. No previous verdict, author-side certificate, hidden assumption, canonical project claim, or model consensus was used as proof. Mathematical review used the configured `gpt-6-astra` / `ultra` policy.

## Statement and hypotheses

For every fixed real `k>0` and fixed direction `d`, with the coefficient-one plane wave and the stated ordinary-area far-field convention, the prescribed smooth positive-aperture obstacles admit real geometry tuning and rotations giving all conclusions (A)-(C). These include full-spectrum cavity simplicity, unbounded actual plane-wave excitation, strong normalized H1 convergence, vanishing relative full target trace, strict nonvanishing target trace at every positive aperture, unequal D/E far fields, and the filled-ball contrast lower bound `2sqrt(pi)/k`.

The exact prescribed obstacle family, fixed incident coefficient, connected exteriors, full outgoing DtN, and full target sphere have been retained.

## Dependencies and proof audit

The ordered detailed deductions are preserved in `statement_checks.jsonl`; literature checking is in `reference_checks.jsonl`. `foundations_audit.md` contains a separate bounded reconstruction of section 2, F, N, and the Green-representation constants. Its conclusions were independently adjudicated by the verifier.

1. Section 2 proves the normalized radial mode and half-shell mass. The energy inequality excludes every degree `l>=6`; nonzero determinant limits exclude degrees 1 through 5 for a common sufficiently small positive inner radius. Thus simplicity is in the full spectrum.
2. Section 3 proves regular level boundaries and open fluid paths. A uniformly small radial diffeomorphism preserves connectedness, supports inside B_L, target separation, and the positive volume difference.
3. Sections 4-5 work on one ambient H1 ball. Nested inclusion of the limit space and weak-limit membership combine with a compact remainder and ambient coercivity to prove uniform inversion on the full-mode complement. No moving-boundary regularity estimate is substituted for this argument.
4. Section 6 retains the compressed field's cavity volume source. Limit-space uniqueness and compactness upgrade convergence to strong H1. The exact scaling polynomial and opposite endpoint signs give an interior real root for each sufficiently small aperture; every root choice tends to zero.
5. Section 7 uses the complete outgoing flux identity and bilinear symmetry. Direct exterior Green representation confirms the signs and `4pi` factor. Uniqueness makes z nonzero. Maximizing a continuous far field and rotating the obstacle produces the original fixed plane without changing its coefficient or frequency.
6. Section 8 obtains the two normalized target quantities by strong H1 and the full-sphere trace. Uniform convergence of the complement's outgoing part to the filled-ball field gives the quantitative far-field contrast. The limiting two surface sources have the stated signs, and no internal nodal-sphere source is introduced.
7. Section 9 and N exclude a second whole concentric zero sphere by an all-degree energy bound, genuine finite-mode global continuation, connected-exterior unique continuation, and contradiction with the nondecaying incident plane. Rellich then excludes equal D/E far fields.
8. F supplies the full outgoing Hankel series, high-degree bounds, every low-mode denominator, compact DtN remainder, Fredholm uniqueness, fixed-domain regularity, and far-field/Rellich implications. Its optional historical references are not missing carrying dependencies.

## Exact computation and literature

`exact_arithmetic_audit.py` freshly reproduces the supplied Fraction calculations and additionally checks every displayed rational output for exact equality. `exact_arithmetic_audit.log` is the raw successful output. This calculation establishes only elementary arithmetic; it is not a numerical PDE certificate or a finite-mode substitute for the proof.

The required native theorem search preceded web search. No native match was found. The citation was then confirmed in [Arsen'ev's primary article](https://www.mathnet.ru/php/getFT.phtml?jrnid=sm&paperid=592&what=fullteng), archived locally with extracted text. The paper's domain assumptions, energy tuning, and normalization are not imported into the supplied construction. The comparison is accurately scoped.

## Findings and limitations

Critical errors: none. Gaps: none. First unproved or false line within (A)-(C): none.

This result is an informal mathematical proof audit, not a Lean proof. It makes no claim that J itself tends to zero. It does not establish an original same-data counterpair, general nested/transverse nonuniqueness, full-class uniqueness, continuous parameter selection, or an admissible limiting closed shield.

The original inverse-scattering problem remains outside the declared verification task. No canonical claim status, Git branch, device-B workspace, or Goal status was modified.

## Reproduction

Read the supplied proof in textual order and follow `statement_checks.jsonl`, `reference_checks.jsonl`, and `DEPENDENCY_GRAPH.mmd`. Run the elementary certificate from the isolated verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260917T200130Z_900e98431c6c/exact_arithmetic_audit.py'
```

`verification.json` is schema-validated and written through the required native `write_verification_output` tool. `CHECKSUMS.sha256` covers the retained output files, apart from the checksum file itself.
