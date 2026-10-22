# C1 完整三边屏支撑力逆与实际残差消费者审计

日期：2026-10-22；执行者：sub2，原 C1 自然释放份额。
任务：tasks/helper_complete_three_edge_inverse_audit_20261022.md。
证据等级：独立全文审读意见（ADVICE），不是原生验证结论。

**结论：未发现这一个完整定理内部尚未填补的承重数学缺口。**
对指定有限三边屏的全部支撑能量对偶力，作者给出的出射、入射
\(H_R^*\to H^1_{\mathrm{loc}}\) 逆估计确实保留 \(O(R)\)；
共同迹提升随后给出实际
\(e_R=e_{\rm far}+e_{\rm cl}^{(1)}\) 的中心响应
\(O(R^{-1/2}\sqrt{\log(2+R)})\)。
六个面、四个节点扇区、两个自由端点、完整外部辐射项、全能量对偶、
全部有符号模态、固定复球和一次刚性物理平移导数均在同一论证内。

这不是只核对了一个标量乘子。下文逐项核对完整存在性、对偶扩张和最终实际源恒等式。
当前新候选仍是 AUTHOR / unverified，不能作为事实图前驱。
\(h_-+h_+\) 的完整逆响应仍未估计，原题障碍对仍未构造。

## 1. 全文读取、文件哈希与实际内容绑定

以下 P 表示本项目根目录：

    /home/ddd/src/Pharos/runtime/projects/sff2d-connected

H 表示本助手目录：

    P/subagents/sub2

已完整阅读固定 PROBLEM.md、当前 expert_guidance/GUIDANCE.md、
本次助手任务和 max2 原逆估计任务；读取 OPERATOR.md 的当前覆盖与报告偏好。
为比较进展，读取 ROUTES.md 当前 C1 条目及相关历史、
literature/SURVEY.md 的问题范围及 C093–C095 正面机制段。
这些策略文字不充当数学前驱。

本次逐段完整读完下列交付物；并非仅阅读交接摘要。

| P 下路径 | 行数 | SHA256 |
|---|---:|---|
| worker_report/max2/20261022T021737Z.md | 1131 | cdedeea6635bb53a6d7596078faacf31fb9dc5b3dd67a481dc46aa6f85971265 |
| workers/max2/drafts/C1_full_inverse_two_center_20261022/statement.md | 152 | 06e3f4a6b668a54f33771d160e7aa9a8fac2c56b845e1fc8fb198aef5ea89c45 |
| 同目录 proof.md | 558 | 8a4a669bca142f2ce11b29125bfad4215437683daf3ab572a1a82d6739046bbb |
| 同目录 self_audit.md | 166 | 03eddfb4701d0a7728de68ffd247987d67ca2a5109e30f3b32b8073390e04e87 |
| 同目录 source_ledger.md | 105 | 2beb2a1873ca8a7d91c1087ed2d9156f0e1e3b442bd12d77bb31893cd2431259 |
| 同目录 author_candidate.json | 25 | b45d1dcb576e3ad227b6840a7c89d433c4640a7a86bd6504a9763abff70cca1b |

报告读取区间为 1–280、281–560、561–840、841–1131；
独立 proof.md 为 1–200、201–390、391–558。
JSON 中完整 statement/proof 与已全文阅读的独立文件逐字绑定，
其余所有字段均已读。没有以 JSON 的外层元数据代替内含数学。

任务及问题快照哈希：

    helper_complete_three_edge_inverse_audit_20261022.md
    ef132109e1c0dddffd9f8c668e81ff37351fdfc99557bcf33d95143fd5d9255b

    max2_three_edge_uniform_inverse_20261022.md
    a7ea3433030e8137ed6d1e26c8af5c66227178232476853a6277a181842a2d5d

    PROBLEM.md
    064c7fe5c240f8af38f76e7ab722a4a846abb4e7329e4620f4267211ad68f815

### 1.1 AUTHOR GM16ea0165e0864746

通过原生 gm_get 获取完整 entry 和完整 evidence。
首次带显式 project 的调用返回工具错误；去掉该参数后，
本助手已绑定的项目工具正常返回，不涉及切换项目或修改服务。

实际条目为：

    author=max2
    kind=proof_attempt
    timestamp_utc=2026-10-22T02:17:01.535300+00:00
    status=unverified
    fact_id=null
    predecessors=[9b5f259c2bbd5308]

完整 evidence 包含 statement、proof、self_audit、source_ledger、
external_refs、分目标状态、反检验记录和 scope；全部阅读。
原始回读保存在 H/reading_inputs/three_edge_inverse/gm16ea_readback.json，
SHA256：

    3c67d6c6c7110807a87895e128c754c4174c78683a967eb739c05ede2d381ab7

