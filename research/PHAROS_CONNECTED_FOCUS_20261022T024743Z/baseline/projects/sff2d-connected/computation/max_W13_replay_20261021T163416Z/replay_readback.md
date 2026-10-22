# W13 integer certificate: completed author replay

Status: both sequential DEFAULT pharos compute invocations exited 0.
This is a replay by max, the original author. It is execution/provenance
evidence, not an independent nonauthor certification or a native verdict.

All paths below are relative to the project root unless explicitly absolute.
The frozen new theorem is workers/max/drafts/W14_Airy_sign_native_pressure_frozen.md;
its exact audit input is computation/max_W13_replay_20261021T163416Z/frozen_theorem.md.
Both have SHA256 cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82.
Its reference metadata has SHA256
4330661a9e19b596615e3784cb1871b34bad5c76ab1c6c4d48c3023881eeccc1.

## Execution

1. pharos compute /home/ddd/src/Pharos/runtime/projects/sff2d-connected/computation/max_W13_airy_certificate.py
   started 2026-10-21T16:34:36Z, ended 2026-10-21T16:34:57Z, exit status 0.
   The main script was unchanged. Its complete stdout/stderr is
   airy.wrapper.stdout.txt, SHA256
   6e92553e32de1c3220ace4dcb83c85177e683738edc2e153dd786ab5d1d4af3f.
2. pharos compute /home/ddd/src/Pharos/runtime/projects/sff2d-connected/computation/max_W13_certificate_audit.py
   started and ended 2026-10-21T16:38:02Z, exit status 0.
   Its complete stdout/stderr is audit.wrapper.stdout.txt, SHA256
   dad0c536aff23afcfcbf0642270370cffa147c4c252b0dc0810f796c8f8cdd32.

There were exactly two invocations in this round. They ran sequentially,
with no --heavy, no bare Python, no sampling, and no changed mathematical
assertion. All scripts, wrapper outputs, backups, and execution artifacts
are within computation/.

Before the first invocation, original_airy_certificate.py,
original_certificate_audit.py, both original JSON files, original_manuscript.md,
and original_external_refs.json were preserved. pre.sha256 binds the
original inputs. After the first invocation, replayed_airy_certificate.json
was archived; after the second, replayed_certificate_audit.json was archived.
Both replay JSON files compare byte for byte equal to the respective
original JSON files. byte_comparison.txt records all successful comparisons.

The audit's only script change is one input path line:
from workers/max/drafts/W13_signed_Fock_monotonicity_complete.md
to computation/max_W13_replay_20261021T163416Z/frozen_theorem.md.
audit_path_only.diff records it; the arithmetic and all assertions are
unchanged. executed_certificate_audit.py preserves the exact executed script.
The historical manuscript was never overwritten. The frozen input was
copied and hashed before the audit and compared byte for byte afterward.

## Exact readback

The primary script's 4096 closed rectangles cover [-4,4]+i[0,1/2].
All eight x-block lower bounds are exact terminating rationals:

| x block | lower bound for the modulus |
|---|---:|
| [-4,-3] | 0.191825 |
| [-3,-2] | 0.206864 |
| [-2,-1] | 0.229143 |
| [-1,0] | 0.267398 |
| [0,1] | 0.350664 |
| [1,2] | 0.598580 |
| [2,3] | 1.540195 |
| [3,4] | 6.535659 |

Every cell passed the strict modulus >1/8 assertion. The lower endpoint of
each recorded strip_A_lower pair is used; the second endpoint is not an
upper bound for the true strip minimum.

The full wrapper output contains all eight core blocks (1024 closed
x-cells, width 1/128) and all eighteen negative-tail blocks (2304 closed
y-cells, width 1/128). Thus all 26 integral blocks were executed and retained.
The transcription script checked both endpoints of both integrals for every
one of the 26 printed rows against the regenerated JSON, and checked the
sum with the analytic infinite-tail budgets. It reported table_rows=26 and
all_named_elementary_bounds=true. No row was selected or sampled.

| total | main replay enclosure, exact rationals |
|---|---|
| J(1/2) | [276589/125000,2250613/1000000] = [2.212712,2.250613] |
| J'(1/2) | [-1540283/125000,-11917113/1000000] = [-12.322264,-11.917113] |
| J'(1/2)+6J(1/2) | [238503/250000,396641/250000] = [0.954012,1.586564] |

Using the printed manuscript tables, the audit obtains the slightly wider
exact intervals

    J(1/2) in [2212699/1000000,562657/250000],
    J'(1/2) in [-12322279/1000000,-5958551/500000].

It checks the strict coarse inequalities

    221/100 < J(1/2) < 113/50,
    -1233/100 < J'(1/2) < -1191/100,
    J'(1/2)+6J(1/2) > -1233/100+6*221/100=93/100>0.

The analytic exterior budgets remain J-tail [0,101/100000] and
J'-tail [-11/1000,11/1000]. Their derivations and all Nemes branch/sector
conditions are retained in the frozen proof. This replay does not replace
those written arguments.

## Hashes and retained text

| artifact | SHA256 |
|---|---|
| original and executed main script | 3ad2675c4877ed333643c9ca47ac9c13143b6cd2bcfb3d3fa9a552c74200de83 |
| original audit script | e21a21fda703592abac7d18fe60e49d8b4ea150c98cb706a8ed665a5416c6044 |
| executed audit script, path only changed | 1b66c12b30eb1591fadd6a9819bf73a955641a69fd06c504d5dfbfa554be625f |
| original and replayed main JSON | d770bf8729eca485173db0f4c56ed0782664ab1c8dffe610b28a7f683e5c4df8 |
| original and replayed audit JSON | dad0c536aff23afcfcbf0642270370cffa147c4c252b0dc0810f796c8f8cdd32 |
| historical manuscript, unchanged | a89674e1d22edabe14bd64bb7e852a8ca3e3d829fc97509827c5e3f542bad98d |
| historical reference metadata, unchanged | aa97c2ce917e37b5081c123adad4073dc026a841871be4aef96373206b29eee1 |
| frozen new theorem and exact audit input | cd96f20c3c5242682451f0a5bd53d8f77a2b61839ffdc1da1e4531ec9015cb82 |
| frozen new direct-reference metadata | 4330661a9e19b596615e3784cb1871b34bad5c76ab1c6c4d48c3023881eeccc1 |

post.sha256 binds scripts, JSON, historical files, new theorem, frozen input,
references, and complete wrapper logs. The separate *.exit_status.txt,
*.started.txt, and *.finished.txt files preserve each process outcome.

original_section6.md and frozen_section6.md retain the complete old and new
scalar proof; section6_reuse.diff records only its new header and accepted
input citations, explicit Nemes order hypotheses, the corrected reference
to the whole small-p negativity paragraph, and the first-pole scope citation.
The interval algorithm, finite tables, infinite-tail estimates, continuum
sign argument, and quantitative margin are unchanged.

No mismatch occurred. This closes exactly the execution/provenance check
identified in literature/notes/w13_integer_certificate_audit.md. The
mathematical claim remains UNVERIFIED until a later authorized native gate.

