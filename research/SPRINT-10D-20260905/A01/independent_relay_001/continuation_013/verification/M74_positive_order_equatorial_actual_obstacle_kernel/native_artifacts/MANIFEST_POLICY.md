# Manifest policy

CHECKSUMS.sha256 uses paths relative to this run directory. It covers the submitted prompt, final verification JSON, reports, frozen memory snapshots, primary PDFs and extracts, rendered reading pages, retrieval records, source code and completed arithmetic logs.

The manifest explicitly excludes:
- CHECKSUMS.sha256 itself, to avoid self-reference.
- log.md, the runtime-owned transcript which may still be writing during and after this worker's final response.

The original memory channels are outside this manifest; their copied final snapshots are included. No live log is represented as frozen. Checksum comparison is printed to the execution tool after the manifest is written; that output is not written into a file that participates in its own digest.