使用 jq 原样提取四个数学文本，再逐一 cmp：
四项均与 max2 独立交付文件完全一致，包括终末换行；
其哈希即上表四项。进一步实际比较得到：

    candidate_statement_equal=true
    candidate_proof_equal=true
    predecessors_equal=true
    external_refs_equal=true
    source_id_equal=true
    report_contains_statement=true
    report_contains_proof=true
    report_contains_self_audit=true
    report_contains_source_ledger=true

所以本报告审的是实际发布的完整候选，不是相近名称的旧稿，
也不是重新拼接的较弱命题。

### 1.2 唯一数学前驱 native9b5f259c2bbd5308

通过 fact_get(with_proof=true) 取回完整实际 statement 和 proof。
全文阅读 statement 的 247 个文本行和 proof 的 887 个文本行；
proof 按 1–240、241–470、471–700、701–887 连续阅读。
这里行数按最后一行计；原生字符串没有终末 LF。

取回内容保存在 H/reading_inputs/three_edge_inverse/：

| 文件 | SHA256 |
|---|---|
| native9b_readback.json | d2d541a39914583a5d6246899cfa7d9bc232cd8a33130a757f9137516c2d85d5 |
| native9b_statement.md（原样字符串） | 2c494c80b8a0473d24e29e70da711887ede1ee3de2e52e3168757fd96625016f |
| native9b_proof.md（原样字符串） | a80fa8cf08e703eb5fe805d0fa535599f7d5321f31aef79680ba2444711a25af |

与 P/workers/max/drafts/C1_grazing_adoption/actual_submission.json
进行了实际字符串比较：

    submission source_id=2dc2365a734e4bfb
    fact predecessors=[]
    native statement length=11484
    native proof length=44715
    submission.statement = native.statement + one LF
    submission.proof = native.proof + one LF

未发现其他差异。该 actual_submission.json 的 SHA256 为：

    46a5e3344e79be2d202a00b17767f572382bee6d3592eaf61a7e815bb2daf135

完整读取原生 verification GM510aaa588c287c85 的 verdict/report：
2026-10-22T01:43:12.273817+00:00，correct，
critical_errors=[]，gaps=[]，write_error=null，
绑定同一 source_id 和 fact_id。
回读文件 native9b_verification.json 的 SHA256 为：

    bc0d9d6ed19b124931d65511e26cb68831ec1c5672283b9ae4287b801c51e3d8

该接受严格涵盖有限 grazing 修正、有限 R 可解性、共同迹提升、
全部尾项和其明示的物理/全模态范围；
其 statement 最后明确不含本次新 \(O(R)\) 逆或双端点响应估计。
本报告没有把旧接受移用到新候选。

### 1.3 比较记录及历史失败

完整读取 native7408e92180c4a7e1 和 nativeb878930cfbe3181a 的
实际 statement；本轮没有重读它们的证明。
二者分别为另一个二臂几何的返回/逆估计及该几何的原平面波/正厚度完成。
它们不是当前候选的前驱。

完整读取 GM177dc9fc2d72c58b 的实际错误结论及逐项错误报告，
GM32a1e6d6f0e8fa78 的半直线截断反检验，
GMaabc425341cd83f7 的旧双尺度路线障碍。
后两项是研究记录，不升级为 native facts。

这些完整回读均保存在 H/reading_inputs/three_edge_inverse/：

    native7408_statement_readback.json
    8a0ed9369566b0e34af147df21c52a5dae1871e0e1163f6c6a951a60c957e46e

    nativeb878_statement_readback.json
    3fbe607c3f657fdb4677d11943a62ed37567babd332c128507067b715b033281

    rejection177dc_readback.json
    49a065832dc6554857f4bd6293a2bb700036c82d9b63f74bd256fc196281d09e

    halfline32a1_readback.json
    b4f71f7f7291e3a4be60f1f02dd595f3288b27f1e978f78ebcb5a036c15bdd1b

    old_obstacleaabc_readback.json
    140636efbff061c69aeb85d4c813f8e8d1805f6b5d8eb799db8d422cef603377

## 2. 精确几何、两个中心和全部面

审读位置：新 proof.md 第 21–110 行，式 (1)–(7)；
原生9b证明第1节和实际 statement 的几何定义。

设
\(a=(\eta+h)/\sqrt2,\ b=(\eta-h)/\sqrt2\)。
直接代入两条单位腿方向可得

\[
 t=-a e_-+b e_+,\qquad n=b e_-+a e_+,\qquad a^2+b^2=1.
\]

因此 \(B-A=Dt\) 确实给出同一个虚交点

\[
 Q=A-aD e_-=B-bD e_+.
\]

在以 \(e_-,e_+\) 为基的正交坐标中，节点分别是
\((aD,0)\)、\((0,bD)\)，不是任意两点的近似模型。
\(a,b\) 在规定角度紧区间上有统一正下界。

辅助区域及位移为

\[
 K=\{s,t_2\ge0:\ s/(aD)+t_2/(bD)\ge1\},\qquad
 c=aD e_-+bD e_+,\quad |c|=D.
\]

