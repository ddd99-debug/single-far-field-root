# ROUND018_ASSIMILATED_PAIR_CORE_AUDITED_CN

~~~text
TASK = ASSIMILATE_PAIR_FINAL / P0 CERTIFICATE-CORE REAUDIT
STATUS = CENTRAL_COMPACT_PAIRED_AXIS_EMPTY
PROJECT_STATUS = CHECKPOINT_NOT_GOAL_COMPLETE
AUDIT_STATUS = PASS_AFTER_NON_LOAD_BEARING_PROSE_REPAIR
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
CURRENT_STAGE = PA0 / REMAINING-DOMAIN SAME-R DUAL-AXIS GATE
NEW_ROUTE_FAMILIES = NONE

CORE_ZIP_SHA256 = a957ea2200c375544e26132e90de83c5e3e7f007a555b15fa07798758c98c740
PAIR_MASTER_SHA256 = 56c3cd92c7fa806f85c0889f850128a14b0ce47d5279398e0b6fe449e5cd4f2f
PRECORE_ROOT_DECISION = 535 UNRESOLVED PARENTS PER AXIS ON C
POSTCORE_DECISION = COMPLETE CENTRAL COMPACT ROOT ATLAS
TERMINAL_SCATTERING_DECISION = NOT ESTABLISHED
OUTER_SPHERE_GLOBAL_NO_SECOND_SHEET = NOT ESTABLISHED
~~~

## 0. 提升裁决

设 \(\alpha\) 为球 Bessel 函数 \(j_1\) 的首个正零点，并令

\[
B_\sigma(R,y)=e^{i\sigma Ry}
-\sum_{n\ge 0}(2n+1)(i\sigma)^n
\frac{j_n(R)}{h_n^{(1)}(R)}h_n^{(1)}(Ry),
\qquad \sigma\in\{-1,+1\},
\]

\[
C=[\alpha,81/10]\times[1/8,7/8],
\qquad
Z_\sigma^C=\{(R,y)\in C:B_\sigma(R,y)=0\}.
\]

在实际提供的 P0 certificate-core 字节、重新执行的区间程序和两份新非作者审计
上，以下紧域定理的共同依赖链闭合：

\[
\boxed{Z_+^C=\varnothing},
\qquad
\boxed{Z_-^C=\{(R_*,y_*)\}},
\tag{0.1}
\]

其中唯一负轴零点正则。因此

\[
\boxed{\pi_R(Z_+^C)\cap\pi_R(Z_-^C)=\varnothing}.
\tag{0.2}
\]

故此前因 source/raw 缺失而拒绝的 `CENTRAL_COMPACT_PAIRED_AXIS_EMPTY` 现在提升。
这不是全局 PA0，也不是外球全局无第二零面，更不是终局唯一性或反例。

~~~mermaid
flowchart LR
    Z[ZIP 原始字节与 298 个内部哈希] --> S[物理公式、导数与全模态尾]
    S --> P[593 父盒闭分割]
    P --> U[535 父盒 / 123509 叶双轴排零]
    P --> H[57 父盒 / 86 叶双轴排零]
    P --> K[row 426: 唯一正则 B- 根且 B+ 排零]
    U --> A[完整紧域根 atlas]
    H --> A
    K --> A
    A --> E[Z+ 为空，same-R 投影交为空]
    E --> R[继续既有 PA0 剩余域]
~~~

## 1. 完整公共依赖链

### 1.1 物理场与规范

平面波展开和外球声软条件给出

\[
u_R(r,\mu)=e^{ir\mu}
-\sum_{n\ge0}(2n+1)i^n
\frac{j_n(R)}{h_n^{(1)}(R)}h_n^{(1)}(r)P_n(\mu).
\]

代入 \(P_n(\sigma)=\sigma^n\)、\(r=Ry\) 即得上式的 \(B_\sigma\)。负轴
按 \((-i)^n\) 和 \(e^{-iRy}\) 直接计算，没有把正轴无条件共轭化。实轴
Wronskian 排除 \(h_n^{(1)}(R)=0\)，并给出

\[
\left(\frac{j_n}{h_n^{(1)}}\right)'(R)
=-\frac{i}{R^2h_n^{(1)}(R)^2}.
\]

