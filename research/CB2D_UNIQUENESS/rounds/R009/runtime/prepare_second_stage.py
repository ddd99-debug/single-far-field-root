from pathlib import Path
import json, hashlib, datetime, shutil

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'runtime'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
stages=['MAIN_001','A_001','B_001','C_001']
for stage in stages:
    c=json.loads((R/'dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
    assert c['exit_code']==0 and c['final_exists']
    assert (ROOT/'results/frozen'/stage/'FROZEN_MANIFEST.json').exists()
assert not (R/'SECOND_STAGE_PREPARATION.json').exists()

deliveries=[]
for role in ['main','A','B','C']:
    work=ROOT/'native'/('generation' if role=='main' else role)
    for stage in stages:
        if stage==('MAIN_001' if role=='main' else role+'_001'):
            continue
        src=ROOT/'results/frozen'/stage
        dst=work/'input/round2'/stage
        assert not dst.exists()
        shutil.copytree(src,dst)
        deliveries.append({'role':role,'stage':stage,'local_path':'input/round2/'+stage,
            'manifest_sha256':hashlib.sha256((src/'FROZEN_MANIFEST.json').read_bytes()).hexdigest(),
            'files':[{'path':p.relative_to(src).as_posix(),'bytes':p.stat().st_size,
                'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
                for p in sorted(src.rglob('*')) if p.is_file()]})
    note=ROOT/'input/COORDINATOR_SOURCE_SCREEN_001.md'
    dst=work/'input/round2/COORDINATOR_SOURCE_SCREEN_001.md'
    dst.write_bytes(note.read_bytes())

common=f'''这是同一个 CB2D-R009 的第二次实质研究/合流子回合；不是新轮，不重置时钟。activation={clock['activation_id']}；唯一T0={clock['t0_utc']}，HARD_END={clock['hard_end_utc']}。原problem/main/Goal不变，仍按第一次可见指令中的全部物理、身份、作用域和权限限制执行。requested gpt-6-astra/ultra；不启动任何模型/子agent/验证器，不操作Goal/Git/服务/权限。实际native main必须保持01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，其他角色继续自己的R009会话。

先查input/round2下的冻结清单；实际全文读本次承担的证明及相关准确依赖，旧同上下文完整读且hash相同可按账本复用。input/round2/COORDINATOR_SOURCE_SCREEN_001.md只是外层已读旧失败式索引，不是新数学结论。别人的RESULT不是承重证明。不得改动001任何文件；新稿用002命名，新的依赖图、账本和校验另编号，不覆盖001。无需再次做行政memory初始化或补写旧memory；此前被自动审批拒绝的memory_init/search动作本回合不重试、换通道或换模型。正常新数学文件写作继续，这不表示已写入native memory。

冻结首轮目前全部D级作者研究，未排除任何实际到达类。A已经把完整Phi核代入其分离壁值强迫预算，全部割线和半场端点恰好补回；不要把同一次代入当新攻法。MAIN的齐次迹距离障碍、强迫Gram与正参数源能量也没有被原collar迫零。B的真实返回是alpha逆*gamma*alpha，绕数(1,-1)相容；不能另假闭合或将两相配成模平方。C的实际单圆盘源只反检验候选增长引理，不是物理等数据反例搜索。

原k,d、单位p、实际两壁q/barq、完整E/Ec/J/log正则项、实际整数/切口/端点、全部共振核、隐藏流体、原S与原mu必须保留。原R005 C限定范围不提升；有限基底R有界非proper/全局有限支；P_hist=0只在整开弧可用；局部继续不消原mu。两张物理壁与原p必须真正进入新计算。不得用任意密度或新辅助入射散射代替原源。

本回合建议30–50分钟形成完整可核查的第二次推导，不等待时间用满；返回只结束子回合。目标仍是T/S/I级真实排除或减少物理义务；若只得D级须写具体失败式和精确未付项，不重述需要新定理作为成果。不自动扩写更高T阶/更多H_m/高层尾。新完整M/N2若出现由外层另派两名全新非作者全链重建。没有全原题blueprint不提交整题服务。输出PERSONAL_DERIVATION_002或明确对象名、RESULT_002、READ_LEDGER_002、STATE_DELTA_002、DEPENDENCY_GRAPH_002和CHECKSUMS_002；审查角色先保存不可覆盖的FIRST_REPORT_002。

'''
specific={
'main':'''你是唯一原二维数学main，亲自第二次合流而不是报告汇总。全文读input/round2/A_001/PERSONAL_DERIVATION_001.md、B_001/PERSONAL_DERIVATION_001.md和C_001/PERSONAL_DERIVATION_001.md，再核对自己001_v2。先写逐式跨稿核对，尤其A的反射坐标落入真实环域时的半场端点、B真实闭圈与C原源圆盘反检验。

然后亲自攻击一个首轮尚未实际计算的接口：同一S上实际外壁零卵形与一个有限层非退化collar的关联，能否把完整两相源跳跃转换成对你001强迫/迹障碍的额外限制。允许具体构造两点或反射点的伴随配对，但必须使用实际路径与全部历史，先证明哪些共轭/返回合法，再计算余项；绝不能简单把A现成核重新代入预算并宣布第二轮完成。A会从实际S构造壁间分离对象/局部Cauchy传递，B将检验两点完整源配对的闭合。你独立选择最有希望的新接口，不被该建议绑住。若它仍自动恒等，必须亲自执行一个实质不同的直接N2机制，明确原p在哪里被用了，保留原共振核并给出非零残余；不重复已有Green、同源辐射量、off-shell商或高阶消平面算子。允许真实承认未找到可付的全局箭头，但须先实算。请给出当前最强关系、它对哪一个实际对象有效、真正还欠的第一步，以及下一单一可执行决定。外层将在作者第二稿返回后再递送精确稿供最终合流。''',
'A':'''你继续原双壁固定源主攻。全文读MAIN_001/PERSONAL_DERIVATION_001_v2.md和B_001/PERSONAL_DERIVATION_001.md；C的圆盘反检验按是否采用增长路线决定完整读。你001的完整Phi预算代入已经闭合成恒等，不再重复。

这次请实际尝试从同一S的外壁物理零卵形、合法路径到有限层非退化collar，构造一个能在真实环域产生新壁间条件的对象：例如以实际Cauchy数据继续/反射构造分离函数，或以全源回转构造其强迫投影。不是假设已存在V，而是给出具体构造、定义域、边界迹、切口和体强迫。若用复杂S上的积分/留数，必须证明它得到物理Helmholtz解或准确非齐次项，且路径确实存在、没有假定S的一侧为紧曲面。MAIN的迹距离下界说明单用齐次逼近隔离内弧不可行，需说明你加入的实际零分量关联带来了什么。原q不是自由密度，原p不能被抽象拟合。

另一个可以自主取代的真实攻击是：由继续得到的实际内壁解析芽和原外壁Schwarz零芽，计算完整源传递的非局部约束，而非再证解析性。不要先要求分类全曲线。给出完整公式和具体失败式；如果构造只回到原单层势/同一Green恒等，请准确停止该构造，不给它新名字。目标排除实际collar，不能把建议构造本身当成果。''',
'B':'''你转向一个与001拓扑/消平面算子不同的具体机制。全文读A_001/PERSONAL_DERIVATION_001.md及MAIN_001/PERSONAL_DERIVATION_001_v2.md。以你已构造的同一S路径和反射sigma为基础，尝试计算两个实际点（或一个点与合法反射点）之间的完整源/伴随核配对，把两条原壁与两相同时留下。需要证明反射改变了哪个物理核/出入射符号、实际源弧、层整数和端点，而不是在混合点把#写成普通共轭。若候选Hermitian核/模平方只在真正反射点成立，就精确限定并保留由此增加的路径项。

具体要检验的是：这样的非局部两点关系是否给出比每点F1=F2=0、相同源量与相容返回更多的信息，能否进入MAIN的强迫Gram或A的分离预算。完整推导双点Green/跳跃后逐项审计，不能预设其正性或零性。若退化为自动恒等，展示完整抵消，识别缺少的实际源信息；可以改选有依据的直接N2机制，但不再扩写T的更高次、全同调分类或高层加权尾。你001已证的alpha逆*gamma*alpha保留，不假设它围出紧S区域。''',
'C':'''这次你担任A的新非作者针对性检查者，另保留独立数学判断。你没有参与A001推导。检查对象明确限于A_001/PERSONAL_DERIVATION_001.md里的完整环域切口公式、反射坐标落在真实环域时的半场端点、原p分离壁值强迫与完整缺陷预算；这是D级局部工具/方法失败分析，不是完整M/N2审查，也不审你自己的正源能量为独立成果。

先自己完整读冻结A001，并沿其实际引用完整读承重旧MAIN003/N2b或恢复端点原件；用自己计算重建切口符号、material/fluid法向、log单特征半场项、两相、m_minus/m_plus/nu实际整数、参考I_plus=p何时合法、光学常数和非零F(d)。特别检查b(t)落原内壁、y=bar(c)在环域的假设与原实际collar范围，别把外壁内部零支换为真实环域内场。检查预算代入是否真的全项抵消。保留第一份FIRST_REPORT_002原字节；若你补了新证明明确标为检查者新增且尚未再独立审查，不倒记成作者原证明。

可以读取MAIN/B001用于跨稿连接挑战，但不宣称它们全链独立验收。首报要明确接受的最强准确statement、限制、缺口与能否接到实际源排除。若发现实质错误，给精确位置和最小反检查。无完整一般分支不触发全题验证。你自己的001直接物理攻击范围保持，不因参与此审查升级。'''
}
rows=[]
for role,body in specific.items():
    stage={'main':'MAIN_002','A':'A_002','B':'B_002','C':'C_REVIEW_002'}[role]
    p=ROOT/'input/prompts'/f'{stage}.md'
    with p.open('x',encoding='utf-8') as f:f.write(common+body+'\n')
    rows.append({'role':role,'stage':stage,'path':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],
    'saved_before_dispatch':True,'roles':rows,'actual_input_copies':deliveries,
    'no_independent_acceptance_inferred_from_author_returns':True}
(R/'SECOND_STAGE_PREPARATION.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'roles':rows,'input_deliveries':len(deliveries)},ensure_ascii=True))
