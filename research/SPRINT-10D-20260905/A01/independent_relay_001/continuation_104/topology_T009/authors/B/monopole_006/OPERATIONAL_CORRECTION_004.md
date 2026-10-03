# Preserved accounting display correction

The first finalization command exited successfully and verified both older checksum lists, but the aggregate stdout field preserved_entries was null. PowerShell Measure-Object did not retrieve the entries key from the ordered dictionaries as intended. Individual checksum-set counts and all verified hashes were already present in INTEGRITY_GENERAL_RATES_004.json.

The original exact script and stdout are preserved as FINALIZE_GENERAL_RATES_004.run001.ps1 and FINALIZE_GENERAL_RATES_004.run001.stdout.txt. The final script uses explicit dictionary-key indexing to sum the counts and was rerun. This is one operational accounting-display correction, zero failed commands, zero mathematical computations, and no alteration to the frozen mathematical derivation or either earlier checksum set. The old source/read-command errors remain preserved in their original records.
