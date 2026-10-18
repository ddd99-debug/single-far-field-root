# Final archive selection correction

The first FINAL_DELIVERY selection stopped before staging or publication because its basename-only `events.jsonl` exclusion also matched five public native-memory append-delta files (generation, A, B, C, R1). These are the explicit public Rethlas memory records saved through native MCP, not private CLI rollout events.

The corrected guard excludes `runtime/dispatches/*/events.jsonl` by its exact private/raw namespace and still excludes databases. Only the existing whitelisted PUBLIC_EVENTS exports are selected from the native dispatch directories. The separately bound public native-memory deltas remain eligible. No private model-reasoning stream was published in the failed attempt, and no Git mutation occurred before that guard failed.
