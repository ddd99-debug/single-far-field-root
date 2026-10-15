# Closeout manifest assembly correction

The initial dossier builder correctly produced the 45-object ACCEPTED_OBJECTS_BINDING.json / ACCEPTED_OBJECTS.sha256 and the 16-entry FINAL_DOSSIER_BINDING.json. Its final PowerShell Sort-Object operation on ordered dictionaries incorrectly collapsed the combined CHECKSUMS.sha256 list to one entry. This is a manifest-assembly failure, not a mathematical or verification defect.

The initial checksum bytes are preserved as CHECKSUMS_BUILD_ATTEMPT_001.sha256. The complete CHECKSUMS.sha256 is regenerated from the already saved JSON records using an explicit path-keyed dictionary, with each object rehashed and checked. The packet files, actual requests/returns, acceptance, final result, dependency/source records and prior history are unchanged. The builder source is retained exactly as executed so this failure is not hidden. The complete check result is CLOSEOUT_FINAL_CHECK.json.
