"""Administrative text/hash/count reconciliation of the adopted1930 ledger.

Reads frozen public reading records only. Writes only this staging directory.
Live inputs are hashed for concurrency detection, never edited. No originals,
private memory, mathematical computation, gate, or project control is accessed.
"""
from pathlib import Path
import copy
import datetime
import difflib
import hashlib
import json
import re

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
INPUT = OUT / 'inputs'
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
CHANGED = ['C043', 'C054', 'C125', 'C137', 'C139']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def read_json(path):
    return json.loads((INPUT / path).read_text())


if not (OUT / 'INPUT_MANIFEST.json').exists():
    inputs = {}
    for file in sorted(INPUT.rglob('*')):
        if file.is_file():
            data = file.read_bytes()
            inputs[str(file.relative_to(INPUT))] = {
                'sha256': sha(data), 'bytes': len(data),
                'lines': len(data.splitlines()),
                'snapshot_file_mtime_utc': datetime.datetime.fromtimestamp(
                    file.stat().st_mtime, datetime.timezone.utc).isoformat(),
            }
    dump('INPUT_MANIFEST.json', {
        'execution_backend': 'PHAROS', 'manifest_finalized_at_utc': NOW,
        'scope': 'Exact frozen adopted1930 pair, adoption receipt, task, five completed public records and seven specifically needed public scope/binding manifests. Not a claim of exhaustive reading through this time.',
        'inputs': inputs,
    })
MANIFEST = json.loads((OUT / 'INPUT_MANIFEST.json').read_text())
BASE = read_json('C001_C151_READ_COVERAGE.json')
ADOPTION = read_json('control/launch-20261021/COVERAGE_1930_MAIN_ADOPTION.json')
assert BASE['main_adoption_1930'] == ADOPTION
assert BASE['status'].startswith('MAIN_ADOPTED_1930')
J = copy.deepcopy(BASE)
BR = {r['continuation']: r for r in BASE['rows']}
R = {r['continuation']: r for r in J['rows']}

P = 'control/launch-20261021/'
W = 'workers/'
CON = W + 'stage11r2b/results/launch-20261021/N_FIXED_TUBE_SECOND_WALL_CONSUMER/'
INT = W + 'stage11a/results/launch-20261021/N_STRONG_ANALYTIC_FULL_FIBER/'
CAT = {
    'FCREAD_AFTER1930': (P+'N_FIXED_ANALYTIC_EXTENSION_INDEPENDENT_REVIEW.md', 'sub56', 'helper', 'L48–84: C137 S171/P1–155,306–341; C139 S16/P1–66; actual responses and three actor-named bindings, full.'),
    'CONREAD_AFTER1930': (P+'N_FIXED_TUBE_CONSUMER_INDEPENDENT_REVIEW.md', 'sub59', 'helper', 'L64–99: C043 S20/P180 and full review250/verification/resp1; C139 S16/P1–249, actual response and three bindings.'),
    'XSHAPE_AFTER1930': (P+'X_CONORMAL_SHAPE_RANK_SCREEN.md', 'sub57', 'helper', 'L151–157: C054 P1–38 only; C125 candidate002 S and P1–125, named supporting documents; neither original review reread.'),
    'R2B23_AFTER1930': ('worker_report/stage11r2b/20261021T193308Z.md', 'stage11r2b', 'worker', 'round23 L70–91; exact ranges completed by R2B23_SCOPE_AFTER1930, not by another reader.'),
    'A22_AFTER1930': ('worker_report/stage11a/20261021T194915Z.md', 'stage11a', 'worker', 'round22 L94–137: C043 S/P180/review250; C137 S171/P71–155,306–341/actual; C139 S/P1–249/actual.'),
    'R2B23_SCOPE_AFTER1930': (CON+'SOURCE_SCOPE.md', 'stage11r2b', 'worker', 'L15–63 and L65–115: exact C139/C043 scope, source identities, actual reviews and limits.'),
    'A22_SCOPE_AFTER1930': (INT+'SOURCE_SCOPE.md', 'stage11a', 'worker', 'L86–188: exact C043/C137/C139 original reading and versions; L223–238 excludes extra C029/R019/C142 original credit.'),
    'FC_BIND_AFTER1930': (P+'N_FIXED_ANALYTIC_EXTENSION_REVIEW_SNAPSHOT/REVIEW_BINDING.json', 'sub56', 'helper', 'historical_sources and original_review_bindings_read_fully; administrative identity and declared ranges only.'),
    'CON_BIND_AFTER1930': ('subagents/sub59/review_snapshot/REVIEW_BINDINGS.json', 'sub59', 'helper', 'Completed public linked review record: historical_git_cmp, source hashes and exact GM comparison; not private memory or fresh historical reading by this ledger.'),
    'CON_HASH_AFTER1930': (CON+'SOURCE_SHA256SUMS', 'stage11r2b', 'worker', '13 historical source identities; hashing is not reading.'),
    'CON_CHECK_AFTER1930': (CON+'BINDING_CHECKS.json', 'stage11r2b', 'worker', 'Reported source and GM readback checks only; not a new gate.'),
    'A22_HASH_AFTER1930': (INT+'SHA256SUMS', 'stage11a', 'worker', '64-item frozen author source manifest; only named objects used for administrative identity, not extra reading.'),
    'MAIN_AFTER1930': ('tasks/launch-20261021/helper_coverage_delta_after1930.md', 'main', 'main', 'L7–9: full finished cards/reports/author S read; original-proof credit stays with each actual reader. C140 recovery and final integration sub59 excluded.'),
    'ADOPTED1930': (P+'COVERAGE_1930_MAIN_ADOPTION.json', 'main', 'main', 'Entire adopted1930 receipt; identifies this delta baseline, not new reading.'),
}


def ev(key, locator, purpose='reading_record'):
    return {'key': key, 'locator': locator, 'purpose': purpose}


