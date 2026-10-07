from pathlib import Path
import datetime, json

P = Path(__file__).resolve().parent
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
marker = P / 'FINAL_CLOSEOUT_PREPARED.json'
if marker.exists():
    raise RuntimeError('Closeout already prepared; inspect rather than repeat appends')

state = {
    'phase': '063', 'stage': 'terminal_stage_20260921',
    'problem_id': 'c018_original/C018_NATIVE_LEAD_001',
    'native_uuid': '01a09429-b8f7-78d0-977a-047ebcf47f70',
    'utc': now, 'terminal_verdict': 'CHECKPOINT',
    'original_status': 'UNRESOLVED', 'original_solved': False,
    'stage_start_utc': '2026-09-20T17:12:01Z',
    'no_new_model_calls_after': '2026-09-21T00:12:01Z',
    'hard_deadline': '2026-09-21T01:12:01Z',
    'status': 'researched_mechanism_boundary_safe_checkpoint',
    'in_flight_verifications': [], 'pending_requests': 0,
    'fresh_dispatched_this_stage': 2, 'fresh_completed_this_stage': 2,
    'fresh_correct_this_stage': 2, 'fresh_wrong_this_stage': 0,
    'fresh_tool_errors_this_stage': 0, 'resubmissions_this_stage': 0,
    'helpers_this_stage': 0, 'mathematical_numerical_runs': 0,
    'accepted_scopes': ['req1 S(A-D)', 'req2 S2(A-C)'],
    'author_only_followthrough': 'DATA_SPECIFIC_FOLLOWTHROUGH.md',
    'new_physical_control': 'Finite actual complete value-trace F decrease with EXACT positive shell mass; complete second-response exceptional repair; full compatible nonlinear inverse-cost obstruction.',
    'J_control': 'No simultaneous J decrease or uniform changing-background T versus J estimate asserted.',
    'terminal_reachability_change': 'Local correction now controls COMPLETE T at exact M; cumulative legal endpoint remains unproved.',
    'first_open_arrow': 'Accumulate enough data-specific complete-wall correction with controlled actual response to a finite smooth admissible distinct endpoint.',
    'one_next_decision': 'Test an integrated continuation bound for the actual scaled finite-component feedback through its first possible response-rank or geometry exit.',
    'stop_reason': 'Researched boundary after actual full-trace correction, compatible full nonlinear inverse-cost test and data-specific local feedback repair; no global accumulated-cost/admissible-endpoint bound.',
    'outer_goal': 'paused according to authoritative user/root record; untouched by lead',
    'model_configuration': 'gpt-6-astra', 'reasoning_effort': 'ultra',
    'effective_backend_identity': 'UNVERIFIED',
    'formalization': 'NOT_RUN', 'original_formalization': 'NOT_COVERED',
    'original_scope_audit': 'NOT_RUN: no terminal candidate',
    'automatic_redispatch': False,
    'historical_counts_and_rejections': 'unchanged; no global total inferred'
}

old_progress = (P / 'PROGRESS.json').read_bytes()
(P / 'PROGRESS_PRE_FINAL.json').write_bytes(old_progress)
(P / 'PROGRESS.json').write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding='utf8')
(P / 'STATE_DELTA.json').write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding='utf8')

post = f'''# Post-local-result decision, {now}

Terminal verdict: CHECKPOINT. Original UNRESOLVED.

Actual req1 and req2 have both returned correct with zero critical errors and gaps. Complete exposed reports and exact request/return bindings were read. Author acceptance is only S(A-D) and S2(A-C). Pending requests: ZERO. Earlier pending wording remains historical and is superseded by this dated record, never silently rewritten as contemporaneous completion.

After req1, the stage actually developed and independently checked the compatible full real-wall nonlinear inverse-cost obstruction. After that obstruction, DATA_SPECIFIC_FOLLOWTHROUGH repaired its overbroad potential use: the actual -T need not be one of the hostile residuals. The genuine finite-radius physical feedback locally tracks F(s)=F0 exp(-2s), M constant, using the correctly scaled response matrix. The exceptional local gain and response-rank cost were calculated. This later note is AUTHOR_RESEARCH, not inherited fresh acceptance.

The broad finite-Sobolev-loss uniformly Lipschitz inverse is excluded in its precise stated scope. Arbitrarily remote positive-cone approximation and finite local-field length do not supply bounded physical implementation cost. A specific full physical trajectory is not thereby excluded. All components, interactions, complex traces, unit incoming coefficient and signed layers remain.

The researched stopping reason is lack of an accumulated data-specific control bound in a finite legal response/geometry chart after these substantive tested repairs. There is no claimed resource/service/deadline failure, no first-PASS stopping rule, no inference that all approaches are exhausted, and no currently justified iteration to an endpoint. We do not launch another round merely to restate that bound.

First open arrow: {state['first_open_arrow']}

ONE next decision: {state['one_next_decision']}

Outer Goal remains paused by the authoritative root/user record; no Goal or publication action occurred. No new stage is dispatched.
'''
(P / 'POST_LOCAL_DECISION.md').write_text(post, encoding='utf8')

