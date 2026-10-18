from publication import *

# This indexes completed proof objects; it does not infer verdicts from file names.
for stage in ['C_SINGULAR_004','MAIN_004','B_SOURCE_CLASS_003','C_SOURCE_CLASS_005']:
 assert (R/'dispatches'/stage/'COMPLETION.json').is_file(),stage
 assert (ROOT/'results/frozen'/stage/'FROZEN_MANIFEST.json').is_file(),stage
known={}
for n in git('ls-files','--',PREFIX).decode().splitlines():
 p=REPO/n
 if p.is_file():known.setdefault((p.name,hashlib.sha256(p.read_bytes()).hexdigest()),p)
def object_path(stage,name):
 p=ROOT/'results/frozen'/stage/name
 assert p.is_file(),p
 sha=hashlib.sha256(p.read_bytes()).hexdigest()
 c=known.get((name,sha),p)
 return {'path':c.relative_to(ROOT).as_posix(),'snapshot_path':p.relative_to(ROOT).as_posix(),'sha256':sha,'bytes':p.stat().st_size}
objects=[
 ('A001','A_001','A001_FULL_SOURCES_AND_CONTINUATION.md','Actual regular contact equivalence and both-phase physical transport; no mass exclusion','AUDIT_FINDING_ONLY: R1_CONTACT_001, scoped local theorem',('R1_CONTACT_001','FIRST_REPORT.md')),
 ('A002 final','A_002','A002_FULL_SOURCE_REFERENCE_TRANSPORT.md','Complete specified mixed references, coordinate-entire extension, actual two-wall entire transition; quotient and one-sided trace qualifications retained','AUDIT_FINDING_ONLY: C_REFERENCE_003 on exact final version',('C_REFERENCE_003','SOURCE_THEOREM_FIRST_REPORT_003.md')),
 ('A003','A_RESPONSE_003','A003_QUALIFIED_COMPARISON_ADDENDUM.md','Division-free comparison and all zero/rank cases; author response preserves old versions','AUTHOR_RESPONSE; no new whole-branch acceptance',None),
 ('A004','A_DEGENERATE_004','A004_SINGULAR_HISTORY_ATTACK.md','Good-sector quadratic/cubic frozen roots with original-mu coverage; finite local correspondence; full-history invariance; specified open-arc continuation','AUDIT_FINDING_ONLY: C_SINGULAR_004; no measurable-set-to-arc or mass exclusion',('C_SINGULAR_004','FIRST_REPORT_004.md')),
 ('B001','B_001','B001_ACTUAL_MIXED_SYSTEM.md','Full moving-source complex residual and conjugacy rank cases; no positive-set-to-arc inference','AUTHOR_RESEARCH with specified C002 challenge cross-check; no exclusion',None),
 ('B002','B_002','B002_SOURCE_REGULARITY_ATTACK.md','Full-source Delta!=0 local wall/graph/density/phase continuation on actual collars','AUDIT_FINDING_ONLY: R1_B_CONTINUATION_003, also locally reconstructed by C004',('R1_B_CONTINUATION_003','FIRST_REPORT_003.md')),
 ('B003','B_SOURCE_CLASS_003','B003_ACTUAL_SOURCE_CLASS_TEST.md','Actual global source normalization/reflection and one-sided numerator factorization; no holomorphic state lift','AUDIT_FINDING_ONLY: C_SOURCE_CLASS_005 on exact trace statements, domains and cancellations; no mass exclusion',('C_SOURCE_CLASS_005','FIRST_REPORT_005.md')),
 ('C001','C_001','C001_DIRECT_ALTERNATIVE.md','Actual return/range route and explicitly nonphysical smoothing-range countertest; no physical counterexample','AUTHOR_RESEARCH; failed sufficient route, not an exclusion',None),
 ('C002','C_002','C002_ACTUAL_SOURCE_ATTACK.md','Compact actual two-wall source difference, threshold moments and retained off-shell physical field; X2 hidden fluid retained','AUTHOR_RESEARCH; no N2/X2 closure',None),
 ('C anchor','C_REFERENCE_003','SOURCE_ROUTE_ASSESSMENT_003.md','Actual outer-cut Goursat reanchoring; written after C source first report','REVIEWER_AUTHORED work, not accepted by its own report',None),
 ('MAIN001','MAIN_001','PERSONAL_DERIVATION_001.md','Initial actual contact synthesis and explicitly nonphysical geometry diagnostic','AUTHOR_RESEARCH; no fixed-source realization claimed',None),
 ('MAIN002','MAIN_002','PERSONAL_DERIVATION_002.md','Two distinct actual-source tests: off-shell annular quotient and full resonant spectral/trace cross term','AUTHOR_RESEARCH; exact surviving terms, no exclusion',None),
 ('MAIN003','MAIN_003','PERSONAL_DERIVATION_003.md','Actual connector/period/angular transition, unit-plane endpoint and scattered remainder; actual-tangent singular test','AUTHOR_RESEARCH; C004 separate route challenge cross-checks specified formulas',None),
 ('MAIN004','MAIN_004','PERSONAL_DERIVATION_004.md','Complete-source fold/cubic discriminant tangency, regular-lift division debt and elementary local cap diagnostic','AUDIT_FINDING_ONLY: new C_SOURCE_CLASS_005 report on these exact local statements, not a global source estimate',('C_SOURCE_CLASS_005','FIRST_REPORT_005.md')),
]
rows=[]
for label,stage,name,scope,status,review in objects:
 row={'label':label,**object_path(stage,name),'scope':scope,'status':status}
 if review:row['review']=object_path(*review)
 rows.append(row)
