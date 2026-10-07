# Restoring the twelve original JSON files

Twelve oversized JSON paths in this C013 publication are explicitly represented
by `c013-lossless-byte-parts-v1` descriptors. A descriptor is new JSON metadata;
it is **not** the original mathematical data or original inventory JSON. The
uncompressed `.txt` parts contain consecutive unchanged UTF-8 bytes. Each part
is at most 524,288 bytes. Repeated identical whole files share a SHA directory.

Every descriptor records the original whole byte length and SHA-256 and the
ordered part paths, hashes, lengths, and half-open byte ranges. Part names are
fixed to `continuation_013/runtime/lossless_parts/<logical_sha256>/part-0001.txt`
and consecutive numbers thereafter. Concatenation recovers the complete original
file, including whitespace and line endings. Parts need not be standalone JSON.

The standard-library CLI needs only the published descriptors and parts. From
a complete public relay checkout, run:

```text
python continuation_013/runtime/recover_lossless_parts.py --source-relay <relay-root> --output-directory <new-output-directory>
```

The output root must not exist and its parent must already exist. Output paths
reproduce the original relay-relative paths. All selected descriptors, complete
part ranges, hashes, UTF-8, and reconstructed JSON are checked before creating
output; every output file is then created exclusively and checked again by full
size and SHA-256. Duplicate JSON keys, nonfinite literal constants, nested
descriptors, private part paths, and nonconsecutive part names are rejected.
`--descriptor <continuation_013/path.json>` can be repeated to select a subset.
With no selection the CLI finds all C013 descriptors; it excludes `.runtime`.

Use a short output path on Windows. The CLI rejects a restored path with 260 or
more characters before writing. A new source-internal directory is allowed only
under `<relay-root>/.runtime/`, for example a previously nonexistent `.runtime/rr`;
every other source-internal target is rejected. A new directory outside the
source relay is also supported. Existing outputs are never overwritten. If an
I/O failure occurs after creation, retain that partial directory and choose a
different new output directory for a retry. The source checkout is not modified.

The restored **twelve-file tree is not a runnable copy of the full project**.
To run original author or verifier scripts that expect full original JSON,
first copy all public relay files into a separate independent working copy.
Then replace the twelve descriptor files **in that working copy** with the
corresponding recovered original JSON files. Never replace files in the source
publication checkout in place. Relative source dependencies still require the
rest of the published relay. Recovery itself runs no mathematical programs and
does not establish a new theorem or verifier verdict.

Publication validation distinguishes the physical descriptor/part bytes from
the verified reconstructed logical bytes. Existing logical inventories and
original whole-source bindings refer to the latter. Recovery verifies descriptor
self-consistency; trusted physical publication manifests additionally establish
which descriptors and parts are the published ones.
