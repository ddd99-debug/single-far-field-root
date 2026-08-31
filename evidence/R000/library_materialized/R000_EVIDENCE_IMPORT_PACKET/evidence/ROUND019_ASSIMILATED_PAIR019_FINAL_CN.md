# ROUND019 / PAIR019 最终同化主文件

```text
TASK = ASSIMILATE_PAIR019_FINAL
FINAL_DECISION = EXECUTED_ENDPOINT_CHECKPOINT
ROUND_PROMOTION = false
LOCAL_SUBTHEOREM_PROMOTION = true
FIRST_UNPROVED_ANALYTIC_ARROW = PAIR019_STOKES_DOUBLING
PAIR019_FINAL_MASTER_PRESENT = false
PA1 = NOT_TRIGGERED
PA2--PA4 = NOT_STARTED
ROUND020_HIGH_R_REQUEST = NOT_TRIGGERED
```

## 1. 同化裁决

PAIR019 没有认证同半径 paired root，也没有认证 finite-radius full-
\(y\) paired emptiness。因此本轮合法最终状态仍为
`EXECUTED_ENDPOINT_CHECKPOINT`，不能启动 PA1，不能生成 ROUND020
high-\(R\) Watson/Olver request，也不能启动 PA2--PA4。

本次同化保留了一条完整、独立可重放的局部公共依赖链：精确
Borel--Laplace 等式、精确 Stokes 分解、精确加权超几何表示、完整
\(I_{R_*}\) 上的全模 \(\rho\) 界，以及由此得到的高阶扇区
\(\exp(O(t^{-1/5}))\) 结构界。它们缩小了首个局部解析阻塞器，但没有
闭合原点 collar 或固定半径正轴全纤维。

## 2. 冻结继承链

唯一中央权威仍为
`ROUND018_ASSIMILATED_PAIR_CORE_AUDITED_CN.md`，SHA-256

```text
ae0529ef2eae2e44b145dbc13e391e82b6582b212a43fc5643f5931bc599f978
```

其冻结定理在

\[
C=[\alpha,81/10]\times[1/8,7/8]
\]

上为

\[
Z_+^C=\varnothing,
\qquad
Z_-^C=\{(R_*,y_*)\},
\]

其中负轴根唯一且正则。该 atlas 未被重开。

`ROUND019_FINITE_RADIUS_PA0_MASTER_CN.md` 的 SHA-256 为

```text
980e58264a2cdb31e5eec2db3871c2c31fe8afe1ea97f7bbb5e4ca881e5fe61b
```

其已冻结正轴边界定理为

\[
Z_+^{[\alpha,81/10]\times[7/8,1)}=\varnothing.
\]

边界源与 raw 的 SHA-256 分别为

```text
60998ba987f7f4f8adf76de9f5d942d17de9ebd1a6396df466aea0f121c54f18
56e9c966f37d55fce58923ac67e898967168197837cf2ccbe1d2fc5ccf1a02b5
```

所以不需要任何新推理即可保留

\[
Z_+^{[\alpha,81/10]\times[1/8,1)}=\varnothing,
\qquad
Z_+^{D_{\rm fin}}=Z_+^{E_{\rm origin}}.
\]

这里第二式只是集合恒等式；它没有分类
\(E_{\rm origin}=[\alpha,81/10]\times(0,1/8)\)。

## 3. 实际供应字节的边界

用户本次实际附加了五个文件；它们的重新计算 SHA-256 全部与声明
相符：

| 文件 | SHA-256 |
|---|---|
| `PAIR019_FINAL_DECISION.md` | `7494d53d38a8ad21ccbb1e7a8e3f5b4abed4e5df35094325e93ab32628215c91` |
| `PAIR019_REPLAY_MANIFEST.json` | `0d983f70c042cdba0255c048f064723f5130fc1913e1f539524aeb0da31c3b24` |
| `STOKES_DOMINANCE_ATTEMPT.md` | `57a73665334bd0b47ec0540dc102249c9eba85c7583f1f58db46e91428cd5c83` |
| `GLOBAL_PROMOTION_AUDIT.md` | `aec307e524179315be81e223861918e7a833e1e9301576d6adf556ab3395d3a1` |
| `round_manifest.json` | `e910d713fe144b87ab25b82be755e50c078474e4dd65c112ec46dec7f03047aa` |