for key, (path, actor, role, scope) in CAT.items():
    assert key not in J['evidence_catalog']
    J['evidence_catalog'][key] = {
        'path': path, 'snapshot_path': str(OUT.relative_to(ROOT) / 'inputs' / path),
        'sha256': MANIFEST['inputs'][path]['sha256'], 'reader': actor,
        'reader_role': role, 'scope': scope,
    }


def original(c, suffix, scope, ranges=None):
    sources = [s for s in BR[c]['source_identity']['sources'] if s.get('path', '').endswith(suffix)]
    assert sources, (c, suffix)
    s = max(sources, key=lambda s: bool(s.get('sha256')))
    obj = {k: copy.deepcopy(s.get(k)) for k in ['commit', 'path', 'sha256']}
    obj.update(scope=scope, ranges=ranges, identity_basis='Inherited adopted1930 identity, corroborated where stated by the frozen completed reader record. Historical original not reopened by this administrative task.')
    return obj


def manifest_hashes(path):
    result = {}
    for line in (INPUT/path).read_text().splitlines():
        digest, filename = line.split(None, 1)
        result[filename.strip().removeprefix('./')] = digest
    return result


CON_HASH = manifest_hashes(CON+'SOURCE_SHA256SUMS')
A22_HASH = manifest_hashes(INT+'SHA256SUMS')
C043_PREFIX = original('C043', '/phase031/native_phase_031/P.md', 'identity')['path'].rsplit('/native_phase_031/', 1)[0]+'/'


def c043_scope():
    reviews = []
    for filename, suffix, ranges in [
        ('REVIEW_RESULT.md', 'verification/req1/results/20260917T140050Z_e71f20396b47/RESULT.md', [[1,250]]),
        ('verification.json', 'verification/req1/results/20260917T140050Z_e71f20396b47/verification.json', None),
        ('resp1.json', 'native_phase_031/resp1.json', None),
    ]:
        reviews.append({'commit':'5afeef3da02a27edf671e3b35f90083fd504ec03', 'path':C043_PREFIX+suffix,
            'sha256':CON_HASH['sources/C043/'+filename], 'scope':'full named review/report; resp1 complete structured statement/verification_report', 'ranges':ranges,
            'identity_basis':'Completed CONREAD/R2B23_SCOPE/A22_SCOPE and frozen CON source manifest; not a new read of originals.'})
    return {
        'original_statement': original('C043', '/phase031/native_phase_031/S.md', 'full named S', [[1,20]]),
        'original_proof': original('C043', '/phase031/native_phase_031/P.md', 'full named P including F and §§1–7', [[1,180]]),
        'original_reviews': reviews,
        'original_binding': {'reported_name':'BIND.json', 'path':C043_PREFIX+'native_phase_031/BIND.json',
            'sha256':CON_HASH['sources/C043/BIND.json'], 'scope':'full'},
        'request_identity_check': {'path':C043_PREFIX+'native_phase_031/req1.json',
            'sha256':CON_HASH['sources/C043/req1.json'], 'scope':'S/P strings compared exactly; no credit for unlisted request text'},
        'review_scope':'Original run20260917T140050Z_e71f20396b47, A–C correct/empty errors and gaps; present consumer uses B. Historical backend=UNVERIFIED metadata preserved; no current verdict inferred.',
    }


def sphere_scope(c, proof_ranges, binding_names, binding_hashes=None):
    if c == 'C137':
        sfx, pfx, rev, slines = '/STATEMENT_PACKET_002.md', '/PROOF_PACKET_002.md', '/review_002/ACTUAL_RESPONSE.json', 171
    else:
        sfx, pfx, rev, slines = '/STATEMENT.md', '/PROOF.md', '/review_001/ACTUAL_RESPONSE.json', 16
    response = original(c, rev, 'full actual response')
    prefix = response['path'].rsplit('/', 1)[0]+'/'
    bindings = [{'reported_name':name, 'path':prefix+name,
        'sha256':(binding_hashes or {}).get(name), 'scope':'full',
        'identity_basis':'Actor-specific names retained as reported; null hash is not supplied by another reader.'} for name in binding_names]
    return {'original_statement':original(c, sfx, 'full named statement', [[1,slines]]),
        'original_proof':original(c, pfx, 'selected named proof ranges only', proof_ranges),
        'original_reviews':[response], 'original_bindings':bindings}


RECORDS = []


def add(c, actor, role, key, locator, detail, scope, round_=None, review=False, excluded=None):
    entry = {'reader':actor, 'reader_role':role,
        'level':'original_statement_and_proof_full_named_module' if c in ['C043','C125'] else 'original_selected_proof_and_actual_review' if review else 'original_selected_proof',
        'detail':detail, 'precise_source_ranges':scope,
        'original_review_read_this_round':review,
        'evidence':[ev(key,locator)], 'excluded_credit':excluded or []}
    if round_ is not None:
        entry['round'] = round_
    array = 'helper_reading' if role == 'helper' else 'worker_reading'
    R[c].setdefault(array, []).append(entry)
    R[c]['evidence'].append(ev(key, locator, 'documented_actor_specific_reading'))
    RECORDS.append({'continuation':c, **copy.deepcopy(entry)})
    if review:
        dest = R[c]['original_review']
        if actor not in dest['readers']:
            dest['readers'].append(actor)
        dest['evidence'].append(ev(key,locator))
        dest['detail'] += '；after1930新增回执：'+actor+((' round'+str(round_)) if round_ else '')+'，原审正文范围严格见本行新增reader的precise_source_ranges；原审版本/结论不改。'


