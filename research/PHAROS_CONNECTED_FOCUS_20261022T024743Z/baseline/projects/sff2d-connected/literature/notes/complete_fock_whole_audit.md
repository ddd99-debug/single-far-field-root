**U3 完整实轴 Fock 定理独立审计 — ADVICE / UNVERIFIED**

2026-10-22（Asia/Hong_Kong），sub1，同一已释放 U3 研究份额。
执行 [本轮任务](../../tasks/helper_complete_fock_whole_audit_20261022.md)。
本报告只审计指定完整单元，不行使 native gate，不产生 fact。

**结论：完整读完 743 行稿件及 257 行作者报告后，未发现主结论 A、B 或明确附加 (10) 后的 C 的承重缺口。发现一处辅助复扇区衰减表述过强，须作下面第 3 项的局部修正。**
该修正不改变实际使用的时间旋转扇区、补偿恒等式、全实轴非消失或条件性补弧结论。
这不是“全部文字原样无误”的判定，也不是 native 接受。
C1/max 仍是本轮唯一 gate；本审计未申请、使用或转移该 gate。

**1. 完整读取与逐字绑定**

已读固定 PROBLEM.md、OPERATOR.md 当前覆盖、完整当前 GUIDANCE.md、本轮 TASK，
以及 ROUTES.md 的当前 U3 完整候选/交接记录。原问题仍是预先固定 \(k,d\)、系数为一的
同一平面波、完整复远场和指定二维连通光滑几何；没有改写目标。

| 对象 | 实际读取与核验 |
| --- | --- |
| [完整稿件](../../workers/max4/drafts/U3_complete_real_Fock_nonvanishing.md) | **全部 1–743 行**；含完整照明、完整阴影、全部 §7 条件消费者及 §8 边界说明；35,800 bytes |
| [作者报告](../../worker_report/max4/20261022T010526Z.md) | **全部 257 行**，包括完整交付、来源读取限制、下游缺口和自然结束说明 |
| [作者载荷](../../workers/max4/drafts/U3_author_publication.json) | 完整解析全部字段及整个 evidence；不是只读 claim |
| GM f49a02a53515063f | 本轮 native gm_get 完整取回；author=max4，kind=proof_attempt，status=unverified，fact_id=null；时间 2026-10-22T01:05:11.081987+00:00 |
| native f5e1683a4b201c5b | 本轮 fact_get(with_proof=true)；完整陈述；承重证明 §2、§3、§4.2、§6–§9，逐项核对 C1–C11/G1–G4；不是宣称重新核查所有上游定理 |
| native 209e370a8eed8fc1 | 本轮 fact_get(with_proof=true)；完整陈述；承重证明 §3、§4、§7、§8，核对周期两端域、法向 L2 迹和精确作用量权损失 |
| 先前 461 行规范函数报告 | 读取 1–145、200–461 行及当前路线前沿；其余阴影推导已在本次 743 行稿件中完整独立审计，不作为前驱 |
| 数学进展评估技能 | 已读并用于最后的分级；本任务明确禁止新增 actor，未另开评估助手 |

文件 SHA256：

- 743 行稿：`4ef17898de7f11edce859406d77c68831b554b457c3d61e67381242aed5b5aa1`。
- 作者载荷：`ecce27d64850b88240018e1e6d1b6fd287bd3abb548a328218583492448085d7`。
- 257 行报告：`6386d100f186ccd0dfd56b385ac49cd4abc6988a3f890c140cb58fc6bf37cdae`。
- 先前部分结果：`a1086a13fb5585fa84c6f929b20ee0f929415dcaaf1b991d7fe00f656359bd9b`。

逐字比较结果：载荷的 kind、claim、evidence、verifiable、links 均与 fresh GM 相同。
再解析 evidence，其 author_notice 为 689 字符，statement 为 6,665 字符，proof 为
28,446 字符，三者依此顺序直接连接，**恰等于整个稿件**；未 trim、替换换行或做其他
规范化。故正文、完整声明、证明、作者未验收告示与 GM 之间没有错版或缺段。
比较记录在 [binding ledger](../../subagents/sub1/reading_inputs/fock_exact_binding_ledger.json)，
完整 GM 回读及两项 native 声明/证明保存于同一 reading_inputs 目录。
这里的精确绑定证明“审的是同一份文字”，不证明其数学正确性。

