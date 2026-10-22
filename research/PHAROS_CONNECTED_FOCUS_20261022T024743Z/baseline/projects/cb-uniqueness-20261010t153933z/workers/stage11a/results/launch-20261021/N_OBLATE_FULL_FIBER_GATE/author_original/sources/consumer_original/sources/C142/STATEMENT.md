# C142 — exact T_ell statement and hypotheses

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY.
Activation C142_20261015T170717Z. Complete author candidate, independently
unaccepted. The ten-hour upgrade and current user instructions supersede
historical scheduling text in the original input; the mathematical target
and every hypothesis remain unchanged.

In the stipulated sound-soft scattering problem, fix any real k>0, real
unit direction d, center c in R3, real orthonormal principal axes e1,e2,e3,
and positive semiaxes a1>=a2>=a3>0. Let

    E={x: sum_i [((x-c).e_i)^2/a_i^2] <1}.

For the SAME coefficient-one incident plane p(x)=exp(ik d.x), equality
F_D(.;d,k)=F_E(.;d,k) of the COMPLETE COMPLEX far fields implies D=E.
D is any nonempty bounded path-connected open material whose complete
boundary is compact, embedded, one-sided C-infinity and connected, and
whose own exterior R3closure(D) is connected. No relative position,
nesting, focal-disk inclusion, competitor symmetry, analyticity, convexity,
star shape, smallness, handle restriction, spectral simplicity, low-frequency
condition or incidence-direction exception is added. All multiplicities
and every real k>0, including interior resonances, are retained.

The reference includes strict triaxial, oblate, prolate and spherical cases.
Sphere and prolate are the accurate prior C139/C141 scopes; only strict
triaxial and oblate are new reference coverage in this candidate. This
does not assert uniqueness for two arbitrary nonellipsoidal CB obstacles.

The complete original input follows without shortening. Its operational
history is preserved as text, not executed as a replacement schedule.

````text
# C142：任意椭球参考的单入射可识别性——双角算子与焦盘可达壁

状态 PREPARED；网页发布不启动本机。用户将固定启动语交给本地 Rethlas 后，授权一次新 C142。接续 C141，不恢复旧 Goal、Pharos 或定时任务。

## 1. 唯一目标与准确范围

终极目标仍是一般 CB 唯一性。本轮去掉参考椭球的旋转对称限制，不要求竞争者对称，不从局部扰动或更多模态反测试重新开始。

固定任意 k>0、实单位入射 d、中心 c、正交主轴 e1,e2,e3 与半轴 a1>=a2>=a3>0。令

    E={x: sum_i ((x-c)·ei)^2/ai^2 <1}。

唯一主目标：对任意题定合法光滑 CB 障碍 D，

    F_D(·;d,k)=F_E(·;d,k)  =>  D=E。                 (T_ell)

原 p=exp(ik d·x) 的系数始终为一，只使用该固定 k,d 的完整复远场。D 非空有界、材料路径连通，完整边界紧致、嵌入、单侧 C∞ 且连通，自身外域连通；不加位置、嵌套、焦盘包含、解析、凸、星形、近参考、无柄或谱简单假设。

球和长旋转椭球分支分别由 C139/C141 准确继承。本轮真正新增范围是三轴不等和扁旋转椭球，不能将旧分支重复计数。若证明只覆盖严格三轴、某个方向或额外条件，必须缩小结论而非保留 T_ell 的标签。即使整个 T_ell 完成，也不是两件任意非椭球障碍的一般 CB。

## 2. 固定前件与新草图身份

仓库 ddd99-debug/single-far-field-root。
C141 正文 ref=83e882173d92252065ae4c7838258b69c2acd679；接受 ref=d2f0f7250193daf5cd2cf505333c12b1b336ed20；终场回执 ref=92baae644a7c72590ea19fb4c95fa12a9595a82b。准确路径见 SOURCES.md。

