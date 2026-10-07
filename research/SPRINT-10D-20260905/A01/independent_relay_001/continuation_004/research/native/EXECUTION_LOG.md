# Execution provenance

- RH_MODE=RETHLAS_ONLY; allowed history: root task packet, explicitly supplied continuation004 references, authorized native memory and prior results. Model policy: gpt-6-astra / ultra for mathematical lead, sole helper and existing native verifier. No new runtime, package, model dispatcher, paid API or formalization was used.
- Baseline captured 341 prior relay data/results/download files, before new research writes. Current lane and append-only native memory excluded.
- Mathematical primary PDFs were downloaded into this lane's sources/ directory, per current write boundary. Existing pdftotext extracted them.
- prepare_geometry_verification.py wrote exact UTF-8 statement/proof JSON. Its subsequent console print failed: `UnicodeEncodeError: 'gbk' codec can't encode character '\\xb2' in position 94`. The frozen JSON was then read with Python and serialized to stdout using ensure_ascii=True; content unchanged. The failing source is retained.
- verify_proof_service exposes only statement and proof arguments. The requested 3600-second timeout is not available as an argument; no unsupported timeout key was invented. The complete exact scoped request is preserved before invocation.
- No Goal, GitHub, branch, external workspace or frozen source mutation was performed.
