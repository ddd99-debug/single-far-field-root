# R011 public native evidence scope

`PUBLIC_EVENTS.jsonl` preserves the public item stream exposed by native CLI `--json`. It is not by itself a claim to contain every function-execution envelope in the native session. In particular, B001's successful exact BigInt check was returned through a public `functions.exec` call, while the CLI item stream mainly described its nested command/file activity.

`audit_public_calls.py` therefore exports each completed R011 stage's actual public function/custom-tool calls and corresponding tool outputs into `PUBLIC_TOOL_CALLS_AUDIT.json`, bounded by its real native thread and dispatch/completion timestamps. It does not export reasoning messages. The saved function arguments are executed public tool code, not reconstructed prompts or reconstructed historical reasoning.

B001's seven BigInt pass lines were found in the actual output of `call_dab5649177534dc0a7f56f721ef1c1a6`; they are not inferred solely from its author-written log. Its preceding Python launcher failure (9009, no checks executed) remains preserved. These checks certify only the reported polynomial identities, not the PDE reasoning, source realization, or original theorem.

Prepared prompts, actual user-visible native prompts and hashes remain separately bound by `VISIBLE_DISPATCH_AUDIT.json`. The R001 historical missing early visible instructions remain missing; this current-stage extraction does not reconstruct them. Raw session or reasoning records are not published as mathematical proof evidence, and no native memory write/search success is claimed.
