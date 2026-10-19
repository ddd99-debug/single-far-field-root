# C149 输入基线：C148 冻结证据与准确接受范围

`EVIDENCE_REVIEW`。C148 的终场为 **CHECKPOINT**：没有取得完整旧零图册之外的新中部到达，没有新增原障碍物对排除，严格嵌套目标 $T_{QN}$ 与一般 CB 唯一性均未解决。本目录的 C149 新公式与任务设计不继承 C148 的原生接受。

## 1. 固定对象与本次阅读边界

仓库为私有 `ddd99-debug/single-far-field-root`。C148 activation 为 `20261019T021944Z`，固定归档基路径为：

```text
research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/
activations/20261019T021944Z/publication/archives/
```

| 对象 | 固定提交 | 该归档下的入口 |
|---|---|---|
| review_001 原冻结陈述 | `b18935befeb8a74ced54251279c6591db243fd32` | `candidate_001/files/math/review_001/STATEMENT.md` |
| review_002 拒绝及 review_003 修复冻结 | `8e5ab1ee65fbc335d128fa1d61ef7dcf75406c72` | `repair_001/files/math/review_003/PROOF_WITH_INLINE_DEPS.md` |
| 最终数学结果与 review_003 实际返回 | `29252d05f8344d57e94b74a4760a051f6b8f9752` | `final_001/files/math/RESULT.md` |
| 终场全索引与运行回执 | `66b6f9aa922e2ff17cd6c6816988565d06949bc7` | `final_receipt_001/files/delivery/OBJECT_INDEX.md` |

网页回读记录覆盖 **22 个所选对象**，其 UTF-8 字节数、SHA-256 与终场索引一致，Git blob SHA-1 与远端返回一致。本文件编写时对保存原件重新复算，22 项全部一致。终场索引有 **258 项**；这不等于已审计全部 258 文件、旧依赖或所有证明，也不是本地工作流的实时观察。

已完整阅读 [003 内联证明][proof3]，对照三次实际返回、冻结陈述及关键结果文档；评估摘要不代替原件。

## 2. 三次原生返回不能合并成一次笼统“通过”

| 冻结对象 | 实际返回及 run | 准确接受或拒绝范围 |
|---|---|---|
| review_001 | `correct`；`20261019T025103Z_4b46fbe43fb8` | 原 t 已是坐标方向时的指定局部源对／弦核障碍，保留完整 W 剪切、Z 系数、真实源重标记及严格余项。未证明原 017 有用到达、全壁全球首个事件或物理密度输运。 |
| review_002 | `wrong`；`20261019T030302Z_ed4ed51346fa` | 提交中的主要局部几何计算未被指出 critical error，但两项实际依赖缺失，使完整提交范围未通过。原件与拒绝保留，不追认接受。 |
| review_003 | `correct`；`20261019T031316Z_54cf26a70215` | 独立提交修复后的 R0–R2、D、N.1–N.6 及内联证据；接受限定的坐标方向早期切向／法向障碍、四源小复扰动障碍与有条件 centered 比较。 |

冻结陈述的“none／pending”是提交时的历史状态；后来实际返回记为 `correct`，但不改写冻结稿，也不覆盖后续作者分析。[001 返回][response1]、[002 拒绝][response2]、[003 返回][response3] 均保留。

### 2.1 review_002 的两项缺口

**第一项：中央源对时间 $s_a$ 未绑定。** 当时虽证明 $s_d<31/200$，但没有提供 $s_a$ 的积分、与 $5-2z^2+5z^4$ 的联系及中央对首碰身份。未供应的记号文件和旧 verdict 均不能补证。

修复 R1 定义真实正根 $x_c$、$s(u)=\int_0^u[P_1(x_c(q))]^{-1}dq$、$c=2^{-1/4}$ 与 $s_a=s(c)$，从实际中央轨迹证明指定对首碰身份，并推导

$$
s_a=\frac12\int_0^1(5-2z^2+5z^4)^{-1/2}\,dz
\ge\frac1{4\sqrt2}.
$$

**第二项：原 centered 017 身份及范围未绑定。** 必要原定义、$\theta=is$、积分正性及区间覆盖 $s_d$ 未提供，故 $B_d$ 的存在唯一及目标比较未证。

