from pathlib import Path
import hashlib,json,datetime,shutil
root=Path.cwd().resolve()
out=root/'results/c018_topology/T038'
packet=out/'review_packet001'
assert not packet.exists(), 'immutable packet already exists'
family=out/'FAMILY_FREEZE.json'
assert hashlib.sha256(family.read_bytes()).hexdigest()=='500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'
sources=[]
def cp(src,dst):
    src=root/src if not src.is_absolute() else src
    dest=packet/dst
    dest.parent.mkdir(parents=True,exist_ok=True)
    data=src.read_bytes();dest.write_bytes(data)
    sources.append({'original':src.relative_to(root).as_posix(),'packet':dst,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
cp(out/'STATEMENT_DRAFT001.md','STATEMENT.md')
cp(out/'PROOF_DRAFT001.md','PROOF.md')
for f in ['FAMILY_FREEZE.json','OLD_THRESHOLD_BINDING_PROOF.md','MODULE_DICTIONARY_001.md']:
    cp(out/f,f)
old=root/'data/c018_topology/T038.refs/baseline'
for f in ['STATEMENT.md','PROOF.md','P2_COMPLETE_WALL.md','P3_UNIFORM_ASYMPTOTIC.md','P4_HANKEL_AND_OUTGOING.md','DEPENDENCIES.md','SOURCE_BINDING.json']:
    cp(old/'review_packet001'/f,'old/'+f)
cp(old/'author_clarifications/PULLBACK_MASS_001.md','old/PULLBACK_MASS_001.md')
cp(old/'authors/A/A008_NEXT_OUTPUT_TEST_AND_CORRECTIONS.md','priors/A008_NEXT_OUTPUT_TEST_AND_CORRECTIONS.md')
for role,files in {'A':['A003_RIGOROUS_LINEAR_ALL_ROOT.md'],'B':['B002_COMPLETE_QUADRATIC_K.md'],'C':['C001_FIXED_OUTPUT_GREEN_GAIN.md','C002_COMPLETE_CUBIC_QUARTIC_GAIN.md']}.items():
    for f in files:cp(out/'authors'/role/f,'modules/'+f)
for role,files in {'A':['hankel_recurrence_exact.js','hankel_recurrence_exact.log','gaunt_moments_exact.js','gaunt_moments_exact.log','threshold_checks.json'],'B':['exact_quadratic_algebra.js','EXACT_QUADRATIC_ALGEBRA_RETURN.json','final_exact_checks.js','B004_FINAL_EXACT_RETURN.json'],'C':['check_cubic_identity.js','CUBIC_IDENTITY_ACTUAL_RETURN.json']}.items():
    for f in files:cp(out/'authors'/role/f,'exact_checks/'+role+'/'+f)
dep='''# Complete dependency boundary

Read STATEMENT.md and PROOF.md in full, then ALL four modules in modules/, OLD_THRESHOLD_BINDING_PROOF.md, FAMILY_FREEZE.json and MODULE_DICTIONARY_001.md. The four complete old mathematical modules old/PROOF.md, P2, P3, P4 and old/STATEMENT.md are carrying at the precise scopes used. Apply old/PULLBACK_MASS_001.md to the known mass-coefficient wording. Old author labels are provenance, not premises. No earlier review, ROOT opinion, service acceptance or current author conclusion is included as a premise.

The old continuity step uses the complete exterior Helmholtz Dirichlet problem, all-mode outgoing spherical DtN, its standard Green uniqueness/Fredholm argument, and real compact-parameter continuity. The quantitative matching and every new bound use the actual printed finite formulas, source sums, recursions and constants. The finite fixed-point theorem used for old Z1 existence is ordinary Brouwer on a real l1 ball; no global physical reduction follows.

Full physical source and collar obligations are in old/P2 sections5–6 and old/P4; all tails and actual boundary normals/area are retained. Exact Gaunt positivity/detailed balance is given in old/PROOF section7. New low-output paths and outgoing remainder gains are reconstructed in the four modules.

priors/A008 is a targeted prior comparison: it proves only an upper bound and proposes the correlated row; it does not prove its separating coefficient. Read it for exact increment, not as an independent verdict. No complete-world/corpus-firstness claim is made.

exact_checks retains narrowly scoped rational/integer scripts and actual original returns. These support algebra, not a numerical PDE certificate. A003's threshold_checks is a return record; its comparisons are fully stated in the proof and can be independently reconstructed without running anything. No code outside this packet is necessary to check the printed mathematics. The raw runtime failures, role ledgers, old reports and ROOT opinions are separate noncarrying evidence and are deliberately outside the reviewers' initial input.

The family and statement are fixed. Review both correctness and any first unsupported arrow independently; changed hypotheses/radius/degrees/source do not constitute repair of this declared object. Native reviews are not a verification-service verdict or Lean proof.
'''
(packet/'DEPENDENCIES.md').write_text(dep,encoding='utf-8')
scope='''# Claimed increment and exclusions

Old: exact Pi1 feasibility in a sufficiently-large then fixed four-mode family; complete whole-wall Taylor construction; the old proposed K row; actual source formulas and geometry.
New candidate: exact finite instantiation from old thresholds, complete signed K separation on ALL Z1 at that same a, through exact neighboring recurrence, nonlinear source-correlated quadratic/cubic estimates and fixed-output projection of the actual-current-wall correction. No uniqueness of a low root is used.
No claimed state addition: Z1 remains old. No Pi2 root, no full farfield equality, no controlled near-root, no general CB/SC uniqueness and no new geometry coverage outside the one family. The strategic direction follows the user's gate separately from theorem truth.
'''
(packet/'CLAIM_DIFFERENCE.md').write_text(scope,encoding='utf-8')
binding={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'problem_id':'c018_topology/T038','family_sha256':hashlib.sha256(family.read_bytes()).hexdigest(),'sources':sources,'reviews_before_freeze':0,'prior_acceptance_is_premise':False,'immutable':True}
(packet/'SOURCE_BINDING.json').write_text(json.dumps(binding,indent=2)+'\n',encoding='utf-8')
rows=[]
for p in sorted(packet.rglob('*')):
    if p.is_file():rows.append(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(packet).as_posix())
(packet/'CHECKSUMS.sha256').write_text('\n'.join(rows)+'\n',encoding='utf-8')
receipt={'packet':packet.relative_to(root).as_posix(),'at':binding['at'],'file_count':len(rows)+1,'manifest_sha256':hashlib.sha256((packet/'CHECKSUMS.sha256').read_bytes()).hexdigest(),'statement_sha256':hashlib.sha256((packet/'STATEMENT.md').read_bytes()).hexdigest(),'proof_sha256':hashlib.sha256((packet/'PROOF.md').read_bytes()).hexdigest(),'family_sha256':binding['family_sha256']}
(out/'PACKET001_FREEZE_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt))