for stage in sorted((ROOT/'results/frozen').glob('MAIN_*')):
 if stage.name in {'MAIN_001','MAIN_002','MAIN_003','MAIN_004'}:continue
 for p in sorted(stage.glob('PERSONAL_DERIVATION_*.md')):
  data=object_path(stage.name,p.name)
  if not any(x['sha256']==data['sha256'] for x in rows):rows.append({'label':p.stem,**data,'scope':'Later original-main synthesis: read its exact input/review scope','status':'AUTHOR_RESEARCH, not a fresh independent review'})
reports=[object_path(s,n) for s,n in [('C_001','ERRATUM_FIRST_REPORT.md'),('C_002','CHALLENGE_FIRST_REPORT_002.md'),('MAIN_002','CONFLUENCE_001.md'),('MAIN_003','CONFLUENCE_002.md'),('C_SINGULAR_004','NONLEADING_ROUTE_CHALLENGE_004.md'),('C_SOURCE_CLASS_005','NONLEADING_ROUTE_CHALLENGE_005.md')]]
for st in ['MAIN_004','MAIN_005']:
 base=ROOT/'results/frozen'/st
 if base.is_dir():
  for p in base.glob('CONFLUENCE_*.md'):
   x=object_path(st,p.name)
   if not any(r['sha256']==x['sha256'] for r in reports):reports.append(x)
data={'at_utc':now(),'round':'R007','original_problem':'cb2d/CB2D-R001-20261016','whole_M_N2_reviews':0,'whole_problem_verifier_submissions':0,'old_C_status':'Inherited scoped AUDIT_FINDING_ONLY, same-source/S/original-mu positive mixed mass; not new re-audit or corner nullity','objects':rows,'reports_and_confluences':reports,'archive_rule':'Repeated frozen snapshot entries resolve by filename+SHA256 to canonical objects; each *_OBJECT_INDEX.json and original frozen manifest preserves that mapping. Older versions/reports are not overwritten.'}
put(ROOT/'PROOF_INVENTORY.json',data)
lines=['# R007 proof inventory','', 'This indexes exact completed mathematical objects. A scoped review is not a complete M/N2 or CB2D verification. R005 C retains its old same-source/S/original-mu scope. No whole-branch review or whole-target verification was submitted.','', '| Object | Exact body | Scope / status | Review |','|---|---|---|---|']
for row in rows:
 rev=row.get('review');link='['+Path(rev['path']).name+']('+rev['path']+')' if rev else 'None independently bound for the full new object'
 lines.append('| '+row['label']+' | ['+Path(row['path']).name+']('+row['path']+')<br>'+row['sha256']+' | '+row['scope']+'; '+row['status']+' | '+link+' |')
lines+=['','The exact earlier A002 and its first R1 report remain separately archived; that report does not inherit the final additions. The final C source report and A003 response retain their own scopes. C004 first report was frozen before its route assessment. New proofs in a reviewer-authored note do not self-certify.','','Reports and actual mathematical confluences:','']
for x in reports:lines.append('- ['+Path(x['path']).name+']('+x['path']+'): '+x['sha256'])
lines+=['', 'Full hashes, byte counts and canonical/snapshot paths are in PROOF_INVENTORY.json. Companion read ledgers, state deltas and dependency graphs are retained in each frozen packet, resolving repeated entries through the object indexes.','']
(ROOT/'PROOF_INVENTORY.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'objects':len(rows),'whole_branch_reviews':0,'whole_target_submissions':0}))
