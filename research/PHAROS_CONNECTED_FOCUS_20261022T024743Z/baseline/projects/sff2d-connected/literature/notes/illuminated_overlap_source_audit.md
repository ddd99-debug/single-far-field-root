# 扩大照明重叠区：来源、法向范围与量词审计

sub4，2026-10-21 UTC。任务：
[helper_illuminated_overlap_source_audit_20261021.md](../../tasks/helper_illuminated_overlap_source_audit_20261021.md)。
**ADVISORY / CONDITIONAL；不是工人证明、独立验收或 accepted plan。**
保留此前全部报告；不重证相位消费者，不审局部稿 §9。

**结论：这个接缝有有限、可检查且量词不循环的实现合同。**
局部稿的整个实轴有限 Poisson 系数界若成立，足以允许照明侧扩大到
\(\rho=K^{-(1-\delta)/3}\)，无须先知道其增长指数随阶数的统一增长律。
反射场还须由原平面负载在解析非特征域内直接构造；它不是局部系数界的自动推论。
本轮读取时，新全局稿 §§3–5 已写出这项内部构造及两构造场的比较。
在本次来源／尺度审查范围内，未发现它还须调用一个未知实际电流的全纯延拓定理。
这不验收 LP，不验收全局稿其余输运、两路径或周期装配。

有一个明确的尺度限制，不能略写：**常规近切点反射构造所控制的
法向域是 \(t\lesssim a^2\)，其中 \(a=-\alpha\cdot\nu\asymp\rho\)，
而不是仅仅 \(t\ll a\)。** 本任务的完整领圈 \(b\asymp K^{-1/3}\log K\)
不在这个已证明的域内。新稿使用
\(h=H K^{-2/3}(\log K)^{2/3}\) 的薄层、支付其截断残差，再在原来的
完整 \((0,b)\) 域上比较，正好解决这一问题。不能把这个必要步骤删掉。

## 1. 本轮对象与证据边界

实际读取 GM `e2e5beb4462336c5`：作者 max3，2026-10-21 18:59:41 UTC，
类型 plan，`verifiable=false`、`status=open`、`fact_id=null`。
它提出扩大照明重叠区，并以负距离权比较两个构造场。
这是计划，未由其 GM 状态推出数学成立。

读取的两个作者稿为：

- 冻结的 [W_local_plane_poisson_selector.md](../../workers/max3/drafts/W_local_plane_poisson_selector.md)，1426 行。
  本件只使用其 §§2、3、5、7 的构造接口与范围；§9 的实际源识别不作前提。
- 新的 [W_global_actual_source_residual.md](../../workers/max3/drafts/W_global_actual_source_residual.md)，
  初读 1072 行，作者在本轮期间更新至 1087 行。新增的显式 \(C_D\) 与壁面符号校验已补读。
  其 §§3–5、§8 和参数账本是本轮具体审查对象；未作全稿验收。

辅助几何固定为 native `209e370a8eed8fc1` 的**有限解析正曲率严格凸参考体的紧相似族**，
入射方向取全部 \(S^1\)。这是辅助 W 构造的范围；固定 PROBLEM 的一般光滑连通障碍
量词没有变成解析凸障碍量词。这里 \(K=kL\) 是重标度频率；不改变原物理 \(k,d\)，
不增加入射或数据。

沿用 \(N=K^{1/3}\)、\(\omega=e^{i\pi/3}\)、
\(\lambda=\sqrt3\,a_1/2^{4/3}\)，其中 \(\operatorname{Ai}(-a_1)=0\) 是第一 Airy 零点。
\(\Gamma\) 在照明侧为零，在阴影侧是两个实际曲率积分
\(\lambda\int\kappa^{2/3}ds\) 的较小者；\(\Gamma_*\) 是 209 中固定的共同上界。

本轮 native `fact_get` 重新读取 209 的完整陈述及下文使用的证明段。
其陈述支付原精确作用量权下的全周期、双端零 Dirichlet 误差映射
\[
 \|e^{N\Gamma}K^{-1}\omega^{-1}\partial_t e|_0\|_2
 \le {C K^{A_0\Gamma_*-2/3}\over\log K}
                  \|e^{N\Gamma}P_Ke\|_2.                 \tag{1}
\]
它不构造 Poisson 或反射场，也不直接陈述任意负距离权定理。
本件 §5 会区分“使用 (1)”与“复用其证明中的一般权能量计算”。