先读 C141 的完整 PROOF、DEPENDENCIES、实际响应及 ACCEPTANCE，复用其完整角谱泄漏方法、原实际出射逆、曲线刚性与两族复直线的准确范围。C140 的抽象切口曲线引理也须给新验证者全文。C136 的任意方向共焦排除可选使用，但不要只读标签。

MATH_NOTE.md 的双角算子、径向算子铅笔、Green 表示在无穷处的解析控制和可达壁闭合，是本次网页侧新增待核推导，不是 RETHLAS_VERIFIED。先核实，发现错误则保留最小失败式并修正；目标公式不是公理。旧稿末尾复制的任务文字只作历史绑定，不执行其调度。

## 3. 四个承重对象，按此顺序实际推进

### A. 真实三轴方程与联合角谱

使用 MATH_NOTE 的归一化：f=sqrt(a1²-a3²)、alpha=(a1²-a2²)/f²、q=kf、z0=a1/f。
对非球形可取0<=alpha<=1；alpha=1是C141已解决的长旋转分支，本轮重点0<=alpha<1。

核对两个角算子 A、B 的完整坐标恒等式、[A,B]=0及0<=B<=A，建立整个 L²(S²) 的实联合本征基。所有重数必须保留；不能把无轴对称问题重新拆成守恒 m 扇区。

利用 A 减去常数后是 -Delta_S² 加有界二次势，其球谐次数带宽仍为2，建立按总次数的完整谱簇估计、全复角Q上的增长和同一个原壁平面波系数的阶乘衰减。不能用固定少数联合本征函数代替整个空间。

### B. 完整实际场的焦盘外延拓与足够增长

联合径向方程见札记。先在实 z>1 建立出射 Jost 解、非零通量和原壁归一化，再用固定真实椭球外域逆控制归一化初值。

本次优先尝试一个不同于C141加权Hankel级数的方案：对每个已识别的实际单模外域场，用完整 Green 单层/双层表示，在一个合适的实角方向上证明 z exp(-iqz)r_j(z) 在共同复无穷邻域全纯。该共同邻域只依赖固定几何，不依赖模态；相关常数必须由真实边界范数支付，不把未知全场继续范数定义为常数。

随后由径向ODE沿切口补域继续、缩放状态和实际角系数证明全求和及全部固定阶导数尾。目标是同一完整场在 Omega×Q 的全纯延拓，Omega=C\[-1,1]，以及能支持两族直线的线性指数角增长。允许比全Q估计更弱但足够的线别估计，不把强充分版本变成必须解决的第二原题。

### C. 同一个实际场的两相位与共焦零壁

保留两个非零的有界相位修正 sqrt(z²-alpha)-z、sqrt(z²-1)-z。先定义整个 W^sharp，再和 W 限制到同一复直线；禁止先限制后错误共轭换线。

实际支付 C140/C141 切口曲线引理的所有假设。用真实二维原壁的复化及两族直线证明正规可达壁片上 z 恒定，恢复整张共焦零壁，然后用已经证明的任意方向共焦排除或札记的完整径向能量重建，将常数固定为z0。

整层实际场的对应关系不可用单模、形式级数或共识代替。不能在第二张整壁尚未证明前先截断高模。

### D. 焦盘不能直接删除：只比较无穷远可达分量

实焦集是平面内的闭椭圆盘，不是直线段。一般连通开集去一个盘可能断开；禁止沿用C141的去线段连通结论。

只在 O_infty=unbounded component of G_D\Sigma 上由同远场比较实际场。定义可达壁点集合A_acc为其自身外侧局部流体领圈属于O_infty的点，均在Sigma外。

札记给出一个完整候选拓扑闭合：A_acc非空；在partial D\Sigma相对开且相对闭；若已由新实际场刚性证明 A_acc⊂partial E，而partial E与Sigma保持正距离，则A_acc在整个partial D中闭。使用原CB的边界连通性，得到A_acc=partial D，再闭合整个材料。

