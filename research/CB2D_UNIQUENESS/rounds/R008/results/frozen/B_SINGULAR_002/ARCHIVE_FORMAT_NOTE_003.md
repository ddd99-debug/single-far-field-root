# Append-only archive format correction

The first archive script parsed correctly and ran, but stopped before
creating a QA log or checksum manifest. Existing native memory meta.json
contains both RH_MODE and rh_mode keys. These are distinct keys in valid
JSON; PowerShell's default ConvertFrom-Json object projection cannot retain
both and reported that -AsHashtable is required. This is not a native
memory rejection, verification refusal or mathematical finding.

ARCHIVE_ATTEMPT_RETURN_002.json preserves the actual failed execution.
archive_002.ps1 and the partial memory_snapshot_002 directory remain
unchanged. No partial snapshot is called a complete archive.

The new numbered archive_003.ps1 uses ConvertFrom-Json -AsHashtable to
preserve the actual keys, and creates memory_snapshot_003 and QA_LOG_003.
CHECKSUMS_002.sha256 will bind the completed packet, including this note,
the preserved first attempt and its partial snapshot. No existing input,
memory record, mathematical artifact or partial archive is rewritten.

The archive-format correction changes no mathematical claim or role action.