任务指定的 `PAIR019_FINAL_MASTER.md` 没有提供，在当前工作区和持久文件
检索中均不存在，并且不在 46 项 replay manifest 中。不得把
`PAIR019_FINAL_DECISION.md` 静默改名为该 master。

46 项 replay manifest 中，当前可得到精确字节的列名工件只有 5 项：
先前冻结的 `PAIR019_REQUEST.md`，以及本次附加的 final decision、Stokes
report、global audit、round manifest。其余 41 项缺失。上传的 replay
manifest 本身按设计不在其 46 项清单中。因此下列原工作区陈述不进入
新证书链：`46/46 replay PASS`、`RETHLAS_LOCAL_323 = correct` 的
postfreeze 来源链、`RESUM019_*=3/REGGE019_*=0` 的目录事实，以及四个
`UNRESOLVED` 状态文件的实际字节存在性。

完整缺件与撤销账本见 `PAIR019_SUPPLIED_BYTE_LEDGER.md`。

## 4. 提升的精确解析链

### 4.1 点态精确 Borel--Laplace 等式

令 \(d_n=(2n-1)!!\)，并令

\[
A_n(R,t)=e^{-iR}\mathcal J_n(R)\frac{P_n(t)}{P_n(R)},
\qquad
\widehat S_{R,t}(\xi)=\sum_{n\ge0}A_n(R,t)\frac{(2\xi)^n}{(2n)!}.
\]

从冻结的 \(\Phi_\sigma\) 归一化可逐项得到

\[
\Phi_\sigma(R,t)=te^{i(\sigma-1)t}
-R\sum_{n\ge0}\frac{(i\sigma R^2/t)^n}{d_n}A_n(R,t).
\]

设 \(a=t/R^2>0\)。矩恒等式

\[
a\int_0^\infty e^{-as}\frac{(2i\sigma s)^n}{(2n)!}\,ds
=\frac{(i\sigma/a)^n}{d_n}
\]

与固定 \(t>0\) 时的绝对收敛给出

\[
\boxed{
\Phi_\sigma(R,t)=te^{i(\sigma-1)t}
-Ra\int_0^\infty e^{-as}\widehat S_{R,t}(i\sigma s)\,ds.}
\]

这是对每个 \(t>0\) 的点态精确等式；它不包含
\(t\downarrow0\) 的统一定向余项。

### 4.2 精确 \(\rho\) 与 Stokes 分解

令 \(b_n=-y_n\)、\(\rho_n=j_n/b_n\)。则

\[
q_n=\frac{\rho_n}{\rho_n-i}
=i\rho_n+\rho_n^2-\frac{i\rho_n^3}{1+i\rho_n},
\]

并且

\[
\left|q_n-(i\rho_n+\rho_n^2)\right|
=\frac{|\rho_n|^3}{\sqrt{1+\rho_n^2}}\le |\rho_n|^3.
\]

精确定义

\[
S_{\rm r}(R,t)=\sum_{n\ge0}(2n+1)i^n
\Re q_n(R)\,h_n^{(1)}(t),
\]

\[
S_{\rm i}(R,t)=\sum_{n\ge0}(2n+1)i^n
i\Im q_n(R)\,h_n^{(1)}(t),
\]

\[
S_{\rm c}(R,t)=\sum_{n\ge0}(2n+1)i^n
\overline{q_n(R)}\,h_n^{(1)}(t)
=S_{\rm r}(R,t)-S_{\rm i}(R,t).
\]

于是相位与符号的直接代数给出

\[
\boxed{B_+(R,t/R)=e^{it}-2S_{\rm r}(R,t)+S_{\rm c}(R,t).}
\]

令

\[
F_n(R,t)=e^{it}\mathcal J_n(R)^2
\frac{P_n(t)}{|P_n(R)|^2},
\qquad
G_n(R,t)=e^{i(R+t)}\mathcal J_n(R)
\frac{P_n(t)}{\overline{P_n(R)}}.
\]

两项的精确加权形式为

