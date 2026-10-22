# U1：完整局部实一维性单元的整稿独立审计

2026-10-22，sub7，同一自然释放的 U1 份额。
执行任务：tasks/helper_complete_local_dimension_audit_20261022.md。
证据等级：**ADVICE / UNVERIFIED；不是 native verdict，也不是新增 fact。**

**结论：已完整读完指定的 1780 行报告、1234 行定理／证明、253 行自审、82 行引用和 23 行绑定，重新核对全部承重来源。未识别出这个完整局部定理在其准确范围内的承重错误或尚缺的数学引理。** 全阶系数、有限精确提升、固定 ε 的完整 collar／双向逆／产品域／法向商机制，以及 R001 排除非零平坦差的应用相互接合。下文列出两处应收紧的局部措辞；它们没有被实际证明用于扩大解析域，不改变数学结论。

所支持的候选仍是 GMfc4c9048756fd307：status=unverified、fact_id=null。审计覆盖整个实解空间结论，既不只审四阶系数，也不把未找到错误当作原生接受。原固定单平面波散射问题没有在此解决。未申请或使用 gate，未启动任何 actor，未改变 main 的分配、fact graph 或共享 GM。

本报告中的 L 行号及式号，除另有说明，均指 SHA256 为 fbbd70e572def9f1c08327f0e700dfbd340352fffd5433ca3ecb9aeea6fd18ce 的 1234 行 theorem.md。

## 1. 完整阅读、实际内容和哈希账本

已先读本项目固定 PROBLEM、OPERATOR、当前 GUIDANCE 和指定任务。任务 SHA256 为 069c2355721ac952a4b9e7b53a42c8693c1ed96019b90964d307df29fd909873；PROBLEM 为 064c7fe5c240f8af38f76e7ab722a4a846abb4e7329e4620f4267211ad68f815；OPERATOR 为 3116cb83779fe9a010dec240a9fec41c4163ce45bf273ffc25e37a5dbef66686。这里只执行有界整稿审计，不继承 main 的派工、持续 Goal 或宏审计职责。

### 1.1 当前完整交付物

| 对象 | 实际读取范围／字节 | SHA256 |
|---|---|---|
| worker_report/xhigh2/20261022T021445Z.md | 全部 1780 行，84219 字节；前言、正文、自审、引用、结束标记均读 | 717da0c339ffead39ddacd1cbcabe24fbc6389b0c18bebfba3a61b38b7d26706 |
| workers/xhigh2/drafts/U1_dimension/theorem.md | 全部 1234 行，55965 字符、56015 字节 | fbbd70e572def9f1c08327f0e700dfbd340352fffd5433ca3ecb9aeea6fd18ce |
| 同目录 self_audit.md | 全部 253 行，12675 字节 | fa3897f3e70aedbc8107ede20b2ea345f9fbe4d22a631e78a7eff51397a4214c |
| 同目录 external_refs.json | 全部 82 行、所有字段，5553 字节 | 281ec8461e4b978a27859c36e6d0cc627b8ed5aa64c8cad8b6c11df403494008 |
| 同目录 binding.json | 全部 23 行、所有字段 | 90d270b0fd7b8ad34d08431b7aa5aebfbf8b1b0ad5803f38feed8877a257993a |

阅读报告的连续范围为 1–400、401–800、801–1200、1201–1780，没有跳过正文。报告 L198–1431、L1437–1689、L1696–1777 分别与独立 theorem、自审、引用文件逐字相同，包含末尾换行；三项均以 cmp 实际比较成功。因此全文阅读也覆盖这三份独立文件的全部内容，不是只检查摘要或哈希。binding.json 的三项 SHA 又逐项执行文件校验，全部匹配。

直接 gm_get 初次显式传 project 名返回执行错误；省去该可选参数、使用本 session 已固定的本项目 MCP 后，完整 gm_get／fact_get 成功。没有 CLI 角色绕过、服务重启或新 actor。成功原始内容保存在本 helper 的：

- subagents/sub7/gm_fc4c9048756fd307_fresh.json；
- subagents/sub7/gm_fc4c9048756fd307_evidence.md；
- subagents/sub7/native483_dimension_fresh.json；
- subagents/sub7/native483_dimension_statement.md、native483_dimension_proof.md；
- subagents/sub7/gm_01a2d0e283e483a4_dimension_fresh.json。

GMfc 的实际对象为 author=xhigh2、timestamp_utc=2026-10-22T02:13:21.947302+00:00、kind=proof_attempt、verifiable=true、status=unverified、fact_id=null、glossary={}。verifiable=true 不是接受。

已读其完整 claim、evidence 和全部 links：plan_id=551b396e08b850d0、正文及自审路径／哈希、全部结构化 external_refs、唯一 native predecessor、两项 internal_adoptions、新数学、首未付箭头、反检验与操作计数。**evidence 的 55965 字符逐字等于独立 theorem.md**；提取时不增减末尾换行。links.external_refs 与 82 行 JSON 经键排序后逐字段相等；不是只比引用标题。links 中两项内部采用分别绑定 GM01 的 5b8d… 哈希和 R001 的 d64c… 哈希。binding.json 明确 AUTHOR_UNVERIFIED、native_gate_used=false，与实际 GM 状态一致。

