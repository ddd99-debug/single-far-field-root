# A04 computation and frozen-package readback

Execution backend: PHAROS. Installed package version: UNKNOWN.
The actual installed CLI answered pharos compute --help and pharos --help;
neither exposes a version in those outputs. No version is inferred.

All mathematical computations used pharos compute with an absolute script
path inside this project's computation directory and with NO --heavy flag.
The first relative-path invocation was rejected before execution because
the worker's current directory is not the project root. It was then run
with the correct absolute path. No bare Python/Sage process was launched.

Successful default-tier calls (listed by their purpose; the calls partly
overlapped with ongoing written reasoning):

1. stage11a_round04_highcoeff.py 3: full n-infinity coefficients through n^3.
2. stage11a_round04_residue.py: complete simple-pole recursion at n=-1.
3. stage11a_round04_reduce_residue.py: weighted adjoint for J derivatives.
4. stage11a_round04_highcoeff.py 3: constant k^2 derivative explicitly fixed
   to zero; the targeted high coefficient output was unchanged.
5. stage11a_round04_compact_pole.py: framed reduction of the J coefficient.
6. stage11a_round04_compact_pole.py: exact proposed Hc identity checked zero.
7. stage11a_round04_highcoeff.py 3: separate complete wall/bulk certificate.
8. stage11a_round04_identity_audit.py: eight exact written-identity checks,
   all zero, including both actual fifth-wall coefficients.

The chronological invocation record is in the worker tool log; no
independent physical sampling occurred. All calls
are terminal; no mathematical computation is in flight at packaging.
Scripts and their text/JSON outputs remain under computation with the
stage11a_round04 prefix. No computation is used as a correctness verdict.
The earlier high-coefficient v1/v2 and compact-pole v1 scripts are also
preserved as *_archived.py, reconstructed from the exact recorded source
patches. These archival copies were not re-executed. The final output files
are the latest versions; earlier terminal stdout remains in the worker tool
log. Earlier overwritten timing fields are not claimed to be recovered.

The mathematical proof contains the entire finite expansion certificate
and residue definitions. WHOLE_PROOF.md additionally embeds the full raw
pole expansion and the separate original-source derivation. The verifier
would not need a filesystem path or a computational rerun to read them.

Frozen object readback:

- FROZEN_OBJECT.json statement exactly equals the complete source statement.
- Its proof exactly equals the assembled complete proof string.
- WHOLE_PROOF.md equals that proof plus ONE final LF. The payload proof has
  48,415 ASCII bytes; the Markdown file has 48,416 bytes. This byte difference
  is explicit, not concealed as an exact-file match.
- All four source bodies (main proof plus three appendices) are embedded
  with explicit begin/end boundaries and standalone source SHA256 values.
- Accepted predecessors are 49bf9327e2f93d1d and edce6d1507222d53;
  external_refs is empty. aa913 was read for context but is not needed by
  the proposed whole statement/proof.

No fact_submit, helper, Goal, model, account, Git or paid-API operation
occurred in this round. Main's feedback was read before packaging; its
later independent reconstruction is NOT represented as native acceptance.
