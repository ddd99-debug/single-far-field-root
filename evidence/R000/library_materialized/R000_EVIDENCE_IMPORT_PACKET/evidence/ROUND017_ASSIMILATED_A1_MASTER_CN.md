# ROUND017_ASSIMILATED_A1_MASTER_CN

~~~text
TASK = ROUND017_ASSIMILATE_A1_CAMPAIGN
ASSIMILATION_STATUS = A1_ZERO_FREE_STRIP_CERTIFIED
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
PRINCIPAL_CANDIDATE = NQ7
ALPHA = alpha_(1,1), the first positive zero of spherical j_1
ETA = 1/8
EPSILON = 1e-16
CERTIFIED_DOMAIN = [alpha,alpha+1e-16] x [1/8,7/8]
CERTIFIED_UNIFORM_MARGIN = >0.034
CERTIFIED_SAME_R_PAIRED_ROOT_ON_CERTIFIED_DOMAIN = NONE_EXISTS
GLOBAL_SAME_R_PAIRED_ROOT = NONE_CERTIFIED
GLOBAL_PA0_DECISION = OPEN
TERMINAL_SCATTERING_DECISION = NOT_ESTABLISHED
SOURCE_IDENTITIES = REDACTED_FROM_MATHEMATICAL_AUDIT
PRIVATE_PROVENANCE = PRESERVED_SEPARATELY; NO MATHEMATICAL EVIDENTIARY WEIGHT
INDEPENDENCE_SCOPE = MATERIAL_IMPLEMENTATION_ONLY; NOT PROVENANCE_INDEPENDENCE
~~~

## 0. 问题与回答

### 问题

在六份匿名 ROUND017 候选材料中，只保留：

- 认证余量与完整区间覆盖；
- 认证根；
- 含无限尾的统一 \(R\)-余项；
- 精确反模型与首个错误箭头；
- 两名新非作者审计共同通过的结论。

有限网格、未决盒、外部层势的错误内部取值以及单轴结论均不得完成 PA0。

### 回答

最高优先级中没有同半径正负双轴认证根。最高存活候选为 **NQ7**，它认证

\[
\boxed{
\forall \sigma\in\{+1,-1\},\quad
\forall (R,y)\in
[\alpha,\alpha+10^{-16}]\times[1/8,7/8],\quad
|B_\sigma(R,y)|>0.034.}
\tag{0.1}
\]

因此该条带内两轴普通根、奇异根、各自 \(R\)-投影及 same-\(R\) 纤维积
全部为空。但这不决定全部 \(R>\alpha\) 的 PA0。

~~~mermaid
flowchart LR
    S[六个匿名候选] --> P{优先级}
    P -->|无 same-R 根| Z[NQ7 双实现基线覆盖]
    Z --> M[共同 margin > 1/20]
    D[全模态固定-y 导数界] --> E[epsilon = 1e-16]
    M --> E
    E --> K[A1 条带两轴零集为空]
    K --> O[条带外 PA0 仍开放]
~~~

## 1. 匿名化与证据规则

候选标签为

\[
\mathrm{NQ7},\ \mathrm{LM4},\ \mathrm{VX2},\
\mathrm{EC9},\ \mathrm{PT5},\ \mathrm{RA8}.
\]

数学审计材料不含标签到来源的映射，本文件也不引用或推断该映射。私有
provenance 只用于接管阶段的来源完整性与重复代码评分，不承担任何定理提升或
独立性结论。实现差异只按现存匿名源码与 raw 工件分类，并比较：

1. 原始源代码与 raw 是否在当前接管环境中；
2. 实现是否真正不同，而非同代码改精度或字节重放；
3. 候选的参数域是否直接覆盖 A1；
4. 旧错误是否被保留、撤销并从头重跑。

本文件不通过投票或多个代理的一致口头判断提升定理。只有可核对的定义、
有向区间、无限尾和零间隙分割承重。

## 2. 精确对象与规范

尺度化为 \(k=1\)、\(d=e_3\)，令
\(h_n=h_n^{(1)}=j_n+i y_n\)。声软球的物理总场在穿孔球内的解析延拓为

\[
U_R(r,\mu)=e^{ir\mu}
-\sum_{n=0}^{\infty}(2n+1)i^n
\frac{j_n(R)}{h_n(R)}h_n(r)P_n(\mu).
\tag{2.1}
\]