### 1.2 完整采用源和既有审查

| 对象 | 本轮实际阅读 | SHA256／绑定 |
|---|---|---|
| GM01a2d0e283e483a4 的 fixed_epsilon_obstruction.md | 完整 915 行；本 helper 已存 evidence 本轮全部重读，并由新的 gm_get 完整 evidence 再逐字比较 | 5b8d11d318ecd446b3b509ce1feb13d5b2bd247e906fab28fe9901057fb6b2d0 |
| literature/notes/fixed_epsilon_whole_audit.md | 完整 258 行；只作待核对 ADVICE | e3be883ca02dd08baa817de327ae9357ac5be5f321a0f87de37ccbbc7b1c782e |
| literature/notes/finite_order_wall_scope_probe.md | 完整 395 行；一般阶和历史接口建议，不是前驱 fact | b343347f8b6d82e3652917a8334bf8dd6c10c3bb4861b7332a2fea239f0413fe |
| native483 的实际 statement | 全部 7473 字符，167 个逻辑行；原字符串无末尾 LF | bd6bd0b8a4c51c89e7a52dc840c6fc4c6bcddb362b9554fad46b1f29b206aeb6 |
| native483 的实际 proof | 全部 22550 字符，522 个逻辑行；无末尾 LF | 946a5c27aacee5621212aaaefc314b7980980caf5237d59db89a5c51a77beb30 |

新的 GM01 读回仍为 unverified、fact_id=null，41690 字符 evidence 与已存 915 行 source 完全相同。其当前单元及更早 752 行 collar 来源没有被提升为原生前驱。本次实际全文重读的是完整 915 行内部采用版；不宣称另外重读旧 752 行原稿及其全部附件。

native483 新读回的 statement／proof 与本 helper 上轮提取文件逐字相同，predecessors=[]、glossary_introduces={}。其接受范围是精确族／完整壁／chart、四阶解析参考及一阶变分障碍；本次只需要其精确族和完整几何，一般阶和固定 ε 结论均由当前单元另证。

### 1.3 R001 原件、两个实际 S1 审查和真正的包绑定

全部 Git 对象只取自本项目已供应的 materials/rethlas-history-20261021/repository.git，固定提交 ce7d35d53c1c7ead4963a728ad03423a3107dbb8。未读取任何其他项目或旧运行目录。

| 固定对象 | 本轮实际阅读／核对 | SHA256 |
|---|---|---|
| research/CB2D_UNIQUENESS/rounds/R001/results/math/C/BOUNDARY_ORDER_AND_TRANSFER.md | 全部 91 行，6134 字节；与 R017/input/references/R001_BOUNDARY_ORDER.md 供应副本逐字相同 | d64cb362dcdfa74ddf74120229916edd58dd3ffbe8c8a6746b6e1f5ee218926e |
| 同轮 results/reviews/pde_review/FIRST_REPORT.md | L1–76；完整审查身份／阅读绑定、原假设和全部 S1 两条重建，含 C033 频率段 | 431b211dac8f00626bc6138f39893b96f995bbd1d3bcea0274f9878b3eacc6b8 |
| 同轮 results/reviews/physics_review/FIRST_REPORT.md | L1–76；完整框架／绑定及全部 S1，含符号、移心、乘积和三维辅助 lift | e2a81cd53aeecf9804283681c7aa6e0548f6642600d371c4e91efb6502875eb0 |
| 两审查各自 packet/FROZEN_MANIFEST.json | 两个完整文件均取回、哈希相同；定向读取 BO 对象绑定，不声称重审包内其余 20 项 | 57a232bce0522c6910bd846c6271537bf2cf5fb16200439c013b685927bd2ee7 |

不只相信两份报告写出的 manifest 哈希：两个实际 manifest 的 BO 行确实都是 d64cb…、6134 字节；两个各自 packet/results/cb2d/CB2D-R001-20261016/math/C/BOUNDARY_ORDER_AND_TRANSFER.md 又分别与原 91 行文件逐字相同。原件、供应副本、两审查实际所见对象四者绑定一致。

保存的副本为本 helper 的 r001_boundary_order_original.md、r001_pde_review_original.md、r001_physics_review_original.md 以及两个 r001_*_manifest_original.json。读取 S1 不冒称重新审完 S2–S7。两份历史审查对 S1 都未发现实质错误；原审查的高可信基线保留，不被当前缺少 native 登记所否定。

### 1.4 实际外部数学输入

| 来源 | 本轮实际读取范围 | 精确保存件 |
|---|---|---|
| CDN Part I，hal-00453934v2 | 版本页；保存文本 L4950–6110 全部，包括局部系统定义、§§2.4–2.7 完整论证、Remark 2.5.4、2.6.8 和 Theorem 2.7.1(i) | workers/xhigh2/downloads/CoDaNi_Analytic_Part_I.pdf；PDF SHA 56b1b579f7f0ae055ba8366da69307f461e37a0e20faf5c30d336df6ebbc9a38；TXT SHA 373f20ad9212dc622f850467e1b0957f79dd5a66e4a476ebcb820e5aa3f746e9 |
| CDN arXiv:1002.1772v3 | 版本页及保存文本 L588–650，含 §2 引入、完整 Proposition 2.1 和证明指向 Part I 的说明 | literature/papers/1002.1772v3.pdf；PDF SHA 3cf557972809253c6d902fce3146741b1ce07de7c7786d16dc8674374a5a8182；TXT SHA 93f811f6c2315fff6bedec1af91250ee3fd0fe6a19c46feec2e3ae3a13da236e |
| MHP11 Vekua technique | 本轮不重读原论文；完整读当前内部核证明和 native483 实际 proof | 只作技术归属，当前没有另加黑箱 Vekua 定理 |

