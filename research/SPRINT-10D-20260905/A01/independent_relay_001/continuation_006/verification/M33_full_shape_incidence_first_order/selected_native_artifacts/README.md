# Selected actual native artifacts for M33

This directory contains 33 complete selected files, totaling 125,888
original bytes, from the actual private fresh run
`20260908T184641Z_06546b8c20ae`. Every selected file was read before
export. All copies were checked byte-for-byte and by SHA-256 against
their private originals. `EXPORT_BINDING.json` records the complete
source-to-export mapping, sizes, hashes and exclusions.

Only short numerical or operational `.log` filenames were changed to
`.txt`; their contents, line endings and terminal whitespace are
unchanged. No certificate or verifier was rerun during this export.

## Included evidence

- `certificate_audit/` contains the entire certificate Python program,
  complete submitted and replayed JSON certificates, all 128 inverse
  row-bound strings and exact rational root records, replay runners
  and execution metadata, short stdout and empty stderr, the complete
  supplementary checker and its output, installed arithmetic
  docstrings, artifact-comparison code and result, and the complete
  native finite-audit report and dependency/scope records.
- `radial_topology_audit/` contains the full native audit report and
  all 24 ordered checks, complete reference and primary-access
  records, the initial and fallback source-access scripts, the
  operational failure/fallback transcript, and the dependency/scope
  records. The paper itself and its extracted or rendered content
  are deliberately absent.
- `packaging_repair/` preserves both the original failing and corrected
  packaging scripts, the recorded traceback with its initial erroneous
  diagnosis and subsequent correction, and the metadata finalizer.

The certificate program SHA-256 is
`43b9a184bff93eaf9b9305b1c1b50efc4f88727cb90b9b930415dd3c27532e00`.
The complete replayed certificate SHA-256 is
`ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`.
These match the actual native replay and comparison records.

## Preserved differences and repair history

The submitted certificate has 18,401 bytes and the replayed certificate
18,399 bytes. Their entire parsed JSON contents are equal, including
all row strings and root records. The exact byte difference is one
additional terminal CRLF in `submitted_certificate.json`. Both files
retain their distinct original hashes; neither was normalized.
`detail_checks.json` and the short `details_stdout.txt` are byte-equal.

The native detail-check result initially records a direct comparison
against the submitted packet. The later `artifact_comparison.json`
records extraction from that run's prompt and full structural JSON
equality. Both historical records are retained as produced, rather
than rewriting the earlier wording to describe a later step.

The initial packaging failure was `KeyError: 'record'`. The preserved
diagnostic first blamed unwrapped `verification_reports` payloads;
its appended correction identifies the unwrapped automatic
`event_type=memory_append` entries in `events.jsonl` instead and states
that `verification_reports` entries are wrapped. The corrected reader
uses `entry.get("record", entry)` and permits the already-created
snapshot directory. The original failing script and incorrect
diagnosis remain visible beside the correction. This was packaging
repair, not a modification of the submitted mathematical inputs or
the native verification verdict.

The source-access attempt failed with
`ModuleNotFoundError: No module named 'pypdfium2'`. The successful
fallback used existing Poppler `pdftotext` and `pdftoppm` through the
same installed Python. Its actual HTTP status, source hash, tool
paths and exit codes are preserved. No package installation or
replacement runtime is asserted. No source-access script was run
again while creating this export.

## Reproduction and portability

For a numerical replay, copy the certificate program into a fresh
working directory and give it a fresh output destination. With a
compatible existing python-flint installation, the invocation is

```text
python -X utf8 certify_complex_dipole.py --output fresh_certificate.json
```

The historical runner and detail checker write fixed output names;
use a separate working copy when invoking them. Their original
`.log` references are preserved in code and metadata even though
this export displays those existing logs as `.txt`.

The historical artifact comparator expects its original parent
`prompt.md`; the complete native prompt already exists in the parent
M33 packet as `NATIVE_PROMPT.md`, with its own binding. This selected
directory does not rewrite the comparator's assumptions or duplicate
the full prompt. The packaging scripts additionally require private
memory records, which are intentionally not exported. They are
historical failure/repair evidence, not standalone public entrypoints.
The source-access scripts would retrieve/extract/render a paper if
run; none of those paper outputs is included here.

## Scope and exclusions

No full PDF, extracted paper text, page image, full native log, private
memory payload, secret, broad recursive checksum inventory, or raw
unneeded literature-search response was copied. No existing exporter,
inventory, rolling entrypoint, other M33 file or source-run file was
edited. No verifier, numerical replay, renderer, installation, paid
API, publication or B action was performed for this export.

The finite certificate is one carrying premise of M33's complete
infinite-operator and physical first-order proof; it is not by itself
that proof. The parent M33 directory retains the full statement,
proof, native prompt and actual native report. M33 concerns its
specified R/C/S first-order and auxiliary statements. It does not
establish an exact nonlinear same-data pair, continuation to the
single-plane endpoint, or unrestricted inverse-obstacle uniqueness.