其边界正是短面板和两条无限外延射线。实际屏只保留两条有限腿。
面板满足 \(n\cdot(x-Q)=abD\)，而 \(n\cdot c=2abD\)。
自由端点满足

\[
 E_--Q=(aD+M_-)e_-,\qquad
 E_+-Q=(bD+M_+)e_+.
\]

这验证了端点乘子方向，而不是只验证节点附近的面符号。

取 \(\epsilon=1/512\)，\(\chi=\chi_0(|x-Q|/(\epsilon R))\)。
因为 \(D\le C_D\sqrt R\)，统一增大 \(R_0\) 可使
\(D<\epsilon R\)，故完整短面板和两个节点处 \(\chi=1\)。
另一方面

\[
 2\epsilon R=R/256<R/32\le |E_\pm-Q|.
\]

所以截断在到达两个实际端点以前已经完成，且在每个端点邻域恒为零。
这是真正的有限屏几何余量，未把端点推到无穷。

分片场为 \(X=x-Q\) 于 K 侧，
\(X=x-Q-c\chi\) 于外侧。
它在实际去屏开集内光滑：
两式可能不同的边界段全部属于已删除的实际屏；
透明外延所在区域 \(\chi=0\)，两式及其导数完全一致。
虚交点 Q 附近径向截断恒为一，所以径向距离在 Q 的坐标奇性无影响。
若为应用散度定理再沿透明外延剖开，两个正常通量互相抵消。

以流体指向屏的法向为 \(\nu\)，完整六个面为：

| 面 | \(\nu\) | \(X\cdot\nu\) |
|---|---|---:|
| 面板 K 侧 | \(-n\) | \(-abD\) |
| 面板外侧 | \(n\) | \(-abD\) |
| 下腿 K 侧 | \(-e_+\) | \(0\) |
| 下腿外侧 | \(e_+\) | \(-bD\chi\) |
| 上腿 K 侧 | \(-e_-\) | \(0\) |
| 上腿外侧 | \(e_-\) | \(-aD\chi\) |

这些符号也覆盖截断过渡段。没有只选照明面、删去另一面，
也没有假定整个物理外域对一个中心星形。
K 仅用于指定两侧，不是替换障碍。

## 3. 节点与裂纹端点：完整穿孔极限

审读位置：新 proof.md 第112–205行，式(8)–(11)。

初始负载取 \(f\in C_c^\infty(\Omega_R)\)，所以与所有屏点有正距离。
实际解在每个顶点邻域齐次，且满足零迹 Friedrichs 条件。
在开角 \(\omega\) 的扇区，角向正弦分解的正指数是
\(m\pi/\omega\)。有限梯度能量逐模排除负幂径向分支。
取小圆的 L2 迹后，在更小圆上利用径向比值的几何衰减，
得到含一阶导数的收敛展开。作者并未只引用形式最低模态。

节点 A 的角是 \(5\pi/4-\phi,\ 3\pi/4+\phi\)；
节点 B 的角是 \(5\pi/4+\phi,\ 3\pi/4-\phi\)。
最大角不超过 \(17\pi/12\)，故每个最低指数至少 \(12/17>1/2\)。
两侧分别有 \(U=O(\rho^\lambda)\)、\(\nabla U=O(\rho^{\lambda-1})\)。
有界向量系数的梯度二次通量积分为 \(O(\delta^{2\lambda-1})\)，
因而四个节点扇区的穿孔项全部消失。
相邻面上的加权法向导数平方也可积。

这里局部展开的常数允许依赖固定 R 和该解。
先对每个 R 取穿孔半径趋零，再使用同一个统一能量不等式，
不需要偷加顶点展开常数的 R 一致性。

自由端点则必须单独处理。以朝向裂纹的 \(-e\) 为极轴，

\[
 U=A_E\sqrt\rho\,\sin(\vartheta/2)+V_E,\qquad
 V_E=O(\rho),\quad \nabla V_E=O(1).
\]

此处 \(\lambda_E=|E-Q|>0\)，
\(X(E)=\lambda_E e\)，穿孔圆法向为 \(-e_\rho\)。
直接计算领先项 \(U_0\)：

\[
 |\nabla U_0|^2=\frac{|A_E|^2}{4\rho},\quad
 \partial_\nu U_0=-\frac{A_E}{2\sqrt\rho}\sin(\vartheta/2),
\]
\[
 X(E)\cdot\nabla U_0=
 \frac{\lambda_E A_E}{2\sqrt\rho}\sin(\vartheta/2),\qquad
 X(E)\cdot\nu=\lambda_E\cos\vartheta.
\]

故梯度二次通量密度正好是
\(-\lambda_E|A_E|^2/(4\rho)\)，积分得到

\[
 -\frac{\pi}{2}|E-Q|\,|A_E|^2.
\]