## 2. 扩大局部系数的范围：需要的是哪个有限界

写 \(\varepsilon=N^{-1}=K^{-1/3}\)、\(\sigma=u/\varepsilon\)、
\(y=t/\varepsilon^2\)，\(u<0\) 为照明侧。新稿的扩大区域是
\(-5\rho<u<0\)，所以 \(|\sigma|\le5\varepsilon^{-\delta}\)。
局部稿 (35) 的条件输入为：对每个预先固定的有限阶数及导数列表，
\[
 |\partial_\sigma^a\partial_y^b S_j|
 \le C(1+|\sigma|)^P e^{-c_Jy^{3/2}}\quad(y\ge1),          \tag{2}
\]
并有 \(0\le y\le1\) 的多项式界以及所需固定法向矩的 L² 界。
它对整个实 \(\sigma\) 轴成立，常数不依赖后来选的截断宽度。
这正是新全局稿 LP(2) 的内容；仍为待验收的局部输入。

仅有旧局部定理在 \(|\sigma|\le D\log K\) 上的最终余项，不能作此扩大。
这里可用的是更早的**显式构造系数** (2)，不是把一个真实场的局部余项换域。
也不需要将未知实际电流或 ER/DGS 的余项延拓到复法向。

精确算子满足
\(P_K(E_gv)=E_g\varepsilon^{-4}\mathcal L_\varepsilon v\)，其中
\(E_g=e^{iK[\alpha\cdot X(g)+u]}\)，\(A_\varepsilon=1+\omega\varepsilon^2\kappa(\varepsilon\sigma)y\)。
\(\mathcal L_\varepsilon\) 必须是局部 (20)／新稿 (9) 的全部表达式，
包括曲率导数和第二切向导数。
\(\varepsilon^{-2}(A_\varepsilon^{-2}-1)\) 在 \(\varepsilon=0\) 的奇性可消，
因此精确系数的有限 Taylor 余项仍是 \(\varepsilon^{J+1}\) 乘有限多项式因子；
不能先把度量冻结，再声称已有精确残差。

本轮范围检查所需记录是：一个固定 \(P_J<\infty\)，共同覆盖
所有保留系数、算子余项、接缝所需的一阶物理导数和壁面 lift 的二阶切向导数。
\(y\le2H(\log K)^{2/3}\) 上的法向多项式只给固定对数幂；
\(|\sigma|^P\) 至多损失 \(K^{\delta P/3}\)。
有限指数不必取最优，也不必有对所有 J 的增长公式。

壁面负载须精确修正。新稿取
\[
 g_J=p_c(u,0)-E_g\sum_{j=0}^J\varepsilon^jf_j(\sigma),\qquad
 B_J=\rho_b(Kt)g_J,
\]
\[
 S_g=E_g\chi_n(y/Y_K)\sum_{j=0}^J\varepsilon^jS_j-B_J,
 \qquad Y_K=H(\log K)^{2/3}.                              \tag{3}
\]
于是 \(S_g|_0=-p_c|_0\)，lift 的底部法向导数为零。
lift 消费者必须保留
\[
 \|P_KB_J\|_2\le C\{K^{3/2}\|g_J\|_2+
       K^{-1/2}(\|\partial_ug_J\|_2+\|\partial_u^2g_J\|_2)\}. \tag{4}
\]
这里切向导数包含 K 载波；不能只计算慢变量导数。
固定 \(a\le2\) 的 \(K^{-a}\partial_u^ag_J\) 具有
\(\varepsilon^{J+1}(1+|\sigma|)^{P_J}\) 型界即可支付 (4)。

壁面平面指数在实 \(\varepsilon,\sigma\) 上纯虚，Taylor 积分余项不会引入
\(e^{C|\sigma|}\)。其首个相位扰动是 \(\varepsilon\) 乘四次多项式，
新稿保守选 \(\delta<1/8\)，也保证该扰动一致趋零。
**照明侧 bulk 平面不能作同样的模长推断：它会增长。**
新稿正确保留精确 \(p_c\)，只用 \(P_Kp_c=0\)，从未把它的照明 bulk Taylor
余项当成 (2) 的法向衰减余项。

