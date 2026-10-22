# C3 完整边界升举与短边传播单元：独立整体审读

2026-10-22，sub6；执行 `tasks/helper_complete_seam_lift_audit_20261022.md`。
使用 xhigh round1 自然结束后释放的同一 C3 份额。
**ADVICE / UNVERIFIED。不是 native verdict，没有 fact_submit 权限。**

结论：对稿件明确限定的完整局部单元，未发现新的承重分析缺口。
前次原始源域／遗漏 seam 边界源的问题，现已通过真实边界升举、
明确撤回原始高阶域声明，以及保留新的时间窗提取项得到实质修复。
这里审过的是源、物理提取、全门区、全部余项和消费者，不只是谱乘子。

不能把本结论写成“原冻结全文每句都正确”。有两处需要准确改字：
T:370–371 和 A:60–61 的 `v+u=0` 应为 `V+u=0`，或限于 psi=1
的时段；T:215–220 应明确先分出局部时间窗及其补项，再用 (11a)
识别原始外腿项，最后通过局部估计与 (10) 比较。本文给出准确改法。
两处均无需新估计，不改变局部结论；作者原件未被修改。

实际源身份须分层报告。给定局部边界输入的升举是精确的；原直接点源
在有限完整屏上的未截断边界分解也是精确的。反射词版在**已识别的
实际外腿**这个前提下精确；稿件没有证明整张图的全部外腿就是某个
有限像源和。这个全局识别不能由“某几何反射词可见”自动补出。

进展等级：**modest but real progress**。本轮消除了一个真实局部
源连接障碍，并识别、控制了同阶的物理窗口修正；全图长时返回、
完整逆及原题闭合的核心难度仍在。没有新增原生接受事实。

## 1. 全文读取、版本和实际发布绑定

以下路径相对项目根；T 指新 709 行证明，A 指新 189 行自审，O 指
旧 606 行证明。行号按文件 LF 行计，不沿用任务中的近似行数。

| 对象 | 本次读取 | SHA256 |
|---|---|---|
| worker_report/xhigh/20261022T015750Z.md | 全部 1–1223，61,982 字符 | b1c06dd68ed1a21b2fa9395734f57a6ce85e0cc04f491e044a85085545844ceb |
| workers/xhigh/drafts/C3_seam_lift/author_theorem.md | 全部 1–709，37,656 字符 | 9a68a99861de245307a5e06179acf8333a5417d23aee38d363cbc86b36e8cedd |
| workers/xhigh/drafts/C3_seam_lift/author_audit.md | 全部 1–189，24 项检查及建议 | e04d84e44b753c575d76dc640f3ecf342024da1de74496d67dd8a879f6f88bc7 |
| workers/xhigh/drafts/C3_seam_lift/external_refs.json | 全部 64 行、3 条引用 | 5222571e93002640fe3ab84676d4fac3080e6587b1afbe8369a2d3a50dfb4071 |
| workers/xhigh/drafts/C3_seam_lift/source_binding.json | 全部 66 行 | a250bd6ac8908e0b763a320ea09d3883db3dfde74b3abf0d30fa730a8f7a1c58 |
| literature/notes/short_edge_whole_audit.md | 全部 1–454 | 100cc7f276a9e767b4a6a9c2596f73dd22d0cf578dea302ad6c192e165a44e9d |
| workers/max/drafts/C3_short_edge/author_theorem.md | 全部 1–606 | fa1e855e156f9dd15d2d87d744796f5544874b2662e44978f4ac9c636f0a4dd4 |

先分段完整读新报告，再读带行号的新证明和自审；旧证明也分段通读。
GM 的首个大段显示曾截断，未把它当成完整阅读：其完整 evidence 已
取回并解析，证明／自审与上述已经通读的源文件作了实际全文比较。
FHH 的首次显示中段也曾截断，后来补读 280–390，覆盖了缺段。

当前前次审读文件实际为 454 个 LF 行；任务和 source_binding 的
`451` 是计数误记。它的完整 SHA256 与绑定一致，不能据此称内容漂移。
另核对旧文件的下列绑定；本轮没有再次通读旧 933 行报告和旧 132 行自审：

