⚠️问题难度极高，GPT Work 未必找到正确答案，必须严防伪证明。

# ROUND019_FINITE_RADIUS_PA0_MASTER_CN

```text
TASK = ROUND019_ONE_STOP_FINITE_RADIUS_FULL_Y_PA0
STATUS = EXECUTED_ENDPOINT_CHECKPOINT
TAKEOVER = TAKEOVER_PASS
FROZEN_AUTHORITY = ROUND018_ASSIMILATED_PAIR_CORE_AUDITED_CN.md
FROZEN_STATUS = CENTRAL_COMPACT_PAIRED_AXIS_EMPTY
NEW_CERTIFIED_THEOREM = POSITIVE_E_BOUNDARY_EMPTY
HOSTILE_NONAUTHOR_AUDIT = PASS
GLOBAL_PA0 = OPEN
PA1_TO_PA4 = NOT_STARTED
```

## 1. 接管与范围修复

冻结紧域为

\[
C=[\alpha,81/10]\times[1/8,7/8],
\]

\[
Z_+^C=\varnothing,
\qquad
Z_-^C=\{(R_*,y_*)\},
\]

其中负轴根唯一且正则。row 426 给出

\[
I_{R_*}=
[7.9925336903326739338015940893144099317333057591012852,
 7.9925336903326739338015940893144099317333057591013148].
\]

两名非作者接管读者均确认上述定理、参数域和全局 PA0 仍开放。第二名读者
发现旧主文件续接段把剩余域写成 \(R>\alpha\)，遗漏了 ROUND019 所含的
\(R=\alpha\) 端点纤维。ROUND019 账本已显式改为

\[
D_{\rm fin}=[\alpha,81/10]\times(0,1),
\]

中央冻结定理本身没有改动。中央 123,509 叶、86 历史叶和 row 426 均未
重算。

## 2. 新冻结定理：完整正轴边界条带为空

对 \(t=Ry\)，由 \(U_R(R,\sigma)=0\) 得精确分解

\[
B_\sigma(R,y)=-R(1-y)K_\sigma(R,y),
\]

\[
K_\sigma(R,y)=
\int_0^1\partial_tU_R(R-\theta R(1-y),\sigma)\,d\theta.
\tag{2.1}
\]

这里 \(\partial_t\) 就是题面 \(\partial_r\) 对场的径向自变量的导数；改名只为
避免与参数 \(R\) 的导数混淆。

Wronskian 恒等式给出

\[
K_\sigma(R,1)=\partial_tU_R(R,\sigma)
=-\frac{i}{R^2}\sum_{n\ge0}
\frac{(2n+1)(i\sigma)^n}{h_n^{(1)}(R)}.
\tag{2.2}
\]

下述 256 纤维证书的最后一个闭 \(y\)-片包含 \(y=1\)，并在该端点
严格包围 \(\partial_tB_+=K_+(R,1)\)。因此同一可重放证书同时证明
\(K_+(R,1)\neq0\) 于整个 \([\alpha,81/10]\)：正轴没有边界异常半径，
Weierstrass/高阶消去分支在正轴为空。

更强的全条带证书对 \(R\) 使用 256 个精确
\(\mathbb Q+\mathbb Q\alpha\) 闭纤维，每纤维以 8 个闭 \(y\)-片覆盖
\([7/8,1]\)。在独立变量矩形 \((R,t)\) 上，用 192-bit Arb/Acb、三阶
Taylor 模型、首个遗漏模态 \(N=40\) 以及有向无限导数尾，逐纤维证明同一
个实坐标分量的 \(\partial_tB_+\) 在全部 8 片严格同号。于是 (2.1) 的平均
保持同号，得到

\[
\boxed{
B_+(R,y)\neq0,
\quad
\alpha\le R\le81/10,
\quad
7/8\le y<1.}
\tag{2.3}
\]

256/256 个叶纤维均为 `ZERO_FREE`，无未决或奇异层。最小选定分量余量为

\[
1.50866816669611726233017513598\times10^{-4},
\]

而 \(\partial_t\) 无限尾小于 \(5.73\times10^{-19}\)。独立
\((R,t)\) 矩形的实际 \(t/R\) 范围包含于 \([87/100,101/100]\)，已经在
程序中逐片 fail-closed 检查。

```text
SOURCE_SHA256 = 60998ba987f7f4f8adf76de9f5d942d17de9ebd1a6396df466aea0f121c54f18
CORE_EVALUATOR_SHA256 = 59df43c8f095c4c70aa50339c66fc54590bd68db16a0a85874f7602b5bb97c6a
RAW_SHA256 = 56e9c966f37d55fce58923ac67e898967168197837cf2ccbe1d2fc5ccf1a02b5
```

## 3. 原点求和级路线

令

\[
Q_n(z)=\sum_{m=0}^n\frac{(n+m)!}{m!(n-m)!}(z/2)^m.
\]

则

\[
h_n^{(1)}(t)=(-i)^{n+1}\frac{e^{it}}tQ_n(i/t),
\]

并且题面变换得到严格核验：

\[
\Phi_\sigma(R,t):=te^{-it}B_\sigma(R,t/R)
=te^{i(\sigma-1)t}
+i\sum_{n\ge0}(2n+1)\sigma^nq_n(R)Q_n(i/t).
\tag{3.1}
\]

进一步定义