\[
S_{\rm r}=-i\frac{R^2}{t}\sum_{n\ge0}
\frac{(iR^4/(8t))^n}{(1/2)_n^2(3/2)_n}F_n(R,t),
\]

\[
S_{\rm c}=-\frac Rt\sum_{n\ge0}
\frac{(iR^2/t)^n}{(2n-1)!!}G_n(R,t).
\]

令 \(F_n=1\) 的纯模型恰为

\[
{}_1F_3\!\left(1;\tfrac12,\tfrac12,\tfrac32;w\right),
\]

并满足

\[
[\vartheta(\vartheta-\tfrac12)^2(\vartheta+\tfrac12)
-w(\vartheta+1)]H=0.
\]

这些是精确恒等式，不是 Stokes connection theorem。

### 4.3 独立全模 \(\rho\) 证书

所有区间运算保留精确有理半径盒

\[
I_{R_*}=\left[
\frac{19981334225831684834503985223286024829333264397753213}
{2500000000000000000000000000000000000000000000000000},
\frac{19981334225831684834503985223286024829333264397753287}
{2500000000000000000000000000000000000000000000000000}
\right].
\]

新 verifier 使用冻结的 384-bit Arb evaluator，直接验证

\[
0<\rho_n(R)<229/250,
\qquad 7\le n\le64,\quad R\in I_{R_*}.
\]

其端点 Arb 记录包括

\[
\rho_7\in
[0.915358438983233498238249024971013608212345810013
\ \pm 9.43\times10^{-49}].
\]

令

\[
\beta_n=\Re(e^{iR}P_n(R)),
\qquad
\lambda_n=\frac{R^{2n+1}}{(2n+1)!!(2n-1)!!}.
\]

区间种子满足 \(\beta_{63}>\beta_{64}>0\)，且

\[
\beta_{64}-\beta_{63}\frac{R^2}{2\cdot127}
>0.9617132818518853313203591962359816546>9/10.
\]

利用

\[
\beta_{n+1}=\beta_n-
\frac{R^2}{(2n-1)(2n+1)}\beta_{n-1},
\qquad
\sum_{n=64}^{\infty}\frac{R^2}{(2n-1)(2n+1)}
=\frac{R^2}{2\cdot127},
\]

可归纳得到 \(\beta_n>9/10\) 对所有 \(n\ge64\) 成立。
此时 \({}_0F_1\) 的交错项严格递减，所以
\(0<\mathcal J_n(R)\le1\)；并且

\[
\frac{\lambda_{n+1}}{\lambda_n}
=\frac{R^2}{(2n+1)(2n+3)}<1.
\]

因此有限前缀与解析尾桥共同认证

\[
\boxed{0<\rho_n(R)<229/250
\quad(R\in I_{R_*},\ n\ge7).}
\]

独立 verifier 与 raw 的 SHA-256 为

```text
d610c8c0ab401e39ff9504327bc3e0b33ea93441ac0dae64cffff5a8d268df0f
0f3153f78233af399571308d80c4b979c3cebe816c3bd81ebaaeccf51e33e529
```

同一命令连续重放得到相同 raw SHA。环境为 Python 3.12.13、
python-flint 0.7.1、FLINT 3.2.0；冻结 evaluator SHA-256 为
`59df43c8f095c4c70aa50339c66fc54590bd68db16a0a85874f7602b5bb97c6a`。

### 4.4 高阶扇区的结构界

定义

\[
E_{64:\infty}(R,t):=
\sum_{n\ge64}(2n+1)|h_n^{(1)}(t)|
\left|q_n-(i\rho_n+\rho_n^2)\right|.
\]

令 \(R_U:=\sup I_{R_*}\)。由全模 \(\rho\) 界与精确三次余项可得，
对所有 \(R\in I_{R_*}\)、\(0<t\le1\) 一致成立

\[
E_{64:\infty}\le
\left(\frac{10}{9}\right)^3e\frac{R_U^3}{t}
{}_1F_5\!\left(
1;\tfrac12,\tfrac12,\tfrac12,\tfrac32,\tfrac32;
\frac{R_U^6}{32t}\right).
\]

再用

