"""Administrative evidence/allocation refresh before publishing the event checkpoint."""
from pathlib import Path
import json,re,hashlib
r=Path.cwd();p=r/'ROUTES.md';s=p.read_text()
s=s.replace('更新：2026-10-21 16:56 UTC（容量全源转移已接受；单参考任意N竞争体整包gate已实际交付）','更新：2026-10-21 17:08 UTC（capacity推广已接受；两项更强consumer首probe与完整X候选并行）')
s=s.replace('以下为16:56实际新TASK状态；历史段落保留当时快照。当前3工人＋2原生助手，已结束阅读者不计。','以下为17:08实际新TASK状态；历史段落保留当时快照。当前4工人＋2原生助手，共6研究；已结束阅读者不计。')
a=s.index('| stage11a round14 |');b=s.index('**分配判断：**',a)
s=s[:a]+'''| stage11a round15 | 单参考capacity邻域对所有合法CB竞争体的完整消费者 | 4cd已付完整一侧filled H1_0/能量、e069指定侧X非空；新付non-N完整mask与单方统一邻域 | 165958Z完整报告已读；N_ONE_BODY_CAPACITY_FULL_FIBER_PROBE已assign/cmp/start；不改n15，未接受 |
| stage11b round7 | C139全频球共零germ限制到球外弱节点片段排除 | 旧P1/P2完整原审恢复，不重做B_all；新付奇异/轴/参考壁接触下真实零集不分割 | 原043110Z完成报告全文已读，新N_SPHERE_WEAK_NODAL_BRIDGE_PROBE已assign/cmp/start；非B05恢复，无gate |
| stage11r2b round22，X | 已完成local＋propagation/tail合为一个完整原p排除候选 | C046精确输入＋两新完整候选；A/实际corridor/局部几何仍独立声明，非一般X | 170356Z完整报告已读，X_LOCAL_GLOBAL_INTEGRATED_CANDIDATE已assign/cmp/start；无gate，不重派conditional rewrite |
| sub55 PID545028 | 复解析曲线germ与三维非分割的精确一手来源 | 支持b7新桥，先核C139已付局部接口，非代工人证明 | 原a13审读自然结束后native helper_analytic_set_nonseparation_sources启动 |
| sub58 PID551210，X | 完整X传播/尾候选独立阅读 | 先前local候选已完整读；新核全DtN/三球传播/轴向常相位/全尾与量词对接 | filled接口完成已综合后native helper_x_propagation_whole_review启动；仅advice，不占n15 gate |

**未用容量：当前0。** 五项完成阅读/报告均已自然综合，slot用于两不同新consumer与必要源阅读/完整X审查。6研究＋main＋最多1verifier≤8；不恢复旧TASK、不重开human-closed、不改模型账户。n15仍独占一次gate授权，不以已写request推定已实际调用。

'''+s[b:]
s+='''
## 17:08自然返回综合：完整历史输入与两条实际新消费者

C139 source audit由sub56完成、main全文读：真实B_all对任意相对位置CB竞争体/全k,a,c成立；C138只内含球心T_sph，范围不可混用。C139自身P1/P2完整重建与原review已读，P2排除任何b>0且b≠A的非恒定共同全纯零germ，独立于光滑竞争墙。尚未消费为球外无有界非零组件；stage11b7只probe该弱零集/非分割桥，不重证原球定理。GM27a7fab28ec47be7/plan442c2260f0295cfe。

sub58完成filled-domain接口，main全文读卡并native回读4cd完整statement。4cd第1项已付O_D=G_D\\closure(E)的非零实际H1_0限制、全梯度和能量；e069在X给指定侧非空。C084完整hidden填充与C043任意竞争体远部限域保留。X时w_D不是u_D−u_B，不可移植两实际源收敛；但已知一侧mask消费者可以被独立检验。a15新任务只扩竞争体量词，保持A0无零点/第二谱假设，无gate。GM plan812d72c1ad8b5df1。

a14确定signed错误已修，旧字节保留，新完整GM9f0139c88ad2b1d8；main全文读165958Z报告。此修订不算新数学，仍无新几何类，不优先gate。

X21完整候选GM1ac24bf263a510da已自然完成：明确A/ballchain/全annulus下支付三球传播、导数/全trace、all-degree DtN及Green完整尾；轴向先A→L*→指数→局部误差，不对Im出射作出射抵消。只是作者稿，sub58整读；r22只把local＋global制成完整物理消费者，无新增条件式研究任务。两个原候选保留，未来只考虑一个必要whole gate，不与N在途重叠。

新增两个probe都是screening/untested，不预记一般N/X推进。控制锚仍17:15:31，macro18:15:31；当前事件checkpoint包含本次自然返回，旧快照不改。
'''
p.write_text(s)
g=r/'expert_guidance/GUIDANCE.md';q=g.read_text();needle='## 当前入口与连续性'
q=q.replace(needle,'17:08接续状态（非新指令）：C043 phase032完整S/P190行及原审已由sub57补读；原mass/mask/双源/非零组件消费者应继续归历史。C139完整B_all/P1/P2原审由sub56恢复，参考球全频任意竞争体原定理不得退回C138内含中心范围。新capacity全源转移为本项目5b96de983e82c56b；新任务只追实际未付接口，6研究配置见ROUTES。\n\n'+needle,1);g.write_text(q)
ack=r/'N_PRIORITY_C043_C137_ACK_20261021.md';ack.write_text(ack.read_text()+'''
17:08 UTC补充：实际已恢复满6研究，组合4工人＋2原生助手。n15单参考N整包gate；a15完整filled mask检验全竞争体容量消费者；b7 C139球参考弱节点非分割首probe；r2b22局部观察＋完整传播尾的X整包候选；sub55一手解析集/非分割来源；sub58完整X传播稿独立阅读。全部新worker完整TASK逐个assign/cmp/start成功，a14/r21/b6最新完整报告先读，没有旧任务报告恢复。历史C043组件消费者、4cd完整一侧restriction、e069入口、C139全频P2准确复用，两个真正新consumer与兄弟边界见各TASK。当前无未用容量，唯一gate仍n15。
''')
# Exact reading updates for three already-known continuation IDs.
p=r/'C001_C151_READ_COVERAGE.json';j=json.loads(p.read_text());assert j['assembled_at_utc']=='2026-10-21 16:59 UTC'
rows={x['continuation']:x for x in j['rows']}
for key,path in [('NWEAK139','control/launch-20261021/N_REFERENCE_WEAK_NODAL_BRIDGE.md'),('FILLEDINT','control/launch-20261021/CAPACITY_FILLED_DOMAIN_INTERFACE.md')]:
 j['evidence_catalog'][key]={'path':path,'sha256':hashlib.sha256((r/path).read_bytes()).hexdigest(),'scope':'main全文卡；原件读者/范围按卡的精确ledger，不转授main'}
