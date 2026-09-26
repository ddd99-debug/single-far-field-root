# B1 actual path and transfer audit

Actual UTC transfer: 
2026-09-26T02:35:50.5714780Z
Actual working directory: 
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\c018_native_lead_001\generation
Original saved packet: 
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\c018_native_lead_001\generation\tasks\B1
Requested materialization: 
G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\.runtime\c018_native_lead_001\generation\results\c018_original\C018_NATIVE_LEAD_001\phase_075\tasks\B1

The original packet was saved at generation/tasks/B1, not at the phase_075/tasks/B1 destination expected by the lead. The source RESULT.md was actually present and read by this transfer. This is a location mismatch; no source proof was reconstructed.
The lead reported an actual ENOENT when reading its expected RESULT.md. No write or copy error occurred in this transfer. All copied bytes were compared using SHA-256.
The unchanged proof and all failed and successful computation artifacts were copied. The original source folder is retained.

Original packet hashes checked at both locations:

d980ecf463c9cc8a4581c342e43124a4f249a2b781546919e7ef1d88c0e9f194  CHECKSUMS.sha256
ae9a48b1de379e07f98681a5f66a62ff9e1a3668d3cfbbaaf8f46dfcd7d9c47d  DEPENDENCY_GRAPH.mmd
da6f9affee72e9512acb59f1469f42dbf6ca99663ccb9cfc0224eb8630726439  hostile_shell_exact.log
7f0441c904c4b4456f69a3ec5b10c98747c203e8a11957a535affdb1e93f6dfd  hostile_shell_exact.py
f9c446682242d28d9788409baa8d4c1b61ca679060d34a779103b613c9ec93c3  hostile_shell_sympy_failed.log
e5623dc777414843ac672e3fa5de894e2c7afa30a59fb7a7a2d2ae19a8306ac7  hostile_shell.py
d1555bcc5b4e9217fb8d67b3a7ea4473074b52659c86b1c8edac1402b12cb51b  INITIAL_JUDGMENT.md
9adc2a582d32b5ce6aa086a7d0f389b31475dd14e38a6c505cb6523ec54c80b1  PROOF.md
23be67911e681daca0601ece2ce7752d189b8dd1467388e302607a6c7afc0be4  RESULT.md
f7c44d26d51927eb17e8c8c52c28a298b69c572d030e5fd225dcbcfcfdc6499a  search_raw_latest.json
3400e8385e43d835e9b27ef87eefff91d425c7719fdd2aac8dc68175566932fe  STATE_DELTA.json
