# Operational checksum-reader repair

The first audit.py treated the old top-level packet CHECKSUMS as relative to its containing result directory. That particular phase001 inventory is workspace-relative, so the reader constructed nonexistent doubled results/.../results/... paths and failed its assertion. audit1.py and audit_old.json preserve the diagnostic. No frozen-file change was inferred from these incorrect paths.

audit2.py uses the workspace anchor for that top-level inventory and checks only its frozen result entries; each phase-local checksum manifest retains its own directory anchor. It checked601 available frozen-result entries with zero mismatches. It also bound req1 to S/P/resp1 and reqv to SV/PV, and checked that PV contains the exact cert2.py and c2.json bytes. The response binding for reqv will be completed after the actual response arrives. Append-only memory and current runtime inputs are not falsely treated as phase001-frozen result files. No earlier file was repaired or modified.

Final note: both actual response bindings are now complete in BIND.json, including respv.