ref={'key':'NWEAK139','locator':'全文及末尾原件ledger','purpose':'reading_record'}
x=rows['C138'];x['helper_reading'].append({'reader':'sub56','level':'original_statement_full_named_module','detail':'fixed7eff01a final002 STATEMENT_PACKET_002 L1–112及RESULT全文；只为选择准确范围，未新读C138原P/review。','evidence':[ref]});x['source_identity']['module']='final002 T_sph原S1–112/RESULT；内竞争体严格在球内且含球心';x['still_unread_or_unknown']='C138自身完整原P及原review未确认；C139重建不转授全部C138原件阅读。main仅机制卡。';x['main_reading']['detail']+=' 17:08 main全文读NWEAK139卡，本人原件信用未增。'
x=rows['C139'];x['helper_reading'].append({'reader':'sub56','level':'original_statement_and_proof_full_named_module','detail':'fixed7cc51ec receipt_final001 S全文、P1–359全文、D1–69全文、ACTUAL_RESPONSE与七原绑定全文；REQUEST仅hash不计151235字节正文。','evidence':[ref]});x['coverage_flags']['helper_direct_original_proof']=True
x['source_identity']['module']='B_all完整S/P1–359/D1–69/实际原review；P1/P2全正实半径承重范围'
x['original_review']={'status':'actual_review_read_full_named_scope','readers':['sub56'],'detail':'原review001 ACTUAL_RESPONSE正文及全绑定，run20261015T093527Z_1fc153a9c375 correct/0/0；full B_all/P1/P2，不及H1 mask或capacity稳定。原prompt仅按指定换行转换匹配，不冒称rawbytes全同。','evidence':[ref]}
base='research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/'
for file,sha in [('STATEMENT.md','1fc153a9c375fe3317209f7dd1191473e22c0af2ae1e158d71f5cfff36f50ae8'),('PROOF.md','638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a'),('DEPENDENCIES.md','c902dde7cd7a928c104712fe361aaac48461176f45c1541b4ee58fffb88b89e0'),('review_001/ACTUAL_RESPONSE.json','0617d068490f2713a499d5672b48ecdabeee434ca84dac445d2b64f22e50ea0f')]:
 x['source_identity']['sources'].append({'commit':'7cc51ec9ce79bf19e49b0514fa8bfce5756096df','path':base+file,'sha256':sha,'hash_basis':'sub56本次只读实测并核原绑定'})
