# Preserved mechanical authoring failure

The first apply_patch invocation was rejected before writing the proposed
new PROOF.md. Its actual error was:

    apply_patch verification failed: invalid hunk at line 95,
    'taking the triangular B tail, and adding the incident coefficients'
    is not a valid hunk header. Valid hunk headers: '*** Add File: {path}',
    '*** Delete File: {path}', '*** Update File: {path}'

One added line lacked the required patch prefix. No source file was
written by that rejected invocation. The subsequent successful invocation
constructed every patch-line prefix programmatically and wrote the
complete proof. This is a mechanical authoring failure, not a failed
mathematical or numerical test. No verifier or external process ran.
