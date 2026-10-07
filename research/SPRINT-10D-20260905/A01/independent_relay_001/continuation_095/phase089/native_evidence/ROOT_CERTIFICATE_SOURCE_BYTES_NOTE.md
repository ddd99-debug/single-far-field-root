# Root source-fence byte observation

Observed 2026-10-01 19:59:22 UTC. Read-only check; no source, certificate or frozen proof was changed.

The exact frozen proof hash remains 77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f. Its first Python fence starts at line 223. The byte capture from ` ```python\n(.*?)\n``` ` (without the spaces shown here to prevent creating another fence) is exactly 9248 bytes, SHA-256 cc32f77b473431b75868e8c4114987ca4dacb73036a9e234fd16981b3cf58d93, and matches `seed_interval_original.py` byte for byte. The captured body already ends with LF. Appending the fence-separator LF adds a blank line and creates a 9249-byte representation with hash 27bc9d7ea4da6f6a0e3cc6189e95f6127541c1af5731647703ca1e95d272434f.

This explains the current R2 checker field `original_seed_equals_first_fenced_python=false` if that checker compares capture-plus-separator to the extracted source. The independent reviewer should adjudicate the convention from its own frozen input and preserve its original diagnostic. Do not alter the source file to hide the diagnostic, or describe an extra trailing blank line as changed arithmetic. The portable source modifications are separately and exactly shown in PORTABLE_HARNESS.diff.

The private root byte-check receipt records both representations and the one-blank-line diff. It is an operational byte observation, not a mathematical verdict or a new replay.
