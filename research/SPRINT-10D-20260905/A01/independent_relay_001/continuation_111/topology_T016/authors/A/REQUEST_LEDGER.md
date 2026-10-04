# Actual author request ledger

The files under requests/ preserve the actual tool names and argument fields
of the three mathematical Node commands and the single denied notification,
plus returned exit/status and raw generated-data filenames. Their SHA256
bindings hash these saved request records; they are NOT claimed to be hashes
of a provider's unseen wire envelope or backend model request.

| Request | Actual return | Mathematical output |
|---|---|---|
|direct_trial_001.js|exit0, chunk4e457d|DIRECT_TRIAL_001.json; failed bound retained|
|recurrence_trial_002.js|exit0, chunk1ca5a3|RECURRENCE_TRIAL_002.json; proposed M1 bound|
|check_trial_003.js|exit0, chunk2ef5d7|AUTHOR_SELF_CHECK_003.json;75 author checks passed|
|send_message_to_thread to lead|isError=true; approval-never denial|No delivered message, no mathematical implication|

The mathematical JSONs are actual executable-written raw outputs, not
invented console reconstructions. Exact code and output bindings are in
INITIAL_TRIAL_BINDING_004.json. The failed first trial's stdout was returned
by the tool; the file raw JSON carries all its actual intervals. No missing
PTY transcript is represented as an on-disk raw capture.

No memory_init, search, branch_update, verifier, Goal, Git, account/config,
service or DB call was issued by this role. The lead's memory denial and
byte-identical replay were reported in user messages, and are recorded as
such. No retry bypass or backend-identity inference occurred.

All owned tool calls returned. No owned process, descendant or proof-service
request remains pending. This is not knowledge of the global queue, which
remains UNKNOWN. Mathematical candidate truth, independent acceptance,
terminal scope and archive are separate.
