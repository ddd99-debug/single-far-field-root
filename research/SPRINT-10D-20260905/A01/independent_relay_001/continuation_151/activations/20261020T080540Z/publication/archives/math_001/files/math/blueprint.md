# C151 working research blueprint

Status: CHECKPOINT; no verified proof is claimed.
This is the native working dossier, not blueprint_verified.md.

The concrete derivations are supplied in the following ordinary files:

- memory/c151/proof_steps/0001_baseline_reconstruction.md
- memory/c151/proof_steps/0002_physical_contact_domain.md
- memory/c151/proof_steps/0003_full_layer_calibration.md
- memory/c151/proof_steps/0004_actual_two_sided_transfer.md
- memory/c151/proof_steps/0005_fixed_rim_and_scope.md
- memory/c151/proof_steps/0006_analytic_wall_cycles_and_full_atlas_test.md
- memory/c151/proof_steps/0007_actual_soft_pullback_and_cap_margin.md
- memory/c151/proof_steps/0008_complete_old_atlas_remainder_assessment.md
- memory/c151/counterexamples/0001_fixed_order_is_not_analytic.md

Their exact source texts, used ranges and immutable bindings are in
READ_SCOPE.json and the supplied local SRC_003/SRC_004 packets.
No C151 diagnostic inherits an earlier verifier return.
The narrow frozen review001 is in coordinator-owned native review,
run20261020T093651Z_686660aac6e7. No verdict or acceptance is asserted.
Coordinator erratum001 withdraws the overbroad axial full-cap formula.

# Original complete target

## statement

<!-- BEGIN exact data/c151.md content -->
# C151 正式任务：完整内盘的物理 Cauchy 继续

状态：**PREPARED_FOR_USER_LOCAL_START**。本提交发布下一轮合同；网页总控没有启动本地 C151。只有本地系统实际收到并处理执行指令时，才建立一次新的 activation 和唯一 T0。不得恢复旧 Goal。

本轮数学基线是 **C150 = CHECKPOINT**。完整物理源种子已闭合，配对环带与完整外盘已有原全段历史；完整内盘仍未付，完整 Xi 的已证区间没有变长，T_QN 与一般 CB 均未解决。

本轮唯一主攻问题：

> 从原实际 D 的 Dirichlet 零壁、原法向密度、外 Q 零迹以及同一场的完整双壁 Cauchy 数据，证明保留内盘所需的新全场继续；随后将它与已付环带、外盘接合，完成同一个原补偿类在原区间上的历史。

首选技术切口是 **真实 D 层势在首次未付非实接触处的全阶正则性与实际解析跨越**。先证明所攻接触确能供应固定内盘，并通过 MATHEMATICAL_PROGRAM 的双层校准反检：切向降阶本身也适用于一般完整 Cauchy 表示，不能单凭此宣称已提取新物理约束。若这条入口不能产生新的域或解析估计，转攻精确的完整 Cauchy 传递命题。新的困难是原场、根和全部补偿下的实际继续；不再把一个保 q 的几何流作为本轮主目标。

## 1. 起点与必读来源

先读本目录 C150_ASSESSMENT.md、MATHEMATICAL_PROGRAM.md、HOSTILE_REVIEW.md、EXECUTION_CONTRACT.md、SOURCES.md 和 SOURCE_BINDINGS.json。它们是总控评估与新任务设计；其中新推导的证据等级为 COORDINATOR_RESEARCH，不继承任何原生 correct。

数学权威仍是不可变原件：

- C150 review_004 冻结 S/M/D 完整证明，commit 1f6f1496c7c3df0453370970a1281aa67b4480e9；
- review_007 冻结 B/O 完整证明及内联祖先，commit 69ca9278827d41667a09c2c1c9e729862fc7bd55；
- 最终 RESULT、ACCEPTED_SCOPE_MAP、后续内盘反检，commit 106cc642fc8fcf002626edf4e99b9a1c7476cbbc；
- 全对象索引，commit 173d99f711afff7e0bc70d22aaeec05fb57dbcbf。