three137 = ['REQUEST_BINDING.json','NATIVE_RETURN_BINDING.json','FINAL_PACKET_BINDING.json']
three139 = ['REQUEST_BINDING.json','RESPONSE_BINDING.json','FINAL_PACKET_BINDING.json']
add('C137','sub56','helper','FCREAD_AFTER1930','L48–66；FC_BIND_AFTER1930 historical_sources[0]',
    'FC独立审读：packet002 S1–171；P1–155、306–341；review002 ACTUAL_RESPONSE与REQUEST/NATIVE_RETURN/FINAL_PACKET三绑定全文。仅指定模块复读，不增加整C信用。',
    sphere_scope('C137',[[1,155],[306,341]],three137), review=True,
    excluded=['P156–305/P342–647未本轮通读；完整REQUEST/DEPENDENCIES数学正文未新读。'])
add('C139','sub56','helper','FCREAD_AFTER1930','L68–84；FC_BIND_AFTER1930 historical_sources[1]',
    'FC独立审读：S1–16、P1–66；actual response及REQUEST/NATIVE_RETURN/FINAL_PACKET三绑定全文。FC只用P1，P2 statement可见不等于P2证明本轮读完。',
    sphere_scope('C139',[[1,66]],['REQUEST_BINDING.json','NATIVE_RETURN_BINDING.json','FINAL_PACKET_BINDING.json']), review=True,
    excluded=['P67–359本轮未读；完整REQUEST/C138/C059原件未新读；不转授既往全文信用。'])
add('C043','sub59','helper','CONREAD_AFTER1930','L70–99，特别L99',
    '条件消费者独立审读：phase031 S全20、P全180（F及§§1–7），原独立22节/250行review、verification、BIND、resp1结构化statement/report全文；req1 S/P逐字绑定。',
    c043_scope(), review=True,
    excluded=['不读FC或未来整合稿；不覆盖phase032/ATTACK/整C。'])
add('C139','sub59','helper','CONREAD_AFTER1930','L64–88、L98',
    '条件消费者独立审读：S全16；P1–249含P1/P2及40–166重构、168–249物理/Cauchy墙片；actual response与REQUEST/RESPONSE/FINAL_PACKET三绑定全文。',
    sphere_scope('C139',[[1,249]],three139,{n:CON_HASH['sources/C139/'+n] for n in three139}), review=True,
    excluded=['P250–359仅保存绑定；151235-byte request及C138/C059未新读；不预记sub59后续整合审读。'])
add('C054','sub57','helper','XSHAPE_AFTER1930','L154',
    '定向重开固定phase044原P1–38，完整§§1–3，尤其§2每点Poisson非零证明；两张来源卡读完。无本轮原S或原review正文阅读。',
    {'original_proof':original('C054','/native_phase_044/P.md','selected §§1–3',[[1,38]]),
     'original_statement':None, 'original_reviews':[], 'original_review_basis':'Only completed source cards; no original review rereading by sub57.'},
    excluded=['不把来源卡中的原审读者信用转给sub57；不新记P39–193或整C。'])
add('C125','sub57','helper','XSHAPE_AFTER1930','L155',
    'T030 candidate002原S全文、P全125行；DEPENDENCIES、REVISION_FROM001及READ_SCOPE_AND_BINDING_002已读。未重读C033完整依赖或两份原审。',
    {'original_statement':original('C125','/candidate002/STATEMENT.md','full named statement; exact line count not reported'),
     'original_proof':original('C125','/candidate002/PROOF.md','full named proof',[[1,125]]),
     'supporting_records':[{'reported_name':n,'scope':'read as reported; exact line count not reported',
       'exact_path':None,'sha256':None} for n in ['DEPENDENCIES','REVISION_FROM001','READ_SCOPE_AND_BINDING_002.md']],
     'original_reviews':[]},
    excluded=['两份原审中段未知不消除；C033依赖未重读；未署名旧reader仍保留null。'])
for actor, round_, key, scopekey in [
    ('stage11r2b',23,'R2B23_AFTER1930','R2B23_SCOPE_AFTER1930'),
    ('stage11a',22,'A22_AFTER1930','A22_SCOPE_AFTER1930'),
]:
    add('C043',actor,'worker',key,('L78–85；'+scopekey+' L65–115') if round_==23 else 'L108–110；'+scopekey+' L86–124',
        'phase031 S全文、P1–180含F/§§1–7；完整原22节review、verification、BIND及resp1 structured report；req1 S/P字节同一。工人本人信用，不转给助手/main。',
        c043_scope(),round_,True, ['不因req1散列/源拷贝增加未列正文阅读；不新读phase032/ATTACK/整C。'])
    sc = sphere_scope('C139',[[1,249]],three139,{n:CON_HASH['sources/C139/'+n] for n in three139})
    if round_==23:
        sc['original_proof']['reported_ranges'] = [[1,170],[168,249]]
        sc['original_proof']['range_normalization_note'] = 'Same worker SOURCE_SCOPE L26–29 ranges overlap; union 1–249, no interpolation from another reader.'
    add('C139',actor,'worker',key,('L72–76；'+scopekey+' L15–63') if round_==23 else 'L115–117；'+scopekey+' L157–188',
        '原S全文；P1–249（r2b原记录为1–170与168–249的同读者并集），P1/P2及物理/Cauchy段；actual response和REQUEST/RESPONSE/FINAL_PACKET三绑定全文。',
        sc,round_,True, ['P250–359未新读；完整request/C138/C059未新读；完整源保存不算全文阅读。'])
add('C137','stage11a','worker','A22_AFTER1930','L111–114；A22_SCOPE_AFTER1930 L126–155',
    'round22 S全171；P71–155、306–341；review002 actual与REQUEST/NATIVE_RETURN/FINAL_PACKET三绑定全文。与sub56的P1–155范围分开，保留a21既有记录。',
    sphere_scope('C137',[[71,155],[306,341]],three137,{n:A22_HASH['sources/C137/'+n] for n in three137}),22,True,
    ['不新记P1–70、156–305、342–647；完整原request/dependencies未本轮通读。'])