原来源为 [CDN Part I](https://dauge.pages.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf) 和 [arXiv 指定 v3](https://arxiv.org/abs/1002.1772v3)。本轮使用已保存且哈希相符的原文，没有冗余下载或广泛综述，也不宣称重新在线核对所有版本记录。Part I 保存件标明 2010-02-08 v2；arXiv 页边为 v3／2011-10-28。保留此前已说明的排印日期差异，不据此制造另一版本。

进展比较另定向读取当前 ROUTES 的 U1／02:15 宏审计条目及本轮已有 U1 历史，SURVEY 的曲壁反射／零集除法及正面历史范围，planar_positive_history_coverage 的 R010／R013 项和 history_r017_interfaces 的真实共同芽／隐藏流体项。它们用于定位历史和剩余困难，不是当前证明的新增前驱，也不是本轮整库重审。

## 2. 审计支持的准确结论及量词

在原指定连续辐角
\[
 -9\pi/16<\arg z<17\pi/16
\]
及原完整 Vekua 系列下，固定 \(k>0\)，取
\(a=k/\sqrt2,\ K=k^2/4,\lambda=e^{i\pi/8}\)，
\(u_\epsilon=\sin(ax)\sin(ay)+\epsilon q\)。

候选结论是：存在仅依赖该族几何和 \(k\) 的 \(R_0,\epsilon_*>0\)，使每个固定实 \(0<|\epsilon|<\epsilon_*\)、每个 \(0<R<R_0\)，在完整物理圆盘中两真实流体半域
\[
H_h=B_R\cap\{y>g_h(x)\},\qquad H_v=B_R\cap\{x>g_v(y)\}
\]
上，所有符合完整壁零值、壁及顶点光滑、同一正 \(k\) Helmholtz PDE、整个实际开重叠相等的实场对，恰为同一个实数倍
\[
(v_h,v_v)=\alpha(u_\epsilon|_{H_h},u_\epsilon|_{H_v}),
\qquad \alpha=v_{xy}(0)/a^2.
\]

反向包含由 \(u_\epsilon\) 的实际 PDE／壁／光滑性给出，且它有非零二阶项，所以不是仅“至多一维”。未知场无有限阶、解析性、ε 正则性或 ε→0 一致性前提。人工外圆没有零值或正则性要求。

L34–52 的 chart 论证确实支付连通性：\(X(s,t)=(s+g_v(t),t+g_h(s))\)，两个定义函数与 \(t,s\) 的误差分别至多 \(\eta^2|t|,\eta^2|s|\)，保持侧别；\(\partial_r|X(r\theta)|^2=2r(1+O(\eta))>0\)，故圆盘逆像的上部、右部、正象限部分连通。实际重叠含开扇区，而非只是一条轴。

内部证明半径可依赖这一个场、其后来确定的有限阶和固定 ε。获得一个较小邻域中的相等后，在原连通 \(H_h,H_v\) 中继续，才给最初任意 \(R<R_0\) 的结论。不存在偷换成“只对依赖未知场的圆盘成立”的量词。

## 3. 全部有限阶与精确 Helmholtz 提升：L121–217

由真实重叠识别共同导数，再沿两完整平坦移动壁取 jets，得 \(v_{i,0}=v_{0,j}=0\)。物理 PDE 在流体内求导再趋顶点，给
\[
 v_{i,j+2}=-v_{i+2,j}-k^2v_{i,j}.
\]
从两轴分别归纳，任何一个指标为偶数的系数均为零。此处只断言 jets 双奇，不反射未知场穿过非解析壁。

有限首阶必是 \(n=2m\)，且
\[
P_n=\frac{a^2L}{n}\Im z^n,\qquad
L=\frac{\partial_x^{n-1}\partial_yv(0)}{a^2(n-1)!}\ne0.
\]
齐次调和多项式的实部由 y 奇性排除；偶数 n 时虚部也在 x 上为奇。横／竖坐标法向首项的符号是 \(1,\sigma_n=(-1)^{m-1}\)。

精确提升的相邻项确实消去：
\[
\mathcal L_kB_j=B_j\sum_{\ell\ge0}
 \frac{(-K)^\ell j!(x^2+y^2)^\ell}{\ell!(j+\ell)!},\qquad
\Delta[(x^2+y^2)^\ell B_j]=4\ell(j+\ell)(x^2+y^2)^{\ell-1}B_j.
\]
有限三角归纳的残余 Laplacian 为已消去的低两阶残余乘 \(-k^2\)。取 \(N=n+2\)，只需两个可能非零的谐波 \(B_n,B_{n+2}\)，但保留它们各自的全部径向系列。A 是精确整 Helmholtz 解、双轴零、\(J_NA=J_Nv\)，不是截断多项式或假设收敛的无限 jet。

强制径向修正是
\[
-\frac{k^2}{4(n+1)}(x^2+y^2)P_n,
\]
自由项可写 \(\frac{a^2B}{n+2}\Im z^{n+2}\)。它的竖向符号变为 \(-\sigma_n\)，这是不能漏掉的一次变号。

以 \(D(t)=a\sin(at)=a^2t(1-k^2t^2/12+O(t^4))\) 除坐标法向导数，得到
\[
\delta_n=\frac{k^2(n-2)}{12(n+1)},\quad
R_h=Lt^{n-2}+(B+\delta_nL)t^n+O(t^{n+2}),
\]
\[
R_v=\sigma_nLt^{n-2}+\sigma_n(\delta_nL-B)t^n+O(t^{n+2}).
\]
由 \(i^{n-2}=\sigma_n,\ i^n=-\sigma_n\)，两项差分别为
\[
R_h(r)-R_v(ir)=\gamma_nLr^n+O(r^{n+2}),\quad
R_v(r)-R_h(ir)=\sigma_n\gamma_nLr^n+O(r^{n+2}),
\quad \gamma_n=\frac{k^2(n-2)}{6(n+1)}.
\]
首项和任意 B 都消去。以上对所有 \(m\ge2\) 一次证明，不是小阶表格或计算外推。n=4 恢复 native483，只作一致性检查；n=2 为唯一此处的首阶共振。

## 4. 完整 collar 的实际支付：L219–386

Q 同时保留 \(\Xi^mH_m(Z)\) 和 \(Z^mH_m^*(\Xi)\)。径向原函数的端点界和双阶乘主界给局部正规收敛及 \(Q_{Z\Xi}=-KQ\)。四个轴方向在原 \(S\times S^*\) 中都有固定余量。

在非零壁参数 \(t_0\)、尺度 \(r=|t_0|\) 上，完整壁方程
\[
 D(\tau)n+\sin(a\tau)(\sin(an)-an)+\epsilon Q_j(\tau,n)=0
\]
的小根收缩给真实图的全纯延拓，弱指数 \(b_0>0\) 支付统一缩放解析模数。小根的唯一性负责与实际图识别和图盘之间的粘合；不是另选复壁。

令 \(w=v-A\)，缩放／压平后算子完整为
\[
L_r=\partial_\xi^2-2G'\partial_\xi\partial_\nu+
(1+(G')^2)\partial_\nu^2-G''\partial_\nu+(kr)^2.
\]
主矩阵行列式为一；混合项、漂移及势均保留。w 的壁迹不是零，而是 \(b_r(\xi)=-A(t_0+r\xi,g(t_0+r\xi))\)。常法向 lift \(B_r=b_r(\xi)\) 给
\[
Y_r=W_r-B_r,\quad Y_r|_{\nu=0}=0,\qquad
L_rY_r=-b_r''-(kr)^2b_r.
\]
由于 A 双轴零，\(A=xyA_1\)；真实图的指数小量给 b_r 的复盘及全部阶乘界。有限 Taylor 余项给 \(H^1\) 振幅 \(r^{N+1}\)，forcing 的指数吸收任何固定 N 的同一幂，不要求对 N 一致。

CDN 所需统一性逐项成立。零迹紧支撑函数作 H² 奇延拓后，Fourier Hessian 估计控制 Laplacian；小 G' 的主部差吸收，G''、势及 cutoff 交换子由 H¹ 控制。identity trace 与切向导数交换，所以只需这一零迹基准估计。其后切向归纳和法向恢复使用共同解析模数及 \((1+(G')^2)^{-1}\) 的共同界。