符号和系数均与作者式(11)一致。
领先项与 \(V_E\) 的混合项积分至多 \(O(\sqrt\rho)\)；
\(X-X(E)=O(\rho)\)、质量项及 \(U\partial_\nu U\) 项积分都趋零。
内域乘子的常数虚相位 \(\beta=S\) 对每个固定 R 有限，
同样不留下端点极限。

不能宣称裂纹端点法向导数全局属于 L2。
这里恰好在两个端点邻域 \(X\cdot\nu=0\)，
所以开面上危险的加权被积函数逐点为零；
非零穿孔极限则被明确保留为有利项。
这一点已核对完整，不是通过非法正则性消去的。

## 4. 截断体积项、完整出射圆和 L2 逆

审读位置：新 proof.md 第207–311行，式(12)–(17)。

在外侧区域记 \(g=\nabla\chi\)，则

\[
 DX=I-c\otimes g,\qquad \operatorname{div}X=2-c\cdot g.
\]

作者完整体积型可重新整理为

\[
 B_X(U)=(1+c\cdot g)|\nabla U|^2
 -2\operatorname{Re}[(c\cdot\nabla U)(g\cdot\nabla\bar U)]
 +(1-c\cdot g)|U|^2.
\]

因此 \(B_X\ge(1-3D|g|)|\nabla U|^2+(1-D|g|)|U|^2\)。
\(D\|\nabla\chi\|_\infty=O(R^{-1/2})\)，
可统一令 \(3D\|\nabla\chi\|_\infty\le1/2\)。
例如充分的阈值条件是
\(\sqrt R\ge6C_\chi C_D/\epsilon\)，另加面板进入常值区的条件。
内侧体积型正好是能量密度。过渡区没有漏项。

这里只微分一次 X；\(\alpha=1/2\) 为常数，
内域 \(\beta=S\) 也为常数。
所以没有待支付的 \(\Delta\chi\) 乘子体积项、
跨透明界面的分布项或额外 R 因子。

以 Q 为中心取 \(S=HR\)，H 为足够大的固定数，
使屏、负载支撑和观察球严格位于圆内。
内域恒等式是

\[
 2\operatorname{Re}(\overline{MU}(\Delta+1)U)
 =\operatorname{div}J-B_X(U),\qquad
 M=X\cdot\nabla+\tfrac12-iS.
\]

圆上完整通量为

\[
 J\cdot\nu
 =S\bigl(|\partial_rU-iU|^2-|\nabla_{\tan}U|^2\bigr)
   +\operatorname{Re}(\bar U\partial_rU).
\]

外部改用 \(X=x-Q,\ \beta=r\)。
为明确所有符号，变 \(\beta\) 时齐次恒等式可写成

\[
 \operatorname{div}J_\beta
 =|\nabla U|^2+|U|^2
   -2\nabla\beta\cdot\operatorname{Im}(\bar U\nabla U).
\]

令 \(\beta=r\) 就得到式(15)的两个非负平方。
这也消除了作者第262–264行文字中“在散度侧增加一项”
可能造成的读法歧义；最终公式没有符号错误。

外部齐次出射解由包围圆上的完整 Cauchy 数据表示，
故在无穷远有含所需导数的
\(r^{-1/2}e^{ir}(a(\vartheta)+O(r^{-1}))\) 展开。
两个平方为 \(O(r^{-3})\)，在二维外部可积；
大圆通量积分为 \(O(r^{-1})\)，趋零。
所以真正得到

\[
 \int_{r=S}J\cdot\nu
 =-\int_{r>S}\left(|\partial_rU-iU|^2
                    +|\nabla_{\tan}U|^2\right)\le0.
\]

没有用有限传播时间代替无限尾，也没有只保留一个 Cauchy 分量。

结合六个面符号、节点零极限和两个负端点项，

\[
 \tfrac12\|U\|_{H^1(r<S)}^2
 \le2|\langle f,MU\rangle_{L^2}|,\qquad
 \|MU\|_2\le(2S+D+\tfrac12)\|U\|_{H^1(r<S)}.
\]

于是完整解满足 \( \|U\|_{H^1(r<S)}\le CR\|f\|_2\)。
\(|Q|=O(R)\) 保证任意指定固定倍数源球、观察球可纳入这样的圆。
整个证明直接作用于实际解，因此包含任意次数反射、绕射和返回；
并未先假定非捕获射线路径分类。共轭给出相同入射估计。

## 5. 存在性、精确能量对偶与弱近似

审读位置：新 proof.md 第115–119、313–413行；
原生9b证明第1节及式(P1)。

### 5.1 最初的解确实存在

对光滑紧支撑 f，取自由场 \(V=-\Phi*f\)，
因 \((\Delta+1)\Phi=-\delta\)，故 \((\Delta+1)V=f\)。
在屏附近 V 光滑，截断后提供合法共同 H1 提升。
由 native9b 的有限 R 共同迹可解性，

\[
 U=V+D_T[-V|_T]
\]

是所需实际出射零迹能量解。
这只使用有限 R 存在唯一性，不循环调用待证统一逆估计。

