CHECKSUMS.sha256 covers the fixed verification artifacts listed in it, including the final verification JSON, structured checks, report, dependency graph, state delta, theorem-search responses, and canonical certificate replay evidence.

The native runner's live log.md is excluded: it is held open by the running process and remains mutable during this verification. No hash or immutability claim is made for that live log. The separately retained canonical_audit/replay.log is the completed certificate execution log and is included.
