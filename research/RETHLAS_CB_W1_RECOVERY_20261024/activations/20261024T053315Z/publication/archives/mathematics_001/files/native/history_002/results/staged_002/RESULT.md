# Finite archive batch history_002

Terminal status: **BATCH_DONE**.

Exactly the two originals in `input/QUEUE.json` were personally read through EOF with unchanged `read_staged.py`, in 13 bounded consecutive deliveries. Their original byte counts and SHA256 values match the queue. No source output was truncated. This is archive reading only; new verification is **NOT_RUN**.

| Original | SHA256 | Bytes | Complete line coverage | Next line after EOF |
|---|---|---:|---|---:|
| be009316fe50f7a8 | 289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67 | 62,369 | 1–1279 | 1280 |
| 91c17995419db195 | 68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe | 99,917 | 1–1593, including all appendices | 1594 |

The batch contains 162,286 bytes and 2,872 lines. Queue cursor is zero-based index 2, exhausted; there is no next file or automatic next batch. Inherited reads and alias paths were not recounted. Embedded C127 material remains part of the second original.

## Deliverables

- [Final machine status](FINAL_READ_STATUS.json).
- [Personal receipts](READ_RECEIPTS.jsonl), also separately under `receipts/` by SHA. These include exact inclusive line intervals, zero-based half-open original byte intervals, interval hashes, observed EOF, output identifiers and personal MCP attestation references.
- [be009 scoped summary](summaries/289b44b640c9577ccd2abda2601b3755d4131bce0935cb7ff6e1dd738dd4bf67.md).
- [91c/N37 scoped summary](summaries/68ba416df145da62a8808c38c7031c6660c803a2226d759150f14049396d7fbe.md).
- Separate machine delivery records: `DELIVERED_INTERVALS.jsonl` and `DELIVERY_BYTE_MAP.jsonl`. Delivery is not treated as reading without the current reader's MCP chunk attestation.
- `STATE_DELTA.json`, `DEPENDENCY_GRAPH.mmd`, `PACKET_CHECK.json`, `CHECKSUMS.sha256`, and the bookkeeping source `build_reading_packet.py`.

## Scope preserved

be009 describes finite target-adapted toroidal physical seeds and actual protected conormal zeros on the same positive-h body, with fixed original k,d,p and complete field/far-field observation. It excludes residual/reach or physical correction-budget comparisons, deep-cavity target continuation and an exact CB pair.

91c/N37 describes a fixed-body, fixed-observer, supported mean-zero annular functional class of separately realized positive and negative normalized increments. It retains all physical operators, finite-carrier cross terms and nonlinear costs. It excludes actual mismatch membership, bounded physical inverse, moving-observer transport cancellation and iteration; its constructed normalized geometric cost diverges. No identification with a W1 state or derivation is made.

Both originals preserve AUTHOR_UNVERIFIED author-version headers while the queue has acceptance-labeled aliases. Neither original embeds a later successful native terminal. The second describes the previous rejected N37 proof and its repair; that rejection is not a refutation of its conclusion. These are distinct historical evidence layers. This reader neither revokes nor promotes canonical acceptance and performs no new correctness verification. Historical source-reading records are not counted as this reader's external reads.

## Stop and handoff

HISTORY_READ_COVERAGE remains **IN_PROGRESS**. No full-history completion, mathematical claim, new source acceptance, W1 derivation, proof service, independent audit, formalization, model-backed tool, subagent, Goal, Pharos, permission change or publication was performed. The current coordinator will archive and integrate this finite batch within the existing W1 package. Canonical control state is unchanged.

Bookkeeping checks establish byte identity, interval continuity and packet integrity only. They are not mathematical verification. Actual billing-token breakdown and cost are unavailable and are not invented.
