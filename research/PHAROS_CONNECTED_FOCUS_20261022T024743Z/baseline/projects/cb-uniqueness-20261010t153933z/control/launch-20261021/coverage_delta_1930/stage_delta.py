"""Administrative document reconciliation only; never opens historical proofs.

Reads only the frozen inputs in this directory, and writes only here.
The live main-owned root pair is hashed, never written.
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
MANIFEST = json.loads((OUT / 'INPUT_MANIFEST.json').read_text())
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
CUTOFF = MANIFEST['captured_at_utc']
BASE = json.loads((INPUT / 'C001_C151_READ_COVERAGE.json').read_text())
J = copy.deepcopy(BASE)
BR = {r['continuation']: r for r in BASE['rows']}
R = {r['continuation']: r for r in J['rows']}
CHANGED = ['C043', 'C046', 'C095', 'C137', 'C139', 'C140', 'C142']


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(path, value):
    (OUT / path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def ev(key, locator, purpose='reading_record'):
    return {'key': key, 'locator': locator, 'purpose': purpose}


def source(c, suffix):
    candidates = [s for s in BR[c]['source_identity']['sources'] if s.get('path', '').endswith(suffix)]
    assert candidates, (c, suffix)
    s = max(candidates, key=lambda x: bool(x.get('sha256')))
    return {k: copy.deepcopy(s[k]) for k in ['commit', 'path', 'sha256', 'git_blob'] if k in s}


def read_source(c, suffix, scope, ranges=None):
    s = source(c, suffix)
    s.update(scope=scope, ranges=ranges,
             identity_basis='固定根账本已有身份；本行政任务未打开或重新散列历史原件。')
    return s


def helper(c, reader, level, detail, key, locator, **extra):
    R[c]['helper_reading'].append(dict(reader=reader, reader_role='helper', level=level,
                                     detail=detail, evidence=[ev(key, locator)], **extra))


def worker(c, reader, round_, level, detail, key, locator, **extra):
    R[c].setdefault('worker_reading', []).append(dict(reader=reader, reader_role='worker',
        round=round_, level=level, detail=detail, evidence=[ev(key, locator)], **extra))


def review(c, readers, detail, key, locator):
    dest = R[c]['original_review']
    for reader in readers:
        if reader not in dest['readers']:
            dest['readers'].append(reader)
    dest['detail'] += '；1930增补：' + detail
    dest['evidence'].append(ev(key, locator))


CAT = {
    'NF1930': ('control/launch-20261021/N_ANALYTIC_REFERENCE_FRONTIER.md', 'sub58', 'helper',
        'L135–140：C139 S1–16/P1–166、168–249及actual全文；C137 P205–253/306–341；C142 T1–51/126–151及扩展S1–32。C043/R019仅卡复用。'),
    'CZ1930': ('literature/notes/N_complex_hypersurface_stability_sources_20261021.md', 'sub56', 'helper',
        'L165：C139 P24–166及actual全文；只登记明确的历史重读，不把公共来源或本卡新应用记为历史证明。'),
    'NI1930': ('control/launch-20261021/N_INTEGRATED_CONSUMER_INDEPENDENT_REVIEW.md', 'sub57', 'helper',
        'L35–45：C142 criterion全151行及四原review/binding JSON；L111：R019 proof map/2012–2028与R020全81行。C139/C140长证明未重开。'),
    'XG1930': ('control/launch-20261021/X_GEOMETRIC_CONSUMER_INDEPENDENT_REVIEW.md', 'sub57', 'helper',
        'L98–105：已读C046局部范围复用；无新C137/C070/R019整稿原读。不以当前X新P988全文或native getter增加历史阅读。'),
    'B11READ1930': ('worker_report/stage11b/20261021T184059Z.md', 'stage11b', 'worker',
        'round11 L43–51：明确原C046完整S/P、actual response和root review；S/P/response blob逐项给出。'),
    'A20READ1930': ('worker_report/stage11a/20261021T185818Z.md', 'stage11a', 'worker',
        'round20 L138–142：原C142完整criterion及四原review/binding全文；复制b8或完整新P1430不授予其它历史原件信用。'),
    'A21READ1930': ('worker_report/stage11a/20261021T192448Z.md', 'stage11a', 'worker',
        'round21 L107–120：C137 P71–155、306–341及review002 actual全文；C139 P1–66及review001 actual全文，实际只用P1。'),
    'B12READ1930': ('worker_report/stage11b/20261021T192405Z.md', 'stage11b', 'worker',
        'round12 L108–115：原C142完整criterion、四review/binding与依赖账；C140 Lemmas5.1–5.2/径向域、C139 §§2.2/2.5指定承重段。L6/73–75：f0504及旧机制用途。'),
    'MAIN1930': ('tasks/launch-20261021/helper_coverage_delta_1930.md', 'main', 'main',
        'L5–7：main已全文读命名完成advice cards及完成native statements/terminal；未亲读完整FC P642或a20 P1430。不是历史原件读取授权转移。'),
}
for key, (path, reader, role, scope) in CAT.items():
    assert key not in J['evidence_catalog']
    J['evidence_catalog'][key] = {
        'path': path, 'sha256': MANIFEST['inputs'][path]['sha256'],
        'reader': reader, 'reader_role': role, 'scope': scope,
        'administrative_reading': 'sub55本有界行政任务已读完成公开证据；没有阅读其背后的历史原件。',
        'main_reading_basis': ('MAIN1930明确确认命名advice card全文；仅卡阅读。'
                               if key in ['NF1930', 'CZ1930', 'NI1930', 'XG1930']
                               else '本任务未授予main对该报告所含历史原S/P/review的个人阅读信用。'),
    }

# The root's existing source identity objects and all narrower old records remain untouched.
helper('C137', 'sub58', 'original_proof_selected_sections',
       'NF1930再次明确原P205–253、306–341；与CAPSHAPE同一已记录范围，是新报告中的复读回执，不增加累计范围。未新读原审或基础Lemma1–2全文。',
       'NF1930', 'L137',
       precise_source_ranges={'original_proof': read_source('C137', '/PROOF_PACKET_002.md', 'selected', [[205,253],[306,341]]),
                              'original_review_read_this_review': False},
       cumulative_range_increase=False)
worker('C137', 'stage11a', 21, 'original_selected_proof_and_actual_review',
       'FC作者报告明确原P71–155和306–341、原review002 ACTUAL_RESPONSE全文。只消费固定完整逆、全模出射表示、原载荷及Hankel恒等式；不消费旧双壁证书。',
       'A21READ1930', 'L107–112',
       original_proof=read_source('C137', '/PROOF_PACKET_002.md', 'selected', [[71,155],[306,341]]),
       original_reviews=[read_source('C137', '/review_002/ACTUAL_RESPONSE.json', 'full')],
       original_statement_read_this_round=None,
       still_unconfirmed=['其余原P本轮阅读未确认', '完整S/其它原审JSON/原REQUEST本轮阅读未确认'])
review('C137', ['stage11a'], 'a21独立报告确认原review002 ACTUAL_RESPONSE全文；sub58本轮仍无新原审阅读。',
       'A21READ1930', 'L107–112')

helper('C139', 'sub58', 'original_statement_full_proof_selected_and_review_full',
       'NF1930明确S全16行、P1–166与168–249、原review001 ACTUAL_RESPONSE全文；不是由旧sub60信用推得。P167未明列，P250–359/完整REQUEST/C138/C059未读。',
       'NF1930', 'L135–136',
       precise_source_ranges={
           'original_statement': read_source('C139', '/STATEMENT.md', 'full', [[1,16]]),
           'original_proof': read_source('C139', '/PROOF.md', 'selected', [[1,166],[168,249]]),
           'original_reviews': [read_source('C139', '/review_001/ACTUAL_RESPONSE.json', 'full')]},
       original_proof_hash_basis='NF1930从所读原返回及既有绑定卡引用；未另算hash。')
helper('C139', 'sub56', 'original_selected_proof_and_actual_review',
       'CZ1930精读P24–166及原review001 ACTUAL_RESPONSE全文；其余大输出不计为完整重读。旧P1–359个人记录保留，本次不新增完整P范围。',
       'CZ1930', 'L165',
       precise_source_ranges={'original_proof': read_source('C139', '/PROOF.md', 'selected', [[24,166]]),
           'original_reviews': [read_source('C139', '/review_001/ACTUAL_RESPONSE.json', 'full')]})
worker('C139', 'stage11a', 21, 'original_selected_proof_and_actual_review',
       '明确原P1–66和review001 ACTUAL_RESPONSE全文；只用P1精确全模球延拓，未用P2或竞争体唯一性。旧a16 P1–166信用单独保留。',
       'A21READ1930', 'L114–120',
       original_proof=read_source('C139', '/PROOF.md', 'selected', [[1,66]]),
       original_reviews=[read_source('C139', '/review_001/ACTUAL_RESPONSE.json', 'full')],
       original_statement_read_this_round=None)
worker('C139', 'stage11b', 12, 'original_proof_selected_sections',
       'B12READ1930明确新读C139 §§2.2、2.5。报告称固定hash已核，但未给此轮精确行号或散列值；不凭其附录/全源身份核对扩充到长P全文，也不借C142原审转授C139原审。',
       'B12READ1930', 'L108–115',
       original_proof={'source_identity_reference': source('C139','/PROOF.md'),
           'sections': ['2.2','2.5'], 'ranges': None,
           'new_report_proof_sha256': None,
           'identity_boundary': '既有源身份与本报告已核hash声明分开；不新增本行政轮原件核验。'},
       original_review_read_this_round=None,
       original_statement_read_this_round=None)
review('C139', ['sub58','stage11a'], 'sub58 NF1930、sub56 CZ1930及a21均明确实际原review001全文；b12只明确指定证明段，不授予其本轮C139原审信用。',
       'NF1930', 'L135–136')
R['C139']['original_review']['evidence'].extend([ev('CZ1930','L165'),ev('A21READ1930','L114–120')])

helper('C142', 'sub58', 'original_criterion_selected_and_statement_full',
       'NF1930本轮只读T1–51、126–151与扩展S全32行；此前C142WEAK已全读T151及原审，旧记录保留，本轮未新增原审或长主proof读取。',
       'NF1930', 'L138–139',
       precise_source_ranges={
           'original_criterion': read_source('C142','/TRANSFERABLE_CRITERION.md','selected',[[1,51],[126,151]]),
           'original_statement': {
               'commit':'f4788f132341cad3e94de5e98ab789add29b72bb',
               'path':'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/extension_candidate_001/files/math/extension/STATEMENT.md',
               'sha256':'8321c2c941ce7d7d640d1c7ff8ce120a578b8cd914b92f61d13adf58cfd65ef5',
               'ranges':[[1,32]], 'scope':'full', 'identity_basis':'NF1930 L138–139明确转录身份，未新实测历史hash。'},
           'original_review_read_this_review': False})


def criterion_details():
    return dict(
        original_criterion=read_source('C142','/TRANSFERABLE_CRITERION.md','full',[[1,151]]),
        original_reviews=[read_source('C142','/extension/review_001/ACTUAL_RESPONSE.json','full'),
                          read_source('C142','/extension/review_001/NATIVE_VERIFICATION.json','full')],
        bindings={'scope':'full', 'files':['FINAL_PACKET_BINDING.json','NATIVE_RETURN_BINDING.json'],
                  'exact_parent_paths':None, 'sha256':None,
                  'identity_boundary':'指定证据未给两绑定父路径/散列，不推测。'},
        historical_review_scope='run20261015T183053Z_461eca6eceb8原扩展审查；不是新桥接受。')


helper('C142', 'sub57', 'original_criterion_and_actual_review_full',
       'NI1930明确原T全151行和ACTUAL_RESPONSE/NATIVE_VERIFICATION/FINAL_PACKET_BINDING/NATIVE_RETURN_BINDING四JSON全文；两actual返回字节不同，分开保存。未重开C139/C140长P或原椭球长主P。',
       'NI1930', 'L35–45', **criterion_details())
a20details=criterion_details()
a20details['bindings']['files_explicit_in_this_report']=False
a20details['bindings']['file_name_basis']='A20READ1930只称四review/binding；具体名称沿同包NI1930，本轮不凭名称补父路径。'
worker('C142', 'stage11a', 20, 'original_criterion_and_actual_review_full',
       'A20READ1930明确从固定f4788f1恢复并读原完整criterion及四review/binding。没有以新P1430或b8嵌入推得原C139/C140长P阅读。',
       'A20READ1930', 'L138–142', **a20details)
b12details=criterion_details()
b12details['bindings']['files_explicit_in_this_report']=False
b12details['bindings']['file_name_basis']='B12READ1930只称四review/binding；名称沿同包NI1930，不补未知父路径。'
b12details['original_dependency_ledger']={'scope':'full','exact_path':None,'sha256':None,
    'boundary':'B12READ1930 L111只明确完整dependency ledger；未暴露其精确路径或hash。'}
worker('C142', 'stage11b', 12, 'original_criterion_and_actual_review_full',
       'B12READ1930独立恢复并读完整原criterion及四review/binding，与作者保存字节相同；另读完整依赖账。新f0504接受仅记实际用途，不能产生额外历史阅读。',
       'B12READ1930', 'L108–115', **b12details)
review('C142', ['sub57','stage11b'], '新增sub57、a20、b12各自完整原扩展criterion及四review/binding回执；sub58 NF1930本轮没有新原审。长主P不增加。',
       'NI1930', 'L35–45')
R['C142']['original_review']['evidence'].extend([ev('A20READ1930','L138–142'),ev('B12READ1930','L108–115')])

worker('C046', 'stage11b', 11, 'original_statement_proof_full_and_actual_review',
       'B11READ1930明确“complete original S/P, actual response and root review”；所列三Git blob与根记录相同。全文P信用来自明确阅读声明，非appendix复制或860接受。',
       'B11READ1930', 'L43–51',
       original_statement=read_source('C046','/native_phase_035/S.md','full',[[1,30]]),
       original_proof=read_source('C046','/native_phase_035/P.md','full named proof',[[1,416]]),
       original_reviews=[read_source('C046','/native_phase_035/resp1_body.json','full'),
                         read_source('C046','/20260917T170524Z_e73f5c11d6f8/RESULT.md','full',[[1,66]])],
       line_extent_basis='本轮明确全读；S30/P416/rootreview66的文件总行数沿固定根账本，三blob由本报告独立列出。',
       still_unconfirmed=['原17条子审全文','其它phase/整C成果','证书执行：明确未运行'])
review('C046', ['stage11b'], 'b11明确complete original S/P、actual与rootreview；sub57 XG1930只是复用旧P1–210，不获本轮P211–416或完整历史附录信用。',
       'B11READ1930', 'L43–51')

helper('C095', 'sub57', 'original_proof_selected_sections_and_erratum_full',
       'NI1930实际R019开头proof map（行界未报）及2012–2028，R020勘误全81行。首次截断显示不计整R019；本轮没有重审Modules I–V或原fresh/修订review。旧证书/径向段阅读原样保留。',
       'NI1930', 'L111',
       precise_source_ranges={
           'original_proof': dict(read_source('C095','/CORRECTED_PROOF_MINIMAL.md','selected',[[2012,2028]]),
                                  additional_scope='opening proof map', additional_scope_ranges=None,
                                  local_copy='materials/history-preservation-20261021/by-id/R019.md'),
           'original_erratum': dict(read_source('C095','/ERRATUM_1364.md','full',[[1,81]]),
                                    local_copy='materials/history-preservation-20261021/by-id/R020.md'),
           'original_review_read_this_review':None})

worker('C140', 'stage11b', 12, 'original_proof_selected_sections',
       'B12READ1930明确新读C140 Lemmas5.1–5.2及径向域定义；不是从附录或hash全匹配推得的阅读。报告未暴露精确行段、原P完整路径/commit/hash，保留未知；未给原审新阅读证据。',
       'B12READ1930', 'L111–115',
       original_proof={'scope':'selected carrying sections',
           'sections':['Lemmas 5.1–5.2','radial-domain definition'], 'ranges':None,
           'path':None,'commit':None,'sha256':None,
           'binding_note':'报告声明固定C140源hash已核；本限定证据未列值。根C140原S/sidecar身份原样保留，不猜原P所属archive。'},
       original_statement_read_this_round=None, original_review_read_this_round=None,
       still_unconfirmed=['完整原P','原review正文','此轮精确行界/原P路径及hash'])

USES = {
 'C043': '1930当前用途：NI1930/B12READ1930明确f0504a2b98a31670的原振幅mass/mask/全梯度/完整组件链继承phase031/032；NF1930 L101仅建议在未来FC及共同因子/可达壁消费者均付清后，接phase031(B)小绝对容量出口。没有新C043原件阅读或普适未知内预算。',
 'C046': '1930当前用途：b11实际完成8608529be8cf69c6，原S(A)及有限边界消失阶供一场双迹局部观察；XG1930的新完整几何消费者读卡仍为ADVICE_ONLY。本账不把新候选或旧原审混作同一接受。',
 'C095': '1930当前用途：NI1930/XG1930保留C093–C095完整双壁逆、局部实际照射、联合紧尾/度数自洽的正面机制及有限分离材料基准；完整同原p、共同远材料及所有源不删。它们用于当前f0504/X消费者范围反检验，不重开物理构造，不把非CB反例称为CB反例。',
 'C137': '1930当前用途：固定单体完整出射逆、原p载荷和一阶弱形式拉回用于f0504正向部分及FC作者候选db2094ecc18027c5；XG1930也保留此归属。旧C4双壁全源定理没有整体降为C1；没有从已知外体取得未知内体预算。',
 'C139': '1930当前用途：f0504的球W入口通过788781精确P1/P2消费；a21 FC只进口P1精确球延拓。CZ1930用P1/P2定位除壁因子重数与轴上纤维的下游接口，属ADVICE_ONLY应用；没有自动支付三复变量稳定消费者或一般解析outer。',
 'C140': '1930当前用途：b12在f0504完整C142条件应用中直接新读compact-cut的Lemmas5.1–5.2与径向域；其余长P仅做身份取得，不算读完。sub57只读准则所载完整调用命题，明确未重开这些长证明。',
 'C142': '1930当前用途：f0504整包按原C0–C4及明确外部解析输入获得参考W和响应/C1/独立容量应用；原椭球结果及quartic全乘积延拓障碍保留准确范围。NF1930有限tube FC不被混为全Q乘积延拓；新参考证书/自动开性未付。',
}
CARD_MAIN = {
 'C043':['NF1930','NI1930'], 'C046':['XG1930'], 'C095':['NI1930','XG1930'],
 'C137':['NF1930','NI1930','XG1930'], 'C139':['NF1930','CZ1930','NI1930'],
 'C140':['NI1930'], 'C142':['NF1930','NI1930'],
}
ROW_EVIDENCE = {
 'C043':['NF1930','NI1930','B12READ1930'],
 'C046':['B11READ1930','XG1930'], 'C095':['NI1930','XG1930'],
 'C137':['NF1930','A21READ1930','NI1930','XG1930','B12READ1930'],
 'C139':['NF1930','CZ1930','A21READ1930','B12READ1930'],
 'C140':['B12READ1930','NI1930'],
 'C142':['NF1930','NI1930','A20READ1930','B12READ1930'],
}
for c in CHANGED:
    R[c]['current_use'] += ' ' + USES[c]
    mr = R[c]['main_reading']
    mr['detail'] += '；1930 MAIN1930确认已全文读' + '/'.join(CARD_MAIN[c]) + '完成卡，只追加卡阅读；本人原S/P/review/erratum信用不变。'
    mr['evidence'].extend([ev(k,'MAIN1930确认完成advice card全文；不是原件') for k in CARD_MAIN[c]])
    mr['evidence'].append(ev('MAIN1930','L5–7：卡片与完成native statement/terminal，非原proof'))
    R[c]['evidence'].extend([ev(k,CAT[k][3],'documented_reading_or_current_use') for k in ROW_EVIDENCE[c]])
    R[c]['evidence'].append(ev('MAIN1930','L5–7','main_card_reading_only'))
    R[c]['prior_unread_or_unknown_1930'] = BR[c]['still_unread_or_unknown']

UNREAD = {
 'C043': BR['C043']['still_unread_or_unknown'] + ' 本次仅增用途/读卡，无新个人原件读取。',
 'C046': 'main原S/P/review仍未知；sub58 P88–233、sub57/b10各P1–210、r2b20至234的旧范围保留。b11现明确完整指定P1–416及S/原actual/rootreview；这是worker范围，不转给助手/main。原17条子审/其它phase及整C理解未知，证书未运行。',
 'C095': BR['C095']['still_unread_or_unknown'] + ' sub57本轮仅proof map（精确行界未知）/P2012–2028和R020全81行；没有新原审或ModuleI–V通读。',
 'C137': '固定packet002 P1–647已有集体分段齐备，保持原记录；本次sub58仅复读205–253/306–341且无新原审，a21仅P71–155/306–341及review002 actual全文。main原件未知；其它packet/旧分支/整C理解仍未知。',
 'C139': 'main原S/P/review未知；旧sub56/n18整P与所有较窄读者记录保留。sub58本轮P1–166/168–249及actual全文，P167未明列、P250–359/完整REQUEST/C138/C059未读；sub56本轮仅24–166复读；a21仅1–66且只用P1；b12只§§2.2/2.5，精确行界与本轮新hash值未报、原审读取未知。整C理解未知。',
 'C140': '新增worker b12仅Lemmas5.1–5.2/径向域；精确行号、原P完整路径/commit/hash仍未在指定证据中暴露。原P全文及实际原review正文未知，main/helper原P信用不增加；C142后继重建与identity check均不扩充阅读。',
 'C142': '长主proof未列尾部仍不计通读；原C048及C139/C140长证不因新嵌入获得全文信用。sub57/a20/b12本次完整criterion/四review-binding单列；两binding父路径/hash未报，b12 dependency ledger路径/hash未报。sub58本轮仅T1–51/126–151与扩展S32、无新原审；旧T151记录保留。main原件及整C理解未知；f0504是当前用途而不是个人原读证据。',
}
for c in CHANGED:
    R[c]['still_unread_or_unknown'] = UNREAD[c]


def count_sets(rows):
    predicates = {
      'row_count': lambda r: True,
      'indexed_ids_raw': lambda r: r['source_identity'].get('indexed_entries',0)>0,
      'direct_root_index_candidate_ids': lambda r: r['source_identity'].get('direct_root_entries',0)>0,
      'nested_identifier_unresolved_ids': lambda r: r['source_identity']['status']=='unresolved_nested_identifier',
      'no_path_in_scanned_index_ids': lambda r: r['source_identity'].get('indexed_entries',0)==0,
      'ids_with_specific_module_read_record': lambda r:r['coverage_flags']['specific_module_read_record'],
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
    return any(w.get('original_proof') or w.get('original_proof_ranges') or w.get('original_criterion') or
               ('proof' in w.get('level','')) or ('criterion' in w.get('level','')) for w in r.get('worker_reading',[]))


def supplemental(rows):
    worker_ids=[r['continuation'] for r in rows if worker_proof(r)]
    any_ids=[r['continuation'] for r in rows if worker_proof(r) or r['coverage_flags']['helper_direct_original_proof'] or r['coverage_flags']['main_original_proof_confirmed']]
    return {'worker_direct_original_proof_or_criterion':{'count':len(worker_ids),'ids':worker_ids},
            'any_reader_direct_original_proof_or_criterion':{'count':len(any_ids),'ids':any_ids}}


BS = count_sets(BASE['rows'])
NS = count_sets(J['rows'])
BC = {k:len(v) for k,v in BS.items()}
NC = {k:len(v) for k,v in NS.items()}
assert BC == BASE['counts'], (BC, BASE['counts'])
assert BS == BASE['count_rows'], 'base stored ID sets must match independent rederivation'
assert BC == NC and BS == NS, 'no primary count was assumed; observed sets must be unchanged'
J['counts'], J['count_rows'] = NC, NS
SUP = {'definition':'补充口径：worker明确原proof或原criterion读取；any-reader为这些ID与helper直接原proof、main原proof标志的并集。非整轮/全证明数，不混入35个helper口径。',
       'before':supplemental(BASE['rows']), 'after':supplemental(J['rows'])}
J['supplementary_reader_counts_1930'] = SUP

J['author']='existing sub55; administrative staged delta for main review'
J['status']='STAGED_NOT_ADOPTED; main alone may adopt root files; no mathematical reclassification'
J['assembled_at_utc']=NOW
J['evidence_cutoff_note'] += '；1930暂存仅纳入指定八份已完成报告与MAIN1930声明，输入冻结于'+CUTOFF+'；根账本未改，main未采用。'
J['scope']['method'] += '；1930从19:06 C054采用后的根pair冻结复制，逐报告新增reader/range/use；保留所有旧行/历史身份/较窄回执，未打开原证明。'
J['scope']['staged_copies_only']=True
J['scope']['shared_main_owned_records_modified']=False
J['scope']['shared_main_owned_records_modified_detail']='本次仅写control/launch-20261021/coverage_delta_1930/；根pair只读/hash。'
J['scope']['this_staged_continuation_inputs']=[v[0] for v in CAT.values()]
J['scope']['main_summary_basis'] += '；MAIN1930只确认命名advice cards及完成native statements/terminal；不确认main完整FC P642/a20 P1430，更不增加原历史proof信用。'
J['ongoing_not_credited']=[
    '未在此次八份完成报告中明确的原S/P/review读取保留未知；allrefs/hash identity/附录复制/getter完整返回/新fact不产生阅读信用。',
    'C055整行不变；C054已采用的P193/R157累计指定模块全文不重复新增。',
    'main原历史S/P/review/erratum信用均不变；main未亲读整FC P642或a20 P1430。',
    'XG1930复用旧C046及C137/C070/R019信用，不记新整稿阅读；公共新文献不虚增C-ID。',
]
J['staging_provenance']={
    'prepared_by':'existing sub55','status':'STAGED_NOT_ADOPTED','at_utc':NOW,'evidence_cutoff_utc':CUTOFF,
    'base_files':{p:MANIFEST['inputs'][p] for p in ['C001_C151_READ_COVERAGE.md','C001_C151_READ_COVERAGE.json']},
    'base_last_main_adoption':BASE['main_publication_provenance']['update_1907_C054'],
    'input_manifest':'INPUT_MANIFEST.json','evidence_keys':list(CAT),'affected_ids':CHANGED,
    'prior_staging_provenance':BASE['staging_provenance'],
    'prior_ongoing_not_credited':BASE['ongoing_not_credited'],
    'original_historical_files_opened':False,'root_ledgers_modified':False,
    'new_actors':False,'new_goals':False,'new_gates':False,'mathematical_validity_changed':False,
    'main_original_proof_credit_added':False,
    'use_instruction':'main先核输入根pair SHA256；若已变更只合并七行增量及metadata，勿覆盖并发更新。main拥有采用权。',
}
RECON={'method':'逐151行从flags/source counts/main类别/review状态/worker具体回执独立派生；先核基线stored counts及ID sets，再比较新副本。',
       'baseline_recomputed':BC,'staged_recomputed':NC,'deltas':{k:NC[k]-BC[k] for k in BC},
       'changed_row_ids':CHANGED,'unchanged_row_count':151-len(CHANGED),'supplementary_counts':SUP}
J['count_reconciliation']['staged_update_1930']=RECON
J['update_provenance']['staged_update_1930']={'at_utc':NOW,'affected_ids':CHANGED,'status':'NOT_ADOPTED','input_manifest':'INPUT_MANIFEST.json'}
J['conflicts_and_unknowns'].extend([
    {'kind':'1930_reader_credit_boundary','detail':'C140新增仅worker原P指定段，helper35不变；C046 b11指定完整P不等于整C；所有旧较窄范围保留。'},
    {'kind':'1930_remaining_source_identity_unknowns','detail':'b12的C140原P路径/commit/hash/行界、C139 §§2.2/2.5行界、新两binding父路径/hash和dependency ledger路径/hash未在限定报告暴露，均保留null；没有打开原件补猜。'},
    {'kind':'1930_native_use_not_reading','detail':'f0504实际接受仅据B12READ1930完成报告与MAIN1930记录为用途，未在本行政轮重新get proof或复核gate；main读卡不增加原件信用。'},
])

# Update only the seven main-table rows; all other literal rows remain byte-identical.
MD=(INPUT/'C001_C151_READ_COVERAGE.md').read_text()
lines=MD.splitlines()
lines[0]='# C001—C151 实际阅读覆盖：1930暂存增补，待main采用'
lines[2]='**STAGED_NOT_ADOPTED。** 本副本由sub55从main已采用18:31五行及19:06 C054尾段的根pair生成；仅供main审阅。根文件未改。输入冻结于 '+CUTOFF+'；只新增七行已完成报告证据。原main采用记录保留在JSON及文末历史段。'
for i,line in enumerate(lines):
    if line.startswith('**不能说 C001'):
        lines[i]=f'**不能说 C001—C151 的全部结果都已了解。** 本次逐151行重算为 **{NC["ids_with_specific_module_read_record"]}个编号**至少一具体模块有记录、**{NC["ids_with_helper_direct_original_proof_reading"]}个编号**有助手原证明指定全文/段、**{NC["ids_without_specific_module_read_record"]}个编号**仍未知。实际原审正文{NC["ids_with_actual_original_review_read_full_or_partial"]}个，main原承重证明仍仅{NC["ids_with_main_original_load_bearing_proof_confirmed"]}个指定模块。数字均非整轮理解数。'
    if line.startswith('watch累计计时'):
        lines[i]='watch累计计时沿既有运维回执；本账不另验证。此次仅八份已完成报告及任务的reader证据行政增补，不开启数学研究、原件重读或gate。完整且有原审历史继续为高可信基线；未读、未登记与数学不成立严格区分。'
    if line.startswith('## 本次已完成阅读的准确增补（暂存，2026-10-21 18:31:33 UTC）'):
        lines[i]='## 18:31增补历史快照（已由main采用；非1930新读）'

def clean(s):
    return str(s).replace('|','∣').replace('\n',' ')

for i,line in enumerate(lines):
    m=re.match(r'^\| (C\d{3}) \|',line)
    if not m or m.group(1) not in CHANGED:
        continue
    c=m.group(1); row=R[c]
    oldcells=line.split(' | ')
    module=oldcells[1]
    if c=='C046': module='phase035固定S/P模块；新增worker b11完整P1–416；旧助手/worker较窄历史保留'
    if c=='C140': module+='；worker b12新增Lemmas5.1–5.2/径向域'
    helpers='；'.join(h['reader']+'：'+h['detail'] for h in row['helper_reading'])
    workers='；'.join((w['reader']+' round'+str(w['round']) if w.get('round') is not None else w['reader'])+'：'+w.get('detail','旧指定原件范围见JSON worker_reading') for w in row.get('worker_reading',[]))
    if workers: helpers+='。工人独立记录（不转授助手）：'+workers
    cells=[c,module,row['main_reading']['detail'],helpers,row['original_review']['detail'],row['current_use'],row['still_unread_or_unknown'],
           oldcells[-1].rstrip(' |')+'；'+' '.join('['+k+']' for k in ROW_EVIDENCE[c])+ ' [MAIN1930]；JSON保留所有reader']
    lines[i]='| '+' | '.join(clean(c) for c in cells)+' |'
MD='\n'.join(lines)+'\n'

DELTA_TABLE='''| C | 新完成报告的原读／当前用途 | 精确信用边界 |
|---|---|---|
| C043 | f0504的mass/mask/全梯度/组件归属；未来小绝对容量出口仅条件建议 | 仅当前用途与main读卡，无新原S/P/review |
| C046 | worker b11明确全S30/P416/actual/rootreview66 | 单个指定模块全文；不转给sub57或main；不执行证书 |
| C095 | sub57 R019 proof map、2012–2028；R020全81行 | map行界未知；原审/Modules I–V未重读；原高可信机制保留 |
| C137 | sub58复读P205–253/306–341；a21原P71–155/306–341及actual全文 | 固定P集体1–647既已齐；本次无整C/main信用增长 |
| C139 | sub58 S16/P1–166、168–249/actual；sub56 P24–166/actual；a21 P1–66/actual；b12 §§2.2/2.5 | sub58 P167未明列、250–359未读；b12行界/新hash/原审信用未知；a21仅用P1 |
| C140 | worker b12 Lemmas5.1–5.2及径向域定义 | 原P完整路径/commit/hash/行界未在报告暴露；原审仍sidecar-only；helper不加计数 |
| C142 | sub58 T1–51/126–151+S32；sub57/a20/b12全T151及四原review/binding；b12全依赖账 | 长主P不新增；两binding父路径/hash及依赖账路径/hash未报；f0504为用途 |
'''
MD+='\n## 1930暂存新增记录（尚未main采用）\n\n'+DELTA_TABLE
MD+='\n所有24项既有计数和ID集合与冻结根基线相同。补充独立口径：工人原proof/criterion涉及ID '+str(SUP['before']['worker_direct_original_proof_or_criterion']['count'])+' → '+str(SUP['after']['worker_direct_original_proof_or_criterion']['count'])+'；任一reader原proof/criterion并集 '+str(SUP['before']['any_reader_direct_original_proof_or_criterion']['count'])+' → '+str(SUP['after']['any_reader_direct_original_proof_or_criterion']['count'])+'，均仅新增C140。这些补充数字不替换35个助手口径，不是全文数。\n'
MD+='\nC054的指定P193/R157累计全文、C055整行、C070和C093/C094全部记录原样保留。C093–C095正面机制与原审等级不降级；R019的完整同原p、共同远材料、双壁逆、局部实现和自洽根范围仍是当前反检验基准。\n'
MD+='\nXG1930本轮只复用旧历史信用；没有新C137/C070/R019全文。a20/FC新证明、native getter、哈希全匹配、allrefs和附录复制均不转成原件阅读。main已读命名完成卡和native statements/terminal，但未亲读整FC P642/a20 P1430；其原历史proof计数仍为1。\n'
MD+='\n| 新证据键 | 完成文件 | SHA256 |\n|---|---|---|\n'
for key,(path,_,_,_) in CAT.items():
    MD+=f'| {key} | [{path}]({ROOT/path}) | `{MANIFEST["inputs"][path]["sha256"]}` |\n'
MD+='\n'
for key,(path,_,_,_) in CAT.items(): MD+=f'[{key}]: {ROOT/path}\n'
MD+='\n本轮来源快照/完整hash在[INPUT_MANIFEST.json](INPUT_MANIFEST.json)，精确差异与采用检查见[DIFF.md](DIFF.md)及[VALIDATION.json](VALIDATION.json)。根pair SHA256须由main采用前再次核对；发生并发更新时仅合并本次增量。\n'

dump('C001_C151_READ_COVERAGE.json',J)
(OUT/'C001_C151_READ_COVERAGE.md').write_text(MD)
for ext in ['md','json']:
    name='C001_C151_READ_COVERAGE.'+ext
    before=(INPUT/name).read_text().splitlines(keepends=True)
    after=(OUT/name).read_text().splitlines(keepends=True)
    (OUT/(name+'.diff')).write_text(''.join(difflib.unified_diff(before,after,fromfile='input-root/'+name,tofile='staged1930/'+name,n=2)))

actual_changed=[c for c in BR if BR[c]!=R[c]]
unknown_ids=[c for c in BR if not BR[c]['coverage_flags']['specific_module_read_record']]
mdrows=lambda text: {m.group(1):m.group(0) for m in re.finditer(r'^\| (C\d{3}) \|.*$',text,re.M)}
bm=mdrows((INPUT/'C001_C151_READ_COVERAGE.md').read_text()); nm=mdrows(MD)
root_check={p:{'expected_sha256':MANIFEST['inputs'][p]['sha256'],'actual_sha256':sha((ROOT/p).read_bytes())}
            for p in ['C001_C151_READ_COVERAGE.md','C001_C151_READ_COVERAGE.json']}
live_input_checks={p:sha((ROOT/p).read_bytes())==v['sha256'] for p,v in MANIFEST['inputs'].items()}
orig_main=['original_statement','original_load_bearing_proof','original_erratum']
checks={
 'exact_151_unique_ordered_json_ids':list(R)==[f'C{i:03d}' for i in range(1,152)],
 'exact_151_main_markdown_rows':list(nm)==list(R),
 'exact_seven_changed_json_rows':actual_changed==CHANGED,
 'other_144_json_and_markdown_rows_identical':all(BR[c]==R[c] and bm[c]==nm[c] for c in BR if c not in CHANGED),
 'all_151_source_identity_objects_identical':all(BR[c]['source_identity']==R[c]['source_identity'] for c in BR),
 'all_151_coverage_flags_identical':all(BR[c]['coverage_flags']==R[c]['coverage_flags'] for c in BR),
 'all_151_original_review_statuses_identical':all(BR[c]['original_review']['status']==R[c]['original_review']['status'] for c in BR),
 'all_main_original_reading_fields_identical':all(all(BR[c]['main_reading'][k]==R[c]['main_reading'][k] for k in orig_main) for c in BR),
 'all_prior_main_reading_evidence_preserved':all(R[c]['main_reading']['evidence'][:len(BR[c]['main_reading']['evidence'])]==BR[c]['main_reading']['evidence'] for c in BR),
 'all_prior_helper_records_preserved':all(R[c]['helper_reading'][:len(BR[c]['helper_reading'])]==BR[c]['helper_reading'] for c in BR),
 'all_prior_worker_records_preserved':all(R[c].get('worker_reading',[])[:len(BR[c].get('worker_reading',[]))]==BR[c].get('worker_reading',[]) for c in BR),
 'all_prior_row_evidence_preserved':all(R[c]['evidence'][:len(BR[c]['evidence'])]==BR[c]['evidence'] for c in BR),
 'all_prior_review_evidence_and_readers_preserved':all(R[c]['original_review']['evidence'][:len(BR[c]['original_review']['evidence'])]==BR[c]['original_review']['evidence'] and R[c]['original_review']['readers'][:len(BR[c]['original_review']['readers'])]==BR[c]['original_review']['readers'] for c in BR),
 'all_prior_evidence_catalog_entries_preserved':all(J['evidence_catalog'][k]==v for k,v in BASE['evidence_catalog'].items()),
 'main_publication_provenance_unchanged':J['main_publication_provenance']==BASE['main_publication_provenance'],
 'all_97_unknown_rows_identical':len(unknown_ids)==97 and all(BR[c]==R[c] and bm[c]==nm[c] for c in unknown_ids),
 'C054_C055_C070_C093_C094_rows_identical':all(BR[c]==R[c] and bm[c]==nm[c] for c in ['C054','C055','C070','C093','C094']),
 'no_new_main_original_review_reader':all(('main' in R[c]['original_review']['readers'])==('main' in BR[c]['original_review']['readers']) for c in BR),
 'C140_original_review_still_sidecar_only':R['C140']['original_review']==BR['C140']['original_review'],
 'C140_no_helper_proof_credit':R['C140']['helper_reading']==BR['C140']['helper_reading'] and not R['C140']['coverage_flags']['helper_direct_original_proof'],
 'all_primary_counts_rederived_equal_base':BC==NC,
 'all_primary_count_ID_sets_rederived_equal_base':BS==NS,
 'supplementary_count_increase_only_C140':set(SUP['after']['worker_direct_original_proof_or_criterion']['ids'])-set(SUP['before']['worker_direct_original_proof_or_criterion']['ids'])=={'C140'},
 'all_changed_previous_pending_text_preserved':all(R[c]['prior_unread_or_unknown_1930']==BR[c]['still_unread_or_unknown'] for c in CHANGED),
 'no_mathematical_result_reclassified':all(BR[c]['mathematical_result_reclassified']==R[c]['mathematical_result_reclassified']==False for c in BR),
 'staged_not_adopted_status_explicit':J['status'].startswith('STAGED_NOT_ADOPTED') and 'STAGED_NOT_ADOPTED' in MD,
 'all_frozen_input_hashes_match':all(sha((INPUT/p).read_bytes())==v['sha256'] for p,v in MANIFEST['inputs'].items()),
 'all_live_inputs_still_match':all(live_input_checks.values()),
 'main_owned_root_pair_unchanged':all(v['expected_sha256']==v['actual_sha256'] for v in root_check.values()),
 'disk_json_readback_equal':json.loads((OUT/'C001_C151_READ_COVERAGE.json').read_text())==J,
 'disk_markdown_readback_equal':(OUT/'C001_C151_READ_COVERAGE.md').read_text()==MD,
}
assert all(checks.values()), [k for k,v in checks.items() if not v]
VALID={
 'status':'PASS — administrative staged-copy validation only; no mathematical verdict',
 'prepared_by':'existing sub55','validated_at_utc':NOW,'evidence_cutoff_utc':CUTOFF,
 'changed_ids':actual_changed,'unchanged_rows':151-len(actual_changed),'checks':checks,
 'baseline_counts_recomputed':BC,'staged_counts_recomputed':NC,
 'count_deltas':{k:NC[k]-BC[k] for k in BC},'count_row_sets':NS,
 'supplementary_reader_counts':SUP,'unchanged_unknown_ids':unknown_ids,
 'input_files':MANIFEST['inputs'],'live_input_hash_checks':live_input_checks,'root_files_check':root_check,
 'source_identity_unknowns_retained':[
    'b12 C140 original P exact commit/path/hash/line ranges',
    'b12 C139 original sections 2.2/2.5 exact line ranges and newly reported hash value',
    'C142 two binding parent paths/hashes; b12 dependency-ledger exact path/hash',
    'R019 opening proof-map exact line range',
    'all source_identity preexisting null/unknown fields: all 151 source_identity objects unchanged'],
 'reading_credit_excluded':[
    'XG1930 old source reuse: no newly read complete C137/C070/R019 or C046 P211–416 for sub57',
    'native acceptance f0504 or 860, native getters, allrefs/hash matches and appendix copying',
    'main original proofs from main reading advice cards/native statements/terminal',
    'a20 P1430 and FC P642 as historical source reading',
    'C055 credit from 9777 recovery', 'public papers as new C-ID coverage'],
 'assertions_not_claimed':['main adoption','historical original rereading in this administrative turn',
    'new native verification','whole-C understanding','general CB theorem completion'],
}
dump('VALIDATION.json',VALID)

diffmd=f'''# 1930实际阅读增量：供main采用的暂存副本

状态：**STAGED_NOT_ADOPTED**。prepared_by：既有sub55；execution_backend：PHAROS。只在本目录写入。输入冻结于{CUTOFF}，行政核对于{NOW}完成。基线已含main的18:31五行采用及19:06 C054尾段采用，未重复计入。

完整副本：[Markdown](C001_C151_READ_COVERAGE.md)、[JSON](C001_C151_READ_COVERAGE.json)；逐字差异：[MD diff](C001_C151_READ_COVERAGE.md.diff)、[JSON diff](C001_C151_READ_COVERAGE.json.diff)。全部输入的冻结副本位于inputs/，SHA256及字节/行数见[INPUT_MANIFEST.json](INPUT_MANIFEST.json)。

{DELTA_TABLE}

恰有七行改变：{', '.join(CHANGED)}；其余144行的JSON和Markdown主表原样不变。所有151行源身份对象、原review状态、coverage flags、既有证据/较窄reader历史保留；97个未知模块行逐字段不变。C054、C055、C070、C093和C094整行不变；C095追加窄读并保留正面机制及原审等级。

| 口径 | 根基线重算 | 暂存重算 |
|---|---:|---:|
| 唯一C行 | {BC['row_count']} | {NC['row_count']} |
| 至少一个具体模块有阅读记录 | {BC['ids_with_specific_module_read_record']} | {NC['ids_with_specific_module_read_record']} |
| 助手直接原proof指定全文/段 | {BC['ids_with_helper_direct_original_proof_reading']} | {NC['ids_with_helper_direct_original_proof_reading']} |
| 实际原review/response正文 | {BC['ids_with_actual_original_review_read_full_or_partial']} | {NC['ids_with_actual_original_review_read_full_or_partial']} |
| 未确认具体模块阅读 | {BC['ids_without_specific_module_read_record']} | {NC['ids_without_specific_module_read_record']} |
| main摘要/卡 | {BC['ids_with_main_confirmed_summary_reading']} | {NC['ids_with_main_confirmed_summary_reading']} |
| main原proof指定模块 | {BC['ids_with_main_original_load_bearing_proof_confirmed']} | {NC['ids_with_main_original_load_bearing_proof_confirmed']} |
| 整C理解完备确认 | 0 | 0 |
| 补充：worker原proof/criterion的ID | {SUP['before']['worker_direct_original_proof_or_criterion']['count']} | {SUP['after']['worker_direct_original_proof_or_criterion']['count']} |
| 补充：任一reader原proof/criterion并集 | {SUP['before']['any_reader_direct_original_proof_or_criterion']['count']} | {SUP['after']['any_reader_direct_original_proof_or_criterion']['count']} |

全部24项原口径及ID集合均由151行重算，相对根基线零变化。最后两项是另行定义的补充reader口径，唯一新增C140；不能替换35个助手原proof数，更不是全文数。C046新增worker完整指定P416，C054旧P193/R157累计齐备、C137旧固定P647集体齐备均不等于整C读完。

f0504a2b98a31670只记为当前实际用途（依据完成报告B12READ1930），不从接受/实际verifier回包补造reader信用。main任务只确认完成advice cards和native statements/terminal，未读完整FC P642或a20 P1430；其全部原历史阅读字段不变。XG1930复用旧C137/C070/R019及C046信用，不算新整稿读。完整hash、附录复制、allrefs接入及源码取得同样不产生阅读信用。

准确未知继续为未知：b12 C140原P路径/commit/hash/行界、b12 C139指定节行界和新hash值、C142两binding父路径/hash、b12依赖账路径/hash、R019 opening proof-map行界。报告明确读过的节依旧登记，不因这些元数据未知将历史成果降级。

采用前根pair必须保持：

- C001_C151_READ_COVERAGE.json：`{MANIFEST['inputs']['C001_C151_READ_COVERAGE.json']['sha256']}`
- C001_C151_READ_COVERAGE.md：`{MANIFEST['inputs']['C001_C151_READ_COVERAGE.md']['sha256']}`

main采用检查：

1. 重新核对上面根pair SHA256及本目录INPUT_MANIFEST/VALIDATION；若根已变更，按七行增量合并，不覆盖并发记录。
2. 检查worker/helper/main归属，尤其C046的worker全文、C140仅worker指定段、R019窄读和所有未报行界；保留旧窄范围。
3. 保留54/35/32/97及main原proof=1的准确口径，确认C054/C055及未知行不变；f0504只作用途。
4. 由main决定采用并写自己的采用时间/状态；本helper未编辑根pair或伪造main采用。

没有原历史proof重读、数学计算、agents/Goal/gates、私有记忆、GM/事实图、模型账户变更或外发。[VALIDATION.json](VALIDATION.json)仅行政核对，不是数学PASS。
'''
(OUT/'DIFF.md').write_text(diffmd)
(OUT/'BASE_SHA256SUMS').write_text(''.join(MANIFEST['inputs'][p]['sha256']+'  '+p+'\n' for p in ['C001_C151_READ_COVERAGE.json','C001_C151_READ_COVERAGE.md']))
(OUT/'INPUT_SHA256SUMS').write_text(''.join(v['sha256']+'  inputs/'+p+'\n' for p,v in MANIFEST['inputs'].items()))
outputs=['C001_C151_READ_COVERAGE.md','C001_C151_READ_COVERAGE.json','DIFF.md','VALIDATION.json',
         'C001_C151_READ_COVERAGE.md.diff','C001_C151_READ_COVERAGE.json.diff','INPUT_MANIFEST.json',
         'INPUT_SHA256SUMS','BASE_SHA256SUMS','stage_delta.py']
(OUT/'SHA256SUMS').write_text(''.join(sha((OUT/p).read_bytes())+'  '+p+'\n' for p in outputs))
print(json.dumps({'status':VALID['status'],'changed_ids':actual_changed,'checks':len(checks),
                  'primary_counts':NC,'supplementary':SUP,'root_unchanged':checks['main_owned_root_pair_unchanged']},ensure_ascii=False,indent=2))
