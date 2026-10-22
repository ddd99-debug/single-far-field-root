# 原单位平面波全局 bulk 候选：完整条件蕴含审计

sub4，2026-10-21 UTC。执行
[指定有界任务](../../tasks/helper_global_bulk_whole_candidate_audit_20261021.md)。
**ADVISORY；不是 native acceptance，不提交事实，不接管证明。**
最终原生状态核对：2026-10-21 19:39 UTC。

**结论：完整读取指定 1087 行版本后，本轮没有发现阻断
LP → (5)–(8) 及完整壁面公式 (64)–(65) 的实质性数学缺口。**
这包括两条固定阴影弧上的所有有限阶输运、全部法向区间、
照明接缝、真正周期装配及实际完整源误差。
不是沿用旧 447 行报告对局部接缝的正面意见充当整稿验收。

交稿复查时，新局部事实 **2c70d48633464a58** 已出现；
本轮已取得其实际完整 statement/proof 并核对，**它的 D1、D2、(i)/D4
完整供应 LP**。因此 LP 已有准确的原生支持，不再是当前未付输入。
当前仍待独立工人采用及 verifier 的是本份完整全局蕴含本身。
这个更新来自实际 fact readback，不来自审计 PASS 或 GM 自评。
没有新的 pressure、all-weight 或一般唯一性结论。

## 1. 审计对象与证据绑定

主对象为
[W_global_actual_source_residual.md](../../workers/max3/drafts/W_global_actual_source_residual.md)，
全文 1087 行，SHA-256：
5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5。
全文 §§1–11、全部 (1)–(65) 均已读取。
本报告的“全局稿 (n)”均指这个冻结版本。

[完整时间戳报告](../../worker_report/max3/20261021T191754Z.md)
为 1316 行。独有前言 1–229 行已全部读取；
230–1316 行与上述全文逐字节 cmp 相等。
GM 1db73bb94cb56a87 的完整 entry 已通过只读 CLI 原生调用取得：
作者 max3，时间 2026-10-21T19:17:17.576478+00:00，
kind=proof_attempt，status=unverified，fact_id=null。
其 evidence 是 JSON 字符串；解码后的独有元数据全部读完，
proof 字段与上述 1087 行稿逐字节相等，SHA 相同。
三个载体是同一份论证，不算三次独立证明。

实际读取 native fact 209e370a8eed8fc1 的完整 statement 和 proof：
后者 778 个换行，§§1–9 全部读完。
入口的 fact_id/实际 fact_get 结果确定其证据身份；
证明末尾保留的作者送审前措辞不是另一个“未接受”状态来源。
本轮使用其一般权能量、域和完整层估计的实际推导，
不只读最终陈述。

相应局部来源：

| 对象 | 本轮实际范围 |
|---|---|
| [冻结局部稿](../../workers/max3/drafts/W_local_plane_poisson_selector.md) | 1426 行版本，1–863 行完整读取，即 §§1–8；包括 LP 实际依赖的 §§3–6、(32)–(39) 和精确局部残差。没有把 §9 的实际源识别当本条件蕴含的前提，也没有冒称重新全文审计 §9。 |
| [local_selector_complete_candidate_audit.md](local_selector_complete_candidate_audit.md) | 全部 477 行读取；它是 sub5 的整份独立审计建议，不是 fact。 |
| [illuminated_overlap_source_audit.md](illuminated_overlap_source_audit.md) | 全部 447 行重新读取；其已付来源/尺度工作保留，本轮补齐此前没有读的全局输运和装配。 |
| [finite_shadow_phase_feasibility.md](finite_shadow_phase_feasibility.md) | 全部 320 行读取；重点独立核对其建议的领先输运规范，没有把建议公式 (B0) 当作事实。 |
| [W20 局部 statement](../../workers/max/drafts/W20_local_poisson_statement.md) | 全部 247 行读取。交稿时取得实际 fact 2c70d48633464a58 的 statement，与该文本仅相差末尾一个 LF；全部数学内容逐字相等。 |
| [W20 局部 proof](../../workers/max/drafts/W20_local_poisson_proof.md) | 起初定向读取 414–706 行。交稿取得实际 native proof 后补读 1–413、707 至末尾，全部 §§1–10 内容读完；与该 1372 行载体仅相差末尾两个 LF，正文逐字相等。§9 阅读用于确认范围，没有将其重作本全局蕴含的前提。 |

固定 PROBLEM、当前 GUIDANCE、任务全文及 OPERATOR 当前语言/授权部分已读。
本 home 没有自己的 PROBLEM/OPERATOR，使用任务所指同一项目根文件；
没有另写目标。初始连接工具的 fact/GM 调用失败不算读取；
随后 pharos mcp-call 携带明确 project 参数成功，未改服务配置。
三份成功原生读取的原始 JSON 保存在本 home 的
audit_readback/global_bulk_20261021T1926/。

新事实的直接 predecessors 实际读回为
0cd40f0fda527b7d、51d952a7eaff5c6e；不含 209，也不含本全局候选。
本轮另读 [max 的新报告](../../worker_report/max/20261021T193121Z.md)
1–190 行，包含完整结构化 verdict 和绑定摘要；其附录未冒称重新全读。
真正采用新局部事实的依据是实际 fact_get，报告中的 verdict 只作交叉核对。
精确文本比较只剥离上述末尾 LF，没有忽略空白或改写数学公式。

## 2. LP 到底要求什么，现有局部材料实际提供什么