| 旧绑定对象 | SHA256；本次用途 |
|---|---|
| worker_report/max/20261022T005917Z.md | 025178d07b21717664c7b5329f270e3a779a445e39d1cb9014d942522058392c；文件哈希 |
| workers/max/drafts/C3_short_edge/author_audit.md | 85e7a03835a75e090a80da5922f421754f78f421f431ba8b5de1af6bfad57d1e；文件哈希及 GM 全文字节比较 |
| workers/max/drafts/C3_short_edge/external_refs.json | 755f06235af0442e03c9af186ed634a4d80fee0c427238e56b5953d82a6ac67e；文件哈希及 GM 结构比较 |
| tasks/xhigh_complete_short_edge_seam_repair_20261022.md | 8305b71e92729aeb542832359ad5843442d89753e1c51d1796de02c0baeb8655；全文读取，匹配 source_binding |
| tasks/helper_complete_seam_lift_audit_20261022.md | 6270ba4bea227b4f055d9e335ff69d47b3f48b0a421d971ecba64c3e064ab041；本次任务全文 |

通过本项目默认绑定的 `gm_get` 实际取得新记录 ee2a9b115a64ba63：
作者 xhigh，时间 2026-10-22T01:56:55.069821+00:00，kind=proof_attempt，
status=unverified，fact_id=null，verification_status=AUTHOR_UNVERIFIED_NO_NATIVE_GATE。
首次显式传项目名的只读调用返回工具错误；省略该参数后正常取得，
没有启动服务、改配置或改共享存储。

实际比较（包含证明／自审末尾换行）：

```
GM author_proof == 新 author_theorem.md                         true
GM author_audit == 新 author_audit.md                           true
GM external_refs == parsed 新 external_refs.json                true
GM source_binding == parsed 新 source_binding.json              true
1223 行报告包含完整 proof / audit 字节                          true / true
1223 行报告包含完整 refs / source_binding 原始文本               true / true
native_predecessors                                            []
```

还取得旧 GM d21b6389b625eef7；其实际 status 同为 unverified、fact_id=null。
旧 author_proof、author_audit 和解析后的 external_refs 分别与旧源文件
精确一致。没有将作者的内部完成标记当作 native 接受。

另读固定 PROBLEM、OPERATOR、当前 GUIDANCE；ROUTES:1–48 的 C3
前沿／分配判断；旧 `many_panel_actual_return_probe.md`:1–120、145–225
的实际几何及 BW 障碍；SURVEY:95–160 的历史边界；历史保全 README、
USER_CONTEXT 及 `c093_c095_positive_interfaces.md`:1–160。
历史完整原证明没有在本轮重新审判。

## 2. 精确对象和量词

保持原题预先固定 k,d、同一系数一平面波、完整复远场及全部连通／
光滑条件。本候选是零厚度有限屏构造中的局部中间单元，不是原题
障碍对，也不是完整 M 控制定理。

固定实际有限面板模型、b 的正上下界、方向集合、控制盒、有限外腿词、
cutoff 和有限导数阶数，然后才取 R 大，kappa=sqrt(R)。一个短面板
的两个端点共同作有界物理平移，方向、角度、局部 P 不变。
两内蕴扇区分别保留；模型不连通时取直和；自由 tip 倍化角为 4pi。
实际供给的是旧几何报告中的 y 单调面板，并非任意自交折线。
径向小圆盘应只遇该顶点的入射边；这个条件也是 T:55–59、390–394
所用的局部几何。在自含陈述中宜明写“取所供实际面板模型”，不能
把显示的 theta 参数式另读成任意 theta、任意额外相交边的推广。

P 是闭 Dirichlet form 的 Friedrichs Laplacian，D_s 是其真实幂域；
负阶取对偶。非零边界升举不属于这个齐次域，只有 u+ell 属于 H_0^1。
每个外腿的欧氏像点满足整个 cutoff 圆盘上的距离可比 kappa、
物理源变量以 kappa^-1 O_w w 进入、一次控制速度 O(kappa^-1)。
这些定量假设不负责证明一个新反射词在全盒内可见。

| 部分 | 确切范围 |
|---|---|
| 原自由腿 | S_0=(2pi)^-1 1_(s>r)(s²-r²)^-1/2，保留完整二维尾 |
| 外腿窗 | V=psi(s/kappa)v；物理时间尺度 R |
| 局部中间窗 | rho 固定，支撑离 0，物理长度 O(sqrt(R)) |
| 总窗 | Theta(v/kappa) 在全部卷积支撑上为 1；不产生额外导数 |
| 实际局部物理项 | B_out 使用原完整 outgoing Phi_kappa 外腿及相同符号 |
| 紧总时间实现 | B_R 与 B_out 之差只经局部 M、N 控制 |
| 导数 | 任意预选有限源／靶／源法向阶，至多一次物理控制导数 |
| 复合 | 块数、接口阶和模型集合预先固定；常数可依这些选择 |

