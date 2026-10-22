# 局部原平面波 Poisson 完整尝试：独立全文审计

sub5，2026-10-21 UTC。**AUTHOR ADVICE；不是 verifier 验收，不产生新 fact，
不接管 max3 的下一轮 ER/DGS 有限 jet 选择器证明。**

执行 [指定有界任务](../../tasks/helper_local_poisson_complete_attempt_audit_20261021.md)。
本件只新增于项目根的绝对路径
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/literature/notes/local_poisson_complete_attempt_audit.md。
先前报告和被审稿件均保留。

**结论：冻结稿不能原样标为“除 ID_J 外全部正确”。式 (27) 有明确的三次相位
符号错误；§6 从显示的 (37) 推到下一阶 forcing 时，还应补明多项式法向权的
归纳估计。两者都有局部修复，不要求改变构造或削弱完整 consumer。
未发现更早的法向衰减、全半线谱隙、exact-metric residual、lift、cutoff
或值与梯度 overlap 估计被这个具体构造反驳。完成这些局部修订后，
ID_J 仍是唯一尚需实质性实际来源识别的新接口。**

§9 的充分修复在明确函数空间和统一量词后逻辑成立；本件没有证明实际 ER/DGS
有限系数确实属于那个选择类。局部 (a)–(c)、后续全局装配和固定 PROBLEM
都不因本审计而获得验收。

## 1. 完整阅读、版本和重复正文绑定

| 对象 | 本轮实际阅读与绑定 |
|---|---|
| 固定 PROBLEM、当前 GUIDANCE、OPERATOR | 从项目根读取；一般光滑连通目标不变。本审计只涉及辅助的有限参考解析严格凸族。 |
| [冻结稿](../../workers/max3/drafts/W_local_plane_poisson_probe.md) | 全部 1014 行，§§1–12，公式 (20)–(54)，逐段读完。SHA256：20579bf8f995abe63d4b5d4f910ac1014d51a19653af820d94cf0470d396059e，与任务指定一致。 |
| [完整时间戳报告](../../worker_report/max3/20261021T181045Z.md) | 共 1060 行。独有前言第 1–46 行已读；第 47–1060 行经 bytewise cmp 与上述 1014 行稿件完全相同，且绑定正文全文已读。不是第二份独立证明。报告 SHA256：188dfc9c6b2b84649c92ed6532449a3b1e488d1d1565e252cd0a6b2f86a1b3b2。 |
| 实际 GM 1b1f67eb44d4a84c | 以本项目绑定的 gm_get 成功读取完整 entry，非只读摘要。时间 2026-10-21T18:09:21.427811+00:00，作者 max3，kind=proof_attempt，status=unverified，fact_id=null。独有 evidence 前缀 1656 字符已读；之后 41321 字符正文与稿件完整文本相等，含末尾换行。 |
| GM 独有元信息 | plan_id=max3-direct-plane-airy-poisson-20261022，attempt_type=direct，status=partial；反检验只 refute 局部条件推出高阶实际系数的捷径；明确列 ID_J 和作者级 symbol/transport 审查。used_results 仅 0cd、4a；de920 只是后续条件 consumer。 |
| [前轮冻结计划审计](frozen_airy_poisson_plan_audit.md) | 全文重新读取，与本次完成内容逐项对照，见 §10。 |
| [具体 consumer 架构](full_action_residual_architecture.md) | 重读 §§1–2 的目标范围、算子、测度、原来源协变和 §8 全文 (a)–(c)、(18)–(19)。没有重做能量逆。该文件 SHA256：1d47a35a8d0a7f54f9d85f674c83ad5ecc87a1b29d47f68d6af21863d6b769ac。 |

稿件、报告附录和 GM 正文是**同一个完整 proof attempt 的三个载体**。
报告中“已构造”的措辞与 GM 的 verifiable 标记都不是原生接受。
GM 91d2373bca681e36、d2e90882b2fe607e 未被另算为独立论证；
自由 launch 机制在本次已读正文 §9 中完整审查。

## 2. 最明确的修订：式 (27) 的相位负号

