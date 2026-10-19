from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';c=json.loads((R/'RUN_CLOCK.json').read_text())
common=f'''这是 CB2D-R009 的实际原生研究子回合，RH_MODE=RETHLAS_ONLY。先完整读取 input/USER_INSTRUCTION.md、input/TASK.md、input/MATH_AND_SOURCES.md、input/PROJECT_BINDING.json、input/RUN_CLOCK.json、input/MEMORY_CONTINUITY_LIMIT.md。原 problem_id=cb2d/CB2D-R001-20261016；data/cb2d/CB2D-R001-20261016.md 为不变原题，reference_dir=data/cb2d/CB2D-R001-20261016.refs。数学基线 a1d964c5e2ee721773036874f0d5c653997bcc5d；任务固定提交73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0。真实新 activation={c['activation_id']}，T0={c['t0_utc']}，绝对 HARD_END={c['hard_end_utc']}，不继承任何旧时窗/额度。不修改Goal/Git/服务/权限/共享配置；不得启动模型、子agent或验证服务，由外层保持 main加三角色。requested gpt-6-astra/ultra，实际后端权重身份 UNKNOWN。

本轮只在自己工作区新写 results/R009_ROLE/。旧轮引用在 refs/R008（input/R008_EXACT_INPUTS.json精确绑定）及已复制旧refs，禁止读取自己cwd外。按实际承重完整读正文和准确首报，先做索引筛选，不让每人重读八轮。已有同上下文完整读取且hash相同可如实复用；不要假报新读。原R008最终memory追加被自动审批拒绝，仍未完成；禁止换通道/模型/直接写库/重试补旧记录。用固定REPORT、MAIN005最终裁决与ledger恢复数学，不为持久化开恢复轮。新R009成果仅走当前原获准native接口，拒绝真实保存一次并停止该动作，正常数学文件继续。

保持原固定k,d、系数一单位平面p、所有实际q和两张完整原壁、两相、E/Ec/J/log/源正则余项、实际整数/端点、所有共振核、隐藏流体、原S与原disk角测度mu。UNIQUENESS_ONLY；不作辅助入射物理匹配、自由密度或参数优化。抽象反检查必须说明不是原物理实例。ph有体强迫；反射两弧不成为模平方；物理Jordan闭合不保证指定deck/根/germ闭合；外壁内零支不能替换原内场的环域继续。

精确保留R005 C原审查范围。R008 finite-base R界不等于proper/有限全局分支/普通mu零质量；whole OPEN P_hist=0不能由正测零集替换；实际Delta非零领圈若存在反而有原mu正下界。首要是原固定源对真实有限层领圈的不相容，或更直接完整M/N2/X2，不默认去制造更多局部工具。必须写明实际在哪一步使用原平面、第二真实壁或全局同分支关联。仅重写共同两壁源量/加权尾趋零不给新进度。

本子回合建议25–40分钟产生真实推导检查点，不因建议时长等待，不以返回结束整轮。第一方法受阻，至少实算一个实质不同的攻击；可未知但不能只有计划。逐步保存完整证明与失败式、精确依赖/读取hash、所需补源，分T/S/I/D等级与M/N2/X2/原题状态。输出PERSONAL_DERIVATION_001.md（角色可明确命名）、RESULT_001.md、READ_LEDGER_001.json、STATE_DELTA_001.json、DEPENDENCY_GRAPH.mmd和CHECKSUMS；不要覆盖旧稿，修订另编号。每个断点给当前最强公式及下一可执行计算。成熟完整分支由外层另派两位全新非作者全链重建；没有整题blueprint不提交整题服务，报告不冒充Rethlas/Lean认证。只在本回合结束返回，不自动下一轮。

'''
roles={
'main':'''你是同一原UUID 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf 的唯一二维数学main，亲自推导，当前不是只收集报告。完整读R008/REPORT.md、PROOF_INVENTORY.md、results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md及FINAL_CLAIM_LEDGER_005.json。你的旧全读承重且hash不变可按账本复用；本次明确重核MAIN001条件原mu下界与完整两壁源配对、MAIN002返回、MAIN003实际环域残余，避免再把共同量命名新约束。选同一实际S上的有限层Delta非零collar作为第一具体见证，以完整原内/外源和固定p实际计算新增约束，允许改走有依据直接N2。不要把wall/source解析性当作终点。若第一接口仅平衡，执行另一机制并保存完整未抵消项。A攻双壁完整源相容，B攻有限层整体关联，C独立物理机制并后续挑战；本回合先形成自己的完整PERSONAL_DERIVATION_001，外层会随后递送作者冻结原件供你全文合流。对可能的新关系清楚区分I候选与仅D反检查，给60–90分钟合流可操作问题而非泛泛需新定理。''',
'A':'''你是A，主攻原双壁固定源的定性不相容。先完整读R008 MAIN001_v2及准确R1/R2限定首报中承担的原mu/完整源范围，R007 B002_SOURCE_REGULARITY_ATTACK及R1准确范围；refs中索引定位。R008 MAIN005按范围读，MAIN003环域部分如采用则完整读全文。在真实已支付Delta非零混合领圈、原外壁零芽指定同一S上工作。完整历史 F_t=Xcal_0-i/2 A_t+i nu/2 B，保留两行原(q,barq)、完整p/p^{-1}及E/Ec/log/远弧；原外壁q_+亦须完整进入而不是换任意零弧。优先实际计算一个原双壁源全局相容接口（合法全源继续、实际闭合/全局测试等由你发现），准确判断它是否提供此前等数据之外的新限制。若只是共同源量抵消立即定位，改做一项实质不同机制而非再改写Green。目标S级实际非退化领圈排除或T级M/N2，无法证明也应留下具体完整攻击与可执行余项。不得自由选q,h或参考初值，不预设所有端正规、投影proper或全部内壁解析。''',
'B':'''你是B，主攻有限层实际关联的整体使用。完整读R008 A_RESUME_003/A004_FULL_DERIVATION、MAIN003/PERSONAL_DERIVATION_003及LATE_INPUT_ADJUDICATION、R1_FINITE_REVIEW_005准确首报/范围/承重重建；仅你承担这条全链重核，其他角色不重做。读MAIN001条件正原mu下界的准确假设。研究同一原S的连通性、原外壁物理零卵形曲线、完整两相、规范R与有界基底R共同对一个有限层实际collar产生的整体限制。须构造每条路径/闭圈和实际整数/分支返回；有限n不自动有限根、finitecover、proper、全局单值反射或可变形同调。不要再做高层尾或继续即零质量。可检验复对应的实际反射/源端与物理零卵形联系，若只能重得循环恒等式，则把第二攻击转向真正不同的直接N2机制并明确原p在哪里使用。wholeopen P=0若用必须完整读B002作者和R2范围，不能正测改开弧。保存具体推导，不按要求再造一个空间就结束。''',
'C':'''你是C，独立反攻击与不同物理证明角色。先完整读R008 C_001/DIRECT_N2X2_001.md及其明确未证范围（C的jet首报不审该自稿），MAIN005范围及R005 C相关依赖按需读取。你的首回合不等A/B：至少实质推导一个不依赖先完成M局部提升的直接N2/X2机制，可用真实比较域完整谱/迹、固定原流/源相关、二维工具；不附加简单谱、符号、无涡或全DtN，不能重复旧共振秩必要性/相同辐射矩阵作为矛盾。完整保留X2隐藏流体两场不同。可探索固定平面在真实比较单元上的额外矩条件/物理流约束，但不得把旧应力等式改名成果。首方法受阻换实质不同机制。A/B新关系成熟后外层会递精确稿供挑战，检查是否真多于等数据、同一S/原mu/源实现。抽象模型只反检验候选引理，不开展任何辅助入射散射或物理匹配。交付完整推导与失败式，而非等作者或仅列反对意见。'''
}
rows=[]
for role,body in roles.items():
 stage='MAIN_001' if role=='main' else role+'_001';name='MAIN' if role=='main' else role
 prompt=(common.replace('R009_ROLE','R009_'+name)+body+'\n');p=ROOT/'input/prompts'/f'{stage}.md';p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:f.write(prompt)
 rows.append({'role':role,'stage':stage,'prompt_file':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation':c['activation_id'],'saved_before_any_dispatch':True,'roles':rows}
(R/'INITIAL_PROMPTS_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,ensure_ascii=True))