可接受的粗残差预算正是新稿 (20)：
\[
 C_J K^{4-(J+1)/3+\delta P_J/3}(\log K)^q
 +C_J K^{4+\delta P_J/3}(\log K)^q K^{-c_JH^{3/2}}.        \tag{5}
\]
K⁴ 是覆盖有限物理微分、lift 与截断的保守成本，不随构造阶数增长；
J 的增长进入 \(P_J,q,C_J,c_J\)。最终工人论证须保证这些都是所用有限列表的共同常数，
不能用“每个系数有某个界”遗漏精确残差中新增的乘积或导数。

## 3. 法向尺度：全高直接使用失败，薄层完成可行

固定原来同一个 \(A_0>0,c_b>0\)，令
\[
 b=c_bA_0\varepsilon\log K,\quad
 \rho=\varepsilon^{1-\delta},\quad
 h=H\varepsilon^2(\log K)^{2/3}.                          \tag{6}
\]
对新稿允许的固定 \(0<\delta<1/8\)，有

| 比值／参数 | 极限与用途 |
|---|---|
| \(N\rho=K^{\delta/3}\) | 趋于无穷；负距离缓冲压过所有固定多项式损失 |
| \(K\rho^3=K^\delta\) | 反射 GO 的每阶增益为 \(K^{-\delta}\) |
| \(b/\rho\asymp K^{-\delta/3}\log K\) | 趋零，但这不是反射相位的充分法向条件 |
| \(b/\rho^2\asymp K^{(1-2\delta)/3}\log K\) | 趋于无穷；完整 b 超出已证明的常规非特征域 |
| \(h/\rho^2=H K^{-2\delta/3}(\log K)^{2/3}\) | 趋零；整个薄层截断支撑落在该域内 |
| \(h/b\asymp K^{-1/3}(\log K)^{-1/3}\) | 趋零；构造散射场在外端源截断之前已经为零 |
| \(K\rho h=H K^{\delta/3}(\log K)^{2/3}\) | 大于任意固定倍数 \(\log K\)，支付 GO 法向截断 |

因此，若坚持以 \(b\ll\rho^2\) 为全高非特征论证条件，就要 \(\delta>1/2\)，
与新稿的小 \(\delta\) 选择不相容。这是具体的尺度失败，
**不是**反射相位在更大复域不存在的定理，也不否定已采用薄层方案。

薄层以上到 b 的“完整法向控制”应理解为：截断后构造场在那里精确为零，
在 \(t\asymp h\) 发生的全部 PDE 缺陷已被估计。
这没有把 native209 的领圈宽度从 b 偷换成 h。
比较函数仍在原来的周期 \(H^2\)、双端零 Dirichlet 域里。

两种正常向尾分别支付：Poisson 尾由 (2) 给
\(e^{-c_JY_K^{3/2}}=K^{-c_JH^{3/2}}\)；反射尾给
\(e^{-cK\rho h}\)。二者均须包括一阶法向导数，才能支付完整
\([P_K,\chi_n]\)。单独在 \(t=0\) 的场或电流匹配不够。

## 4. 原平面反射场：新的有限接口现在写在何处

局部 LP 本身没有提供下述反射场。新稿 §4 (23)–(37) 是新增的内部论证，
其关键对象和需检查的输出如下；这里不再另写一份工人证明。

