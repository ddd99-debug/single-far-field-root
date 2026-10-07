# Operational manifest-reference correction

The first role-manifest sweep correctly checked every original author/reviewer manifest, all with zero mismatch, but also treated C/monopole_004/PARENT_CHECKSUMS_REFERENCE.sha256 as local to the addendum directory. That file is a byte-identical COPY of C's parent manifest, so its 26 relative paths must resolve in authors/C. The wrong base produced 26 spurious missing/different-path findings, not 26 modified source files.

The full initial report and initial script are preserved with WRONG_REFERENCE_BASE names. The parent/reference SHA256 equality was explicitly checked before correcting the resolution base. No author/reviewer file or original checksum was changed. The corrected sweep records each resolution base explicitly. This is an operational audit-script error and repair, not a proof error, failed mathematical certificate or verifier rejection.
