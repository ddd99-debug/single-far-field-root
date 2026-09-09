# Resume at the frozen M83 candidate

Source directory relative to the relay:
`.runtime/c013_quadratic_vertical_exploration/`.

Candidate: `M83_quadratic_vertical_waves_have_no_bounded_zero_wall`.
The complete claims are T1 and T2 in STATEMENT.md; the complete analytic
proof is PROOF.md, Sections 1-8. Scope and contribution attribution are in
LIMITS_AND_PROVENANCE.md. Fresh verifier acceptance has not occurred.

The root-proposed Picone epsilon identity closes the bounded positive
nodal-domain argument without boundary regularity. Positivity of -u_YY
comes from the two finite roots on each positive vertical fiber. The
identity forces u proportional to -u_YY, contradicting Y-independence of
the latter. The exact spherical-distribution condition is
`(omega dot e)^3 g = 0`, not equatorial set support.

Use `freeze_packet.py --check` for a read-only complete manifest check.
The initial `--freeze` is create-once and refuses an existing manifest.
The manifest base is this directory. CHECKSUMS.sha256 contains every other
regular file recursively, including the checker itself; it excludes only
CHECKSUMS.sha256 and therefore has no checksum self-cycle. No file should
be added to this frozen directory for later export or verifier metadata.

Next authorized action belongs to root: complete read and, if desired,
one complete fresh verification request with all claims, proof, provenance,
and the actual integrity record. Preserve this source unchanged. Handling
M82 verifier artifacts is a separate mechanical task gated by root's
explicit actual terminal notice, not a mathematical dependency of M83.