稿件第 249–255 行同时规定
\[
 \Psi(u)=e^{-iu^3/3}\int_{\mathbb R}\frac{e^{-iqu}}{A_F(q)}\,dq
\]
以及式 (26)
\[
 \partial_\eta G_0(x,0)
       =\omega W\int_{\mathbb R}\frac{e^{iqx}}{A_F(q)}\,dq.
\]
所以直接代入 \(u=-x\) 得
\[
 \int_{\mathbb R}\frac{e^{iqx}}{A_F(q)}\,dq
       =e^{-ix^3/3}\Psi(-x).
\]
**式 (27) 必须改为**
\[
 \omega^{-1}K^{-1}\partial_t(E_gG_0)|_0
       =E_gN^{-1}cW\,e^{-ix^3/3}\Psi(-x).                 \tag{A}
\]
原式印成 \(e^{+ix^3/3}\)。这不是可吸收到切点常相位中的常数：
两式相差 \(e^{2ix^3/3}\)，随 scaled 切向位置变化。

改正后 \(e^{-ix^3/3}=p_0(\sigma,0)\)，故实际相位相对系数确为
\(b_{00}(0)=cW=-2i/(a_0b_r)\)，并且
\[
 Q_0^P(\sigma)=cW e^{-ix^3/3}\Psi(-x)=Q_0^F(\sigma).
\]
这里 \(x=\delta\sigma\)，\(\delta=c^2/2\)，\(b_r=1/c\)；
native4a 使用的法向角坐标换成弧长后，其领先参数正是 \(-\delta\sigma\)。

若保留印刷正号并把它当作实际电流，则在一个固定非空 scaled 区间上，
它与正确电流的 \(L^2_s\) 差一般是非零常数乘
\(N^{-3/2}=K^{-1/2}\)。因此不能满足任意 \(M>1/2\) 的 (19)。
这确实影响按原文宣称的 ID_0，不能说只是无关排版。

但定义 (24) 和从它微分得到的 (26) 给出的就是 (A)，不是印刷正号。
§§4–8 用的是 (24)、Poisson 方程和谱投影，没有以错误的 (27) 重定义场。
因此只需更正 (27) 及其归一化说明；不用重建 Poisson 解、改变 launch 相位，
也不用重做余项预算。前轮计划审计式 (10) 已使用这个正确负号。

## 3. 冻结实际平面输入与正截面：先前主要危险已解决

### 3.1 精确算子和传播方向

从 \(A=1+\omega\kappa t\) 和原 carrier \(E_g\) 直接核对 (20)：
法向一阶项、切向 \(A^{-2}\) 项和两个 \(A_s\) 项均在。
(22) 中
\[
 -2\omega\kappa'_0\sigma y,\quad
 -\omega\kappa''_0\sigma^2y+3\omega^2\kappa_0^2y^2
 +\omega^2\kappa_0\partial_y
 +4i\omega\kappa_0y\partial_\sigma-\partial_\sigma^2
\]
与 exact operator 的有限 Taylor 展开一致。

\[
 L_0=-2i(\partial_\sigma+zH_0),\qquad
 z=-i\omega/2,\quad \Re z=\sqrt3/4>0
\]
的符号正确；是进入阴影方向的耗散演化。
\(H_0=c^2H\) 与 \(x=\delta\sigma\) 给
\(\partial_xG_0=i\omega HG_0\)，没有把热演化方向倒置。

### 3.2 原输入和函数空间

