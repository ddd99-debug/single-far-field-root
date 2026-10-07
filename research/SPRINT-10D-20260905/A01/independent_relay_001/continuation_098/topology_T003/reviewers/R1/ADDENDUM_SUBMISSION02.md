# R1 nonauthor addendum for submission02_equator

Terminal verdict: **PROVED**, scoped to the complete literal K=40 theorem and
its stated geometric and physical corollaries in the newly checked packet.

This is the same R1 context, with no new role, helper, agent or service request.
I read the revised statement and entire proof, BINDING.json and the complete
REVISION_DIFF.json, then independently verified the whole change. This decision
does not follow automatically from the earlier review or from the revision
ledger's assertions. The new proof bytes have been examined and explicitly
bound here. No new unsupported mathematical line or needed carrying mathematics
was found. No reviewer-added lemma or repaired proof is being substituted.

## Exact objects

| Object | SHA256 |
|---|---|
| Revised STATEMENT.md, 1,806 bytes | `ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d` |
| Revised PROOF.md, 32,985 bytes | `f835fd0446aec157d8ecc8dcb340b77c02c058a3f4aa682b556975b6379b90e2` |
| Predecessor PROOF.md, 32,819 bytes | `c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981` |
| Revised REVISION_DIFF.json | `fd492c94c01d80b7b3a4fd2894336ddfb5d4d2ddf0e82827300104eac4fe8fc3` |
| Preserved original R1 REVIEW.md | `f0ee11fd10fd3e17966c0c6f4dfb3bf53a6cfc8f49c1b4280f4ead88e5551937` |
| Preserved original R1 BINDING.json | `cbca2fee7f815692e4929e2f40eccec3549049a44cf5ce8c61e49a80909488ab` |

The statement is byte-identical across the two submissions. The statement
embedded in revised proof section 7 equals that statement after removing only
surrounding whitespace. The mathematical conclusion proved is the literal
statement, without weaker quantifiers or stronger hypotheses.

## Complete independently checked difference

The new checker read every file in both permitted packets, verified their
binding manifests and checksum entries, and compared their complete byte
inventories. It replayed all four declared edits in sequence, checking their
unique old strings, positions at application and intermediate hashes. The
result equals the entire revised proof byte-for-byte. Separately, a transformation
specified independently of the revision ledger, allowing only the intended
two prose replacements and two newline removals, produces precisely the same
revised bytes. A full line alignment independently finds only these changes:

1. At proof line 51, the old assertion about supplied NIST pages and equation
   TeX is replaced by the accurate description of four equation TeX extracts,
   the formulas and conventions derived in the proof, and separate HTML
   provenance outside this packet.
2. At proof line 390, `BYTE_BINDING.json` is changed to `BINDING.json`.
3. One empty terminal line inside the certificate JavaScript fence is removed.
4. One empty terminal line inside the coverage-checker JavaScript fence is
   removed.

There are no further proof edits. Both fence payloads now equal their actual
executable files byte-for-byte, without trimming or line-ending normalization:

- `equator_certificate.cjs`: 6,557 bytes;
  `bba3ec2e3a693a2a08e677e01343554c576df046f310c14f43c98bf555da7045`.
- `check_coverage.cjs`: 2,263 bytes;
  `9eca9679886cc5e8d5d91033dda211782e3099f77150d7ca05f323c4e04b6bce`.

Both are also identical to the preserved source copies actually executed by R1.
The 13 other original mathematical payload files are byte-identical: statement,
dependency scope, reproduction instructions, two code files, four certificate
files, and four equation extracts. At the complete directory level there are
also expected metadata changes: BINDING.json and CHECKSUMS.sha256 changed,
and REVISION_DIFF.json was added. Thus "every other file unchanged" is true
for the mathematical payload, not literally for the two regenerated metadata
files. No file was removed. The checker validates all 15 new binding entries
and all 15 new checksum entries, rather than relying on a statement of intent.

The complete original log still reassembles from the two supplied parts to
1,101,447 bytes with SHA256
`d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145`.
Complete per-file comparisons, edit positions and intermediate hashes are in
submission02_audit/DIFF_EVIDENCE.json; the independent minimal line changes are
in submission02_audit/PROOF_LINE_DIFF.txt.

## Fresh mathematical reassessment of the revised text

The field, hypotheses and quantifiers remain exact: real k>0, unit direction
d, coefficient-one plane exp(ik d.x), R=40/k, and every angular order of the
given sphere response. The factorial estimates still establish convergence
with derivatives on compact punctured annuli. The plane expansion and outgoing
scattered remainder still identify the actual exterior sphere field; no
incident coefficient, source load, phase or physical wall was changed.