SOURCES.md 提供完整路径。按将实际使用的前件读取、重建并登记，不把恢复全部旧文件当作数学阅读。004/007 内联前件的旧 AUTHOR_RESEARCH 标题由准确接受映射解释；007 之后的相位切口文本没有被旧返回接受。

## 2. 不变的物理问题

\[
f(z)=z^4+z^2,\qquad P(z)=\sum_{j=1}^3f(z_j)-1,\qquad
K=\{P<0\}_{\mathbb R^3},\quad Q=\{P=0\}_{\mathbb C^3}.
\]

保持原任意合法、非空、有界、材料连通的 D，\(\overline D\Subset K\)，光滑紧连通嵌入单侧完整边界、连通物理外域以及原允许的全部亏格。假设 D/K 对原固定任意 \(\kappa>0,\delta\in S^2\) 和同一系数一平面波有相同完整复远场。禁止增加凸性、星形性、中心包含、解析边界、小频率、简单谱或非共振。

原 D 是保留量词的假想同数据输入，不要求用户给数值 D。常数可以依赖此 D，但必须从原假设及实际数据证明存在。没有数值模型不构成 INPUT_INVALID。

\[
p_\sigma(z)=e^{\sigma i\kappa\delta\cdot z},\qquad
U_-(z)=\overline{U_+(\bar z)}.
\]

负相是原共轭历史，不能当作第二个独立照明。物理场是原 U_D 及经实际开重叠识别的继续；不得以未经完整实际开重叠、原分支和补偿绑定的 U_K 内侧表示替代原对象。若辅助表示经这些证明被识别为同一原场，可按其已证范围使用。

保持
\[
\eta_\sigma=\Phi_\sigma\,\iota_{\nabla U_\sigma}dV
-U_\sigma\,\iota_{\nabla_Z\Phi_\sigma}dV,\qquad
\Phi_\sigma=\frac{e^{\sigma i\kappa R}}{4\pi R},\quad
R^2=(Y-Z)^2.
\]

两项、原平面波、真实外法向、完整两壁、全部侧面与累计补偿均保留。\(\Phi_\sigma(-R)=-\Phi_{-\sigma}(R)\)，不能翻根后保留原相位标签。

原 r,A,nu,t,b,R_g、Y(B)、全部墙参数与原 G/A0/A1/T/旧新叶图的原尺度不变。不得把原目标 t 换成更方便的目标；可以使用辅助源方向或局部坐标，但必须完整变换 P、算子及根，并最终支付原目标。只可将原四次几何的真实对称性视为不改变 P；不得把任意旋转后的 P 再假装成原对角四次式。

原目标区间仍是
\[
I=[b,b+2R_g].
\]

**C0 范围不得混写。** 004 的源结果无需 C0≠0；005–007 所继承的原目标分支输运仍有 C0≠0。本轮沿该分支的成果保留此限制。完成它仍不自动解决 C0=0 的互补情形、全部 T_QN 或一般 CB。

## 3. 已付对象与本轮明确对象

使用 006 的完整有限端点连接 N，并采用 007 对其见证所施加的外圈、负延伸和宽度条件。所有原 cap refinement、外帽扩大、两条带及比较三链都作为有限实际连接保留。

记相连后的原参数循环为
\[
\Xi_{\mu}^{N}=D_{\mu,\mathrm{in}}+A_\mu+D_{\mu,\mathrm{out}},
\qquad 0\le\mu\le\lambda_{\mathrm{wall}},
\]
等式按原诱导定向与重数理解。已接受 B/O 给出 \(A_\mu+D_{\mu,\mathrm{out}}\) 的原全 I 历史，公共内边界是指定平移圆周。

主测试历史固定为
\[
F^{\mathrm{tr}}_{\mu,B}(p)
=v_\mu^{N}(p)+Y(B)-Y_*,
\quad p\in D_{\mu,\mathrm{in}},
\]
及其完整紧像
\[
\mathcal K_{\mathrm{in}}^{\mathrm{tr}}
=\{F^{\mathrm{tr}}_{\mu,B}(p):\mu\in[0,\lambda_{\mathrm{wall}}],
B\in I,\ p\in D_{\mu,\mathrm{in}}\}.
\]