graph = '''flowchart TD
  ORIGINAL["Original fixed k,d unit-plane full class: UNRESOLVED"]
  OLD["Exact supplied old full Green / multi-ball / outgoing / IFT proofs"]
  TRACE["Full signed TRACE_BRIDGE cancellation explicitly supplied in new P"]
  CONE["New real positive remote cone in volume plus whole-trace solution space"]
  MASS["New exact-M physical complete-T decrease, including full second-response repair"]
  MODES["Actual E-component seeding and finite E-fraction progress"]
  COST["Actual complete-response weighted radius cost; field length is auxiliary"]
  R1["Fresh req1 correct0/0; accepted ONLY S(A-D)"]
  SHAPE["Actual C2 full real old-plus-target trace map"]
  COMPAT["Full N(E)-compatible hostile traces and retained quadratic remainder"]
  OBSTRUCT["No uniform finite-Sobolev-loss Lipschitz correction of every residual"]
  R2["Fresh req2 correct0/0; accepted ONLY S2(A-C)"]
  FEEDBACK["AUTHOR_RESEARCH: data-specific positive-radius local scaled feedback"]
  OPEN["OPEN: integrated physical control cost and finite admissible endpoint"]
  OLD --> CONE
  TRACE --> MASS
  CONE --> MASS
  MASS --> MODES
  OLD --> COST
  MASS --> R1
  MODES --> R1
  COST --> R1
  OLD --> SHAPE
  SHAPE --> COMPAT
  COMPAT --> OBSTRUCT
  OBSTRUCT --> R2
  MASS --> FEEDBACK
  R2 --> FEEDBACK
  FEEDBACK --> OPEN
  COST --> OPEN
  OPEN -. "not established; construction subclass only" .-> ORIGINAL
'''
(P / 'DEPENDENCY_GRAPH.mmd').write_text(graph, encoding='utf8')

final_note = f'''\n\n## Final actual closeout {now}

Both actual fresh requests completed: req1 at17:50:21Z and req2 at18:03:32Z on2026-09-20. Each returned correct0critical0gaps. Complete exposed reports were read, and author accepts only req1 S(A-D) and req2 S2(A-C). Current-stage dispatched2/completed2/pending0; no resubmission or mathematical rejection. Historical pending statements above are retained as historical records. See ACCEPT.md, RESPONSE_BINDING_REQ1/REQ2.json and FINAL_CHECK.json for actual bindings.

DATA_SPECIFIC_FOLLOWTHROUGH.md remains AUTHOR_RESEARCH outside both submitted scopes. It establishes a local feedback calculation, not an accumulated endpoint. Final result is CHECKPOINT, original UNRESOLVED. First open arrow and ONE next decision are in RESULT.md and POST_LOCAL_DECISION.md. No automatic next stage, no Goal/Git/publication operation. Hidden backend UNVERIFIED.
'''
for name in ['RESUME.md', 'REJECTION.md', 'ROUTE_COMPARISON.md', 'CONTRIBUTION_MAP.md', 'AUTHOR_SCOPE_AUDIT.md']:
    with (P / name).open('a', encoding='utf8', newline='') as f:
        f.write(final_note)

with (P / 'ERRATA.md').open('a', encoding='utf8', newline='') as f:
    f.write(f'''\n\n## Final readback {now}\n\nThe combined req2 return-binding/final-report save/memory call completed, but its displayed output exceeded the available model context. A small subsequent readback confirmed the actual req2 binding, RESULT and accept files. This display truncation was not a mathematical rejection, transport failure or missing verifier return. PROGRESS_PRE_FINAL.json preserves the previous pending snapshot; final PROGRESS records actual2/2 with pending0.\n''')
with (P / 'REPRO.md').open('a', encoding='utf8', newline='') as f:
    f.write('''\n\n## Final integrity reproduction\n\n`final_integrity.py` checks immutable request hashes, exact request strings and returned statement, wrapper/text/structured equality, exact exposed UTF8 and the preserved extra-LF rendition, complete dependency source hashes and contiguous excerpt bytes, and no-pending state. It saves FINAL_CHECK.json then CHECKSUMS.sha256. No mathematical computation or external service is invoked. `--check` performs read-only manifest and evidence verification; no frozen proof or response is rewritten. Do not rerun assemble/finalize_prepare as an overwrite.\n''')
marker.write_text(json.dumps({'utc': now, 'scope': 'final status and append-only recovery notes', 'no_pending_requests': True}, indent=2), encoding='utf8')
print(json.dumps({'utc': now, 'status': 'prepared', 'requests_completed': 2, 'pending': 0}))
