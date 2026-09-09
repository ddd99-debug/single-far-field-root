# Reproduction

Use the permitted installed interpreter only. No package installation is needed.

From the current verification workspace:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T055544Z_8eeec7a37aa0/check_force_algebra.py'
```

Expected output is the preserved JSON in check_force_algebra.stdout.json: PASS, 15 force checks, 5 radial-flux checks and 3 torque checks. stderr is empty and the exit code is 0. These finite polynomial checks do not verify the PDE, operator estimates or theorem.

For the analytic audit, follow SEQUENTIAL_AUDIT.md in textual order; independently recalculate the layer jumps, the full rotation-commuted operator estimate, uniform exact inverse, scaled C1 expansion, stress flux and phase signs. Then apply uniqueness, axial symmetry and IVT at fixed interval. Verify the compactness lower bound before specializing to the selected moving center.

For the supporting identity, read references/momentum_identity_PROOF.md in order and check the finite-radius mixed-flux divergence calculation rather than assuming a componentwise momentum law.

Primary source URLs:
- Serranho dissertation: https://d-nb.info/988952734/34
- Banjai-Sauter author manuscript, Proposition 3: https://www.math.uzh.ch/d.php/publication/371

The downloaded PDFs, extracted relevant text, inspected page PNGs and raw arXiv theorem search responses are preserved in references. See reference_checks for exact normalization and context comparisons. Unmatched retrieval results are not counterevidence.

Run the packet builder only after verification.json is successfully written; it archives this run's current memory, produces the sequential audit view, and calculates the SHA-256 manifest. Its code is audit packaging, not mathematical evidence:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' 'results/20260909T055544Z_8eeec7a37aa0/build_audit_packet.py'
```
