from pathlib import Path
import shutil,json,hashlib
A=Path(__file__).resolve().parents[1]
OLD=A.parents[2]/'RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026/activations/20261026T054855Z'
rows=json.loads((A/'sources/BOUND_SOURCE_INDEX.json').read_bytes())
oldrows=json.loads((OLD/'sources/BOUND_SOURCE_INDEX.json').read_bytes())
for alias in ['AC6.md','AFFC.md']:
 p=OLD/'sources'/alias;b=p.read_bytes();h=hashlib.sha256(b).hexdigest()
 r=next(r for r in oldrows if r['sha256']==h)
 (A/'sources'/alias).write_bytes(b)
 rows.append({'ref':r['ref'],'path':r['path'],'local_alias':alias,'bytes':len(b),'sha256':h,'remote_raw_read':'inherited exact hash-verified copy','read_status':'NOT_YET_READ_THIS_ROUND'})
for n in ['PROOF.md','MATHEMATICAL_STATEMENT.md','DEPENDENCIES.md','SOURCE_BINDINGS.json']:
 p=OLD/'math/frozen/packet001'/n;b=p.read_bytes();alias='W6_'+n
 (A/'sources'/alias).write_bytes(b)
 rows.append({'ref':'81d3c9c36de74393433f7a38a6e82b904b886ffa','path':OLD.relative_to(Path('G:/RH_A01_20260908_001/publication')).as_posix()+'/publication/archives/mathematics_001/files/math/frozen/packet001/'+n,'local_alias':alias,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'read_status':'NOT_YET_READ_THIS_ROUND'})
for n in ['SUBMITTED_STATEMENT.md','SUBMITTED_PROOF.md']:
 p=OLD/'sources/W4/submission'/n;b=p.read_bytes();alias='W4_'+n
 (A/'sources'/alias).write_bytes(b)
 r=next(r for r in oldrows if r['sha256']==hashlib.sha256(b).hexdigest())
 rows.append({'ref':r['ref'],'path':r['path'],'local_alias':alias,'bytes':len(b),'sha256':r['sha256'],'read_status':'NOT_YET_READ_THIS_ROUND'})