ROW_KEYS = {
    'C043':['CONREAD_AFTER1930','R2B23_AFTER1930','R2B23_SCOPE_AFTER1930','A22_AFTER1930','A22_SCOPE_AFTER1930'],
    'C054':['XSHAPE_AFTER1930'], 'C125':['XSHAPE_AFTER1930'],
    'C137':['FCREAD_AFTER1930','FC_BIND_AFTER1930','A22_AFTER1930','A22_SCOPE_AFTER1930'],
    'C139':['FCREAD_AFTER1930','FC_BIND_AFTER1930','CONREAD_AFTER1930','CON_BIND_AFTER1930','R2B23_AFTER1930','R2B23_SCOPE_AFTER1930','A22_AFTER1930','A22_SCOPE_AFTER1930'],
}
MAIN_KEYS = {c:[k for k in ks if k in ['FCREAD_AFTER1930','CONREAD_AFTER1930','XSHAPE_AFTER1930','R2B23_AFTER1930','A22_AFTER1930']] for c,ks in ROW_KEYS.items()}
LIMITS = {
    'C043':'main原S/P/review信用仍未知。sub59、r2b23、a22只新增phase031 S20/P180及指定完整原审；sub55旧phase031、sub57旧phase032记录均保留。ATTACK及两个指定模块以外成果/整C理解仍未知。req1字符串同一不扩大原review范围。',
    'C054':BR['C054']['still_unread_or_unknown']+' 本次sub57仅P1–38，原S/原审无新增；sub55原P193/原review157累计全文旧信用保留，不转授。',
    'C125':BR['C125']['still_unread_or_unknown']+' 本次sub57只获candidate002 S/原P125及列明辅助文档信用；辅助文档精确行界、未报告路径/散列保留未知；两份原审未重读。',
    'C137':'固定packet002原P1–647的既有集体记录保留。sub56本轮仅S171/P1–155、306–341；a22仅S171/P71–155、306–341，均有原actual与各自列明三绑定全文。main原件及整C理解未知；其他packet、未列原request/dependencies不获信用。sub58旧无新原审等较窄记录原样保留。',
    'C139':'main原S/P/review未知；既有sub56/n18整P及所有较窄记录保留。sub56 FC本轮仅P1–66；sub59消费者/r2b23/a22各P1–249及原actual/各自三绑定，P250–359本轮未读，完整request/C138/C059不新增。旧b12 §§2.2/2.5行界/新hash/原审仍未知，旧sub58 P167未明列不由他人读取补齐。sub56所报NATIVE_RETURN与另三读者所报RESPONSE绑定名不合并。整C与sub59后续整合审读均不预记。',
}
USES = {
    'C043':'after1930完成记录：消费者和整合作者使用phase031(B)小绝对容量换锚；历史定理归属不变。这里只登记其实际读取与用法，不验证新消费者/整合。',
    'C054':'after1930 sub57仅以§2每点Poisson非零作为conormal核候选的历史输入；核桥/秩仍ADVICE_ONLY待核，本账不提出新研究。',
    'C125':'after1930 sub57核对原支撑/零交换子范围，不把紧支撑差场结论转成真实壁形状导数满秩。',
    'C137':'after1930 FC及整合只读取完整固定外逆、全模式表示/正平方和原载荷/粘合；复参数新部分不冒称历史原定理。',
    'C139':'after1930 FC审读只用P1；条件消费者及整合用原P1/P2及指定墙片方法。新稿/独立advice不等于原审或native接受。',
}
for c in CHANGED:
    R[c]['prior_unread_or_unknown_after1930'] = copy.deepcopy(BR[c]['still_unread_or_unknown'])
    R[c]['still_unread_or_unknown'] = LIMITS[c]
    R[c]['current_use'] += ' '+USES[c]
    R[c]['main_reading']['detail'] += '；MAIN_AFTER1930确认全文读本次完成卡/报告及作者S：'+'/'.join(MAIN_KEYS[c])+'。只增卡/报告信用，不转授原件，不声称main或sub59后续整合P全文。'
    R[c]['main_reading']['evidence'].append(ev('MAIN_AFTER1930','L7–9：完成卡/报告/作者S；非历史原S/P/review'))
    R[c]['main_reading']['evidence'].extend(ev(k,'MAIN_AFTER1930确认完成卡/报告阅读，非本人原件') for k in MAIN_KEYS[c])
    R[c]['evidence'].extend(ev(k,CAT[k][3],'documented_reading_scope_or_identity') for k in ROW_KEYS[c])
    R[c]['evidence'].append(ev('MAIN_AFTER1930','L7–9','main_card_report_reading_only'))


