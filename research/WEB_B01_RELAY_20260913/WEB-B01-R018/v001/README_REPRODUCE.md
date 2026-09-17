# R018 reproduction

Use Python 3.10+ and its standard library. Preserve the research-root hierarchy.

```sh
python WEB-B01-R018/v001/verify_source_pencil.py \
  --out /tmp/r018-new-run --check-local-inputs
```

The output directory must not already contain `source_pencil_checks.json`.
The script checks only new exact algebra. `--check-local-inputs` hashes the original
R016 and R017 RESULT files; it does not run their programs. Omitting the option
omits those hash records and therefore does not reproduce the same raw bytes.

Expected author output is in `run1/source_pencil_checks.json` and `checks.txt`.
A second-directory author replay is described in `REPLAY.json`. No actual entries
of the PDE Gram matrices T or G were calculated. Formal tensors, Laurent functions
and source-line test data in this script are not a substitute for actual outgoing
fields, full boundary verification, or independent proof review.

`CHECKSUMS.sha256` binds the immutable core except the checksum file itself.
Publication status is separate and requires an actual branch commit/readback.