这个公式已经保留携带核数值 q、原 R 与指定边界。C150 没有证明其实际全场覆盖，也没有证明这种继续不可能。C151 首先攻其未付的物理场信息。

允许在确有数学理由时改用另一条完整内盘历史，但须先给全参数公式、同一初始内盘、全部原根和相对比较链，并说明新增物理信息将在哪里起作用。工作边界须与指定边界相同，或通过在全 I、全 mu 上已实际支付全部场/根/侧面的比较带接回指定边界。没有新场域定理时，不再把外圈半径、相位或小 cap 的调整作为主研究。

## 4. 主攻顺序

### 4.1 重建实际 Cauchy 输入，立即定位第一次缺失

写出原真实 D 密度
\(\gamma_\sigma=\partial_{\nu_D}U_\sigma|_{\partial D}\)，以及完整 \(\Gamma_0/\Gamma_{\lambda_{\mathrm{wall}}}\) Cauchy 对和整个 mu 比较。使用内联物理基础的完整平面补偿公式；人工内壁上的 U 和法向项均不能设为零。

准确区分三个对象：

1. 携带核 \(q_Y(Z)=(Y-Z)^2\) 的原根；
2. 物理 D 层势的源核 \(q_D(Z,S)=(Z-S)^2\) 与它的实际继续、切割和跳项；
3. 外代数曲面 P 的根/零标签。

携带 q 固定不意味着 D 层势已经全纯。把两人工壁周期相等写清楚，只是基线；它本身不产生新 Cauchy 信息。

给出首个尚未付的完整源片/接口及其在上述紧历史中的位置，保留完整旧图册判断。若原平移历史已经能由现有全部图册证明覆盖，应直接给完整证明，不能为使用新方法而忽略已知图。

有限旧图册未覆盖不等于实际最大延拓域边界，也不自动意味着真实 D 核接触。进入接触方法前必须证明这次具体接口、实际可达单侧与 q_D=0 的关联；一般光滑 Cauchy 表示也能做的有限阶操作不能独立充当新增物理信息。

### 4.2 真实 D 非实接触：从全阶光滑到实际解析

MATHEMATICAL_PROGRAM.md 给出可独立重证的切向非驻相计算。以此为入口，严格重建：

- 实际可接近单侧源域、原核根和全部切割；
- 每个真实源接触的有限相位/切向图与一致可积界；
- 完整层势的切向分部积分，所有分片、边、根侧面和补偿项；
- 全阶边界界的常数来源；
- 真正有用的解析跨越及三复变量正半径。

必须标出真实 D 零壁、原 Neumann 密度以及外 Q 零迹各自第一次承担新结论的推导行。仅有有限实 Sobolev 界或所有阶分别有限，不等于阶乘界。

若应用原 011/012、Goursat 或 Hartogs，重新支付这一次实例的全部条件：实际单侧全场、实际 Q 零开片、实形/坐标的椭圆或特征条件、完整圆和非空核心、开放重叠与正尺度。**源内盘中的一般 Z 不在 Q 上，不能把目标 Y∈Q 的零迹转移给它。** 在 Q 上获得的新种子也必须通过实际已证连接覆盖所需完整源片。

本轮需要证明的新命题是：由已付的原实际 Cauchy 数据产生下一完整源片的全 Taylor 系数，并在尚未假定新场存在的地方证明一个正收敛半径。具体可采用
\[
|c_{\sigma,\alpha}^{(j)}(\mu,B,p)|
\le M_j\,\rho_j^{-|\alpha|},\qquad \rho_j>0,
\]
其中 \(c_\alpha\) 是 Taylor 系数；展开中心的等价导数界含 \(\alpha!\)，整个较小多圆盘上的导数界须相应缩半径并改变常数。控制覆盖整片、全部 mu、双方场、接缝与边界。任何用“新域上解析范数已有限”作为前提的估计都没有关闭这一缺口。

也允许严密实例化的解析继续定理先证明新胚，再从已证新域导出 Cauchy 估计；这不循环。不要把全 Taylor 递推强制成唯一证明形式，更不能要求原仅光滑的 D 或密度新增解析假设。

