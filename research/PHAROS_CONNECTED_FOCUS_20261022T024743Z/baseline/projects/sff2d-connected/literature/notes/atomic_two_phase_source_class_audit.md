# 有限平面波双相位公共闭零曲线：源类与原题消费者审计

2026-10-21 UTC，sub1，同 home 有界探索。**本文是方法建议，不是 native fact，也未经过 verifier。** 固定目标及当前 GUIDANCE 已读；没有新增角色、gate、计算、物理反例构造、分配或发布。仅定向查读原始文献，并保存阅读副本。

本轮有一个不同于 d485 的有限频率机制：**Ax 的函数域定理把弯曲公共零弧提升为有限指数和的公共因子；它不限于整格频率。再加“其中一个 Laurent 模型不可约”，同一实频圆上的谱支撑迫使两波成比例。** 一般可约情形没有在本轮获得分类，完整正则零 oval 本身也不保证不可约。尤其没有找到将这个机制用于原单位入射及其实际出射总场的合法消费者；不建议为此另派工人生产辅助例子。

## 1. 精确筛查对象与结论等级

令
\[
u(x)=\sum_{\xi\in\Lambda_u}a_\xi e^{i\xi\cdot x},\qquad
v(x)=\sum_{\xi\in\Lambda_v}b_\xi e^{i\xi\cdot x},\qquad
\Lambda_u,\Lambda_v\subset k\mathbb S^1
\]
为非零、实值的整 Helmholtz 有限平面波和。实值意味着反向频率及共轭系数配对。候选要求一条完整、紧致、嵌入的闭曲线 \(\Gamma\subset\{u=v=0\}\)，并问实线性独立的 \(u,v\) 是否可能。

“正则”有两个须区别的版本：一是 \(\Gamma\) 为共同零集的光滑一维分支，且 \((\partial_\nu u,\partial_\nu v)\ne(0,0)\)；更强的是 \(\nabla u\ne0\)、\(\nabla v\ne0\) 在整条 \(\Gamma\) 上分别成立。下述因子机制只需一段非直线的解析公共弧，故对两种版本都适用。第 5 节的 Bessel 对只反检验前一种版本，不能冒充后一种的反例。

| 候选／推论 | 本轮筛查结果 |
|---|---|
| 任意两实有限同频波共享完整正则 oval 就成比例 | **未获证明，亦未找到满足全部条件的精确反例。** 这是有界检索结论，不是声称文献不存在。 |
| 共享弯曲解析弧迫使公共有限指数因子 | 有明确的一手理论机制，任意有限实频率均可；第 2 节给出直接的 Ax 特化。 |
| 一个模型不可约时共享弯曲弧就成比例 | Ax 加实频 Newton 支撑给出简短条件论证，见第 3 节；本项目尚未 gate。 |
| 独立对只能有某类可分离／网格几何 | 所读文献**未给出**这种完整分类。能落实的是非平凡公共因子，不能再改称“只能直线”。 |
| 上述有限频率结论能处理原 \(\delta_d\) 的时间反演轨道 | **尚无合法桥梁。** 实际反演修正及总场的定义域同时超出这个代数类，见第 6 节。 |

已接受的 [d485c004149d13c6](../../fact_graph/facts/d485c004149d13c6.md) 完整保留：正的有限等分反向配对原子产生真实解析严格凸嵌套零 oval；相邻情形全分布匹配核是一维原子张成，\(L^2\) 核为零。它是一实相位的辅助多波结果，既未被本轮推翻，也不能反驳上述“双实独立”候选。本轮不重建它。

## 2. 第一个新机制：弯曲公共弧与 Ax 函数域定理