**2. 精确结论和证据边界**

规范对象是正文 (1) 的原始 Dirichlet 总场：
\[
 \omega=e^{i\pi/3},\qquad \gamma=-i\omega=e^{-i\pi/6},\qquad
 F=\omega^{-1}\partial_yG_0(\,\cdot\,,0).
\]
其 Fourier 逆变换没有 \(1/(2\pi)\)，正变换有该因子。审计支持的确切字典为
\[
 F(x)=\frac{-i\omega}{2\pi}e^{-ix^3/3}\Psi(-x)
     =\omega^{-1}H(\gamma x).
\]
以 \(a_n>0\) 表示 Ai 的负零点模，\(D_n=\operatorname{Ai}'(-a_n)\)，
\(\nu_0=-\operatorname{Ai}'(0)/\operatorname{Ai}(0)>0\)，新机制给出整个函数恒等式
\[
 e^{s^3/3}H(-s)
 =s+\nu_0+\int_0^\infty\Theta(t)
       [1-e^{-s^2t-st^2-t^3/3}]\,dt,\qquad
 \Theta(t)=\sum_{n\ge1}e^{-a_nt}.
\]
这是对所有复 \(s\) 的恒等式；其正实部论证仅在 \(|\arg s|\le\pi/4\) 内使用。
因而照明侧的明确结论是
\[
 \Re\{\omega e^{ix^3/3}F(x)\}\ge\nu_0+\frac{\sqrt3}{2}|x|
 \quad(x\le0),
\]
并有线性上下界与带实际余项的 \(F(x)=e^{-ix^3/3}(2ix+O(|x|^{-2}))\)。

阴影侧用完整留数和 Abel 圆盘给出正文 (7) 的 \(c_\star,C_\star\) 双边指数界，
包括 \(x=0\)。两个半轴合在一起排除所有实零；未使用数值根表、有限采样或 PF∞ 旋转。

条件 C 是一个固定合法参考体
\(h(\phi)=1+\eta\sin3\phi,\ 0<\eta<1/8\)
以及固定阴影弧 \(J\) 的陈述，且 **明确假设**
\[
 \|e^{N\Gamma_B}(w_K-w_M)\|_{L^\infty(\partial B)}
       =o(K^{-1/3}),\qquad N=K^{1/3}.
\]
它在同一尺度区间一致成立时，得到 \(\partial B\setminus\operatorname{int}J\)
上的 \(cK^{-1/3}\) 加权余量。没有去掉该假设，没有在 \(J\) 内推出零点度或完整绕数，
也没有把这一固定严格凸类的辅助结论升级为一般原题唯一性。

**3. 一处明确、但不承重的修正：复扇区大时间速率**

稿件 **279–280 行**先写实 \(t\ge1\) 的
\(C e^{-a_1t/2}\)，随后称任意右半平面固定闭扇区均可直接把 \(t\) 换成 \(|v|\)，
只改变前置常数 \(C\)。按字面理解，这个固定指数率并不成立。

例如固定 \(\theta_0\in(\pi/3,\pi/2)\)，令 \(v=Re^{i\theta_0}\)。完整谱和有
\[
 B_0(v)=\frac{e^{-a_1v}}{a_1}
 \left(1+O(e^{-(a_2-a_1)R\cos\theta_0})\right).
\]
故其模衰减率是 \(a_1\cos\theta_0<a_1/2\)，不可能只改变 \(C\) 后得到
\(C e^{-a_1R/2}\)。这是一处局部表述错误，不应在最终版本原样保留。

可准确改为：对每个 \(\Sigma_{\theta_0}=\{|\arg v|\le\theta_0<\pi/2\}\)，
小时间估计为
\[
 |B_0(v)|\le C_{\theta_0}|v|^{-1/2},\qquad
 |\Theta(v)|\le C_{\theta_0}|v|^{-3/2};
\]
大时间估计为
\[
 |B_0(v)|+|\Theta(v)|\le C_{\theta_0}e^{-c_{\theta_0}|v|}
 \quad(|v|\ge1),\qquad c_{\theta_0}>0.
\]
例如可取 \(c_{\theta_0}=a_1\cos\theta_0/2\)。
这直接来自完整和的绝对值界及 \(\Re v\ge |v|\cos\theta_0\)。

正文唯一时间旋转只在 \(-\pi/6\le\arg v\le0\) 上进行，那里有固定正指数率，
足以原样支付大弧。所有复 \(s\) 的延拓随后在 **正实时间** 上以紧集支配完成，
不依赖错误的宽扇区统一指数率。因此它不留下 A/B/C 的承重缺口。
建议在同一完整单元的正式采用版本中直接改正该句，不拆成另一个事实。

**4. Fourier、Wronskian 与出射轮廓**

独立检查正文 167–218 行，未发现常数或方向错误。
\(A(q)=\operatorname{Ai}(q)\) 与 \(B(q)=\operatorname{Ai}(\omega^2q)\)
都满足 \(v''=qv\)，初值给出
\[
 A'B-AB'=A(0)A'(0)(1-\omega^2)=\frac{i\omega}{2\pi}.
\]
入射法向项是 \(ixf\)，分布积分分部把它写成 \(-\int e^{iqx}A'\)；
散射法向项利用 \(\omega^{-1}=-\omega^2\) 正好是
\(+\int e^{iqx}AB'/B\)。先合并后才得到 \(-i\omega/(2\pi B)\)。
若分别旋转原来的两个项，不能使用这里的倒数 Airy 衰减；稿件没有这样做。

倒数的极点是 \(q=\omega a_n\)，位于 \(\arg q=\pi/3\)。
负实端向 \(\arg q=\pi-\theta\) 旋转不跨极点；正实端和旋转后的负端均有
\(\exp(-c|q|^{3/2})\) 衰减。Gaussian 正则在连接扇区满足
\(\Re q^2\ge |q|^2/2\)，可先固定正则参数做变形，再在最终轮廓支配取极限。
分布积分分部并不要求两个未经抵消的项各自绝对收敛。

再以 \(\zeta=\omega^2q\) 变元，起终射线分别为
\(-\pi/3-\theta\) 和 \(2\pi/3\)，可分别转到 \(-\pi/2,\pi/2\)，不跨负实零点。
Jacobian 与指数恰给
\[
 \frac{-i\omega}{2\pi}\omega^{-2}
     =\frac{\omega^{-1}}{2\pi i},\qquad i\omega^{-2}=\gamma.
\]
虚轴方向向上，故 \(H\) 的符号正确。沿虚轴的超线性指数衰减支配任意紧 \(z\)-集
及任意固定阶导数，因此其整函数性有实际积分依据。

DGS07 原 PDF 的 p.494 定义页和 p.495 Fig.2 已图像核读。
轮廓方向、(5.3) 的分母和三次相位与此字典一致；DGS 的照明变量是 \(\tau=-x>0\)。
其渐近式中的未指定非零系数未被拿来代替这里推导的精确系数。
Hewett 的 caret 含 \(1/\operatorname{Ai}^2\)，不是这里的 \(H\)。

**5. Dirichlet 谱、非零边界 lift 和完整法向迹**

正文 220–283 行的算子域与边界处理正确。
\(L=-\partial_y^2+y\) 的 Dirichlet 实现为正自伴、紧预解式：
形式控制给尾部 \(L^2\) 小量，有限区间 Rellich 给紧性。
正常衰减的本征解是 Ai 的平移，其完整本征值为 \(a_n\)，不是选取有限低模。

由 Airy 能量恒等式得到
\[
 \phi_n=\operatorname{Ai}(y-a_n)/D_n,\quad
 \|\phi_n\|_2=1,\quad \phi_n'(0)=1,\quad
 \sup_{y\ge0}|\phi_n'(y)|\le1.
\]
最后一式在 \(0\le y\le a_n\) 用
\(E(t)=f_*'(t)^2+t f_*(t)^2,\ E'=f_*^2\)，在 \(y\ge a_n\)
用正半轴 Ai' 的单调模。它是实 Airy 解的估计，不是给 \(F\) 强加 Sturm 方程。

\(\rho_0=\operatorname{Ai}(y)/\operatorname{Ai}(0)\) 的边界值为一，确实不在
Dirichlet 域。Green 公式的零端边界项是
\(a_n\langle\phi_n,\rho_0\rangle=\phi_n'(0)\rho_0(0)=1\)；
既没有丢边界项，也没有错误地令 \(L\rho_0=0\) 作为该自伴算子的域内等式。
因此
\[
 B_0(v)=\partial_y(e^{-vL}\rho_0)(0)
       =\sum_n e^{-a_nv}/a_n,\qquad B_0'=-\Theta .
\]

相邻零点的 Duhamel 比较给 \(a_n\ge[\pi(n-1)]^{2/3}\)，足以推出
\(B_0(t)=O(t^{-1/2})\)、\(\Theta(t)=O(t^{-3/2})\)。
在任意 \(\Re v\ge r>0\)，法向导数和对所有 \(y\ge0\) 一致收敛。
此外
\(|\partial_y e^{-vL}\rho_0(y)|\le B_0(\Re v)\)；
这是真正供时间积分换序和边界微分使用的完整谱界。
第 3 项的指数率修正之外，这部分没有发现承重问题。

**6. 原始场识别、时间旋转与补偿恒等式**

正文 285–368 行的关键是先识别原始散射场，再旋转标量时间积分。
\[
 S(x)=-f(x)\rho_0+\int_0^\infty e^{-\gamma tL}f'(x-t)\rho_0\,dt
\]
在 \(L^2_y\) 中收敛；其法向导数由
\(B_0(\Re\gamma t)\) 乘一个 \(t\) 的二次增长项支配。
零端 \(t^{-1/2}\) 可积，大时间有指数衰减。积分部分边界值为零，也可直接由
\(|e^{-\gamma tL}\rho_0(y)|\le yB_0(\Re\gamma t)\) 得到。
入射场在照明侧复法向上会增长，稿件没有把完整入射项误放入这个 \(L^2_y\) 域。

作为 \(L^2_y\)-值 tempered 分布取 Fourier 变换，确实得到
\[
 \widehat S=-\operatorname{Ai}(q)
 [\rho_0-iq(\gamma L+iq)^{-1}\rho_0].
\]
括号内函数壁值一，满足微分表达式
\((L+\omega^2q)v=0\)，在正常无穷处衰减；其唯一解就是
\(\operatorname{Ai}(y+\omega^2q)/\operatorname{Ai}(\omega^2q)\)。
所以这是 (1) 的同一个原单位平面 Fourier 场，没有换成另一个 Poisson 选择器。

完整法向项给
\[
 H(z)=(-z+\nu_0)p(z)+\int_{\gamma\mathbb R_+}B_0(v)p'(z-v)\,dv,
 \quad p(z)=e^{z^3/3}.
\]
入射项 \(i\omega x p=-zp\)；\(f'\) 的 \(\gamma\) 与时间 Jacobian 抵消。
核对后没有剩余 \(\gamma\) 或 \(2\pi\) 因子。

在照明射线 \(s=\gamma r,\ r\ge0\)，整个连接扇区上的 \(s+v\) 都在
\([-\pi/6,0]\)，故 \(\Re(s+v)^3\ge0\)。
包括三次指数实部等于零的边界射线在内，均有
\(|p'(-s-v)|\le(r+|v|)^2\)。
因此大弧是 \(O(R(r+R)^2e^{-cR})\)，小弧是
\(O(\delta^{1/2}(r+\delta)^2)\)；两者都消失。
论证不是只检查射线内部，也不是把阴影留数级数越界使用。

分部积分必须取
\(Q_0(t)=p(-s-t)-p(-s)\)。
零端 \(B_0Q_0=O(t^{1/2})\)，无穷端趋零，且 \(B_0'=-\Theta\)，所以正确符号为
\(\int\Theta(t)[p(-s)-p(-s-t)]dt\)。
对紧复 \(s\)-集，括号在零端为 \(O(t)\)，无穷端由 \(-t^3/3+O(t^2+t)\) 支配。
故整个补偿积分全纯，恒等定理从照明射线延拓至所有复 \(s\) 合法。
没有把 \(\int\Theta\) 两个发散部分分别定义。

在所需扇区，
\(\Re Q\ge t^3/3\)，因而
\(\Re(1-e^{-Q})\ge1-e^{-t^3/3}>0\)。
正文用 \(s=2i,t=1/2\) 反检验更宽的正性断言，计算
\(1-e^{47/24}\cos(1/2)<0\) 正确。
它限制的是该核的逐点正性范围，不是对整个 \(H\) 在其他射线的零点结论。

**7. 照明上界与接缝所需渐近**

线性上界使用 \(|1-e^{-Q}|\le\min(|Q|,2)\)，在 \(t=r^{-2}\) 分开积分，
两部分均为 \(O(r)\)。紧 \(r\) 用原收敛积分即可，无隐藏有限区间。

另一个边界 lift/预解式计算给
\[
 -\frac{\operatorname{Ai}'(\lambda)}{\operatorname{Ai}(\lambda)}
 =\nu_0+\int_0^\infty\Theta(t)(1-e^{-\lambda t})dt,\quad\Re\lambda>0.
\]
这里的和为 \(\sum 1/[a_n(a_n+\lambda)]\)，绝对收敛。
取 \(\lambda=s^2,\ s=\gamma r\)，剩余积分用
\(t^{-3/2}e^{-r^2t/2}(rt^2+t^3/3)\) 支配，得到
\(O(r^{-2})+O(r^{-5})\)。
Ai/Ai' 扇区展开在 \(\arg(s^2)=-\pi/3\) 可用，且平方根主支为 \(s\)。
由此得到准确的 \(2ix\) 首项和 \(O(|x|^{-2})\) 余项。
这足够支持接缝复相位比较，不是只引用未控制余项的形式渐近。

**8. 完整阴影证明**

已完整检查正文 408–518 行，未发现承重缺口。
矩形闭合的顶底边使用 \(\arg\zeta\in[\pi/2,3\pi/4]\) 及其负区间，倒数有
\(\exp(-cR^{3/2})\) 衰减，压过紧 \(z\)-集的线性指数。
左边选相位中点 \(2R^{3/2}/3+\pi/4=\pi/2+j\pi\)；
小 \(|v|\le R^{-1/2}\) 区的正弦远离零，大区用
\(|\Im\Phi(R-iv)|\ge\sqrt R|v|\)。
统一误差可吸收，整个左边积分为
\(O_z(R^{-1/4}e^{-R\Re z})\)，仅在 \(\Re z>0\) 使用。
正向闭合给完整和
\(H(z)=\sum e^{-a_nz}/D_n\)，留数分母是 \(D_n\)，不是 \(D_n^2\)。

实 Airy 能量给 \(D_n\) 从正开始交错且 \(|D_n|\) 严格递增。
Prüfer 变量 \(\xi=2t^{3/2}/3,\ v=t^{1/4}\operatorname{Ai}(-t)\)
满足 \(v''+(1+5/(36\xi^2))v=0\)；
角度从零开始，导数 \(1+5\sin^2\theta/(36\xi^2)\)，所以第二零点满足
\(a_2^{3/2}<3\pi\)。Duhamel 在前两零点间给
\[
 D_2^2/D_1^2-1\ge\pi/(2a_2^{3/2})>1/6,
 \qquad b_2/b_1<\sqrt{6/7}.
\]
这些比较只作用于实 Airy 解，不作用于复电流 \(F\)。

对完整交错阶梯和 \(A_0\)，
\(b_1-b_2\le A_0(u)\le b_1\)；
Abel 积分给以 \(b_1-b_2/2\) 为中心、半径
\((b_2/2)|z|/\Re z\) 的圆盘。
在 \(|\arg z|\le\pi/6\) 上得到正文的严格正实部和上界。
常数 \(c_\star>0\) 恰由 \(48<49\) 保证，没有浮点根界。
端点用已经证明的整函数连续性，未在 \(\Re z<0\) 对留数逐项延拓。

**9. 条件消费者：几何、归一化和固定阶**

\(\rho=h+h''=1-8\eta\sin3\phi>0\) 保证固定参考边界为严格凸解析 Jordan 曲线；
其内部和完整外域连通，正比例缩放保持原题几何。
\(D_K=(K/k)B\) 的物理法向导数满足
\(q_{D_K}((K/k)X)=k w_K(X)\)，归一化正确。

两切点都以向阴影的 \(u\) 取向，均有 \(X_g'(0)=d\)。
在 native f5 的旧变量 \(y_{\rm old}=t/\epsilon^2\) 中，
\(y=c_g y_{\rm old},\ x=c_g^2\sigma/2\)，
\(c_g^3=2\kappa_g(0)\)，得到恰为
\[
 w_{g,0}=\epsilon c_g E_g F(c_g^2\sigma/2),\qquad
 E_g=e^{iK(d\cdot g+u)}.
\]
两个原始载波均保留，没有重新校准相对相位。

有限阶次序是先精度/储备，再 \(D\)，再完整局部和传输阶 \(J_0\)，
再覆盖全部壁导数和 Taylor 余项的有限指数 \(P\)，随后选
\(\delta<1/8,\ \delta P<1\)，最后 GO 阶与正常 cutoff。
正文与 f5 §9 的无循环次序兼容。
\(P\) 必须包括正常导数及精确入射 Taylor 余项；稿件已允许如此增大。
无需同一个 \(\delta\) 对所有无穷阶通用。

**10. 所有区域及接缝的实际比较**

下表始终使用 native f5 的 **一个完整** \(w_M\)，不是重新拼一个未验收近似。

| 区域 | 完整项控制与复场余量 |
| --- | --- |
| 照明 glancing 核心 \(-5\epsilon^{-\delta}\le\sigma\le0\) | 首项至少 \(c\epsilon(1+|\sigma|)\)；所有有限高阶正常电流的相对量至多 \(C\epsilon^{1-\delta P}\to0\)。精确入射 Taylor 余项同阶支付；底部 lift 的壁正常导数为零。 |
| 阴影紧核心 \(0\le\sigma\le2\) | 全部 \(F\) 的严格下界；有限高阶项由局部光滑性给 \(o(\epsilon)\)，该处权有界。 |
| 阴影增长核心 \(2\le\sigma\le2D\log K\) | f5 LP 的完整 \(G_j=e^{-\gamma a_1c_g^2\sigma/2}W_j+R_j\)，保留所有固定正常导数/矩；\(R_j\) 有真实第二谱隙。\(e^{N\Gamma_B}=e^{d_{1,g}\sigma+O(\epsilon\sigma^2)}\)，高阶电流总量为 \(O(\epsilon^2(1+\log K)^P)=o(\epsilon)\)，另含已支付的入射 Taylor 余项。 |
| 照明接缝 \(u\asymp-\rho_K\) | 两侧是同一 \(2i(d\cdot\nu)e^{iKd\cdot X}\) 加小相对误差，故混合后有 \(c\rho_K\) 余量。 |
| 阴影接缝 \(D\log K\le\sigma\le2D\log K\) | 全 Fock 与有限传输为同一个原始 launch 分支乘 \(1+o(1)\)，加权余量 \(c\epsilon\)；完整正常补谱已控制。 |
| 其余照明 | GO 首项模为 \(2|d\cdot\nu|\)，修正一致较小；最弱处仍至少 \(c\rho_K\ge c\epsilon\)。 |
| 其余阴影、\(J\) 之外 | 唯一短作用量支首系数有正下界，完整长支相对它至多 \(Ce^{-N\Delta_J}\)，因此加权余量 \(c\epsilon\)。 |

阴影 \(R_j\) 的壁正常导数确由完整正常估计得到：
对 \(h=\partial_yR_j\) 用半线迹式
\(|h(0)|^2\le2\|h\|_2\|h'\|_2\)，f5 的固定阶正常导数足够。
没有从单纯 bulk \(L^2\) 无导数控制直接得到点值。

照明接缝的相位检查独立给出
\[
 d\cdot\nu=\kappa_g(0)u+O(u^2),\quad
 K(d\cdot X_g-d\cdot g-u)=-x^3/3+O(\epsilon\sigma^4).
\]
正文 (6) 的首项因此恰为 \(2i\kappa_g(0)u E_ge^{-ix^3/3}\)。
相位差 \(O(\epsilon^{1-4\delta})\to0\)，曲率相对差 \(O(\rho_K)\to0\)，
Fock 渐近相对差 \(O(|\sigma|^{-3})\to0\)。
GO 的相对修正为 \((K|d\cdot\nu|^3)^{-1}=O(K^{-\delta})\)。
所以 cutoff 组合保持同一个复首项，绝不是由“两者模都非零”推出。

阴影接缝首正常系数由 f5 C6 精确给出
\(c(u)^{3/2}/(D_1\sqrt{c_g})\)，趋于 \(c_g/D_1\)。
冻结/实际相位差 \(O(\epsilon\sigma^2)\)，系数差 \(O(\epsilon\sigma)\)，
完整谱补项相对量
\(O((1+\sigma)^Pe^{-(d_2-d_1)\sigma})\) 均趋零。
所有高阶 launch 来自 f5 C1–C5 的同一选择器，不是任意拟合常数。

固定阴影补弧上，精确分支为正文 (32)，
\(\lambda=\sqrt3 a_1/2^{4/3}\)、\(\mu=a_1/2^{4/3}\) 均核对无误。
\(\Gamma_1+\Gamma_2=A_{\rm sh}\)，定向差的导数模为 \(2\lambda\kappa^{2/3}>0\)；
故只有一个 tie，且它严格位于 \(J\) 内时，补弧有固定 \(\Delta_J>0\)。
短支 terminal cutoff 恒为一；长支的保留或删除均有实际作用量差支付。
在 tie 处两支都保留，但这里没有声称其和非零。

**11. 完整返回、两个取向及第一未付箭头**

真实比较身份确为
\[
 e_K=U_c-V_M=\zeta_b(s_c-S_M),\qquad
 P_Ke_K=[P_K,\zeta_b](s_c-S_M)-\zeta_bP_KS_M.
\]
它在 \(b_K=c_bA_0\log K/N\) 的周期双端零迹域中使用，算子、正常方向和完整散射层
与 native f5 G2、209 R 一致。f5 的正常 cutoff、精确入射 forcing 抵消、所有接缝、
terminal cutoff 和实际完整返回都仍在这个身份及误差中。
有限两支本身不是声称“真实场没有绕行”；所有真实绕行属于这个全局精确差。

native f5/209 给出的相应电流误差是
\(C_M K^{-M-2/3+A_0\Gamma_*}/\log K\) 的 **L2** 界。
本稿没有从它直接推出 (10)，也没有用 U2 的 e92562aa3feda679 当作事实。
在 (10) 已另行成立时，三角不等式才把第 10 项完整 \(w_M\) 余量转给实际 \(w_K\)。

两个局部向阴影坐标相对固定全壁方向相反；一般的后续度数必须带上这个取向。
本体在 \(\phi=\pm\pi/2\) 处 \(\rho_\phi=-24\eta\cos3\phi=0\)，故两处
\(\kappa'_g=0\)。本稿没有假设这一一阶修正提供横向解开，
没有用 \(C^0\) 边界度替代 \(C^1\) 简单零点条件。

第一未付接口分清为：

1. **证据层**：当前整单元仍待合法的整体采用/native 审核；本审计只给建议。
2. **Part C 的实际源前提**：同一个 \(w_M\)、同一个精确权及尺度区间上的加权点态
   \(o(K^{-1/3})\)。这是 U2 独立份额正在研究的接口，本轮未重做。
3. **其后的全壁消费者**：\(J\) 内实际度、尺度端点全壁非零及取向一致的绕数拼接；
   此定理不包含这些结论，也不包含原题障碍对构造或一般唯一性。

R016/R017 的完整孤立 rank-two 核、两项完整源非零及相应绕数前件保持原范围；
native64 的改动入射不是原平面，native a1c 的 W 结论未重开。
C093–C095 的实际完整源与联合反馈/度数纪律体现在保留上述全源身份，
没有导入三维公式或重证整个历史库。

**12. 承重 primary 来源核读**

本次仅在公开 primary 来源核验公式与版本，没有向外发送稿件。

| 来源 | 本轮实际读取与用途 |
| --- | --- |
| [DGS07 正式 DOI](https://doi.org/10.1007/s00211-007-0071-4) | 本地正式 PDF/TXT Thm.5.1、(5.3)、Rem.5.2；p.494–495 两张图像，含 Fig.2。只用于精确定义和轮廓；不是现成的全实轴无零定理。 |
| [Hewett 1404.6370v2](https://arxiv.org/abs/1404.6370v2) | §2.1、完整 §2.3、Appendix B 全部公式至 (45)，特别是 Fourier (44)、Wronskian 和两类轮廓的区别。 |
| [Balabdaoui–Wellner 1203.0828v2](https://arxiv.org/abs/1203.0828v2) | (1.4)、Prop.2.2 及完整证明；其 PF∞ 是实变量陈述，本次不把 §3 或整篇称为已重审，也不把它作为新复扇区结论的前提。 |
| [Groeneboom–Lalley–Temme 1305.6053v2](https://arxiv.org/abs/1305.6053v2) | Thm.1.1、Lemma2.2 的陈述和所列证明；另完整读 §5 Appendix A 的 Thm.1.1 证明。未审完整 §6 Appendix B 或整篇；这些概率公式不作本单元前提。作者原报告仅承诺首 300 提取行的有限读取，不能扩大成作者已读完整证明。 |
| [DLMF 9.2](https://dlmf.nist.gov/9.2)、[9.7](https://dlmf.nist.gov/9.7)、[9.9(i)](https://dlmf.nist.gov/9.9#i) | 当前 Version 1.2.8（2026-09-15）：9.2.1/3/4，9.7.5/6/9 及扇区范围，Ai 零点位置。页面实际公式已读；TeX 编码端点被浏览器拒绝，不把它计为读取。 |

arXiv 版本页本轮确认三篇均以 v2 为当前列出的最后版本：
Hewett 2015-01-22，Balabdaoui–Wellner 2014-02-05，GLT 2013-12-17。
DLMF 的指数展开在 \(|\arg z|\le\pi-\delta\)，振荡展开在更大于所需
\(|\arg w|\le\pi/4\) 的扇区有效；本文所有调用都有严格角度余量。
所需 \(O(R^{-3/2}e^{|\Im\Phi|})\) 振荡误差由该双项展开直接得到。
没有把主值支与别的支混用。

四份 PDF 的 SHA256 均重新核对，分别为：

- DGS07：`f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599`。
- Hewett v2：`f4a18d8ac2d0eefbb9568b10369c0e93365c2fbc6d28d6537774863ecbc220d5`。
- Balabdaoui–Wellner v2：`6829994ec90bf7c6e9da044e9bf28325bcde24196b78344f3f735cac8fabe59d`。
- GLT v2：`2d6874424998d6239fa3364e7d3b52eaf202d0fab8f40a7fbb375793eb7975a3`。

GLT 提供机制线索；本稿的复时间旋转、非零边界 lift 迹和补偿热迹等式已在自身证明中
支付，不能说 GLT Thm.1.1 已经替它证明了这些复解析步骤。
本审计也没有对该恒等式作“文献首次发现”的优先权判断。

**13. 进展等级与自然交付**

按 [assessing-genuine-mathematical-progress 技能](/home/ddd/src/Pharos/agents/skills/main/math/assessing-genuine-mathematical-progress/SKILL.md)，
本 U 路线本轮评为 **modest but real progress（有限而真实的进展，当前为 AUTHOR/ADVICE）**。
其证据是：此前完整阴影及照明尾部之间仍有固定有限照明区间；
现在一个有相位控制的完整热迹机制直接给全照明射线严格下界，
并与全部阴影尾、物理接缝的同一规范吻合。
它跨过具体关键引理的旧阻碍，远强于改写条件、增加采样或局部例子。

若单独评价“完整规范实轴非消失”这个有界子问题，则是
**substantial reduction at AUTHOR level**：旧的有限区间缺口已经由解析机制消除，
本次也未发现其承重缺口。这个局部评语不能替代整个唯一性路线的评级。
截至本审计没有新增 native fact；真实加权点态转移、\(J\) 的度与原题全局机制
没有因本候选自动闭合。

具体采用建议仅是：在同一个完整 743 行单元中修正第 3 项扇区速率句，
随后由 main 在合法释放的唯一 gate 中安排整体审核；
不拆出常数/恒等式小片段，不重开 U1 外领审计，不重复 U2 的独立物理转移工作。
这不是新的 gate 授权。

本轮没有数学计算脚本、数值测试或符号计算；逐字绑定/文件哈希属于文档核验。
没有 fact_submit、worker dispatch、helper/actor 创建、共享存储手改、其他项目访问、
worker 私有记忆读取、模型/账户/Goal 操作或向外消息/发布。
写入仅为本报告及 sub1 自己的读取/绑定记录。该有界审计自然结束。

