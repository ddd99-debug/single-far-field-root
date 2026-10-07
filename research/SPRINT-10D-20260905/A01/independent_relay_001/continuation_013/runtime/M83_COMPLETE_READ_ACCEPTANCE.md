# M83 complete scoped acceptance

Recorded by root: 2026-09-09 12:37:28 UTC.
Original Goal: ACTIVE / UNRESOLVED. This accepts exactly M83 T1 and T2;
it is not a physical counterexample or full-class uniqueness proof.

Candidate: M83_quadratic_vertical_waves_have_no_bounded_zero_wall.
Native run: 20260909T120652Z_46f5a9be1db2.
Native session: 01a08610-5c8c-73a0-bc03-bfb29cb4a620.
The actual complete request started at 12:06:52.973932 UTC (66018a).
Transport finished at 12:17:03.575797 UTC. Root consumed handle 57464
with actual exit 0 at 12:24:29 UTC (afed4a). These are different observations.
Native verdict: correct; critical_errors and gaps are both empty.

## Exact accepted mathematics

Fix k>0 and a physical unit direction e. T1 says that a nonzero complex,
globally real-analytic Helmholtz field W on all R3 with partial_e^3 W=0
cannot vanish pointwise on the entire topological boundary of any nonempty
bounded open set Omega. No connectedness, boundary regularity, eigenvalue
simplicity, nodal regularity, saddle trace or angular support is assumed.

Root checked the positive-phase reduction and global positivity component
trapped in Omega. Every maximal positive vertical interval is bounded and
has two distinct finite roots; quadratic degree therefore forces
v=-u_YY>0, while v_Y=0 and v satisfies the same Helmholtz equation.
Compact interior superlevel truncations prove u in H_0^1(N) on the rough
component N. The same approximation makes u^2/(v+epsilon) an admissible
test for each fixed epsilon. The two weak equations give exactly

    integral |grad u-u grad v/(v+epsilon)|^2
      = k^2 integral epsilon u^2/(v+epsilon).

Dominated convergence on the right and Fatou on the left imply u=cv on N.
Differentiating twice locally contradicts u_YY=-v<0. There is no unproved
boundary trace, smooth-boundary Green formula, Hopf assertion, spectral
simplicity, uniform bound on u/v, or uniform integrability of the squares.

T2 treats every intrinsic complex-linear g in D'(S2), with arbitrary
per-distribution finite order. Its entire spherical wave is injective and
partial_e^3 W_g=(ik)^3 W_{(omega dot e)^3 g}. The exact equivalent angular
condition is (omega dot e)^3 g=0. Compact pushforward, both Gaussian
integral interchanges, all required derivative seminorm limits and smooth
sphere extensions were checked. Mere equatorial set support is insufficient:
the stated local third normal derivative satisfies t^3 h=-6a delta(t).
There is no finite-measure or fixed tangential-order replacement.

This does not classify higher directional degrees, all saddle traces, all
equatorial distributions or general strict-cap LG. The native report's
outside-scope physical-to-entire arrow is preserved as an original record,
but root does not adopt it as a viable direct-equality research premise:
M81 PB already excludes direct agreement with any entire field for a
nonempty original physical obstacle. An indirect argument would need its
own proof. No physical directional-polynomial identity is supplied here.

## Complete reads and actual bindings

The full frozen statement, all eight proof sections, all author accompaniments
and independent precheck were read before submission (8593a1, 7087b5).
Root subsequently read the complete native RESULT (68c5e0), actual assembler,
all ten statement records with 60 check strings, reference record, report
records and final manifest (abbd87); full events and source-integrity receipt
(6202b6); exact response/transport and the entire supplemental T2 helper final
(4ed628). This supplemental helper is not another verdict on T1.

The actual PowerShell manifest writer, original cwd and successful receipt
were read (a707df). The complete export controller was read (d82b6b), followed
by its complete correction, README, exact mappings, final run binding and
checks (ee3208). All original assembler/result/manifest differences, appended
events, and complete selected native process/warning/terminal excerpts were
read (0f9b66); memory representation comparisons and selected-file inventory
were read (4d22dd). Large source/hash inventories are mechanically checked,
not claimed as individually hand-proved statements.

| Object | SHA256 |
|---|---|
| Author STATEMENT.md, 2218 bytes | 46f5a9be1db2a11bc3003a325cea2208a2ec5d4be046e84978a0475194203c85 |
| Author PROOF.md, 11941 bytes | afc2f83683c87ed8d62b5f82669bccd6ae455e2f0e186fbd159b020fe0486a07 |
| Actual request.json | e42838c224a04714637da5734a1dbb6bc285f3887d76335e4f2a32482457814d |
| Complete native prompt | 3aca707ac04f57ddcc6c6b7e56a02c6cf857fd41057da10820bddd09b89697d5 |
| Actual raw response | 18c123947ed41ac60ed52b3df5dc94662b987025d892301ec212b46eb1ac8187 |
| Final export controller | aa6c06c4193c5740f7b308ad308ac5d7e2db255dc6f6640e1de835c6886ceb0a |
| Reviewed export plan | 38142c556203ce32eacca1acf8b05a70b2ecadbf0ef08bcbbc9e0569405ebeee |
| Final public export checksum | 301e2709cf9b620a5ad39fab329040ec25c7885a9de827e1768e32e9a4f75c07 |

The request reconstructs the full proof and five full appendices, with
explicit line-ending normalization distinguished from original byte identity.
Seven existing author/precheck whole-file bindings are checked and reused.
Root's actual --check exited 0 (7b3f2b); actual --export with the reviewed-plan
SHA exited 0 (52c20f). The export has 65 files: 54 whole sources, nine exact
excerpts and two binding/checksum files. The unchanged pure validator checks
every selected binding. This was a mechanical export, not a repeated native
or numerical verification run.

## Original failure and manifest history

The final 19-row native manifest was written by the recorded PowerShell
command relative to RUN; every current stable row and the complete inventory
match. It excludes the manifest itself and the runtime log. The subsequently
edited Python assembler was not rerun over its exclusive output files.

The old 17-row manifest keeps its original RUN base although archived under
logs. Two old files survive under explicit archive names; its old log hash
matches exactly the first 118852 bytes of the 213156-byte terminal log.
All 17 historical references resolve, while three original names differ
from their current full bytes. The original failed live-log read established
a sharing/access failure, not an actual byte mismatch at that instant.

Five archived memory files and six terminal memory files retain their own
bytes. Nonempty snapshots used LF and the terminal originals used CRLF.
After explicit normalization, statement/reference/report records agree;
events grows from 18 to 20 records. The empty mathematical failed-check
files agree byte for byte. No blanket raw-memory equality is claimed.

Two native assembler failures, one locked-log hash-check failure, one helper
hook error 206, all original source/result/manifest changes and the complete
helper final are retained. Private export preparation also failed once
(50e26e exit 1) by expecting a payload wrapper instead of M83's direct verdict
record; the original script, failure and exact fix are preserved. Corrected
collect and private freeze succeeded (a72b68, 4ba175). None changes the
mathematical source or hides a failed mathematical check.

There was no external-paper dependency, numerical proof program, numerical
replay, new Lean compilation or axiom audit in M83. Configured Astra/ultra is
recorded; actual backend remains UNVERIFIED. No B task, environment, reset
card, extra paid API, merge or original Goal status was changed.