实际原文 Remark 2.6.8 的常数依赖恰是固定尺度、低阶常数、逆法向系数、系数解析模数。Remark 2.5.4 容许矩形嵌套域；不需对人工盒角施加解析边界条件。所有应用点均非零，不在顶点调用解析壁定理。

阶乘估计再用固定半盒 H²→C⁰ 给统一 Taylor 半径；上半盒 Taylor 余项识别真实解，恒等定理继续其原算子方程，才产生真正的跨负壁 Helmholtz 延拓。任意跨壁光滑延拓仅用于较早的有限 Taylor 估计。

同族图矩形的交集连通并含原流体开条带，因此所有尺度上的延拓相等；两种负壁窄锥可以分离。与两原半域及实际重叠一起粘成同一个场，覆盖有角余量的 \(S_{2\delta}\)，在 \(S_\delta\) 上保留
\[
|D^\alpha(\widetilde v-A)|\le Cr^{N+1-|\alpha|},\quad |\alpha|\le2.
\]
未填补缺失象限，也未假设原弯曲并域可作径向积分域。

## 5. 完整双向 Volterra 逆及顶点：L388–483

独立核对了从 (24) 到 (26) 的变量替换：T 核是 \(-J_\eta(r,s)/s\)，S 核是 \(+J_\eta(s,r)/s\)。两个表面除 s 因子均可去。