x['current_use']='完整全频球参考对任意光滑CB唯一性与独立P2共零germ限制；b7检验弱节点/非分割新消费者，不重证B_all。';x['still_unread_or_unknown']='main原S/P/review未读；C138/C059附带REQUEST全文未读；未给整C理解或弱mask稳定接受。';x['main_reading']['detail']+=' 17:08 main全文读NWEAK139卡；本人原S/P/review未增。';x['evidence'].append(ref)
x=rows['C084'];x['helper_reading'].append({'reader':'sub58','level':'targeted_rereading_of_original_module','detail':'R035全35行；R034定向20–45/90–129；C084 dependencies/c083/B4_CARRYING_FOUNDATIONS 1–18/60–68。其余SUBMITTED_PROOF只关键词定位且截断，不计完整阅读。native4cd另读statement及proof1–190/524–560/659–684，不混作C084原P。','evidence':[{'key':'FILLEDINT','locator':'来源接口及末尾ledger','purpose':'reading_record'}]});x['current_use']+=' 完整filled限域/hidden接口现接单侧capacity候选；H1_0直接来源native4cd，不能只凭C084差场重组冒称单侧结论。';x['main_reading']['detail']+=' 17:08 main全文读FILLEDINT卡及native4cd statement；本人C084原P未新增。'
preds={'ids_with_helper_direct_original_proof_reading':lambda x:x['coverage_flags']['helper_direct_original_proof'],'ids_with_actual_original_review_read_full_or_partial':lambda x:x['original_review']['status'].startswith('actual_review_read'),'ids_with_no_confirmed_original_review_read':lambda x:not x['original_review']['status'].startswith('actual_review_read'),'ids_with_acceptance_sidecar_only':lambda x:x['original_review']['status']=='acceptance_sidecar_only'}
for k,f in preds.items():j['count_rows'][k]=[x['continuation'] for x in j['rows'] if f(x)];j['counts'][k]=len(j['count_rows'][k])
assert [j['counts'][k] for k in ['ids_with_specific_module_read_record','ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial','ids_without_specific_module_read_record']]==[54,32,31,97]
j['assembled_at_utc']='2026-10-21 17:08 UTC';j['evidence_cutoff_note']+='；17:08 C139完整P/原审新增，C138原S选择阅读、C084定向接口补读。';j['ongoing_not_credited']=['sub55一手解析集来源/sub58完整X传播审读在途，新b7/a15/n15/r22阅读待完成报告，不预支。'];j['count_reconciliation']['review_partition'].update(actual_original=31,sidecar_only=2)
m=(r/'C001_C151_READ_COVERAGE.md').read_text().replace('截至2026-10-21 16:59 UTC','截至2026-10-21 17:08 UTC').replace('**31个编号**有助手','**32个编号**有助手').replace('助手直接原证明：指定全文或指定段 | 23 | 31','助手直接原证明：指定全文或指定段 | 23 | 32').replace('实际原review/response已读：含指定段 | 21 | 30','实际原review/response已读：含指定段 | 21 | 31').replace('仅接受sidecar/hash，非review正文 | 4 | 3','仅接受sidecar/hash，非review正文 | 4 | 2').replace('未确认原review正文：含sidecar/report-only | 130 | 121','未确认原review正文：含sidecar/report-only | 130 | 120')
for c in ['C084','C138','C139']:
 x=rows[c];cells=[c,x['source_identity']['module'],x['main_reading']['detail'],'；'.join(h['reader']+'：'+h['detail'] for h in x['helper_reading']),x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],'[FILLEDINT]' if c=='C084' else '[NWEAK139]']
 ln='| '+' | '.join(str(z).replace('|','\\|').replace('\n',' ') for z in cells)+' |';m='\n'.join(ln if line.startswith('| '+c+' |') else line for line in m.splitlines())+'\n'
m+='\n17:08更新：C139完整原证明/原审由sub56读完，C138仅新原S、C084定向接口；main均卡阅读。54/32/31/97，原审未确认120=2sidecar+14reported+101not_checked+2limited+1no-review。未分类历史有效性，不声称整轮掌握。\n'
for key in ['NWEAK139','FILLEDINT']:m+='\n['+key+']: '+str(r/j['evidence_catalog'][key]['path'])+'\n'
assert len(re.findall(r'^\| C\d{3} \|',m,re.M))==151
p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');(r/'C001_C151_READ_COVERAGE.md').write_text(m)
print('Current6 roles recorded; old reports preserved;coverage54/32/31/97;new source interfaces recorded.')
