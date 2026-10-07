from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

relay = Path(__file__).resolve().parent.parent
c = relay/'continuation_016'
g = relay/'.runtime/generation'
pid = 'relay001/continuation_016'
problem = g/'data'/f'{pid}.md'
refs = g/'data'/f'{pid}.refs'
assert not problem.exists() and not refs.exists()
assert (g/'AGENTS.md').read_bytes() == Path('C:/Users/dell/src/Rethlas/agents/generation/AGENTS.md').read_bytes()
original = (c/'inputs/ORIGINAL_PROBLEM.md').read_bytes()
assert hashlib.sha256(original).hexdigest() == 'a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3'
contract = '''

## Current independent continuation 016 execution contract

CONTRACT_REVISION=A_INDEPENDENT_RELAY_V1_20260908; DEVICE=A.
FRESH_CONTEXT_POST_REVEAL_REASSESSMENT, not history-naive blindness.
Every model-backed role is gpt-6-astra / ultra; effective backend UNVERIFIED.
Original Goal is active and UNRESOLVED. Current published A head:
7e57462b3839c4a694bf1be133ab670fdd3dc490. B remains paused and untouched.
The exact mathematical statement above is unchanged. Its historical ban on
all references and fixed mechanism count are superseded by this staged
contract. Current Issue89 and its effective supplements were retrieved; the
contract and other supplements are unchanged. No old route ranking is given.

Before old results or proof narratives, initialize NEW native memory for
relay001/continuation_016 and save your own preliminary judgment with an
actual mathematical reasoning line or executable test. The reference
directory initially contains no old statements or proofs. Do not read the
controller's preliminary note or other tasks' memory/results. Choose a
substantive original-target proof or physical counterpair method yourself.
There is no requirement to validate a new idea before looking for it.

After saving that initial judgment, ask the controller for exact retained
statements/proofs if needed to avoid duplication or support a real dependency.
The controller can stage complete selected files in this refs directory.
Record actual exposure. Prior PASS or a claim that progress is impossible is
never a premise. Do not spend the run reauditing all historical material.

One bounded external A helper will independently test whether the genuine
normal derivative of a physical sound-soft sphere can vanish along a circle
for the same coefficient-one plane wave at fixed k, varying the radius and
polar point. This is an UNPROVED degeneracy test, not a supplied result,
an assumed nondegeneracy theorem, or a same-data obstacle pair. Avoid
duplicating it unless it becomes a concrete dependency. Choose your own
original-target method; the controller has not prescribed an intersection,
spectral, force, continuation, or construction route.

Develop actual equations and a substantial proof or exact construction,
not just a list of methods. Attack each load-bearing implication with an
object satisfying its exact hypotheses. Preserve fixed real k,d and the
coefficient-one incident plane, outgoing scattered field, whole zero
Dirichlet boundary, connected individual exterior and unrestricted smooth
bounded original class. Neither obstacle nor boundary connectedness, size,
convexity, analytic boundary, nesting or spectral simplicity may be inserted.
Equal finite modes, a different illumination or an auxiliary field with the
wrong global PDE domain cannot be a terminal physical counterexample.

Follow native AGENTS.md and its actual skills, append-only MCP memory,
theorem retrieval and public primary-source fallback. For a useful paper,
read definitions, exact statements and applicable proofs, then develop the
mathematics yourself. Nonmatching searches are not no-go theorems. If a
concrete approach fails, record the exact failure and materially change the
method or object; do not loop through identical checks for another PASS.
Use at most one indispensable bounded native helper, same model/effort.
Keep independent complete verification capacity available.

Write new material only in results/relay001/continuation_016,
memory/relay001/continuation_016, logs/relay001/continuation_016 and
data/relay001/continuation_016.refs inside this existing workspace. Do not
overwrite prior task files or shared configuration. Persist actual reasoning,
countertests, public source scope, complete statements and proofs, RESULT,
RESUME and STATE_DELTA with explicit dependencies and unproved arrows.
Keep changing logs/status/final-message files out of stable manifests.

The controller will submit complete new claims and full proofs to the separate
fresh native verifier; do not duplicate these requests. Only a fully proved
and verified ORIGINAL terminal theorem may be blueprint_verified.md for this
task. A local theorem, correct scoped verdict, process exit or publication
does not solve the Goal. Continue substantive executable repairs or new
methods rather than asking the user for an individual lemma prompt. A new
well-documented mathematical impasse after actual attempts can be handed
off honestly; no minimum runtime/tokens or ineffective repetition is required.

The controller checks current runtime/doctor before launching this run. Old
health receipts do not establish a currently live service. Existing installed
services are used; do not install, upgrade, download replacement runtimes,
buy/redeem credits, switch paid APIs or models, alter Git, publish, merge,
operate Goal/B or read outside this workspace. User previously reset manually;
do not assume any exact remaining task budget or redeem another card.
Actual original uniqueness or an exact physical counterpair remains the goal.
'''
refs.mkdir()
raw = original + contract.encode('utf-8')
for target in [problem,c/'inputs/NATIVE_RESEARCH_INPUT.md']:
    with target.open('xb') as f:
        f.write(raw)
launch = (relay/'.runtime/run_native_c015.ps1').read_text(encoding='utf-8')
launch = launch.replace('c015','c016').replace('C015','C016').replace('continuation_015','continuation_016')
launch = launch.replace('the bounded continuous-symmetry recovery investigation assigned outside your session','the bounded physical boundary-normal degeneracy test assigned outside your session')
target = relay/'.runtime/run_native_c016.ps1'
with target.open('x',encoding='utf-8',newline='\n') as f:
    f.write(launch)
record = {'prepared_utc':datetime.now(timezone.utc).isoformat(),'problem_id':pid,
    'original_problem_sha256':hashlib.sha256(original).hexdigest(),
    'problem_sha256':hashlib.sha256(raw).hexdigest(),
    'native_AGENTS_sha256':hashlib.sha256((g/'AGENTS.md').read_bytes()).hexdigest(),
    'native_AGENTS_equal_actual_installed_contract':True,
    'launch_script_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
    'references_initially_empty':True,'new_native_context':True,
    'runtime_health_gate':'Root must confirm actual current successful health/doctor before invoking this launcher',
    'launch_state':'PREPARED_NOT_LAUNCHED','previous_goal_turn':'progress',
    'original_goal':'UNRESOLVED','current_goal_ui_last_observed':'active'}
(c/'runtime').mkdir(exist_ok=True)
with (c/'runtime/NATIVE_RESEARCH_INPUT_BINDING.json').open('x',encoding='utf-8',newline='\n') as f:
    json.dump(record,f,ensure_ascii=False,indent=2)
    f.write('\n')
print(json.dumps(record))
