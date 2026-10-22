from pathlib import Path
import re

r=Path.cwd();old=(r/'checkpoints/cb-uniqueness-20261010t153933z_2610211447.md').read_text()
key=old.split('## 3. 关键定理：完整已知登记及未付桥\n',1)[1].split('## 4. 当前完整路线板',1)[0]
key=key.split('### 最新两个完整未接受对象',1)[0]+'''### 最新两个完整未接受对象与历史基线

**实际谱泄漏。** stage11a round10完整GM d1f604d887fa58ac，143605Z报告已读。Pi为真实R固定近1小负相位弧全投影；rho=||T*(I−Pi)f||与d=b−Z*Pi f等价到已付余项。hatd=(I−BG^-1L_tau)b_perp−BG^-1S_tau(Eps−tauI)a_B，d−hatd=O(t/sqrt(tau))。完整G^-1、异尺度epsilon、全部交叉项及近−1/旧负谱保留；即使第一项消失后项仍未付。目标速率未证未反驳，不gate。单向量H(tau)正预算已在原PROOF(39)，没有新下降或pure-p消费者；不追加同义轮。

**一般X完整谱源像。** stage11a round11，whole GM6e84a1061af6a48f，150138Z完整自然报告，AUTHOR_UNVERIFIED、未提交。任意假设存在的原不同CB匹配X对，完整O_j的全Dirichlet空间到共同材料内球的暴露层势像G已给作者证明：局部Lipschitz Rellich实现全L2 conormal、每个分量对侧暴露可见、两个连通材料分别延拓使G单射；V=V1直和V2，单侧支撑缺口令非零单侧源无entire延拓。实际u给Gu=p。若g*Ag=1且A≥0，则有效分量entire且rankA=rankA11=rankA22=rankA12≤min(m1,m2)，有限像锥闭及正确转置配对分离已付。sub55全文独立审读未见实质缺口，仅advice；混合秩一继续可行，无独立下游排除consumer。main保留whole对象，当前不为表示闭合gate。没有假设filled K内部连通、hidden有限/相等或全局H2。

**准确历史基线不是本次新fact。** C020指定全E entire分类/附加几何全核排除；C029 C3近B_(4/k)光滑非球且允许非解析参考体对任意合法竞争体唯一；C054点态Green/Poisson实秩二及原指定正面范围；C084全filled分量重组/单活动块；C087两个分别原审请求；C093–95同原p全部有限远材料、局部解析双壁inverse和联合度数闭合；C096/97拓扑/完整ports；C131最终T036必要匹配蕴含、M006纠正；C136–151已付后继机制均按ROUTES/精确卡保留高可信。未登记不等于不成立；本次新增承重调用才做必要gate。C043/C066仅main原RESULT新读，C066完整P/原审在途；不由摘要预支。逐C本人/助手/证明/审查范围见151账本，不说151全懂。

'''
ids=set(re.findall(r'(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])',key))
# Administrative existence check only. GM IDs are explicitly distinguished in text.
gm={'d1f604d887fa58ac','6e84a1061af6a48f','9bb7a1c88f2ff1b2','6c00b8bad05a46f5','6f9f3ad34587bf81','b4f09e21f7984d5f','203cfa6e622bfa5d'}
missing=[x for x in ids if x not in gm and not (r/f'fact_graph/facts/{x}.md').exists()]
assert not missing,missing
text='''# 一般三维CB唯一性：完整候选消费者与历史范围事件检查点
Timestamp: DRAFT

## 1. 固定目标、触发与证据时点

触发：15:15:31控制后，一般X完整源像首probe与独立审读均完成；决定保留整候选、不因表示闭合自动gate；C029/C054/C087/C131原正面范围实质恢复并纠正简称。持续Goal/固定问题/模型账户不变。以下完整引用固定PROBLEM，不缩为特殊类。

'''+(r/'PROBLEM.md').read_text()+'''

## 2. Verdict与当前证明架构

一般CB及其SC推论未证明。已接受e069给原不同CB对的严格N或有限暴露有理角X二择；真正还缺的是同一完整原p源的不相容，不能以局部解析、有限维或整个源表示代替独立比较。N保留实际p与平滑余项关联；X保留所有hidden和两侧实际源干涉。P与原子filter提供新的完整技术输入，未让最终排除自动成立。a11新全谱源像有非平凡接口，但mixed rankone仍存活；无消费者时不以增加facts为目标。

## 3. 关键定理：完整已知登记及未付桥
'''+key+'''
## 4. 当前完整路线板

'''+(r/'ROUTES.md').read_text()+'''

## 5. 最近两小时及自上一检查点的进展判断

此前P gate已付fa824，daf802已付实际原子滤波，两项技术仍为modest but real progress。自1447检查点无新接受fact。单向量预算确认为既有式，未支付a10实际泄漏；不将有限K惯性数换成R谱源投影。N中央独立pure-p比较为lack of progress。

上一a11首probe得到完整全空间源像、核单射和单侧entire禁阻，并完成独立advice审读；这是新的结构理解，但在一般X排除上仍lack of progress，因为实际混合秩一没有被排除。有限锥闭性和T036都没有新consumer；决定不继续堆表示/PSD引理。

历史阅读有modest but real理解进展：C029的非球非解析参考类对所有竞争者不是仅球/近邻对；C087完整源、定量有限修正、profile排除与signed-spectrum各有准确范围；T036纠正无条件不可能读法；C054原点态rank机制有效但不等于全壁rank。历史原审作为高可信基线，不叫本次新证明。覆盖表只记录可证阅读，不预支151全理解。新N/X架构综合及C066原方法阅读尚untested，不能因配置改变计数学进展。全项目尚无主目标难度已显著下降的证据。

## 6. 危险的推断与反检验

全E源帧、角滤波、实际谱泄漏、pure-p消费者是四件不同事情；不得交换频率/截断极限、除未知小相位、删Schur项。全kerQ与真实壳核不同。向量恒模不强迫每分量单plane；单侧entire禁止不排两侧mixed rankone；内球entire germ与出射层势外支不是同一跨源延拓。G单射应经两个连通材料证明，不假设filled内部连通或hidden相等。C131 T036只迫同数据，不能与已经同数据的X矛盾。C087两个复monopole不是任意两壁或有限distributed torus源。C054点态实秩不是全壁匹配控制；泛型参考体不是任意CB。

R019早期辅助entire族与最终原p+共同远材料分别保留，任何普适源不可能断言先过它们的准确范围反检验。C029已付非解析参考类不能被缩掉，但无零点/第二谱界不由拓扑免费获得。rank0临界集和体积分倍增不排rank1零面。原审查的阅读不能传给本次读者；作者sidecar/实际fresh/独立非作者审查要分开。C131无服务提交不等于其两独立原审结论无效。

## 7. 缺失桥与精确返回条件

N：针对原严格嵌套、同一原p实际场及全E，需一个独立源限制排除q_+[p]属于实际N_+E，或付实际外响应消失且与正内返回不相容的比较。谱技术若要消费，须先付完整BG^-1S_tau(Eps−tauI)尺度控制以及纯p专属独立预算，不以source convergence本身替代。无新较小成熟worker命题。

X：针对原有限暴露有理角、任意hidden的实际pair，需一个几何/解析限制排除完整G像中的原p混合两侧表示；目前PSD松弛、有限锥分离、T036和单侧entire都未付。新consumer必须说明哪一步使用CB完整连通及原p，且不将未知infeasibility当已知separator。全周期ODE路线只在取得真正全forcing源关系后返回，不再加有限q行数。

其它parked路线逐一保留ROUTES返回条件：C136需全E不变/真实source交织，C137需独立两误差预算，C142需已付复域逃逸全预算，C149–151需累计域宽/非null角/位移而非再做局部接触。禁止回退历史前沿或重复别处C158在途工作。

## 8. 当前思考与下一步分配

main判断下一步应先从失败的共同原因中找不同独立输入，不能让representation技术取代一般目标。sub57比较N的真实全局关联与历史正面输入；sub58比较X的几何/闭圈/全源新机制，范围正交；sub56恢复此前未读C066完整有限annihilator和真实场传递的原证明/原审，检查对称/单球如何真正承重；sub55只把三份已完成阅读回执纳入草稿。既有助手单个续接，无新角色。

stage11a/n已自然收束，最新报告全文已读。两证明容量暂不配重复恒等式：a11暂无独立consumer，P后真实泄漏/纯p比较未付。出现有根据的不同probe立即写完整TASK、assign成功、回读一致、单个start，不等待时钟。若只有无输入的新名字，诚实记录未成熟而继续背景/机制思考。N/X仍持续探索，未自行park或blocked。下一控制15:45:31 UTC；下一四小时macro18:15:31 UTC，原锚点10:15:31不变。

## 9. 操作者状态问答与保留事项

无需新许可。用户逐字询问已按human-interaction保存；watch计时由运维回执确认完成，main不冒称另行实现。不能说C001—C151全部结果已了解：15:07已发布账本31个ID至少一模块、23个助手原证明、21个原审、120个未知；三个完成卡正在并入，按实际出版时点另更新，不以本检查点预报数字。main仅读卡与明确指定原件，助手原P范围逐项列出。历史完整且有原审查者继续高可信，不默认全库重证。固定PROBLEM及human-closed构造不变，不外发、发布、换模型/账户或重置Goal。
'''
d=r/'.checkpoint-drafts/current.md';d.parent.mkdir(exist_ok=True);d.write_text(text)
assert text.count('Timestamp: DRAFT')==1
assert all(f'## {i}.' in text for i in range(1,10))
print(f'Draft complete: {len(text)} characters; {len(ids-gm)} inherited fact IDs exist; no new fact claimed.')