修复 R0/R2 限定真正的原 $\alpha=\beta=0$ 子情形，推出原 $t=e_3,\ell_0=0,\psi_0=1$，证明正根区间

$$
0\le B<B_z=\sqrt{(1+\sqrt5)/2},\qquad P_1>0,
$$

以及唯一原接触 $0<b<c$、原 $0<R_g<b$、$\theta=is$ 与唯一 $B_d\in(0,c)$。目标 $b+2R_g\ge B_z$ 时，只比较穿过 $B_d<B_z$ 的初段，不在正根端点外定义 $\theta$。这是独立依赖补证，不追认旧稿。

### 2.2 review_003 的实际字节绑定

保存的 `REQUEST.json` 只有 `statement` 与 `proof` 两个字段。其 statement 逐字等于冻结 `STATEMENT.md`，其 proof 逐字等于 `PROOF_WITH_INLINE_DEPS.md`。`ACTUAL_RESPONSE.json` 与 `NATIVE_VERIFICATION.json` 解析后完全相同，字节差异来自保存换行；两个文件分别有自己的准确哈希。`NATIVE_RETURN_BINDING.json` 的请求与原生返回哈希分别绑定下表对象。

| 对象 | 字节数 | SHA-256 |
|---|---:|---|
| review_003 `STATEMENT.md` | 3113 | `54cf26a702157c1180ff0ea87927e9447eff4b1d4bb8f1a268d9eb90edc09bbf` |
| review_003 `PROOF_WITH_INLINE_DEPS.md` | 32093 | `1353d0a9ceecd62a4b5461633554522b0e9a5909035ff0b00815fca680837c17` |
| review_003 `REQUEST.json` | 35735 | `3afa4b2ed78059b2caa1c05753b8e91867fb38354bfa0bdac7ab732cc7956a9d` |
| review_003 `ACTUAL_RESPONSE.json` | 2045 | `65fdab1de05cb6f5b53153f1b22c990cb83db4b8a5d5a15ef01ef0f37103648b` |
| review_003 `NATIVE_VERIFICATION.json` | 2043 | `bd8dd8b60274592f296676755ebb02321c824d05c27e7fe78da97e0de1098747` |
| review_001 `ACTUAL_RESPONSE.json` | 1655 | `086dfa63c2c3a89aca1f3e95cf0d033915c0b1b3157d4a1d9fc18daa054c7796` |
| review_002 `ACTUAL_RESPONSE.json` | 3198 | `7a21f5e00321b4f8c33a4b2b8b33702951814db3e45c2a8a8f0dc6dee4e70a3d` |

对应绑定位于最终数学包 `math/review_003/NATIVE_RETURN_BINDING.json`。原生 `correct` 是独立模型对确切范围的审查，不是 Lean、外部专家认证或完整猜想验证；C148 的 Horizon/Lean 登记为未运行。

## 3. C148 新数学的严格量词

几何要求原方向**已有** $t_2t_3=0$；固定四次式不任意旋转不变，不能重选原 t 套用。

在指定 W 的真实对角源轨道上，得到首个指定切向／法向平方零高度 $h_d=s_d/\psi_0$，且

$$
s_d<\frac{31}{200}<\frac1{4\sqrt2}\le s_a.
$$

因此该事件早于指定中央对跖源对碰撞；这里没有确定整个源壁的全球首次失效。事件处流及微分仍有限，$\det DF\ne0$、$\nabla P\ne0$，而 $\chi=(\nabla P)^2=0$。它是当前表示的真实几何障碍，不能直接升级成原物理场的不可去奇性。

对指定复合 $F=F^Z_\zeta\circ F^W_\tau$，冻结定理的量词为

$$
\forall\,\zeta:\ 0<|\zeta|\le\eta_N,
\quad\exists\,j\in\{1,2,3,4\},
\quad H(\zeta)\le h_d-\frac{c_N}{2\psi_0}|\zeta|^2<h_d.
$$

四族是原实壁上四个明确实源的共同实 W 重标记；保留完整 Z 加速度、余法向因子、二次形式凸包估计及统一四阶余项。$H$ 是这些指定局部零图高度的最小值，**不是已知的全壁全球首次高度，也不是实际场最大延拓高度**。结论阻止在指定局部积邻域内，从所有零图下方继续到 $\operatorname{Im}\tau\ge h_d$ 而保持所需法向／面积根。离开邻域的有限大绕行和一般非坐标方向均未分类。

