# R1 execution and isolation notes

All mathematical reads were confined to results/c018_topology/T016/packet001 and all writes to results/c018_topology/T016/reviews/R1. Initial tool discovery inspected available tool metadata only; no model, memory, agent, service, Goal, Git, account or configuration action was called. No external source was necessary and no public search or upload occurred. No descendants were created.

The fresh directory reproduction001 was created under R1. Four code/input files were copied byte for byte from packet001/code. The packet source was read before execution. Both allowed scripts were executed only from those copies. The source's local input lookup and local output paths consequently remained inside reproduction001. The derivative output used its supplied exclusive-create flag. No packet or old author code directory was used as an execution directory.

Commands and actual returned statuses:

1. `node --version`: v24.21.0, stored in reproduction001/node_version.txt.
2. `node recurrence_trial_002.js`: exit 0. Start/end and exact working directory in reproduction001/recurrence.return.json; stdout and stderr in the matching text logs. No pending session.
3. `node determinant_derivative_001.js`: exit 0. Start/end and exact working directory in reproduction001/derivative.return.json; stdout and stderr in the matching text logs. No pending session.
4. `node check_exact_records.js`: exit 0, 741 checks including 655 interval-order checks. These are checks of supplied/reproduced record arithmetic and bindings, not 741 independent mathematical theorems. Exact logs and return are stored beside the script. No pending session.
5. `node check_input_lineage.js`: exit 0, 15 source/scalar lineage checks. This does not execute the old certificate. Exact logs and return are stored beside the script. No pending session.

The shell wrappers wrote stdout and stderr to separate text files, captured `$LASTEXITCODE`, and then emitted the saved return and logs. File creation/copy/hash operations succeeded. The exact source hashes and mathematical output hashes are saved in PACKET_HASHES.json, COPIED_SOURCE_HASHES.json and the independent check results.

Two nonmathematical inspection commands returned exit 1:

- The initial listing called `Get-ChildItem -LiteralPath 'results/c018_topology/T016/reviews/R1' -Force -ErrorAction SilentlyContinue` before R1 existed. The packet listing succeeded; no mathematical execution occurred. R1 was then created with an error-on-existing directory operation.
- A read-only PowerShell attempt to pipe a bare `foreach` statement into `ConvertTo-Json` failed during parsing with `An empty pipe element is not allowed.` Its command constructed a source-line range array for C105 embedded dependencies. It made no writes and no code execution. The replacement used direct source excerpts and the separate Node text-lineage checker. This error is a tool/shell error, not evidence against a mathematical claim.

Historical exposure in allowed sources: C105_B_SEED begins with AUTHOR_RESEARCH and discusses its formerly open derivative estimate; C095_certificate describes historical successful replays; C105_PROOF contains historical stage labels and a full embedded corpus; CENTER_FRAME_MATH_REPAIR_007 names earlier reports and accepted C109 scope. A short boundary excerpt in C105_PROOF also exposed historical erratum provenance referencing earlier review files. No such report file or acceptance/service report was opened, and no label was a premise. The C105 embedded replay receipt and external curve-selection discussion were not used. The source registry distinguishes content reading from mechanical source-byte comparison.

The requested model/effort is gpt-6-astra/ultra, fork_context=false; backend UNKNOWN. The review has no independent model-backend attestation facility and does not claim one. No fallback or model change was requested.
