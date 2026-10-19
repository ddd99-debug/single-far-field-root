from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';c=json.loads((R/'RUN_CLOCK.json').read_text())
common=f'''执行 CB2D-R010 原生研究第一阶段，RH_MODE=RETHLAS_ONLY。完整读取 input/USER_INSTRUCTION.md、TASK.md、REVIEW_AND_SOURCES.md、PROJECT_BINDING.json、RUN_CLOCK.json、FAILURE_AND_PERSISTENCE_LIMITS.md。原题 data/cb2d/CB2D-R001-20261016.md 必须全文读；reference_dir=data/cb2d/CB2D-R001-20261016.refs；精确字节/固定ref见input/EXACT_INPUTS.json。沿用同一problem_id=cb2d/CB2D-R001-20261016。activation={c['activation_id']}；T0={c['t0_utc']}；HARD_END={c['hard_end_utc']}（北京时间21:44:08）。不重置时钟，不追求用满时间或额度。requested model gpt-6-astra/ultra，实际backend权重UNKNOWN。

用户明确本轮主攻完整非嵌套X2比较图，直接N2竞争；M不是唯一必经方法。所有q来自同一原材料与预固定k,d、系数一单位平面p。保留全部原壁、两套源、两相、源正则余项、全部共振核和隐藏流体。只在共同无界E上U1=U2；隐藏共同流体中两套场不同。UNIQUENESS_ONLY；不开辅助入射的物理散射/匹配、自由密度或反例优化。抽象引理反检查必须明确不是物理实例。不能删ph体强迫、把反射弧配对变成模平方、把局部继续/有界R/有限层变成proper或mu零。

只写自己cwd的 results/R010_ROLE/，禁止读cwd外、Git/Goal/服务/权限/共享配置变更；禁止嵌套模型/agent/验证服务。外层保持原main加A/B/C，作者先独立推导，成熟完整分支才由两名新非作者全链重建。没有完整原题blueprint不提交整题验证。保留memory/search既有拒绝和缺失，不调用这些操作重试或补写，不直接写memory库、不换通道；本轮数学状态由固定文件与新可见稿恢复。

先依EXACT_INPUTS作索引/范围筛查，再全文读实际承重证明与依赖、勘误和审查范围。R001有限阶、暴露几何、完整比较单元的准确源都已在refs/R001；需要缺失依赖请留下具体SOURCE_REQUEST，协调者复制固定原件，不凭旧accepted标签。各人的read ledger注明完整读取/复用旧已读/仅索引；不能以hash计算冒充全文读。不要重复遍读九轮。

新相位Theta=q/barq的有限阶光滑延拓只是未验收局部起点，不是新成果。边法向符号与顶点实际jet须逐项核对。非恒定不等于非零degree，不可假定单调；gcd>=2、有限Jordan胞腔、谱重数>=2及强制涡点是旧必要性，不是全图排除。R009反射校正闭合冻结为默认路线；不要原样再派“g与原源不相容”。只有明确新输入才申请重开。

本阶段建议30–50分钟内产出实质检查点（无须等待时钟），总T0+90分钟合流。必须实际计算至少一个完整攻击；首法受阻后继续有不同输入的攻击，不能仅给计划、改名空间或列需新定理。持续保存推导/失败/第一未证步骤。输出 PERSONAL_DERIVATION_001.md、RESULT_001.md、READ_LEDGER_001.json、STATE_DELTA_001.json、DEPENDENCY_GRAPH.mmd、CHECKSUMS，并附一页 KEY_FORMULA_001.md：具体实际对象与关键式、较旧稿新增约束或确切失败推断、下一步尚未使用的真实原壁/原源输入。T=完整分支；S=准确实际类排除；I=新定性源约束；D=局部工具/失败诊断，分开M/N2/X2/原题状态。若没有T/S/I要坦白，但仍完成实际攻击。作者结束只是阶段交付，不是整轮结束；不自动开下一轮。

'''
roles={
'main':'''你是原UUID 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf的唯一二维原生main，保持历史。先全文恢复R009 REPORT、REPORT_SCOPE_NOTE、PROOF_INVENTORY、REVIEW_SCOPE；MAIN004、MAIN002实际矩与MAIN005若已同hash完整读可准确复用旧read ledger，不重做已完成闭合。亲自全文读R001完整比较几何、两相阶数、勘误与准确审查范围。不要只等作者：以X2全图为自己的对象，研究两套原q在每个真实胞腔与外包络之间是否有此前未用的兼容约束。你可独立计算全图的源/jet/流/谱接口，但必须指出原预固定平面在产生排除的哪一步使用。A主攻实际全图边/顶点相位与高阶源匹配，B独立主攻全图两源及外部源关联，C直接N2竞争。不要提前假设他们会证明某一结论。本阶段保存自己的完整推导；随后外层会递送作者原字节供全文亲自合流。若相位/拓扑只返回恒等式，转向具有不同实质输入的全图机制。目标完整X2或N2优先，不能以新增局部相位符号为终点。''',
'A':'''你是fresh-context作者A，主攻一般X2的完整物理比较图与原实际源。初始包只有原题、准确R001承重几何/两相/原源、当前失败表；不读九轮混合历史。全文核对ACTIVE_FILLED_CELLS、EXPOSED_GEOMETRY、BOUNDARY_JET、ROOT_TWO_PHASE_CONTACT及ERRATA、ROOT_ADJUDICATION与对应准确首报。先从每个Q_j胞腔边的真实法向/原q标签，完整推导暴露切换点的全部可用jet匹配，计算Theta的跨顶点接续及其对全图的实际限制；局部标准延拓本身只作起点。研究是否还存在原两相更高阶兼容条件、整体闭合约束或原源定性限制，能排除完整比较图或准确尚未排除类。不得把局部角/degree/涡点计数冒充矛盾。角点两场jet相同不自动物理穿壁延拓，完整隐藏流体不丢；光滑原壁不添解析性。若此机制只给拓扑恒等式，明确算完剩余量后换一条真正不同的实际全图攻击，不为终端成果添加强假设。''',
'B':'''你是fresh-context作者B，独立第一推导，不先看A或main稿。主攻完整X2全图的两套原源与固定外源相容性，不能只改写单个胞腔谱重数。全文读R001 ACTIVE_FILLED_CELLS、实际有限阶/暴露几何所需依赖、ROOT_FULL_SOURCE_RADIATION、PLANAR_STARTING_IDENTITIES及准确勘误/审查范围。可由W1-W2的完整零延拓、填充包络W*、全部胞腔和隐藏交叠构造精确源关联，或自行选择不同全局机制；必须使用两真实q和原p，保留所有体项/边界项。目标是新定性源限制或实际排除，先判断所获式是否仅为既有Green/光学平衡，不能靠强行取单源对角或全DtN替换单列。你的第一攻击与A相位路线独立；如第一法只同义平衡，接续具有不同实质输入的第二法。允许未知开始，但不以“需要源排除定理”结束。若认为任意原场具有某种增长/单调，先核验全源正则余项和完整入射，不作新物理匹配。''',
'C':'''你是fresh-context作者C，保留一条不需先完成M的直接N2竞争，兼后续非主导反攻击。全文读R009 C001/PERSONAL_DERIVATION_001的实际比较域/完整正resolvent/能量失败以及R008/DIRECT_N2X2_001；需要源依赖从R001目标文件读取。不要重跑圆散射或包装已失败支撑增长。选实际严格嵌套环域A=D+\clD−、实际U−与两真实法向，保留完整Dirichlet核与原外圆源。尝试一个将原预固定单位平面与双壁本征场关联的新机制（或有根据直接X2路线），把原p真正用在准备得到矛盾的步骤，不能仅在定义中出现。有限维核不等于单个平面Dirac列不可能；不能假设全Herglotz入射、无共振或两流函数常数相同。首法受阻须实算不同攻击，而非等待A/B。随后可对成熟新稿作非主导挑战，你自己的新增证明不自动被独立验收。'''
}
rows=[]
for role,body in roles.items():
 stage='MAIN_001' if role=='main' else role+'_001';name='MAIN' if role=='main' else role
 p=ROOT/'input/prompts'/f'{stage}.md';p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:f.write(common.replace('R010_ROLE','R010_'+name)+body+'\n')
 rows.append({'role':role,'stage':stage,'file':str(p),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation':c['activation_id'],'saved_before_any_dispatch':True,'roles':rows}
with (R/'INITIAL_PROMPTS_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps(out,ensure_ascii=True))
