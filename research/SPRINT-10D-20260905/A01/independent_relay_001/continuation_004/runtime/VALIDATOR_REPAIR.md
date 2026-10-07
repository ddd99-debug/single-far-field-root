# Controller validator schema repair

The first final provenance validation stopped with KeyError 'author_source'
after a newly added source-hash check assumed that every transport record
also carried a source path. Original M14 and M18 records contain the exact
author source SHA256 but omit that path field.

The validator now resolves those two original schemas to their unchanged
author proof paths and checks the recorded SHA256 there. Missing unknown
sources still fail. No transport record, proof, verifier input, verdict or
baseline file was changed. This was a controller-schema error, not a
mathematical rejection. Subsequent actual validation results are recorded
in the private publication receipt and reported after they complete.
