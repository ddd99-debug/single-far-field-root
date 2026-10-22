# Pharos two-project research archive

Verdict: CHECKPOINT. Original 2D and 3D targets remain open. Archival does not promote drafts or upgrade mathematical claims.

MANIFEST.json lists every selected public research file, its original SHA-256, storage path and encoding. Small text is directly readable under projects/. Large files, raw logs and binary references are losslessly gzip-compressed and content-deduplicated under objects/. Unchanged handoff entries point to their earlier immutable snapshot paths.

Included: problem statements, guidance, checkpoints, routes, accepted fact bodies, verifier requests and reports, author drafts, public results, failure records, global research memory, public actor logs, mathematical computations, literature and historical source snapshots. Pinned Rethlas refs and the existing partial-clone object caches are preserved offline; MIRROR_SCOPE.json explains that missing historical blobs remain in the original repository.

Excluded: account credentials, private actor homes and local memory, process locks, compiled caches and reproducible third-party tool installations. These remain on the local machine. No research source is deleted. Four public literature-cache/log files have JWT-shaped web tokens redacted in the upload copy only; the manifest binds original and redacted hashes and byte offsets, without token values. Exact exclusion and symbolic-link inventories are in the manifest.

Restore selected public project files with restore.py from this archive, passing the checked-out repository root, this MANIFEST.json and a new destination directory. Runtime credentials and installed tools require the existing local deployment.
