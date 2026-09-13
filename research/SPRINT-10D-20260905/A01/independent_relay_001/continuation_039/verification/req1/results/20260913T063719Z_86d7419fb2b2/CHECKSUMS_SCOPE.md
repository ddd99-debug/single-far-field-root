# Checksum scope

CHECKSUMS.sha256 covers the completed verification artifacts, independent audit notes, all retained computational sources and raw computational logs, exact computation outputs, reference records, and the archived first checksum attempt.

It excludes itself and the native harness's live log.md, which is held open and continues changing while this verification turn runs. That operational transcript is not a proof premise. All mathematical computation logs are separately preserved and covered.

CHECKSUMS.initial_attempt.sha256 is retained for audit only. Its attempted inclusion of the locked live harness log triggered nonterminating PowerShell errors. The final manifest was regenerated and verified using strict per-file error handling.