(27) 的 beta 积分保留 \((-1)^\ell\) 和 \(r(\ell+1)+t(j+1)\)；j=ℓ=0 时为 \((r^2-t^2)/2\)。卷积内的有限二项式和留下 \(t^n-(-r)^n\)，得到
\[
J_\eta(t,r)-J_\eta(r,t)=
\int_t^r J_\eta(t,s)J_\eta(r,s)\frac{ds}{s}.
\]
全级数在闭三角形一致收敛，Fubini 和两端点合法；故 \(T_\eta S_\eta=I\)。有界 Volterra 核的迭代界再给可逆性及 \(S_\eta T_\eta=I\)，包括连续平坦输入与复 η。没有用“同 Taylor 系列”判定可逆性。

调和化的 Euler 算子递推保留 m=0 的上端值 f；m≥1 两端为零。二维恒等式
\[
\Delta(r^{2m}f)=r^{2m}\Delta f+4mr^{2m-2}(E+m)f
\]
使完整系列相邻项消去。所有径向段此时在已经得到的 \(S_\delta\) 中，且有足够的二阶端点界，故 \(H=S_K\widetilde v\) 真正调和并可完整恢复。

对 \(d=H-H_A\) 的两阶导数，链式法则中的 t 因子与余项恰合为 \(t^{N+1}\)，所以有限幂不损失。单连通扇区中 \(d_x-id_y\) 的原函数通过小圆弧 \(O(r^{N+1})\) 的积分得到共同顶点归一化。F 是一个势，未知平坦部分保留在 \(G_0\)，没有按不同扇区独立选虚常数。

## 6. 双特征产品域、全部支和尖锐物理指数：L484–582

(31) 在两个独立特征变量的 \(S_\delta\times S_\delta^*\) 上定义完整全纯函数，解 \(V_{Z\Xi}=-KV\)；物理切片由完整逆精确等于 \(\widetilde v\)。A 的同类表示也由实开集上的逐变量恒等定理识别。

先在平衡产品域给零阶 \(O(r^{N+1})\)，再用半径 \(c_\gamma r\) 的真实产品 Cauchy 盘得到所有 p+q≤2 的纯／混合导数。不能用只有物理切片的界替代这一步，当前稿没有这样做。

| 位置 | (Z,Ξ) 及规定辐角 | 基指数 |
|---|---|---|
| 正水平物理轴 | (r,r)，(0,0) | λ、\(\bar\lambda\) |
| 正竖直物理轴 | (ir,−ir)，(π/2,−π/2) | \(\bar\lambda\)、λ |
| 负水平物理轴 | (−r,−r)，(π,−π) | ν、\(\bar\nu\) |
| 负竖直物理轴 | (−ir,ir)，(−π/2,π/2) | \(\bar\nu\)、ν |
| 正竖直参数继续至 τ=ir | (−r,r) | 是复继续点，不是负水平物理点 |

在闭右半参数扇区上，每个基指数实衰减系数至少为 \(b=\sin(\pi/8)\)。在指数窄法向盘内，指数的改变量 \(O(r^{-3/2}|n|)=o(1)\)。完整原函数和导数系列给 \(|Q_j|\le CE_*,\ |\partial_nQ_j|\le Cr^{-3/2}E_*\)，重新收缩给 \(|g_j|\le C|\epsilon|r^{-1}E_*\)。

负物理轴独立重复这一步，取精确 \(E_-=e^{-b/\sqrt r}\)。它不是从 \(e^{-b_0/\sqrt r}\) 的弱 collar 界推出。式 (36) 的复 \(|s|\le2\) 整段和式 (37) 的全部负物理段均处于产品域固定角余量内；不仅是壁端点被覆盖。

## 7. 实际整壁商与一般阶误差：L584–716

完整线段积分恒等式是
\[
 u_\epsilon(\text{axis})=-g_jN_j[u_\epsilon],\qquad
 \widetilde v(\text{axis})=-g_jN_j[\widetilde v],
\]
其中 N_j 是整个坐标法向段的平均导数。两负号消去后才有
\[
 f_j=\epsilon Q_j\,C_j/B_j.
\]
没有除以 q、g_j 或振荡余弦；负参数 D 的符号没有丢失。平均导数也没有换成壁端点法向导数。

正壁端点处在另一真实流体半域内；从实际开重叠相容性得到该场的真实零值。由产品域中完整零壁恒等式的全纯性继续到复参数域，之后才估计误差。负壁及其轴点则由真实 collar 支付。

用 \(C_j^0=DR_j\) 精确相减：
\[
 C_j/B_j-R_j=(C_j-C_j^0-R_j(B_j-D))/B_j.
\]
全段估计分别为
\[
|B_j-D|\le C|\epsilon|r^{-3/2}E_*,
\quad |B_j|\ge c_kr/2,\quad
|C_j-C_j^0|\le Cr^N+Cr^{n-2}|g_j|,
\]
\[
 |C_j^0|\le Cr^{n-1},\qquad |R_j|\le Cr^{n-2}.
\]
三个商误差是 \(r^{N-1}\)、\(|\epsilon|r^{n-4}E_*\)、\(|\epsilon|r^{n-9/2}E_*\)。最后一个来自已知 Q 对分母的影响，支配第二个。