(24) 保留原边界负载的 \(\operatorname{Ai}(q)\) 因子；没有以任意壁面
Neumann 数据或自由正截面向量代替单位平面波。
实 \(q\) 上 \(\operatorname{Ai}(\omega^2q)\ne0\)，所取
\(\operatorname{Ai}(\eta+\omega^2q)\) 是旋转法向的衰减解。
回到实物理法向，其大法向渐近给出射符号；这与 native0cd 的
原外域出射支路一致。Airy 零点及所用扇区的基本资料可核对
[DLMF §9.9](https://dlmf.nist.gov/9.9)、
[DLMF §9.7](https://dlmf.nist.gov/9.7)。

稿件明确只在 \(x_0>0\) 使用总场的 \(L^2\) 初值：
\(p_0=e^{i\omega x\eta-ix^3/3}\) 在正侧正常衰减，
\(S_0\) 有其独立的 Poisson 正常衰减估计，因此 \(G_0(x_0)\in L^2\)。
初值由完整 (24) 固定，不可再自由添加齐次模。
在 \(x=0\) 或照明侧要求总场 \(L^2\) 的旧危险不再出现。

应补明一个算子记号：**非零 Dirichlet 迹的 \(S_j\) 不在 Dirichlet
自伴算子 \(H\) 的域中**。对它写 (25)、(32) 时 \(H\) 表示微分表达式；
用于 \(R(q)\)、谱分解和总场半群的则是零边界 realization \(H_D\)。
这一区分不改任何公式或估计，但不能把 \(S_j\in D(H_D)\) 当作论证前提。

### 3.3 第一投影和全半线余项

(26) 的轮廓向上移动，越过 \(q_1=\omega a_1\)，停在第一、第二极点之间。
固定正 \(x\) 下，两端的 reciprocal Airy 渐近允许此操作。留数系数
\[
 \omega W\,\frac{2\pi i}{\omega^2\operatorname{Ai}'(-a_1)}
       =\frac1{\operatorname{Ai}'(-a_1)}
\]
正确；除以第一模的壁面导数得到 (29) 的
\(1/\operatorname{Ai}'(-a_1)^2\)。
错误的 (27) 不进入这个留数计算。

这里用精确壁面积分识别**一个**谱投影，再用已成立的正截面半群
控制全部正交补，是有效的论证顺序。它不需要先计算每个高模的系数。
全半线余项由第二特征值给
\(e^{-d_2\sigma}\)，不是逐一对固定极点的渐近后擅自求和。
固定正时间的谱平滑后再取壁面迹，也解决了前轮指出的换序问题。
不能再把“没有逐个给出全部留数”当作此处新的缺口。

## 4. §5 强迫 resolvent 的符号闭包

### 4.1 符号和递推本身

Fourier 后 \(L_0=-\omega c^2(H-q/\omega)\)，因此 (33) 的负号及
\((\omega c^2)^{-1}\) 正确。两个参数恒等式
\[
 \partial_qR=\omega^{-1}R^2,\qquad
 \partial_q^rF=r!\,\omega^{-r}R^rF
\]
也正确；后者使用 \(F(q,0)=1\) 与其高阶 \(q\) 导数的零边界值。
它们处理了把 \(\sigma\) 多项式转为 \(q\) 导数时出现的 resolvent 导数，
没有漏掉这种乘积微分。

对 \(q>0\)，旋转二次型的实部是
\[
 \tfrac12\int\bigl(|u'|^2+(\eta+q)|u|^2\bigr).
\]
对 \(q<0\)，不旋转即可得
\(\int(|u'|^2+(\eta+|q|/2)|u|^2)\)。
两个符号都正确，实频率线上没有遗漏的 Dirichlet 极点。
有界 \(q\) 的常数由正的 Dirichlet 谱底支付，不能只保留大参数部分。

### 4.2 应写出的半范数，而非另一个未知机制

稿件关于 weighted resolvent 的论证可以支持其有限闭包结论；
为形成可逐项检查的证明，宜把以下内容明确列入正文。
记 \(Q=\langle q\rangle\)，取足够小的正数 \(c_*\) 及与
\[
 \Phi_{c_*}(\eta,q)=c_*(\eta\sqrt Q+\eta^{3/2})
\]
等价的光滑权重。加权能量估计给
\[
 \|e^{\Phi_{c_*}}R(q)e^{-\Phi_{c_*}}\|_{L^2\to L^2}
       \le C Q^{-1}.                                      \tag{B}
\]
选支撑宽度 \(Q^{-1/2}\)、边界值一的 lift，其 \(L^2\) 大小为
\(O(Q^{-1/4})\)，残差为 \(O(Q^{3/4})\)；
经 (B) 修正后得到相同量级的 \(F\)。
结合 (34)，给每个固定 \(r\) 的
\(\|e^{\Phi_{c_*}}\partial_q^rF\|_2\le C_rQ^{-r-1/4}\)。
普通法向导数由 ODE 估计；法向多项式通过适当缩小权重系数吸收。
对有限个操作，所需正权重系数仍可固定，与 \(K\) 无关。

这些是该构造中能量/lift 论证的具体检查，不是借入 actual-current
余项的法向延拓。采用 \(\langle q\rangle\) 或分开正负半轴，也避免对
\(|q|\) 在零点作不合法的符号微分。

每个 transformed 系数可保持为
\(\operatorname{Ai}(q)a(q,\eta)+\operatorname{Ai}'(q)b(q,\eta)\)，
其中 \(a,b\) 是带上述法向权的符号。Airy ODE 消去更高的
\(\operatorname{Ai}\) 导数；\(R\)、\(\partial_q\)、有限法向导数、
法向和频率多项式都保持这个有限操作类。
负 \(q\) 上仅剩两支原 Airy 振荡相位。对
\(|q|>C(1+|\sigma|)^2\) 的尾部作非驻相积分，确实给 (35) 第一行；
法向变量远离零时，指数 \(e^{-c y\sqrt{|q|}}\) 允许直接绝对积分，
给第二行，包括对所有实 \(\sigma\) 一致的正常衰减。

故没有发现 (35) 所声称的“\(y\ge1\) 时无需额外 \(\sigma\) 多项式”
是错误的。边界附近允许多项式增长与这个强正常衰减相容。
§5 应补的主要是明确半范数和有限操作损失，不是一个新的来源选择猜想。

## 5. §6 运输、launch 常数及遗漏的加权归纳说明

(36) 的 forcing 符号正确。令 \(B=z(H_0-E_1)|_Q\)，
\((\partial_\sigma+B)\) 作用于 (38) 的有限和时逐项抵消，
只留下 \(QF_j\)，故多项式 particular solution 的公式正确。
在 ground 分量上，(39) 的加号也正确；减去选定常数后，残余恰为
\[
 \Pi R_j(\sigma)
    =-e^{-zE_1\sigma}\int_\sigma^\infty
                    e^{zE_1u}\Pi r_j(u)\,du.               \tag{C}
\]
谱隙使此尾积分以多项式乘 \(e^{-d_2\sigma}\) 衰减。
正交补 Duhamel 积分在第二特征值处至多多出一个多项式因子，
不损失指数 \(d_2\)。每个 \(A_j\) 来自已构造的同一 Poisson 场，
不是未知物理解或任意 launch 参数。

**这里有一处需要真正补写的证明接口。** (37) 显示的无权 \(L^2\)、
一阶法向导数和切向导数，单独并不能推出
\(\sum L_mR_{j-m}\) 的 \(L^2\) 估计，因为 \(L_m\) 含任意有限次
法向多项式。不能仅凭“Suppose it holds below j”跳过这些因子。
应把归纳命题加强为：对该固定阶数实际需要的每个有限 \(r,b,a\)，
\[
 \|(1+y)^r\partial_y^b\partial_\sigma^aR_j(\sigma)\|_2
       \le C(1+\sigma)^P e^{-d_2\sigma},\quad \sigma\ge2.   \tag{D}
\]
本件没有发现 (D) 在这个具体构造中失败；以下局部完成方式不改变谱隙。

先以全半线 semigroup/Duhamel 和 (C) 控制所有所需的切向导数的
无权 \(L^2\) 范数。再用 Dirichlet Airy 的普通椭圆图范数估计
\[
 \|u''\|_2+\|yu\|_2+\|u'\|_2
       \le C(\|H_0u\|_2+\|u\|_2),
 \qquad H_0u=z^{-1}(F-\partial_\sigma u).                  \tag{E}
\]
给 \((1+y)^ru\) 使用同一估计；其 commutator 为
\[
 [H_0,(1+y)^r]u
   =-2r(1+y)^{r-1}u'-r(r-1)(1+y)^{r-2}u.
\]
按有限权重阶数迭代，并为每一步预留有限个额外切向导数，
便能从低阶 forcing 的同类估计闭合 (D)。
初始正截面数据由 \(p_j+S_j-T_j\) 给出，具有所有所需有限法向权；
基阶 \(R_0\) 也可由正时间谱平滑取得。
一维迹估计在这之后使用，不需假设 forcing 具有所有 Dirichlet
高阶边界相容性。

作者已经明确拒绝对非齐次解直接使用所有 \(D(H_D^m)\)；
这个正确的修复方向应保留。(D)–(E) 是使其一句普通 Sobolev 迭代
足以支撑真正下一阶 forcing 的具体写法。它是局部证明补全，
不能当作另一个神秘全局障碍，也不能在送审时略而不写。

对于 \(W_j\) 的正常尾，约化谱逆在紧区间内由谱隙控制，
在远端用正的线性势作加权 ODE 估计；减去 ground 投影后没有共振核。
这给每个有限阶所需的正 \(c_J\)，无须声称所有阶共用同一个衰减常数。

## 6. Exact-metric、lift 和 normal cutoff 账本

以下检查针对原 (41) 定义的场，不把它们当作实际物理解。
设 \(j_*=(J+1)/3\)，表中的对数幂均为固定阶。

| 项 | 核对结果与足够的代价 |
|---|---|
| 精确 Dirichlet 迹 | \(g_J=p_c|_0-E_g\sum\epsilon^jf_j\)，减去 \(B_J=\rho(Kt)g_J\) 正好消去失配；\(\rho\) 在零附近恒一，所以 lift 的壁面法向导数为零。每个 \(T_j\) 原本零迹。 |
| 测度 | native0cd 及本 consumer 用实 \(ds\,dt\)，缩放是 \(K^{-1}d\sigma\,dy\)，不是额外乘一个复 Jacobian 的正测度。 |
| 有限 bulk Taylor 余项 | (44) 的指数是 \(K^{5/6+B_D-j_*}(\log K)^P\)：\(N^4\)、测度平方根和有限 Taylor 阶数相符。 |
| lift 残差 | (45) 有效；\(t\)-支撑 \(O(K^{-1})\)，\(s\)-支撑 \(O(N^{-1}\log K)\)。包括原 \(K\)-carrier 的最坏总成本是 \(K^{4/3+B_D-j_*}(\log K)^P\)，比 (44) 大半个 \(K\) 次幂，但 (40) 留出的 8 次幂充分支付。 |
| 正常 cutoff | 两个物理法向导数至多给 \(N^4\) 和固定对数因子；尾部 \(e^{-c_JY_K^{3/2}}=K^{-c_JH^{3/2}}\) 支付该成本及 \(K^{B_D}\)。选择 \(H\) 晚于有限 \(J\) 是必要且正确的。 |
| collar 顶部 | \(2h_K+2/K=o(b_K)\)，所以该处散射 cutoff commutator 确为零。代价转移到已计入的 \(y\asymp Y_K\) 区，并未凭空消失。 |
| 照明侧原平面波 | 保留完整 \(p_c\)，用精确 \(P_Kp_c=0\)。没有以 Taylor 余项去控制可能很大的照明复领圈入射场。 |
| creeping residual | \(T_j\) 由 (38)–(39) 满足同一有限层级；故其 Taylor residual 同样受控，ground 常数不会破坏方程。 |

在切点的正侧，另一条实际 action 路径有一致正下界；
因此在这个收缩 patch 上
\[
 N\Gamma=d_1\sigma+O(\epsilon\sigma^2),
 \quad e^{N\Gamma}\le K^{B_D}.
\]
误差因子 \(e^{O(\epsilon(\log K)^2)}\) 一致有界。
权重没有被微分；最低 action 只用于范数，没有取代任一复相位。
把 frozen carrier 改写成 (43) 的 exact action carrier 只是乘上已知比值，
在此 patch 合法，却没有证明固定长度阴影弧上的全局 transport。

顺序 \(M\to D\to J\to H\to K\) 无循环：
\(D\) 支付谱隙，\(J\) 支付 action 的多项式权和 Taylor/lift 成本，
\(H\) 依有限层级的 \(c_J\) 支付 normal cutoff。
固定的大对数幂最终可由一个额外 \(K\) 幂吸收。

## 7. 完整法向 overlap 与梯度 consumer

代数分解 (47) 精确成立。四项都需要保留，不能只估壁面或 active layer。

1. \(\chi E_g\sum\epsilon^jR_j\)：
   全半线范数和 \(e^{N\Gamma}\) 给
   \(K^{-\mathrm{gap}_{\min}D-1/2}(\log K)^P\) 的物理 \(L^2\) 界。
   切向导数的 \(K\)-carrier 必须保留；(31) 恰给
   \(K^{-1}\partial_s(E_gv)=E_g(iv+N^{-2}v_\sigma)\)。
   法向项为 \(E_gN^{-1}v_y\)。cutoff 的导数也只有已支付的多项式成本。
2. \((1-\chi)p_c\)：
   在整个正 overlap 上 \(\alpha\cdot\nu(\epsilon\sigma)\ge c\epsilon\sigma\)；
   因而 \(y\ge Y_K\) 时衰减至少 \(e^{-c\sigma y}\)。
   \(\sigma Y_K\gtrsim(\log K)^{5/3}\) 支付全法向补集到 \(b_K\)
   的积分，连同两个物理一阶导数。不能遗漏这一项；作者没有遗漏。
3. \(\chi[p_c-E_g\sum\epsilon^jp_j]\)：
   Taylor 仅在阴影的 active range 上做；
   \(\epsilon\sigma^4\) 和 \(\epsilon\sigma^2y\) 都趋零，
   正常指数可保留较小的正衰减常数。余项由 \(J\) 支付。
4. \(B_J\)：
   其值与 \(K^{-1}\) 梯度比 (45) 的 residual 成本更小；
   单独的量级可取 \(K^{B_D-j_*-2/3}(\log K)^P\)。

所以 (40) 的余量足以保留 (48) 所要求的 \(K^{-M-2}\)，
包括完整 \((s,t)\) 梯度，无须改成仅壁面匹配。
(49) 中 \(+A^{-3}A_sh_sv\) 的符号正确，(50) 也包含 normal metric
的一阶项。最大 displayed 切向成本
\[
 (N/\log K)\,K\,K^{-M-2}=K^{-M-2/3}/\log K
\]
足以给原 \(O(K^{-M})\) commutator consumer。

这些结论的对象仍是构造场。尤其，局部 \(G_g\) 在顶端可等于 \(p_c\)；
它本身不是已经完成周期装配、两端零迹的全局逆算子输入。
后续必须保留相同来源的 cutoff forcing，再比较完整 residual。
本审计没有把局部 (46)、(48) 升格为全局实际电流误差。

## 8. ID_J、自由 launch 和所提充分修复

### 8.1 自由 launch 反检验的准确范围

(52) 的齐次首模及其有限修正有零 Dirichlet 迹和正常衰减，
可以在有界对数 patch 内通过提高阶数支付其逆向的多项式 \(K\) 增长。
给两个匹配场同时加入它，不改变 overlap 差；
首个受影响的归一化电流正是 (53)。
\[
 \|\,\text{该首项}\,\|_{L^2_s}
       \asymp N^{-r-3/2}=K^{-r/3-1/2}
\]
在固定非空 scaled 区间上成立。因此只保留局部 PDE、Dirichlet、
normal-outgoing、领先系数和完整 overlap 范数，确实不能推出任意阶 (c)。

它不反驳已选定的全实轴 tempered Poisson 解：
\(e^{-zE_1\sigma}\) 在 \(\sigma\to-\infty\) 指数增长。
也不是第二个原单位平面波的物理出射解，不是原题反例。
这一区分作者已经正确作出。

### 8.2 充分修复的唯一性方向成立

应把 §9 框中的 scattered 系数类明确为
\(\mathcal S'(\mathbb R_\sigma;L^2_y)\) 或其所需有限 weighted Sobolev
版本；边界值用 Poisson lift 处理，差场具有零 Dirichlet 迹。
仅说每个 \(y\) 各自是 distribution、或每个有限 patch 正常衰减，
不足以直接进行整轴 Fourier 的算子值唯一性论证。
(35) 已使本稿构造的系数满足所需空间。

在该类中，若实际 parametrix 的有限系数满足同一 (32)、同一负载，
并选择实频率上的 decaying normal solution，则差场逐阶满足
\[
 (H-q/\omega)\widehat D_j=0,\qquad \widehat D_j|_0=0.
\]
不能只说“每点 \(q\) 可逆”就忽略 distributions；
但 \(R(q)\) 及全部所需 \(q\) 导数有多项式界，故是上述 tempered
空间中的合法乘子。乘以 \(R(q)\) 得 \(\widehat D_j=0\)，
归纳得到 ID_J。这是所提修复的有效充分性论证。

真正未付的方向是：**实际 ER/DGS outgoing parametrix 的 finite jets
确实具有这些边界、forcing、normal branch、整轴增长类，
且其 normal trace 正是实际边界展开的 \(Q_j^F\)。**
必须保留 \(J^{-1}\)、时间到频率的约化、源的原相位、两切点取向，
以及有限参考族和所有入射方向的统一性。这里不重复 max3 的这项工作。

### 8.3 修复后确实是同一个 (19)

更正 (27) 并证明 ID_J 后，(51) 的有限阶余项在所需加权壁面范数中
至多为
\[
 C K^{B_D-(J+1)/3-1/2}(\log K)^P .
\]
原边界符号定理再取充分高的固定截断，且逐项保留
\(K^{-a}\partial_s^a\) 中的 carrier 微分，即给 (54)。
它没有降低 (48) 的梯度要求，也不要求给未知 actual remainder
作法向 Cauchy 延拓。所有新增的要求都仍是有限 coefficient
识别和原定理已经提供的真实壁面余项。

故这是同一个完整局部 consumer 的充分修复，不是把 (19) 改成只比较
领先常数。它也尚不是一个已经证明适用于实际参数的引理。

## 9. 原生事实及主来源的准确调用范围

| 来源 | 本轮精确读取范围与使用限制 |
|---|---|
| native 0cd40f0fda527b7d | 完整 statement；proof §1 的 exact operator/实测度起首；proof §3 全文。使用原 outgoing layer、复法向支路和物理迹因子 \(\omega\)。不把 fixed-width 常数代入 shrinking collar。其 statement 的低速加权界及特定压力序列结论都不是本局部高阶展开。 |
| native 4a6b18fc73ef4082 | 完整 statement；proof §§2.1、2.3、2.4。实际边界符号、DGS contour、领先 coefficient 和固定 logarithmic strip 的实际匹配；其最终 statement 仍是指定两参考体和 459d 序列，不改写成任意族的已验 bulk 定理。 |
| native 51d952a7eaff5c6e | 完整 statement。有限参考族实际电流 \(K^{-1}\partial_\nu U\) 的统一 \(L^2\) 上界、固定 cap 的指数下界及分离体的高权压力结果；不提供当前 Airy bulk 展开。 |
| native 16c7be934476f547 | 完整 statement。每个固定 \(\eta>0\) 的 \((1-\eta)\Gamma\) 权 \(K^{7/3}\) 界及已述 subcritical consumer；不令 \(\eta=\eta_K\)，不借其界证明本局部系数层级。 |

主来源的本次窄阅读如下；不是原论文全文重审。

* **DGS07 正式版本**，Numer. Math. 106 (2007), 471–510，
  DOI [10.1007/s00211-007-0071-4](https://doi.org/10.1007/s00211-007-0071-4)：
  [本地原文](../papers/dominguez-graham-smyshlyaev-2007.pdf)，
  本轮读 §5 起首、Theorem 5.1、(5.3)–(5.5)、Remark 5.2、
  Corollary 5.3 和其证明到 GO 匹配式入口。
  该 \(V\) 已去掉 \(K\)；其 printed remainder 指数为
  \(-\min(2(L+1)/3,M+1)+a/3\)。
  SHA256：f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599。
* **ER09 正式版本**，Numer. Math. 114 (2009), 271–354，
  DOI [10.1007/s00211-009-0249-z](https://doi.org/10.1007/s00211-009-0249-z)：
  [本地原文](../papers/ecevit-reitich-2009.pdf)，本轮读实际电流 (2.5)、
  CFIE (2.6)、源相位 (2.7)、Definitions 2.1–2.2、Theorem 2.1、
  Corollary 2.1、Remark 2.1。除以 \(K\) 后的余项指数为
  \(-1-\min(2P/3,Q)+a/3\)。没有换成 ER06 更强的印刷指数。
  SHA256：a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85。
* **Melrose–Taylor 作者稿**，Boundary Problems for Wave Equations With
  Grazing and Gliding Rays：
  [本地原文](../papers/melrose-taylor-grazing-gliding-author.pdf)，
  [作者来源](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf)。
  本轮读 §7.0、§7.1 全部构造与 Proposition 7.1.9 的完整证明、
  §7.3 的 Proposition 7.3.2 及所用 7.3.6 的论证。
  \(F=J^{-1}f\)、第二 Airy amplitude 零边界迹、实变量 smoothing
  和过去为零的 hyperbolic outgoing 识别都明确存在；
  这些是可用机制，但并非本稿 finite-jet 选择器的现成证明。
  作者稿不是另一本 Near peak scattering Theorem 9.27。
  项目 literature 副本与作者 downloads 副本 SHA256 同为
  2da4879e83093b1c9e3620862696e5b6f0f33643898948e88c7cb7f56d055ba8。
* **NIST DLMF**：[§9.2](https://dlmf.nist.gov/9.2) 的方程和初值、
  [§9.7](https://dlmf.nist.gov/9.7) 的相关扇区渐近、
  [§9.9](https://dlmf.nist.gov/9.9) 的零点约定作窄核对。
  读取页面标明 Version 1.2.8、2026-09-15 发布。
  本文 \(a_n>0\) 是负实 Airy 零点的绝对值。

DGS/ER 给实际壁面符号和可任意提高的有限阶 remainder；
MT 给真实的 Poisson/FIO 机制。
这两种正面内容都保留，但没有任何上述已读 statement 自动证明
旋转后有限系数的整个实轴 tempered 选择。也没有在此借用实 smoothing
去估计未知实际场的复法向余项。

## 10. 与前轮危险清单、历史基线及最终 consumer 的对照

| 前轮指出的危险 | 本次冻结稿的实际处理 |
|---|---|
| 切点直接指定有限 \(L^2\) 总场初值 | 已改成由 (24) 固定的正截面初值；不再是缺口。 |
| 不保留整轴原平面负载，正侧齐次模可自由加入 | (24)、(32)–(35) 指定了散射系数的完整 Fourier/增长选择。它与实际 ER/DGS 高阶选择是否同一，仍由 ID_J 负责。 |
| 首极点壁面值冒充全半线场 | 已以正截面半群、精确首投影和全正交补范数处理；不再是原危险。 |
| 未给可微求和、迹或物理梯度 | §4 正时间平滑、(31)、§8 完整梯度均有效；§6 仍须明写 (D) 的多项式权归纳。 |
| active Airy layer 之外的正常补集被删去 | (47) 的 \((1-\chi)p_c\) 与全半线 \(R_j\) 正在支付它。 |
| 照明复领圈中 Taylor 展开大入射波 | 未这样做；完整 \(p_c\) 与 \(P_Kp_c=0\) 保留。 |
| 借 MT real smoothing 当 complex remainder | 作者明确没有使用这个推断；不应重复指控。 |
| 原输入相位与 actual boundary normalization | 构造给出正确负号；印刷 (27) 必须按 (A) 修正。 |

R009/R017 的原平面输入、相位协变和完整源原则仍为正面历史基线；
本稿的 \(e^{iK\alpha\cdot X(g)}\) 与 similarity 电流变换保留了它们。
cutoff 的具体尺度可依坐标选取，不能由此改变实际壁面相位。
C093–C095 的同一原平面波实现、完整反馈与联合闭合机制继续保留：
它们提示“局部形式兼容”还要接上“同一个实际来源”，正是 ID_J
需要承担的角色。这里没有重证历史库，也没有将三维构造移植为二维事实。

本稿局部可继续使用的内容是：直接平面 Poisson 输入、正截面全半线
谱隙提取、有限强迫层级、由同场确定的 transport 常数、
exact-metric cutoff/lift/值与梯度账本。需要修订 (27)，补明
§§4–5 所述函数空间及多项式权归纳，并完成独立作者正在做的 ID_J。
完成这些之后，所付的是同一个局部 §8(a)–(c)；
固定阴影弧双支传播、相位相加、周期 seam 与完整 forcing 装配仍在后面。
de920 的逆估计没有成为本构造的前提，也没有被本轮重新证明。
端点 adoption、compact gate、effective action 和 global complex
observation 的兄弟任务没有被接管。

## 11. 保全与停止记录

本轮未改 GM、fact、worker-local memory、任务分配或原稿；
未做数学计算、fact_submit、新 actor、Goal/模型/账号改变或外部消息。
操作中的 checksum、文本比较和行号用于证据绑定，不是数学实验。
公开访问只限候选已调用的 DLMF 原来源，没有上传私人稿件。

旧报告本轮记录及完成时复核的 SHA256 完全一致：

| 原文件 | SHA256 |
|---|---|
| frozen_airy_poisson_plan_audit.md | 11c630a59b4d0f301dff2e6ce7e4f8d54408f65415ba771b21278e43084abe43 |
| bulk_poisson_primary_input_audit.md | d1fc07edb2086af4ede28e6dc082715b9c64d68228c2dcdf0acbb0d74d6a1384 |
| exact_action_full_candidate_audit.md | 6d6ca98fcba194198eecaa400721298a79cfc5cd2bb075434d28f3c3d7af8e67 |

本有界完整审计到此结束。没有以“尚未完成”或“领先系数非零”作全盘
否定/肯定；可检查的错误、可局部补全的估计和真正未付的实际来源接口
已经分别列明。