\[
\frac{(1/2)_n}{n!}
=\frac{\binom{2n}{n}}{4^n}\ge\frac1{2n+1},
\quad (3/2)_n\ge n!,
\quad (2n+1)^3\le27^n,
\]

得到

\[
E_{64:\infty}\le
\left(\frac{10}{9}\right)^3e\frac{R_U^3}{t}
\exp\!\left[5\left(\frac{27R_U^6}{32t}\right)^{1/5}\right].
\]

因此高阶 \(\rho\) 扇区具有
\(\exp(O(t^{-1/5}))\) 的统一结构界，不是首个解析阻塞器。上传物
没有给出原工作区低模 raw，故不提升
`C_low=13552985.459...` 或 `398498` 的数值认证；有限低模仅保留“存在
显式代数界”的非数值事实。

## 5. 撤销、降级与保留

以下记录全部保留，但不得作为新定理的承重箭头：

1. 预冻结错误不等式 \((1/2)_n\ge n!/2\)；\(n=2\) 已反例。
2. 未证的 \(S_{\rm i}=o(S_{\rm r})\)；正确目标是
   \(S_{\rm c}=S_{\rm r}-S_{\rm i}\) 相对较小。
3. 固定 partial-wave cutoff、有限网格、逐项 \(O(1/n)\) 后绝对求和、
   codimension 捷径。
4. `PAIR019_H_RESUM_DIR` 与长 blocker 名称；它们仅是
   `PAIR019_STOKES_DOUBLING` 的历史别名。
5. frozen global audit 的 pre-8092 “不存在成功记录”状态，以及未提供
   postfreeze addendum 所声称的 `RETHLAS_LOCAL_323=correct`。
6. 46/46 replay、四个状态账本、三个 RESUM/零 REGGE 的字节存在性。
7. `round_manifest.json` 中指向旧
   `PAIR018_INDEPENDENT_CENTRAL_MASTER.md` 的
   `latest_verified_reference`；当前唯一继承权威是本文件第 2 节所列
   ROUND018 assimilated core。

这些降级不撤销冻结中央定理、冻结边界定理，也不撤销本次独立恢复的
局部解析链。

## 6. 精确第一未证箭头

当前第一未证解析箭头冻结为

```text
PAIR019_STOKES_DOUBLING
```

其精确命题是构造一个显式有理数 \(t_0>0\) 及定向界
\(M_2(t),M_c(t)\)，使

\[
|S_{\rm r}(R,t)|\ge M_2(t)>0,
\qquad
|S_{\rm c}(R,t)|\le M_c(t),
\]

\[
2M_2(t)-M_c(t)-1>0
\]

对所有 \(R\in I_{R_*}\)、\(0<t\le t_0\) 一致成立。缺少的两个承重
分量是精确加权 \(F_n\) 的统一定向鞍点余项，以及精确加权 \(G_n\)
的 lateral continued-fraction/Borel Stokes 上界。

范围必须保持局部：即使该箭头闭合，也只得到
\(I_{R_*}\times(0,t_0]\) 的正轴 collar。此后仍需执行
\(t_0\le t\le R/8\) 的紧过渡覆盖（顶边已由冻结中央定理排零），并且整个
\(R\in[\alpha,81/10]\) 的 origin strip 仍未分类。因此
`PAIR019_STOKES_DOUBLING` 是第一局部阻塞器，不是 finite-radius PA0
唯一剩余步骤。

## 7. 最终状态

```text
CENTRAL_COMPACT_THEOREM = FROZEN_UNCHANGED
POSITIVE_BOUNDARY_THEOREM = FROZEN_UNCHANGED
POSITIVE_ORIGIN_STRIP = UNRESOLVED
FIXED_IRSTAR_ORIGIN_FIBRE = UNRESOLVED
POSITIVE_FULL_FIBRE = UNRESOLVED
FINITE_RADIUS_PROJECTION_INTERSECTION = UNRESOLVED
CERTIFIED_POSITIVE_ROOT_OR_SINGULAR_OBJECT = NONE
CERTIFIED_SAME_R_PAIRED_ROOT = NONE
FINAL_DECISION = EXECUTED_ENDPOINT_CHECKPOINT
ROUND_PROMOTION = false
```
