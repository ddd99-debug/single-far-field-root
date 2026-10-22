"""Administrative source-ledger adoption and main-owned control records only."""
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone

root=Path.cwd(); stage=root/'control/launch-20261021/coverage_delta_1830'
now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
v=json.loads((stage/'VALIDATION.json').read_text())
assert all(v['checks'].values())
for name,expected in v['input_hashes'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==expected,name
b=json.loads((root/'C001_C151_READ_COVERAGE.json').read_text())
s=json.loads((stage/'C001_C151_READ_COVERAGE.json').read_text())
assert len(s['rows'])==151
assert [r['continuation'] for r in s['rows']]==[f'C{i:03}' for i in range(1,152)]
changed=[x['continuation'] for x,y in zip(s['rows'],b['rows']) if x!=y]
assert changed==['C046','C054','C137','C139','C142']
for x,y in zip(s['rows'],b['rows']):
    assert x['coverage_flags']==y['coverage_flags']
    assert x['mathematical_result_reclassified']==y['mathematical_result_reclassified']
    for k in ['original_statement','original_load_bearing_proof','original_erratum']:
        assert x['main_reading'][k]==y['main_reading'][k]
assert s['counts']==b['counts']==v['staged_counts_recomputed']
s['author']='main; reviewed adoption of existing sub55 administrative staging'
s['status']='MAIN_ADOPTED; evidence cutoff retained; no mathematical reclassification'
s['main_publication_provenance']['update_1845']={
 'adopted_at_utc':now,'stage':'control/launch-20261021/coverage_delta_1830',
 'changed_ids':changed,'counts_unchanged':True,'main_original_credit_unchanged':True,
 'base_and_all_inputs_sha256_verified':True,'no_new_mathematical_gate':True,
 'review_note':'Main read DIFF and validation checks/counts, personally inspected changed main/unread fields; source cards previously read. Full literal diff display was truncated, not claimed as full reading. Automatic row equality/flags/source checks independently repeated.'}
s['evidence_cutoff_note']+='；main于'+now+'复核采用暂存五行；证据冻结时点保持，后续新阅读不预记。'
(root/'C001_C151_READ_COVERAGE.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
md=(stage/'C001_C151_READ_COVERAGE.md').read_text()
md=md.replace('# C001—C151 实际阅读覆盖：已完成阅读增补暂存版','# C001—C151 实际阅读覆盖：main已采用完成阅读增补',1)
start=md.index('**暂存副本，待main审阅/采用；根JSON/Markdown未修改。**')
end=md.index('\n\n',start)
md=md[:start]+f'**main已于{now}复核采用。** 本次只增补C046/C054/C137/C139/C142五行的完成阅读证据；基线、全部输入散列、151行/146行不变、读者界线与计数已经复核。证据冻结时间仍为2026-10-21 18:31:33 UTC，不预记后来完成或在途阅读。暂存原稿及其行政核对记录保持不变。'+md[end:]
md=md.replace('main继续独立负责数学路线和worker控制；本副本仅供其采用。','main继续独立负责数学路线和worker控制；本副本已复核采用。')
md=md.replace('[差异与核对说明](DIFF.md)','[差异与核对说明](control/launch-20261021/coverage_delta_1830/DIFF.md)').replace('[逐项验证](VALIDATION.json)','[逐项验证](control/launch-20261021/coverage_delta_1830/VALIDATION.json)')
md=md.replace('根账本由main拥有，采用前先核基线散列；本暂存完成不表示已发布到根。','根账本由main拥有，以上暂存说明保持其原时点；本次main已核基线并采用，未新增历史数学审查。')
(root/'C001_C151_READ_COVERAGE.md').write_text(md)

route=root/'ROUTES.md'; text=route.read_text()
text=text.replace('更新：2026-10-21 18:30 UTC；18:15:31四小时宏审计。53项接受事实，788781弱参考消费者新接受；一般N/X/CB/SC仍OPEN。',f'更新：{now}；18:45:31控制与单侧X接受后的事件综合。54项接受事实；一般N/X/CB/SC仍OPEN。',1)
start=text.index('## 当前实际分工：'); end=text.index('**12:15控制结论：**',start)
current='''## 当前实际分工：六角色预算内的滚动研究

同时最多6研究、main及最多1在途verifier总8。当前2证明工人＋4原生助手，N四角色、X两角色；每个新任务已单独原生启动，n20 assign/cmp成功。b11已完成原生报告并自然停止，不再计在途。没有新用户指令、角色扩额或重复旧轮恢复。

| 角色 | 当前问题与历史依据 | 决策与边界 |
|---|---|---|
| stage11a round20，N | 完整C142弱参考输入＋单known-side response/C1消费者合成 | n19和a19均已完整交付，复用完整原证明；明确提取无W的单体正问题模块；唯一完整author整合，无gate。各子模块不分拆重复审核 |
| sub58，N | C139精确参考的解析延拓/共同零germ机制可否向解析外壁邻域推广 | n19全文独立读完成无所见gap，仅advice；新bounded架构读实际启动，不重证球或猜未知内体预算 |
| sub55，N历史输入 | C054尚未读完P §§8–11/Appendix F及原review136–145的参考稳定性 | 只恢复已审正面机制，查合法CB参考/完整collar与W接口；不再读新增小球rank、不构造新材料 |
| sub56，N独立审计 | 新known-side接口与一般N决定性缺口的全局难度比较 | 已完成prior-scope全文main读；新评价比较W输入、解析outer出口及旧谱/源路线，兄弟技术读不重复 |
| stage11n round20，X | 无Wref的known-reference C1几何消费者，未知B全局不受控 | 完整任务X_KNOWN_REFERENCE_GEOMETRIC_CONSUMER已assign/cmp/start；独立供第一预算/链，内部去第二链；核B限域是否根本不需要；无gate |
| sub57，X | 单侧全局证明究竟是否使用第二链/包围B | native860真实接受后独立前提依赖审计；不替worker做新证明，不改已接受声明 |

**未用研究容量0。** N4/X2落实主次；b工人暂不启动，因为六研究已满，不是保留旧预算。a20和n20均在确认实际新轮后安排原生graceful收束，保护完整交付，后续按报告再派。当前唯一审核槽空闲，a20未完成故不提前送审；无重复ab6/860审核。

**分配依据：** 最近两小时N独立响应/容量接口为modest but real progress：788781已接受，n19换到实际H1/材料误差并给C1入口已有完整作者证明与独立读，但新拓扑尚未native接受。一般N的任意W与解析outer原p限制仍lack of progress。X860新接受实质去掉第二统一场范数，是modest but real progress；一般X近C046入口仍无新普适解。新one-chain几何组合untested。旧P/filter、源余项、强rank失败、所有parked和human-closed条件保留。

'''
text=text[:start]+current+text[end:]
text+='''
## 18:45:31控制：单侧X接受、N整合和下一独立输入

main重新核固定PROBLEM、GUIDANCE、完整路线/继承定理、共享候选与原生状态；b11完整184059Z报告及terminal绑定已读，860的S/verdict此前已全文原生回读。8608529be8cf69c6单次run20261021T182925Z_10a0aa7ea541在18:37:36 correct/0/0，精确仅A1观察/消费者，仍保其原双链声明；当前不能自动删第二链。总54事实不代表54轮历史理解。

n19完整S/P730行由sub58全文独立读无所见承重缺口；main全文读卡，只亲读S/RESULT而不冒称P全读。固定初始球到更大球误差传播、原幅度质量、材料误差、全梯度和complete-component商、C1固定弱逆与物理zeroextension转换均有明确内部论证。a19完整C142/NApoint修改已自然结束，183616Z报告读；a20在完整n19与a19基础上作一个新合成，不拆分重复gate。C142全复域/C4、referenceW、球P1/P2与真正NApoint边界保留。

sub56 prior-scope全文读：C029已是特定B_(4/k) C3邻域对任意竞争者唯一，C139精确球全频B_all；公开Stefanov–Uhlmann要求两候选共同小包络，HNS要求两候选整壁处处非解析，均不自动覆盖当前一个known-body邻域＋任意B量词。有限检索未核到全相同定理不等于世界新颖性。参考W和解析knownouter的较小B分支仍实质开放。

三项新N助手问题分别查解析延拓稳定、C054未读稳定段与全局难度；X工人和助手分别付完整消费者/独立前提审计，不重演n19正问题推导。第二链及B包围若仅为旧声明冗余，必须新完整内部证明后才能移除，不能改旧fact。C070原紧类预算是已证正面基线，当前类不宣称严格包含。

151根账复核采用五行reader增补，151行保留、146行严格相同、54模块/35助手原证明/32真实原审/97未知不变，main原件信用不变；不把新b11后续读完C046提前塞入18:31冻结账本。C054新尾段任务尚未完成，不预记。下一control19:15:31UTC，macro22:15:31UTC仍按原锚，持续Goal不结束。
'''
route.write_text(text)
note=f'''\n\n### {now} 18:45控制执行（非新用户指令）\n\nN优先已落实为a20完整reference/response/C1合成及sub58/sub55/sub56三项独立N研究，X由n20新known-reference几何消费者与sub57依赖审计并行。2工人4原生助手=6，N4/X2，未用容量0；所有新任务真实启动，n20 TASK逐字回读，b11报告收束自然完成。8608529be8cf69c6已接受单场X观察/原范围消费者，当前无在途审核；a20尚为完整作者整合。n19完整证明独立读无所见gap不等于接受。C043/C137正面质量/完整外逆机制、C142准确C0–C4、旧9777 NApoint出口按原范围复用；一般W/解析outer原p限制未解。详ROUTES当前表及实际任务。151账本已采用五行读取证据，54/35/32/97不变，不冒称全151轮理解。\n'''
for name in ['expert_guidance/GUIDANCE.md','N_PRIORITY_C043_C137_ACK_20261021.md','PARALLEL_EXPANSION_ACK_20261021.md']:
    p=root/name; p.write_text(p.read_text()+note)
clock_path=root/'control/launch-20261021/CLOCK_STATE.json'
c=json.loads(clock_path.read_text());c.update(last_control_boundary_utc='2026-10-21T18:45:31Z',last_control_completed_utc=datetime.now(timezone.utc).isoformat(),next_control_utc='2026-10-21T19:15:31Z')
clock_path.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n')
(root/'control/launch-20261021/CONTROL_BEAT_1845.md').write_text(f'# 18:45:31 UTC control — completed {now}\n\n'+current+text[text.index('## 18:45:31控制：'):])
print(json.dumps({'adopted':changed,'counts':{k:s['counts'][k] for k in ['row_count','ids_with_specific_module_read_record','ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial','ids_without_specific_module_read_record']},'control_completed_utc':now,'next_control':'19:15:31 UTC','macro':'22:15:31 UTC'},ensure_ascii=False))
