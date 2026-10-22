"""Bounded administrative merge of two completed historical-reading records.

Only this staging directory is writable. Frozen records supply reading claims;
hashing pre-existing source copies checks identity, never credits new reading.
No mathematical computation, original proof review, actor, gate, or root edit.
"""
from pathlib import Path
import copy
import csv
import datetime
import difflib
import hashlib
import json
import re

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
INPUT = OUT / 'inputs'
P = 'control/launch-20261021/'
C = P + 'c140_original_sources/'
S59 = 'subagents/sub59/strong_review_snapshot/'
CHANGED = ['C043', 'C137', 'C139', 'C140']
PAIR = ['C001_C151_READ_COVERAGE.json', 'C001_C151_READ_COVERAGE.md']
sha = lambda data: hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads((INPUT / path).read_text())


def dump(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


M = json.loads((OUT / 'INPUT_MANIFEST.json').read_text())
NOW = M['frozen_at_utc']
BASE = read(PAIR[0])
ADOPTION = read(P + 'COVERAGE_AFTER1930_MAIN_ADOPTION.json')
DELTA = read(P + 'C140_COMPACT_CUT_READER_DELTA.json')
C140_CHECKS = read(C + 'BINDING_CHECKS.json')
FINAL59 = read(S59 + 'REVIEW_BINDINGS.json')
assert BASE['main_adoption_after1930'] == ADOPTION
assert BASE['status'].startswith('MAIN_ADOPTED_AFTER1930')
assert M['inputs'][P+'C140_COMPACT_CUT_ORIGINAL_REVIEW_SCOPE.md']['lines'] == 204
assert M['inputs'][P+'N_STRONG_ANALYTIC_FULL_FIBER_INDEPENDENT_REVIEW.md']['lines'] == 135
assert FINAL59['completed_reading_utc'] == '2026-10-21 19:53:54 UTC'
J = copy.deepcopy(BASE)
BR = {r['continuation']: r for r in BASE['rows']}
R = {r['continuation']: r for r in J['rows']}


def ev(key, locator, purpose='documented_reading_record'):
    return {'key': key, 'locator': locator, 'purpose': purpose}


CAT = {
    'C140READ_FINAL59': (P+'C140_COMPACT_CUT_ORIGINAL_REVIEW_SCOPE.md', 'sub58', 'helper', 'Completed card, all 204 lines; exact personal reading table L48–60 and original run/version binding L13–44.'),
    'C140DELTA_FINAL59': (P+'C140_COMPACT_CUT_READER_DELTA.json', 'sub58', 'helper', 'Machine-readable personal ranges, original review, exact request/run/version and limits; not a new fact.'),
    'C140MANIFEST_FINAL59': (C+'SOURCE_MANIFEST.tsv', 'sub58', 'helper', '16 exact source identities; paths/hashes do not confer reading.'),
    'C140CHECK_FINAL59': (C+'BINDING_CHECKS.json', 'sub58', 'helper', 'Reported original identity checks and explicit raw-prompt/private-log limitations.'),
    'C140HASH_FINAL59': (C+'SHA256SUMS', 'sub58', 'helper', 'Exact restored-copy checksums only.'),
    'FINAL59READ': (P+'N_STRONG_ANALYTIC_FULL_FIBER_INDEPENDENT_REVIEW.md', 'sub59', 'helper', 'Final 135-line report: C043 L114 personal reuse/S reread; C137 L115 new reading; C139 L116 personal reuse; limits L121–125.'),
    'FINAL59BIND': (S59+'REVIEW_BINDINGS.json', 'sub59', 'helper', 'Completed 19:53:54 snapshot identity; new a22 P reading is excluded from historical original-proof credit.'),
    'FINAL59HASH': (S59+'REVIEW_SHA256SUMS', 'sub59', 'helper', 'Final reader snapshot hashes, identity only.'),
    'FINAL59SOURCES': (S59+'a22/SHA256SUMS', 'sub59', 'helper', 'Frozen 64-file source manifest; selected historical identities only, not all-file reading credit.'),
    'MAIN_C140_FINAL59': ('tasks/launch-20261021/helper_coverage_c140_final59.md', 'main', 'main', 'L3 adopted exact base; L5 both cards fully read; L7 no main historical original P/review credit.'),
    'BASE_ADOPTED_AFTER1930': (P+'COVERAGE_AFTER1930_MAIN_ADOPTION.json', 'main', 'main', 'Exact 20:01:49 adoption receipt; preserved in full.'),
}
for filename in ['REQUEST_BINDING.json', 'NATIVE_REQUEST_BINDING.json', 'RESPONSE_BINDING.json', 'NATIVE_RETURN_BINDING.json', 'FINAL_PACKET_BINDING.json']:
    CAT['C140_'+filename[:-5]+'_FINAL59'] = (C+'final_001/review_001/'+filename, 'sub58', 'helper', 'Original run/request/version metadata read by sub58; administrative field comparison only here.')
CAT['C140_BLUEPRINT_FINAL59'] = (C+'final_001/VERIFIED_BLUEPRINT_BINDING.json', 'sub58', 'helper', 'Alias metadata only; blueprint alias prose was not independently retrieved/read.')
for filename in ['REQUEST_BINDING.json', 'NATIVE_RETURN_BINDING.json', 'FINAL_PACKET_BINDING.json']:
    CAT['C137_'+filename[:-5]+'_FINAL59'] = (S59+'historical/C137_'+filename, 'sub59', 'helper', 'Actor-specific original binding, read in full per FINAL59READ L115; exact final source hash checked.')
for key, (path, actor, role, scope) in CAT.items():
    assert key not in J['evidence_catalog']
    J['evidence_catalog'][key] = {'path': path, 'snapshot_path': str(OUT.relative_to(ROOT)/'inputs'/path),
        'sha256': M['inputs'][path]['sha256'], 'reader': actor, 'reader_role': role, 'scope': scope}


def manifest(path):
    return {name.strip().removeprefix('./'): digest for digest, name in
        (line.split(None, 1) for line in (INPUT/path).read_text().splitlines() if line.strip())}


A22HASH = manifest(S59+'a22/SHA256SUMS')
SOURCES140 = []
for row in csv.DictReader((INPUT/C/'SOURCE_MANIFEST.tsv').read_text().splitlines(), delimiter='\t'):
    SOURCES140.append({'commit': row['commit'], 'path': row['original_path'],
        'git_blob_sha1': row['git_blob_sha1'], 'sha256': row['sha256'], 'bytes': int(row['bytes']),
        'restored_copy': C+row['local_path'], 'identity_evidence': 'C140MANIFEST_FINAL59',
        'identity_basis': 'New precise identity documented by sub58; does not fill older b12 unknown fields or equate the old c4833 snapshot.'})
assert len(SOURCES140) == 16
T140 = {s['path'].rsplit('/files/math/', 1)[1]: s for s in SOURCES140}


def s140(name, scope, ranges=None):
    return {**copy.deepcopy(T140[name]), 'scope': scope, 'ranges': ranges}


def inherited(c, suffix, scope, ranges=None):
    matches = [s for s in BR[c]['source_identity']['sources'] if s.get('path', '').endswith(suffix)]
    source = max(matches, key=lambda s: bool(s.get('sha256')))
    return {**copy.deepcopy(source), 'scope': scope, 'ranges': ranges,
        'identity_basis': 'Exact adopted source identity, corroborated by the completed personal report and final source manifest; no new historical prose read by this administrative task.'}


def prior59(c):
    entries = [e for e in BR[c]['helper_reading'] if e.get('reader') == 'sub59' and
        any(x.get('key') == 'CONREAD_AFTER1930' for x in e.get('evidence', []))]
    assert len(entries) == 1
    return entries[0]


req140 = read(C+'final_001/review_001/REQUEST_BINDING.json')
native_req140 = read(C+'final_001/review_001/NATIVE_REQUEST_BINDING.json')
resp140 = read(C+'final_001/review_001/RESPONSE_BINDING.json')
ret140 = read(C+'final_001/review_001/NATIVE_RETURN_BINDING.json')
fin140 = read(C+'final_001/review_001/FINAL_PACKET_BINDING.json')
blue140 = read(C+'final_001/VERIFIED_BLUEPRINT_BINDING.json')
scope140 = {
    'original_statement': s140('STATEMENT.md', 'full named statement', [[1,46]]),
    'original_proof': s140('PROOF.md', DELTA['proof_read_scope'], DELTA['proof_read_ranges']),
    'carrying_lemma_ranges': DELTA['carrying_lemma_read_ranges'],
    'supporting_originals': [s140('DOMAIN_AND_ENDS.md', 'full', [[1,65]]), s140('DEPENDENCIES.md', 'full', [[1,169]])],
    'original_reviews': [s140('review_001/ACTUAL_RESPONSE.json', 'full actual 2242-byte response body'), s140('review_001/NATIVE_VERIFICATION.json', 'full native verification', [[1,8]])],
    'original_bindings': [s140('review_001/'+n, 'full named binding') for n in ['REQUEST_BINDING.json','NATIVE_REQUEST_BINDING.json','RESPONSE_BINDING.json','NATIVE_RETURN_BINDING.json','FINAL_PACKET_BINDING.json']],
    'other_original_review_records': [s140(n, 'full named record') for n in ['review_001/DEPENDENCY_PROVISION.json','ACCEPTANCE.json','VERIFIED_BLUEPRINT_BINDING.json','FINAL_SCOPE_DELTA.md']],
    'original_request': s140('review_001/REQUEST.json', 'Complete statement; only listed embedded P ranges; full D/domain; all remaining source index/review instruction material. Full request preservation or P inclusion check is not whole-P reading.'),
    'raw_prompt_not_independently_restored': True, 'private_full_verifier_log_not_exported': True,
    'backend_identity': 'UNKNOWN', 'blueprint_alias_prose_separately_read': False,
    'whole_C140_proof_read': False, 'whole_C140_round_understood': False,
}
scope137 = {'original_statement': inherited('C137','/STATEMENT_PACKET_002.md','full named statement',[[1,171]]),
    'original_proof': inherited('C137','/PROOF_PACKET_002.md','selected proof ranges personally newly read',[[1,155],[306,341]]),
    'original_reviews': [inherited('C137','/review_002/ACTUAL_RESPONSE.json','full actual response')],
    'original_bindings': [], 'run': '20261015T040241Z_62bfffa4d9dc',
    'request_reading_credit_added': False, 'dependencies_reading_credit_added': False,
    'excluded_original_proof_ranges': [[156,305],[342,647]],
    'final_access_locations': {'statement': [[228,398]], 'proof': [[402,486],[490,525]],
        'proof_original_ranges': [[71,155],[306,341]],
        'note': 'P1–70 is personally documented original reading in the final card, not inferred from SOURCE_ACCESS which starts at P71.'},
}
prefix137 = scope137['original_reviews'][0]['path'].rsplit('/',1)[0]+'/'
for filename in ['REQUEST_BINDING.json','NATIVE_RETURN_BINDING.json','FINAL_PACKET_BINDING.json']:
    path = S59+'historical/C137_'+filename
    scope137['original_bindings'].append({'commit':'99e34bc1c748dda09f0130ed9220dc87be4813da',
        'path':prefix137+filename, 'sha256':M['inputs'][path]['sha256'], 'scope':'full named original binding',
        'snapshot_path':path, 'source_manifest_entry':'sources/C137/'+filename,
        'identity_basis':'Sub59 reports exact original blob cmp; frozen metadata hash independently equals final source manifest.'})

RECORDS = []


def add(c, reader, level, detail, scope, key, locator, review=False, reuse=False):
    record = {'reader':reader, 'reader_role':'helper', 'level':level, 'detail':detail,
        'precise_source_ranges':scope, 'original_review_read_this_round':review,
        'personal_identity_reuse_only':reuse, 'new_original_proof_reading_credit':not reuse,
        'evidence':[ev(key,locator)], 'main_original_credit_added':False,
        'whole_continuation_understanding_added':False}
    R[c]['helper_reading'].append(record)
    R[c]['evidence'].append(ev(key,locator))
    RECORDS.append({'continuation':c, **copy.deepcopy(record)})


add('C140','sub58','original_statement_full_proof_selected_and_actual_review_full',
    '原S全46；P1–6/153–158/216–249/359–374/424–618/731–862，其中Lemmas5.1–5.2全465–591；D169/domain65全文。原ACTUAL_RESPONSE、NATIVE_VERIFICATION及五绑定等指定记录全文；原请求只按明确段读取。非整P/整C。',
    scope140,'C140READ_FINAL59','L13–60；全文204行完成卡与C140DELTA_FINAL59',review=True)
add('C137','sub59','original_selected_proof_and_actual_review',
    '最终整合审读中本人新增：packet002 S1–171；P1–155与306–341；原actual response及REQUEST/NATIVE_RETURN/FINAL_PACKET三绑定全文。只记这些历史源；新FC/a22完整P不增加历史原proof覆盖。',
    scope137,'FINAL59READ','L115、121–125；完成时间19:53:54UTC',review=True)
for c, locator in [('C043','L114；L45–49个人消费者复用'),('C139','L116、123')]:
    reused = copy.deepcopy(prior59(c)['precise_source_ranges'])
    reused['prior_personal_evidence'] = copy.deepcopy(prior59(c)['evidence'])
    reused['original_proof_newly_read_this_round'] = False
    reused['original_review_newly_read_this_round'] = False
    reused['identity_reuse'] = 'Same reader sub59; final exact original/source-access comparison documented in FINAL59READ. No transfer from another actor.'
    if c == 'C043':
        reused['statement_reread_this_round'] = [[1,20]]
        detail = '本人既有phase031 S20/P180及review250/verification/BIND/resp1范围恒等复用；本轮仅明确重读S。ACCESS22–41/45–224对应原S/P；不新增P或原审重读。原correct范围A–C，当前仅用B。'
    else:
        detail = '本人既有S1–16、P1–249及原actual/REQUEST/RESPONSE/FINAL_PACKET恒等复用；ACCESS529–544及548–796对应该个人已读范围。完整P副本匹配不把P250–359算作个人新读。'
    add(c,'sub59','personal_exact_identity_reuse_no_new_original_proof',detail,reused,'FINAL59READ',locator,reuse=True)

R['C140']['source_identity']['sources'].extend(copy.deepcopy(SOURCES140))
R['C140']['source_identity']['module'] += '；新增精确candidate001 S/指定P及final001实际原review与绑定'
R['C140']['source_identity']['identity_note'] += ' 新精确c718931候选/fd8d23e原审身份单列；旧c4833及candidate_hint保持原样，不未经核对宣称它们互为alias；b12旧null不回填。'
R['C140']['prior_original_review_c140_final59'] = copy.deepcopy(BR['C140']['original_review'])
rv = R['C140']['original_review']
rv['status'] = 'actual_review_read_full_named_scope'
rv['readers'].append('sub58')
rv['actual_review_readers'] = ['sub58']
rv['acceptance_sidecar_only_readers'] = list(BR['C140']['original_review']['readers'])
rv['reader_scope_note'] = 'Inherited sub56 entry remains sidecar-only; only sub58 receives new actual original-review body credit.'
rv['detail'] += '；以上为旧基线sidecar记录，精确旧对象另存prior_original_review_c140_final59。本次sub58全文实读原run20261015T114133Z_bedc304362fe的实际response/native verification及请求/返回/最终绑定；correct、critical_errors=[]、gaps=[]。其完整T_pro原接受范围保留，不缩为两孤立引理，也不扩为任意已知CB定理。'
rv['evidence'].extend([ev('C140READ_FINAL59','L13–60'), ev('C140DELTA_FINAL59','original_review'), ev('C140CHECK_FINAL59','historical_prompt_binding')])
rv['accepted_scope_recorded'] = '固定任意k>0,d,c及a_parallel>a_perp>0，轴平行原入射d的长旋转椭球参考E；同一系数一原平面波完整复远场相等时，对全部原合法CB竞争D有D=E。原审覆盖完整C140 T_pro及全模尾/任意竞争壁闭合；本账不重新证明。'
rv['original_version_binding'] = {'source_commit':DELTA['source_commit'], 'review_commit':DELTA['original_review']['commit'],
    'native_run_id':native_req140['native_run_id'], 'request_at_utc':req140['at'], 'response_at_utc':resp140['at'],
    'request_sha256':req140['request_sha256'], 'request_bytes':req140['request_bytes'],
    'actual_response_sha256':resp140['response_sha256'], 'native_verification_sha256':ret140['native_verification_sha256'],
    'request_attempt':req140['attempt'], 'automatic_retry':req140['automatic_retry'],
    'verdict':'correct', 'critical_errors':[], 'gaps':[],
    'statement_exact_and_P_D_domain_contained':True, 'final_four_files_unchanged':True,
    'actual_response_and_native_verification_structurally_equal':True,
    'historical_prompt_binding':copy.deepcopy(C140_CHECKS['historical_prompt_binding']),
    'source_manifest_evidence':'C140MANIFEST_FINAL59', 'binding_evidence':[k for k in CAT if k.startswith('C140_')]}
R['C140']['coverage_flags']['helper_direct_original_proof'] = True
R['C137']['original_review']['readers'].append('sub59')
R['C137']['original_review']['detail'] += '；FINAL59新增sub59本人原actualresponse及三绑定全文回执（L115）；保持同一packet002/run及原correct范围，未读P段、完整request/D不增信用。'
R['C137']['original_review']['evidence'].append(ev('FINAL59READ','L115、123'))

LIMITS = {
    'C140':'sub58仅原S46、明确P段（含完整465–591）、D169/domain65及原实际审查/绑定；整P862行及整轮仍未确认。main原S/P/review不增；旧b12的行界/路径/commit/hash null与未读原审回执原样保留，新精确身份属于sub58。原prompt raw bytes未独立恢复、私有完整verifier log未导出、backend UNKNOWN均保留；C048/C139长源及blueprint alias正文未本轮新读。',
    'C137':BR['C137']['still_unread_or_unknown']+' 本次仅加sub59 S171/P1–155与306–341/actual与三绑定；其P156–305/P342–647及完整原request/D不新增。新FC/a22 P全文不算历史原proof。',
    'C043':BR['C043']['still_unread_or_unknown']+' 最终sub59只恒等复用本人旧phase031范围并重读S；不新增原P/原审阅读，不扩到phase032或整C。',
    'C139':'保留既有main原S/P/review未知、所有较窄旧记录及b12未报告字段；旧sub58 P167不由他人阅读补齐。final sub59已完成，但本历史行仅复用其本人S16/P1–249/actual及REQUEST/RESPONSE/FINAL_PACKET，P250–359、完整request、C138/C059仍不新增。sub56所报NATIVE_RETURN与sub59所报RESPONSE保留各自身份。整C仍无完备确认。',
}
USES = {
    'C140':'本次只登记已完成的compact-cut原输入恢复及原correct范围；C142/f0504的实际消费由卡定位，不新增定理或gate。',
    'C137':'最终sub59仅记录所消费的固定全外逆、全模径向/正平方及原载荷gluing历史段；复参数与完整a22新证明不倒记为历史阅读。',
    'C043':'最终sub59以本人已读phase031(B)范围作小容量换锚接口核对；原A–C范围不改。',
    'C139':'最终sub59恒等复用本人P1/P2及原墙片方法阅读，保留原全正半径正确范围；新整合advice不是原审或新native接受。',
}
for c in CHANGED:
    key = 'C140READ_FINAL59' if c == 'C140' else 'FINAL59READ'
    R[c]['prior_unread_or_unknown_c140_final59'] = BR[c]['still_unread_or_unknown']
    R[c]['still_unread_or_unknown'] = LIMITS[c]
    R[c]['current_use'] += ' '+USES[c]
    R[c]['main_reading']['detail'] += '；MAIN_C140_FINAL59 L5确认main全文读'+key+'完成卡；仅卡阅读，不授予本人原S/P/review或a22 P通读信用。'
    R[c]['main_reading']['evidence'].extend([ev(key,'MAIN_C140_FINAL59 L5确认完整卡阅读；非历史原件'),ev('MAIN_C140_FINAL59','L5、7')])
    R[c]['evidence'].append(ev('MAIN_C140_FINAL59','L5、7','main_completed_card_only'))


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


def supplemental(rows):
    def worker(r):
        return any(w.get('original_proof') or w.get('original_proof_ranges') or w.get('original_criterion') or 'proof' in w.get('level','') or 'criterion' in w.get('level','') for w in r.get('worker_reading',[]))
    w = [r['continuation'] for r in rows if worker(r)]
    a = [r['continuation'] for r in rows if worker(r) or r['coverage_flags']['helper_direct_original_proof'] or r['coverage_flags']['main_original_proof_confirmed']]
    return {'worker_direct_original_proof_or_criterion':{'count':len(w),'ids':w}, 'any_reader_direct_original_proof_or_criterion':{'count':len(a),'ids':a}}


BS, NS = count_sets(BASE['rows']), count_sets(J['rows'])
BC, NC = ({k:len(v) for k,v in x.items()} for x in [BS,NS])
assert BC == BASE['counts'] and BS == BASE['count_rows']
CD = {k:{'before':BC[k], 'after':NC[k], 'added_ids':sorted(set(NS[k])-set(BS[k])), 'removed_ids':sorted(set(BS[k])-set(NS[k]))} for k in BC}
SUP = {'definition':BASE['supplementary_reader_counts_after1930']['definition'], 'before':supplemental(BASE['rows']), 'after':supplemental(J['rows'])}
J['counts'], J['count_rows'] = NC, NS
J['supplementary_reader_counts_c140_final59'] = SUP
J['count_reconciliation_c140_final59'] = {'method':'All 24 categories independently derived from all 151 rows; earlier count_reconciliation is preserved historical metadata.', 'base':BC, 'staged':NC, 'deltas':CD}
J['author'] = 'existing sub55; bounded C140 and final sub59 administrative merge'
J['status'] = 'STAGED_C140_FINAL59_NOT_ADOPTED; main alone may adopt; no mathematical reclassification'
J['assembled_at_utc'] = NOW
J['evidence_cutoff_note'] += '；本次只合入sub58 C140已完成原件/实际原审卡与sub59 19:53:54最终卡的历史阅读/本人恒等复用，基线是20:01:49 main已采用after1930根pair。此前C140/final59 pending措辞仅为保留的历史。'
J['scope']['method'] += '；c140_final59仅四个既有ID：两条新原件阅读回执与两条本人恒等复用回执；逐151行重算，不重读历史数学正文。'
J['scope']['shared_main_owned_records_modified'] = False
J['scope']['shared_main_owned_records_modified_detail'] = 'Only control/launch-20261021/coverage_delta_c140_final59/ staged files written; current root pair and all source records read/hash only.'
J['scope']['this_c140_final59_inputs'] = list(M['inputs'])
J['scope']['historical_mathematical_prose_reread_this_c140_final59'] = False
J['scope']['administrative_hashes_of_existing_source_copies_only'] = True
J['ongoing_not_credited'] = ['sub58/sub59后续不同N数学任务不在本次完成记录内，均不预记。','sub59新FC/a22完整证明阅读不增加历史C原proof信用；C043/C139只本人既有范围复用。','main无新增历史原S/P/review信用；整C理解无完备确认；未记其他新来源或新C。']
J['staging_provenance_c140_final59'] = {'prepared_by':'existing sub55', 'status':'STAGED_NOT_ADOPTED', 'at_utc':NOW,
    'base_adoption':ADOPTION, 'base_files':{p:M['inputs'][p] for p in PAIR}, 'affected_ids':CHANGED,
    'prior_ongoing_not_credited':BASE['ongoing_not_credited'], 'input_manifest':'INPUT_MANIFEST.json',
    'root_ledgers_modified':False, 'main_original_credit_added':False, 'historical_math_reproof':False,
    'new_actor_goal_gate_math_computation_outward_publication':False,
    'adoption_rule':'Compare live root pair against BASE_SHA256SUMS before adoption. If changed, merge only this documented four-row delta; do not overwrite a later base. Old provenance/receipts remain historical and exact.'}
J['conflicts_and_unknowns'].extend([
    {'kind':'c140_final59_scope','detail':'C140 gains sub58 selected original P and actual original-review credit; old b12 nulls and old sub56 sidecar-only record remain separate. New identity does not retroactively fill those records.'},
    {'kind':'c140_final59_personal_reuse','detail':'C137 gains sub59 S171/P1–155,306–341/actual+three bindings only. C043/C139 reuse exactly sub59 own earlier scope. No additional C credited through a22, FC, native statement or primary-literature reading.'},
    {'kind':'c140_final59_original_review_limit','detail':'Original correct T_pro scope retained. Raw original prompt bytes not independently restored, full private verifier log not exported, backend identity UNKNOWN; no new acceptance.'},
])

MD0 = (INPUT/PAIR[1]).read_text()
lines = MD0.splitlines()
lines[0] = '# C001—C151 实际阅读覆盖：C140与final sub59完成记录暂存'
lines[2] = '**STAGED_NOT_ADOPTED。** 基线为main于20:01:49UTC已采用after1930的准确根pair。本次只合入C140/sub58与final sub59的历史阅读记录；四行变更、147行不变。当前计数见首表及文末本次增量；以下旧采用/暂存/pending措辞与计数仅为保留沿革。根pair未修改。'
count_labels = {'助手直接原证明：指定全文或指定段':'ids_with_helper_direct_original_proof_reading', '实际原review/response已读：含指定段':'ids_with_actual_original_review_read_full_or_partial', '只确认读过ACCEPTANCE sidecar':'ids_with_acceptance_sidecar_only', '未确认原review正文：含sidecar/report-only':'ids_with_no_confirmed_original_review_read'}
for i,line in enumerate(lines):
    if line.startswith('**不能说 C001'):
        lines[i] = '**不能说 C001—C151 的全部结果都已了解。** 本次逐151行重算：具体模块54、助手原证明指定范围36、实际原审正文33、未知97；main原承重证明仍1个指定模块，整C完备理解确认0。任一reader原proof/criterion并集仍36，工人仍7。'
    if line.startswith('watch累计计时'):
        lines[i] = 'watch累计计时沿既有运维回执。本次仅两张完成卡、其准确manifest/binding及新基线，属于阅读账本维护；无数学重证。'
    cells = line.split(' | ')
    if len(cells) == 4 and cells[0].startswith('| ') and cells[0][2:] in count_labels:
        cells[2] = str(NC[count_labels[cells[0][2:]]])+' |'
        # Three-column tables split to 3 cells because final separator has no trailing space.
    for label,key in count_labels.items():
        if line.startswith('| '+label+' |'):
            parts = line.split('|'); parts[-2] = ' '+str(NC[key])+' '; lines[i] = '|'.join(parts)
    if line.startswith('## 接续原则'):
        break
for i,line in enumerate(lines):
    if line.startswith('## 接续原则'):
        break
    match = re.match(r'^\| (C\d{3}) \|', line)
    if not match or match[1] not in CHANGED:
        continue
    c = match[1]; cells = line.split(' | '); assert len(cells) == 8
    if c == 'C140':
        cells[1] += '；sub58新增c718931候选S/P/D/domain与fd8d23e原review精确身份；旧来源不替换'
    cells[2] += '；本次main只读完成卡[MAIN_C140_FINAL59]，原件信用不增'
    cells[3] += '；c140_final59：'+'；'.join(x['reader']+'：'+x['detail'] for x in RECORDS if x['continuation']==c)
    if c == 'C140':
        cells[4] = '旧sub56仅ACCEPTANCE sidecar（旧对象完整保留）；新增sub58完整ACTUAL_RESPONSE/native verification及五绑定，原run20261015T114133Z_bedc304362fe，correct/0/0，完整T_pro范围不变；raw prompt未独立恢复，私有完整log未导出'
    elif c == 'C137':
        cells[4] += '；新增sub59原actual与三绑定全文，仍同一packet002/run/correct范围'
    else:
        cells[4] += '；final59仅复用本人已读原审，本轮无新增原审重读'
    cells[5] += '；'+USES[c]
    cells[6] = LIMITS[c]
    keys = ['C140READ_FINAL59','C140DELTA_FINAL59','C140MANIFEST_FINAL59','C140CHECK_FINAL59'] if c=='C140' else ['FINAL59READ','FINAL59BIND','FINAL59SOURCES']
    cells[7] = cells[7].removesuffix(' |')+'；'+' '.join('['+k+']' for k in keys)+' [MAIN_C140_FINAL59] |'
    lines[i] = ' | '.join(cells)
MD = '\n'.join(lines)+'\n'
TABLE = '''| C／读者 | 本次准确处理 | 信用边界 |
|---|---|---|
| C140／sub58 | S46；P1–6、153–158、216–249、359–374、424–618、731–862；完整Lemmas5.1–5.2在465–591；D169/domain65；actual/native review、五绑定及列明配套全文 | 原请求按卡中选择范围；不记整P或整C；sub56仍sidecar-only，b12旧null不补填 |
| C137／sub59 | 新读S171、P1–155与306–341、完整actual及REQUEST/NATIVE_RETURN/FINAL_PACKET | P156–305/342–647、完整request/D不新增；新a22/FC P不转为历史信用 |
| C043／sub59 | 本人既有phase031 S20/P180/review250、verification/BIND/resp1恒等复用；本轮重读S | 原P/原审无新增；保持原A–C范围，当前只用B |
| C139／sub59 | 本人既有S16/P1–249/actual与REQUEST/RESPONSE/FINAL_PACKET恒等复用 | 不扩到P250–359或完整request/C138/C059；绑定名不与别人的NATIVE_RETURN混同 |
'''
MD += '\n## C140与final sub59本次完成增量（待main采用）\n\n'+TABLE
MD += '\n输入冻结于'+NOW+'；22个文件只含准确新基线、采用回执、任务、两张完成卡与必要delta/manifest/bindings。四个既有C变更，147行及97未知行完全相同；两条新历史阅读回执、两条本人恒等复用回执。main只增加卡阅读。\n'
MD += '\n24项计数逐151行重算：助手原proof 35→36、实际原review 32→33，均仅新增C140；sidecar-only 2→1、未确认原review正文119→118。具体模块54、未知97、工人7、任一reader并集36、main原proof1及整C确认0均不变。\n'
MD += '\nC140原correct完整T_pro范围保留。原run20261015T114133Z_bedc304362fe，请求hash `'+req140['request_sha256']+'`；c718931候选和fd8d23e原审身份分别登记。原prompt仅有Windows换行转换匹配的历史记录；raw bytes未独立恢复、完整私有verifier log未导出、backend UNKNOWN不变。新精确来源属于sub58；b12较旧未知字段与sub56 sidecar个人范围不被覆盖。\n'
MD += '\nsub59新a22完整阅读、primary文献与f0504 statement不自动增加其他C原proof信用；两位助手后续N任务未计入。此为行政记录维护，不是数学进展、历史有效性重分类或新gate。\n'
MD += '\n| 新证据键 | 完成记录／准确身份 | SHA256 |\n|---|---|---|\n'
for key,(path,_,_,_) in CAT.items():
    MD += '| '+key+' | ['+path+']('+str(ROOT/path)+') | `'+M['inputs'][path]['sha256']+'` |\n'
MD += '\n'+''.join('['+key+']: '+str(ROOT/path)+'\n' for key,(path,_,_,_) in CAT.items())
MD += '\n本暂存完整JSON/Markdown、[DIFF.md](DIFF.md)、[VALIDATION.json](VALIDATION.json)、[READING_ADDITIONS.json](READING_ADDITIONS.json)、[SOURCE_INDEX.json](SOURCE_INDEX.json)、INPUT_MANIFEST及散列文件在同目录；采用前核对BASE_SHA256SUMS，根已变则只合并本次明确增量。\n'

dump(PAIR[0],J)
(OUT/PAIR[1]).write_text(MD)
dump('READING_ADDITIONS.json',{'status':'Documented reading only, not a mathematical verdict', 'new_historical_reading_receipts':2, 'personal_reuse_receipts':2, 'records':RECORDS})
dump('SOURCE_INDEX.json',{'execution_backend':'PHAROS', 'scope':'Exact source identities/ranges from completed records; historical proof contents not reread here.',
    'C140_new_precise_identities':SOURCES140, 'C140_old_source_identity_preserved':BR['C140']['source_identity'],
    'C140_old_b12_unknown_reference_preserved':BR['C140']['worker_reading'],
    'C140_original_review_version':rv['original_version_binding'], 'C137_sub59_personal_sources':scope137,
    'C043_sub59_reused_personal_sources':prior59('C043')['precise_source_ranges'],
    'C139_sub59_reused_personal_sources':prior59('C139')['precise_source_ranges'],
    'inherited_older_nulls_not_filled':True})
for name in PAIR:
    (OUT/(name+'.diff')).write_text(''.join(difflib.unified_diff((INPUT/name).read_text().splitlines(keepends=True),(OUT/name).read_text().splitlines(keepends=True),fromfile='adopted_after1930/'+name,tofile='staged_c140_final59/'+name,n=2)))


def mdrows(text):
    return {m[1]:m[0] for m in re.finditer(r'^\| (C\d{3}) \|.*$',text.split('## 接续原则')[0],re.M)}


BM, NM = mdrows(MD0), mdrows(MD)
unknown = BS['ids_without_specific_module_read_record']
live = {p:sha((ROOT/p).read_bytes())==m['sha256'] for p,m in M['inputs'].items()}
source_checks = {s['restored_copy']:sha((ROOT/s['restored_copy']).read_bytes())==s['sha256'] for s in SOURCES140}
blob_checks = {s['restored_copy']:hashlib.sha1(b'blob '+str(s['bytes']).encode()+b'\0'+(ROOT/s['restored_copy']).read_bytes()).hexdigest()==s['git_blob_sha1'] for s in SOURCES140}
reqfiles = {f['file']:f for f in req140['files']}
finfiles = {f['file']:f for f in fin140['files']}
req137 = read(S59+'historical/C137_REQUEST_BINDING.json')
fin137 = read(S59+'historical/C137_FINAL_PACKET_BINDING.json')
ret137 = read(S59+'historical/C137_NATIVE_RETURN_BINDING.json')
actual_changed = [c for c in BR if BR[c]!=R[c]]
expected_changed_categories = {'ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial','ids_with_acceptance_sidecar_only','ids_with_no_confirmed_original_review_read'}
checks = {
    'base_is_exact_current_adopted_after1930':BASE['main_adoption_after1930']==ADOPTION,
    'all_151_ids_unique_ordered_complete':list(R)==[f'C{i:03}' for i in range(1,152)],
    'only_four_documented_rows_changed':actual_changed==CHANGED,
    'all_147_untouched_json_rows_identical':all(BR[c]==R[c] for c in BR if c not in CHANGED),
    'all_147_untouched_markdown_rows_identical':all(BM[c]==NM[c] for c in BM if c not in CHANGED),
    'markdown_same_151_unique_main_rows':list(BM)==list(NM)==list(R),
    'all_97_unknown_rows_identical':len(unknown)==97 and all(BR[c]==R[c] and BM[c]==NM[c] for c in unknown),
    'all_old_reader_records_preserved_exactly':all(R[c].get(k,[])[:len(BR[c].get(k,[]))]==BR[c].get(k,[]) for c in BR for k in ['helper_reading','worker_reading']),
    'all_workers_unchanged_including_C140_b12_nulls':all(R[c].get('worker_reading')==BR[c].get('worker_reading') for c in BR),
    'all_old_source_entries_and_candidate_hints_exact':all(R[c]['source_identity']['sources'][:len(BR[c]['source_identity']['sources'])]==BR[c]['source_identity']['sources'] and R[c]['source_identity'].get('candidate_hint')==BR[c]['source_identity'].get('candidate_hint') for c in BR),
    'only_C140_source_identity_object_changed':all(BR[c]['source_identity']==R[c]['source_identity'] for c in BR if c!='C140'),
    'only_C140_helper_proof_flag_changed':[(c,k) for c in BR for k in BR[c]['coverage_flags'] if BR[c]['coverage_flags'][k]!=R[c]['coverage_flags'][k]]==[('C140','helper_direct_original_proof')],
    'main_all_original_and_summary_fields_unchanged':all(BR[c]['main_reading'][k]==R[c]['main_reading'][k] for c in BR for k in ['summary','original_statement','original_load_bearing_proof','original_erratum']),
    'main_no_original_review_credit_added':all(('main' in BR[c]['original_review']['readers'])==('main' in R[c]['original_review']['readers']) for c in BR),
    'only_C140_original_review_category_changed':[c for c in BR if BR[c]['original_review']['status']!=R[c]['original_review']['status']]==['C140'],
    'C043_C139_original_review_objects_identical':all(BR[c]['original_review']==R[c]['original_review'] for c in ['C043','C139']),
    'C140_old_sidecar_object_and_reader_scope_preserved':R['C140']['prior_original_review_c140_final59']==BR['C140']['original_review'] and rv['actual_review_readers']==['sub58'] and rv['acceptance_sidecar_only_readers']==['sub56'],
    'all_old_review_readers_and_evidence_retained':all(R[c]['original_review']['readers'][:len(BR[c]['original_review']['readers'])]==BR[c]['original_review']['readers'] and R[c]['original_review']['evidence'][:len(BR[c]['original_review']['evidence'])]==BR[c]['original_review']['evidence'] for c in BR),
    'all_old_evidence_catalog_preserved':all(J['evidence_catalog'][k]==v for k,v in BASE['evidence_catalog'].items()),
    'all_old_adoptions_and_provenance_preserved':all(J[k]==BASE[k] for k in ['main_adoption_after1930','main_adoption_1930','staging_provenance','staging_provenance_after1930','main_publication_provenance','update_provenance','count_reconciliation','supplementary_reader_counts_1930','supplementary_reader_counts_after1930']),
    'C095_main_original_module_unchanged':R['C095']==BR['C095'],
    'all_24_counts_and_exact_id_sets_recomputed':len(NC)==24 and J['count_rows']==count_sets(J['rows']),
    'exact_four_count_category_changes_only':{k for k in NC if NC[k]!=BC[k]}==expected_changed_categories,
    'C140_only_new_helper_proof_and_actual_review_ID':all(CD[k]['added_ids']==['C140'] and CD[k]['removed_ids']==[] for k in ['ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial']),
    'C140_only_removed_sidecar_and_unread_review_ID':all(CD[k]['removed_ids']==['C140'] and CD[k]['added_ids']==[] for k in ['ids_with_acceptance_sidecar_only','ids_with_no_confirmed_original_review_read']),
    'supplemental_worker_and_any_reader_sets_unchanged':SUP['before']==SUP['after'],
    'two_new_original_and_two_personal_reuse_receipts':sum(x['new_original_proof_reading_credit'] for x in RECORDS)==2 and sum(x['personal_identity_reuse_only'] for x in RECORDS)==2,
    'C043_C139_reuse_same_person_unchanged_P_ranges':all(next(x for x in RECORDS if x['continuation']==c)['precise_source_ranges']['original_proof']==prior59(c)['precise_source_ranges']['original_proof'] for c in ['C043','C139']),
    'C137_exact_new_personal_proof_ranges':scope137['original_proof']['ranges']==[[1,155],[306,341]],
    'C140_carrying_ranges_and_source_identity_match_delta':scope140['original_proof']['sha256']==DELTA['proof_sha256'] and scope140['original_proof']['ranges']==DELTA['proof_read_ranges'] and scope140['carrying_lemma_ranges']==[[465,591]],
    'C140_all_16_existing_source_copies_sha256_match':all(source_checks.values()),
    'C140_all_16_existing_source_copy_git_blobs_match_manifest':all(blob_checks.values()),
    'C140_four_request_final_file_bindings_match_manifest':all(reqfiles[n]['sha256']==finfiles[n]['sha256']==finfiles[n]['current_sha256']==T140[n]['sha256'] and finfiles[n]['unchanged'] for n in ['STATEMENT.md','PROOF.md','DEPENDENCIES.md','DOMAIN_AND_ENDS.md']),
    'C140_request_response_native_run_hash_chain_exact':req140['request_sha256']==native_req140['request_sha256']==resp140['request_sha256']==T140['review_001/REQUEST.json']['sha256'] and native_req140['native_run_id']==ret140['native_run_id']==DELTA['original_review']['run'] and resp140['response_sha256']==ret140['api_response_sha256']==T140['review_001/ACTUAL_RESPONSE.json']['sha256'] and ret140['native_verification_sha256']==T140['review_001/NATIVE_VERIFICATION.json']['sha256'],
    'C140_prompt_and_private_log_limits_preserved':native_req140['native_prompt_exact_match_after_windows_newline_translation'] and not native_req140['native_prompt_exact_logical_bytes'] and not native_req140['full_log_exported'] and native_req140['backend_identity']=='UNKNOWN' and rv['original_version_binding']['historical_prompt_binding']['native_prompt_raw_not_independently_restored'],
    'C140_blueprint_only_bound_alias_not_new_prose_read':blue140['sha256']==T140['PROOF.md']['sha256'] and not scope140['blueprint_alias_prose_separately_read'],
    'C137_three_bindings_equal_final_manifest':all(x['sha256']==A22HASH[x['source_manifest_entry']] for x in scope137['original_bindings']),
    'C137_S_P_review_equal_final_manifest':scope137['original_statement']['sha256']==A22HASH['sources/C137/STATEMENT_PACKET_002.md'] and scope137['original_proof']['sha256']==A22HASH['sources/FC_author/sources/C137_PROOF_PACKET_002.md'] and scope137['original_reviews'][0]['sha256']==A22HASH['sources/FC_author/sources/C137_ACTUAL_RESPONSE.json'],
    'C137_original_run_and_version_binding_preserved':ret137['native_run_id']==scope137['run'] and ret137['api_response_sha256']==scope137['original_reviews'][0]['sha256'] and all(x['unchanged'] and x['original_sha256']==x['current_sha256'] for x in fin137['files']) and req137['files'][0]['sha256']==scope137['original_statement']['sha256'] and req137['files'][1]['sha256']==scope137['original_proof']['sha256'],
    'completed_final59_manifest_matches_own_review_binding':M['inputs'][S59+'a22/SHA256SUMS']['sha256']==FINAL59['manifest']['sha256'],
    'all_22_frozen_input_hashes_match':len(M['inputs'])==22 and all(sha((INPUT/p).read_bytes())==v['sha256'] for p,v in M['inputs'].items()),
    'all_live_input_hashes_still_match':all(live.values()),
    'root_pair_unchanged':all(live[p] for p in PAIR),
    'both_staged_pair_documents_parse_read_back':json.loads((OUT/PAIR[0]).read_text())==J and (OUT/PAIR[1]).read_text()==MD,
}
root_pair = {p:{'base_sha256':M['inputs'][p]['sha256'],'current_root_sha256':sha((ROOT/p).read_bytes()),'staged_sha256':sha((OUT/p).read_bytes())} for p in PAIR}
dump('VALIDATION.json',{'status':'PASS' if all(checks.values()) else 'FAILED', 'scope':'Administrative text/hash/identity/count checks, not mathematical verification.',
    'frozen_at_utc':NOW, 'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'checks':checks, 'changed_ids':actual_changed, 'unchanged_row_count':151-len(actual_changed),
    'unchanged_unknown_ids':unknown, 'category_deltas':CD, 'before_count_rows':BS, 'after_count_rows':NS,
    'supplementary_counts':SUP, 'root_pair':root_pair, 'live_input_checks':live,
    'C140_source_sha256_checks':source_checks, 'C140_source_git_blob_checks':blob_checks,
    'new_actor_C_pairs':[{'reader':'sub58','continuation':'C140'},{'reader':'sub59','continuation':'C137'}],
    'retained_unknowns':['C140 b12 null ranges/path/commit/hash and no original-review reading','main historical original S/P/review fields','C137 unlisted original P/request/D; older alias hashes remain null','C139 b12, old sub58 P167, whole request and separate C138/C059','C140 raw prompt bytes/private log/backend and whole original P/whole C']})
DIFF = '# C140与final sub59：仅完成历史阅读增量（暂存）\n\n'
DIFF += '根pair未改；准确基线为main于'+ADOPTION['adopted_at_utc']+'采用的after1930版本。只改C043/C137/C139/C140四行，其余147行及97未知行完全相同；没有新C编号。两条新历史阅读回执、两条本人恒等复用回执，不重复记新a22 P为历史原proof。\n\n'+TABLE
DIFF += '\n| 计数类别 | 旧基线 | 新暂存 | 变化ID |\n|---|---:|---:|---|\n'
for key,label in [('ids_with_specific_module_read_record','具体模块'),('ids_with_helper_direct_original_proof_reading','助手原proof'),('ids_with_actual_original_review_read_full_or_partial','实际原review'),('ids_with_acceptance_sidecar_only','sidecar-only'),('ids_with_no_confirmed_original_review_read','未确认原review正文'),('ids_without_specific_module_read_record','未知'),('ids_with_main_original_load_bearing_proof_confirmed','main原proof'),('whole_continuation_understanding_confirmed','整C确认')]:
    DIFF += '| '+label+' | '+str(BC[key])+' | '+str(NC[key])+' | '+(', '.join(CD[key]['added_ids']+CD[key]['removed_ids']) or '无')+' |\n'
DIFF += '\n全部24项及逐ID集合独立重算；工人原proof/criterion仍7、任一reader并集仍36。C140此前已有b12工人原proof，因此助手新读不使并集再加1。main原S/P/review不变；C043/C139原审对象完全不变。\n'
DIFF += '\nC140新增准确candidate commit c7189317c2cfe897a3077d80c41489dd2d02114f、original-review commit fd8d23eb97c6070b1a60b23fe233238d9f388389；run20261015T114133Z_bedc304362fe，完整原T_pro correct/0/0范围保留。旧c4833来源、sub56 sidecar范围与b12未知字段逐项保留。原prompt raw bytes未独立恢复，完整私有log未导出，backend UNKNOWN；不以新精确记录回填别人的旧未知。\n'
DIFF += '\n22个冻结输入；16个已存在C140源副本的SHA256/Git blob及请求/响应/版本链作行政核对，未阅读新历史数学正文。原审的原verifier所读C048/C139长证明不转给sub58/main；sub59后续N任务和新稿全文不增加历史信用。无root/Goal/GM/fact/actor/gate/model/account修改或数学重证。\n'
DIFF += '\n| 文件 | 旧基线SHA256 | 新暂存SHA256 |\n|---|---|---|\n'
for p,v in root_pair.items():
    DIFF += '| '+p+' | `'+v['base_sha256']+'` | `'+v['staged_sha256']+'` |\n'
DIFF += '\n采用前用BASE_SHA256SUMS再次核对当前根pair；若根已变，只合并明确增量。完整准确source/range/actor见[READING_ADDITIONS.json](READING_ADDITIONS.json)及[SOURCE_INDEX.json](SOURCE_INDEX.json)，151行不变量/计数/并发检查见[VALIDATION.json](VALIDATION.json)。此为账本维护，不是数学进展。\n'
(OUT/'DIFF.md').write_text(DIFF)
(OUT/'BASE_SHA256SUMS').write_text(''.join(M['inputs'][p]['sha256']+'  '+p+'\n' for p in PAIR))
(OUT/'INPUT_SHA256SUMS').write_text(''.join(v['sha256']+'  inputs/'+p+'\n' for p,v in M['inputs'].items()))
(OUT/'PAIR_SHA256SUMS').write_text(''.join(root_pair[p]['staged_sha256']+'  '+p+'\n' for p in PAIR))
(OUT/'SHA256SUMS').write_text(''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='SHA256SUMS'))
print(json.dumps({'status':'PASS' if all(checks.values()) else 'FAILED','check_count':len(checks),'failed':[k for k,v in checks.items() if not v], 'changed_ids':actual_changed,'changed_counts':{k:v for k,v in CD.items() if v['before']!=v['after']}, 'root_pair':root_pair},ensure_ascii=False,indent=2))
assert all(checks.values()), [k for k,v in checks.items() if not v]