**原始来源与无条件范围。** Ax 的 [*On Schanuel’s conjectures*, Ann. Math. 93 (1971), 252–268](https://annals.math.princeton.edu/1971/93-2/p03) 是微分域中的定理，不是数值 Schanuel 猜想。Zilber 的修订作者稿 [*Intersecting varieties with tori*，§4](https://people.maths.ox.ac.uk/zilber/cit.pdf) 明列所需 Ax 版本及其解析芽应用。Kazarnovskii 的正式 [*On exponential algebraic geometry*, Russian Math. Surveys 80 (2025), 1–49，§2 Thm 2.1 / Cor. 2.3](https://www.mathnet.ru/eng/rm10184) 把它表为：指数簇的异常解析分支落在真仿射子空间中；在二维，余维二方程的正维异常分支只能沿直线。

以下是针对本候选的**建议级特化推导**，不把它冒充原论文逐字定理。

取实际有限频率生成的加法群
\[
G=\operatorname{span}_{\mathbb Z}(\Lambda_u\cup\Lambda_v)
  =\mathbb Z\beta_1\oplus\cdots\oplus\mathbb Z\beta_r\subset\mathbb R^2.
\]
它自由且有限秩，但 \(r\) 可以大于 2。有限指数和环可识别为
\[
E_G\simeq\mathbb C[Z_1^{\pm1},\ldots,Z_r^{\pm1}],
\qquad Z_j(x)=e^{i\beta_j\cdot x}.
\]
这是环的单射识别：不同实际频率的指数函数线性独立。它**不**意味着 \(x\mapsto Z(x)\) 的像是代数曲面，也不允许在 \(r>2\) 时直接套二元 Bézout。

先假设 \(u=P(Z(x))\)、\(v=Q(Z(x))\) 的 Laurent 模型互素，并取公共零集的一段非直线全纯曲线参数 \(x=x(t)\)。实正则公共弧可在正则点复化得到这种芽。记
\[
y_j(t)=i\beta_j\cdot x(t),\qquad z_j(t)=e^{y_j(t)}.
\]
若 \(\sum_j m_jDy_j=0\) 且 \(m\in\mathbb Z^r\setminus\{0\}\)，则
\[
\Big(\sum_jm_j\beta_j\Big)\cdot x(t)=\text{常数}.
\]
括号内非零，故曲线在一条复仿射直线上；其实弧也在实直线上，矛盾。因此 \(Dy_1,\ldots,Dy_r\) 在 \(\mathbb Q\) 上线性独立。Ax 给
\[
\operatorname{trdeg}_{\mathbb C}\mathbb C(y_1,\ldots,y_r,z_1,\ldots,z_r)
\ge r+1. \tag{A}
\]
另一方面，互素的 \(P,Q\) 在 \((\mathbb C^*)^r\) 的公共零簇余维至少 2，所以
\[
\operatorname{trdeg}_{\mathbb C}\mathbb C(z_1,\ldots,z_r)\le r-2.
\]
全部 \(y_j\) 是两个坐标函数的线性组合；加入它们至多再增 2，所得上界为 \(r\)，与 (A) 矛盾。秩一／频率实张成一维时，非零波的零曲线本来只能是平行直线，不能产生所问 oval。

一般情况下先取 \(H=\gcd(P,Q)\)。若 \(H(Z(x))\) 不在公共弧上恒零，则某个开子弧上两个互素余因子仍同时为零，重复上述矛盾。因此一个非平凡公共因子承载该弧；有限因子分解及解析唯一性使其中一个不可约因子承载相应的完整连通解析 oval。这个因子不能是二项式：二项式在实平面的零集为空或平行直线。其实际频率的仿射包也不能是一维，否则除去单指数后只是一个线性坐标的一元指数和。

**有限频率在此确实做了工作：** 它给有限秩环、余维二代数模型以及有限个指数变量的超越次数矛盾。曲率是排除整数线性恒等式的输入。同频圆还没有在这一阶段使用，闭合性亦未使用；这不是一般局部 Helmholtz 唯一性。

**版本陷阱。** Zilber 作者网页的 `esums.pdf` 实为 *On systems of exponential sums with real exponents*，其中若干结果以 Schanuel/CIT 为前提；不能凭论文题目把它们当无条件结果。`cit.pdf` §5 又明确标注一个证明不完整，并撤回一个 o-minimal 推论。本轮只用 §4 明列的 Ax 定理，且以上直接推导不依赖那些条件结果或统一有限族结论。也不把一变量中“无限多个离散公共零点是否推出公共因子”的 Shapiro/Ritt 问题当已解决；这里用的是非直线正维解析芽。

## 3. 同一圆上的谱支撑能再支付多少

有一个简单但有前件的强化：若 \(u,v\) 均为实有限平面波、非零、频率在同一 \(k\mathbb S^1\)，且在 \(E_G\) 中已经知道
\[
v=u q,
\]
则 \(q\) 是常数。证明如下，仍为本轮的建议级推导。

在 \(u\ne0\) 的实开集上 \(q=v/u\) 为实，解析唯一性使 \(q\) 在整个实平面为实。因此其实际谱支撑中心对称。令 \(P_f\) 为有限实际频率的凸包；乘积的 Newton 支撑满足
\[
P_v=P_u+P_q,\qquad P_q=-P_q,
\qquad P_v\subset\overline B_k(0).
\]
此 Minkowski 等式可由泛型支撑方向的唯一极点项核对，不要求频率整格。取 \(\xi\in\operatorname{supp}u\)，\(|\xi|=k\)，及任意 \(\eta\in P_q\)。两点 \(\xi\pm\eta\in P_v\)，故
\[
|\xi+\eta|^2+|\xi-\eta|^2\le2k^2
\quad\Longrightarrow\quad |\eta|=0.
\]
从而 \(q\) 只含零频率。

于是，**若 \(P\) 在共同频率群的 Laurent 环中不可约**，第 2 节迫使 \(P\mid Q\)，上式便给 \(v=cu\)，且 \(c\in\mathbb R\)。不可约性须明确是哪个环：扩大频率群可能改变分解，不能笼统说“该解析函数不可约”。

对于未加不可约性的原候选，目前只得到：任何实独立对必须在该环中同时可约，并共享一个真正二维的非二项式因子。若 \(u=ha,v=hb\)，不能把 \(h,a,b\) 都当成同频波。实际方程是
\[
h(\Delta a+k^2a)+2\nabla h\cdot\nabla a+a\Delta h=0,
\]
以及 \(b\) 的对应式。谱卷积还可能发生内部项抵消；上面的“整个 \(u\) 整除 \(v\)”论证不能对一个任意公共因子照抄。所读原文没有分类这组同圆支撑因子关系，也没有推出它们必为直线／可分离网格。

## 4. 算术范围与相关原文实际覆盖

| 来源 | 支付的机制 | 不能拿来做的升级 |
|---|---|---|
| Bourgain–Rudnick，[arXiv:1003.1743v2](https://arxiv.org/abs/1003.1743v2)，Thm 1.1、Appendix A | 标准二维平坦环面上的固定实解析曲线，可在任意大特征频率的零集中出现，当且仅当它是闭测地线的一段。附录用代数曲线上的函数域 abc、单项式高度及格点短弧估计。 | 量词是固定曲线和无界频率序列，**不是固定一个 \(k\) 的两个本征函数成比例**。格点计数／Jarník 输入不能原样移到任意实频率。 |
| Rudnick–Wigman，[arXiv:1802.09603v3](https://arxiv.org/abs/1802.09603v3)，Lemmas 2.2–2.5、Thm 1.2 | 在 \(\mathbb Z^2\) Laurent 模型中，若 \(P\mid\gcd(f,\partial_\xi f)\) 且 \(P^2\nmid f\)，Leibniz 法则给 \(D_\xi P=tP\)，继而正则公共曲线只能来自直线因子。 | 第二函数必须是指定方向导数。对任意同频 \(g\)，\(P\mid f,g\) 不会给 \(P\mid D_\xi P\)。因而不能引用成一般双波曲线刚性。 |
| Berenstein–Dostal，[*The Ritt theorem in several variables*](https://doi.org/10.1007/BF02384763)，§1 | 明确区分常系数有限指数和、带多项式系数的指数多项式、指数型整函数等环；记录有限指数和的整商稳定性。 | 首先须知道商在整个 \(\mathbb C^2\) 为整。共享一个实 oval 只给局部共同因子，不给全局 \(v/u\) 无极点。文中的有限指数和类不是 R002 的阶乘角系数 Herglotz 类。 |
| Ax／Zilber／Kazarnovskii，第 2 节所引原文 | 在任意有限生成指数群中排除互素模型的非直线正维公共芽。 | 不分类可约同圆谱支撑；不处理无限角谱或含外域出射场的类。 |

若频率落在一个实二维格中，可以用两生成元的 Laurent 模型；经线性坐标变换，谱圆通常变成二次型壳。若频率任意，\(G\) 的秩可大于 2，不能伪装成二元 Laurent 多项式。第 2 节是本轮绕过这一算术限制的真正输入，不是把周期结果不加检查地推广。上述高频算术定理的强结论仍保留其原适用范围。

## 5. 精确反压力：哪些例子真相关，哪些不够

**直线例子不决定 oval 问题。** \(\sin(ax)\cos(by)\)、\(\sin(ax)\sin(by)\)，\(a,b>0\)，是实独立的同频有限和，公共零线为 \(x\in(\pi/a)\mathbb Z\)。这是二项式／分离因子允许的情形，不能改称完整紧致零 oval。

**正则 oval 不迫使一个波不可约。** 以下仅是手写的辅助源类代数诊断，不涉及障碍或散射实验：
\[
w(x,y)=\cos(2x)\cos y-\cos x\cos(2y)
       =(\cos x-\cos y)(2\cos x\cos y+1).
\]
全部频率长度为 \(\sqrt5\)。在
\((-\pi/2,\pi/2)\times(\pi/2,3\pi/2)\) 内，第二因子的零集等价于
\[
-\log\cos x-\log\cos(y-\pi)=\log2.
\]
左边严格凸、只在中心有临界点，该正水平集为完整紧致正则 oval；第一因子在此为正，所以它也是 \(w\) 的正则零分支。这个恒等式仅否定“出现正则 oval 就自动满足不可约前件”的捷径。**它没有构造第二个独立同频波，不能当双波候选的反例。**

**扩大到解析角密度后，连公共圆的双相位都能出现。** 对整数 \(m\ge1\)，
\[
u_m=J_m(kr)\cos(m\theta),\qquad
v_m=J_m(kr)\sin(m\theta)
\]
是实独立的整 Herglotz 波，角密度为有限角 Fourier 多项式，因而满足解析乃至 R002 所要求的阶乘系数衰减。它们同时在 \(r=j_{m,\ell}/k\) 上为零；Bessel 正零点的简单性使法向导数对在整圆上不同时为零。依据是 [DLMF 10.9.2 的积分表示](https://dlmf.nist.gov/10.9) 与 [10.21(i) 的简单正零点性质](https://dlmf.nist.gov/10.21)。

然而每个单独场的梯度在圆上仍有有限多个零点，其径向零线在此相交。因此这个标准例子只否定“共同零集为正则闭曲线就成比例”的解析密度版本，**没有否定两个单独梯度各处非零的强版本**。也没有指定非零原子主部，更没有实现实际 \(h_d\)。有限角 Fourier 模态与有限空间平面波是两回事，不能互换。

本项目 [crossing_common_germ_rigidity_audit.md](crossing_common_germ_rigidity_audit.md) 保留的独立 confocal 两相位 germs 同样不在此补齐“全局有限空间频率＋完整 oval”的前件。反过来，它们与上述解析角谱例子都提醒：公共因子机制真正依赖有限指数结构，不能仅凭解析性移植。

## 6. 原单位入射消费者：两处具体断点

按已完成的 [operator_time_reversal_single_column_audit.md](operator_time_reversal_single_column_audit.md)，在本项目规范中
\[
c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}},\quad
\alpha_k=\frac{i}{4\pi c_k},\quad
S_j=I+\alpha_kF_j,\quad
\Theta g(\theta)=\overline{g(-\theta)}.
\]
完整匹配核 \(K=\ker_{H^{-s}}(F_2-F_1)\)，\(s>1/2\)，上的实际反演是
\[
T=\Theta S_j|_K,\quad T^2=I,
\quad U_{j,Tg}=\overline{U_{j,g}}.
\]
若原列匹配且共同远场为 \(f\)，则
\[
T\delta_d=\delta_{-d}+h_d(\theta)d\theta,
\qquad h_d(\theta)=\overline{\alpha_k}\,\overline{f(-\theta)}\ne0. \tag{T}
\]

**第一处断点是有限指数环。** \(h_d\) 是由共同实际源确定的光滑解析角修正。非零光滑密度给连续角谱，故 \(H_{\delta_{-d}+h_d}\) 不是纯有限空间频率和。提高角密度正则性、甚至要求其 Fourier 系数阶乘衰减，都不会恢复第 2 节的有限变量 Laurent 模型。有限角模态也只产生 Bessel 波，见第 5 节。这里没有一个可将“有限和公共因子”连续延拓到指定修正的定理；用有限和逼近它也不保留精确公共零因子。

**第二处断点是实际零壁上的函数。** 在物理壁为零的是
\[
U_{j,\delta_d}=p+s_j,
\]
而不是单独的入射 Herglotz 场。\(U_j\) 有出射修正，先只定义在实际外域；本题没有给它穿过全部材料成为全平面有限指数和的延拓。式 (T) 共轭的是完整总场，不是说 \(H_{Tg}=\overline{H_g}\)。实际两实相位对应的 \(T\)-固定密度也不因此成为 \(\Theta\)-固定的纯原子实驻波。

不能拆出修正单独使用。现有结论为
\[
W=\operatorname{span}_{\mathbb C}\{\delta_d,T\delta_d\},\quad
\dim W=2,\quad W\cap L^2=\{0\},
\]
且 \((F_2-F_1)h_d=-(F_2-F_1)\delta_{-d}\)。一般并没有 \(h_d\in K\) 或 \(\delta_{-d}\in K\)；再次迭代 \(T\) 不会支付它们。R017 的完整环域法向像仍保留所有重数；共同反向等距的已审排除是有额外几何的子类，不能补上一般情形。

| 实际源类 | 本轮有限因子机制能否直接作用 |
|---|---|
| 有限空间平面波／有限原子角密度 | 可以在明确的有限频率群内使用，且必须另检查实值、同频、整域等前件。 |
| 光滑、解析或阶乘衰减角密度的整 Herglotz 波 | 一般不能；角谱并非有限空间原子。 |
| R002 的个别 incoming 半波 \(P_\pm^o\) | 不是有限原子角密度；保留单侧常模 Fourier 系数及其分布结构。 |
| 原实际出射场 \(s_j\) 与总场 \(p+s_j\) | 没有全平面整有限和前件；局部延拓不足以给全局 Laurent 因子。 |
| (T) 中指定的原子加解析修正 | 没有可用的有限因子定理；不能将该指定修正当作可自由选取或可删掉的项。 |

R002 的正面成果继续有效：\(A_q^{\rm in}=P_+^o+H_q^o\)、\(H_q^o\in\mathcal H\)，\(\mathcal H\) 要求周期整密度及明确的阶乘 Fourier 界；有限中心组合进入 \(\mathcal H\) 当且仅当系数和为零。已知同单位入射的差确实取消该类。**共同局部因子既不给个别内／外分支的合法全域连接，也不给一个非平衡的完整源恒等式。** R013 合法外零 oval 已满足完整源身份的正面基线不受影响。C093–C095 的局部一般输入、原平面波有限照射及联合自洽机制亦保留；这里不作跨维数不可能性断言。

所以，把有限原子命题推广到“规定的 \(h_d\)＋实际两壁总场”不是一个已付的小正则性步骤。它需要新的全几何源约束或全局延拓，负担正是 O/H 尚未解决的实际接口。本文没有证明该推广不可能，也没有把它伪装成已经找到的唯一性机制。

## 7. 给 main 的有限结论与探针决定

本轮新增的是一个**有原始理论支撑的有限源类归约**：弯曲公共弧迫使公共非二项式因子；不可约前件加同圆实谱支撑则迫使比例。它比“局部 PDE 都允许”更精确，也未重复 d485 的实单相位构造。

尚未得到任意可约有限和的双波 oval 分类；更没有得到原入射实际修正的消费者。**本轮 worker-ready probe 数量为 0。** 单独验证 Ax 特化、搜更多分离例子或重做原子 oval，都会停在另一个辅助类；当前没有足够理由将其变为新的证明工人任务。以后只有出现能保留指定 \(h_d\)、完整实际源及全部壁的合法接口时，才值得重新评估它的下游作用。

## 8. 实际阅读账本

本轮仅在本项目及授权的部署 skill 路径读取；使用 prior-work 的窄障碍检索流程，没有重开总文献调查。下列“已读”严格区分全文、相关节和书目核对。

| 输入 | 实际读取与使用边界 |
|---|---|
| 根目录 `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md` | 全文。OPERATOR 只使用当前语言／授权段；旧大段历史不作当前任务指令。 |
| `literature/notes/operator_methods_single_column.md` | 全文，含 d485 完成更正；旧原子提案不再待证。 |
| `literature/notes/operator_time_reversal_single_column_audit.md` | 完整相关机制及结论已读，随后补读 §§5–8；使用其完整核、修正、反演轨道和消费者范围，不在此重证。 |
| `ROUTES.md`、`literature/SURVEY.md` | 定向定位 O／时间反演及相关来源，不声称重审全路线。 |
| `fact_graph/facts/d485c004149d13c6.md` | 接受陈述及构造机制 §§1–3；未重做其估计或提交。native `fact_get` 本轮返回工具错误，随后读同项目原生事实文件；没有把错误响应记成成功 gate。 |
| `crossing_common_germ_rigidity_audit.md` | 相关 §§2–4 的独立实 germs／完整曲线范围；不重复推导。 |
| `planar_positive_history_coverage.md`、`r002_focal_schwarz_source_transfer_audit.md` | 定向 R002 源类条目及后者 179–207 行；不把索引称原证明。 |
| R002 `M_INTRINSIC_HARDY_SOURCE_CLASS_011.md` | 从本项目固定 `materials/rethlas-history-20261021/repository.git` 的 `54f7103bc5fbc3c21ac86265a8fd97f708f2b705` 读取全文 89 行。保留原陈述及已审历史基线，本轮未重审全部 X2 证明。 |
| Bourgain–Rudnick v2 | 已保存 `literature/papers/1003.1743v2.pdf`／`.txt`；读引言 Thm 1.1 与 Appendix A 全部，包括函数域高度、abc 与格点输入。PDF 首页排版日期与 arXiv 版本日期不同，版本以 arXiv v2 标识为准。 |
| Rudnick–Wigman v3 | 已保存 `1802.09603v3.pdf`／`.txt`；读引言例子、Thm 1.2、Lemmas 2.2–2.5 及其证明、§2.3 全部。图中曲线不当成另一条精确双波反例。 |
| Berenstein–Dostal | 已保存 `dostal-ritt-several-variables.pdf`／`.txt`；作者两人及 DOI 已核。读 §1 的各函数环、整商前件及主定理，另读证明末段／Thm 2 开头；未逐行复核整篇泛函分析证明。文件短名不代表只有 Dostal 一位作者。 |
| Kazarnovskii | 读正式 MathNet HTML §§1.1–1.2、1.5、2 的相关陈述及来源链，并保存 `2406.17203v2.pdf`／`.txt`、复读 §2。1997 *Exponential analytic sets* 仅定位书目，未取得原证明，未记作全文已读。 |
| Zilber | 保存 `zilber-2001-intersecting-varieties-author-corrected.pdf`／`.txt`；读 §4 Ax、Prop. 6、Cor. 4–5，并检查 §5 撤回／不完整标记。正式 2002 JLMS 书目 DOI `10.1112/S0024610701002861` 已核。另存的 `zilber-2002-exponential-sums-author.pdf` 实际是早期 `esums.pdf`，不是正式全文；只核范围，条件定理未使用。 |
| Ax 1971 | 官方 Annals 页核对题名、年份、页码和 DOI；原论文全证明未下载。所用精确微分域陈述从上列 Zilber 原始作者稿读得，并与 Kazarnovskii 正式来源链核对。 |
| DLMF | 读 10.9.2 及 10.21(i)；仅支持标准 Bessel 类比较。 |

检索采用 common nodal curves、finite exponential sums、toral eigenfunctions、irreducibility/divisibility、atypical intersections 等定向组合。另查到的一变量 Schanuel 条件结果、离散格 Laplacian 结果及不相干高维材料均未导入。新存 PDF/TXT 是阅读资料，不是本项目接受事实。