全局稿的条件不是“局部 Airy 领先项正确”，也不是一个无权实壁余项。
它要求同一套整个实轴选定的散射系数 \(S_j\)，满足完整
\(\mathcal L_\varepsilon=\mathcal L_0+\sum_{m\ge1}\varepsilon^m\mathcal L_m\)
递归；\(\mathcal L_m\) 从全局稿 (9) 的精确算子取得。
两项曲率导数、第二切向导数和度量项都在其中。

其三个承重点分别是：

1. 原平面负边界值 \(-f_j\)，及整个实 \(\sigma\) 轴上的 tempered、
   衰减实频法向解选择。不是在有限窗口上自由加入齐次第一模态。
2. 每个有限系数/导数集合有共同正法向权和有限切向多项式指数；
   这些界在后来选的 \(\rho,D,H\) 之前成立。
3. \(G_j=p_j+S_j=e^{-zE_1\sigma}W_j+R_j\)，其中 \(W_j\)
   是法向衰减 profile 的切向多项式，全部正常矩和所需导数的
   \(R_j\) 具有第二特征值速率。高阶 ground 常数由同一构造场和
   收敛的 forcing tail 决定。

这里第三项没有要求完整 \(R_j\) 自身具有逐点
\(e^{-cy^{3/2}}\) 尾。其全法向多项式矩的 L² 界已经是所用消费者
需要的准确结论；不能无故把它加强成另一个未付条件。

| LP 子句 | 冻结局部稿内部位置 | 已接受 2c70d48633464a58 的准确接口 |
|---|---|---|
| 原平面 \(S_0\)、正确出射符号及首模常数 | §§3–4，(24)–(30) | S0 定义、结论 (i) 的首模和壁面规范 |
| 高阶存在、整轴选择、法向指数界与有限矩 | §5，(32)–(35)，特别是 (34a) | D1 与结论 (i)；不是 D3 的实壁外部展开 |
| \(W_j,R_j\) 及全部正常矩的第二模态速率 | §6，(36)–(39)，特别是 (37a) | D2、D4 和结论 (i) |
| 每一阶 launch 的来源 | (39) 的正截面投影加尾积分 | D2 的 \(A_j\)；取自 D1，不读取未知 \(U,q\) |
| 对数局部实现/ID_J/实际源识别 | §§7–9 | (ii)、(iii)，强于本全局蕴含所需的 LP 部分，未作为这里的假设 |

局部构造先作边界 lift，再用 Dirichlet \(H_0\) 的过去积分。
\(\rho_0=\operatorname{Ai}(cy)/\operatorname{Ai}(0)\) 的边值为一，
不能把它放进 Dirichlet realization 的域；两份局部稿均区分了这一点。
积分项的域由 \(zH_0V=R-\partial_\sigma V\) 支付。
加权演化、标量方程和
\([H_0,y^m]=-2my^{m-1}\partial_y-m(m-1)y^{m-2}\)
提供普通法向导数与矩，并非误用所有 \(H_0^m\) 的域。
W20 §5 还把加权演化写成有界截断权下的直接能量极限，
没有更换演化对象。

**接口判断：实际 fact 2c70d48633464a58 的 D1、D2、(i)/D4
已经按所读范围接受，供应全部 LP。**
不需要先用 ID_J，也不需要用外部 ER/DGS 的实壁余项供应复法向矩。
其 (i) 的各固定普通导数指数尾也直接给 \(S_j\) 所需的有限正常矩 L² 界；
R_j 的全正常矩则在 D4 中明确陈述。高阶 launch 已在 D2 固定。
首模归一化、加权演化和全正常谱隙均在该 fact 证明 §§3–6 内部建立；
ER/DGS 只用于其更强实际壁面比较和 ID_J 部分。
当前全局稿 §§4–8 的反射构造、变曲率固定弧输运、
多项式匹配、周期装配和全局实际误差，仍不由这个局部 fact 自动供应。

## 3. 两条固定阴影弧：精确算子、标量递归与高阶匹配

### 3.1 (45)–(49) 的符号和解题次序

