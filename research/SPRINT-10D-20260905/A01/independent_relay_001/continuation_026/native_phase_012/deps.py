from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
root=p.parents[3]
def info(q):
 b=q.read_bytes();return {'path':str(q.relative_to(root)).replace('\\','/'),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
inp=root/'data'/'c018_original'/'C018_NATIVE_LEAD_001.md'
out={'problem_id':'c018_original/C018_NATIVE_LEAD_001','original_input':info(inp),'reference_directory_exists':(root/'data'/'c018_original'/'C018_NATIVE_LEAD_001.refs').is_dir(),'new_result_directory':str(p.relative_to(root)).replace('\\','/'),'carrying_dependencies':[
 {'source':info(p.parent/'phase_007'/'P.md'),'use':'Only complete affine source/range/core closure preceding Appendix V in req2; deterministic extraction in b2.py. F/core proof and W were read, not inferred from response.'},
 {'source':info(p.parent/'phase_011'/'Z.md'),'use':'Affine actual-source azimuth proof, with unused exponential-gap and characteristic claims omitted in Z2; complete needed argument retained.'},
 {'source':info(p/'core.py'),'use':'Exact directed finite core source; analytic infinite tail is in P2.'}],
 'diagnostic_dependencies':[
 {'source':info(p.parent/'phase_006'/'ATTACK.md'),'use':'Section3 semantic comparison of prior conditional parameter theorem; no old verdict imported.'},
 {'source':info(p.parent/'phase_007'/'P.md'),'use':'Appendix V signed D2 and derivative tail derivation, read for author test.py geometry only; not a req2 numerical premise.'},
 {'source':info(p/'angle.py'),'use':'Fresh unchanged arithmetic replay for author geometric test; stale docstring in this frozen copied version is recorded by resp1 and excluded with all unused Appendix V assertions from req2.'}],
 'external_primary':{'file':info(p/'lit.pdf'),'url':'https://arxiv.org/pdf/1707.04054','read_scope':'Definitions2.1-2.2, Proposition2.3 and complete proof/context. Diagnostic non-use; no external theorem imported.'},
 'verdicts_are_not_proof_dependencies':True,'essential_dependency_missing':False,'original_goal':'UNRESOLVED'}
(p/'DEPS.json').write_bytes(json.dumps(out,indent=2).encode())
print('original input and precise proof/diagnostic dependency bindings saved')
