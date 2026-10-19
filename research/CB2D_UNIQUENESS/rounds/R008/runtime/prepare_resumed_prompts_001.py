from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';rows=[]
auth=(ROOT/'input/RESUMPTION_AUTHORIZATION_001.md').read_bytes()
notice='''控制续接说明：另一三维聊天误写二维EARLY_CLOSE，于2026-10-19T02:25:04Z中断本轮A第二稿和R2；原main第二稿此前正常完成。用户已明确回复“通知三维聊天并继续 R008 原剩余时窗”，纠正消息已真实发送，同一Goal已由受支持接口恢复并读回。所有中断证据保留。
本次只在同一 activation=CB2D-R008-20261019T012024Z-5719b519 的原剩余时窗继续；T0=2026-10-19T01:20:24.343136Z、HARD_END=2026-10-19T07:20:24.343136Z，绝不重置或补时。独立收尾已在runtime/resumption_001重新武装，作者不用操作它。只读cwd内input/RESUMPTION_AUTHORIZATION_001.md、原NEXT_TASK/PROJECT_BINDING/RUN_CLOCK及需要的完整正文。原固定k,d、单位平面波、两相、全部实际源/原壁/余项、层数、共振核、隐藏流体保持；不继承旧标签替代证明、不以正测集代开弧。UNIQUENESS_ONLY，不做辅助物理入射或匹配优化。
同一gpt-6-astra/ultra配置，不改账户/付费/权限/配置/服务/Goal/Git，不启动其他模型/子agent/验证器。容量中断不是数学拒绝；如本次仍明确容量失败，保存已有文件，不自行重试换模型。所有新稿用新编号，既有稿件、冻结首报和真实日志不可覆盖；native append-only memory使用同一problem_id。没有完整原题blueprint不提交整题验证。子回合返回不等于R008结束。

'''
def save(role,stage,body):
    folder=ROOT/'native'/('generation' if role=='main' else role)
    ap=folder/'input/RESUMPTION_AUTHORIZATION_001.md';assert not ap.exists();ap.write_bytes(auth)
    p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(notice+body,encoding='utf-8')
    rows.append({'role':role,'stage':stage,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
save('A','A_RESUME_003','''你继续自己的同一原生A作者上下文。A_002是被外部误停，不是正常完成或数学失败；已保存的A003_FULL_DERIVATION、PHASE_LOCKING_CHECK、RESEARCH_LOG在外层冻结，最终RESULT_003/READ_LEDGER_003及自查尚未交付。先从自己的实际断点完成全稿自查、依赖和scope，再给真实新编号作者结论；若发现错误保留原稿并写A004修正，不能把当前草稿说成先前已验收。
主控正在阅读这份明确标记中断的冻结草稿；你须具体核查高层数真图、Delta分叉、P/A/v及h'的开弧适用前提、物理相位锁定、同一S与整数、非全局有限度、单源解析继续的域桥接。尤其论证“任意高层聚点给出一个实际解析源点”是否足以控制原聚点；点依赖的解析半径不能自动给统一邻域。相位非恒定只在真正开弧上适用，不能在可测集合或单点代用。
不因自查完成就声称一般M/N2；你完成的若只是有限角点高层排除，也须保留坐标无穷、奇异/非正规到达和原mu。完整源、固定单位波原位保留；不得从旧基于好角点的结论扩成混合端极限。第一次推断有缝隙须实际修正或反检验，不机械增加辅助引理。
本次先完成被打断的成熟对象，建议25–40分钟内按实际进展返回；不凑时长。输出新RESULT_003或更高编号、完整正文/真实失败、READ_LEDGER_003、STATE_DELTA_003、依赖图和SHA256，全部在results/R008_A。不是外部非作者审查，不给自己新增证明独立接受。
''')
save('R1','R1_MU_REVIEW_RESUME_003','''你是同一原生R1非作者审查上下文01a151df-42b4-7e50-b7f6-a96ddcc74aaf。你原R1_MU_REVIEW_001在02:01:34Z遇到Selected model is at capacity，未生成首报；此前准备的RESUME_002未派发。现在已充分间隔，用户授权误停恢复，此为唯一同模型同上下文有限续接，不是新审查身份。若再次容量失败，不重试。
严格延续下面的原审查对象和独立性。不要读取R2意见、新作者稿或任何其他审查结果；只从自己的READ_EVENTS和已读原件继续，未读完的承重依赖必须读完，已读未变材料不重复通读。保留原部分记录。FIRST_REPORT_001尚不存在时才CreateNew；如果发现已存在先核对，不覆盖。注意源正文版本边界，不用不存在的早期版本冒充已读。

'''+(ROOT/'input/prompts/R1_MU_REVIEW_001.md').read_text(encoding='utf-8'))
save('R2','R2_AUDIT_CLOSE_002','''你是同一原生R2独立审查上下文01a151df-3308-7fa1-9114-e63c7c7387a2。此前在02:24:36Z真实冻结FIRST_REPORT_001、REVIEW_SCOPE_001、BINDING_001，随后被外部误停，未正常返回。保留这些只读原件及实际时间，不补造此前完成事件。本次先完成已有审查的文件/引用/哈希与真实memory核对，确认scope准确后正常返回；不开始新的数学审查对象，不接收另一审查者意见或新作者稿。
若发现首报仍需修正，只另写编号ADDENDUM_002及新绑定，不能覆盖已冻首报。RESULT_001声称CHECKSUMS.sha256已覆盖，但实际中断时是否生成须核对；补齐时记录本次新时间。不要把模型turn正常返回当作整题验收。所审仍仅MAIN001_v2的条件性原mu下界、完整源配对及依赖，完整M/N2/X2/原题未证；没有外部服务/Lean认证。自己的READ_LEDGER/实际完整阅读与原首报没有覆盖的范围如实保留。完成后给精确最终范围和新补充（若有），建议5–15分钟，不机械耗时。
''')
save('main','MAIN_003','''你仍是同一原生二维main 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf。MAIN_002已正常完成，完整PERSONAL_DERIVATION_002_v2与CONFLUENCE_002_v2保持作者级。外层已递送input/inbox/A_002，是被误停时的全部A草稿（A003_FULL_DERIVATION等），不是最终验收稿；A正在原上下文完成自查。input/inbox/R2_MU_REVIEW_001包含停止前真实冻结首报，未有正常终端返回；R2只补完自身审查收尾，R1恢复其容量中断，不提前声称两份完成。你可完整读取R2首报并亲自裁决其精确MAIN001范围，不能扩到MAIN002或A003。C001对旧MAIN005 jet的限定首报已收到，不需重新增列Hm。

请亲自从完整正文合流你单解析源面角点屏障与A003草稿，核查有无相同证明或不同前件，并按真正证明付清程度选下一实质攻击。主要资源仍放原mu的全局实际源限制或完整M/N2，不以越来越多局部必要条件结束。你的新单源面屏障尚未经独立审查；必须准确标记，不能在公开结论中当已接受前件。可据它进行明确条件的探索，同时检查其完整域桥接和异常集前件。

优先实际检验你自己已选择的新输入：在一个已付物理继续的紧正规源弧上，另一坐标无穷处的完整两相源纤维、真实层数与原加权到达尾之间的约束。不要从普通mu(坐标无穷)=0推出加权缺陷为零；不要把A的全mu移动极点矩直接限制到一个子事件而漏掉补集。完整p与p^{-1}、E/Ec/J、实际log和n必须同时保留，源指数型上界与原plane主项支配须处理Stokes/抵消/整源零点，不能只选一条好射线代替实际轨道。若A已合法排除更多有限角点，先核查再使用；仍不等于M。

第一新攻击受阻后，选择一个确有不同信息的原源全局攻击（例如将实际可延拓源弧与完整两壁Cauchy约束关联），实际算出关键式与第一缺口；不重新派已算完的周回绕数、反射带宽同号或全角相同残余。保留未返回、源割线/跳跃、Delta退化、角点/无穷、全部共振和隐藏流体。外壁内零支仍不能替代内障碍环域场。不要等待网页下一公式，不要求万能任意源解析逆。

保存PERSONAL_DERIVATION_003、CONFLUENCE_003、RESULT_003、真实读取表/状态增量/依赖/失败和hash，追加原生memory。约40–70分钟按实际推导形成下一数学检查点，子返回不结束R008。若得到完整M/N2候选，冻结精确完整陈述/证明/全部依赖，外层安排两位新非作者全链；没有完整原题blueprint不调用整题验证。所有层次单列，原C的同源/S/mu准确范围保持。
''')
(R/'resumption_001/PROMPT_PREPARATION.json').write_text(json.dumps({'prepared_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'no_dispatch_yet':True,'stages':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows))