def count_sets(rows):
    predicates = {
        'row_count':lambda r:True,
        'indexed_ids_raw':lambda r:r['source_identity'].get('indexed_entries',0)>0,
        'direct_root_index_candidate_ids':lambda r:r['source_identity'].get('direct_root_entries',0)>0,
        'nested_identifier_unresolved_ids':lambda r:r['source_identity']['status']=='unresolved_nested_identifier',
        'no_path_in_scanned_index_ids':lambda r:r['source_identity'].get('indexed_entries',0)==0,
        'ids_with_specific_module_read_record':lambda r:r['coverage_flags']['specific_module_read_record'],
        'ids_with_helper_direct_original_proof_reading':lambda r:r['coverage_flags']['helper_direct_original_proof'],
        'ids_with_descendant_proof_only':lambda r:r['coverage_flags']['descendant_proof_only'],
        'ids_with_main_confirmed_summary_reading':lambda r:r['main_reading']['summary']=='confirmed_mechanism_or_result_summary',
        'ids_with_main_full_original_named_statement':lambda r:r['main_reading']['original_statement']=='confirmed_full_named_statement',
        'ids_with_main_partial_original_named_statement':lambda r:r['main_reading']['original_statement']=='confirmed_partial',
        'ids_with_main_confirmed_original_erratum':lambda r:r['main_reading']['original_erratum'].startswith('confirmed'),
        'ids_with_main_original_load_bearing_proof_confirmed':lambda r:r['coverage_flags']['main_original_proof_confirmed'],
        'ids_with_actual_original_review_read_full_or_partial':lambda r:r['original_review']['status'].startswith('actual_review_read_'),
        'ids_with_acceptance_sidecar_only':lambda r:r['original_review']['status']=='acceptance_sidecar_only',
        'ids_with_reported_acceptance_only':lambda r:r['original_review']['status']=='reported_acceptance_only',
        'ids_with_no_confirmed_original_review_read':lambda r:not r['original_review']['status'].startswith('actual_review_read_'),
        'ids_without_specific_module_read_record':lambda r:not r['coverage_flags']['specific_module_read_record'],
        'whole_continuation_understanding_confirmed':lambda r:r['coverage_flags']['whole_continuation_understanding_confirmed'],
        'mathematical_results_reclassified':lambda r:r['mathematical_result_reclassified'],
        'ids_with_review_status_not_checked_in_audited_records':lambda r:r['original_review']['status']=='not_checked_in_audited_records',
        'ids_with_descendant_review_only':lambda r:r.get('descendant_review',{}).get('status')=='later_packet_dependency_review_read_full' and not r['original_review']['status'].startswith('actual_review_read_'),
        'ids_with_reported_nonaccepting_reviews_only':lambda r:r['original_review']['status']=='reported_nonaccepting_reviews_only',
        'ids_with_reported_no_original_review':lambda r:r['original_review']['status']=='reported_no_original_review',
    }
    return {k:[r['continuation'] for r in rows if predicates[k](r)] for k in BASE['counts']}


def worker_proof(r):
    return any(w.get('original_proof') or w.get('original_proof_ranges') or w.get('original_criterion') or 'proof' in w.get('level','') or 'criterion' in w.get('level','') for w in r.get('worker_reading',[]))


def supplemental(rows):
    w = [r['continuation'] for r in rows if worker_proof(r)]
    a = [r['continuation'] for r in rows if worker_proof(r) or r['coverage_flags']['helper_direct_original_proof'] or r['coverage_flags']['main_original_proof_confirmed']]
    return {'worker_direct_original_proof_or_criterion':{'count':len(w),'ids':w},
        'any_reader_direct_original_proof_or_criterion':{'count':len(a),'ids':a}}


BS, NS = count_sets(BASE['rows']), count_sets(J['rows'])
BC, NC = ({k:len(v) for k,v in x.items()} for x in [BS,NS])
assert BC == BASE['counts'] and BS == BASE['count_rows']
SUP = {'definition':BASE['supplementary_reader_counts_1930']['definition'],
    'before':supplemental(BASE['rows']), 'after':supplemental(J['rows'])}
COUNT_DELTA = {k:{'before':BC[k],'after':NC[k], 'added_ids':sorted(set(NS[k])-set(BS[k])),
    'removed_ids':sorted(set(BS[k])-set(NS[k]))} for k in BC}
J['counts'], J['count_rows'] = NC, NS
J['supplementary_reader_counts_after1930'] = SUP
J['author'] = 'existing sub55; bounded administrative delta after adopted1930'
J['status'] = 'STAGED_AFTER_ADOPTED1930_NOT_ADOPTED; main alone may adopt; no mathematical reclassification'
J['assembled_at_utc'] = NOW
J['evidence_cutoff_note'] += '；本版after1930仅冻结任务所列五份完成材料及七份必要公开scope/binding/hash记录，基线为main于19:39:58已采用1930根pair；旧暂存状态字样是历史来源，不代表本次采用。'
J['scope']['method'] += '；after1930只给五个已有C追加11条actor-specific原读回执，逐151行重算；不重开任何历史原件。'
J['scope']['shared_main_owned_records_modified'] = False
J['scope']['shared_main_owned_records_modified_detail'] = 'Only control/launch-20261021/coverage_delta_after1930/ staging outputs written; root pair/adoption receipt read/hash only.'
J['scope']['this_after1930_inputs'] = list(MANIFEST['inputs'])
J['scope']['historical_originals_opened_this_after1930_continuation'] = False
J['ongoing_not_credited'] = ['C140原件/原审恢复由sub58负责：本次C140整行不变，不等候、不预记。', 'sub59后续完整整合审读尚未进入本任务限定完成材料：不预记。', '除五份完成记录及明确scope/binding补充外，无新C或原件阅读信用；main只增完成卡/报告/作者S阅读。']
J['staging_provenance_after1930'] = {
    'prepared_by':'existing sub55', 'status':'STAGED_NOT_ADOPTED', 'at_utc':NOW,
    'base_adoption':ADOPTION, 'base_files':{p:MANIFEST['inputs'][p] for p in ['C001_C151_READ_COVERAGE.md','C001_C151_READ_COVERAGE.json']},
    'input_manifest':'INPUT_MANIFEST.json', 'affected_ids':CHANGED,
    'prior_ongoing_not_credited':BASE.get('ongoing_not_credited'),
    'original_historical_files_opened':False, 'root_ledgers_modified':False,
    'new_actor_goal_gate_math_computation_outward_publication':False,
    'main_original_credit_added':False,
    'use_instruction':'Main must compare current root SHA256 with BASE_SHA256SUMS before adoption; if changed, merge only this documented delta. Old staging_provenance and main_adoption_1930 are historical and preserved exactly.',
}
J['conflicts_and_unknowns'].extend([
    {'kind':'after1930_actor_credit','detail':'11 appended reading receipts, not 11 new C IDs. Six helper and five worker receipts remain separate; no original reading transfers to main or current administrative sub55.'},
    {'kind':'after1930_binding_names','detail':'sub56 C139 reports NATIVE_RETURN_BINDING; sub59/r2b23/a22 report RESPONSE_BINDING. Preserve exact actor-specific names; no unverified equivalence or hash transfer.'},
    {'kind':'after1930_exclusions','detail':'C140 recovery, sub59 final integration review, separate C138/C059 sources, full C139 request and C125 original reviews receive no new credit. Older nulls/anonymous readers and untouched rows retained.'},
])

