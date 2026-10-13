# B1 actual tool errors, kept separate from mathematical gaps

1. Initial directory inventory returned: `Cannot find path 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation\results\c018_topology\RH_CB_UNIQUENESS_MAX_TO_1PCT\20261013T041641Z\roles\B1' because it does not exist.` The same read-only invocation listed the input directory. This was an absent new output directory, not missing mathematics. The first apply_patch created only this authorized role directory and file.

2. A targeted rg invocation included a literal Windows path wildcard `results/c018_topology/T03*`; rg returned `文件名、目录名或卷标语法不正确。 (os error 123)` and exit code 1. The independently valid current-input path in that invocation returned search hits. No old T03* proof was thereby read. The malformed old-path search was not used as evidence of absence and was not retried.

The current-input search exposed only matching lines in max2/round32/PROOF.md:70, max/round34/PROOF.md:427, and max/round29/CANDIDATE_PROOF.md:707,1498. The first two files are NOT mathematical dependencies of this role. The latter file was subsequently read in the full selected sections documented in READ_BINDINGS_007.json.

No memory, search-arxiv, fresh verifier, Goal, Git, configuration, account or service request was issued. Tool metadata discovery listed available memory/search/verification tool names once; it did not invoke those services or retry their known refusal. No new service error is manufactured here.