必须独立检查非空性、外侧领圈、相对闭性与稠密正规点；不能把隐藏流体中的场相等作为前提。这里边界连通性有真实作用，不是任意添加的限制。

## 4. 成功标准与允许的中间结论

主成功是 T_ell 的完整非形式证明，经新原生独立正确返回绑定并归档。旧 C141 不自动给这个标签。

有价值的中间成果包括：真正新的联合谱及完整场继续域；保留焦盘端和全部源的增长控制；或可作用于实际原壁的独立刚性约束。精确注明尚欠哪个箭头，不称已扩大唯一性范围。

只定义A/B、写分离方程、证明去盘会断开、复述条件性闭合、证明参考邻域开放性，均不单独构成本轮主目标完成。也不要求一开始已有完整机制；本轮按札记深入推导、修补具体缺口，不因90分钟无定理默认结束。

若完整非球形公式迫使增加假设，要公开降范围；合法反向证据如实保留，不授权大规模原题反例搜索。不要因为全CB是终极目标而把任意椭球参考与任意两件CB混同。

## 5. 执行、独立审查与Horizon

RH_MODE=RETHLAS_ONLY；HISTORY_VISIBILITY=V2_FULL_HISTORY，按实际依赖读取。一个主作者和原生独立验证为核心，最多3个实际同时活动模型角色，包含协调器、helper、verifier和Horizon；最多一个原生验证请求在途。没有授权复建Pharos大编排或切换收费后端。

新验证者必须实际收到完整陈述、证明、所有承重前件及来源绑定。重点独立重建：真实三轴坐标算子、A/B交换与联合基、全次数及重数估计、单模真实解到Green无穷解析的非循环性、全场继续和monodromy、实际两相位同线限制、可达壁拓扑与所有几何端点。

拒绝、修复、pending与correct按实际冻结版本分别记录。旧事实图不改写；作者原生correct、Lean、人工终审、root最终裁决分开。未回不判数学错误。

本机已有Archon Horizon：完整新承重非形式证明及语义冻结后，在本机现有权限及剩余时间内可以调用。不得升级重装、绕过拒绝，或用sorry/admit/目标等价公理补主分析。仅形式化交换子代数不意味着完整散射定理已形式化。

## 6. 时限、GitHub和停止

一次新C142，最多4小时。首次本机处理授权（准备、阅读和上传也计入）前记录唯一T0，T_stop=T0+14400秒。同轮active继承时钟，已结束不重启，有后继不回滚；先检查冲突，不恢复旧Goal或Pharos。

前20分钟核对前件与新公式；20—90分钟实际推进A/B；约90分钟给关键新公式和首缺口，90—180分钟集中全场/焦盘的困难；成熟稿随时送审，约180分钟优先冻结；240分钟停止全部本轮模型研究、修订和审查。完成可提前结束，不以用满时长、额度或fact_id数量为目标。真实更早硬限制优先，不购额、不自动溢出付费API。

维持一份连贯主稿，输出STATEMENT、PROOF、DEPENDENCIES、DOMAIN_AND_VISIBLE_WALL、RESULT、STATE_DELTA、DEPENDENCY_GRAPH、SCOPE_DELTA和真实审查记录。新增数学及终场增量上传私有GitHub的author/*新分支、continuation_142新activation；旧文件用固定链接复用。完整对象索引、SHA-256和逐路径远端回读必须齐全，回复给仓库固定链接，不只给本机路径。

保护main、C064、原分叉、canonical/control、PR91和旧冻结包。旧Goal仅只读确认paused，旧定时任务不恢复。启动时准备不依赖剩余额度的保存/停机/最小归档；停止、保存与上传各自独立处理，旧任务不存在不得破坏归档。截止后只有非模型工具处理已有字节，不再开模型补总结，不自动C143。

````