MD0 = (INPUT/'C001_C151_READ_COVERAGE.md').read_text()
lines = MD0.splitlines()
lines[0] = '# C001—C151 实际阅读覆盖：adopted1930之后的暂存增量'
lines.insert(2, '**STAGED_NOT_ADOPTED。** 本副本以main已采用1930根账为基线，仅追加五个已有C的已完成阅读证据；根pair未改。以下旧MAIN_ADOPTED及旧暂存标题属于保留的基线沿革，不是本增量已获采用。详见文末增量与DIFF/VALIDATION。\n')
in_main_table = True
for i,line in enumerate(lines):
    if line.startswith('## 接续原则'):
        in_main_table = False
    if line.startswith('watch累计计时'):
        lines[i] = 'watch累计计时沿既有运维回执，本账不另验证。本次只合入五份完成公开卡/报告及必要scope/binding记录；无数学研究、原件重读或gate。全部历史来源与旧回执保留，阅读未知不作数学否定。'
    m = re.match(r'^\| (C\d{3}) \|',line)
    if in_main_table and m and m.group(1) in CHANGED:
        c = m.group(1)
        cells = line.split(' | ')
        assert len(cells) == 8, (c,len(cells))
        # Preserve every old table cell as a prefix; full precise new records live in JSON.
        cells[2] += '；本次main只增完成卡/报告/作者S阅读，原件信用不变[MAIN_AFTER1930]'
        additions = [x for x in RECORDS if x['continuation']==c]
        cells[3] += '；after1930：'+'；'.join(x['reader']+((' round'+str(x['round'])) if 'round' in x else '')+'：'+x['detail'] for x in additions)
        if any(x['original_review_read_this_round'] for x in additions):
            cells[4] += '；本次原审读者/精确版本见新增JSON reader记录，保持历史结论范围'
        else:
            cells[4] += '；sub57本轮未新读原审，旧reader信用不转授'
        cells[5] += '；'+USES[c]
        cells[6] += '；after1930当前边界：'+LIMITS[c]
        cells[7] = cells[7].removesuffix(' |')+'；'+' '.join('['+k+']' for k in ROW_KEYS[c])+' [MAIN_AFTER1930] |'
        lines[i] = ' | '.join(cells)
MD = '\n'.join(lines)+'\n'

TABLE = '''| 完成证据/读者 | C与确切新增回执范围 | 原审/信用边界 |
|---|---|---|
| FCREAD_AFTER1930，sub56 | C137 S171、P1–155/306–341；C139 S16、P1–66 | 两actual及各自三绑定全文；C139只用P1，NATIVE_RETURN按其原名保留；不是本轮整P全文 |
| CONREAD_AFTER1930，sub59 | C043 S20/P180；C139 S16/P1–249 | C043原review250/verification/resp1及C139 actual/三绑定全文；只审条件消费者，不预记后续整合 |
| XSHAPE_AFTER1930，sub57 | C054 P1–38/§§1–3；C125 candidate002 S全文/P1–125及列明辅助文档 | 两C原审本轮均未重读；不转授卡内原审信用；辅助文档未报告精确路径/行界/hash仍未知 |
| R2B23_AFTER1930，stage11r2b round23 | C043 S/P180；C139 S/P1–170与168–249，同读者并集1–249 | C043完整22节review/verification/resp1与C139 actual/三绑定；工人单列 |
| A22_AFTER1930，stage11a round22 | C043 S/P180；C137 S171/P71–155/306–341；C139 S/P1–249 | 各指定actual/review与绑定全文；不把sub56 C137 P1–70补给a22；不把作者新整合证明当历史阅读 |
'''
MD += '\n## adopted1930之后的本次增量（待main采用）\n\n'+TABLE
MD += '\n本次为11条原读回执（助手6、工人5），涉及5个既有C；重复读者/范围也保留为本轮记录。main只按任务声明增加完成卡/报告/作者S阅读，其历史原承重证明仍为C095指定模块。原审正文与ADVICE_ONLY新稿审读分开。\n'
MD += '\n逐151行重算：具体模块54，助手原证明35，实际原审正文32，未知97；main原proof1。所有既有24项计数及ID集合均未变。补充工人原proof/criterion仍7、任一读者并集仍36，不能替代35个助手口径。全C理解完备确认仍0。\n'
MD += '\nC140及其未知、旧匿名reader、源身份null、未列原件和较窄旧回执原样保留。sub58恢复及sub59整合审读未预记。本账是记忆保全，不是数学进展或新接受。\n'
MD += '\n| 新证据键 | 完成记录/行政身份 | SHA256 |\n|---|---|---|\n'
for key,(path,_,_,_) in CAT.items():
    MD += f'| {key} | [{path}]({ROOT/path}) | `{MANIFEST["inputs"][path]["sha256"]}` |\n'
MD += '\n'+''.join(f'[{key}]: {ROOT/path}\n' for key,(path,_,_,_) in CAT.items())
MD += '\n完整冻结身份见[INPUT_MANIFEST.json](INPUT_MANIFEST.json)，逐来源增量见[READING_ADDITIONS.json](READING_ADDITIONS.json)，采用前核对见[DIFF.md](DIFF.md)及[VALIDATION.json](VALIDATION.json)。\n'

