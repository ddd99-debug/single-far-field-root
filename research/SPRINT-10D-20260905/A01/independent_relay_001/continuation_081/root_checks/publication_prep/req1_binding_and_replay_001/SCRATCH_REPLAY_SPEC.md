# Proposed scratch replay layout — no execution or acceptance

Observed existing inputs are pinned in `SCRATCH_INPUT_MAPPING.json` at **2026-09-26 02:59:40 UTC**. It contains 95 source-to-scratch mappings, all present. No scratch tree was created and no source was copied or executed. Focus files remain live; root must refresh their final pins before use. No later focus result belongs to the frozen req1 A–C scope.

Let `S` be a **new root-owned replay directory**, outside all frozen source/archive directories. Copy exact pinned bytes only. Keep expected original receipts separately from paths where producers write. Do not alter originals, normalize submitted proof bytes, run discovery/optimizer scripts, or regenerate source with `prepare_*` / `finalize_packet.py` merely to replay a certificate.

```text
S/
  expected/req1_A/                 saved A1 wall/norm/physical-bound JSON
  expected/base074/                saved old whole-trace JSON
  req1_exact/
    part_A/
      CURRENT_RESPONSE.json       exact copy of A1/EXACT_FIXTURE.json
      interval_support.py
      norm_support.py
      current_wall_certificate.py
      current_norm_certificate.py
      assemble_bounds.py
    base074/                      optional old-base regeneration
      UPDATED_FINITE_RESPONSE.json  exact copy of A1/BASE_DEPENDENCY_FIXTURE.json
      updated_whole_trace_certificate.py
  native_layout/
    phase_074/                    exact frozen statement/proof/data/helper inputs
    phase_075/tasks/
      A1/                         original full CURRENT_RESPONSE + first wall JSON
        focus_departure/          saved focus fixtures, owned helpers, sources
      A2/PROOF.md                 coefficient-identity input for C2 focus only
      B4/                         proof/foundations + two exact hostile-test scripts
      C2/                         full radial-width rows, producer/replayer/audit
        focus_departure/          width_kernel, saved width rows and exact scripts
```

The underscores in `phase_074` and `phase_075` are intentional. Native scripts use `parents[2]/phase_074`; the proposed archive path `dependencies/c080/phase074` does not itself satisfy that relative lookup. Materialize the exact bytes into the layout above for replay. Each script must run in its **own Python process**, since helper imports carry their own `out = Path(__file__).resolve().parent`. Use an existing interpreter with `-X utf8 -B`; do **not** use `-I`, which would remove the local helper import directory. No installation is needed for the listed standard-library certificates.

## Frozen req1 A–C

**Part A:** run `current_wall_certificate.py`, then `current_norm_certificate.py`, then `assemble_bounds.py` in `req1_exact/part_A`. The whole-wall producer writes four surface records before scalar aggregation; do not aggregate a partial record set. This uses the compact exact fixture explicitly supplied in the submitted proof, not a new finite solve. Optional old-base regeneration runs `updated_whole_trace_certificate.py` in its separate `base074` directory using the explicitly aliased compact base fixture. The original complete SUBMITTED_PROOF includes the additive Hankel/complex-neighborhood foundation repair verbatim; keep that exact frozen proof with the replay evidence.

**Part B:** from the native-layout C2 copy, first independently replay the saved full `radial_width_certificate.json` with `replay_radial_certificate.py`. If regeneration is desired, use another fresh C2 scratch copy for `certify_radial_width.py`, then its replay and `audit_input_strings.py`. The audit reads the exact sibling `phase_074/SUBMITTED_STATEMENT_REQ2.md`. Retain all 2001 rows and exact endpoint signs; the submitted proof includes the complete producer, while the saved Fraction replay is additional checking. The normal-speed bridge is analytical text in the frozen proof, not a further executable certificate.

**Part C:** `rough_cutoff_test.py` and `cusp_geometry_test.py` in the B4 scratch copy reproduce the exact auxiliary geometric tests. The general theorem is the frozen analytical proof/foundations; these tests alone do not certify it.

Record new stdout/outputs and source hashes in scratch. Compare proof-bearing integer/rational fields and required assertions with the pinned expected receipts; runtime/timing/display fields are not proof endpoints. This is a replay specification, not a statement that any rerun has passed.

## Separate focus A1/C2

**A1 focus:** retain the original parent A1 `CURRENT_RESPONSE.json` (full original fixture, not the Part-A compact alias), `CURRENT_WALL_CERTIFICATE.json`, `current_response.py`, STATEMENT/PROOF/CARRYING_FOUNDATIONS, and exact `phase_074/updated_finite_response.py` for the saved sources' declared dependency boundary. In `focus_departure`, retain both `DEPARTURE_RESPONSE.json` and `REPAIR_RESPONSE.json`, owned interval/norm helpers, proof/addendum, and exact producer sources. Proposed certificate order is `geometry_audit.py`, `repair_wall_certificate.py`, `initial_endpoint_certificate.py`, `repair_norm_certificate.py`, `initial_norm_certificate.py`, then `assemble_repair_bounds.py`; the last reads the parent first-round wall certificate's endpoint records. At observation the repair wall JSON had 4/4 records, initial-plus JSON 1/1 and ACTUAL_REPAIR_BOUNDS existed, but focus RESULT was absent. These are presence checks only. New three-quarter files were also present; they are mapped as live observations and are outside this proposed two-departure replay until root selects their final scope. Do not rerun response solvers to replace saved trials.

**C2 focus:** preserve `width_kernel.py`, `A1/STATEMENT.md` and `A2/PROOF.md` at their exact sibling locations. Proposed order: `certify_focus_widths.py` (beta3 and initial escape), `certify_repair_width.py`, `certify_quadrupole_starshape.py`, `certify_quadrupole_width.py`, `replay_focus_endpoints.py`, `audit_focus_inputs.py`. The repair producer reads beta3 JSON; quadrupole width reads starshape JSON; the final replayer consumes all four full width-row files; input/cost audit reads the two sibling author texts. The explicitly named failed/rejected sources and logs are preserved history, not scripts to execute. Parent C2 PROOF supplies the carried ray argument. None of these focus files is silently added to req1.

Final source selection, byte freezing, permissible execution time, outcome interpretation, privacy review and publication remain root-owned.