(A/'sources/BOUND_SOURCE_INDEX.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
base='''Execute the finite authorized W8 task. problem_id=W8, problem_file=data/W8.md, reference_dir=input/sources. Read the exact entire W8 task before reasoning; initialize native Rethlas memory in this own workspace, preserve denials without bypass/retry. The explicit finite user contract overrides generic indefinite/review-until-correct stopping. One author job only: do not spawn any model, call verification or model-backed search, start Pharos, change Goals/config/permissions, publish, or continue into W9. Root coordinates the sole full nonauthor review after freeze. Use only this workspace. Actual model request Astra/ultra is fixed. Store all mathematical work and reading ledger, including failures. Source hashes alone do not count as reading.

The exact immutable W7 submitted proof, statement, actual wrong return and full accompanying reports are in input/sources/W7_*. Read W7 new Parts G/M/R/A/H/E completely (lines 1-1543 of W7_PROOF.md), its statement, full actual review, dependencies, RESULT/ROUTES and the three audit reports. W7 has actual wrong/accepted=false, not infrastructure BLOCKED. Its statement omitted m_j; repair that definition in any new complete statement, but do NOT count it as new carrying estimate. Full BE009, AC6, AFFC and W4/W6 source proofs are bound in BOUND_SOURCE_INDEX.json; actually read the entire used predecessor argument, not labels. W6 is public correct only R1-R4, native BLOCKED; W4 historical scope remains limited. W5 wrong. W7 advice is unaccepted.

Fixed SAME original n,h,delta,a,f,root/source endpoint, unit p and complete fluid. NO parameter reselection/shrinking, arbitrary new density or dropping channels/cut sources. Preserve raw bilinear weak forms versus conjugate-first Hilbert products. The TASK explicitly fixes physical cavity moments sigma_j and m_j; prove correct right inverse and support separation if used. No global complement invertibility may be inferred from full exterior invertibility.

The actual target is useful finite-amplitude paired response on the complete uncompensated +Q collar, not an isolated formula. hcal_lambda=dot rcal_lambda-Bcal'_lambda s_lambda, with moving housing, aperture conormal material derivative, area, entire resonant field, virtual cap jump, full two-sided cut data and exterior receiver. The goal sufficient budget is ||F_a-F_0||_Y<=S/48 for the frozen a, or an actually certified earlier half of F_lambda-Q_tail(lambda). Mere finite derivative constants/small lambda chosen anew do not pay it. Source, channel and exterior cancellation must be correlated at the SAME actual field. Do not infer no-go from a large majorant or abstract resonant matrix.

Produce complete author files in results/W8/: MATHEMATICAL_STATEMENT.md, PROOF.md, ACTUAL_FORCING_AND_MATCHING.md, RANGE_AND_BUDGET.md, FIRST_UNPROVED_ARROW.md, DEPENDENCIES.md, SOURCE_READ_LEDGER.json and RESULT.md. Author-only not accepted. Classify A RESPONSE_PAID, B NEW_QUANTITATIVE_TRANSFER, C SCOPED_OBSTRUCTION, or D NO_NEW_CARRYING_ESTIMATE exactly per task. If D, document actual substantive forcing/cell/cut calculations and the unique missing estimate, not another H15 renaming. At least one serious different matching/comparison-field attempt after a first norm failure; no symbolic review of missing data as a replacement for research. End this finite author job after a coherent full package; root will perform one review and close, no automatic repairs after that review.
'''
extra={
'author_001':'''MAIN AUTHOR: prioritize the genuine comparison-field approach in TASK section 4. Build a complete admissible s_tilde from the fixed actual endpoint response plus moving housing and complete cell/channel solutions, with H1 trace matching on all cuts and zero material traces; calculate ALL weak residuals, commutators and normal jumps. Exploit the source-specific cancellation in G change minus O s_tilde change and propagate its residual through the actual full receiver. Determine whether an estimate beyond W7 is genuinely calibrated to frozen a, including Ap*rho input scaling and complete modal energy. Also try direct full transpose pairing if comparison fails, retaining sup outside integral. Do not stop at repairing moment definitions or deriving a general identity. You own integration and the strongest honest finite statement. A helper independently studies actual induced cell dual norms and scaled jumps; root will forward useful results, but do not wait for them or assume their conclusions.''',
'author_002':'''TARGETED SOURCE/NORM AUTHOR (not an independent reviewer): specialize to actual induced E' forcing and complete cut matching from BE009 sections 4-7, W7 H2-H6, and the full actual transported collar. Reconstruct the complete disk/tube plus half-space energy and physical rescaling Ap*rho; then apply it to r'-B's, NOT arbitrary input or homogeneous theorem. Seek a source-specific cancellation or bound that controls complete entrance/exit/conormal/localization pieces and the common exterior receiver at the fixed parameters. Examine an explicit comparison using the old exact field plus moving housing, retaining interface defects and all modes. If an estimate requires an unproved actual norm, identify its exact source and why the original selector does/doesn't bound it; do not claim actual failure. Produce the same files with tightly scoped component conclusions; root/main author will integrate. No review calls and no new geometry/control or model delegation.'''}
S=Path('C:/Users/dell/src/Rethlas/agents/generation')
for role in ['author_001','author_002']:
 W=A/'native'/role;W.mkdir(exist_ok=False)
 for n in ['mcp','.agents']:shutil.copytree(S/n,W/n,ignore=shutil.ignore_patterns('__pycache__'))
 shutil.copyfile(S/'AGENTS.md',W/'AGENTS.md')
 for n in ['.codex','input','data','results']:(W/n).mkdir()
 cfg=(OLD/'native/author_001/.codex/config.toml').read_text(encoding='utf8').replace(str(OLD/'native/author_001').replace('\\','/'),str(W).replace('\\','/'))
 (W/'.codex/config.toml').write_text(cfg,encoding='utf8')
 shutil.copyfile(A/'input/TASK.txt',W/'data/W8.md');shutil.copytree(A/'sources',W/'input/sources')
 (W/'input/ACTUAL_DISPATCH_STAGED_002.md').write_text(base+'\n'+extra[role]+'\n',encoding='utf8')
adapter=(OLD/'runtime/native_role_001.py').read_text(encoding='utf8').replace('rh_w6_finite_role','rh_w8_finite_role')
(A/'runtime/native_role_001.py').write_text(adapter,encoding='utf8')
print(json.dumps({'roles_staged':list(extra),'inputs':len(rows),'no_models_started_by_this_preparation':True}))