### 5.2 对偶配对没有域错配

令 \(\mathcal H=H^1_0(\Omega_R)\)，取非齐次能量范数，
\(\mathcal H^*\) 为连续反线性对偶。
入射、出射解一般不在全局 L2，不能不截断就拿来测试 F。

对光滑紧支撑 f、g，分别令 \(u=R_+f,\ v=R_-g\)。
Green 公式给

\[
 \int u\,\bar g=\int f\,\bar v.
\]

开面边界值都为零；节点与端点的 Wronskian 穿孔项消失。
例如两支正指数的该项量级为
\(\delta^{\lambda_u+\lambda_v}\)，端点也至少为 \(O(\delta)\)。
在无穷远 u 和 \(\bar v\) 都出射，领先 Wronskian 抵消；
这不是出射能量通量的错误共轭。

取实截断 \(\lambda_R=1\) 于源支撑邻域，则
\(\lambda_Rv\in\mathcal H\)，且
\(\|\lambda_Rv\|_{\mathcal H}\le CR\|g\|_2\)。
因此

\[
 |\langle u,g\rangle|\le
 \|f\|_{\mathcal H^*}\|\lambda_Rv\|_{\mathcal H}
 \le CR\|f\|_{\mathcal H^*}\|g\|_2.
\]

在观察球的 L2 中取对偶，给出
\(H^*\to L^2_{\rm loc}\) 的同一个 \(O(R)\)。
测试 g 的密度覆盖整个观察区域，没有排除任意角频。

### 5.3 覆盖全部支撑对偶力

Riesz 表示给出唯一 \(w\in\mathcal H\)，
\(F(v)=(w,v)_{\mathcal H}\)，且 \(\|w\|_{\mathcal H}=\|F\|_{\mathcal H^*}\)。
取 \(w_j\in C_c^\infty(\Omega_R)\) 在 \(\mathcal H\) 收敛，则
\(F_j=(1-\Delta)w_j\) 是光滑紧支撑负载，
并在精确的 \(\mathcal H^*\) 范数收敛到 F。
这一点不是只证明某个特别分解的力可以逼近。

若 F 分布支撑于给定球，乘以等于一于其邻域的 \(\lambda_R\)。
先在测试函数上，再用 \(\mathcal H\) 密度，得到
\(F(v)=F(\lambda_Rv)\)。
乘法在 \(\mathcal H\) 及其对偶中有统一界；
\(\lambda_RF_j\to F\)，所有近似力位于同一个固定加大 R 球。
其对偶范数收敛到 \(\|F\|\)，并未把输入范数换为较大的特殊源范数。

如需显式支撑表示，以上 Riesz 表示直接给出

\[
 F(v)=\int(\lambda_Rw+\nabla\lambda_R\cdot\nabla w)\bar v
         +\int\lambda_R\nabla w\cdot\nabla\bar v .
\]

两个系数均在同一个加大球中，范数至多 \(C\|F\|\)。
这是本次审读对域链的展开说明，不是新增加的假设。
屏上的独立点值或面泛函不能隐藏其中：
\(C_c^\infty(\Omega_R)\) 在 \(\mathcal H\) 稠密，
若这种泛函在其上全为零，连续性迫使它为零。

### 5.4 弱能量测试没有再损失一个 R

令 \(w=\xi_Ru\)，以 \(\xi_R^2u\in\mathcal H\) 测试弱方程：

\[
 \|\nabla w\|_2^2-\|w\|_2^2
 =-\operatorname{Re}F(\xi_R^2u)+\|u\nabla\xi_R\|_2^2.
\]

由于 \(\xi_R^2u=\xi_Rw\)，
\(|F(\xi_R^2u)|\le C\|F\|_{\mathcal H^*}\|w\|_{\mathcal H}\)。
吸收这个交叉项后，

\[
 \|w\|_{\mathcal H}
 \le C\bigl(\|u\|_{L^2(\operatorname{supp}\xi_R)}
                +\|F\|_{\mathcal H^*}\bigr)
 \le CR\|F\|_{\mathcal H^*}.
\]

导数截断项已包含，且 \(\nabla\xi_R=O(R^{-1})\)。
没有用 \(R\|u\|_{L^2}\) 再乘一次 R。
对光滑近似之差应用同式，取得局部 H1 强收敛和弱方程。

### 5.5 出射性在近似极限下得到真正保留

选 \(\zeta=1\) 于整个有限屏及全部近似力支撑的邻域。
在屏外过渡环上，

\[
 (\Delta+1)((1-\zeta)U_j)=-[\Delta,\zeta]U_j.
\]

左侧场在屏邻域为零，故可作为全平面局部 H1 场，
没有额外屏源。右端因 H1 收敛而在紧支撑 L2 中收敛。
自由出射逆将其重构；局部连续性来自 Hankel 核的对数奇性和
其梯度 \(O(|x-y|^{-1})\) 的二维局部 L1 可积性。
故极限外场仍是同一类完整出射自由场。
近似解的零迹形式条件由闭性保留。

