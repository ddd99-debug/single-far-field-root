# Independent M100 mechanical readback

Status: complete scoped mechanical check, not mathematical acceptance.
Run: 20260910T183326Z_15be67379a13. Final successful audit tool 119cd8,
exit 0; complete code, actual stdout/stderr, earlier failures and exact
revisions are preserved. All work here is private.

All 48 statement-check and 16 reference-check entries were read as full
raw JSONL records, compared to the complete MEMORY_SNAPSHOT items, and
mapped by exact whole-entry equality to successful memory_append results
in the actual lead/helper session JSONL. The map records original line,
byte offset, byte length, hash, session identity and returned event/call id.
Some returns are completed MCP events, and others are custom-tool outputs;
both were read without decrypting any payload. No record was reconstructed
from an audit summary or inferred from counts alone.

The snapshot has 72 events and 1 verification report. Terminal native memory
has 75 events and 3 reports; each earlier list is an exact prefix. The actual
3 extra event records and 2 extra report records are retained in MEMORY_CHECK.
Statement and reference counts stayed 48/16; failed_checks has zero records.
These observations do not erase the actual extraction failure, which was
logged in events rather than failed_checks.

The six final local audit JSON arrays (7 root statement, 7 root reference,
8 forced statement, 4 supplemental forced statement, 26 spectral statement,
1 spectral reference) are mapped to their exact memory locations. There
is exactly one nonmetadata update: the forced finite-certificate comparison
changed from pending to completed in the final file. Both full records,
details and evidence are preserved in MEMORY_CHECK and
ACTUAL_LOCAL_RECORD_REVISION. Other mapped fields are exactly equal apart
from explicitly added role/RH_MODE/history_visibility metadata. Some memory
records exist only in the raw memory channels; the local arrays were not
asserted to contain the whole memory.

Three actual session sources were read in full and checked against the
independent terminal metadata's complete byte SHA/count. Lead session
01a08c98-9df3-7160-a02f-bf58ce9c0245 has 485 records and one completed turn.
Parfit /root/forced_chain_audit session
01a08c9e-214c-7e80-b0a1-c349ca0868a4 has 212 records and TWO completed
turns, ending 18:46:16.501Z and 18:51:16.558Z. Wegener
/root/spectral_countertest_audit session
01a08c9e-60a1-77a3-8306-e5cd95df5817 has 224 records and one completed
turn, ending 18:51:09.364Z. Lead completion is 18:55:33.798Z. Every started
turn has its own later task_complete, each last record is task_complete,
and the lead's two actual spawn metadata records bind those distinct
children. Shared parent session_id was not used to collapse helper roles.
Actual configured Astra/ultra metadata is retained; effective backend
identity remains UNVERIFIED. No encrypted message payload was decrypted.

All 113 exact original files were compared across FIVE locations: their
current bound original source, private candidate snapshot, public candidate
snapshot, native restored copy, and an independent mechanical decoding.
All bytes and original SHA/lengths agree. The complete native and independent
restoration receipts parse identically. All five whole report values agree,
including all 5049 scalar leaves and source hashes. The byte decoder was
fully read and run once into this directory; no mathematical source or
diagnostic was rerun. The 177 files listed in the original native checksum
seal were separately checked against their current unchanged bytes.

The complete public request matches its public statement/proof artifacts
under exactly the observed CRLF-pair to LF serializer operation, with no
remaining CR and no other text operation. The extracted native proof is
that exact request proof plus the explicit 60-byte verification wrapper.
Each of the three extracted decoder/bundle/report companion files is its
original complete source plus exactly ONE LF. TRANSPORT_BYTE_CHECK provides
all raw/normalized SHA values and counts. No generic whitespace equality is
used to establish any original-code byte identity.

The four actual earlier finite reproductions were inspected without
rerunning them: M02 certificate, local Mellin, endpoint diagnostic, spectral
diagnostic. Each execution-copy code equals its restored original exactly.
M02 and local Mellin entire raw reports are byte-identical to the original
reports. Endpoint differs at the single JSON leaf timestamp_utc; spectral
differs only at at_utc. Both exact old/new values are retained; every other
parsed value, including source hashes, agrees. Root's two saved inner runs
report exit 0, and the spectral saved run reports exit 0; actual session
tool-call/output spans and nested tool result ids/exit codes are retained.
The forced helper's separate supplemental rational test is preserved and
identified separately from those four reproductions.

The raw memory and some exact tool spans include third-party retrieval
results. They are PRIVATE evidence, not publication-ready extracts. This
audit did not make a new mathematics/verifier call, promote a proof,
publish material, mutate a native source or original candidate, or conclude
either original physical alternative. Root's mathematical review and the
separate publication-safe export remain distinct work.
