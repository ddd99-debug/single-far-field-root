"""Export exact submitted proof, preserve original statement, audit this packet."""
import hashlib
import json
import sys
from pathlib import Path

root=Path.cwd().resolve()
base=Path(__file__).resolve().parent
assert base.is_relative_to(root)
assert base.as_posix().endswith('/phase_002/research_003')
downloads=root/'downloads/phase_002/resume_003'

if '--checksums' in sys.argv:
    items=[p for folder in (base,downloads) for p in folder.rglob('*')
           if p.is_file() and p.name!='CHECKSUMS.sha256']
    lines=[hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()
           for p in sorted(items)]
    (base/'CHECKSUMS.sha256').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'checksummed_files':len(lines),'path':str(base/'CHECKSUMS.sha256')}))
    raise SystemExit(0)

scoped=base/'scoped_rank_one'
request=json.loads((scoped/'NATIVE_REQUEST_001.json').read_text(encoding='utf-8'))
response=json.loads((scoped/'NATIVE_RESPONSE_001.json').read_text(encoding='utf-8'))
obj=response.get('structuredContent',response)
assert obj['statement']==request['statement']
assert obj['verdict']=='correct'
assert not obj['verification_report']['critical_errors']
assert not obj['verification_report']['gaps']
for key,filename in [('statement','STATEMENT.md'),('proof','blueprint.md')]:
    text=(scoped/filename).read_text(encoding='utf-8')
    assert text==request[key]+'\n', 'Unexpected change beyond recorded trailing blank line'
(scoped/'blueprint_verified.md').write_bytes(request['proof'].encode('utf-8'))

source=root/'data/c017_original/C017_NATIVE_LEAD_001.md'
original=source.read_text(encoding='utf-8')
prefix='''# Working research blueprint — phase_002 / resume_003

Terminal verdict: CHECKPOINT. Original status: UNRESOLVED.

## Definitions, dependencies and completed work

The full two-obstacle Robin compatibility operators, filled mismatch geometry,
resonant eigenspaces, and incoming spherical moments are defined and derived in
GENERAL_PHYSICAL_DERIVATIONS.md. That document retains arbitrary admissible
crossing and disconnected configurations and proves no original injectivity claim.
PRIMARY_EXCEPTION_AUDIT.md distinguishes the actual probed boundary exception
from angular spectral subspaces. EXACT_HOSTILE_TESTS.md preserves exact physical
counterattacks, including nonzero common scattering and frequency crossings.

The complete conditional T1 rank-one theorem in scoped_rank_one is the only new
native-verified object: correct, zero critical errors, zero gaps. Its dependency
boundary is explicit. Neither its verdict nor the supplied unchanged T1 verdict
certifies the original theorem or the other author derivations.

The one missing general implication is P_R delta_d not in B_1 K_R for every
distinct admissible pair, equivalently inconsistency of the exact incoming-moment
system for the prescribed direction. No finite-source assumption, smallness,
nesting, multiplicity bound, or replacement incidence is used to assert that step.

# Final target theorem — unfinished

## statement

'''
suffix='''
## proof

No complete proof of alternative A and no exact admissible original counterpair
for alternative B have been obtained. The first open arrow is the general
single-atom compatibility exclusion stated above. This unfinished original
blueprint was not submitted to the native verifier. See RESEARCH_CHECKPOINT.md
for the strongest justified progress, actual failures and next mathematical action.
'''
(base/'blueprint.md').write_text(prefix+original+suffix,encoding='utf-8')
generated=(base/'blueprint.md').read_text(encoding='utf-8')
assert generated.split('## statement\n\n',1)[1].split('\n## proof\n',1)[0]==original

t1=root/'data/c017_original/C017_NATIVE_LEAD_001.refs/phase_002/T1_PROOF.md'
t1_hash=hashlib.sha256(t1.read_bytes()).hexdigest()
assert t1_hash=='338a53945708326898be2c51c2df5797394b8831ca9187c7dafd3048e2284a60'
checks=json.loads((base/'EXACT_CHECKS.json').read_text(encoding='utf-8'))
assert checks['wrong_preimage_quadratic_form']=='-3'
audit={
 'phase_id':'phase_002','execution_id':'resume_003',
 'terminal_verdict':'CHECKPOINT','original_status':'UNRESOLVED',
 'native_scoped_verdict':obj['verdict'],
 'native_scoped_critical_errors':len(obj['verification_report']['critical_errors']),
 'native_scoped_gaps':len(obj['verification_report']['gaps']),
 'response_statement_matches_exact_request':True,
 'candidate_file_difference':'one extra trailing newline only',
 'verified_proof_is_exact_submitted_utf8':True,
 'verified_proof_sha256':hashlib.sha256((scoped/'blueprint_verified.md').read_bytes()).hexdigest(),
 'original_statement_preserved_verbatim_as_text':True,
 'T1_proof_sha256_unchanged':t1_hash,
 'unchanged_T1_not_resubmitted':True,
 'new_general_derivations':'AUTHOR_DERIVED / NOT_FRESH_VERIFIED',
 'backend_identity':'UNVERIFIED'
}
(base/'ARTIFACT_AUDIT.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
print(json.dumps(audit,indent=2))