### 4.3 从一个新片到有限完整历史

得到新源信息后，立即检验它对完整内盘的实际覆盖与区间贡献。给出有限图册和有限 B 网格；所有界在覆盖整个相应紧族后才取正最小值，不能用无限步的逐次正半径代替有限通达。

须完成全部原 I，或准确给出严格增大的完整 Xi 已证区间及仍未付的下一接口。仅多出一个源点、一个短管或一个可选半径而没有完整内盘/全类历史，不得称区间进展。

### 4.4 完整边界接合与原补偿

将内盘与已付 B/O 用完全相同的共享圆周、原根、同一实际场接合。列出完整 product-boundary 公式、mu 比较链及每一条相消侧面的来历。

\[
I_\sigma(\Xi_\mu)=-U_\sigma^G\ne0
\]
作为环境场胚必须始终保留。不得把周期相等当作同调等价，不得把两墙之差为零当作任一绝对周期为零。

如果另辟直接目标场继续，可接受为替代主证明，但先证明与原物理胚在全维开集一致、同一 Q 分支、正尺度和后续目标论证的依赖接口。没有相对根链证明时，不把它写成“原 Xi 已输运”；两个结论分别报告。

### 4.5 真正中部与后继

只有完成同一全场/同 Q 分支的有效有限继续，才比较完整旧零图册、确认明确有用的新中部，并进入原到达修正、物理返回与远端预算。旧零图册与新源场图册分开列出。离开原 G 不能单独证明新中部；即使完成全 I 也不能省略原后继依赖。

## 5. 无效捷径与机制决定

HOSTILE_REVIEW.md 中的反检是强制门槛。重点排除：

- Q 零迹或 U=PH 方程自动决定 H|Q；
- 光滑密度、切向非驻相或实问题范数自动给复全纯；
- 不计根跳/侧面的切向分部积分；
- 在 D 仅光滑时直接使用其解析复化；
- 把完整双壁对换成一个可逆 Dirichlet 问题，并暗加非共振；
- 缩小原 I、R_g、M 或换 t/测量；
- 将后续 -S 作者诊断当已接受新全场定理。

若首选机制暴露具体未付条件，围绕该条件做一次有根据的修正或独立的完整 Cauchy 传递/解析估计。只需证明所用原物理数据的继续，不能把一个尚未成立的泛数据全局有界算子强加为唯一方法。

如果本轮最终没有新场信息，必须把所攻有限命题、真正首次未付条件及反检证据固定；终场为 CHECKPOINT。不得把“已有新域时可继续”的条件命题、又一个两壁恒等式、或外围流细化包装成首缺口推进。机制失败不是原猜想反例，也不是一切继续机制不可能。

## 6. 验收与本地第一动作

执行合同详见 EXECUTION_CONTRACT.md，属于本任务正文。授权沿用已有 GitHub/Rethlas/独立核验/必要修复/私有增量回读，不为这些已授权事项再次向网页用户申请确认；但网页发布不会替本地开始计时或启动服务。

本地第一份数学起始页应包含：

1. 唯一 T0、硬截止、实际服务、角色及本轮所有权；
2. C150 的源闭合、B/O 全 I 与完整 Xi 原短区间三项准确区别；
3. 原内盘及指定边界、主测试紧历史；
4. 将在第一次未付接触使用的原 D 密度/双壁数据；
5. 一个准备立即证明的实际全场继续语句，以及其第一个可能失败的假设。

随后立即做数学。阶段报告和终场必须分开登记：新工具、新实际全场信息、完整内盘/全类区间、新中部、终端量词。没有新的实际独立接受，不升级总控设计推导；没有实际 Lean 构建与公理审计，不写形式化完成。

本轮不自动启动 C152。

<!-- END exact data/c151.md content -->

## proof

Not established. The first open arrow is actual exterior Cauchy-germ
continuation on the complete fixed K_in^tr with both phases, every mu,
full open physical matching, retained jumps and positive compact margin.
RESULT.md records the concrete primary failure and the evaluated
substantive alternative. No verified blueprint is produced.