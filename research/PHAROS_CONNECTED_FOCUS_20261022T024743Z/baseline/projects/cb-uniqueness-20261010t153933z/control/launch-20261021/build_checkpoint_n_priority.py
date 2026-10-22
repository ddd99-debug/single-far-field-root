from pathlib import Path
import re
r=Path.cwd()
old=(r/'checkpoints/cb-uniqueness-20261010t153933z_2610211526.md').read_text()
key=old.split('## 3. 关键定理：完整已知登记及未付桥\n',1)[1].split('## 4. 当前完整路线板',1)[0]
key=key.replace('C043/C066仅main原RESULT新读，C066完整P/原审在途；不由摘要预支。','C043 phase031与C066 phase060完整P/原审现已由sub55/sub56读完，main全文读卡；精确正面下界/上预算与全场合法传递已恢复，不再仅RESULT。')
key+='''
### 新恢复的历史正面承重机制（高可信原审，非本次fact）

C043 phase031：对共同B_L内、B不包含于A的同数据实际pair，真实零延拓u_A满足 ||grad(u_A-p)||+k||u_A-p||≥sqrt(3π²/(16k³))/(2L/π+1/k)，不需小容量、节点正则或归一化。容量恢复与全outgoing逆给另一独立小容量上预算；远部非零先控制任意竞争体，严格包含时换锚仅用集合capacity单调。原S/P180行及完整原审由sub55读。C137原ell0(p)=1、ell0(G0E0)=0及两项完整源/PDE误差与原p实际响应乘积预算已读；基础Lemmas1–2、实际原审正文正定向补，不能把原ACCEPTANCE sidecar算review全文。

C066：全E精确角annihilator传播到实际外域；安全截面/完整角弧、横向PDE、轴patch和全Cauchy匹配后才消单个偏轴球源，再以原p和扫出开零集矛盾。覆盖轴向与任意重数，指定旋转A/B加分离球，非当前CB材料类。C046 phase035：完整指定球面带从实际两壁导出有限角支撑和逐模态相位，再对原U施具体旋转多项式并沿真实G_j传播；不用先让全Dirichlet E不变。C070 REQ1：真实破缺双重谱族仍以全阶角度界+收敛PDE延拓覆盖全部共同支撑，合法消全Cauchy源；另有固定模板/分离/双Lipschitz预算的实际紧族相位裕量和室谱误差下界。C103最终submission02：精确实际轴向奇偶谱界、全CFIE连续性、两中心逃逸方向和全源矩给指定近参考镜面对称壁类排除，t=1含原p。均按所读完整/指定模块保留，未变成一般N/X。

三个bounded历史screen其余每C仅RESULT；新增18个摘要ID及C046/C070/C103原P/原审指定范围待并入逐C账本，不预支整轮理解。已有根账本15:47为36/28/26/115；主代理个人原P覆盖不因读卡增加。
'''
ids=set(re.findall(r'(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])',key))
gm={'d1f604d887fa58ac','6e84a1061af6a48f','9bb7a1c88f2ff1b2','6c00b8bad05a46f5','6f9f3ad34587bf81','b4f09e21f7984d5f','203cfa6e622bfa5d'}
missing=[x for x in ids if x not in gm and not (r/f'fact_graph/facts/{x}.md').exists()]
assert not missing,missing
body='''# 一般三维CB唯一性：用户N优先与C043/C137实际首探针
Timestamp: DRAFT

## 1. 固定目标、触发与证据时点

触发为用户明确方向命令：“那就让 main 优先攻坚严格嵌套路线，重点吃透并利用 C043、C137 的历史成果，看看能否推广到一般情形，同时保留暴露交线路线并行推进，避免重复研究。”这不是状态问题。两个入口全文已读，INSTRUCTIONS原话/完整转达与GUIDANCE已更新，N_PRIORITY_C043_C137_ACK_20261021.md记录实际两proof及四helper任务。持续原Goal，不设新期限，四小时锚点不重置。以下逐字引用固定PROBLEM：

'''+(r/'PROBLEM.md').read_text()+'''

## 2. Verdict与当前证明架构

一般CB/SC未证明。e069给原不同匹配对N/X穷尽；N当前优先，但两路仍缺独立原单位p的全源不相容。C043现恢复不依赖小容量的物理距离下界，C137有独立参考测试与真实两误差/响应预算，不能以“特殊范围”省略其正面机制。新机制分为非空参考上的容量缺陷转移，以及同一合法光滑映射上的有相位完整伴随缺陷比较。都只是首probe，未获得新一般源排除。X保留C046局部actual-field传播输入的真实并行调查。

## 3. 关键定理：完整已知登记及未付桥
'''+key+'''
## 4. 当前完整路线板

'''+(r/'ROUTES.md').read_text()+'''

## 5. 相对1526检查点及最近两小时的进展判断

N的P与原子filter已接受的技术进展保持modest but real，非这次新功。1526的独立N/X全局架构调查都自然完成，没有得到新源consumer，一般N/X中央缺口仍lack of progress。X whole source-image候选保留未验证，mixed rankone未排除，不重复表示gate。

历史恢复有modest but real理解进展：C043下界不要求small capacity；其独立上界及任意竞争者/换锚完整成立。C066、C046、C070、C103分别已付真实域传递、局部具体微分作用、收敛全场/实际紧族相位及全源变域响应，不能再统称“尚未物理化”。这些均为历史既有成果，不是本次新证明。具体源卡与原审/本人阅读边界已保存。

用户新N优先命令已实际落实为两N证明首probe与三N支持角色、一个X角色。两新worker问题尚untested，尚无新数学结果，不能将分工调整判作推进。一般项目的独立原p排除仍lack of progress；下一评估看新的估计而非产物数量。

## 6. 危险的推断与反检验

容量对称差控制与C4控制不是简单强弱关系，薄层可保留正容量；zero volume不等于zero capacity。非空参考的空间恢复、单个场连续性、完整逆统一性、两壁源分别转移是不同接口。引用一个已独立排除的固定参考gap合法；从当前未知pair定义gap再证明它正是循环。source-test转移可能要安全core/collar，不能从capacity小擅自忽略跨隔离区域的细缺陷。局部不匹配邻域不可自动串成任意CB覆盖或匹配路径。

C137两误差项必须同时保留；取绝对值前的相位可能有帮助，也可能只重现Green/optical等价式。全伴随必须保留内核投影、接触/壁项和完整原p载荷；单体被动性不赋相对差符号。C043上界是实际u-p，不是P/filter近似误差。C046实际角频率有限依独立整圈几何，不能由4cd有限维得到；X hidden和mixed rankone仍保留。

R019完整早期辅助entire与最终same-p远材料分别参与反检验，不能去掉h/t载荷或共同源。C045临界圈、C049/50多相实际响应和C068保质量/有界场的闭口极限，只按原准确范围约束论断，不新增构造或推为当前CB反例。原review文字未读仍未知，不等于无审/假命题。main读卡不变成本人读原proof。

## 7. 缺失桥与当前首probe

N-capacity：闭对称差cap小是否对固定非空已排除参考提供全actual-p响应及分别双壁source/test的合法转移？无全局C4映射时，何种共同core/collar或其它条件真正必要？可用输出是完整原p证书和独立常数；仅标准FF连续性须如实定级。全一般N仍需更大范围的独立预算。

N-signed：在C137原合法map框架，合并kernel/normal/area差和G0R0方程残差后，经全adjoint能否得到独立于匹配的方向性严格界？若残项无符号，明确保留，不用标量改名。两probe不得互相偷用未证结果。

X：C046局部actual-field恒等式能否有合法定量误差/传播/原p预算替代其精确球面角支撑？现fullforcing、全角尾、实际response和p-preserving分量仍是未付输入。仍不得删hidden或假设源像mixed rankone不存在。

其它原子/复域/符号/源面/全operator路线全部沿完整ROUTES返回条件保留，未因N优先静默弃置。C149–151已付后继不回退成first-contact缺口，当前别处C158不接管。

## 8. 当前思考与后继决定

main选择两个互不重复的N first probes：一个改变控制几何的方式（容量/弱域），一个改变实际残差估计方式（先保signed相关再adjoint）。它们都可能只澄清限制，故TASK要求完整定理或精确障碍并自然报告，不循环重写恒等式，不自动gate。需要原始承重调用时只作必要whole gate，历史完备结果不整库重证。现有source reader和primary literature reader负责缺失信息，独立architecture helper帮助评价究竟去掉哪项旧假设。

X实际保留一个正交local-field机制调查；用户并未关闭X或将其结论视作次要目标。下一控制16:15:31、macro18:15:31 UTC；新事件检查点不重置四小时锚。根据实质结果自然续接，保持6研究/总8模型/单在途review上限。

## 9. 操作者事项与报告边界

无需新许可，用户N优先已执行。根ACK给实际TASK交付/历史复用/去重及X并行；没有未用研究容量。原目标/模型/桌面账户/human-closed/外部发布边界未改；无新Goal。N/X穷尽性与路线比较先前已如实回答，当前命令是随后明确改变优先级，不与状态问答混淆。

C001—151仍不能说全部了解，已发布账本与三份新实际阅读卡分开；只按实际证据逐C更新，不默认整库重读或重证。主问题未关闭，不将回执或单轮结束当Goal完成。
'''
assert all(f'## {i}.' in body for i in range(1,10))
assert body.count('Timestamp: DRAFT')==1
(r/'.checkpoint-drafts/current.md').write_text(body)
print(f'Completed event draft; {len(ids-gm)} inherited fact IDs exist; 9 sections; {len(body)} characters.')
