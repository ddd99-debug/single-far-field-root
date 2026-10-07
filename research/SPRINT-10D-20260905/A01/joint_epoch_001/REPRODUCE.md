# Replay instructions and evidence boundaries

Run from G:/RH_A01_20260908_001/joint_epoch_001/worker in PowerShell.
Use the explicitly authorized existing Python; no installation is required.

```powershell
& 'C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe' results/fixed_incidence/JOINT_A01_20260908/audit/replay/C7/certificate.py
& 'C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe' results/fixed_incidence/JOINT_A01_20260908/audit/replay/C8/certificate.py
& 'C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe' results/fixed_incidence/JOINT_A01_20260908/certificate_geometry.py
& 'C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe' results/fixed_incidence/JOINT_A01_20260908/inventory.py
```

The first two commands operate on copies, never the immutable frozen input
locations. Both returned exit 0 during this session, and their complete
replayed JSON equals the corresponding frozen JSON. The third returned exit
0, checked 125 exact Hankel magnitude identities and the finite lower-bound
arithmetic. Its bounds are exact inequalities, not computed scattering
residuals. The infinite harmonic assertions and divergence require the
written analytic proof.

Request 001 is audit/request_001.json; its source/report freeze is
audit/FREEZE_001.json. It was submitted through the native
verify_proof_service MCP tool to http://127.0.0.1:8092/verify using the
installed 3600-second timeout. Run_id is 20260908T052746Z_db75b1647b3f;
the exact response is audit/response_001.mcp.json. No gap was reported.

Request 002 is verification/run002/request.json and the exact statement
and proof are also saved separately there. Its freeze is
verification/run002/FREEZE.json. It passed with run_id 20260908T054704Z_31ef983d8735.
Request003 (20260908T060321Z_c8791c7a6afc) was rejected for one false radiation assertion.
The exact repair is verification/run004/repair.diff; request004 reran the
whole repaired chain and passed with run_id 20260908T062227Z_c8791c7a6afc.
All exact requests, reports and freezes are preserved. No request remains
live. Consult STATUS.md before any future replay.

For a new native replay, use the literal statement and proof strings of
the frozen request, one request at a time, and preserve the complete real
response under a new numbered directory. Ask for gpt-6-astra / ultra, keep
the service's 3600-second timeout, and retain every real failed report.
Do not overwrite earlier requests or call an accepted scope a terminal A/B
proof. The model pair reported by /health is configuration evidence only;
effective backend routing remains UNVERIFIED.

Public text extraction was:

```powershell
pdftotext -layout downloads/1708.06307.pdf downloads/1708.06307.txt
pdftotext -layout downloads/2212.14579.pdf downloads/2212.14579.txt
```

The task and reports have no GitHub publication role. No fresh Lean build
is part of this replay; see FORMALIZATION_BOUNDARY.md.
