# Import into the local single-far-field repository

Assume this ZIP is saved on the Windows Desktop as:

`R000_EVIDENCE_IMPORT_PACKET.zip`

In Ubuntu, run:

```bash
cd "$HOME/math-research/single-far-field" && \
mkdir -p evidence/R000/library_materialized && \
unzip -q "/mnt/c/Users/dell/Desktop/R000_EVIDENCE_IMPORT_PACKET.zip" \
  -d evidence/R000/library_materialized && \
( cd evidence/R000/library_materialized/R000_EVIDENCE_IMPORT_PACKET && sha256sum -c SHA256SUMS.txt )
```

Expected result: every listed file prints `OK`.

Do not copy these files into `control/`. They are evidence inputs for the takeover audit, not canonical state files.