固定 \(y\) 的 \(R\)-导数以及一、二阶 \((R,y)\) 导数均由链式法则重导，
与 hash-pinned evaluator 一致。

### 1.2 \(\alpha\) 与父盒闭分割

有理端点

\[
\alpha_L=\frac{561676182238633}{125000000000000},\qquad
\alpha_U=\frac{898681891581813}{200000000000000}
\]

满足

\[
\pi<\alpha_L<\alpha<\alpha_U<3\pi/2,
\quad
(\sin x-x\cos x)(\alpha_L)>0>(\sin x-x\cos x)(\alpha_U).
\]

由 \((\sin x-x\cos x)'=x\sin x\) 可知该括区锁定首个正零点。独立重放的
exact-Fraction/affine-\(\alpha\) 检查证明 593 个正宽闭父盒恰覆盖 \(C\)：

- 76 个 \(R\) 端点、14 个 \(y\) 端点；
- 无开二维间隙、无正面积重叠；
- 无闭竖边或顶点遗漏；
- 恰分成 535 个目标父盒、57 个历史双轴排零父盒和 row 426。

### 1.3 无限尾

正系数恒等式

\[
|h_n^{(1)}(x)|^2=x^{-2}\sum_{m=0}^n
\frac{(2m)!}{4^m(m!)^2}\frac{(n+m)!}{(n-m)!}x^{-2m}
\]

以及球 Bessel 级数给出

\[
\frac{|h_n^{(1)}(Ry)|}{|h_n^{(1)}(R)|}\le y^{-n-1},
\qquad
|j_n(R)|\le \frac{R^n}{(2n+1)!!}
\exp\!\left(\frac{R^2}{2(2n+3)}\right).
\]

在 \(R\le81/10\)、\(y\ge1/8\) 上，实际首个遗漏模态
\(N\in\{128,160,192\}\) 的 value、gradient 和 Hessian 六类几何尾均有
严格小于一的有理比率；最坏者已在 \(N=128\) 满足

\[
\rho_{S_2}=\frac{1347921}{5263360}<1.
\]

独立有理算术程序重新验证了三个 cutoff 的全精度 majorant。有限残差没有被
提升为全函数结论。

### 1.4 535 个目标父盒

七来源重组程序被重新执行。输出为 123,509 个闭叶盒；新生成的
`final_per_leaf_results.jsonl` 与包内 canonical target 逐字节相同：

~~~text
SHA256 = b392703aef90e590d9624bb4ffe68a92c4922c58117d46deee8f0e8b215ba8e4
ROWS = 123509
LABELS, EACH SIGN = 123509 ZERO_FREE
~~~

对应 row-binding 亦逐字节相同：

~~~text
SHA256 = 294e899e8bc77408aec72836454aa596e227984d75b818adc65292e4680ec923
~~~

独立矩形覆盖重放得到 535/535 父盒有叶片，并且 discarded parent、正宽
间隙、正面积重叠、闭共享边界失败、split genealogy 失败及显式开边界失败
全部为零。该报告与包内报告逐字节相同，SHA-256 为
`40d77663d265c0ed65cb4c0c3f62fbab4b89fa9a0fe0ea5541dde49dfe622fc8`。

### 1.5 57 个历史父盒

在本机以 python-flint 0.7.1 / FLINT 3.2.0、384-bit、\(N=160\) 重新执行：

~~~text
PARENTS = 57
LEAVES = 86
BOTH SIGNS ZERO_FREE = TRUE
EXACT COVERAGE = PASS
LEAF SHA256 = 3cb27eee8b07706acbfd02735f1db4a00cc5aebc8c2a72bb5a99749145b6c699
~~~

逐叶字节与原件完全相同。coverage JSON 仅因 LF/CRLF 不同而字节哈希不同，
解析后的数学对象完全相同。

### 1.6 row 426

在 768-bit、\(N=192\) 下重新执行全函数 Krawczyk evaluator。新旧 JSON
解析对象逐字段相同；字节差异仅为 LF/CRLF。Krawczyk image 为

\[
R_*\in[7.9925336903326739338015940893144099317333057591013
\mathbin{+/-}1.48\times10^{-50}],
\]

\[
y_*\in[0.14855566841314906866882081662894366907595686502982
\mathbin{+/-}3.19\times10^{-51}],
\]

并严格位于两个方向各宽 \(2\times10^{-30}\) 的 exact parent 内。全函数
Jacobian determinant 满足

\[
\det D(\Re B_-,\Im B_-)(X_{426})\subset
[1036155.1911520279790139274210306395,
 1036155.1911520279790139274241685659]\subset(0,\infty).
\]

故负轴根存在、盒内唯一且正则。同一父盒上

\[
\Re B_+(X_{426})\subset
[-390153.045839796022466671464676,
 -390153.040783896101476912198299],
\]

所以正轴无根。

### 1.7 奇异对象与投影

123,509 个目标叶和 86 个历史叶均以全函数某一实分量或虚分量严格排零；
row 426 的唯一零点具有非零 determinant。因此 \(C\) 内既无遗漏的正则根，
也无奇异根或正维公共零对象。由于 \(Z_+^C=\varnothing\)，(0.2) 不依赖
余维猜测，也不需要构造虚假的 paired product 候选盒。

最后用不导入项目模块的 fail-closed integrator 绑定分割、目标覆盖、七来源
重组、历史复放、serialized interval、row 426 与有理尾六个 gate；输出
`ok=true`、0 failures、decision `CENTRAL_COMPACT_PAIRED_AXIS_EMPTY`，SHA-256
为 `2add6d1fd10ac0cdf734d18bf24c5d4ba00d7b04bc5ac2e7f8d32810ed1bc409`。

## 2. 两份新非作者审计

### 审计 A：定义、特殊函数、尾与局部代数

~~~text
VERDICT = PASS_FOR_APPLIED_CORE_CERTIFICATE
FIRST_FALSE_LINE = PAIR018_INDEPENDENT_CENTRAL_MASTER.md:167
FIRST_UNPROVED_PROSE_ARROW = BIN018_TAIL_PROOF.md:45--49 omits q_N<1
FIRST_UNPROVED_ARROW_IN_APPLIED_COMPACT_CHAIN = NONE_AFTER_REPAIR
~~~

审计 A 独立重导物理公式、所有一二阶导数、六类尾、Taylor 分量排除、
Krawczyk 唯一性、奇异根排除和投影逻辑。

### 审计 B：字节、代码、覆盖和量词

审计 B 不把已有 PASS、哈希或同代码重放当作独立数学实现；其任务是检查
ZIP 安全性、source/raw 绑定、全覆盖和可复现性。其最终报告与本文件一起
冻结。它在获得隔离的 python-flint 0.7.1 / FLINT 3.2.0 后，独立复跑
123,595 叶断言、row 426、历史 86 叶、serialized interval checker 与 P0
integrator；全部通过。七来源的 49 个输入、7 个输出、source/environment 哈希
也闭合。其分层裁决为

~~~text
VERDICT = PASS_P0_THEOREM_ARITHMETIC_AND_COVERAGE_CHAIN
FULL_REGISTRY_PORTABLE_REPLAY = FAIL_SCOPE / NOT PACKAGED
FIRST_FALSE_LOAD_BEARING_LINE_IN_P0_CHAIN = NONE
~~~

修订机器审计 SHA-256 为
`3bb91e109bfc85861dd46a3f3eca8d623c27fa917d9e3e6f97bd67f6473aace9`。
两审计在 (0.1)--(0.2) 的 P0 核心定理状态上一致。

## 3. 撤销与修复

### 3.1 首个字面假命题

PAIR master 第 167 行无条件写

\[
|h_n'(x)|\le\frac{4n+1}{x}|h_n(x)|.
\]

它在 \(n=0\) 为假。正确的尾部版本是

\[
|h_n'|\le\left(1+\frac{n+1}{x}\right)|h_n|
\le\frac{4n+1}{x}|h_n|,
\qquad n\ge1,\quad x\le3n.
\]

本证书中 \(x\le8.1\)、尾模态 \(n\ge128\)，故实际应用有效。

### 3.2 首个漏写假设

`BIN018_TAIL_PROOF.md:45--49` 从相邻比推出几何尾时漏写 \(q_N<1\)。value
尾需 \(N\ge32\)，完整六尾需 \(N\ge34\)；实际三个 cutoff 全部安全，source
还以 `all_ratios_lt_one` fail-closed。

### 3.3 短十进制不是外包证书

PAIR master 的简写尾表有个别向下舍入；撤销“短表本身为 outward interval”
的说法。承重对象只能是 full-precision raw interval 和独立重算的有理上界。

### 3.4 保留的撤销

parent 424/428 的早期 root 标签继续撤销；只有最终精确细分后的零自由叶片
进入本次定理链。任何仅凭哈希、既有 PASS、有限网格或同代码 replay 推出
数学正确性的箭头也继续禁止。

## 4. P0 core 与 full registry 的边界

上传包是用户声明的 P0 certificate-core，不是 6,598-file full-registry
工作区。ZIP 中 299 个唯一 entry（298 个校验对象加根目录 `SHA256SUMS.txt`）
路径安全；ZIP 原始字节上 298/298 SHA-256 通过。P0 core 加上按 manifest
哈希恢复的三个刻意排除输入足以完成上述定理链：承重 source、raw、尾、
canonical leaves、coverage 和 row 426 在 core 内；authority request、父 atlas
与 master 是包外恢复字节。三者不能被误写成 ZIP 成员。

但原 `run_final_verification.ps1` 仍依赖完整 Windows 目录、外部 workspace/Rethlas
和未装入 P0 的 full-registry 文件。因此：

~~~text
P0_CORE_PLUS_RESTORED_EXCLUSIONS_THEOREM_CERTIFICATE = PASS
FULL_REGISTRY_REPLAY_FROM_THIS_ZIP_ALONE = NOT AVAILABLE BY DESIGN
FULL_REGISTRY_PASS_REPORTED_BY_SOURCE_WORKSPACE = NOT REVOKED, NOT REPLAYED HERE
~~~

一次审计期 `--help` 探测使解压副本中一个非承重 `.pyc` 被 Python 自动重写；
ZIP 原字节校验、全部 `.py`、source 和 raw 未变。该缓存文件不进入依赖链。

## 5. 与冻结 root 的比较

| 对象 | core 到达前 | core 审计后 |
|---|---|---|
| 593 父盒闭分割 | 已认证 | 保持 |
| 535 目标父盒/轴 | UNRESOLVED | 全部 ZERO_FREE |
| 57 历史父盒/轴 | ZERO_FREE | 独立复放保持 |
| row 426 负轴 | 一个正则根 | 更窄 Krawczyk 复算保持 |
| row 426 正轴 | 同盒排零 | 复算保持 |
| \(Z_+^C\) | 未决定 | 空集 |
| \(Z_-^C\) | 至少一个根 | 恰为一个正则根 |
| 紧域 same-\(R\) | 未决定 | 空交 |
| 全局 PA0 | 未决定 | 仍未决定 |

此前“缺实际工件，拒绝 PAIR 提升”的裁决在当时是正确的；本文件因新增实际
字节和新执行证据而取代它的当前状态，不回写历史判定。

## 6. 当前停止线与唯一续接

令

\[
D=\{(R,y):R>\alpha,\ 0<y<1\},
\qquad D_{\rm rem}=D\setminus C.
\]

~~~text
FIRST_FALSE_LOAD_BEARING_LINE_IN_PROMOTED_COMPACT_CHAIN = NONE
FIRST_UNPROVED_ARROW =
  CENTRAL-COMPACT CLASSIFICATION
  + PAIRED SAME-R CLASSIFICATION ON D_rem (INCLUDING CROSS-C COMBINATIONS)
  => GLOBAL PA0 DECISION.
~~~

只继续既有 PA0 路线在以下剩余区间的 same-\(R\) 双轴门：

1. \(\alpha<R\le81/10\) 的近轴/近球边界层
   \(y\in(0,1/8)\cup(7/8,1)\)；
2. \(R>81/10\)、\(0<y<1\)；
3. 与中央唯一负轴半径 \(R_*\) 的跨域正轴纤维配对。

在全局 PA0 未闭合前，不启动 PA1--PA4，不提升外球全局无第二零面，也不作
终局散射结论。