这给出每个支撑 F 的存在性；native9b 的齐次唯一性给出唯一。
入射情形由共轭取得。
本证明没有依赖尚未证明的统一 limiting-absorption 定理：
它以有限 R 的实际逆和保持辐射的强近似直接建立所断言的实频解。
当前 statement 也没有另外断言某种带参数一致性的复频收敛速度，
不应给它附加这个未声称的结论。

## 6. 共同迹提升与真正的残差消费者

审读位置：新 proof.md 第415–483行，式(23)–(28)；
native9b statement (ii)–(iv)、proof 第5节。

\(V_R\) 是全平面 H1 共同迹的商空间，
不是三个边各自独立 H1/2 值的直和。
给定任意 g，可取提升 \(L_0\) 满足
\(\|L_0\|_{H^1}\le2\|g\|_{V_R}\)。
屏处于统一 \(c_*R\le|x|\le C_*R\) 的环中。
取环形截断 \(\eta_R=1\) 于整个屏邻域，
\(L_g=\eta_RL_0\) 保持共同迹，且

\[
 \|L_g\|_{H^1}\le C\|g\|_{V_R},\qquad
 F_g=(\Delta+1)L_g\in\mathcal H^*,\quad
 \|F_g\|_{\mathcal H^*}\le\|L_g\|_{H^1}.
\]

F_g 的定义必须理解为在零迹形式测试上的弱作用；
它并不要求提升本身具有零迹。
屏上的全平面分布若在这些测试上为零，不被另算成可独立操纵的力。

\(U_g=R_+F_g\) 后，由有限 R 唯一性，

\[
 D_T[-g]=U_g-L_g.
\]

