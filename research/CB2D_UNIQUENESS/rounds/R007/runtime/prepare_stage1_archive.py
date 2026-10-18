from publication import *
import re
stages=['MAIN_001','A_001','B_001','C_001','R1_CONTACT_001']
files=[]
for base in [ROOT/'results/frozen'/s for s in stages]+[ROOT/'reviews/erratum/C_first',ROOT/'reviews/contact/frozen_v1']:
    files += [p for p in base.rglob('*') if p.is_file()]
for stage in stages:
    out=R/'dispatches'/stage
    assert (out/'COMPLETION.json').is_file()
    files += [out/name for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','COMPLETION.json','FINAL.md','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json','PUBLIC_OBSERVATION.json','PUBLIC_EVENTS.jsonl','PUBLIC_EXPORT_SCOPE.json'] if (out/name).is_file()]
for stage in ['A_002','C_002','MAIN_002']:
    out=R/'dispatches'/stage
    files += [out/name for name in ['PROMPT_MANIFEST.json','DISPATCH.json','PROCESS.json','ACTUAL_VISIBLE_PROMPT.md','VISIBLE_DISPATCH_AUDIT.json'] if (out/name).is_file()]
files += list((ROOT/'input/prompts').glob('*.md'))
files += list(R.glob('*.py'))
files += list((R/'sessions').glob('*.json'))
files += [R/'CONFLUENCE_001_INPUT_BINDING.json']
files += list(D.glob('INITIAL_*'))
files += [D/'COORDINATOR_READ_LEDGER_001.json']
readfiles=[ROOT/'results/frozen'/s/f for s,f in [('MAIN_001','PERSONAL_DERIVATION_001.md'),('A_001','A001_FULL_SOURCES_AND_CONTINUATION.md'),('B_001','B001_ACTUAL_MIXED_SYSTEM.md'),('C_001','C001_DIRECT_ALTERNATIVE.md'),('R1_CONTACT_001','FIRST_REPORT.md')]]
put(D/'COORDINATOR_READ_LEDGER_002.json',{'at_utc':now(),'reader':'outer coordinating agent, distinct from original mathematical main','scope':'Full final frozen mathematical bodies, read in sections where necessary; not an independent audit verdict','files':[{'path':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':len(p.read_bytes())} for p in readfiles]})
put(D/'FIRST_STAGE_SCOPE.json',{'at_utc':now(),'status':'RESEARCH_ACTIVE_SECOND_SUBSTANTIVE_ATTACKS','R005_C':'UNCHANGED scoped AUDIT_FINDING_ONLY, same original source/S/mu; not zero corner mass','erratum':'C first report narrow fixed-cut algebra/domain AUDIT_FINDING_ONLY','local_contact_candidate':'Frozen A001 7f5a70a42934ebe39cff599975e24a024f950e4e1196cf2b807d1f86709736c5 passed fresh nonauthor R1 report 206f53a390c3ab852a5143d8688fdf158a986e71c3a7e8d047663bce9e6de39e within stated regular actual collar hypotheses','local_contact_limit':'does not supply graph extendibility premise or exclude original-mu mixed contacts','B_residual_and_main_geometry_C_range_stress':'author proofs; actual C challenge is running; nonphysical tests not scattering counterexamples','M':'UNPROVED','N2':'UNPROVED','X2':'NOT_COVERED','CB2D':'UNPROVED','actual_live_roles_at_preparation':['original_main_MAIN_002','A_002','C_002'],'main_identity':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','deadline_utc':'2026-10-18T21:21:40.818543Z','whole_verifier':'NOT_SUBMITTED; no full original blueprint','formalization':'NOT_COVERED'})
files += [D/'COORDINATOR_READ_LEDGER_002.json',D/'FIRST_STAGE_SCOPE.json']
files=sorted(set(p for p in files if p.is_file()))
assert all(p.is_relative_to(ROOT) for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
flagged=[str(p.relative_to(ROOT)) for p in files if secret.search(p.read_bytes())]
assert not flagged,('Credential-like literal needs review',flagged)
put(R/'FIRST_MATH_SELECTION.json',{'paths':[p.relative_to(REPO).as_posix() for p in files]})
print(json.dumps({'files':len(files),'selected_bytes':sum(p.stat().st_size for p in files),'credential_literal_flags':len(flagged)}))