原 centered 017 比较还要求 $\alpha=\beta=0$。此时 $C=0$，旧轮在 $C\ne0$ 下成立的远目标／完整场结论不适用。冻结的 $b+2R_g$ 是保留原半径的几何校准，不能因此登记其已越出完整旧图册或已被实际场到达。

一般 fixed-t 的作者根重建、作者小整壁盘、有限浮点扫描及其他未纳入冻结包的后续，保持 `AUTHOR_RESEARCH` 或诊断状态；扫描不能认证连续全壁余量。[最终数学报告][result] 对这些边界有明确登记。

## 4. C145–C148 的研究走势及第一条未证箭头

承接既有冻结基线：C145 完成首次源接触的局部完整双相跨越并保留非零补偿；C146 排除指定管内修补盖；C147 完成有限 G 源族和首次核接触绕行，未取得完整旧零域外到达；C148 收紧指定闭壁小扰动机制。此处不声称重新审计全部旧轮文件。

这些障碍应减少同型重复投入；它们没有闭合非局部箭头。有用路径上的两条物理残差、$\mathfrak S_3$ 全纯可逆性、空间跳跃及完整场胚桥接均未建立。

**第一条未证箭头仍是：构造通向完整旧零图册之外明确有用同 Q 片的有限整壁路径，并支付全部源对、切向、法向、面积、根与正尺度；或建立确实更宽的完整源表示。** 保留原目标、原双相完整场及标签。最终 `TASK_RESULT_MAP.json` 将新中部到达记为 false；未构造的到达不能预先定义为已知修正 $R_\sigma$。

C149 选择更宽表示入口：用已付实际源值研究双壁 Green 周期的有限传输。新内壁阈值、源链、补偿和特征检查均是待重建设计，须另行证明核验，不继承 C148 接受。

## 5. 冻结的运行观察与 C149 边界

C148 的[最终运行回执][ops]（`2026-10-19T03:25:05.968396+00:00`）记录：登记角色 terminal、自有模型进程未存活、原生核验在途为零、自有守护及归档进程关闭，旧 CB Goal 最后只读观察 paused。供应商内部不可见任务仍为 UNKNOWN。这些是**冻结的历史观察**，不是 C149 网页端实时重查。

用户已澄清 R008 误归属来自其执行失误；C149 使用独立的 owned activation 与自有角色登记保持项目边界，不再调查或操作另一项目。

发布提示词不改变 CHECKPOINT，也不自动启动本地 C149。

[proof3]: https://github.com/ddd99-debug/single-far-field-root/blob/8e5ab1ee65fbc335d128fa1d61ef7dcf75406c72/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/activations/20261019T021944Z/publication/archives/repair_001/files/math/review_003/PROOF_WITH_INLINE_DEPS.md
[response1]: https://github.com/ddd99-debug/single-far-field-root/blob/8e5ab1ee65fbc335d128fa1d61ef7dcf75406c72/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/activations/20261019T021944Z/publication/archives/repair_001/files/math/review_001/ACTUAL_RESPONSE.json
[response2]: https://github.com/ddd99-debug/single-far-field-root/blob/8e5ab1ee65fbc335d128fa1d61ef7dcf75406c72/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/activations/20261019T021944Z/publication/archives/repair_001/files/math/review_002/ACTUAL_RESPONSE.json
[response3]: https://github.com/ddd99-debug/single-far-field-root/blob/29252d05f8344d57e94b74a4760a051f6b8f9752/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/activations/20261019T021944Z/publication/archives/final_001/files/math/review_003/ACTUAL_RESPONSE.json
[result]: https://github.com/ddd99-debug/single-far-field-root/blob/29252d05f8344d57e94b74a4760a051f6b8f9752/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/activations/20261019T021944Z/publication/archives/final_001/files/math/RESULT.md
[ops]: https://github.com/ddd99-debug/single-far-field-root/blob/66b6f9aa922e2ff17cd6c6816988565d06949bc7/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_148/activations/20261019T021944Z/publication/archives/final_receipt_001/files/math/ops_final_006/FINAL_OPERATIONAL_RECEIPT.json
