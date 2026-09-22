# Root pre-dispatch input materialization correction

Native req3 prepared-v0 was snapshotted at11:46:53Z. Before the actual dispatch at11:47:54Z, the author preserved that version and removed exactly five extraneous terminal LFs in the Python code blocks. The statement and all executable content stayed unchanged. Root’s capture guard rejected associating the early snapshot with this later request. The old snapshot was preserved under prepared_inputs/req3_pre_dispatch_001; the actual version was separately frozen and bound to the real third tool start.

Only req3.json in request_snapshots/req3 is the dispatched third input. The prepared-v0 is neither a call nor a rejection. ROOT_E_ACTUAL_SUBMISSION_BINDING.json supplies raw UTF8 proof and source hashes, and explicitly qualifies the earlier text-normalized content-check hash. The operator replay uses the same program bytes with one extra terminal LF; its actual executed files and receipts remain unchanged.
