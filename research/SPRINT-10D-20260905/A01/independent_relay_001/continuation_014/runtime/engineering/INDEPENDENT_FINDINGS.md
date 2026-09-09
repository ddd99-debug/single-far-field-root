# C014 independent engineering review

Verdict: CHECKPOINT. No blocking defect was found in the candidate's stated
physical-publication-integrity contract. This is not a final publication PASS,
an actual C014 native acceptance, or a mathematical verdict.

The complete 802-line, 45,164-byte candidate was read, SHA-256
`d2587db5878ef7880b943a58ae9abb95e7a933e287ce322f358bbff15b608687`.
The complete schema, check driver, 25-check results, original-export report,
dry-run stdout/stderr/receipt, source binding, result, preparation history and
preparation manifest were also read. READ_SCOPE.json distinguishes these full
reads from mere byte/hash verification. No candidate function, Git command,
native verifier, mathematical program, installer or policy subprocess was run
in this independent review. No candidate or public file was changed.

The baseline protection is physically anchored. Lines 512–535 compare actual
Git entries to the pinned baseline and reject deletions, changes outside the
relay, new paths outside C014, private `.runtime` entries, nonregular relay
files and changed old modes. Every old entry outside the exact six rolling
names must retain its mode/OID/kind; a new descriptor with the same reconstructed
logical content cannot replace an old physical blob. Lines 563–588 additionally
bind all 6,722 baseline rows to baseline physical OID/mode/length/SHA and require
the six rolling snapshots to equal their original baseline bytes. No logical
reader is substituted into either physical comparison.

The logical/physical distinction is consistent. Lines 306–313 use the physical
bytes first when the expected SHA names those bytes; reconstruction must match
the exact requested old SHA otherwise. Lines 268–303 check namespace, contiguous
numbering/ranges, individual UTF-8/size/SHA, complete size/SHA and non-nesting.
Every current descriptor and current part is accounted for at lines 318–323.
Old C013 descriptors are read only when a bound source or an inventory requires
their original bytes. This prevents the prior mistake of globally replacing
an immutable descriptor's own physical identity with its logical original.

The checksum scheme has no detected self-reference or missing physical leaf.
Lines 332–367 restrict root expansion to current root pages. The root directly
binds exactly those pages and C014/CHECKSUMS; pages cannot name themselves, any
peer page or either top-level manifest. Expanded targets must cover every
physical relay file except the root manifest itself. Separately, C014/CHECKSUMS
covers every current physical file except itself, including the page bytes.
Thus the operational graph is root -> C014 manifest/pages -> ordinary leaves,
without a back edge. Historical checksums and rolling snapshots are ordinary
leaves, not recursively interpreted checksum programs. Lines 600–628 and
630–636 also bind local intended checksum nodes and executed validator bytes
to the selected blobs and check target stability.

Two material scope limits must remain explicit before final acceptance:

1. **Registry coverage is relative to already-present packet directories.**
   Lines 685–686 and 750 compare records with the first-level directories
   actually present under C014/verification. If an entire expected job's packet
   and its registry row are both absent, this check has no independent expected
   ID set that could detect the omission. This is not a physical-manifest bypass:
   absent intended files are simply not the selected tree. Root must compare the
   final registry IDs against the independently maintained intended native-job
   list before calling the selected publication complete. If automatic detection
   of this omission is desired, add a root-reviewed expected-ID input/list;
   changing the current coverage assertion into a broader claim is insufficient.

2. **Nine bound roles do not establish semantic native acceptance or a complete
   native archive.** Lines 711–743 do bind complete declared request strings to
   submitted text and require their normalized text in the whole native prompt;
   response/transport hashes and the declared verdict/counts must agree. But
   lines 744–747 require only nonempty root acceptance text and a JSON-object run
   binding. They do not parse an acceptance's candidate/request identities,
   scope, terminal observation or the heterogeneous run metadata. Neither the
   registry nor check_exports independently derives the complete expected
   attachment/helper/archive file set. Root must actually read the final run,
   attachments, prompt, terminal response and scope acceptance and check their
   association with each intended candidate. The schema already admits this
   boundary, and the return report says mathematical validity is not assessed
   and backend identity is UNVERIFIED. These caveats must remain attached to the
   registry's completeness wording; synthetic fixture success supplies no actual
   native acceptance. A generic nonempty document is not evidence of root reading.

The actual receipts are represented accurately. The recorded 25 checks include
actual old-byte checks and explicitly synthetic verifier fixtures; the CLI
receipt is exit 0 with status DRY_RUN_NOT_PUBLICATION_VERIFIED and reports the
registry, current inventory and current checksum absent at that observation.
Its stdout and stderr hashes match the receipt. All 19 preparation-manifest file
hashes and byte lengths match. The recorded first CRLF replacement failure was
retained and described, not recast as a successful first build. These checks were
not independently replayed against Git during this task.

The repository policy remains a separate gate. Its current complete bytes equal
the independently retained C013 policy bytes, SHA-256
`760916468ccb40dd59db46078959265cc25b8679593ee5b74d672bd92740e7a0`.
The validator does not replace that policy or claim to execute it.

Actual C014 native packets and the final selected Git publication were not
provided for this review. They remain unreviewed here. The next required step is
root's complete review of those actual packets and intended-ID coverage, followed
by the final staged/committed physical integrity and unchanged policy gates.
