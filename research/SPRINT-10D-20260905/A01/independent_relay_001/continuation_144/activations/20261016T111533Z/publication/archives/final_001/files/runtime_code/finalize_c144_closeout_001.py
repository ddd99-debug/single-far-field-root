from pathlib import Path
from datetime import datetime, timezone
import ctypes
from ctypes import wintypes
import hashlib
import json
from hard_stop_watchdog import process_time

A = Path(__file__).resolve().parents[1]
M = A / 'native/generation/results/c144'
now = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def save(name, value):
    p = M / name
    assert not p.exists(), 'Preserve existing final bytes: ' + name
    raw = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    p.write_text(raw, encoding='utf8')

reg = json.loads((A / 'runtime/ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight'] == 0
assert all(r['state'] in ('stopped', 'completed') for r in reg['roles'])
k = ctypes.WinDLL('kernel32', use_last_error=True)
k.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
k.OpenProcess.restype = wintypes.HANDLE
k.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
k.CloseHandle.argtypes = [wintypes.HANDLE]
rows = []
for role in reg['roles']:
    for p in role['owned_processes']:
        actual = process_time(p['pid'])
        ctypes.set_last_error(0)
        h = k.OpenProcess(0x1000, False, p['pid'])
        err = ctypes.get_last_error() if not h else None
        exit_code = None
        if h:
            value = wintypes.DWORD()
            assert k.GetExitCodeProcess(h, ctypes.byref(value)), 'Exit state UNKNOWN'
            exit_code = value.value
            k.CloseHandle(h)
        if actual is not None and actual != p['creation_time_100ns']:
            state = 'ORIGINAL_PROCESS_GONE_PID_REUSED'
        elif h and exit_code != 259:
            state = 'EXITED'
        elif not h and err == 87:
            state = 'NO_SUCH_PROCESS'
        else:
            raise RuntimeError('Owned process not proven terminal: ' + str(p['pid']))
        rows.append({'role': role['role'], **p, 'current_creation_time_100ns': actual,
                     'exit_code': exit_code, 'open_error': err, 'observed_state': state})
save('FINAL_PROCESS_STATE.json', {
    'observed_at': now(), 'activation': reg['activation_id'],
    'registered_roles_terminal': True, 'native_verifications_inflight': 0,
    'owned_model_processes': rows, 'provider_internal_cancellation': 'UNKNOWN',
    'nonmodel_safety_processes': 'Still active until final archive/readback acknowledgement',
    'other_projects_touched': False, 'new_model_calls': 0})
save('FINAL_PROCESS_CHECK_REPAIR.md', '''# Exit-state check correction

The first coordinator check incorrectly required a terminated Windows process creation-time lookup to disappear. It failed before writing a terminal-state record. Windows can retain an exited process object while another handle exists. The repaired read-only check binds PID plus creation time and queries GetExitCodeProcess; retained author/controller objects returned exit code 0. Missing verifier wrappers are recorded only when OpenProcess returns ERROR_INVALID_PARAMETER (87). No process was killed or misreported alive/closed on the failed check. This is operational evidence, not mathematics.
''')

state = json.loads((M / 'COORDINATOR_FINAL_STATE.json').read_bytes())
assert state['T_QN'] == 'UNRESOLVED'
last = json.loads((A / 'publication/LAST_PUBLICATION.json').read_bytes())
assert last['head'] == 'faaf75beb94e23ae939c8e59d1713911ed42bf48'
readback = json.loads(Path(last['readback_file']).read_bytes())
assert readback['remote_all_bytes_equal'] is True
def link(logical):
    row = last['files'].get(logical)
    if row:
        return 'https://github.com/ddd99-debug/single-far-field-root/blob/' + row['remote_commit'] + '/' + row['remote_path']
    assert logical.startswith('math/')
    return logical[len('math/'):]

accepted = []
for n in ('001', '002', '003'):
    x = json.loads((M / ('ACCEPTANCE_PACKET_' + n + '.json')).read_bytes())
    p = M / ('review_' + n)
    assert x['actual_verdict'] == 'correct'
    for kind in ('STATEMENT', 'PROOF', 'DEPENDENCIES'):
        key = {'STATEMENT': 'statement', 'PROOF': 'proof', 'DEPENDENCIES': 'dependencies'}[kind]
        assert sha(p / (kind + '_PACKET_' + n + '.md')) == x[key + '_sha256']
    assert sha(p / 'NATIVE_VERIFICATION.json') == x['native_response_sha256']
    accepted.append(x)

save('DECISION.json', {
    'at': now(), 'activation': state['activation'], 'status': 'MODEL_ACTIVITY_STOPPED',
    'mathematical_status': 'T_QN_UNRESOLVED', 'N_status': 'GENERAL_N_UNRESOLVED',
    'CB_status': 'GENERAL_CB_UNRESOLVED', 'result_level': 'SCOPED_ANALYTIC_LEMMAS_NATIVE_INDEPENDENTLY_VERIFIED',
    'terminal_target_achieved': False, 'new_competitor_class_excluded': False,
    'accepted_frozen_packets': ['001', '002', '003'], 'Lean_formalization': False,
    'first_unproved_arrow': state['first_unproved_arrow'],
    'one_recommended_decision': 'Do not extend local cone/norm lemmas by themselves. A future authorized stage should test a new constraint from the correlated actual two-wall data on the retained relative period; no such future stage is started.',
    'old_topology_goal_status': 'paused', 'no_next_activation': True,
    'publication_is_not_mathematical_acceptance': True})

text = '''# C144 final result and exact acceptance boundary

**T_QN remains UNRESOLVED.** The quartic reference K has not been proved distinguishable from every strictly nested smooth CB competitor. No new competitor class was excluded. The broader T_Q1, general nested N and general CB problems are not upgraded.

This is the coordinator's additive final acceptance report. Author RESULT/RESUME and earlier snapshots retain their submission-time or closeout-time status, including the then-pending third review. Frozen statements and proofs have not been rewritten after review.

## Actual new mathematical content

1. **T_RN_transverse (packet001):** for a selected transverse material contact, the same full two-phase field germs extend along compact positive reverse-null intervals with explicit source-chart/norm control and matching to the actual first-exit germ. The endpoint height zero is excluded.
2. **T_Q_closed_cone (packet002):** within the same quartic zero-wall germ, a perturbed apex admits a complete empty real disk with every material contact transverse. A swept-solid argument handles all simultaneous contacts without a genericity assumption. The original roots and both full fields then extend as one matched holomorphic neighborhood of each fixed positive-height closed truncated cone. This removes the extra selected-contact restriction for the chosen apex, not every endpoint limitation.
3. **T_actual_cycle_bound (packet003):** the actual real-Wick Cauchy data give value/gradient bounds A0,A1. Adaptively thin, complete two-disk/rim cycles have uniformly bounded support and full TASK source cost

   N_kappa(V_t;f) <= 2*pi^2*B^2*((1+kappa)*(A0+1)+A1+1).

   The annulus has exact Hermitian area 2*pi^2*epsilon_t^2. Both Green layers, the same source-field germ, both kernel-root labels and the fixed physical outer-sphere plane compensation are retained. The source collar and target-germ radius may shrink. This pays actual source cost; it does not pay forward target arrival.

The novelty claim is confined to the documented project increments and exact differences from C143; no world-first claim is made. The Cauchy formula, Stokes and projection algebra are tools, not standalone claimed breakthroughs.

## Frozen proofs, complete dependencies and actual native reviews

'''
for n, x in zip(('001', '002', '003'), accepted):
    p = 'math/review_' + n + '/'
    text += '- **' + x['theorem'] + '**: [statement](' + link(p + 'STATEMENT_PACKET_' + n + '.md') + '), [complete proof](' + link(p + 'PROOF_PACKET_' + n + '.md') + '), [dependencies](' + link(p + 'DEPENDENCIES_PACKET_' + n + '.md') + '), [actual response](' + link(p + 'NATIVE_VERIFICATION.json') + '), [exact acceptance binding](' + link('math/ACCEPTANCE_PACKET_' + n + '.json') + '). Native run `' + x['native_run_id'] + '` returned `correct` at `' + x['actual_return_at'] + '`. Proof SHA-256 `' + x['proof_sha256'] + '`; response SHA-256 `' + x['native_response_sha256'] + '`.\n\n'
text += '''These are independent native natural-language checks of the supplied complete packets and their carrying originals. They are not Lean proofs, terminal proofs or peer-review/publication claims. Horizon was not used. Request model/effort were Astra/ultra; backend attestation remains UNKNOWN. Exact request/response/hash bindings are preserved. Tool refusals, packaging repair and transport errors remain distinct from mathematical verdicts.

## Terminal effect and the first unpaid arrow

The work enlarges the paid source-germ domain and supplies an actual uniform source-cost estimate for complete local cycles. It does **not** yet create a new far-core representation, a new forward endpoint, a strict two-phase endpoint product bound, or an incompatibility of the hypothesized obstacle pair.

The first unpaid arrow is:

> From the same-Q positive-height source cone and these complete bounded local cycles, construct a complete SAME-FIELD relative Green transfer reaching a genuinely new forward target, with the original plane charge and every new face, derivative layer, root cut and period paid.

The proposed base/null-curtain reset retains a specific period with scattered value -p on Q, hence two-phase absolute product 1. The proposed complex curtain meets actual original-wall sources. A common-root weak limit of the bounded cycles discards their lifted connection; restoring it retains the period. These are AUTHOR_RESEARCH diagnostics, not accepted universal obstructions, and they do not establish that all possible transfers fail. Closing a new face on Q still requires the unprovided actual normal germ; the quotient equation is not tangentially closed.

After these concrete attempts, no new executable two-wall input was identified in this activation. The task is therefore safely consolidated early, not stopped merely because a lemma returned correct. Unknown is not a counterexample or impossibility theorem.

**One recommended decision:** do not further extend the local cone/source-norm estimates in isolation. In a separately authorized stage, test a genuinely new constraint from the correlated actual two-wall data on the retained relative period. No such new stage is started here.

## Operational and archival boundary

Activation C144_20261016T111533Z used the original T0=2026-10-16T11:15:33Z and unchanged hard end=21:15:33Z (Beijing19:15:33Oct16 to05:15:33Oct17). The author completed at16:16:15.778046Z; its controller/app-server closed at16:17:26Z; the final native check returned at16:17:41.081658Z. No further model research or review is scheduled. Actual owned-process exit evidence is in FINAL_PROCESS_STATE.json. Provider-internal cancellation is not observable and is not fabricated.

The old topology Goal01a0fb2c-a632-7ac3-bb69-45d6ec7d9611 was read through the supported interface and remained paused. No old Goal, C143, Pharos, timer or C145 was resumed. Existing main, C064, original local branch/index, canonical/control and PR91 are guarded during each publication. This final archive does not merge PR91 or publish the private repository.

The immutable archive MANIFEST.json and delivery/OBJECT_INDEX.md provide the complete logical-to-fixed-commit/path/byte/hash map, including reused unchanged long proofs. The exact readback receipt for a commit is added only in a successor receipt commit; it cannot include its own final commit hash. Acceptance is determined by the bound actual review, not upload/CI success. No unchanged frozen package is overwritten.
'''
save('FINAL_RESULT.md', text)
print(json.dumps({'at': now(), 'status': 'FINAL_MATH_AND_ACCEPTANCE_SAVED', 'T_QN': 'UNRESOLVED',
                  'accepted_packets': 3, 'owned_model_processes_terminal': True, 'publication_pending': True}))
