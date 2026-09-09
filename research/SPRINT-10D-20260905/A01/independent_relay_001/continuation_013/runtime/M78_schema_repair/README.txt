Schema-only repair is PREPARED, not applied. Existing 116/116 export rows match.
The unchanged validator's isolated check_exports accepts the proposed 114 whole
file rows and one separately typed excerpt. The real old-schema failure is
retained in REPAIR_PLAN.json. This is not a Git/index publication validation.

Root execution from the relay root:
  python.exe -B .runtime/c013_m78_schema_repair/repair_binding.py --apply

The script first rechecks every old file/source, both reviewed proposed files,
the unchanged validator, and submitted request hash. It preserves original
binding and manifest bytes under the requested PRE_SCHEMA_REVIEW names, then
changes only those two active metadata files. New checksums have 118 rows and
include both histories, excluding only themselves. All 115 payloads remain
byte-exact; old frozen preparation, mathematical sources, spec, request and
validator are never modified. Root owns the already-authorized public repair.
No native verifier, Git, network, installation or certificate is invoked.