此式同时支付完整共同迹场估计 (II) 和中心消费者。
提升在任何预先指定固定中心球上最终为零；
即使对全 \(C'R\) 观察球，也只需多加 \(\|L_g\|_{H^1}\)，不改变 R 幂。

native9b 的实际四个新尾项给出

\[
 \|e_{\rm cl}^{(1)}\|_{V_R}
 \le CD^{-3/2}(D^{-3/2}+R^{-3/2})\sqrt{\log(2+R)},
\]
\[
 \|e_{\rm far}\|_{V_R}\le CR^{-3/2}\sqrt{\log(2+R)}.
\]

因 \(D\asymp\sqrt R\)，二者之和正是所用
\(CR^{-3/2}\sqrt{\log(2+R)}\)。
已读取原生提升证明：端点单位长度延拓、整体 Lipschitz 图拉平、
一条完整迹的 H1 提升；两个节点的共同值没有遗失。
这里没有把旧 \(e_{\rm cl}\) 的较大尺度误写成新残差尺度。

因此真正的场

\[
 W_R=D_T[-e_R]=R_+[(\Delta+1)L_{e_R}]-L_{e_R}
\]

在每个预定固定中心球上满足所需
\(O(R^{-1/2}\sqrt{\log(2+R)})\) H1 界。
负载可以接触屏的任意部分；调用的逆没有 outgoing-symbol 限制。

原生的有符号双线性层配对也未与能量反线性配对混淆：

\[
 W_R(x)=-\langle A_R^{-1}\Phi_x,e_R\rangle .
\]

最终恒等式完整保留为

\[
 s_T[p]-g_R
 =-\langle A_R^{-1}\Phi_x,h_-+h_+\rangle+E_R,\qquad
 E_R=(v_*-g_R)+F_R+W_R .
\]

原生 \(v_*-g_R=O(R^{-1/2})\)、\(F_R=O(R^{-5/4})\)
和新的 W_R 估计控制 E_R。
完整双端点项没有并入误差，没有把 \(M_R=s_T[p]-v_*\)
偷换成 \(s_T[p]-g_R\)。
原生 proof 第7节明确展示 opposite-leg 窗口上 h_- 的正 L2 极限质量，
同处 h_+=0；该反检验仍完全保留。
它没有否定振荡逆配对可能变小，也没有提供这种小量结论。

## 7. 固定导数、全有符号模态、复球及物理归一化

审读位置：新 proof.md 第460–558行，式(28)–(31)。

W_R 在任何预定固定中心大球上齐次，
所以差商、嵌套球能量估计和 Sobolev 嵌入给出所有预先指定有限阶
空间导数的同一 R 幂。高阶正则性只在无源中心区域取得，
没有对一般支撑力宣称任意多阶逆平滑。

对于 \(q=|j|\)，Bessel 级数给

\[
 \psi_j(r,\vartheta)=r^qe^{ij\vartheta}(1+\epsilon_q(r)),\qquad
 |\epsilon_q(r)|\le e^{B^2/(4(q+1))}-1 .
\]

大 q 时在整个 \(r\le B\) 上余项小于 1/2。
角向正交后在 \(B/2<r<B\) 积分，得到

\[
 |c_j|\le C_B\sqrt{q+1}\,B^{-q-1}\|f\|_{L^2(B_B)}.
\]

剩余有限阶由各自严格正的径向积分控制，
不需要避开某个 \(J_q(B)\) 的零点。
于是任意 a<B 时两个符号的完整
\(\sum_{j\in\mathbb Z}|c_j|a^{|j|}\) 都受控。

复变量中领先项是 \((z_1\pm iz_2)^q\)，
后续径向因子是 \(z_1^2+z_2^2\)，所以

\[
 |\psi_j(z)|\le e^{K^2/4}(\sqrt2K)^q,\qquad |z|\le K.
\]

选 \(B>\sqrt2K\)，上述系数界使整个级数一致绝对收敛。
这给出实际场在指定复球上的全纯延拓和 Z_K 界，
不是从固定有限阶实导数错误推断任意复球界。

完整刚性平移由唯一性给

\[
 W_{R,\tau}(x)=e^{i\eta\tau}W_{R,0}(x-\tau n),\qquad
 \partial_\tau W_{R,\tau}
 =e^{i\eta\tau}(i\eta-n\cdot\nabla)W_{R,0}(x-\tau n).
\]

取足够大的固定中心实球，控制平移区间和所有所需模式权/复半径。
对同一齐次场的二阶空间导数使用上述界，Taylor 余项还直接保证
该公式在 X_a 和 Z_K 的 Banach 范数中成立并连续；
所以 C1 声明不是仅逐点可微。
这只是展开作者已有内部正则性论证，无新增假设或损失。

固定物理 k、d 时 \(y=kO^Tx\)，
\(\Delta_x+k^2=k^2(\Delta_y+1)\)。
二维基本解仍为 \((i/4)H_0^{(1)}(k|x-z|)\)，没有三维比例因子。
物理平面波严格是系数一的 \(e^{ikd\cdot x}\)。
固定 k 的能量与对偶范数只改变常数。
物理模式系数按 \(k^{|j|}\) 和单位相位转换，故权变为 ka。
固定物理复球也变为固定归一化复球。

平移 \(\sigma On\) 对应 \(\tau=k\sigma\)，于是

\[
 \partial_\sigma W^{\rm phys}_{R,\sigma}(x)
 =k e^{i\eta\tau}(i\eta-n\cdot\nabla_y)
       W_{R,0}(y-\tau n).
\]

k 因子、整个逆的协变性和原平面相位均保留。
没有声称角度端点、k 趋零或所有导数阶数同时一致。

## 8. CWGSS 原文和先前错误边界

独立从公共原站下载
[CWGSS arXiv:1708.08415v5](https://arxiv.org/pdf/1708.08415v5)，
完整读其 Section 2.1（印刷页15–18，layout文本880–1084行），
包括 Lemmas2.1–2.6 及该节所给证明。
保存于 H/literature/papers/：

    1708.08415v5.pdf
    59b65bdf7c901d4be0b707cfc221a88732b9f1c1b088ab8ddecbe746bd54dee4

    1708.08415v5.txt
    4da65d510af5e6014c9a9dc6cbe8cc8d0598407e6ae3b7311e9e81e52c77c97b

两项与作者已有源账哈希完全相同，未读取其私人 downloads 目录。
[版本页](https://arxiv.org/abs/1708.08415v5)列最后修订为
2019-12-03/v5；PDF题头日期为2019-12-04。
题名和 DOI 的定向 correction/erratum 检索未定位到涉及本节的勘误；
这不声称不存在未收录修订。

原文 Lemma2.1 是局部微分恒等式；Lemma2.2 的积分版本要求
Lipschitz 域及其明示的迹/法向 L2 正则性；不能直接套未穿孔裂纹。
Lemma2.4 只要求包围球外齐次且满足 Sommerfeld 条件。
新稿逐式重推所需恒等式，并单独处理裂纹通量，使用范围正确。
没有移入该文的障碍 resolvent 定理。
[原文 Section2.1](https://arxiv.org/pdf/1708.08415v5#page=15)

GM177dc 的真正错误是“任意给定有限域指标对”的全逆增益。
反检验 \(\delta_z\in D_{-2,c}\) 的逆保留
\(-(2\pi)^{-1}\log|x-z|\)，梯度不局部 L2，
所以 \(D_{-2,c}\to D_{1,\mathrm{loc}}\) 不可能。
本稿一般负载仅用 \(H^{-1}\to H^1\)：
二维内部点源本来不在这个 H^-1 输入域；
高阶导数只用于齐次中心场，故没有重犯该错误。

GM32a1 的半直线错误是
\(\operatorname{Tr}_H(s_H+\chi p)=(\chi-1)p\)，
远端不为零。新稿的截断 \(\zeta\) 确实覆盖整个有限屏；
它没有把此式移用于无限半直线。
native9b 的完整 canonical 源、所有旧尾和新尾继续保留。

## 9. 承重缺口清单与可直接采用的澄清

**本完整单元内发现的承重缺口：无。**
没有发现需要换几何、加非共振、选子序列、截断模态或缩小负载类才能修复的步骤。
这是一项独立审读结论，不是新 native 接受，也不保证未来审核不会发现问题。

三个容易被误读的地方，本文已给出完整展开：

| 位置 | 审计说明 | 是否改变定理 |
|---|---|---|
| proof.md 262–266 | 变 beta 的项以 \(\operatorname{div}J=B-2\nabla\beta\cdot\operatorname{Im}(\bar U\nabla U)\) 明写；最终平方公式正确 | 否 |
| proof.md 367–379 | Riesz 逼近加支撑截断确实覆盖全部 H*；本文给出了显式支撑系数表示 | 否 |
| proof.md 474–520 | 二阶中心导数的 Taylor 余项保证 X_a、Z_K 中的 C1，而不只是点值导数 | 否 |

这些是已有论证的可审展开，不是把未证明假设另列为“标准事实”的条件性修补。
无需改动原稿才能获得所声明的估计；本助手未编辑原稿。

仍未支付的是该单元明确排除的下游问题：

1. 同一三边屏上 \(-\langle\mu_{R,x},h_-+h_+\rangle\) 的完整实际响应；
   应保留相位、两端点相互作用和全部空间范围，不能从正 L2 质量直接推任一符号结论。
2. 所需完整物理源/核匹配及更大 M 控制架构。
3. 该架构的连通中心承载几何、适用的平滑/正厚度传递和最终共同根闭合。
4. 一对满足固定 PROBLEM 全部条件且完整复远场相等的不同障碍。

这里只列出边界，没有接手 C2 的双端点任务或 C3 的不同直角短边接口任务。

## 10. 独立进展与剩余难度评估

按已读取的
[assessing-genuine-mathematical-progress 技能](/home/ddd/src/Pharos/agents/skills/main/math/assessing-genuine-mathematical-progress/SKILL.md)
评估 C1 在最近两小时的内容；
更早的 aabc 障碍仅作历史比较。
本助手就是原分配下的独立审读者，不为执行技能再启动任何演员。

**原题 C1 构造路线的分类：modest but real progress（有限但真实的进展）。**
其中，本次完整逆模块本身是一项实质的技术推进，证据如下。

- 新理解：用相差 D 的两个中心分配两侧 dilation，
  在长度 R 的实际腿上接合，消除固定缩放族在两种尺度间退化的问题。
  裂纹端点不消失的通量反而具有有利符号。
- 难度降低：native9b 已将真正残差提升降至
  \(R^{-3/2}\sqrt{\log R}\)；本候选现在提供它此前缺少的同几何全逆，
  从而将整块残差的实际响应变成有明确衰减率的误差。
  这比重写一个等价逆条件更强。
- 关键技术步骤：面符号本身不足以完成工作；
  自由端点穿孔项、完整出射圆、负载对偶扩张和共同迹消费者均在本稿闭合。
  独立审读支持整个链，而不只支持有限模态或特选源。
- 历史比较：旧 aabc 的原始 cluster 残差和 collapsing-cone 问题，
  分别由 native9b 的真实有限修正和本稿直接能量法绕开。
  宏观双端点质量没有消失，不能把这一剩余难点称为例行代数收尾。

指数一还有合理的尺度下界检验：在远屏之外的中心
\(\delta R\) 球内取
\(u_R=\chi_*(x/(\delta R))e^{ix_1}\)。
它紧支撑、零迹且出射，\(\|u_R\|_{H^1}\ge cR\)；
\((\Delta+1)u_R\) 的 L2 范数有界，故 H* 范数也有界。
因此在当前随 R 增长的源/观察球上，泛源统一逆指数不能小于一。
这是对当前逆范数尺度的文本核查，不是改变实际残差源或原题入射。

新候选仍未接受，所以当前事实层面的新增前驱仍只有 native9b；
本审读所支持的 \(O(R)\) 链应记录为 AUTHOR＋独立审读支持。
即使以后完整接受，原题仍需新的实际双端点响应分析及全局源/几何闭合。
这些不是由本估计自动降为常规练习的内容。

已审 C093–C095 的一般解析输入逆、同一原单位平面波有限远材料照射、
联合反馈/度数闭合继续作为正面高可信历史基线；
本次没有重证历史库，也没有以二维登记状态贬低旧成果。
三维有限分离材料仍不成为二维连通障碍事实。
R001–R017 的既有范围限制和正面机制全部保留。

本次没有 fact_submit、gm_add、演员启动、Goal/账号/模型修改、
主线程或共享存储编辑、工人私有记忆读取、其他项目访问或对外消息。
数学审计采用文本推理；下载、文本提取、哈希与字符串比较仅为文献和内容绑定，
未运行数学计算。交付仅在本助手目录内。至此完整审计任务结束。

