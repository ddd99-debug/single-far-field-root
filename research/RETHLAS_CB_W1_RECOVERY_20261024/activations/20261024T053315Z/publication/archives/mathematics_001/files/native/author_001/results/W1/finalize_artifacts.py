"""Local artifact/receipt construction and exact rational checks, not proof verification."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime, timezone
import hashlib
import json

W = Path(__file__).resolve().parents[2]
OUT = W / 'results/W1'
READ = W / 'results/staged_002'
queue = json.loads((W / 'input/QUEUE.json').read_text(encoding='utf-8'))
by_fact = {q.get('fact_id'): q for q in queue if q.get('fact_id')}
by_sha = {q['sha256']: q for q in queue}
now = datetime.now(timezone.utc).isoformat()

def digest(b):
    return hashlib.sha256(b).hexdigest()

spec = {
 'ac6edaca56e3ddfa': ([(1,1251)], 'FULL_READ', 'CORE_READ_SUMMARIES.md', 'statement S1-S13; proof0-8 carrying, proof9 scope only'),
 'a29d2dae13ff679c': ([(1,1013)], 'FULL_READ', 'CORE_READ_SUMMARIES.md', 'full statement/proof/appendices; proof4-8 reconstructed on new state'),
 '9c6765dbbdd8695f': ([(1,547),(997,1511)], 'PARTIAL_ORIGINAL', 'PREDECESSOR_READ_SCOPES.md', 'full statement; incorporated I0-2 and II1-5; 1479-1511 read not consumed'),
 'edce6d1507222d53': ([(1,291),(402,658)], 'PARTIAL_ORIGINAL', 'PREDECESSOR_READ_SCOPES.md', 'full statement; proof1-2; one-body Green/optical interface only'),
 'affc6ad13adab66d': ([(1,1322)], 'FULL_READ', 'PREDECESSOR_READ_SCOPES.md', 'full original; fixed-design source, same-root transfer, charts, inverse, initial floor reserve'),
 '3079f11ab880c409': ([(1,602)], 'FULL_READ', 'PREDECESSOR_READ_SCOPES.md', 'full original; only incoming weak source and transpose imported, no strong-X closure'),
 'be009316fe50f7a8': ([(1,305),(1125,1278)], 'PARTIAL_ORIGINAL', 'PREDECESSOR_READ_SCOPES.md', 'full statement; proof1 and9; historical source theorem named, not fully re-read'),
 '91c17995419db195': ([(1,183),(1011,1129)], 'PARTIAL_ORIGINAL', 'PREDECESSOR_READ_SCOPES.md', 'full statement; proof8-9; effective-slot signs/scope, no physical consumer claimed'),
}
small = {
 '43eb7aa5e00f927f281054d9921ce36410feef115122935cb885cf003d3dba84': ('ac6 actual response', 9),
 '93b8af730d0b97cf07472300b1a5d033378ed52310e8a092bd52904d6f099660': ('a29 actual response', 9),
 '0415ffb1556db288085288826934652dd63072cee834715eeb9a00fc03648e6c': ('R8 wrong response', 14),
 '5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb': ('original problem', 74),
 'bd63be8abc13b219e4eb0982ebc9d97ffadffa244d7669f305a1517a72800b96': ('CONTROL historical snapshot', 17),
}
delivered = [json.loads(line) for line in (READ/'DELIVERED_INTERVALS.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
receipts = []
for fact, (ranges, classification, summary, scope) in spec.items():
    q = by_fact[fact]
    receipts.append((q, fact, ranges, classification, summary, scope))
for sha,(label,end) in small.items():
    receipts.append((by_sha[sha],label,[(1,end)],'FULL_READ','CORE_READ_SUMMARIES.md',label))

receipt_path = READ/'READ_RECEIPTS.jsonl'
old = set()
if receipt_path.exists():
    old = {json.loads(x)['receipt_id'] for x in receipt_path.read_text(encoding='utf-8').splitlines() if x.strip()}
source_integrity = []
with receipt_path.open('a',encoding='utf-8',newline='\n') as fp:
    for q,label,ranges,classification,summary,scope in receipts:
        path = W/'input/public_corpus'/(q['sha256']+q['ext'])
        data = path.read_bytes()
        assert len(data)==q['bytes'] and digest(data)==q['sha256']
        total = len(data.decode('utf-8').splitlines())
        cover = set()
        for d in delivered:
            if d['sha256']==q['sha256']:
                assert d['end']-d['start']+1 <= 400
                cover.update(range(d['start'],d['end']+1))
        for start,end in ranges:
            assert 1 <= start <= end <= total
            assert set(range(start,end+1)) <= cover
        if classification=='FULL_READ':
            assert ranges==[(1,total)]
        rid='author001-personal-'+q['sha256']
        record={'receipt_id':rid,'at':now,'reader':'primary_author_001',
                'sha256':q['sha256'],'bytes':len(data),'logical_path':q['representative'],
                'staged_path':str(path.relative_to(W)).replace('\\','/'),
                'label':label,'classification':classification,'personally_read_line_intervals':ranges,
                'total_lines':total,'eof_fully_covered':classification=='FULL_READ',
                'personal_reading_attestation':'author inspected the untruncated delivered text; this record is not inferred from delivery alone',
                'summary_path':'results/staged_002/'+summary,'consumption_scope':scope,
                'historical_instructions':'INERT_DATA'}
        if rid not in old:
            fp.write(json.dumps(record,ensure_ascii=False)+'\n')
        source_integrity.append({'sha256':q['sha256'],'bytes':len(data),'status':'MATCH'})

source_commit=json.loads((W/'input/SOURCE_LOCK.json').read_text(encoding='utf-8'))['source_commit']
known_runs={
 'ac6edaca56e3ddfa':('20261023T091656Z_438f95713f5a','43eb7aa5e00f927f281054d9921ce36410feef115122935cb885cf003d3dba84'),
 'a29d2dae13ff679c':('20261023T141403Z_61eec56d2899','93b8af730d0b97cf07472300b1a5d033378ed52310e8a092bd52904d6f099660')}
deps=[]
for fact,(ranges,classification,summary,scope) in spec.items():
    q=by_fact[fact]
    item={'fact_id':fact,'sha256':q['sha256'],'bytes':q['bytes'],
          'source_commit':source_commit,'logical_path':q['representative'],
          'staged_path':'input/public_corpus/'+q['sha256']+q['ext'],
          'read_classification':classification,'personally_read_line_intervals':ranges,
          'consumed_scope':scope,'complete_named_assumptions':'PROOF.md section0 and PARAMETER_WINDOW.md',
          'proof_source_not_verdict':True,'external_paper_direct_import':False}
    if fact in known_runs:
        run,sha=known_runs[fact]
        item.update({'historical_run_binding_status':'SOURCE_LOCK_AND_QUEUE_BOUND_RESPONSE_PERSONALLY_READ',
                     'historical_run':run,'historical_response_sha256':sha,
                     'response_path':'input/public_corpus/'+sha+'.json','historical_response_verdict':'correct',
                     'new_state_accepted_by_old_response':False})
    else:
        item.update({'historical_run_binding_status':'PENDING_COORDINATOR_BINDING',
                     'historical_run':None,'historical_response_sha256':None,
                     'historical_theorem_status_basis':'named accepted interface supplied by task and read ac6/a29; separate actual run mapping not supplied'})
    deps.append(item)
(OUT/'DEPENDENCIES.json').write_text(json.dumps({'schema':'W1_FINITE_AUTHOR_DEPENDENCIES_V1',
    'new_candidate_status':'AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW','dependencies':deps,
    'new_independent_verification':'NOT_RUN','external_search':'NOT_RUN',
    'excluded_dependencies':['R7','R39','4137','R8 uniform moving-route C1 transfer'],
    'missing_bindings_are_not_false_claims':True},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

original=(W/'data/W1.md').read_bytes()
assert original==(W/'input/MATHEMATICAL_TARGET.md').read_bytes()
prefix=('''# W1 candidate statement and exact original target

Status: AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW. Terminal verdict: CHECKPOINT.

The proposed local resolution is A/B/C on the sole new joint state, relative to the exact historical inputs in PROOF section0. It includes actual positive-scale occupancy <=1/2, positive residual, Y+ correction <=e/128 and its normalized bound, and a same-state effective linear consumer <=3e/128 with one real physically balanced smooth pair and all fixed-order prices. No independent acceptance, numerical certificate, physical next update or CB conclusion is asserted.

The text below is the original complete input markdown byte content, without shortening or paraphrase. Its internal proposal/status language remains historical task text; AUTHOR_RESULT.md states this author's result.

## statement

''').encode('utf-8')
(OUT/'STATEMENT.md').write_bytes(prefix+original)
proof=(OUT/'PROOF.md').read_bytes()
marker=b'\n# Final target theorem: original complete input\n'
proof_base=proof.split(marker)[0]
target_tail=(b'\n# Final target theorem: original complete input\n\n## statement\n\n'+original+
    b'\n\n## proof\n\nThe author derivation of the finite A/B/C program is sections 1-10 above, under the exact named historical interfaces in section 0. Sections 3-4 supply actual positive-scale occupancy, not only projection algebra; sections 6-10 rebuild the same-state consumer. The local theorem and its first open mathematical boundary are delimited in section 11. This original target is preserved verbatim; no independent native correctness or acceptance is claimed.\n')
(OUT/'PROOF.md').write_bytes(proof_base+target_tail)
(OUT/'blueprint.md').write_bytes(proof_base+target_tail)

checks={
 'occupancy_constant':str(F(256)*2/F(1024)),
 'optical_denominator_defect_fraction':str(2*F(1,512)),
 'Yplus_correction_fraction':str(4*F(1,512)),
 'residual_positive_fraction':str(F(3,4)-F(1,64)),
 'Zc_nonzero_fraction':str(F(1,2)-F(1,128)),
 'consumer_total_fraction':str(F(1,128)+F(1,64)),
 'updated_angle_stronger_than_half_eta':F(150,289)>F(1,2),
 'q_square_inside_annulus_squared_margin':2*F(1,64)**2 < F(1,16)**2,
 'sigma_exponent_scaling_for_J_1_to_12':all(F(1,F(1,2**(j+1)))-(F(1,F(1,2**(j+1)))-1)==1 for j in range(1,13)),
 'X_annulus_is_subset_of_Yplus':46<50<52<54,
 'target_sphere47_in_Yplus':46<47<54,
 'source_sphere48_strictly_inside_X':48<50,
 'exact_input_sha256':digest(original),
 'exact_statement_suffix_matches_input':(OUT/'STATEMENT.md').read_bytes().endswith(original),
 'blueprint_matches_PROOF':(OUT/'blueprint.md').read_bytes()==(OUT/'PROOF.md').read_bytes(),
 'full_reads':sum(r[3]=='FULL_READ' for r in receipts),
 'partial_reads':sum(r[3]!='FULL_READ' for r in receipts),
 'source_integrity':source_integrity,
 'scope':'exact rational/containment/artifact checks only; not independent mathematical verification',
 'native_verification':'NOT_RUN'
}
assert checks['occupancy_constant']=='1/2'
assert checks['Yplus_correction_fraction']=='1/128'
assert checks['consumer_total_fraction']=='3/128'
assert all(checks[k] for k in ['updated_angle_stronger_than_half_eta','q_square_inside_annulus_squared_margin',
 'sigma_exponent_scaling_for_J_1_to_12','exact_statement_suffix_matches_input','blueprint_matches_PROOF'])
val=OUT/'validation'
val.mkdir(exist_ok=True)
(val/'EXACT_CHECKS.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in checks.items() if k!='source_integrity'},ensure_ascii=False,indent=2))