The equatorial identity still cancels i^(2n) with the sign of P_(2n)(0), giving
Re U=sum a_l w_l. The coefficient inequalities still imply y_l(40)<0 for all
l>=40 by order recurrence. The Wronskian still gives w_l'(40)=-1/1600.
For those orders, l(l+1)-t^2>0 on (0,40), so the two-zero energy identity
excludes another zero and proves w_l>0. Convergence therefore makes the entire
omitted even tail strictly negative. No cutoff was promoted to a physical
field or an infinite-tail claim without proof.

For the finite upper bound, the center estimate still concerns t^41 S=t^40 V
and its nondecreasing bound B(t), with B(0.1)<-10^59. The exact interval cover
still uses the ODE norm estimate on whole cells, outward rational operations,
bounded Taylor remainders and the protecting maximum midpoint radius. At the
outer endpoint, g_l(40)=0 and g_l'(40)=-1/40 still yield the derivative lower
bound greater than 0.684. These overlapping intervals cover the entire open
radial interval; neither endpoint is inferred by sample extrapolation.

The 1,221 exact cell enclosures, all coefficient intervals, and both endpoint
certificates are unchanged, as is the code that reconstructs them. I checked
that the prior R1 raw outputs, independent 130-decimal calculation, enclosure
comparisons and their source files retain their original hashes. That evidence
therefore applies to exactly the unchanged arithmetic in this new proof. An
additional execution would repeat identical inputs and is not needed for this
documentary change. No arithmetic was rerun, and no fresh arithmetic output is
claimed.

The ray-exit argument still needs only an initial segment in a bounded open E
containing 0 and compactly inside B_R. Its first exit lies on the punctured
equator, contradicting the whole zero boundary. No star-shapedness or regularity
was introduced for that assertion. For the physical corollary, smoothness and
connected exterior remain explicit. Equality of the full complex far-field
patterns for the same plane gives equality outside the sphere by Rellich;
unique continuation on the exterior of E, which avoids 0, then gives the full
zero trace on its wall. No field is physically evaluated inside an opponent's
solid. There is still no conclusion about general CB/SC uniqueness or stability.

The mathematical dependencies have not changed. The four equation extracts
have the same content and hashes; the supplied proof still derives the
special-function identities and their needed conventions. The standard exterior
Dirichlet uniqueness, Rellich, analytic continuation and smooth trace facts
remain named and applicable with the same assumptions. Their absence of a pinned
edition/theorem-number bibliography, noted in the original review, is unchanged;
the revision does not purport to add such a source. The sentence about separately
retained HTML is a provenance assertion outside this permitted read scope. I
have not inspected or authenticated that external retention, and it supplies no
mathematical premise or new dependency.

Consequently the prior independent reconstruction applies to these newly
checked bytes for the explicit reasons above, not by inheritance of a prior
verdict. Mathematical hypotheses, dependencies, claim, proof argument and
executable code are unchanged; only proof presentation/provenance wording and
fence whitespace changed. First new unsupported mathematical implication:
none. Required new carrying mathematics: none.

## Preservation, exposure and runtime

All prior R1 artifacts remain unchanged, including the original report,
bindings, raw outputs, text aliases and checksum manifest. All 57 entries in
the old R1 checksum manifest were revalidated; its own bytes were also preserved,
making 58 original files tracked. Submission01's complete inventory was recorded
and rechecked. All writes for this addendum are additive within R1. The old
reports and manifests retain their historical scope and were not rewritten to
describe submission02.

The earlier unavoidable exposure declaration still applies. The current user
message and revision ledger additionally disclose that two independent reports
have returned and that no verifier has been called. These operational statements
are not mathematical premises. I did not read the other report, any stage
verdict, outside HTML, author directories, memory or verifier output. The same
R1 NONAUTHOR role continues with RH_MODE=RETHLAS_ONLY, requested gpt-6-astra/ultra
and backend execution identity UNKNOWN. No new role, nested model, service,
Goal, Git, account or configuration action was issued.

The revision-check process returned exit 0 and saved raw stdout and empty
stderr under submission02_audit. It did not spawn subprocesses or issue service
requests. No arithmetic process was launched, no process session was yielded,
and no owned request or process remains pending. RUNTIME_SUBMISSION02.json
records this state. BINDING_SUBMISSION02.json binds this addendum to both exact
new statement and proof hashes and the new evidence. New checksums and exact
text aliases are separate from all original manifests. Safe to return to the
lead after the synchronous finalization call returns successfully; no root-owned
Goal or acceptance state has been touched.
