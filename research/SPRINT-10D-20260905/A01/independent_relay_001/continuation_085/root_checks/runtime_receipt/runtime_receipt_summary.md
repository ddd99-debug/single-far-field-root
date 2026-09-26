# C085 runtime receipt

Operational status: observed healthy. Administrative receipt only.

- Existing verifier returned ok at 2026-09-26T12:44:41.6659833Z, reporting gpt-6-astra / ultra.
- Existing Horizon doctor completed 2026-09-26T12:44:41.6936563Z to 2026-09-26T12:45:17.2953047Z; config and historical handoff markers passed=True.
- Rethlas main HEAD887cc46427636bbdd235160a112f9a30ae81d040 matches official upstream; existing dirty paths preserved.
- Windows and WSL Horizon main HEADc8885e05f1d0dff40f727ec45d5238b3c80b6336 match official upstream and both remain clean. Installed WSL Horizon0.1.5.
- Lean (version 4.34.0-rc2, x86_64-unknown-linux-gnu, commit 6a10ac8c22beadecabdbb0919c2b50214762f91d, Release)
- Lake version 5.0.0-src+6a10ac8 (Lean version 4.34.0-rc2); codex-cli 0.155.0.
- Actual mathlib HEAD85e3a25e006c35636f0e53b0e9296caca2685bc0 matches manifest inputRevv4.34.0-rc2.

Compared with C084: all checked versions/branches/remotes/dirty-path lists unchanged=True. Git dirty comparison covers path/status only, not file contents. No initial failure or retry occurred. Configured Astra/Ultra inherited; hidden backend NOT_NEWLY_MEASURED. No new inference request or mathematical check was performed.