dump('C001_C151_READ_COVERAGE.json',J)
(OUT/'C001_C151_READ_COVERAGE.md').write_text(MD)
dump('READING_ADDITIONS.json',{'status':'documented reading only; not mathematical verification', 'records':RECORDS})
for ext in ['md','json']:
    name = 'C001_C151_READ_COVERAGE.'+ext
    (OUT/(name+'.diff')).write_text(''.join(difflib.unified_diff(
        (INPUT/name).read_text().splitlines(keepends=True), (OUT/name).read_text().splitlines(keepends=True),
        fromfile='adopted1930/'+name, tofile='staged_after1930/'+name, n=2)))


def mdrows(text):
    # Only the original full ledger table, not later explanatory delta tables.
    return {m.group(1):m.group(0) for m in re.finditer(r'^\| (C\d{3}) \|.*$', text.split('## 接续原则')[0], re.M)}


bm, nm = mdrows(MD0), mdrows(MD)
unknown = BS['ids_without_specific_module_read_record']
actual_changed = [c for c in BR if BR[c] != R[c]]
root_check = {p:{'expected_sha256':MANIFEST['inputs'][p]['sha256'],
    'actual_sha256':sha((ROOT/p).read_bytes())} for p in ['C001_C151_READ_COVERAGE.md','C001_C151_READ_COVERAGE.json']}
live_input_checks = {p:sha((ROOT/p).read_bytes())==v['sha256'] for p,v in MANIFEST['inputs'].items()}
all_old_reader_entries_retained = all(
    R[c].get(kind,[])[:len(BR[c].get(kind,[]))]==BR[c].get(kind,[])
    for c in BR for kind in ['helper_reading','worker_reading'])
main_original = ['summary','original_statement','original_load_bearing_proof','original_erratum']
checks = {
    'base_is_exact_adopted1930':BASE['main_adoption_1930']==ADOPTION,
    'all_151_ids_unique_ordered_complete':list(R)==[f'C{i:03}' for i in range(1,152)],
    'only_five_documented_rows_changed':actual_changed==CHANGED,
    'all_146_untouched_json_rows_equal':all(BR[c]==R[c] for c in BR if c not in CHANGED),
    'all_146_untouched_markdown_rows_equal':all(bm[c]==nm[c] for c in bm if c not in CHANGED),
    'markdown_has_same_151_unique_main_rows':list(bm)==list(nm)==list(R),
    'all_97_unknown_rows_identical':all(BR[c]==R[c] and bm[c]==nm[c] for c in unknown),
    'all_151_source_identity_objects_identical':all(BR[c]['source_identity']==R[c]['source_identity'] for c in BR),
    'all_151_coverage_flags_identical':all(BR[c]['coverage_flags']==R[c]['coverage_flags'] for c in BR),
    'all_main_original_fields_identical':all(BR[c]['main_reading'][k]==R[c]['main_reading'][k] for c in BR for k in main_original),
    'all_original_review_statuses_unchanged':all(BR[c]['original_review']['status']==R[c]['original_review']['status'] for c in BR),
    'no_main_original_review_credit_added':all(('main' in BR[c]['original_review']['readers'])==('main' in R[c]['original_review']['readers']) for c in BR),
    'all_old_reader_records_preserved_exactly':all_old_reader_entries_retained,
    'all_old_evidence_catalog_preserved_exactly':all(J['evidence_catalog'][k]==v for k,v in BASE['evidence_catalog'].items()),
    'all_old_provenance_preserved_exactly':all(J[k]==BASE[k] for k in ['staging_provenance','main_adoption_1930','main_publication_provenance','update_provenance','supplementary_reader_counts_1930']),
    'original_review_prior_detail_and_evidence_preserved':all(R[c]['original_review']['detail'].startswith(BR[c]['original_review']['detail']) and R[c]['original_review']['evidence'][:len(BR[c]['original_review']['evidence'])]==BR[c]['original_review']['evidence'] for c in BR),
    'C054_C125_original_review_objects_identical':all(BR[c]['original_review']==R[c]['original_review'] for c in ['C054','C125']),
    'C140_entire_row_unchanged':BR['C140']==R['C140'],
    'C095_main_original_module_unchanged':BR['C095']==R['C095'],
    'derived_counts_and_id_sets_unchanged_not_assumed':BC==NC and BS==NS,
    'supplementary_worker_and_any_reader_sets_unchanged':SUP['before']==SUP['after'],
    'exactly_six_helper_five_worker_receipts':sum(x['reader_role']=='helper' for x in RECORDS)==6 and sum(x['reader_role']=='worker' for x in RECORDS)==5,
    'all_input_hashes_match_frozen_copies':all(sha((INPUT/p).read_bytes())==v['sha256'] for p,v in MANIFEST['inputs'].items()),
    'all_live_inputs_still_match_frozen_copies':all(live_input_checks.values()),
    'root_pair_unchanged':all(v['expected_sha256']==v['actual_sha256'] for v in root_check.values()),
    'both_staged_documents_are_readable':json.loads((OUT/'C001_C151_READ_COVERAGE.json').read_text())==J and (OUT/'C001_C151_READ_COVERAGE.md').read_text()==MD,
    'completed_cards_match_author_report_hashes':MANIFEST['inputs'][CAT['FCREAD_AFTER1930'][0]]['sha256']=='e803041113779fa7a495abeed28a62dca9d5718f83585e346b5c0536024b6174' and MANIFEST['inputs'][CAT['CONREAD_AFTER1930'][0]]['sha256']=='4f37ff774c72846be2b278179ef7c9f4aa177df90bf640278efe6bb76e3fd511',
}


def prior_actors(c, role):
    return {re.sub(r' round\d+$','',x.get('reader') or '') for x in BR[c].get('helper_reading' if role=='helper' else 'worker_reading',[])}


