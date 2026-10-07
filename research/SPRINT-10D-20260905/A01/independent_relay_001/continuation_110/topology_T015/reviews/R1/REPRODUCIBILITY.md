# R1 reproduction scope

The executed arithmetic is limited to the two supplied low-source rational functions and the integer checks in compare002.cjs. All files are in reproduction001. PACKET_HASH_CHECK.json, BINDING_REPORT.json and the receipt give exact source/input/output SHA256 values.

The original attempt was `node ./reproduce.cjs`, from reproduction001. Both byte-identical copied functions completed. That wrapper exited 1 because the crosscheck's archived JSON has an envelope with an `output` member. The raw function return was compared to the envelope. Both raw outputs were already saved before that comparison; no source was edited.

The additive command `node ./compare002.cjs` exited 0. It compared raw003 with the archived exact JSON, raw004 with the archived crosscheck's output member, and both raw results with each other. All equal; raw003 is also byte-identical to its archived JSON. Receipt: REPRODUCTION_RECEIPT002.json. Its checks use BigInt integers/rationals, including the corrected B005 numerator, inverse norm inequality and B006 majorant. No parameter scan or new high inverse was run.

Scripts use exclusive output creation. To reproduce again, create another NEW owned directory and copy the same sources, input, expected JSON and wrapper/comparator there before running. Do not overwrite the preserved failed wrapper or returned outputs. The wrapper's initial envelope error is intentionally reproducible.

An optional `node ./pencil_compare003.cjs` invocation failed at child_process.execFileSync with spawnSync EPERM before executing the copied pencil script. The failed wrapper and code copies are preserved. It was not retried; no RETURNED_PENCIL or PENCIL_RECEIPT is asserted to exist. Pencil inequalities were checked symbolically from the read code and displayed rational expressions only.

C095_seed_interval.py was read in full, including outward rounding, full-head residual and certificate generation. It was NOT run. No historical full seed solve, install, floating scattering calculation, verifier request or service change occurred. The legacy endpoints in the new exact functions remain source-dependent C095 certificate inputs; this review does not rename their old execution as a new one.

The full command/error history is in logs/COMMAND_LOG_FINAL.json, with READ_EVENTS.jsonl recording targeted mathematical file reads. Public-source text is not copied into that log; its read command, ranges and hash are recorded. Output truncation limits are stated in READ_SCOPE.json. A later finalization log covers packaging commands after the main log cutoff.

