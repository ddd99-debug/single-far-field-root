# R2 addendum: independent check of submission02_equator

Terminal verdict: **PROVED**, for the exact revised fixed-K=40 object bound below, including its stated zero-wall and physical far-field corollaries. This is the same NONAUTHOR R2 context. It is not a new role, a verifier verdict, root adjudication, or an assertion of general CB/SC uniqueness.

**First unsupported mathematical implication: none identified. New carrying mathematics needed or supplied: none. Literal statement/proof equivalence: yes.** My complete independent reconstruction applies to these newly checked bytes because I reread the revised statement and proof and independently established the complete change boundary. Acceptance was not transferred merely from the earlier report or the revision's declared intent.

## Exact object

- Revised statement, 1806 bytes, SHA256: `ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d`.
- Revised proof, 32985 bytes, SHA256: `f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2`.
- Predecessor proof, 32819 bytes, SHA256: `c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981`.
- Complete supplied REVISION_DIFF.json, 19791 bytes, SHA256: `fd492c94c01d80b7b3a4fd2894336ddfb5d4d2ddf0e82827300104eac4fe8fc3`.

The statement is byte-identical to submission01. The theorem statement embedded in the revised proof contains those exact statement bytes, followed only by separator newlines before its proof heading. No normalization of mathematical text was needed for this check.

## Complete independent diff

I read the whole revised STATEMENT.md and PROOF.md, BINDING.json and the complete REVISION_DIFF.json. The independent script consumes and checks every revision field and every full old/new replacement string, including the long code strings. It does not accept the revision's Boolean claims as proof of equivalence.

Starting from the exact original proof, an independently specified whitelist of four edits reconstructs the revised proof byte-for-byte. Applying their inverses reconstructs the exact original proof. Every listed position at application agrees with the actual text position. The supplied positions are character offsets; the audit separately records byte lengths and intermediate SHA256 values. No hidden additional textual change remains.

1. Replace the one reference to `BYTE_BINDING.json` by `BINDING.json`: -5 bytes.
2. Replace the sentence claiming that pages and equation TeX are in the packet by the three sentences describing four equation TeX extracts, the internally printed/derived formulas, and separate HTML provenance: +173 bytes.
3. Remove one extra LF between the complete `equator_certificate.cjs` payload and its closing fence: -1 byte.
4. Remove one extra LF between the complete `check_coverage.cjs` payload and its closing fence: -1 byte.

The net change is +166 bytes, exactly 32985-32819. Neither fence edit changes an executable byte. The new fence payloads equal their code files **exactly**, without trimming, newline normalization, or dropping a final code newline:

| Executable and revised fence payload | Bytes | SHA256 |
|---|---:|---|
| `equator_certificate.cjs` | 6557 | `bba3ec2e3a693a2a08e677e01343554c576df046f310c14f43c98bf555da7045` |
| `check_coverage.cjs` | 2263 | `9eca9679886cc5e8d5d91033dda211782e3099f77150d7ca05f323c4e04b6bce` |

The complete directory comparison found 13 identical original files, three changed original files, one addition and no removal. The unchanged files comprise the statement, dependency scope, reproduction instructions, both executables, all four equation extracts and all four certificate files. The changed files are PROOF.md and the regenerated metadata BINDING.json and CHECKSUMS.sha256. REVISION_DIFF.json is the only added file. Thus the assertion that every other original file is identical is exact for the mathematical/supporting files; regenerated binding/checksum metadata must be expressly excepted.

Both packets' binding entries and checksum rows were verified against actual bytes. The new binding changes its freeze time, scope description and proof hash, adds a predecessor reference, omits the old source-author-binding metadata field, and adds the revision-diff file entry. Its only changed pre-existing file entry is PROOF.md. These metadata differences do not import or discharge a mathematical dependency. Full inventories and all differences are in `submission02_audit/DIFF_EVIDENCE.json`.

## Mathematical and dependency reassessment

The hypotheses, quantifiers, complete incident field, claim, formulas, lemmas, numerical bounds, computation and physical interpretation have not changed. Rechecking the newly read proof gives the same complete implication chain:

1. The spherical-function normalization, Wronskian and explicit positive modulus identity ensure nonzero source denominators and convergence with derivatives on compact punctured annuli. The complete Legendre expansion is the coefficient-one plane. The outgoing remainder and zero sphere trace identify the actual sphere response. No extension through the center is claimed.
2. Equatorial parity cancels the two even-order signs and removes the odd orders, giving Re U=sum a_l w_l with the displayed coefficients. The exact y_40/y_41 inequalities make y_l(40)<0 for every l>=40. The positive radial potential and two-zero energy contradiction make w_l(t)>0 throughout 0<t<40. Thus every omitted even order is strictly negative, with a convergent complete tail; the finite S is an upper bound for the full field.
3. The center estimate bounds t^41 S=t^40 V and proves negativity for 0<t<=1/10. The outward whole-cell inequality covers [1/10,3999/100]. The original-wall derivative estimate proves negativity on [3999/100,40). All endpoint constants, ODE estimates, Taylor remainders, integer rounding rules, midpoint/radius containment and numerical inequalities are unchanged.
4. The initial exit of any equatorial ray from a bounded open E containing 0 supplies a boundary point at 0<r<R. No global star-shapedness, spherical geometry, connectedness or smoothness of E is needed for this zero-wall contradiction.
5. For the separately scoped smooth material with connected exterior, equality of the same-plane full complex far fields implies equality outside the outer sphere by Rellich and throughout the exterior of E by unique continuation. The entire boundary trace is then zero, contradicting the ray argument. This uses the connected-exterior hypothesis where stated, without evaluating an actual field inside material or altering the source.

The original independent arithmetic evidence remains applicable because its actual inputs, expressions and executable bytes are unchanged and have been rehashed, rather than because its output says success. The original full certificate still reassembles to exactly 1101447 bytes and SHA256 `d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145`. My preserved reproduction has SHA256 `16ffef95febd9420f6b2bde07c2fcfccb9bb55421a58c81bc0920a682080ec8c`; its mathematical rows equal the original after removing only the two top-level timestamps. The separate 2^512-scale explicit-formula audit has SHA256 `2de2a03d669e4712cd8c9951503d6ece2264dad3d3105834bde80a6c101dee9e`. It checked all 21 source coefficients, both endpoints and all 1221 cells. No new arithmetic concern arose, so no mechanical rerun was performed or represented as fresh computation.

The binding-name issue is corrected. The revised description of the **four supplied extracts** agrees with the actual source directory and no longer claims that HTML pages are in this packet. One provenance limitation is explicit: the new sentence “Downloaded HTML pages remain separate stage provenance” is an out-of-scope existence/provenance assertion. I did not inspect those pages and do not independently certify that assertion. It is not a mathematical premise: the exact formulas and conventions used are supplied and derived in the proof. No new unsupported mathematical line follows from it. The pre-existing absence of detailed bibliographic citations for the named standard PDE facts also remains unchanged; their hypotheses and use remain correctly scoped.

## Preservation, exposure and runtime

The original R2 REVIEW.md, BINDING.json, RUNTIME_STATUS.json, original checksums, raw outputs, source copies, error records and text aliases were not edited. All 59 files bound by the original R2 CHECKSUMS.sha256 were reverified; the checksum file itself retains SHA256 `40563beba8abddc7300a2510230912f1867ad648e7b6bce3b480bd5fa2a2c404`. The original REVIEW.md retains SHA256 `5dcf6d20132377fb64f0de2bc71d96a7f7edf0fe335c0ef7fa8b93a64999d496`. Neither submission packet was written. New outputs use separate names and exclusive-create writes.

The previous EXPOSURE.md remains intact. The only new exposure is the authorized revision packet and the user's statement that both reports have returned and no verifier has been called; those operational statements are not mathematical premises. No other review, stage verdict, author directory, external HTML, memory record or verifier output was read. No new role, nested model, service request or verifier call was made. Requested model/effort remains gpt-6-astra / ultra; actual backend identity remains UNKNOWN.

The revision-check process returned exit 0. There are no outstanding owned computation sessions, child processes, model requests, reviewer/helper contexts or service requests. This addendum and BINDING_SUBMISSION02.json bind the newly checked statement and proof, while leaving all earlier records intact. Exact closeout status is saved separately as RUNTIME_SUBMISSION02.json. New text aliases and checksums cover this additive delivery only.