关键是先从边界恒等式提出 \(\epsilon Q_j\)，再得到
\[
 |e_j|\le C\left(|\epsilon|r^{N-1}E_*+
 \epsilon^2r^{n-9/2}E_*^2\right).
\]
未知多项式余项从来没有裸加到指数数据里；所有未知解析高阶项和平坦项仍在这个界内。n=4、N=10 时恢复旧单元的 r⁹ 与 r⁻¹/²；新取 N=n+2 并未遗漏新幂数。

## 8. 全权算子、合法旋转和两个实际缺陷：L718–926

权积分证明允许任意固定实 p。p<0 时，设 \(u=t^{-1/2}\)，用 \(\log u\le u-1\) 吸收 \(t^p\)，但保留端点的精确指数 E。随后完整 m 系列给
\[
|(T_\eta-I)e|+|(S_\eta-I)e|
 \le C r^{p+5/2}\mathcal E^{q_0},\qquad q_0=1,2,\quad\eta=\pm K.
\]
S 的额外 \(t^{m-1}\) 不增大界。对两个误差上界之和直接积分即可，无需把实际全纯误差拆成两个全纯函数。

复参数上同一证明成立，且全核代入 ir 给精确 K→−K 旋转。虚轴界此前已在整个产品／参数域取得；\(E(ir)=E_++E_-\le2E_-\)。不存在把正实轴小量不加论证地旋转。

一个实际势给
\[
p_h(\tau)=\frac{F(\tau)+F^*(\tau)}2,\qquad
p_v(\tau)=\frac{F(i\tau)+F^*(-i\tau)}2.
\]
在 τ=ir 取实部，得到两条完整物理同轴和的兼容式 (56)。例如 \(2\Re p_v(ir)=\Re F(-r)+\Re F(r)\)，不是识别 V(−r,r) 与 V(−r,−r)。四射线和全部实际重叠都在这个推导中。

完整 Q 的各轴身份及实偶 \(R_j\) 给 (60)：
\[
0=\epsilon D_h^A+\mathfrak e_h,\quad
0=\epsilon D_v^A+\mathfrak e_v,
\]
其中各个 S_K／S_−K 和所有误差项都保留，且
\[
|\mathfrak e_j|\le C\left(|\epsilon|r^{N-1}E_-+
\epsilon^2r^{n-9/2}E_-^2\right).
\]

对任一指数 \(F_d\)，内层 T 的完整修正乘 \(R=O(r^{n-2})\)，再估计外层 S 的完整修正，给
\[
C_\eta[R]F_d=RF_d+O(r^{n+1/2}e^{-\Re d/\sqrt r}).
\]
因此全尾项比 \(r^nE_-\) 小 \(r^{1/2}\)，不能抵消已经算出的全阶系数。取 \(r_\ell=(c/(2\pi\ell))^2\)，\(G(r_\ell)/E_-(r_\ell)\to1\)，两主极限为 \(\gamma_nL,\sigma_n\gamma_nL\)。

最后固定非零 ε、取 N=n+2 后，
\[
\frac{|\mathfrak e_j(r_\ell)|}{|\epsilon|r_\ell^nE_-(r_\ell)}
 \le C\left(r_\ell+|\epsilon|r_\ell^{-9/2}E_-(r_\ell)\right)\to0.
\]
与 k>0、n≥4、L≠0 的主极限矛盾。常数允许依赖这个 n 和这一个场；不需要跨全部阶的一致估计，更没有先令 ε→0。两个缺陷都来自同一场，任一个非零极限已足够。

## 9. R001 的实际承重应用：L928–1065

91 行原证明的前提确是：连通域内非零实 Helmholtz 解，在一个普通 C∞ 图的一侧定义、光滑到整段图、图上零。它不要求实际散射输入、解析壁、固定消失阶或正法向导数。当前 H_h 在 0 正是这种普通边界图。