在 \(\sigma=\pm1\) 轴上，

\[
A_\sigma(R,t)=e^{i\sigma t}
-\sum_{n=0}^{\infty}(2n+1)(i\sigma)^n
\frac{j_n(R)}{h_n(R)}h_n(t),
\tag{2.2}
\]

\[
B_\sigma(R,y):=A_\sigma(R,Ry).
\tag{2.3}
\]

等价总模态差表示为

\[
B_\sigma(R,y)=
\sum_{n=0}^{\infty}(2n+1)(i\sigma)^n
\left[
j_n(Ry)-\frac{j_n(R)}{h_n(R)}h_n(Ry)
\right].
\tag{2.4}
\]

式 (2.2) 若把入射指数保持为精确初等函数，只需为截断的散射和附尾；式
(2.4) 若截断总模态差，则必须同时附加入射尾和散射尾。两种表示不得混用尾。

## 3. 候选优先级裁决

| 优先级 | 搜索对象 | 同化裁决 |
|---:|---|---|
| 1 | 认证 same-\(R\) paired root | 无候选提供；未证不存在于全局 |
| 2 | 认证 A1 零自由条带 | **NQ7 通过并成为唯一主候选** |
| 3 | 完整基线根 census | NQ7 通过；LM4 仅为未核验打印候选，缺源/raw，不赋予佐证权重 |
| 4 | 显式统一 \(R\) 余项 | NQ7 通过；PT5/PT5-U1 缺本地 raw，不混接 |
| 5 | 执行后的首个 blocker | 所有存活错误箭头及其反模型均登记于第 9 节 |

不存在从单独负轴根提升为 PA0 的箭头。

## 4. 主候选 NQ7：基线零间隙证书

### 4.0 阈值常数的有向隔离

令

\[
g(R)=\sin R-R\cos R,
\qquad j_1(R)=g(R)/R^2.
\]

