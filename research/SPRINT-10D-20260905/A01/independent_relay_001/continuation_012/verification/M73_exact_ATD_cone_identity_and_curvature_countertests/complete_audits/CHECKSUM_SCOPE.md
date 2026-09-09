# Checksum scope

CHECKSUMS.sha256 covers the finalized verification artifacts, retained primary sources, rendered evidence, independent audit records, and the run's memory snapshot. It excludes itself and the runtime-owned live log.md, which remains open for writing by the native runner and cannot have a stable final digest during this turn. This does not affect the written verification.json or the retained raw retrieval logs. No mathematical conclusion depends on the live log.
