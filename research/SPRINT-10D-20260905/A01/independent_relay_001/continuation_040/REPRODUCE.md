# Reproducing the preserved arithmetic

The full mathematical inputs are `native_phase_026/req1.json` and `req2.json`, with identical readable statements and proofs in S1/P1 and S2/P2. The public proof closure includes C, F, A1 and G. A hash or the certificate output alone is not a proof of their analytic applicability.

To replay arithmetic without modifying this evidence packet, copy the following exact sources into separate writable temporary directories and run them with the existing Python interpreter. They use the standard library; no installation or upgrade is required.

- Base: `verification/req1/replay_base/cert.py`. Its expected complete output is the adjacent `CERT.json` and its recorded run is `replay_report.json`.
- Odd-charge parameter certificate: `verification/req1/replay_odd/cert.py` together with its exact `h2.json` approximants. Expected output: `ODD2.json`.
- Extra radial-degree exclusions: copy all of `verification/req2/carrying_audit/base_cert.py` and `radial_replay.py` into the same writable directory, then run `radial_replay.py`. Expected output: `RADIAL.json`.

Each source is preserved byte-for-byte. Its output paths and interpreter invocation can be inspected before execution. The actual independent runs and results are already included; publication did not rerun unchanged mathematics.

The native service convenience wrapper `verification/req1/replay_certificates.py` expects its original `prompt.md` layout. That redundant service prompt is deliberately not copied into this public packet. Use the direct extracted scripts above, or reconstruct the service prompt from the exact request with the recorded run ID and documented service format. Do not run that wrapper in this packet and assume its missing input is a failed certificate.

Complete third-party PDFs and raw unmatched retrieval results remain in the private preserved research workspace. Public audit reports provide primary source links, precise scope comparisons and the deductions actually used. No external global degree theorem is imported in place of the supplied physical proof.