取每一切点各自指向阴影的坐标 \(u\)，两处都有 \(X'(0)=\alpha\)。
第二切点相对某个全局周期坐标反向，不改变法向约定或入射波。
记
\[
 c=(2\kappa)^{1/3},\quad E=a_1c^2,\quad
 z=-i\omega/2,\quad
 \phi_u(y)=\frac{\sqrt{c(u)}\,\operatorname{Ai}(c(u)y-a_1)}
                   {\operatorname{Ai}'(-a_1)} .
\]
\(\|\phi_u\|_2=1\)，且 \(\langle\phi_u,\partial_u\phi_u\rangle=0\)。
整个构造使用实测度 \(dy\) 的正交投影，不在这里插入复 Jacobian。

独立从精确 \(P_K\) 提出载波后，得到全局稿 (45)。
其已显示的四阶系数核对为
\[
\begin{split}
 T_0&=-\omega(H_u-E),\qquad T_1=-2i\partial_u,\\
 T_2&=\omega^2\{\kappa\partial_y+3\kappa^2y^2
                        -2\kappa Ey+E^2/4\},\\
 T_3&=4i\omega\kappa y\partial_u+2zE\partial_u
                              +zE'+i\omega\kappa'y .
\end{split}
\]
特别是 \(E^2/4\)、\(zE'\) 和曲率导数项的号一致。
高阶项由 (45) 定义，未遗漏 \(\partial_u^2\) 或换坐标产生的项。

写 \(a_j=b_j\phi_u+q_j\)，\(q_j\perp\phi_u\)。
(47) 的 forcing 为
\(F_n=2i\,a_{n-1}'-\sum_{r=2}^nT_ra_{n-r}\)。
其 ground 投影给 (48)，随后
\[
 q_n=-\omega^{-1}(H_u-E)^{-1}Q_uF_n
\]
给 (49)。这是先求 \(b_{n-1}\)，再求 \(q_n\) 的三角递归；
不存在同时把未知 \(b_n'\) 放在右端的循环。
最后用 \(n=J+1\) 的 ground 方程定义 \(b_J\)，而不保留
\(q_{J+1}\)，仍足以使截断残差从 \(\varepsilon^{J+1}\) 开始。

每一有限阶 profile 的界由统一谱隙、外区标量加权 ODE、
有限个曲率导数及有限长度上的标量积分共同控制。
微分 \(Q_u\) 时的 ground 分量由 \(\Pi_uq_j=0\) 的导数提供；
稿中明确保留这个条件。未把变曲率问题偷换成常曲率本征函数。

### 3.2 高阶 launch 确由完整递归提供

这是本轮重点：**没有“领先幅度已定，所以所有高阶系数已定”的跳步。**

局部 \(W_j\) 的互补部分由冻结约化逆的有限逆幂和给出。
ground 常数 \(A_j\) 来自局部 (39)：
同一 \(G_j\) 在 \(\sigma=2\) 的投影，以及下阶余项 forcing 的整个
收敛尾积分。后者的可积性来自 (37a) 与 \(d_2>d_1\)。
不能只用 \(W_0\)，也不能删掉尾积分后另作“规范选择”。

全局稿将 \(u=\varepsilon\sigma\) 代入固定弧场，并展开 (50) 的
额外作用量相位，得到 \(V_j\)。
低阶已经等于 \(W_m\) 时，两套精确算子递归给
\[
 [\partial_\sigma+z(H_g-E_g^1)](V_j-W_j)=0 .
\]
这里应理解为已提出 \(e^{-zE_g^1\sigma}\) 后的多项式层级。
原稿“solve exactly the local total hierarchy”若排版，可以注明这个因子；
它是定义说明，不是新符号错误。

差的互补部分是切向多项式。其最高次系数被
\(z(H_g-E_g^1)|_Q\) 杀掉，谱隙可逆性使该系数为零；
有限降次排掉整个互补多项式。ground 部分只剩一个常数。
这说明互补初值并没有另欠一个匹配条件。
在 \(\sigma=0\)，(50) 的每一非平凡相位项和每一正阶
Taylor 位移项都消失，因此
\[
 V_j(0)=a_j(0)=b_j(0)\phi_g+q_j(0).
\]
所以 (52) 的准确值确为
\[
 b_j(0)=\langle\phi_g,W_j(0,\cdot)\rangle .
\]
配合上述多项式唯一性，这同时给出所需互补匹配。
不是把 \(b_j(0)\) 设成 \(\langle\phi_g,G_j(0)\rangle\)，
也不是把一个壁面导数当成全正常 profile。
\(W_j(0)\) 是已确定多项式的值，不要求总场在切点的整个正常
半线上属于 L²。

任意固定 \(j\) 的 launch 均按此固定，可能是复数；
没有断言它与 \(b_0\) 共用一个数值或相位。
统一界只需有限个正常矩、谱隙与有限几何 jets，
不要求对 \(j\to\infty\) 的统一增长公式。

### 3.3 首项和原两相位

递归第一阶给 \(b_0'=0\)，而局部首模的投影给
\[
 b_0=\frac1{\operatorname{Ai}'(-a_1)\sqrt{c_g}},\qquad
 a_0(u,y)=\sqrt{\frac{c(u)}{c_g}}\,
          \frac{\operatorname{Ai}(c(u)y-a_1)}
               {\operatorname{Ai}'(-a_1)^2}.
\]
于是
\[
 \partial_y a_0(u,0)
   =\frac{c(u)^{3/2}}{\operatorname{Ai}'(-a_1)\sqrt{c_g}} .
\]
这个值从本稿递归和 LP 得到，与旧相位报告的建议 (B0) 相符；
旧建议没有被用作证明前提。

载波是
\[
 \exp\!\left\{iK[\alpha\!\cdot\!X(g)+u]
       +i\omega a_1 2^{-1/3}N\int_0^u\kappa^{2/3}\,dv\right\}.
\]
其模恰为 \(e^{-N\Gamma_g}\)，实相位含
\(a_1 2^{-4/3}N\int\kappa^{2/3}\)。
两个初始 \(\alpha\cdot X(g)\) 都保留；
反向路径不作共轭，不改 \(\omega^{-1}\) 的法向换算。
作用量相等处保留两项，允许相消，结论是绝对复 L² 误差。

## 4. 照明区与负距离比较：本轮重新核对的完整互动

反射射线 \(v=\alpha-2(\alpha\cdot\nu)\nu=\tau T+a\nu\)，
\(a=-\alpha\cdot\nu>0\)，给
\[
 v'=2\kappa(aT-\tau\nu),\qquad
 \det_{(T,\nu)}(F_u,F_\ell)=a+2\kappa\ell .
\]
相位 \(\psi(F(u,\ell))=\alpha\cdot X(u)+\ell\)
在壁面有 \(\partial_\nu\psi=a>0\)。
(29) 的积分号与输运右端 \(i\Delta A_{j-1}^r\) 一致；
对 \(P_K=-(\Delta+K^2)\)，最后 residual 的号也与 (33) 一致。
领先两项壁面校验是
\(e^{iK\alpha\cdot X}(2i\mu+K^{-1}\kappa/\mu^2)\)，\(\mu=-a\)。

解析逆的域是 \(|r|<ca_s^2\)，并非整个 \(b_K\)。
相对复图中 \(u,\ell\) 的半径均为 \(O(a_s)\)，Jacobian 为
\(\asymp a_s\)；有限次缩图和空间微分给 (31) 的
\(a_s^{-3j}\)、\(a_s^{-3j-4}\) 成本。
相位二阶校验 \(\psi_{rr}(s,0)=2\kappa\tau^2/a_s\)
与 \(O(r^2/a_s)\) 余项一致。
在 \(r=\omega t\) 上，由 \(t\ll a_s^2\) 得衰减号。

取 \(\rho=\varepsilon^{1-\delta}\)，
\(h=H\varepsilon^2(\log K)^{2/3}\)：
\[
 K\rho^3=K^\delta,\quad h/\rho^2\to0,\quad
 h/b_K\to0,\quad K\rho h=H K^{\delta/3}(\log K)^{2/3}.
\]
全部反射场正常截断在已证明的解析域内；法向截断残差也由最后一个
指数支付。全高比较仍在 \((0,b_K)\)，并未缩小 native209 的域。
两个散射构造场在薄层之上精确为零。

局部散射 patch 的精确底部 lift (18) 与 (19) 保留；
实壁平面相位的 Taylor 余项只有有限多项式增长。
照明 bulk 的 \(p_c\) 则保持精确值，只用 \(P_Kp_c=0\)，
没有沿用壁面模长一去估计可能增长的 bulk 平面。

负距离权不是直接替换 209(R) 中的 \(\Gamma\)。
本轮逐式核对其 proof (1)、(7)、(15)–(17)：
取辅助能量余量 \(\eta=1/2\)，
\[
 |\phi'|\le\gamma N<\tfrac12\lambda N\min\kappa^{2/3},
 \qquad |\phi''|\le C N^2,\qquad b=b_K.
\]
当 \(K\) 大，209 proof (16) 的两个条件均成立。
其证明允许任意实周期权，常数不依赖 \(\inf\phi\) 或权的符号，
从而确给全局稿 (38) 的三个低阶范数。
这项特化已由现成一般权计算支付，不是一个不存在的已接受陈述。

在目标照明重叠附近 \(\phi=0\)，外切向 cutoff 的导数支撑上
\(\phi\le-cN\rho\)。
比较对象 \(S_g-S_{\rm GO}\) 底部精确零、顶部精确零，
局部化后属于周期 \(H^2\) 双端 Dirichlet 域。
其外围场和一阶导数的任意固定 \(K^Q\) 成本，
均由 \(e^{-cK^{\delta/3}}\) 支付。
Q 可以依赖 J 和 L；不需要旧对数窗口论证里更强的
“Q 对任意缓冲宽度独立”量词。
得到的是完整值与两个物理一阶导数的 (42)，足以供切向接缝。

## 5. 全部 residual、全正常补区和周期性

以下逐类覆盖 (5) 的第一个 bulk 范数及随后比较，不将任何一类
只写成“高阶”后删除。

| 项 | 付款位置及完整性检查 |
|---|---|
| 局部 Poisson 精确算子余项 | (9)、(12)、(18)–(22)；全实轴有限多项式界支付扩大照明窗，阴影窗另保留 \(K^{C_D}\)。 |
| 两个精确 bottom lifts | (18)、(19)；底部值精确补成 \(-p_c\)，切向微分包含 K 载波，底部法向导数为零。 |
| 反射 GO 体缺陷和正常 cutoff | (33)–(37)；整个正常支撑在 \(t<ca^2\)，cutoff 的两阶正常导数均付清。 |
| 两条变曲率 creeping 体缺陷 | (45)–(54)；先乘精确作用量权，\(\Gamma\le\Gamma_g\)，再估计 \(\varepsilon^{J-3}\) 及全部正常尾。 |
| 照明/切点切向接缝 | (40)–(42)、(60)；值和梯度给 \(K/\rho+\rho^{-2}\) 成本，曲率导数项也在 (60)。 |
| 切点/阴影接缝 | (55)、(60)；全部 \(R_j\)、\(W_j-V_j\)、阴影 active 层的精确平面 Taylor 差、\((1-\chi_n)p_c\) 及 lift 均保留。 |
| 高正常模态补空间 | LP 的所有正常矩/导数和第二特征值速率；不是若干固定极点的小量断言。 |
| active 层以上直至 \(b_K\) 的平面补区 | 阴影重叠上 \(|p_c|\le e^{-c\sigma y}\)，\(\sigma\ge D\log K\)、\(y\ge H(\log K)^{2/3}\)；作用量至多 \(e^{C\sigma}\)，仍是任意阶小量，包含两个物理梯度。 |
| 两路径终止 cutoff | (56)–(58)；在所有导数支撑和删去区域 \(\Gamma_g-\Gamma\ge A_{\rm sh}/2\ge a_*/2>0\)，支付完整 (60)。 |
| 外层近似场正常 cutoff | (61)、(62)；该层 \(S_M=-h_Sp_c\)，所以残差仍明确存在，且由阴影原平面衰减支付。 |
| 外层实际场正常 cutoff | 209 proof (32)–(43)、(47)；整个实际密度及所有源点保留，给 \(e^{-cKb_K^{3/2}+N\Gamma_*}\) 乘多项式。 |
| 同一入射源 cutoff | (6)、§8.2、(63)；两边的 \([P_K,\theta_K]p_c\) 完全相同，形成精确差后才抵消。 |

在阴影接缝，冻结与真实首作用量之差为
\(O(\varepsilon\sigma^2)\)，在 \(\sigma=O(\log K)\) 上趋零；
因此支付 \(R_j\) 时，实际权不会损失新的固定指数率。
在固定阴影弧，使用的是新输运 (44)，不是把局部 Taylor 多项式
直接放到 \(\sigma=O(N)\) 上。

切向分区 \(h_I,h_1,h_2,h_S\) 在两个切点邻域均由
\(h_g=1\) 保证平滑。照明过渡导数为 \(O(\rho^{-1})\)，
阴影过渡为 \(O(N/\log K)\)，都满足所用 \(CN,CN^2\) 粗界。
每个切点接缝只有两个相关分区场；由 \(\sum h_j=1\)，
commutator 精确合并为场之差的 commutator。
阴影接缝处反向远支已被终止，既非第三个未计场，也非在此另作截断。

\(A_{\rm sh}\ge\lambda\pi\kappa_{\max}^{-1/3}>0\)，
\(\beta_g=1\) 到 \(\Gamma_g/A_{\rm sh}=3/4\)，
到 \(7/8\) 才为零。故作用量相等处两支 cutoff 都等于一；
没有在 tie 上凭形式衰减删除一支。

周期坐标 seam 放在照明区内部，那里只有由原平面边界初值唯一确定的
反射 GO 场。重叠解析图由局部唯一性相同；
两个 creeping 载波只在各自 proper arc 上使用并已平滑终止。
因此 (59) 是真正的周期场，不要求 \(e^{iKL_B}=1\)。
不用给 unrolled phase 人为加周期条件。

在 \([P_K,\zeta_b]\) 支撑处，所有构造 profiles 已为零，
剩下的恰是 \(-h_Sp_c\)。
\([P_K,\zeta_b]\) 没有切向微分，不会凭空产生
\(h_S'\zeta_b'\)；切向残差已在 \(P_KS_M\) 中。
\(h_S\ne0\) 的支撑距照明至少 \(D\varepsilon\log K\)，所以
\[
 e^{N\Gamma}|p_c|
       \le e^{-(cKb_K-CN)\ell}
\]
在整个外端支撑上超代数小。这个支撑事实支付 (5) 第二项，
不需要令 \(S_M\) 自身在顶端零。

实际 \(s_c\) 则由 209 的完整层界支付：
\[
 Kb_K^{3/2}\asymp K^{1/2}(\log K)^{3/2}\gg N\Gamma_*.
\]
其中 \(t^{3/2}\) 是对整个源壁的距离最小值尺度，
不是只估计对角源点所得的 \(t\)。
没有要求未知密度有一个频率统一的全纯半径。

最后，
\[
 e=U_c-V_M=\zeta_b(s_c-S_M),\qquad
 P_Ke=[P_K,\zeta_b](s_c-S_M)-\zeta_bP_KS_M
\]
是完整精确恒等式。底端由相同 \(-p_c\) 消去，顶端由 cutoff 消去，
固定 K 的 H² 与周期性均已支付。
\(\partial_tU_c|_0=\omega\,\partial_\nu U\)。
因此直接使用 209(R) 合法，(7)–(8) 的指数及 \(1/\log K\) 均一致。
完整返回已包含在这个实际误差中；没有理由再要求一个独立多圈级数定理。

## 6. 有限阶选择和所有主要损失

量词是对每个固定 \(M>0\)，先选所有有限阶和常数，再令 \(K\) 大；
族与全部入射共用阈值。以下次序无循环：
\[
 M,\ T>M+10\ \longrightarrow\ D\
 \longrightarrow\ J,\ P_J,c_J\
 \longrightarrow\delta\
 \longrightarrow L\
 \longrightarrow H\
 \longrightarrow K_M .
\]

令 \(\mathrm{gap}_{\min}=\min_g(d_{2,g}-d_{1,g})>0\)，取
\(\mathrm{gap}_{\min}D>T+12\)，
\(C_D=3\lambda\max\kappa^{2/3}D+1\)，
\((J+1)/3>T+C_D+12\)。
有限 \(P_J\) 覆盖所有实际出现的系数、正常矩、残差及 lift 所用导数。
之后取
\(0<\delta<\min\{1/8,(P_J+1)^{-1}\}\)，再令
\(\delta L>T+12\)。
H 取所有有限正常尾需求的最大值。

| 损失 | 稿中足够的预算 |
|---|---|
| 扩大照明窗的 Taylor/operator/lift | \(K^{4-(J+1)/3+\delta P_J/3}(\log K)^P\) |
| 局部阴影作用量 | 额外 \(K^{C_D}\)，只有固定对数幂 |
| Poisson/输运正常 cutoff | 多项式乘 \(K^{-c_JH^{3/2}}\) |
| GO 原始残差 | \(K^{-\delta L+4/3}\) |
| GO 正常 cutoff | 多项式乘 \(e^{-cK^{\delta/3}(\log K)^{2/3}}\) |
| 负距离外围 commutator | 任意固定 \(K^Qe^{-cK^{\delta/3}}\) |
| 变曲率固定弧残差 | \(\varepsilon^{J-3}(\log K)^P\) |
| 局部第二模态重叠 | \(K^{-\mathrm{gap}_{\min}D}(\log K)^P\) |
| 两类切向 seam | 至多 \(CK^{4/3}\) 的粗成本，被 T 的余量支付 |
| 外端真实层 | 多项式乘 \(e^{-cK^{1/2}(\log K)^{3/2}+N\Gamma_*}\) |

每个固定对数幂最终可吸收到一个 K 幂；只改变阈值，
不迫使 D 随后来 J 的 polynomial degree 增大。
提高 L 也不反馈修改 J 或 \(P_J\)：局部比较只需固定低阶范数，
更大的外围多项式成本由代数宽缓冲的指数支付。
这里没有要求一个预先固定的 \(\delta\) 同时适用于所有 J。

## 7. 可供独立工人采用的完整条件命题

以下是本审计认可可供采用的**候选陈述**，不是新事实。
定义与结论分开，按 statement-writing 技能检查量词；
审计依据为前述完整候选和 native209 的准确范围。

**设定。**
给定有限个有界严格凸平面开集 \(B_1,\ldots,B_m\)，
其完整边界为正曲率实解析 Jordan 曲线。
固定 \(0<a_-\le a_+<\infty\) 和 \(Z_0\ge0\)，
令 \(\mathcal C=\{aRB_j+v:1\le j\le m,\ a_-\le a\le a_+,
R\in SO(2),|v|\le Z_0\}\)。
对 \(B\in\mathcal C\)、\(\alpha\in S^1\)、\(K>0\)，取系数一平面
\(p=e^{iK\alpha\cdot x}\) 的实际声软总场 \(U=p+s_{\rm ext}\)。
使用 material-to-fluid 法向、正 arclength、\(ds\,dt\) bulk 测度；
\(X(s)\) 为周期 arclength 参数化，\(\kappa(s)>0\) 为曲率。
令 Ai 为标准 Airy 函数，\(a_n>0\) 按递增次序满足
\(\operatorname{Ai}(-a_n)=0\)。定义
\[
 N=K^{1/3},\quad\varepsilon=N^{-1},\quad\omega=e^{i\pi/3},
 \quad\lambda=2^{-1/3}(\sqrt3/2)a_1,
\]
\[
 A=1+\omega\kappa(s)t,\qquad
 P_K=-\omega^{-2}A^{-1}\partial_t(A\partial_t)
            -A^{-1}\partial_s(A^{-1}\partial_s)-K^2 .
\]
\(I=\{\alpha\cdot\nu\le0\}\)；阴影两实际路径作用量为
\(\Gamma_g=\lambda\int_{g\rightsquigarrow s}\kappa^{2/3}du\)，
\(\Gamma=\min_g\Gamma_g\) 于阴影、\(\Gamma=0\) 于 I。
取与精确作用量逆相同的共同上界
\[
 \Gamma_*=\frac{\lambda}{2}a_+^{1/3}
       \max_{1\le j\le m}\int_{\partial B_j}\kappa_j^{2/3}\,ds .
\]

固定 \(A_0>0\) 及使该领圈精确作用量 Dirichlet 逆成立的 \(c_b>0\)，
令
\[
 b_K=c_bA_0\log K/N,\qquad
 \mathcal D_K=H^2_{\rm per}(\partial B\times(0,b_K))
                    \cap H^1_0\text{（两个法向端）}.
\]
令 \(p_c\) 与 \(s_c\) 为该 outgoing complex-normal contour
上的精确原平面和完整实际 outgoing Hankel 层。
取固定 profile 的正常 cutoff \(\zeta_b=1\) 于底端、0 于顶端附近；
令 \(\theta_K\) 为同一原平面 source cutoff：
\((1-\chi_N)\eta_{\rm base}(Kt)+\chi_N\eta_{1,*}(t/b_K)\)，
\(\chi_N=0\) 于照明及阴影距离不超过 \(1/N\)，
\(\chi_N=1\) 于阴影距离至少 \(2/N\)。
所有正常 cutoff 底端恒为一、顶端恒为零。

**局部条件 LP。**
在每个切点 g 定义
\[
 c_g=(2\kappa(g))^{1/3},\quad
 H_g=-\partial_y^2+2\kappa(g)y,\quad E_g^1=a_1c_g^2,\quad
 z=-i\omega/2,\quad d_{n,g}=(\Re z)a_nc_g^2 .
\]
H_g 的谱投影及半群使用零 Dirichlet realization。
在每个切点的阴影定向坐标，精确
\(P_K(E_gv)=E_g\varepsilon^{-4}\mathcal L_\varepsilon v\)，
\(E_g=e^{iK[\alpha\cdot X(g)+u]}\)，
\(\sigma=u/\varepsilon,\ y=t/\varepsilon^2\)。
\(\mathcal L_j\)、\(p_j\)、\(f_j=p_j|_0\) 是该精确算子及
\(E_g^{-1}p_c\) 的有限 Taylor 系数，\(\mathcal L_0=-2i(\partial_\sigma+zH_g)\)。
假设由原负平面边值选定的同一 finite Poisson hierarchy 满足：

- \(\mathcal L_0S_j=-\sum_{\ell=1}^j\mathcal L_\ell S_{j-\ell}\)，
  \(S_j|_0=-f_j\)，对 \(j=0\) 右边为空；选择为整实轴
  tempered、实频衰减正常解。令 \(x=c_g^2\sigma/2,\eta=c_gy\)，
  其首项为
  \[
   S_0=-\int_{\mathbb R}e^{iqx}\operatorname{Ai}(q)
         \frac{\operatorname{Ai}(\eta+\omega^2q)}
              {\operatorname{Ai}(\omega^2q)}\,dq ,
  \]
  壁面取其出射振荡迹。
- 对每个有限阶数及有限导数/矩列表，
  \(S_j\) 在整实 \(\sigma\) 轴有
  \(C(1+|\sigma|)^Pe^{-c_Jy^{3/2}}\) 的 \(y\ge1\) 界，
  在 \(0\le y\le1\) 有相同多项式界，以及对应正常矩 L² 界。
- \(p_j+S_j=e^{-zE_g^1\sigma}W_j+R_j\) 于 \(\sigma\ge2\)，
  \(W_j\) 是零 Dirichlet、正常指数衰减 profiles 的切向多项式；
  所有所需 \((1+y)^v\partial_y^b\partial_\sigma^aR_j\) 的 L² 范数
  不超过 \(C(1+\sigma)^Pe^{-d_{2,g}\sigma}\)。
  \(W_0=\operatorname{Ai}(c_gy-a_1)/\operatorname{Ai}'(-a_1)^2\)；
  每个高阶 ground 常数取同一构造场的正截面投影加 forcing tail，
  即局部 (39)。所有常数对 \(\mathcal C\) 和全部 \(\alpha\) 一致。

无需假设 ID_J 或实际未知场已具有这套系数。

**结论。**
对每个固定 \(M>0\)，存在仅依固定族、\(M,A_0,c_b\) 与固定
cutoff profiles 的常数 \(C_M,K_M\) 和有限构造阶数，使对所有
\(B\in\mathcal C,\alpha\in S^1,K\ge K_M\)，有仅由几何与原平面
构造的光滑周期领圈散射近似 \(S_M\)，满足以下各项：

(i) 底部精确值及两个完整范数为
\[
 S_M(s,0)=-p_c(s,0),\qquad
 \|e^{N\Gamma}P_KS_M\|_2+
 \|e^{N\Gamma}[P_K,\zeta_b]S_M\|_2\le C_MK^{-M}.
\]

(ii) 令
\[
 U_c=\zeta_bs_c+\theta_Kp_c,\quad
 V_M=\zeta_bS_M+\theta_Kp_c,\quad
 w=K^{-1}\partial_\nu U,\quad
 w_M=K^{-1}\omega^{-1}\partial_tV_M|_0 .
\]
则 \(U_c,V_M\in\mathcal D_K\)，且
\[
 \|e^{N\Gamma}P_K(U_c-V_M)\|_2\le C_MK^{-M},\qquad
 \|e^{N\Gamma}(w-w_M)\|_{L^2(ds)}
       \le \frac{C_M K^{-M-2/3+A_0\Gamma_*}}{\log K}.
\]
精确差的残差为
\([P_K,\zeta_b](s_c-S_M)-\zeta_bP_KS_M\)。

(iii) 可取全局稿 (18)、(29)–(32)、(44)–(52)、(57)–(59)
所定义的有限 fields 和分区，使完整墙上公式为
\[
 \begin{split}
 w_M={}&h_I K^{-1}\omega^{-1}\partial_t(p_c+S_{\rm GO})|_0\\
 &+\sum_g h_gK^{-1}\omega^{-1}\partial_tG_g|_0
 +h_S\sum_g\beta_gK^{-1}\omega^{-1}\partial_tC_g|_0 .
 \end{split}
\]
其中 \(h_I+h_1+h_2+h_S=1\)，
\(\beta_g=\beta(\Gamma_g/A_{\rm sh})\)，
\(\beta=1\) 到 \(3/4\)、0 自 \(7/8\) 起。
令 \(u_g\) 为从 g 沿该阴影路径到观察点的 arclength；
每条保留阴影支的墙上贡献为
\[
 \varepsilon\omega^{-1}
 e^{\,iK[\alpha\cdot X(g)+u_g]
        +i\omega a_12^{-1/3}N\int_0^{u_g}\kappa^{2/3}dv}
 \sum_{j=0}^J\varepsilon^j\partial_ya_{g,j}(u_g,0).
\]
所有 \(a_{g,j}\) 是 (45)–(52) 的完整 ground/complement
递归解，\(b_{g,j}(0)=\langle\phi_g,W_j(0)\rangle\)；
其领先法向系数为
\(c(u_g)^{3/2}/[\operatorname{Ai}'(-a_1)\sqrt{c_g}]\)。
两支在作用量相等处均保留。

上述命题不声称 \(S_M\) 是完整物理外域中的精确 Sommerfeld 解；
它是完整周期领圈上的近似散射场，其所有缺陷由 (i) 计入。
既有稿件里的引用公式只是上述显式构造的命名定义，
采用工人可将它们移到命题前的 construction 中，保持同一对象。

## 8. 分类、未决事项与历史/兄弟边界

本轮没有找到新的代数符号错误，也没有找到必须增加某个
固定入射角余量、非共振条件、完整返回 theorem 或实际源全纯性条件
才能维持 (5)–(8) 的缺口。
需要继续明确的文字包括：多项式 \(V_j\) 已提出首模指数，
\(W_j(0)\) 是多项式延拓值，法向尾常数依所需有限导数列表，
以及 \(S_M\) 本身无需顶端零。这些在本文的解释与原稿精确公式相容，
属于呈现说明，不是新的估计或量词。

证据状态与剩余义务准确地是：

1. 局部 LP 的 whole-unit gate 已由 max 完成，
   2c70d48633464a58 的实际 D1/D2/(i)/D4 已核对匹配；不需重提或拆分。
   本报告 §7 保留 LP 的条件写法以明确逻辑接口，
   采用时可以用该 fact 直接解除此条件。
2. 当前完整全局候选的独立工人采用和原生核验。
   本报告的正面意见不能充当其 predecessor。
3. 固定弧实相位下界、有效作用量几何、压力范围拼接等仍按各自范围
   处理；本报告没有把它们并入 (8)，也没有推导一般唯一性。

R009/R017 的高可信历史基线继续保留。本轮按已有来源覆盖图定向复核
R009 的 ACTUAL_OVAL_COVARIANCE_002、B_003 固定根运输及各自实际 review
入口，R017 的完整原源和所有实相位范围；没有重审 R001–R017 全库，
也没有将任何新作者附录追认为旧审查的 PASS。
本构造保持原 \(\alpha\cdot X(g)\)、完整层源、全部 cutoff；
不按观察方向、权重或路径重新选择实际根或调相。

C093–C095 的正面经验在这里落实为：
局部解析构造之后，必须通过同一原平面与完整实际场的全反馈比较
来识别物理输出。全局稿 (63) 正在承担这一项，
局部形式匹配 (51) 单独不能承担它。
已有三维 local inverse、same-plane realization 和联合严格余量机制
仍是研究基线；本报告未导入其三维公式，也未重开 human-closed 物理构造。

固定物理 \(k,d\) 在 \(K=kL\) 的重标度中保持不变。
若 \(x=LY\)，则本稿 \(w(Y)=q(LY)/k\)；
紧相似族中的 \(x=aRy+v\) 仍保留
\[
 w_{aRB,K,\alpha}(aRy+v)
      =e^{iK\alpha\cdot v}w_{B,aK,R^{-1}\alpha}(y).
\]
所有入射方向的一致估计不表示已知更多入射数据。
辅助解析凸族没有取代 PROBLEM 的一般光滑连通障碍范围。

兄弟边界保持：max 负责 local whole gate；max2 负责 critical whole
adoption；max3 负责 low-Airy whole adoption；sub5 负责完整 effective-action
geometry audit；sub2 负责 actual paired-source endpoints。
本轮只完成被指定的已有全局候选全文审计，不重复这些任务。

## 9. 哈希与交付保全

| 文件 | SHA-256 |
|---|---|
| 固定 PROBLEM.md | c6422f2d2cee4ed6c6667f621736bdfe60fd5ed4e38c9047563cf60440431712 |
| 当前 expert_guidance/GUIDANCE.md | 10e52a2e5b847fe61650dfbf3d42c6bb3ea8708b38ec37727ea5242d885b0934 |
| 本次 task | d7f5b098e1d5d7629987ff71a5b20160593014918ca85f4f9276f66dcfafe1da |
| 全局 1087 行稿 | 5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5 |
| 全局完整 1316 行 report | b84143b15973c1dc39442449bf80293107861d336b306ecf703e092429de81ce |
| 冻结局部 1426 行稿 | 2f81a85d20cf36ee85641677b6f8448ad6771d666a28dd3654bae8830fd36f35 |
| 局部完整 477 行 audit | eb8b405e54f5632b7f80be9db88c23ec3d067226fac0d3add5672eead221eee5 |
| 先前照明 447 行 audit | 2a7c5efb21319304d523aa65103c2a43f76f8dd8160743299cae8077a2cca549 |
| 先前有限阴影相位 320 行报告 | da5fd637d293134a774ccba9a107e2b778fb2296fe8b0e6298b04220b4ec5ca7 |
| W20 当前局部 statement | 1d83d9028711cafb01e67ec40ea568d2285841ae062b6eec882c782d56566c84 |
| W20 当前局部 proof | 54fb12c9ebdd997e95ee8bf9b12f15b73ade0f6a2a41f4a898769b0d5101d3d0 |
| 实际 fact_get 2c70 statement 字符串（无末 LF） | 4330c378c5b65f9613bbf70d072407979422d1f5815ea6939cb2451736e968f2 |
| 实际 fact_get 2c70 proof 字符串（无末两 LF） | cc4fea072f69f9ade3b7d94289e24bfbaf17238d1b6204091bd87d0f05123ef9 |
| max 新报告 20261021T193121Z.md | 8747f5492ae731e55f28f1aa3f010997d73ebc2f9dadc44e8b7dfba3d1bc5a7b |
| native209 原始只读 JSON | 9ab87c4897639859a4830072e72173a2ef5d1f9844436c281e12ab224a3a9351 |
| GM1db 原始只读 JSON | f79ef8d080de492d20fa6bc73dfe337ce1f16f5e2ef5d7926e3eee7adea90002 |
| native2c70 原始只读 JSON | 0f94fcd7ea117eec870d030c4999a7c3c47074fbaf699a73f44f9de6a4347b01 |

以上实际使用的冻结稿及旧报告在交付前再次复核。
未重读本轮不需要的原始 MT/Laubin/ER-DGS 文献，不将此前来源审计
冒称本轮新的原文阅读；全局新步骤均按内部论证审查，
native209 的外部输入只在其已接受证明的准确范围内使用。
历史索引定向读取不冒称原历史证明全文重审。

本轮只新增本报告和本 home 的三份只读来源缓存。
没有修改旧报告、作者稿、任务、PROBLEM、GUIDANCE、GM、fact graph
或 worker-local memory；没有数学计算、新角色、派工、事实提交、
Goal/模型/账号变更或对外发布。本有界全文审计交付后停止。