## 3. 真实边界升举：旧 seam 缺口的修复

T:112–126、145–155、340–372 给出的实际公式是

\[
\ell=\chi V,\quad f=(\partial_s^2-\Delta)\ell,
\qquad u=-\ell+S*f.
\]

时间正则化后，ell 是紧空间支撑的 H1 升举，普通物理侧 Laplacian
在 L2，且零过去。r=S*f 是零迹 Friedrichs 解，满足
(partial_s²+P)r=f。因此 u 在流体内部解齐次波方程，迹为 -Tr ell，
且 u+ell=r 属于齐次 form domain。差解的零能量给唯一性。
这不是自由指定一个新密度；整个 f 由同一给定 V 决定。

速度也正确：

\[
u_s=-\ell_s+\int_0^s\cos(t\sqrt P)f(s-t)\,dt.
\]

S(0)=0，初始源和升举均零，换微分顺序不漏初始项。
这里没有使用 sine 半群恒等式。到出口圆盘时，入口 -ell 及其
速度因不交支撑精确为零；它们在原入口的非零边界效应仍由 f 保留。

完整体力为

\[
f=\psi C v+\chi\{\kappa^{-2}\psi''v+
2\kappa^{-1}\psi'v_s\}.
\]

两个时间导数缺一不可。F=H+Q 是这个体力的准确频率变换；
(-Delta-kappa²)L=F 是物理侧微分表达式，不是把 L 偷放入 Dom(P)。
非零迹的奇延拓确实可产生 delta-prime seam 分布；现在不对该跳跃
求拉普拉斯，而是保留 -ell，令齐次域只承载 r。旧漏项因此消除。

每个物理扇区中的 V 是单一光滑环境波的限制，故角点两条边的迹来自
同一个 H1 升举。不同内蕴扇区仍各自处理；自由裂口 tip 的两面也用
同一环境限制。无需假设两个非平行镜面生成有限闭包。

**E1：必须纠正的局部表述。** T:370–371 及 A:60–61 写了 chi=1 时
v+u 在两面为零。实际定义 V=psi v 给

\[
\operatorname{Tr}(v+u)=(1-\psi)v,\qquad
\operatorname{Tr}(V+u)=0\quad(\chi=1).
\]

改为 V+u，或对 v+u 加 psi=1 的时间限定；未截断构造 psi≡1 时
原句也成立。此错误不能原样进入严格全文接受。不过 (8)、(20) 与
F=H+Q 一直使用正确 V，核心推理不依赖这句错误，因此不是新的
承重估计障碍，也不许可删 Q 或改动原未截断物理输入。

## 4. 全门区、像词和实际原源身份

T:374–405 的完整 annulus 在倍化面上紧且离开锥点。seam 点用
reflection-invariant 图，内点用成对图；归一化 bumps 给真正分割。
eta_(j,0) 在 supp eta_j 邻域为 1，所以

\[
C_A=\sum_j\eta_j[P,\chi_A]\eta_{j,0},
\qquad C_B=\sum_j\eta_j[P,\chi_B]\eta_{j,0}
\]

是精确算子等式。转置必须对整个乘积进行；eta_j 的导数随之保留。
由于径向截断沿支撑中的每条入射直边都有 partial_nu chi=0，分部
积分没有原始非零迹引出的额外边界项。完整 C_A^t=-C_A、C_B^t=-C_B。
选旧出口 cutoff=1-chi_B，则 D_+=-C_B、D_+^t=C_B；符号一致。

同一词在重叠图通过同一个欧氏等距 J 变换 I、Q，距离及波一致；
同一个表示的时间 profile、epsilon_w 和 sheet 指派不变。
定向反转不改变正面积／正弧长，法向随等距推送；不额外产生一个
det J 符号。不同词不因重叠而等同，是有限和中的不同项，提取时
保留所有入口／出口交叉配对。没有用分割选择各图独立照射。

原直接点源的物理身份可以独立重建如下。先在**有限实际完整屏**上
取 chi_tot，沿全部边界等于 1，源／靶中央球上为 0，空间紧支撑；
用包括 chi_A、chi_B 的有限完整分割表示它。使用未截断 v，令

\[
u_j=-\chi_jv+S_{\rm actual}*(C_jv).
\]

源点不在任何 chi_j 的支撑，故各式内部齐次；完整边界迹相加为 -v。
零过去唯一性使 sum_j u_j 等于原实际散射波。这一步没有全 resolvent
估计。它也没有对无限射线宣称存在紧 chi_tot 覆盖整条边界。

在出口边界 Green 分割中，入口 A 的已知 Dirichlet 数据在不交的 B
片上为零，只剩 normal-flux 配对。再精确拆分
S_actual=rho S_actual+(1-rho)S_actual，得到局部窗项和保留的补项。
对局部项，整个 T2 因果邻域一致才可替为模型 S；其未截断外腿 Abel
变换就是 (11a) 的 B_out。这样确实得到原物理分解中的指定项。

**E2：需要写清的等式层级。** T:215–220 说边界分割直接包含 (10)
这个非对角条目，紧接着又说尚未插入 psi。严格而言，未截断完整
非对角条目还包含 (1-rho) 的时间补项，局部未截断条目应标 B_out；
插入 psi 后才是 B_R。应把该段改成上一段的顺序，并明确留下时间
补项。T:222–234、667–686 已说明这些区别，所以这属于有完整现成
修复的表述问题，不能反过来把未支付的时间补项宣布为快速小量。

**反射词的条件边界。** 在给定的实际 cone-free 展开腿上，上述升举
及提取逐词成立，epsilon_w 乘整个 ell、f、u，而非只乘 H。
但“它是实际外腿”要指真实分解中该支的输入／迹及图覆盖已经识别。
一条无遮挡几何路径或正确的反射符号，单独不证明有限屏完整波核
在整个门区和时间范围等于该像源。新稿 T:61–85、236–243 和 A:48–56
把它明列为局部前提；本审读接受这个限定，未把它补成全图词目录。

## 5. 提取项、时间积分和精确物理核

令 M=integral rho(t)exp(i kappa t)S(t)dt。rho 紧支撑且离开零，
两次分部积分既无 t=0 项，也无无穷远项：

\[
PM=-\int (\rho e^{i\kappa t})''S(t)dt
=\kappa^2M-M_{\rho''}-2i\kappa M_{\rho'}.
\]

所以 N=(P-kappa²)M=-M_(rho'')-2i kappa M_(rho')。
不能在这里使用完整 resolvent 的 (P-kappa²)R=I，也不能令 N=0。
低端窗口导数的跨不交圆盘配对还因有限传播为零，但高端窗口导数
没有由此消失；本文不需要、也没有声称 J_rho 快速衰减。

F_- 在 L2，固定 kappa 的 M 将它送入 Dom(P)，h=MF_- 零迹，
(P-kappa²)h=NF_-。nu 取**流体外法向**，Green 公式给

\[
\langle\operatorname{Tr}L_+,\partial_\nu h\rangle
=\langle(-\Delta-\kappa^2)L_+,h\rangle
-\langle L_+,(P-\kappa^2)h\rangle.
\]

符号为正、负这一顺序。L_+ 是真正 H1 升举，普通 Laplacian 在 L2；
不是 Dom(P) 元素。替换为同迹升举时，其零迹差在 Friedrichs
弱方程中消去。因此这是包含角点的合法弱 conormal 配对，不要求
锥点普通法向点值，也没有删除一圈后抛掉其 flux。

得到完整公式及全部外窗项：

\[
B_R=\langle F_+,MF_-\rangle-\langle L_+,NF_-\rangle
=K_{\rm vol}-J_\rho+R_{\rm ext},
\]
\[
K_{\rm vol}=\langle H_+,MH_-\rangle,\quad
J_\rho=\langle L_+,NH_-\rangle,
\]
\[
R_{\rm ext}=\langle Q_+,MH_-\rangle+\langle H_+,MQ_-\rangle
+\langle Q_+,MQ_-\rangle-\langle L_+,NQ_-\rangle.
\]

各配对为复双线性，不取 Hermitian 共轭。估计时用第一个输入的
复共轭作 Hilbert 测试向量，Cauchy–Schwarz 仍完全适用。

时间上的三个支撑相加，除以 kappa 后都落在 Theta 的平台内；
空间或所列物理变量导数不会扩大这项固定控制盒的统一支撑界。
因此 Theta 不引入隐含积分端项。固定 kappa 后暂以实频 omega
作分布测试，外腿变换及局部变换具有多项式增长，时间 mollifier
可在 Schwartz 频率测试下取极限；不必相乘未经定义的波前分布。

原物理项完整保留为

\[
B_{\rm out}=\langle C_BG_+,MC_AG_-\rangle
-\langle\chi_BG_+,NC_AG_-\rangle,
\]

其中 G_± 是同一有限词表、同一符号的完整 outgoing Phi_kappa 和。
这个 B_out 是有局部 rho 选择的项，仍不是完整散射核。
若 e_±=G_±-g_±，则 H_out=H+C e、L_out=L+chi e。
由下一节的任意衰减，F-H_out=Q-Ce 亦任意小；把这些差逐项代入
上式及 B_R，所有差仅经 M、N 及固定微分算子。因而
B_out-B_R 任意衰减的结论成立，没有调用隐藏全逆。

## 6. 全弯曲外腿、原始空间和边界域

T:529–590 保留精确 r=|q-Q|。写 v=r/kappa、w=s/kappa-v，
\[
g=e^{i\kappa r}(2\pi)^{-1}\int_0^\infty
e^{i\kappa^2w}w^{-1/2}(2v+w)^{-1/2}\psi(v+w)\,dw.
\]

v 在固定正紧区间；先分于 kappa^-2 再分部积分，给振幅及全部
固定 v 导数 O(kappa^-1)。移动波前已变成 w=0，没有冻结下端点，
没有把真实距离替成平面／二次相位。

固定 q 导数每次至多耗 kappa；物理源／靶导数和一次控制导数对
kappa r 的作用有界，因为像点速度 O(kappa^-1)，O_w 固定。
完整混合导数因此给 T:554 的 kappa^(h-1)，从而

\[
\|D H_\pm\|_2=O(1),\qquad
\|D L_\pm\|_2=O(\kappa^{-1}).
\]

二维完整自由变换是 (i/4)H_0^(1)(kappa r)。在其与 g 的差中，
1-psi 在波前邻域为零，远端振幅的 j 阶导数为 O(u^-1-j)。
Abel 正则化后分部积分，无穷远边界项消失；增加次数得到任意
kappa 衰减及所有预选源、门区和控制导数。这里处理了真实二维
时间尾，不依赖奇维 Huygens。q=-(-Delta-kappa²)e 只耗固定两阶
及 kappa²，可由 reserve 吸收，因此 Q 在 L2 任意小。

旧 O:393–399、247–250、422–428 的原始 D_j 声明确实撤回。
原始 H、Q、自由尾的非零迹仍可能使它们不在 D1；小不等于零。
新 T:258–260、315–320 没有把半图 C∞ 重新等同于倍化 odd 光滑性。
旧 chi=n² 反检验被保留为旧通用断言的反检验，不是新 radial cutoff
类中必须逐字包含的例子；新证明不再需要任何原始高阶域断言。

对固定源球／圆的 H^-J 分布，核的混合源导数支付 H^J 测试范数，
先得到真正的 L2 原始源界。之后 A:L2→D_j 耗 kappa^j；M、N
各耗自己的有限幂。提高任意衰减 reserve 后仍任意小。Q 虽可支撑
到锥点，M、N 的谱域映射仍适用；没有在锥点评价粗糙输入。

## 7. 全实指数、microlocalizer 补项及有限复合

T:443–510 的域论证成立。对固定光滑紧时间窗 a，令
h_a(eta)=integral a(t)e^(i eta t)dt，则

\[
m_a(\sigma)=\frac{h_a(\kappa+\sigma)-h_a(\kappa-\sigma)}{2i\sigma}.
\]

低谱含零点用均值公式，中带为 O(kappa^-1)，高谱任意衰减。
对 e=t-s<0，低谱必须多取 L>1-e；作者现在明确做了这一步。
因此对每一对固定实数 s,t，

\[
M_a:D_s\longrightarrow D_t=O(\kappa^{t-s-1}),\qquad
N:D_s\longrightarrow D_t=O(\kappa^{t-s}).
\]

后者用 -M_(rho'')-2i kappa M_(rho')，保留那个 kappa。
不是以中带粗界 |sigma²-kappa²|≤C kappa² 错算成额外两阶。
off-band 时乘该多项式则只花 reserve，任意衰减仍成立。

光滑倍化 gate 中 A 的核满足 kappa²(1+kappa|q-q'|)^-L 的 Schur
控制；导数交换、对偶、插值给 H^s 一致界。保持 odd 的紧支持
localizer 与离锥点局部椭圆图范数结合，给 D_s→D_s 一致界及
L2→D_j 的 kappa^j 界。A^t 同样成立，故 (15) 对滤波源成立。

I-A 只是同阶有界补项，未被称为快速小量；两端恒等分解有四个
精确体积项。它们全部保留，均由 L2 配对控制。J_rho 和 R_ext
在这些体积项之外继续保留。真正快速小的是 M(1-Pi)、N(1-Pi)
的谱尾；不把 Pi 移过 A，也不把这两种“补项”混同。

通用接口只用 C_i:D_(d_i)→L2。依次选择
第一块 D_s→D_(d_1)、中间块 L2→D_(d_i)、最后块 L2→D_t，
其幂数相加为

\[
(d_1-s-1)+\sum_{i=2}^{N_b-1}(d_i-1)+(t-1)
=t-s+\sum_i d_i-N_b.
\]

固定的一阶接口链 D_s→D_(s+r) 因而确为 kappa^(r-1)。不同模型
间的识别只在固定光滑门区进行，L2 接口无需高阶 Dirichlet 保持性。
任一 off-band 因子可预留所有固定后续损失，故余项仍任意小。

每把一个 M 因子换成 N，指数增加 1；只有在如 J_rho 的**端点**
配对中，H 换为 L 的 kappa^-1 才抵消它。不能据此说任意内部 N
插入也自动免费，更不能把物理 B 块的任意迭代直接套用纯 M 链。
当前 (19) 和文字保留了这个代价，没有宣称所有物理长链已经闭合。

## 8. 全物理导数、源圆全部模态与二维尺度

H=O(1)、L=O(kappa^-1)、M=O(kappa^-1)、N=O(1) 给
K_vol 和 J_rho 都为 O(kappa^-1)。全部 Q 项任意小，故 B_R、
B_out 也为该阶。一次物理控制导数必须作用到两腿及其 Q/L 项；
局部 P、chi、rho、A、Pi 在共同材料平移坐标中确实不变。
这不是由统一有界性猜测可微性。角度、模型或全图连接处的变化
不能据此宣称 P'=0。

源法向采用固定光滑延拓，高阶法向／切向导数是完整坐标导数的
有限组合，包含法向系数本身的导数。T:614–618 两条圆周公式正确；
三阶源坐标导数足以给法向核的 C² 圆周界。任意预选更高阶以更大
但固定的 reserve 支付，不声称全阶同时一致。

以源圆的径向外法向 nu_z=z/a 为约定，对相容 outgoing 数据，
实际 Green 双配对的局部消费者可写为

\[
\mathcal B[w](x)=\langle w,\partial_{\nu_z}B(x,\cdot)\rangle
-\langle\partial_{\nu_z}w,B(x,\cdot)\rangle.
\]

若用外部流体的内边界法向，两项整体换号。估计完整保留两个迹；
C² 圆周核给 Fourier 系数 O(kappa^-1(1+|n|)^-2)，加权
Cauchy–Schwarz 同时容纳 H^(1/2) 和 H^(-1/2)，n∈Z 全部保留。
这是局部 C^m 靶范数消费者，不是解析 Y 输出或完整 W_a 反馈。
也不把 plane／regular entire 输入放进 W_a。

尺度核查还包括新 N 项。令 U 是 x=Y+kappa q 的二维 L2 酉变换，
则物理固定频率窗满足

\[
M_{\rm phys}=\kappa^2 U M U^{-1},\qquad
N_{\rm phys}=U N U^{-1}.
\]

因此标量 M 核的 dilation factor 是 1，而 N 核为 kappa^-2；
H_phys=kappa^-2 H，L_phys=L，物理面积为 kappa² dq。
K_vol 的两交换子／两面积相消；J 的 N 核、单交换子／两面积也
恰好相消。边界形式则由弧长 kappa 与法向导数 kappa^-1 相消。
两种核查均给物理 O(R^-1/2)，没有遗漏新增提取项的尺度。
恢复预先固定 k,d 的相似变换只引入固定常数，不改变原入射系数。

## 9. 局部比较、四前沿和精确文献范围

T:639–665 的闭 form 能量论证给有限传播；Lipschitz 乘子保持
H_0^1，近似后无额外顶点 flux。比较必须包含两个**完整圆盘**
的 T2 因果邻域，而非仅 annuli，因为 L 和 Q 可到达顶点。
实际其他宏观节点距 c kappa，故在所供几何和固定控制盒下可用。
相等的是完整局部时间传播，不是两套几何的非局部 Pi 或完整逆。

精确 S(t) 没有挑掉 geometric、strict、mixed 或窗内重复路径；
全门区及精确 complements 也没有切掉任何几何前沿。
FHH 两个非负参数的边界没有被扔弃；这里无需以其首符号替代核。
“四前沿保留”仍指这项局部选择，不能扩展为无限重复次数或全时域。

本轮只使用已保存的准确主版本正文，没有重新下载或广泛检索。
下表文本读取含定义和所用证明，不声称整篇或 PDF 图像全读。

| workers/max/downloads/ 中版本 | 实际文本行段 | PDF SHA256 / TXT SHA256 |
|---|---|---|
| FHH 1505.01043v1 | 1–390、1740–2055；补读 280–390 覆盖截断 | 3b9cbba57586751ed2f8da7628d275d508f3766c026573e207115e00b76b5423 / bb84e3e6982ded04480166eed3092255c402bbeba340dfe2fedb508d6310afa7 |
| BW 1209.4883v2 | 118–135、235–350、620–907 | 8ea27c1a94569de34f6f08c24e28cea8360307bfc89367114b1ddae72a16ca3b / b5daa13dd4dcfb4acd583bdcf5f6d834e8ee06b21d29ee3d1850aef5427f965a |
| FW 1411.6913v3 | 361–405、1330–1485、2190–2510 | b2b64ca9c8832599bf665a917bbb651bc9e7ad7a4279697f6e70baef0a9503d7 / 99e15778733f836ecbb5fc8a39e6563717c5fc2c3bd1c2a057c8e5a4e063ef7a |

[FHH v1](https://arxiv.org/abs/1505.01043v1) 的 Theorems 0.3/0.4/0.7
及完整 Proposition 4.1 证明保留两个 s_i≥0、三个内部驻相变量，
Hessian determinant=-C omega、signature=1、联合三段长度和四个
Lagrangian。它是固定几何 microlocal 结论，mod smooth；不提供
本族长外腿的统一 remainder 域界。sine 与 half-wave 的阶差也保留。

[BW v2](https://arxiv.org/abs/1209.4883v2) 使用完整 Cauchy 尺度
E_s=D_s⊕D_(s-1)。Definition 1／Remark 1 的 geometric 是 link
上长度 pi 的局部 continuation；其非全局可逼近性不能忽略。
Lemmas 4–5 正是在删除中间 G 的三次锥相遇时使用 no-three-cone。
实际右角连接器的重复链仍违反该调用前件；本稿没有修复它。

[FW v3](https://arxiv.org/abs/1411.6913v3) 的 Theorem 3.5、§4.1
及完整 Lemma 6.1 继承 strict diffraction 和 nonconjugacy；后者
使用 link scattering kernel、cone Jacobi 输运及驻相组合，模光滑项。
其波迹或严格衍射首幅不能支付几何前沿交会处的完整统一点核。
新稿引用角色都标为 comparison，没有在证明中暗借这些未付界。

## 10. 新旧结论差异及仍未支付的消费者

| 旧 606 行单元 | 新完整修订 | 本次判断 |
|---|---|---|
| 将一般单腿的 odd 标记当作实际齐次源接合 | u=-ell+S*f，物理侧 forcing，显式两时间导数 | 局部真实边界连接已修复；E1 改字 |
| 原始 H 在所有 D_j，原始尾到任意 D_s | 明确撤回，只保留 raw L2／半图光滑，滤波或传播后进入 D_j | 合法收窄；不是恢复原错误结论 |
| volume-only 配对的物理解释 | B=K_vol-J_rho+R_ext，原 B_out 显式存在 | 新增同阶实质项，不能删 J |
| 所选 A 过渡块 | 该 K_A 作为径向完整 cutoff 选择下的组成部分，另保留 I-A | 不再以任意 A 自称全方向分解 |
| 任意光滑 seam 接口高阶域保持 | 只用 C:D_d→L2 和全实指数中间块 | 原固定复合指数得到完整合法证明 |
| 任意平滑门图／一般 cutoff 形式 | 完整小 annuli、径向 chi_A/B、出口 1-chi_B | 具体物理分割选择；不是逐字保留旧任意 cutoff 类 |
| 局部实际外腿前提 | 加全圆盘延拓和精确图重叠，明确未证全局词目录 | 条件边界更清楚，未偷证整个响应 |

全图第一未付箭头仍是物理 O(R) 及以后时间的统一晚时构造：任意
短边重复、实际右角 geometric chains、两个 Euclidean ends 的完整
尾及一次物理材料导数。宏观频率 K=R 下的 E_R、E'_R 需要真正满足
所需 D_(-J,c)→D_(J+2,c) 任意衰减，后者还须记录 R^-1 材料因子。
这里的局部 off-band E 不等于这些误差。

误差小量须先于 Neumann inversion；R E、R P'_j R E、R E'_j
等必须列出合法域链、P'_j 的二阶损失和两侧完整逆。
固定 N_b 的复合界不对 N_b 随 R 增长一致。新增 J 项也没有免费
支付所有时间窗边缘在长链中的累积。

T:681–686 的增长窗反检验仍准确：rho_T(t)=rho_0(t/T)，
在 sigma=kappa 时乘子模约 T integral rho_0/(2kappa)；T=kappa
是常数量级。薄谱环 Euclidean L2 包可逼近此值，但不支撑在固定
门区。这是否定一个仅靠自伴性推广的证明，不是实际 M 返回不衰减
的例子，更不是原题反例。

本轮实际 `fact_get` 读了 7408e92180c4a7e1 和 b878930cfbe3181a
的**完整已接受陈述**，未重新读其证明：前者为另一个固定 q 两臂
有限屏的完整 outgoing 返回和能量逆；后者在该几何上增加原单位
plane 照射、固定有限 R 后正厚度转移及两个实控制 rank。它们有
真实正面意义，但不能给当前多面板图转移一个完整逆或 M 返回。

也实际取回 GM177dc9fc2d72c58b 的完整 verification_report：
verdict=wrong、critical_errors 一项、gaps=[]、write_error=null。
错误是裸 localized resolvent 对任意 domain pair 的正则性；内部
delta 的二维 log 奇性否定 D_-2→D1。该旧拒绝没有否定后来修复接受
的 7408，更不能反对这里真正的紧时间光滑谱尾。

GM32a1e6d6f0e8fa78 实际为 AUTHOR counterexample，status=unverified，
无 native gate。它指出无限半线 s_H+chi p 的剩余迹为 (chi-1)p，
远处为 -p。新证明只把有限完整屏的 chi_tot 分割用于原完整源，
在无限局部模型上只施加部分边界输入 -chi V；没有重犯该全半线
齐次迹错误。其 AUTHOR 身份和反检验作用均保留。

完整 W_a→C^1_lambda Y、原 plane 的当前 M 几何加载、实际 M-rank、
正厚度、中央连通端口和最终两障碍全壁／完整复远场闭合都仍未建立。
源圆的局部 C^m 双配对不等于这些消费者。

## 11. 独立进展与难度判断

按 `assessing-genuine-mathematical-progress` 的四项标准，本轮 C3
为 **modest but real progress**，证据是 AUTHOR 完整稿与本次独立
审读，不是 fact graph 的新增真命题。遵守本任务无新 actor、无
主控／共享存储修改的边界，本判断只写在此报告。

1. 新理解：物理短窗边界提取不是 K_vol，必须有同阶 J_rho；
   明确的非零边界 lift 也把旧 seam delta-prime 问题放回正确位置。
2. 难度降低：当前局部源兼容从未证镜像闭包变成可直接验证的
   Friedrichs 升举和 Green 公式，确实是较小、现已完整处理的接口。
   全图晚时／完整逆仍需新的实质估计，不是剩下例行记账。
3. 关键引理：整个固定窗实际点核、全导数、真实尾、源圆及有限域链
   现有一致证明；不能因其主谱乘子旧已有便忽略新物理连接的价值。
4. 与历史比较：旧双驻相宽度和弱方向问题已被前一能量机制绕过；
   本轮进一步支付前次 G1。BW no-three-cone、宏观重复访问和
   full-inverse 障碍没有因此降低，不能称整个 C3 substantial closure。

C093–C095 的一般局部解析输入逆、同一原 plane 的有限实物理照射、
完整反馈／联合度数仍是高可信正面基线。本修订落实的是其中“原源
和每个真实响应项不能丢”的纪律，没有把三维环面估计导为二维事实，
也没有重审整库或取消 R001–R017 已完成的准确特殊类结果。

供主代理采用的最小动作是：保留整件完整单元，修正 E1 与 E2 的
文字层级，再按其真实局部条件考虑后续正式审查；不需要新增一个
只验证谱乘子的碎片命题。本审读自身不启动或分配任何 gate。

本任务自然结束。未提交事实、创建角色、修改原作者文件或主控／
共享存储，未运行数学计算，未变更模型、账号或 Goal，未对外发消息
或发布。交付为本报告；本 helper 的 review_sources 仅保存读取绑定副本。
