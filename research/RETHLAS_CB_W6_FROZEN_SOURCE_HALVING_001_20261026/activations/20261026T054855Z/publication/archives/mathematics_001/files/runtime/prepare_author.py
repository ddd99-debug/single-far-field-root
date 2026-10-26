from pathlib import Path
import shutil,json,hashlib
from datetime import datetime,timezone
A=Path(__file__).resolve().parents[1]
OLD=Path('G:/RH_A01_20260908_001/publication/research/RETHLAS_CB_W3_ENDPOINT_BLOCKS_20261024/activations/20261024T081422Z')
W=A/'native/author_001'; W.mkdir(parents=True,exist_ok=False)
S=Path('C:/Users/dell/src/Rethlas/agents/generation')
for n in ['mcp','.agents']:shutil.copytree(S/n,W/n,ignore=shutil.ignore_patterns('__pycache__'))
shutil.copyfile(S/'AGENTS.md',W/'AGENTS.md')
for n in ['.codex','input','data','results']:(W/n).mkdir()
cfg=(OLD/'native/author_001/.codex/config.toml').read_text(encoding='utf8').replace(str(OLD/'native/author_001').replace('\\','/'),str(W).replace('\\','/'))
(W/'.codex/config.toml').write_text(cfg,encoding='utf8')
shutil.copyfile(A/'input/TASK.txt',W/'data/W6.md')
shutil.copytree(A/'sources',W/'input/sources')
prompt='''Execute the finite W6 mathematical author assignment. problem_id=W6, problem_file=data/W6.md, reference_dir=input/sources. Read the exact complete task first. This explicit finite user contract supersedes generic indefinite stopping/recursive/delegation instructions. Only this one author is authorized here; do not spawn models, verify, start Pharos, change Goals, publish, or use alternate permissions. Independent review is coordinated once by root after a complete freeze. Keep memory initialization/append in your own workspace through the native tools. If denied, preserve the denial, do not retry by another channel or claim registration. Native registration BLOCKED remains distinct from public mathematical reasoning.

Your substantive assignment: on the SAME frozen W4 witness and remaining original source family t in [3/5,1], actually analyze whether a second finite residual half can be proved, or obtain a new useful actual comparison, without reselecting any parameter, source profile or starting geometry. Do not stop merely at unknown eta: reconstruct the actual AC6 L+, L-, V0 and signed cross term; determine what actual inequalities the original selector provides. Investigate the complete secant/physical loaded response if Gram information is insufficient. No new +Q flow is to be run in W6. No numerical geometry/scattering search.

Inputs are exact immutable raw source copies. input/sources/BOUND_SOURCE_INDEX.json maps paths and hashes. W5/new proof is at input/sources/W5/project/archives/mathematics_001/submission/SUBMITTED_PROOF.md; new argument lines 1-669, then full appended dependencies. Read the entire new argument, W5 statement, raw verification and verdict, RESULT, ROUTES and actual called dependency material. W5 is WRONG due historical W3 section 9 citing a task as proof; no partial acceptance inherited. Repair any logarithm comparison used by a self-contained elementary proof; this repair alone is not a W6 result. W4 accepted first-half proof, statement and exact verification are in input/sources/W4. Full AC6 and AFFC are input/sources/AC6.md and AFFC.md; actually read all used sections including AC6 construction/selector, full passive response and odd/even pairing. No file-name/hash/old verdict substitution for reading. The task's source paths refer to remote immutable original names; use the local bound aliases, not files outside this workspace.

Start with a freeze-witness audit: are B0, delta, theta*, f_N, n,h actual numerical/algebraic values or quantified existential choices? Precisely identify the selector predicates. A merely existential witness need not make analysis impossible, but no stronger estimate may be smuggled in by choosing a better witness now. Distinguish universal consequence of the original selection from a proposed extra selection.

Investigate at least two genuinely different attacks if the first is blocked: (1) actual half-turn Gram/even-part or signed source bounds, (2) complete correlated physical secant/loaded resolvent (all roots, Gram, complement and sources) on the fixed h path. Generic Hilbert examples are only diagnostics, not a physical counterexample. Preserve all complete modes, outgoing/incoming backgrounds, physical surface factors, q zero charts, original unit plane wave, geometry/CB requirements. If half proven, rebuild endpoint identity, full nonlinear field and physical costs and stopping certificate, not just norm geometry. A finite half is not a CB counterexample.

Persist read ledger, exact mathematical derivations, failed arrows, and source-bound proof in results/W6/. Required final artifacts: WITNESS_AUDIT.md; ACTUAL_COMPARISON.md (complete strongest candidate and scope); DEPENDENCIES.md with exact used ranges and assumptions; FAILED_ARROWS.md; RESULT.md and SOURCE_READ_LEDGER.json. If insufficient actual input persists after substantive analysis, return W6_SELECTION_DATA_GAP or W6_NO_NEW_CARRYING_ESTIMATE with exact first missing actual estimate and why known selectors do not supply it, not invented impossibility. If mature proof is obtained, freeze it for root's one independent review; do not self-label accepted. Do not mechanically consume time or extend into W7. End this author job after the finite substantive package. Root will handle review, archive and closeout.
'''
(W/'input/ACTUAL_DISPATCH_STAGED_002.md').write_text(prompt,encoding='utf8')
adapter=(OLD/'runtime/native_role_001.py').read_text(encoding='utf8').replace('6257d9e8f63c0f2b','2993767bd1dfb009').replace('rh_w3_finite_role','rh_w6_finite_role')
(A/'runtime/native_role_001.py').write_text(adapter,encoding='utf8')
r=json.loads((A/'RUN_CONTRACT.json').read_text(encoding='utf-8-sig'));r['status']='AUTHOR_STAGED';(A/'RUN_CONTRACT.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps({'workspace':str(W),'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(),'at':datetime.now(timezone.utc).isoformat()}))