\[
z_\sigma=\frac{i\sigma R^2}{t},
\qquad
A_n(R,t)=e^{-iR}\,{}_0F_1\!\left(;n+\frac32;-\frac{R^2}{4}\right)
\frac{P_n(t)}{P_n(R)},
\]

其中

\[
P_n(x)=\frac{Q_n(i/x)}{(2n-1)!!(i/x)^n},
\]

其中
\({}_0F_1(;n+\tfrac32;-R^2/4)=(2n+1)!!R^{-n}j_n(R)\)。

得到非截断的精确归一化式

\[
\boxed{
\Phi_\sigma(R,t)
=te^{i(\sigma-1)t}
-R\sum_{n\ge0}\frac{z_\sigma^n}{(2n-1)!!}A_n(R,t).}
\tag{3.2}
\]

对每个 \(t\ge\varepsilon>0\)，(3.2) 及任意有限阶导数局部一致收敛。
但任何固定截断的尾比

\[
q_N(R,t)=\frac{R^2}{t(2N+1)}
\]

在 \(t\downarrow0\) 发散。

形式主模型

\[
F(z)=\sum_{n\ge0}\frac{z^n}{(2n-1)!!}
=1+\sqrt{\frac{\pi z}{2}}e^{z/2}\operatorname{erf}\sqrt{z/2}
\]

沿 \(z=iX\) 只有代数大小，但逐项 \(O(1/n)\) 误差的绝对和为指数大小。
因此

\[
A_n=e^{-it}(1+O(n^{-1}))
\not\Longrightarrow
\Phi_+=t-Re^{-it}F(iR^2/t)(1+o(1)).
\tag{3.3}
\]

Sommerfeld--Watson 变形还必须完整处理变形轮廓跨过或包围的
\(H_\nu^{(1)}(R)=0\) order-plane Regge 极点、留数和无穷弧。目前没有
统一的有向分类。因此未得到题面要求的 \(t_0,m_0\)：

\[
\boxed{E_{\rm origin}\text{ 保持 UNRESOLVED}.}
\tag{3.4}
\]

## 4. 固定 \(I_{R_*}\) 的最高优先级结果

冻结中央 atlas 已排除

\[
B_+(R,y)=0,
\qquad (R,y)\in I_{R_*}\times[1/8,7/8],
\]

而新定理 (2.3) 排除

\[
(R,y)\in I_{R_*}\times[7/8,1).
\]

高精度构造搜索在中心半径上以 \(x=1/y\) 扫描
\(8\le x\le1000\)（即 \(10^{-3}\le y\le1/8\)），未发现正轴候选；
上端还扫描到 \(1-y=10^{-30}\)。另有有限网格在全 \(R\)-域扫到
\(y=0.002\)，同样未生成候选。这些仅为候选生成，不是区间覆盖。故

\[
I_{R_*}\times(0,1/8)
\]

仍未认证，固定半径全纤维也仍为 `UNRESOLVED`。

## 5. 有限半径合并裁决

| 区域 | 正轴 | 负轴 | 认证含义 |
|---|---:|---:|---|
| \(C=[\alpha,8.1]\times[1/8,7/8]\) | `ZERO_FREE` | `UNIQUE_REGULAR_ROOT` | ROUND018 冻结的唯一根 |
| \(E_{\rm boundary}=[\alpha,8.1]\times(7/8,1)\) | `ZERO_FREE` | `UNRESOLVED` | 负轴由正轴优先门未打开 |
| \(E_{\rm origin}=[\alpha,8.1]\times(0,1/8)\) | `UNRESOLVED` | `UNRESOLVED` | 正轴求和级余项缺失；负轴未打开 |

因此

\[
Z_+^{D_{\rm fin}}
=Z_+^{E_{\rm origin}}
\quad\text{仍未决定},
\]

且

\[
\pi_R(Z_+^{D_{\rm fin}})\cap\pi_R(Z_-^{D_{\rm fin}})
\]

不能提升为空，也没有认证配对根。最终状态只能是

\[
\boxed{\texttt{EXECUTED_ENDPOINT_CHECKPOINT}.}
\]

两名全新非作者敌意审计员已分别从定义重推数学链、重放源码/raw
并检查全覆盖；修复一个非承重 Watson 定义缺口和一个标签字面问题后，
最终均返回 `PASS`。

## 6. 公式来源与边界

球 Bessel/Hankel 的有限式、Wronskian 与导数递推分别由
[DLMF §10.49](https://dlmf.nist.gov/10.49)、
[§10.50](https://dlmf.nist.gov/10.50)、
[§10.51](https://dlmf.nist.gov/10.51) 支持。Nussenzveig 的球散射工作使用
modified Watson transformation，说明 Regge-pole 分支是同一经典结构；它并
不直接给出本任务所需的 \(R\in[\alpha,8.1]\)、\(t\downarrow0\) 有向统一
余项。后一句是对当前依赖缺口的判断，不是文献中的定理。

```mermaid
flowchart TD
    C["Frozen central atlas"] --> P["Positive central strip empty"]
    D["Exact boundary deflation"] --> E["Positive boundary strip empty"]
    O["Exact origin resummation"] --> G["Stokes / Regge remainder open"]
    P --> M["Finite-radius merge"]
    E --> M
    G --> U["Origin strip unresolved"]
    U --> M
    M --> S["EXECUTED_ENDPOINT_CHECKPOINT"]
```