在 \((\pi,3\pi/2)\) 上 \(g'(R)=R\sin R<0\)，故至多有一个根。
MPFR 实现用有向三角函数把该根隔离在

\[
\begin{aligned}
\alpha\in[&
4.493409457909064175307880927280322082215583872290040802895823961926950314597099671132416564872015530,\\
&
4.493409457909064175307880927280322082215583872290040802895823961926950314597105198280291825316574730],
\end{aligned}
\tag{4.0}
\]

并得到

\[
g(\alpha_{\rm lo})>1.94199047426103582\times10^{-77},\qquad
g(\alpha_{\rm hi})<-4.82274740776869217\times10^{-78}.
\]

存在性与严格单调性给出唯一根；每个基线实现把自己隔离出的完整
\(\alpha\)-盒直接传播进全部叶盒，而不是把浮点中点当作 \(\alpha\)。

### 4.1 实现 NQ7-I

第一实现采用有向区间运算、\(N=60\)、18 阶 Taylor--Cauchy 模型。其
32 个正轴盒和 33 个负轴盒精确覆盖 \([1/8,7/8]\)，无间隙、无正宽重复，
且无内部重叠；summary 报告 0 未决。raw 没有专用 `discarded` 字段，但已接受
叶盒自身穷尽全域，因此有效未覆盖/丢弃域为空。当前环境缺少 `mpmath`，该 lane
未被现场重生。认证

\[
\inf_{y\in[1/8,7/8]}|B_+(\alpha,y)|
>0.08667734844167583203405432994477204890527,
\tag{4.1}
\]

\[
\inf_{y\in[1/8,7/8]}|B_-(\alpha,y)|
>1.284987283109522638408696577423946392943.
\tag{4.2}
\]

其有限对象是 (2.4)，故每个叶盒均显式包含两类尾。令 \(t=\alpha y\)，
入射尾可取

\[
J_N=
\exp\!\left(\frac{t^2}{2(2N+3)}\right)
\frac{t^N}{(2N-1)!!}
\frac{1}{1-t/(2N+1)}.
\tag{4.3}
\]

散射尾采用与球 Hankel 正系数主控相匹配的几何和；每个 raw 记录同时含
incident-tail 与 scattered-tail 字段。

### 4.2 实现 NQ7-II

第二实现直接使用 MPFR 端点有向舍入，取 \(N=64\)、30 阶物理变量
\(t\)-Taylor 模型和一个共同 dyadic 分割。32 个初始盒全部执行，其中一个
二分，得到 33 个叶盒；两轴在每个叶盒上均由至少一个实分量离零。认证的
保守分量余量为

\[
m_+>0.08254695368833642,\qquad
m_->1.1905131964522673.
\tag{4.4}
\]

若 \(\Re B\) 或 \(\Im B\) 的区间距零为 \(d>0\)，则
\(|B|\ge d\)，所以分量证书确为复模长证书。

### 4.3 独立性与共同提升

两实现使用不同区间引擎、不同变量、不同截断、不同 Taylor 阶数、不同分割
和不同 raw 生成器；它们不是同代码重放。结构验证器本身不计第三实现。
这里仅认证 **material implementation independence**。两实现共享同一数学
对象、Bessel 恒等式、Taylor--Cauchy 策略和解析几何尾；未认证两套无关数学
证明，也未认证 provenance independence。

只提升双方共同支持的保守余量

\[
\boxed{
\inf_{\sigma=\pm1}\inf_{y\in[1/8,7/8]}
|B_\sigma(\alpha,y)|>\frac1{20}.}
\tag{4.5}
\]

## 5. 主候选 NQ7：统一 \(R\) 延拓

令 \(q_n(R)=j_n(R)/h_n(R)\)。球 Bessel Wronskian 给出

\[
j_nh_n'-j_n'h_n=\frac{i}{R^2},
\qquad
q_n'(R)=-\frac{i}{R^2h_n(R)^2}.
\tag{5.1}
\]

本轮固定 \(y\) 的导数严格为

\[
\boxed{
\partial_RB_\sigma(R,y)=
\partial_RA_\sigma(R,Ry)+y\,\partial_tA_\sigma(R,Ry).}
\tag{5.2}
\]

其实现式为

\[
\begin{aligned}
\partial_RB_\sigma
={}&i\sigma y e^{i\sigma Ry}
+\frac{i}{R^2}\sum_{n\ge0}(2n+1)(i\sigma)^n
\frac{h_n(Ry)}{h_n(R)^2}\\
&-y\sum_{n\ge0}(2n+1)(i\sigma)^nq_n(R)h_n'(Ry).
\end{aligned}
\tag{5.3}
\]

在

\[
[\alpha,\alpha+10^{-3}]\times[1/8,7/8]
\]

上，定义级全模态估计给出

\[
E_0<3.4\times10^{-15},\qquad
E_R<1.2\times10^{-13},\qquad
E_t<1.8\times10^{-13},
\tag{5.4}
\]

\[
E_R+E_t<3.1\times10^{-13}.
\tag{5.5}
\]

对 \(N=80\)，令

\[
S_R=\sum_{n=0}^{79}(2n+1)\frac{36^n}{(2n-1)!!},
\qquad
S_t=\sum_{n=0}^{79}(3n+1)\frac{36^n}{(2n-1)!!}.
\]

精确有理比较证明共同上界

\[
L_\sigma\le
1+\frac{1375}{14}S_R+\frac{75000}{14}S_t+E_R+E_t
<1.6\times10^{14}.
\tag{5.6}
\]

于是对 \(0\le R-\alpha\le10^{-16}\)，

\[
\begin{aligned}
|B_\sigma(R,y)|
&\ge |B_\sigma(\alpha,y)|
-\int_\alpha^R|\partial_sB_\sigma(s,y)|\,ds\\
&>\frac1{20}-10^{-16}(1.6\times10^{14})
=0.034.
\end{aligned}
\tag{5.7}
\]

这完成正宽度 A1 证书，且没有使用有限 \(R\)-网格。

## 6. 根、奇异根与 same-\(R\) 账本

定义

\[
Z_\sigma^{A1}:=
\{(R,y)\in
[\alpha,\alpha+10^{-16}]\times[1/8,7/8]:
B_\sigma(R,y)=0\}.
\]

由 (5.7)，

\[
Z_+^{A1}=Z_-^{A1}=\varnothing.
\tag{6.1}
\]

奇异根必须先满足 \(B_\sigma=0\)，故普通根与奇异根账本都为空。进一步

\[
\pi_R(Z_+^{A1})=\pi_R(Z_-^{A1})=\varnothing,
\qquad
Z_-^{A1}\times_{\pi_R}Z_+^{A1}=\varnothing.
\tag{6.2}
\]

式 (6.2) 来自两轴各自的完整覆盖，不来自 codimension。它只排除所声明
条带内的 paired root。

## 7. 其他候选：精确抽取与不提升边界

### 7.1 LM4：基线候选

LM4 报告 \(R=\alpha\) 上 384 个精确有理盒、每轴 32 阶 Taylor 模型、
\(N=80\)，以及

\[
\inf|B_+|>0.0869421309070800311\ldots,\qquad
\inf|B_-|>1.2854977174586883217\ldots,
\tag{7.1}
\]

\[
\sum_{n=80}^{\infty}(2n+1)
\left|\frac{j_n(\alpha)}{h_n(\alpha)}h_n(r)\right|
<1.40290821026449\times10^{-16}.
\tag{7.2}
\]

它报告 768 个 sign-box 全部已决定、0 未决、0 丢弃；但本次同化输入未提供
源代码、raw 或 execution summary，且 dossier 未说明有限 Taylor 对象究竟保留
直接入射指数还是将其模态化，因此 scattered-tail (7.2) 本身也未必充分。
(7.1)--(7.2) 仅作为未核验的打印候选登记，不具有独立佐证权重。LM4 本身
也没有执行统一 \(R\) 延拓。

### 7.2 VX2：条带外单轴根候选

VX2 报告对负轴方形系统的 Krawczyk 包含：

\[
\begin{aligned}
R\in[&
7.99253369033267393380159408931440993173320575910131474349698945,\\
&
7.99253369033267393380159408931440993173340575910131474349698945],
\end{aligned}
\tag{7.3}
\]

\[
\begin{aligned}
y\in[&
0.148555668413149068668820816628943669075856865029823181219215544,\\
&
0.148555668413149068668820816628943669076056865029823181219215544],
\end{aligned}
\tag{7.4}
\]

\[
\det DF(X)\subset
[1460737.61860981276290869935092728592657,
1460737.61860981276290870033097571734708].
\tag{7.5}
\]

若其执行工件成立，则 \(X\) 含唯一简单负轴根。但对应源代码、raw、区间
求值记录和 Krawczyk 工作文件均缺失，故只能登记为

~~~text
VX2_ROOT_STATE = DOSSIER_REPORTED_KRAWCZYK_CANDIDATE
TAKEOVER_STATE = PROVISIONAL_MISSING_SOURCE_AND_RAW
ROOT_PROMOTION = NO
~~~

而且 \(R-\alpha\approx3.4991\)，远离 A1；没有同半径正轴根证书。因此即使
补齐 raw，该单轴根也不完成 PA0。

### 7.3 EC9：目标正确的 E2 构造

EC9 只允许外部 CFIE 给出

\[
U|_{r=R}=0,\qquad \partial_r^+U|_{r=R}=g_R.
\tag{7.6}
\]

然后令 \(x=\log(R/r)\)、\(\lambda_n=n+1/2\)、\(z=kR\)
（本文件尺度下 \(z=R\)），独立解

\[
\psi_n''=(\lambda_n^2-z^2e^{-2x})\psi_n,\qquad
\psi_n(0)=0,\quad \psi_n'(0)=1,
\tag{7.7}
\]

\[
V(r,\mu)=-Re^{x/2}
\sum_{n=0}^{\infty}g_n\psi_n(x)P_n(\mu).
\tag{7.8}
\]

若 CFIE 确实提供上述精确 Cauchy 数据，且该内向级数收敛为 Helmholtz 解，
则解析非特征球面上的 Holmgren 唯一性及穿孔环域上的唯一延拓给出
\(V\) 等于物理 Hankel continuation。外部层势从未在 \(r<R\) 取值。

在固定 \(0<\rho<R\) 上，令
\(L_\rho:=\sup\log(R/\rho)\)。若经有向 recurrence-base 检验得到
\(G_n^*\)、\(Q_n\)，并且

\[
q_m=
\exp(L_\rho\coth(\Lambda_mL_\rho))
\frac{2m+3}{2m+1}Q_m<1,
\]

则值尾为

\[
E_{\rm tail}^{(0)}=\frac{A_mG_m^*}{1-q_m}.
\tag{7.9}
\]

原记录未自包含定义 \(\Lambda_n,Q_m,D_m\)，也未证明一个 \(q_m\) 统一控制
所有后续项比值；因此 (7.9) 只是报告的条件式几何尾模板，不是已提升的尾定理。
EC9 只提升 exterior/interior representation-scope 分类。它没有给定数值
\([R]\)、\([\rho]\)、tolerance，也没有执行 C0--C7 工件，因此不作为 NQ7
的第二次数值证书。

### 7.4 PT5 与 PT5-U1：较窄或未提升条带

PT5 报告经修复后的

\[
\varepsilon=5\times10^{-20},
\tag{7.10}
\]

\[
m_+>0.0051261921745471582717774904,\qquad
m_->1.1859329283031683878726350\times10^{-5},
\tag{7.11}
\]

\[
L_+<542302651904.000000000000000000000013270,
\quad
L_-<542302650368.000000000000000000000013270,
\tag{7.12}
\]

以及 23,928 个零自由叶盒、0 未决。PT5-U1 报告另一个实现的
\(\varepsilon=10^{-13}\) 算术候选，但其原来源明确未提升该宽度。

本次同化包只有哈希固定的 manifest/审计正文，没有这些大 raw 与源代码；
两者均不得作为独立于 NQ7 的可重放证书。PT5 的域严格包含于 NQ7 已证域，
故没有数学冲突；但不得把 PT5 的较小 \(L_\sigma\)、PT5-U1 的余量与
NQ7 的较大基线余量拼成混合证书。

### 7.5 RA8：先前定理边界

RA8 仅保留所报告定理描述的条件/结论范围守卫。两审计均未获得文献正文或
实例化定理记录，故不认证该调查的穷尽性，也不认证 novelty。

## 8. 冲突登记

| 冲突 ID | 表面冲突 | 精确裁决 |
|---|---|---|
| C01 | \(\varepsilon=10^{-16},5\times10^{-20},10^{-13}\) | 前两域嵌套；\(10^{-13}\) 未提升 |
| C02 | 多组不同基线余量 | 都是下界而非精确 infimum；不取最大者混接 |
| C03 | 有的尾含 incident，有的只含 scattered | 取决于有限对象是 (2.4) 还是保留精确入射指数 |
| C04 | 多组 \(L_\sigma\) 相差数阶 | 声明的 collar、表示和包络不同；不矛盾，不混接 |
| C05 | A1 负轴零自由与 \(R\approx7.9925\) 负轴根 | 参数域不交 |
| C06 | E2 表示完成与 E2 数值未完成 | 定理层和 instance 层不同 |
| C07 | 多个不同宽度的 \(\alpha\) 盒 | 均位于 \((\pi,3\pi/2)\)、相交并隔离同一简单根 |
| C08 | 相同 raw 哈希的两次 replay | 字节重放，不计独立实现 |
| C09 | prior-art map 接受 NQ7 为冻结输入 | 不认证数值定理；文献正文缺失，subsumption 调查也不提升为穷尽结论 |

无存活精确陈述互相矛盾。真正的证据差异是：只有 NQ7 的两套源代码与 raw
字节实际存在；其中 NQ7-II 已现场重跑到同一 raw 哈希，NQ7-I 因当前缺少
其 interval runtime 而只完成源/raw/哈希静态审计。

## 9. 精确反模型与 FIRST_FALSE_ARROWS

### F0：结构验证器说明超过实际检查范围

中性 manifest 声称结构验证器检查 “both infinite tails” 与 “source
hashes”。实际脚本只检查 NQ7-I 两个 tail 字段的存在性，不检查其数值；它
不检查 NQ7-II 的合并尾，并且只检查 summary 所列的一部分源哈希。因此

~~~text
verify_nq7.py prints PASS
  => tail semantics, raw decision arithmetic, and derivative bound verified
~~~

不是由该脚本单独证明的箭头。两名新审计员通过逐行 raw 解析、源逻辑检查、
NQ7-II 字节同一重跑与独立 exact-Fraction 导数重算补齐了此缺口；底层定理
不因此撤销。

### F1：总模态截断配 scattered-only 尾

错误组合遗漏

\[
\sum_{n\ge N}(2n+1)(i\sigma)^n j_n(t).
\tag{9.1}
\]

故

~~~text
SCATTERED_ONLY_TAIL_APPLIED_TO_TOTAL_MODAL_TRUNCATION
~~~

为假。所有依赖该错误组合的旧证书均撤销。当前 NQ7-I 源码与保存的 raw 经
静态检查确认使用两类尾；本次只有 NQ7-II 被现场重跑并得到字节相同的 raw。

### F2：错误的 Hankel 正系数递推商

错误式

\[
\frac{A_{n,m}}{A_{n,m-1}}
=\frac{(n+m)(2m-1)}{2m(n-m+1)}
\]

应改为

\[
\frac{A_{n,m}}{A_{n,m-1}}
=\frac{(n+m)(2m-1)(n-m+1)}{2m}.
\tag{9.2}
\]

错误式把 \(n=50\) 附近的 \(O(1)\) 项误判为 \(O(10^{-19})\)；相应
\(N=50\) 证书永久废弃。

### F3：打印点残差冒充根证书

一组打印坐标逐字重算只有

\[
|A_-|\approx1.02703\times10^{-28},
\]

而非所称 \(10^{-55}\)--\(10^{-106}\)。点残差声明撤销；只有 Krawczyk
包含才可能认证根。

### F4：same-index/next-index 导数尾混淆

由

\[
h_n'(t)=\frac nt h_n(t)-h_{n+1}(t)
\]

产生的交叉项是 \(q_nh_{n+1}\)，不能用含 \(q_{n+1}h_{n+1}\) 的下一模态
量替代。反例计算报告首个漏项已超过全部错误尾界的 25.1257 倍。修复式为

\[
(2n+1)R|q_nh_n'(t)|
\le\frac Rt(3n+1)s_n,\qquad
s_n\ge(2n+1)|q_nh_n(t)|.
\tag{9.3}
\]

### F5：外部层势内部取值

\[
\text{exterior CFIE layer evaluated at }r<R
\]

跨越了错误的 jump，并非目标穿孔球 continuation。唯一允许的桥为外部
Cauchy 数据 \(\to\) 独立内向 Cauchy 解 \(\to\) Holmgren/唯一延拓。

### F6：治理级假箭头

\[
\text{finite grid}\not\Longrightarrow\text{zero-free cover},
\]

\[
\text{unresolved boxes of small/zero measure}
\not\Longrightarrow\text{no root},
\]

\[
\text{one negative-axis root}
\not\Longrightarrow\text{same-}R\text{ pair or PA0 completion}.
\tag{9.4}
\]

## 10. 两名新非作者审计

### AUDITOR A — 数学定义、PDE 与余项

~~~text
AUDITOR_A_STATUS = PASS_NQ7_STRIP_ONLY_AFTER_ACTUAL_RECORD_ADDENDUM
AUDITOR_A_HASH = 8221864b1dc4a9ccda596dc7ecb3510cc95cbc8523cc2394a8c3fc5a711e35bb
~~~

该审计从定义重导了轴向规范、Wronskian 符号、固定 \(y\) 链式项与均值
延拓；随后逐行解析两 lane 的区间记录，独立重算有理导数尾与
\(L_\sigma\)，并把 NQ7-II 重跑到相同 raw 哈希。裁决只提升 (0.1)。

### AUDITOR B — 原始工件、覆盖完备性与独立性

~~~text
AUDITOR_B_STATUS = PASS_NQ7_STRIP_ONLY_WITH_REPRODUCIBILITY_CAVEATS
AUDITOR_B_HASH = ce3419a1a55ec4f0decb9b60424411b3f1a591c13b3d1671b5462887480992c3
~~~

该审计独立核对全部现存哈希、两套精确分割、raw 的 tail 字段与源中的
direct-plus-scattered 形成过程，并重生 NQ7-II 的 33 叶 raw。NQ7-I 因当前
环境缺 `mpmath` 未能现场重生，但其源、raw、summary 和全覆盖被逐项核对；
NQ7-II 单独已给出共同 \(1/20\) 基线余量。两审计只共同通过本地条带定理，
都拒绝 global PA0、单轴到 paired-root 以及任何几何或终局提升。

## 11. RA8 报告的先前结果边界

下表各行均应读作 “RA8 对该先前结果的报告”；它们不是本包内独立复核的
文献结论。

| 先前结果 | RA8 报告的条件/结论 | 按该报告不能推出本轮结论的首个位置 |
|---|---|---|
| [Colton 1977](https://doi.org/10.1017/S0017089500003165) | 球面反射/Helmholtz 解析延拓 | analytic 不推出 zero-free 或 \(0.034\) 余量 |
| [Colton–Sleeman 1983](https://doi.org/10.1093/imamat/31.3.253) | 单波障碍唯一性，\(k\rho<\pi\) | \(R\ge\alpha>\pi\)，且轴点不是闭障碍边界 |
| [Gintides 2005](https://doi.org/10.1088/0266-5611/21/4/001) | 单波唯一性，严格 \(k\rho<\alpha_{1,1}\) | 在 \(R=\alpha\) 已失效；结论类型也是闭障碍唯一性 |
| [Liu–Zou 2007](https://doi.org/10.1093/imamat/hxm013) | 单个球 Bessel 模态的符号/零点结论 | \(t<\pi/2\) 不覆盖全区间；模态符号不控制复无限和相消 |
| [Yamamoto–Matsuda 2005](https://www.ieice.org/publications/proceedings/bin/pdf_link.php?fname=715A.pdf&iconf=NOLTA&lang=E&number=1-3-1-5&vol=40&year=2005) 与 [Johansson 2017](https://doi.org/10.1109/TC.2017.2690633) | 验证特殊函数/ball arithmetic 方法 | 未给本题两轴 evaluator、全模态尾或穷尽盒覆盖 |
| [Johnson–Tucker 2009](https://doi.org/10.1016/j.cam.2008.12.028) | 一般解析函数全零点包围方法 | 仍需本题专用 enclosure 与参数统一余项 |

因此

~~~text
PRIOR_SUBSUMPTION = RA8_REPORTED; NONEXHAUSTIVE; NOT_INDEPENDENTLY_ESTABLISHED
NOVELTY_STATUS = NOT_PROMOTED
~~~

本包不得提升任何 prior-subsumption 穷尽性或 novelty 结论；唯一认证的数值
结论仍为局部条带定理 (0.1)。

## 12. 冻结账本

### CERTIFIED_LEDGER_DELTA

~~~text
C1 = NQ7 baseline root sets are empty for both axes on y in [1/8,7/8].
C2 = NQ7 common baseline modulus is strictly greater than 1/20.
C3 = NQ7 fixed-y derivative has the exact chain term y*partial_t A.
C4 = NQ7 all-mode bound L_sigma < 1.6e14 holds on
     [alpha,alpha+1e-3] x [1/8,7/8].
C5 = For epsilon=1e-16, |B_sigma| > 0.034 on the full A1 strip.
C6 = Ordinary roots, singular roots, both R projections, and the same-R
     fiber product are empty on that strip.
C7 = EC9 fixes the target-correct inward-Cauchy normalization and the
     exterior/interior scope boundary. Its tail theorem remains conditional,
     and it supplies no executed numerical A1 certificate.
~~~

### PROVISIONAL_LEDGER_DELTA

~~~text
P1 = LM4 stronger baseline margins: executable/raw absent in this takeover.
P2 = VX2 reported far negative-axis Krawczyk root candidate: source/raw absent;
     no paired counterpart and outside A1.
P3 = PT5 reported epsilon=5e-20 strip claim: raw/source absent;
     its stated domain is logically nested in C5.
P4 = PT5-U1 epsilon=1e-13 candidate: explicitly unpromoted and raw absent.
P5 = EC9 numerical instance: C0--C7 not executed.
P6 = RA8 survey exhaustiveness, prior-subsumption, and novelty: literature
     texts/instantiated theorem records absent; not independently established.
~~~

### BLOCK_REGISTRY_DELTA

~~~text
B1 = finite grid or finite residual promotion.
B2 = any unresolved or discarded box presented as no-root.
B3 = same-code replay presented as independent implementation.
B4 = exterior-layer interior value presented as punctured-ball continuation.
B5 = one-axis root presented as PA0 completion.
B6 = paired points presented as a cap, curve, or closed surface.
B7 = hybrid certificate assembled from margins and derivative bounds of
     different candidates without a common audited dependency chain.
~~~

## 13. 当前阶段与 FIRST_UNPROVED_ARROW

~~~text
CURRENT_STAGE = PA0 GLOBAL SAME-R DUAL-AXIS CLASSIFICATION
A1_THRESHOLD_STRIP = CLOSED FOR EPSILON=1e-16
FIRST_FALSE_LINE = neutral verifier manifest overstates tail/hash checks;
                   cured by two direct artifact audits
FIRST_FALSE_MATHEMATICAL_ARROW = total-modal truncation + scattered-only tail
                                 => all-mode enclosure
FIRST_UNPROVED_ARROW = local A1 collar zero-free
                       => P0 empty for every R>alpha
PA1 = NOT ACTIVATED GLOBALLY
PA2 = NOT ACTIVATED
PA3 = NOT ACTIVATED
PA4 = NOT ACTIVATED
~~~

项目级首个未证箭头为

\[
\boxed{
\text{A1 在 }[\alpha,\alpha+10^{-16}]\text{ 上零自由}
\not\Longrightarrow
\mathcal P_0=\varnothing
\quad\text{for every }R>\alpha.}
\tag{13.1}
\]

本轮没有认证 same-\(R\) paired root、全局 paired-axis emptiness、实帽、
公共经向曲线、闭零面或终局反散射结论。

## 14. 中性工件账本

~~~text
NQ7-I_SOURCE  = 78f292effc15ad1187dd6b0dbdd7881a20428f22edf954967d96cb2cd92599b2
NQ7-I_RAW     = f2178a7c34cba39a28471e939cf0df52c5d5321546fa73f79358ef06e92e6c2c
NQ7-I_SUMMARY = 36121ebf2f1253fab22c65b24bd901b49ffae1e133c68f8d5a5b5ab7e53e3449

NQ7-II_CORE   = c5953b0b7a6ae5724e4500c5644be7b18991cdc2ee472e7af046dc2858f321ed
NQ7-II_CERT   = 1b806dc914a73a53b7ebd1bfb54898a71dfaeb2f4a36d0fc8ed83ab114ca59f0
NQ7-II_TAYLOR = 9226b23b8d199fcb854422dd9849a869a01245a028c47a481421f9b5f76310fc
NQ7-II_RUNNER = 206d26649f6de616d595f44262cf86f09fcd4f54572a0aea73506caf30b5f15e
NQ7-II_RAW    = bd2072a0ffb3ea0ac6db63affba7994a08975be26cd54f9c40508ae29b6e81c4
NQ7-II_SUMMARY= 7ea1967e811c85582979b067bcebe682d0324273ab720b6d97d2a90f42c753de

NQ7-DERIVATIVE_SOURCE =
  2b716c43637035db3d9efef74d51d9a915233b5f59243849bfc16b4600078bfa
NQ7-DERIVATIVE_ARCHIVED_RAW =
  ae6301611fd2a468ecf2c9f96ae739ff1097454fdf6ce1ac474aa48d4fad8825

NEUTRAL_STRUCTURAL_VERIFIER =
  94651f4453edb50a2ab21e401cb5f472e18813accab10d7754937c218ff048f6
NEUTRAL_DOSSIER =
  4b4a83d0a320067a7986a7bcadcfb2a118ecb5cbec0c2d77838a1e9be6edda73

REPLAY_CAVEAT_NQ7-I = preserved source/raw/summary hashes agree and the
  exhaustive raw cover was independently parsed; the current runtime lacks
  mpmath, so this lane was not freshly regenerated.
REPLAY_STATE_NQ7-II = fresh neutral execution regenerated the exact raw hash.
DERIVATIVE_REPLAY = all exact Fraction assertions pass; diagnostic-only
  NumPy formatting is not byte-identical and carries no certifying weight.
~~~

## 15. 最终门

~~~text
HIGHEST_PRIORITY_SURVIVOR = CERTIFIED_A1_ZERO_FREE_STRIP
SAME_R_PAIRED_ROOT_ON_CERTIFIED_STRIP = NONE_EXISTS
GLOBAL_SAME_R_PAIRED_ROOT = NONE_CERTIFIED
BASELINE_ROOT_CENSUS = COMPLETE_EMPTY_FOR_NQ7_AT_R_ALPHA_ON_Y_[1/8,7/8]
FIXED_Y_DERIVATIVE_BOUND = CERTIFIED_FOR_NQ7_ON
  [alpha,alpha+1e-3] x [1/8,7/8]
FINITE_GRIDS_USED_FOR_PROMOTION = NO
UNRESOLVED_BOXES_USED_FOR_PROMOTION = NO
EXTERIOR_LAYER_INTERIOR_VALUES_USED = NO
ONE_AXIS_RESULT_PROMOTED_TO_PA0 = NO

FINAL_STATUS = A1_ZERO_FREE_STRIP_CERTIFIED
~~~