独立复核其核心符号。对调和 lift，令 \(X=x-y,\omega=s^2-|X|^2\)，H、I、J 按原稿定义。积分 \(div(v\nabla v\,\omega^2)\) 得 \(I=4\int v(X\cdot\nabla v)\omega\)；再积分 \(div(Xv^2\omega)\) 得
\[
sH'=(d+2)H+I/2.
\]
Rellich 向量在零 Dirichlet 图上的通量为
\(- (X\cdot\nu)|\nabla v|^2\)。其加权散度是 \((d+2)I-sI'+8J\)，故整理为
\[
sI'=(d+2)I+8J+B,\qquad
B=\int_{\partial O}(X\cdot\nu)|\nabla v|^2\omega^2.
\]
B 的正号正确。Cauchy–Schwarz 的常数为 \(I^2\le16HJ\)，因此 B≥0 时频率不减。

移心 \(y=A_0r^2e_d\) 使图上
\[
X\cdot\nu=
\frac{x'\cdot Df-f+A_0r^2}{\sqrt{1+|Df|^2}}\ge0
\]
对 \(s\le r-A_0r^2\) 同时成立。中心依赖外层比较尺度 r；在这一次 s 单调性论证中中心固定，未对移动中心求导。

两中心正部权比较方向正确。选择 \(s_1=r/4-A_0r^2,s_2=r/2+A_0r^2,s_3=r-A_0r^2\) 后：
\[
H_y(s_1)\le G_0(r/4),\quad
H_y(s_2)\ge G_0(r/2),\quad H_y(s_3)\le G_0(r).
\]
log H 的凸性给原式 (70)；\(\Lambda(A_0r)=1+O(r)\)，二进尺度的乘积有限，遂有 \(G_0(r)\ge c r^\beta\)。全阶平坦会给任意 N 的上界 \(C_Nr^{2N+d+2}\)，矛盾。

\[
v(x_1,x_2,t)=e^{kt}w(x_1,x_2)
\]
的 t 二阶导数恰消去 \(\Delta_xw=-k^2w\)，所以辅助调和维数是三。壁图只增加一个切向 t 变量，Hessian 界及零迹保持；平面全阶平坦蕴含三维 lift 全阶平坦。内部解析性和连通性负责非零解不在某个局部开集恒零。

这里没有三维物理散射输入、未知场的跨壁物理继续，或对再入角的边界频率定理。R001 是已审正面基线；当前定向核对只是确认它的完整原证明已正确纳入这一新使用。

## 10. 相同实倍数的扣除、全部余项情形：L1067–1126

非零相容对在每个半域都非零，否则真实开重叠及另一半域内部 UCP 使两者都零。故 R001 可先保证 v 有有限非零首阶。双奇 jets 使它为偶数且至少二；前面排除所有 n≥4。

二阶方向由实际 \(u_\epsilon\) 实现，\(J_2u_\epsilon=a^2xy\)。参考 \(u_0\) 的两个商严格为 1，所以两完整缺陷严格为零，不只是 γ₂=0 的形式观察。

以共同 jet 决定的同一实数 \(\alpha=v_{xy}(0)/a^2\) 在原两半域分别相减。两差仍满足完全相同的 PDE、整壁零值、光滑性和实际开重叠相等。

必须分开的三种情形，正文均已处理：

1. 零芽：分别在实际连通 H_h、H_v 中 UCP，得到整个原截断上零。
2. 非零有限首阶差：二阶已消，双奇性使其首阶 n≥4，用完整固定 ε 矛盾排除。
3. 非零全阶平坦差：非零性在两半域同时成立；在 H_h 的普通壁点 0 用 R001 排除。

只在一个半域零也由重叠归入第一种情形。没有以相同全部 jets 代替相同场，没有把 R013 的真实共同开芽定理改成 jets 定理，也没有漏掉起初就全阶平坦的非零候选。

## 11. 最强反检验：平坦扇区模式仍有效，但不满足真实移动壁

保留原诊断，不能把它当作已经失效的反例。取整数 M≥2，
\[
d_M=Mc+ib,\quad f_M(z)=z^4e^{-d_M/\sqrt z},\quad
h_1=\Re f_M,\quad h_2(x,y)=h_1(y,x),\quad
\Psi=T_K(h_1-h_2).
\]
对每个固定 M 取足够小的扇区角余量，它们在所需三象限扇区上平坦且解相应方程。正轴衰减系数为 Mc 与 \((Mc+b)/\sqrt2\)，均大于 c。负水平轴 h_1 的衰减系数恰为 b，h_2 的为 \((Mc-b)/\sqrt2>b\)。沿原 \(r_\ell\)，整数 M 使慢项余弦为一。

完整 T_K 修正增加 \(r^{5/2}\)，故
\[
\frac{\Psi(-r_\ell,0)}{r_\ell^4E_-(r_\ell)}\to1,\qquad
\frac{\Psi(0,-r_\ell)}{r_\ell^4E_-(r_\ell)}\to-1.
\]
这继续反驳“相同 jets 加很小的正实迹足以控制旋转误差”。

还可直接检查实际移动壁，而不循环调用本候选结论。已付的真实位移是 \(g_j(-r)=O(|\epsilon|r^{-1}E_-)\)。在该全短段上，显式指数导数及其完整径向系列给 \(|\nabla\Psi|\le Cr^{5/2}E_-\)：指数变化为 \(O(r^{-3/2}|g_j|)=o(1)\)，故保留 b。于是
\[
\frac{|\Psi(-r,g_h(-r))-\Psi(-r,0)|}{r^4E_-}
 \le C|\epsilon|r^{-5/2}E_-\to0,
\]
竖段同理。该模式在两条真实负壁上的归一极限仍分别为 +1、−1，故它本身不满足完整零壁前提。以上是本审计中的解析反检验，不是新增接受事实，也未使用数值计算。

把未知平坦项加到一个非零 jet 参考上的更一般尝试，不能仅由“该模式不满足边界”一语排除；真正覆盖任意未知修正的是 §§6–9 的完整复商界和实际四射线兼容。正文的证明确实保留了这项工作。单独的平坦零壁差则由 R001 另行排除。

ε=0 时有独立高阶解析轴零 Helmholtz 场，说明非零 ε 限制必要。k=0 时强制 γ_n 消失，但原 a sin(at) 也退化，不能把本族公式直接除下去；非退化谐模型允许同零集复合，与此正频率结论不冲突。丢掉负壁或整个实际开重叠也会丢掉当前 collar／单势兼容的前提。

## 12. 错误／缺口清单和精确修补要求

**本次未发现承重数学缺口。** 不把尚无 native gate 列作缺失数学引理，也不把审计结论写成验收。需要记录的两点属于可明确定位的措辞收紧：

| 位置 | 原措辞的严格问题 | 影响与完整澄清要求 |
|---|---|---|
| L634–647，尤其 L644–645 | “holomorphic on an open neighborhood of the closed half-disk” 若字面含 τ=0，会错误要求顶点全纯。 | 全文实际域均为 \(0<\lvert\tau\rvert<R\) 的穿孔扇区，径向端点只用连续／加权界，未调用顶点解析性。把措辞写成“去掉 0 的闭右半圆盘在穿孔域内的开邻域上全纯；τ=0 仅取已证明的端点极限”。不需新估计。 |
| L203 | “entire reference quotients” 若按复分析术语理解为整个复平面整函数，未由 A 整函数推出：除 sin(at) 可在远处有极点。 | L193 已准确限定 near zero，所有 R_j 和 i 旋转只在小邻域使用。改为“exact reference quotients, holomorphic near zero after removal at zero”。不需全平面可去性证明。 |

这两点都没有使某个承重推理失效；给出它们是为了使正式陈述与实际已证明的局部域完全一致。所有原稿保持未改动，修订决定留给作者／main。

若将来有人坚持上述两个字面更强结论，当前证据不支持它们；本审计支持的是正文明确域内的局部定理。不能借本报告把未知场继续到原点整复邻域，或把参考商在任意复参数上使用。

## 13. 独立进展与剩余困难判断

应用 assessing-genuine-mathematical-progress，并比较近两小时 U1 的 native483、一整套 collar／固定 ε 返回、258 行审查及395行一般阶建议：

**U1 路线整体：modest but real progress（温和但真实的进展）。** 相比只排 C¹ 一阶分支／精确四阶，当前有一个完整作者单元覆盖本族的全部实光滑相容场，无需未知有限阶假设。实际减少的是高阶和非零平坦差这两个本地漏洞；主要方法是整壁身份先提出已知 Q，再以完整复域控制余项，并正确复用 R001。不是多算几个阶或把兼容式重命名。

相对紧邻的395行建议，当前单元没有发现另一种新机制或更大的新几何类别；它把已有建议所要求的全阶估计、完整915行采用和历史有限阶输入落实为一份连续证明。应记作完整 AUTHOR 级整合与本轮独立核查，不再把同一系数和 R001 入口各重复计一次“突破”。原生事实层面没有新增 fact。

在这个精确局部族内，本轮未识别出尚需新数学的接口；之后的正确性门禁是独立程序，不能被本审计越过。对原题，核心困难仍需要新数学，而非补一段例行估计：

| 仍未支付的接口 | 本定理为何不支付 |
|---|---|
| 任意局部场族 | 没有理由把任意实际局部相位写成指定 sine-product 加指定指数的完整 Vekua 扰动。任意阶不等于任意族。 |
| 切角和壁形 | 当前是正交、相对两轴全阶平坦的指定壁；其他角、非平坦 jets 和不同平坦指数支未被分类。 |
| 严格嵌套 | 可能没有任何这种两壁交点；不能凭局部交叉排除消除嵌套情形。 |
| 隐藏共同流体 | Rellich 只识别共同无界流体；真实共同开芽与任意隐藏分支相等不同，完整比较域不能删减。 |
| 原散射入口 | 未由固定 k/d、同一个系数一平面波、完整复远场与原连通材料，推出本地定理的所有前提；也未构造原题反例。 |

R010 的有限 Helmholtz 提升思想和五阶几何限制保留，当前一般阶提升已自含证明，不把五阶必要条件当完整局部刚性。R013 保留真实共同开芽／有限纤维的范围，既不支持“jets 相等⇒场芽相等”，也不自动识别隐藏流体。R001–R017 的全部正面历史不因本次特殊族结论而失效。

C093–C095 的一般局部解析输入逆、同一原平面波的有限真实远材料照射和联合反馈／度数闭合保持原准确范围与高可信地位。本地非解析顶点障碍没有否定那些正面机制；三维物理例子仍不是平面事实。未重复 C 侧、U2／U3 的工作，未改变路线分配。

## 14. 操作与自然完成边界

本轮仅写本报告及本 helper 的只读证据副本。没有修改来源、main 控制文件、worker 私有记忆、fact graph 或共享 GM；没有 fact_submit、CLI 角色绕过、gate 申请、actor 派发、Goal／模型／账号更改、其他项目读取或外发消息／发布。

数学核对全由解析推理完成，无数学脚本或数值计算。JSON 提取、Git 对象读取、cmp、文件字节数和哈希仅处理文档绑定。原材料、旧审查及所有历史正面结论保持原样。

本任务交付的是一个完整单元的独立审计意见。main 可据完整报告作后续判断，但本 helper 不接续派工或开启验证，按本任务自然结束。

最终稳定性复核：2026-10-22 02:40:12 UTC（香港时间10:40:12）再次取得完整 GMfc；整个对象与首次成功读回相同，仍为 unverified、fact_id=null，55965 字符正文未变。最终副本为 subagents/sub7/gm_fc4c9048756fd307_final_readback.json。重新逐字比较当前正文及报告中的全部三项嵌入内容，重验 binding 的三项文件及报告、915行源、258／395行意见、R001原件／两审查和两份CDN PDF／TXT的全部上述哈希，均保持一致。本次有界审计至此自然完成。