设 \(a(u)=-\alpha\cdot\nu(u)>0\)、\(\tau=\alpha\cdot X'\)，
反射方向和射线映射为
\[
 v(u)=\alpha-2(\alpha\cdot\nu(u))\nu(u),\qquad
 F(u,\ell)=X(u)+\ell v(u),\qquad
 \mathcal J(u,\ell)=a(u)+2\kappa(u)\ell.                  \tag{7}
\]
新稿把相位固定为
\[
 \psi(F(u,\ell))=\alpha\cdot X(u)+\ell,\qquad
 \psi|_0=\alpha\cdot X,\quad\partial_\nu\psi|_0=a>0.    \tag{8}
\]
这个正法向号是向外反射支；与 \(\omega=e^{i\pi/3}\) 配合给衰减。
不是在每个 patch 上独立重选一个常相位，也不是以 \(\Gamma\) 代替相位。

有限参考解析几何允许在尺度与 a 成比例的复切向／射线图上检验
\[
 |u-s|+|\ell|\le C|r|/a_s,\quad |\mathcal J|\ge ca_s,
 \qquad |r|\le c a_s^2,
\]
\[
 \psi(s,r)=\alpha\cdot X(s)+a_sr+O(r^2/a_s),\qquad
 \Im\psi(s,\omega t)\ge c a_st.                         \tag{9}
\]
\(\partial_r^2\psi(s,0)=2\kappa\tau^2/a_s\) 是新稿给出的域尺度诊断。
仅说“解析，所以可复化”不会支付 (9) 的统一半径与符号；
新稿明确使用射线逆图、雅可比下界和 \(h/a_s^2\to0\) 支付它们。

其有限反射幅度 \(A_j^r\) 由同一射线上的输运初值决定：
\[
 A_0^r=-\sqrt{a/\mathcal J},\quad A_j^r|_{\ell=0}=0\ (j\ge1),
 \qquad
 2\partial_\ell A_j^r+(\partial_\ell\log\mathcal J)A_j^r
       =i\Delta_xA_{j-1}^r.                              \tag{10}
\]
需保留的有限界是
\[
 |A_j^r|\le C_j a_s^{-3j},\qquad
 |\Delta_x A_j^r|\le C_j a_s^{-3j-4}.                    \tag{11}
\]
新稿给出的成本来源可检查：相对复图的半径 \(O(a_s)\)，逆空间雅可比
成本 \(a_s^{-1}\)，一次 Cauchy 微分再成本 \(a_s^{-1}\)，
Laplacian 最多 \(a_s^{-4}\)，一次输运积分长度 \(O(a_s)\)。
有限次缩图会改变 \(C_j\) 和允许半径的常数；因 L 先固定、\(h/a_s^2\to0\)，
这些变化只影响最后阈值，不要求无穷级数收敛。
相位载波的模估计用 (9)，不能对它在复切向图上的指数增长误用幅度的多项式界。

于是有限原始场及截断场是
\[
 S_{\rm GO}^{\rm raw}=e^{iK\psi}\sum_{j=0}^{L}K^{-j}A_j^r,
 \qquad S_{\rm GO}=\chi_n(t/h)S_{\rm GO}^{\rm raw}.       \tag{12}
\]
它有精确壁值 \(-p_c|_0\)，未截断剩余项为
\(-K^{-L}e^{iK\psi}\Delta_xA_L^r\)。在 \(a_s\ge c\rho\) 上，
\[
 K^{-L}a_s^{-3L-4}\le C_L K^{-\delta L+4/3}.             \tag{13}
\]
余下法向截断项由 §3 的 \(e^{-cK\rho h}\) 支付。
这些是所需的完整复法向**构造场缺陷**，而不是对未指定 smooth remainder 的旋转。
截断是在实参数 \((s,t)\) 上作的光滑操作，允许破坏构造场的全纯性，
因为其全部缺陷进入精确 \(P_K\) 残差。这里没有宣称 (12) 自身是整个物理外域的
精确 Sommerfeld 解；真正实际出射场仍是后面 (18) 中的 \(s_c\)。

原平面全局相位的相容性由 (8)、(10) 的同一边界初值与局部唯一性给出。
全照明弧除两端 \(O(\rho)\) 区域后，图重叠上的场不能各乘独立相位。
平移因子 \(e^{iK\alpha\cdot v_0}\) 必须保留；第二切点只改变定向参数。
无需新增固定照明角下界：所用下界正是缩小的 \(a_s\ge c\rho\)，其损失已在 (11)–(13) 中。
输运是局部初值问题，未引入非共振假设。

## 5. 负距离权比较真正需要的误差类

目标带可取 \(-2\rho\le u\le-\rho\)，外缓冲取
\(-4\rho<u<-\rho/2\)。全部位于照明侧，故 \(\Gamma=0\)。
比较的是
\(E=S_g-S_{\rm GO}\)，不是各自可能在照明复法向内增长的总场。
原精确 \(p_c\) 若写在两侧，必须先精确相消。

足够的可检查输入为：

1. 两个散射构造场在整个外缓冲有同一个精确底部值 \(-p_c\)，
   且在 \(t>2h+2/K\) 已为零；全高度上的 H² 域条件成立。
2. 它们的**精确** \(P_K\) 残差在外缓冲乘 \((0,b)\) 的 L² 范数均为
   \(O(K^{-T})\)，已包含 (3) 的 lift 和全部正常向截断。
3. 两场及外切向 cutoff 使用的一阶导数在同一区域是某个固定 K 次幂以内。
   该次幂允许依赖有限 J、L；不要求它对所有构造阶数统一。

令 \(v=\chi_oE\)，取 \(\phi=-\gamma N\) 乘经 \(N^{-1}\) 尺度平滑的距离，
在目标带附近 \(\phi=0\)，在 \(\operatorname{supp}d\chi_o\) 上
\(\phi\le-c\gamma N\rho\)，并满足
\[
 |\phi'|\le\gamma N,\quad |\phi''|\le C N^2,\qquad
 0<\gamma<\tfrac12\lambda\min\kappa^{2/3}.              \tag{14}
\]
确切强迫为
\[
 P_Kv=\chi_o(P_KS_g-P_KS_{\rm GO})+[P_K,\chi_o]E.        \tag{15}
\]
其第二项的加权范数至多
\(K^Qe^{-c\gamma N\rho}=K^Qe^{-c\gamma K^{\delta/3}}\)，
对每个已固定的 Q 都小于任意给定负幂。
这不再需要旧 §9 中“任意增大对数缓冲时增长指数不变”的实际源断言。

**209 的准确用法。** 不能只在陈述 (1) 中把 \(N\Gamma\) 换成 \(\phi\)。
其证明 §1 (1)、(15)–(17) 确实先处理一般实周期权，只限制权的导数；
取辅助能量余量 \(\eta_{\rm aux}=1/2\)，宽度仍为 b，条件 (16) 随 K 大成立。
它给 \(f=e^\phi P_Kv\) 的
\[
 \|e^\phi v\|_2\le CK^{-4/3}\|f\|_2,\quad
 \|\partial_t(e^\phi v)\|_2\le CK^{-2/3}\|f\|_2,\quad
 \|\partial_s(e^\phi v)\|_2\le CK^{-1/3}\|f\|_2.         \tag{16}
\]
这项特化应在新工人论证内保留，不是新取得一个独立 fact_id。
负权本身的大小不进入常数；不能额外损失 \(e^{C N}\)。
此处也没有把旧固定余量的 native16c 擅自代入变参数。

(15)–(16) 的消费者只需低阶 L²／梯度控制。一个方便的输出为
\[
 \|E\|_{L^2(\mathcal O\times(0,b))}
       +K^{-1}\|\nabla_{u,t}E\|_{L^2(\mathcal O\times(0,b))}
          =O(K^{-T}).                                    \tag{17}
\]
切换场的完整切向 commutator 成本至多
\(C(K/\rho+\rho^{-2})\le CK^{4/3}\)，包括度量导数项。
因此固定精度余量即可支付接缝。
没有要求先把两个系数展开作逐阶 stationary phase 识别；
也没有从仅有壁面 jet 相等推得 (17)。

## 6. 阶数与小参数的无循环顺序

对原消费者只需一个预先选定的残差阶数 \(M_R\)，但新构造可以对每个固定阶数分别进行。
可使用新稿的下列顺序，所有选择都先于 \(K\to\infty\)：

1. 固定几何族、\(A_0,c_b\)、完整源 cutoffs、\(M_R\)，取 \(T>M_R+10\)。
2. 固定阴影对数重叠 D，使局部第一／第二模态谱隙乘 D 大于 \(T+12\)。
   这只是保留全局稿接口；本件不审其阴影输运。
   可取 \(C_D=3\lambda\max\kappa^{2/3}D+1\)。
3. 选有限 J 使 \((J+1)/3>T+C_D+12\)，构造至此阶并取得共同
   \(P_J,c_J>0\)；先列清精确残差和比较所需的有限导数。
4. 再选 \(0<\delta<\min\{1/8,1/(P_J+1)\}\)。这使 \(\delta P_J<1\)。
   然后选有限反射阶数 L，使 \(\delta L>T+12\)。
5. 最后选固定 H，支付所有有限正常向尾，例如
   \(c_JH^{3/2}>T+C_D+\delta P_J/3+12\)，并取其他有限尾常数的最大要求。
6. 一次选 \(K_0\)，覆盖固定对数幂、解析缩图、\(h\ll\rho^2\)、\(h\ll b\)、
   缓冲分离、几何图和 209 条件。

提高 L 不要求提高 J：两场比较只用 (15)–(17) 的固定低阶范数。
L 带来的更大固定多项式成本由 \(e^{-cK^{\delta/3}}\) 支付。
H 的增大改变有限常数和正常向尾，不改变 \(P_J\) 的 K 指数。
因此这里不需要 \(P_J=O(J)\)，也不需要无限 WKB 级数的增长控制。

量词准确地是 \(\forall M_R\ \exists J,\delta,L,H,K_0\)；
不是“预先同一个 \(\delta\) 对任意 J 都有效”，更不是 \(\delta=\delta(K)\)。
若后续要求前一种更强统一量词，就须额外证明阶数增长律；当前有限消费者没有这项要求。

与原 [有限阴影相位报告](finite_shadow_phase_feasibility.md) 的精度要求相容：
由 (1)，完整场残差 \(O(K^{-M_R})\) 给壁误差
\(O(K^{A_0\Gamma_*-2/3-M_R}/\log K)\)。
取固定 \(M_R>A_0\Gamma_*-1/3\) 即能小于第一模态的 \(K^{-1/3}\) 量级；
例如 \(M_R>A_0\Gamma_*+1\) 留有充分余量。
这只是检查有限阶可选择，不重证下界、trace/χ 或 Gram 消费者。

## 7. 真正原源与外端截断没有被局部比较替代

两构造场在照明区比较成功，不等于已经识别整个实际场。
后续仍须保留同一个源截断：
\[
 U_c=\zeta_bs_c+\theta_Kp_c,\quad
 V=\zeta_bS_{\rm app}+\theta_Kp_c,
\]
\[
 P_K(U_c-V)=[P_K,\zeta_b](s_c-S_{\rm app})
                              -\zeta_bP_KS_{\rm app}.    \tag{18}
\]
\([P_K,\theta_K]p_c\) 在两边同样出现，**相减才抵消**。
它在照明处原本有多项式大的强迫，不能先宣布其可忽略。
对单个总场在 h 高度截断，也不能沿用本件的散射尾估计。

实际 \(s_c\) 在 (18) 仍存在。209 证明 §5 (32)、(39) 与 §6 (43)、(47)
给完整实际 Hankel 层在外端正深度的界；实际密度的整个 L¹/L² 范数被保留。
外端残差乘精确作用量权后由某个固定多项式乘
\[
 \exp[-cK b^{3/2}+N\Gamma_*],\qquad
 Kb^{3/2}\asymp K^{1/2}(\log K)^{3/2}\gg N\Gamma_*      \tag{19}
\]
控制。由此才可支付该实际源项。
新稿 §8.2 没有删除它；§8.1 对近似场的外端项也另保留阴影侧 \(-h_Sp_c\)。
本件只核对这些源消费者的范围，不验收全局剩余路径与分区残差。

这里的解析性属于有限几何、反射相位及**构造幅度**。
209 的真实层迹使用固定 K 的光滑密度和指定复层分支；其证明明确不假设
未知实际电流具有某个 K 一致的全纯半径。
所以“有限解析几何可建立 (7)–(11)”与“实际源余项可任意正常向旋转”完全是两项不同主张。
后者本件没有使用。

## 8. 定向原始来源复核与适用域

本轮先完整读既有 [bulk_poisson_primary_input_audit.md](bulk_poisson_primary_input_audit.md)，
没有重新审全部 MT／Laubin／HL／ER-DGS 文献。
随后针对现在的非特征反射接口读取以下原件。

| 来源与本轮实际读取 | 支付的机制 | 没有支付的内容 |
|---|---|---|
| Melrose–Taylor，*Boundary Problems for Wave Equations With Grazing and Gliding Rays*，241 页作者稿，[原稿](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/glide.pdf)，§1.3，印刷 pp.12–16，(1.3.10)–(1.3.19) 及 hyperbolic-set 段 | 明确的 eikonal／transport 递推、边界初值与单向横截反射构造 | 所读是实变量、模光滑的构造；没有本件 \(a\downarrow0\)、\(r=\omega t\) 的统一余项定理 |
| Michael Taylor，*Diffraction Effects in the Scattering of Waves*，作者修订 TeX 版，[原稿](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/diffscat.pdf)，§1 印刷 pp.2–6，(1.5)–(1.21) | 原边界输入经 \(J^{-1}\) 接入场，以及相位的 fold 构造 | 其另一侧使用 formal Taylor／Whitney 延拓；没有许可把光滑余项正常向旋转 |
| P. Laubin，*Paramétrix 2-microlocales de la diffraction*，1987–1988，Exposé XVI，[官方原文](https://www.numdam.org/item/SEDP_1987-1988____A16_0.pdf)，本轮逐图读印刷 XVI-20、XVI-22 | 解析边界符号的 \((\Lambda\mu^3)^{-1}\) 展开和明确双参数范围；真实解析技术来源 | (4.1) 的物理法向仍为实 \(0\le x_n\le r\)，不是本件 \(\omega t\) 上的衰减结论；输入和 FBI 权重也须转换 |

对 Laubin 有一个应保留的正面尺度变化：若后续具体变换确立
\(\Lambda\sim K,\mu\sim\rho\)，则 \(\Lambda\mu^3\sim K^\delta\to\infty\)，
满足其显示的两参数门槛。扩大照明带改善了这个参数问题。
**本轮没有据此认定其 \(\mu\) 就是物理入射角**，也没有省去逆变换和法向域的转换。
在当前新稿中，(7)–(13) 的直接有限射线构造承担这项工作，不依赖该未付转换。

ER/DGS 的实壁电流余项、MT 的实 Poisson 场、HL 的复领圈能量，继续按旧报告各自范围使用。
本轮没有把其中任何一个称作现成的完整照明复法向余项定理。
窄 `search_arxiv_theorems` 查询成功返回五条，但没有命中所需反射构造；
随后公共检索只用于原始来源定位。无关结果没有进入证明，也不由此宣称文献不存在。
没有新增下载或重做整库综述。

## 9. 第一未付箭头与下游边界

仅从原 GM 计划出发，第一项新增交付是
\[
 \text{同一解析几何与 }-p|_{\partial B}
 \ \longrightarrow\ 
 \text{(9)–(13) 的有限反射场、精确边界与薄层完整残差}. \tag{20}
\]
不能拿“有照明 GO”四个字或一个实壁余项代替它。
当前全局稿 §4 已给 (20) 一份明确的内部候选；本次没有暴露额外的
实际源全纯性、固定照明余量或非共振前提。
其 (5)、(13)、(15) 的尺度和量词可以同时满足，故负距离比较不是空的条件接口。

若将 LP 当作明确条件，本轮的结论是：**照明接缝没有显示还需另立一个
未知实际场的正常向延拓／识别黑箱；有限解析反射构造加付清的薄层截断可以供给它。**
从整个尚未验收的链条看，最早承重前提仍是 LP 的全实轴多项式界、全法向尾和所需导数；
新全局稿的整个论证也仍需 verifier。局部 §9／ID_J 不是这项接缝的必要前提，
本件不接受或否定它。

本件没有检查固定阴影弧的全部高阶输运、两路径接续、周期分区或实际最终 (18) 的所有项，
没有把先前条件相位消费者升级为事实，也没有触碰临界／低 Airy 范围。
R009/R017 的完整原源和相位账本、C093–C095 的实际实现与全反馈闭合原则继续保留：
正面作用正在于要求 (18)，不能只停在局部形式一致。
没有导入三维事实、重审历史原件或构造物理反例。

## 10. 阅读与保全账本

- 本轮任务、max3 全局任务、项目根固定 PROBLEM 与当前 GUIDANCE 均读取；
  语言／边界按 OPERATOR 当前部分。助手工作目录没有自己的 PROBLEM／OPERATOR，
  因而读取任务所指同一项目根文件，没有自写目标。
- 原 `finite_shadow_phase_feasibility.md` 320 行和 `bulk_poisson_primary_input_audit.md` 404 行完整读取。
  751 行架构报告本轮定向读 249–273、466–520、569–620 行；没有声称重读全篇。
- 局部冻结稿本轮定向读 1–265、370–552、644–798 行；不读／不审 §9 证明。
- 新全局稿初版定向读 1–585、810–1072 行；作者更新后补读当前 281–332、450–525、895–935 行及尾部。
  因行号发生漂移，上述数学引用优先使用章节和公式号。
  1087 行版本 SHA-256 为 `5ff0e532eed83a569edffaafdeafca1c8d7b9627be925535c6b73e84cea7bbf5`。
  初读版本为 `92ccc8571bd158fb9c4a23dee787b75e03e1b956ad20a905011ce40dfd69bad5`；
  这是作者工作稿的更新，本助手未修改它，未宣称全读任一版本。
- 209 的 native 完整陈述已读；证明实读工具文本行 1–192、271–342、397–416、508–650，
  对应一般权能量、H²／迹接口、实际层迹及全部源 cutoff 的所用部分。其余证明没有冒充本轮全读。
- 原始文献实际范围见 §8。Laubin 公式使用既存页面图 `page-23.png`／`page-25.png`，
  分别印刷 XVI-20／XVI-22；未以缺失公式的 OCR 代替原页。
  `shape_uniform_high_frequency_source_audit.md` 只复核开头范围与相关定位；
  任意移动形状族的旧限制未被偷换成本件有限相似族结论。

以下既有文件在读取时记录哈希，交稿时已逐项复核完全一致：

| 文件 | SHA-256 |
|---|---|
| `finite_shadow_phase_feasibility.md` | `da5fd637d293134a774ccba9a107e2b778fb2296fe8b0e6298b04220b4ec5ca7` |
| `bulk_poisson_primary_input_audit.md` | `d1fc07edb2086af4ede28e6dc082715b9c64d68228c2dcdf0acbb0d74d6a1384` |
| `full_action_residual_architecture.md` | `1d47a35a8d0a7f54f9d85f674c83ad5ecc87a1b29d47f68d6af21863d6b769ac` |
| `W_local_plane_poisson_selector.md` | `2f81a85d20cf36ee85641677b6f8448ad6771d666a28dd3654bae8830fd36f35` |
| `effective_action_geometry_screen.md` | `db3557a299655ab1bbb0154a55dfe0a40cd20ebdffef559c899fff9961d659e3` |
| `all_angle_subcritical_full_candidate_audit.md` | `876f2f943c5f61a845e72affc0f967742a201ff4498b1dc337bd057e261eed96` |
| `macro_value_and_portfolio_review_20261021.md` | `8012aca58a4938e4c172a96cae05b8f3ad68ec6edf4d49da3f693a127d1efe46` |
| `low_airy_all_angle_feasibility.md` | `6c3c941548b8c8164ca7b807fe995b316181d8ccfb8f606c72476a39c880eade` |

主文献固定副本：MT 作者稿 PDF `2da4879e83093b1c9e3620862696e5b6f0f33643898948e88c7cb7f56d055ba8`；
Laubin PDF `db7879f129344e045e498ff73d947292f7c938a6840d034fc5bb5338a2d4ecb6`；
Taylor 修订 PDF `728faecf3f1c70a2592b38ea9b7ce4852096f10b13df44d43771ed676c2abfa2`。

本轮只新增本报告。未修改旧报告、冻结稿、任务、PROBLEM、GUIDANCE、GM、事实图或工人私有记忆；
未运行数学计算、提交 gate、派工、启动角色、修改 Goal／模型／账号或发送外部消息。
本有界来源与量词审计到此停止。
