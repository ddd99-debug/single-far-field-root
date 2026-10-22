# Reader MCP call correction

The related sub4 tool-call record shows that its two failed live fact_get calls explicitly supplied project="cb-uniqueness-20261010t153933z". The helper's MCP configuration was already pinned to this project via PHAROS_PROJECT_DIR and role reader. This is the same optional-project-selector failure observed during main startup, not evidence that the fact graph was missing or that the verifier/backend was unavailable.

Main tested the reader role in a fresh real pharos mcp-call with explicit PHAROS_PROJECT_DIR and omitted the optional project selector. The actual response is saved in reader_fact_get_probe_20261010T1653Z.json. Future helper/reviewer tasks must tell the actor to omit that selector. No deployment code or fact store was changed.

The source helper's original report accurately records that its own live reads failed and that it used the saved mathematical readbacks. Do not rewrite that provenance to claim those earlier calls succeeded. Main's earlier full live reads remain the acceptance evidence; the new reader probe only confirms the usable calling convention.
