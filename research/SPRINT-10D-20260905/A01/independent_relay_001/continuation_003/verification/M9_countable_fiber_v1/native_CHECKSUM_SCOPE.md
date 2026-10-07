# Checksum scope

CHECKSUMS.sha256 covers every archived file under this run directory except CHECKSUMS.sha256 itself and the native harness's live log.md. The latter is held open by the running parent process and is not an immutable verifier artifact. It was not modified or claimed to be checksummed.

The initial attempt encountered a file-sharing error for log.md. Its nonterminating shell error incorrectly allowed a displayed success message and a stale hash entry; that attempt is invalid. The original manifest is retained at raw_logs/checksum_attempt_1.invalid.sha256 for transparency, not as a valid checksum certificate.

The replacement manifest is built with terminating hash errors and is read back against all listed files. The frozen memory-channel copies in raw_logs provide the statement checks, reference checks, report, failed check and execution events independently of the live native log.