new_actor_pairs = [{'continuation':x['continuation'],'reader':x['reader'],'reader_role':x['reader_role']} for x in RECORDS if x['reader'] not in prior_actors(x['continuation'],x['reader_role'])]
dump('VALIDATION.json',{
    'status':'PASS' if all(checks.values()) else 'REVIEW_FAILED_CHECKS',
    'scope':'Administrative text/hash/count validation; no mathematical verdict.',
    'at_utc':NOW, 'checks':checks, 'changed_ids':actual_changed,
    'unchanged_row_count':151-len(actual_changed), 'new_covered_C_ids':sorted(set(NS['ids_with_specific_module_read_record'])-set(BS['ids_with_specific_module_read_record'])),
    'category_deltas':COUNT_DELTA, 'supplementary_counts':SUP,
    'unchanged_unknown_ids':unknown, 'new_actor_C_pairs':new_actor_pairs,
    'source_receipt_count':len(RECORDS), 'root_pair':root_check,
    'live_input_checks':live_input_checks,
    'unknowns_preserved':['C140 whole row and original review unknowns','C125 unreported support-record line/path/hash; old original-review middle ranges','C139 b12 unreported ranges/hash/review; old sub58 P167; full request and separate C138/C059','sub56 C139 NATIVE_RETURN versus other actors RESPONSE names preserved separately','main original historical scope still only documented C095 module','no later sub59 integration review credit'],
})

DIFF = '# adopted1930之后：已完成阅读证据增量（待main采用）\n\n'
DIFF += '仅暂存，根账未改。基线为main在2026-10-21T19:39:58.004594+00:00采用的1930根pair；旧staging_provenance、全部旧回执和来源身份均保留。此次行政读卡不算新的历史原件阅读或数学进展。\n\n'
DIFF += TABLE
DIFF += '\n只改 C043、C054、C125、C137、C139 五行，新增11条实际原读回执（助手6、工人5）；其余146行及97未知行完全相同。新增覆盖C编号为0。新出现的actor–C组合为：'+ '；'.join(x['reader']+'–'+x['continuation'] for x in new_actor_pairs)+'。同一actor旧记录保留，不将复读当新模块或新C。\n\n'
DIFF += '| 类别（不相加） | adopted1930 | 暂存 | 新ID |\n|---|---:|---:|---|\n'
for key,label in [('row_count','逐C行'),('ids_with_specific_module_read_record','有具体模块'),('ids_with_helper_direct_original_proof_reading','助手原proof指定范围'),('ids_with_actual_original_review_read_full_or_partial','实际原审正文'),('ids_without_specific_module_read_record','未知'),('ids_with_main_original_load_bearing_proof_confirmed','main原proof模块'),('whole_continuation_understanding_confirmed','整C完备理解确认')]:
    DIFF += f'| {label} | {BC[key]} | {NC[key]} | {", ".join(COUNT_DELTA[key]["added_ids"]) or "无"} |\n'
DIFF += '\n24项主计数及逐项ID集合全部重算后不变；工人原proof/criterion 7→7、任一reader并集36→36。原审新增读者并不增加已有原审C计数。main新读完成卡/报告/作者S，只增加摘要记录；其全部历史original_statement/proof/erratum字段及C095整行不变。\n\n'
DIFF += 'C140整行未动，不预记sub58恢复；sub59只有已完成消费者审读，后续整合审读未预记。C054/C125原审对象完全不变；sub57未重读原审。C139按actor保留NATIVE_RETURN与RESPONSE两个不同绑定名，不擅自等同。未报告的C125辅助文档完整路径、行数、散列为null。所有较窄旧记录、未知及匿名reader不补猜。\n\n'
DIFF += '输入只含任务列明五份完成材料、七份必要scope/binding/hash记录、根pair/采用回执/任务，共'+str(len(MANIFEST['inputs']))+'个冻结文件；INPUT_MANIFEST与INPUT_SHA256SUMS绑定全部字节。未打开原library证明、作者S/P或新的数学文献；未调用fact/GM/gate/actor/Goal，未改root/model/account或发布。\n\n'
DIFF += '完整actor/range/version/review记录见[READING_ADDITIONS.json](READING_ADDITIONS.json)；全部151行对照与计数、根并发检查见[VALIDATION.json](VALIDATION.json)。两份完整账本、literal diffs和可复现行政脚本在本目录。SHA256SUMS覆盖输出；INPUT_SHA256SUMS覆盖冻结输入。\n\n'
DIFF += '采用前应再次对当前根pair核对BASE_SHA256SUMS；若main已另有更新，应只合并这五行增量和新增metadata，不能覆盖新根。基线散列：\n\n'
for p in ['C001_C151_READ_COVERAGE.json','C001_C151_READ_COVERAGE.md']:
    DIFF += '- '+p+': `'+MANIFEST['inputs'][p]['sha256']+'`\n'
(OUT/'DIFF.md').write_text(DIFF)
(OUT/'BASE_SHA256SUMS').write_text(''.join(MANIFEST['inputs'][p]['sha256']+'  '+p+'\n' for p in ['C001_C151_READ_COVERAGE.json','C001_C151_READ_COVERAGE.md']))
(OUT/'INPUT_SHA256SUMS').write_text(''.join(v['sha256']+'  inputs/'+p+'\n' for p,v in MANIFEST['inputs'].items()))
outputs = sorted(p for p in OUT.iterdir() if p.is_file() and p.name!='SHA256SUMS')
(OUT/'SHA256SUMS').write_text(''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in outputs))
print(json.dumps({'status':'PASS' if all(checks.values()) else 'REVIEW_FAILED_CHECKS','checks':len(checks),
    'failed':[k for k,v in checks.items() if not v], 'changed_ids':actual_changed,
    'counts':NC, 'supplementary':SUP['after'], 'new_actor_C_pairs':new_actor_pairs,
    'root_unchanged':checks['root_pair_unchanged']},ensure_ascii=False,indent=2))
assert all(checks.values()), [k for k,v in checks.items() if not v]
