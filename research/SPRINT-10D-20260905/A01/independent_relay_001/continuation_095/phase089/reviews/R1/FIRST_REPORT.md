# C095 R1 — first nonauthor revision-equivalence report

The actual UTC freeze/hash time is recorded in `FIRST_REPORT_BINDING.json`.

Role: REVISION_EQUIVALENCE, NONAUTHOR. RH_MODE=RETHLAS_ONLY; history-aware frozen-candidate and supplied-audit visibility. Requested model/effort: gpt-6-astra/ultra; effective backend identity UNKNOWN. I have authored no candidate proof text and have not read R2's work. This is an editorial comparison, not a new verifier result, formalization, canonical adjudication, or original-goal verdict.

## Bound object

F denotes `phase089/review_freeze/v002` within the staged C095 package. Its `INPUT_BINDING.json` SHA-256 is `2a86a833212c9e8957584e4eb16372de81ab0d937a90d0491bf7b14d8d4fea8b`. I independently read and hashed all 66 listed files: all actual sizes and SHA-256 values match. The manuscript PDF is 596105 bytes, SHA-256 `ba7309c63d45cd8e62793fd6927b8401518e0ba02c5e87e367905b731c4ff759`. This binds the PDF; my mathematical review reads the complete LaTeX source, not a PDF spot-check.

P denotes the frozen `SUBMITTED_PROOF_REQ1.md`, 241988 bytes, 2034 LF lines, SHA-256 `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`. The frozen statement is SHA-256 `1f75d9a389b32b2184de16ba1e7c84cca938ca51f04b5e5db164cf5f6e589a7d`. Minimal revision SHA-256: `cca1d58d80ca3a3395a940de6ee2f644fbd16c1b84bb957690f67d144d41aeff`.

## Current independent findings

**R1-S1 — restore the source's modulus-interval scope.** `F/manuscript/sections/central.tex:42–43` asks only for a compact interval containing the seed modulus. Original P1357 and P1493 specify a small interval *about* that modulus; the induction at P1430 and revised analytic appendix 1164–1167 needs room for positive and negative modulus corrections. The rewritten standalone theorem must not silently quantify over an interval having the seed as an endpoint or otherwise omit the nearby-modulus regime. The proof uses the original regime; I have not identified a new mathematical obstruction to that original regime. This is a revision statement-scope defect to return to the original editor, not a license for me to supply a new theorem or repair.

**R1-S2 — bind the embedding and allowable width in the corrected lemma.** `F/manuscript/appendices/analytic_foundations.tex:615–627` introduces its estimate using `X` and `tau` without explicitly specifying the embedding and permitted rotation width from the controlled meridian annulus. The carrying application uses the outer embedding at terminal width H, with the smaller-width endpoint passage, not arbitrary unbounded tau. Original P1072–1089, P1355–1376 supply that regime. The standalone statement should expose it. The displayed proof keeps the original bounded-rotation setting and does not prove an arbitrary-width result. Again this is a source-faithful scope clarification, not new bearing mathematics.

These findings were transmitted to the lead, who returned them to the original analytic editor. No revised bytes have been reviewed yet. Therefore this first report does **not** label v002 unconditionally editorial-equivalent or specialist-ready.

## Mathematical comparison already completed

I read all 2034 original proof lines, restoring portions omitted by tool-output truncation, the complete original statement and ERRATA, and every included v002 LaTeX source and bibliography. This includes both certificate code blocks and their complete original interval outputs, C/N/R/J/K, Module II, the physical appendices and the terminal quantifiers. The actual minimal revision was compared line by line by a separate stdlib diff: exactly P1364 is replaced and exactly four additional domain-conversion lines follow the original moment estimate. Every other original line and its order are unchanged; the delivered unified diff equals the independently regenerated diff exactly.

For P1364 I reconstructed the argument before consulting the detailed C094 P1–P8 supplement. The covariant operator derivatives, each between H^(1/2) and H^(-1/2), have the small coefficient bound. The full Leibniz sum retains every differentiated input. The rotation moment's factor `(l+1)^(-1/2)`, combined with the Sobolev input/output factors `(l+1)` and `(l+1)^(-1)`, yields precisely input exponent `r+1/4` and output exponent `r-3/4`. The zeroth moment handles the finite low degrees. The lower moment follows from the positive even derivative of the Laplace integral and its near-zero interval. This is the existing J2, not smoothing of an undifferentiated datum. The admissible common-scaling countertest is retained and still refutes the stronger literal sentence.

All downstream uses inspected employ r=0 or r=4. At r=4 the input is A^(17/4), the radial derivative has A^(13/4), and the rotated H^(7/2) embedding supplies C^2 multiplier control. The input derivatives come from the fixed finite entire span or directly from the X_L norm on a fixed central complex compact. The fixed twelve map derivatives cover the required finite rotated/gauge/potential derivatives, using the supplied fixed pole disks. The H−3delta domain, actual outer tangential residual, complex-Q fixed-space inverse, quadratic recurrence, positive limiting annulus and scalar shell flux all remain present. The earlier finite-span Cauchy-data extraction is expressly not extended to arbitrary local inputs.

The rest of the proof retains: both real load columns; exact zero-row redundancy; rational finite preconditioning plus all forward and superfactorial backward tails; the separate Hilbert completion; actual conormal area and sign; complete Green gluing and onto normalized transfer; exact two controls and coefficient-loop sign; actual torus density under the unit plane; logarithmic finite part and its concentration term; source-area differentiation; all finite interactions; the full disk Fourier tail; continuous periodic real radii; only actual outgoing w and finite regular controls as remote loads; one finite R before every projection; both boundaries of the joint homotopy; degree −2; exact complete-function limit; and all A/B/C walls on each own connected exterior. The normalization back to fixed k,d retains amplitude one and the k^(-1) far-field factor.

No first unsupported carrying implication in that original-regime chain has been identified at this point. This is not a vote based on C094's verdicts.

## Remaining review work at this first freeze

I am completing the 220-row source map, the 38 E1 classification records (some repeat one proof block), historical heading transitions, and the relevant supplied audit/evidence metadata. All map source files and spans have been read by the check script, but an initial checker's treatment of a missing final newline and composite label strings is being separated from substantive map discrepancies; no false failure is being promoted. Final coverage and any bounded author clarification will be recorded in a separate final report.

NOT_REVIEWED here: new interval arithmetic replay or an independent numerical scattering computation; pixel-by-pixel PDF rendering; newly fetched literature or source-priority claims; formal proof; canonical or Goal status; R2's findings. The supplied arithmetic logic, recorded intervals, and analytic infinite-tail join were read and compared. None of these exclusions is being represented as positive coverage or as a mathematical refutation.

Terminal verdict for this first review checkpoint: CHECKPOINT.
