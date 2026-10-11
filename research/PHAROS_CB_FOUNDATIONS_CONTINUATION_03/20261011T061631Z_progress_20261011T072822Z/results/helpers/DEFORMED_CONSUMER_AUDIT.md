# Deformed angular-space consumer：有界原生建议审查

审查者：Pharos native helper **sub13**，execution_backend: **PHAROS**。
性质：**AUTHOR-EXPOSED NATIVE ADVICE / UNVERIFIED**。先读了作者论证，随后核查历史原证明；不属于任何一次 fresh nonauthor reconstruction，**final-review credit = 0**。没有 fact_submit、验证请求、助手、数学计算或模型变更。

项目根固定为 `/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z`。下文项目相对路径均以此为根。

- native actor home：`subagents/sub13/`；conversation home：`subagents/sub13/.codex-home/`。
- 实际 native log：`subagents/sub13/logs/20261011T151215.log`。
- 首次工具时钟：2026-10-11 07:12:29 UTC；本次按更早的 launch + 780 秒期限工作，不使用剩余阶段时间延长本次调用。
- 同一阶段截止：2026-10-11 14:21:05.888300 UTC；reserve：14:18:05.888300 UTC。未创建或改动任何 Goal/stage。

## 结论及需要的修补

**MAIN_02 的主体条件消费者成立；发现一个局部可修复错误，未发现稀疏投影、有限核处理或物理源端论证的承重错误。** MAIN_01 的 X 传播论证在所列解析值域条件下也成立。这里的“成立”只是本次建议审查判断，不是原生接受或项目事实。

确切修补在 MAIN_02 第76–80行：不能任选单位 `f0 in H_S` 后就断言 `g-f0` 光滑。无限维 H_S 中的一般 L² 元素未必光滑。应明确选取 `n0 in S` 并令 `f0(theta)=exp(i n0 theta)`（归一化圆测度下范数为1）。取一个补集有非空内部的弧 I，再选非零光滑 bump g 支撑于补弧，原秩一反检验即完全成立。S 为空时本来就不需要该反检验。

另有两点应在正式陈述中写明：轴向向量 `a` 取单位向量，否则第66行的正交投影公式需除以 `|a|²`；第70行的圈上 L² 使用第7行的角向归一化测度，而非物理弧长测度。第17行用 `I+P_S K` 可逆替代小范数条件时，**仍须保留 `0 notin S`**。

## 核查范围与原始材料

| 实际读取对象 | 精确范围及本次用途 |
|---|---|
| `PROBLEM.md` | 1–63，全文，首先读取 |
| `OPERATOR.md` | 1–30，全文 |
| `AGENTS.md` | 1–424；用户完整合同及本地读取，后段279–424另行完整回读 |
| `LIVE_STAGE.json` | 1–26，全文 |
| `expert_guidance/GUIDANCE.md` | 1–35，本次读取版本 |
| `stages/20261011T061631Z/control/HELPER_CONSUMER_AUDIT.md` | 1–11，全文 |
| `stages/20261011T061631Z/math-main/MAIN_02_DEFORMED_SPACE_SOURCE_CONSUMER.md` | **1–88，全文逐段审查** |
| `stages/20261011T061631Z/math-main/MAIN_01_RESTRICTION_AND_COMMUTATOR.md` | 1–49全文读取；承重审查限于X部分5–23，N部分不作本次独立验证 |
| 下述C076 `SUBMITTED_PROOF.md` | **1–181**定向完整回读；核心§§1–3为5–90；§§4–7仅用于旧新机制比较。未核查两个完整附录，不借其旧 verdict 作前提 |
| 同目录 `SUBMITTED_STATEMENT.md` | 1–70，全文 |
| `stages/20261011T061631Z/results/max2/round7/COUPLING_WORKING.md` | 1–192，当时版本全文读取；仅了解接口，不重做整条耦合推导 |
| `stages/20261011T061631Z/materials/task_packet/catalog/C065_C121.json` | 328–368，定位C076固定原件及范围，不把catalog/RESULT当证明 |

C076 原件为项目内：

`stages/20261011T061631Z/materials/sources/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_076/phase070/SUBMITTED_PROOF.md`。

原件固定 ref 为 `35219379611d7b9d278a77239e939e99072511fc`。初始批量请求过旧 RESEARCH_REVIEW/SOURCE_MAP 和较长的原证明输出，但出现截断；这些批量输出**不计作额外全文审查**。上述定向回读才是本结论依据。只另查了 [NIST DLMF 10.9.2](https://dlmf.nist.gov/10.9.E2) 的整数阶积分公式；Bessel 识别无误，但下述估计不依赖其渐近定理。

审查时字节绑定（SHA-256）：

```text
MAIN_02  34c5b64614221ac2df2a6f20a541ce0da8c57882f6ee6b525d22b1f89c54564e
MAIN_01  730233ef519d50fafa2301a69b260684d6152c5e2855085547201a96a0045037
COUPLING_WORKING  d214be5fcf1c7d2a8aae084495328f66e38ad6eddb01861df8922ea2652b91c6
C076 proof  fb5896c32a9b9c28fa7b926adf886c782599e5f99a4e136fe35fe9e24510feeb
```

## 稀疏振荡投影：两侧转折与无限尾项

令 `f_t(theta)=exp(i t cos theta)`，全部范数用 `dtheta/(2pi)`。尾部间隔趋于无穷推出 `N_S(t)=#(S intersect [-t,t])=o(t)`：先固定间隔 M，删除有限首部，再用 `2t/M+O(1)` 计数，依次令 t、M 趋于无穷。

固定 `0<epsilon<1/4`。在 `|n| <= (1-epsilon)t`，归一化相位的两个驻点二阶导数绝对值至少 `sqrt(2epsilon-epsilon²)`。作者的驻点邻域/单调导数分割给出统一 `|c_n(t)| <= C_epsilon t^(-1/2)`；圆端点只增加有限个分割段，不改变界。因此中心部分的平方和至多 `C_epsilon N_S(t)/t -> 0`。

不能把该界延至 `n approximately +/-t`。作者的 cutoff 正好处理了这两个转折区：`1-chi_epsilon` 支撑于 `|sin theta| > 1-3epsilon`，在 `+pi/2` 和 `-pi/2` 两处的总测度为 `O(sqrt(epsilon))`，所以剩余函数的 L² 范数为 `O(epsilon^(1/4))`。

在 `chi_epsilon` 的支撑上，若 `|n| >= (1-epsilon)t`，令

```text
a_n = |n|-(1-2epsilon)t > 0.
```

一次分部积分的两项分别受 `||chi'||_1/a_n` 和 `t||chi||_1/a_n²` 控制。在从阈值到 `2t` 的两侧频带，`a_n >= epsilon t`；在 `|n| >= 2t` 的无限尾部，`a_n >= |n|/2`。故全过程统一有

```text
|Fourier_n(chi_epsilon f_t)| <= C_epsilon/(t+|n|),
sum_{|n| >= (1-epsilon)t} |Fourier_n(chi_epsilon f_t)|² <= C_epsilon/t.
```

周期性使边界项相消；相位导数可能为零的区间上 cutoff 已恒为零，故不会暗中除零。该求和是**整个双侧无限尾部**，没有有限模态截断。

合并即有

```text
||P_S f_t|| <= C_epsilon sqrt(N_S(t)/t)
                + C_epsilon t^(-1/2) + C epsilon^(1/4).
```

先固定 epsilon 令 t 趋于无穷，再令 epsilon 趋于零，得到投影趋零。每个固定 Fourier 系数趋零与范数有界还给出 `f_t weakly -> 0`。角度平移只给各系数乘单位相位，结论保持。

源端这部分实际只需 `N_S(t)=o(t)`。不能据此把后续短弧限制定理的强间隔假设也一起删掉。

## 紧扰动与有限核

`T=inclusion+K`，K 为**有界线性紧算子**，无需小范数或单射。核若无限维，核中正交单位列满足 `f_j=-Kf_j`，与紧性矛盾。在 `H_0=(ker T)^perp` 上，归一化列若满足 `Tf_j ->0`，取弱收敛子列后紧性使其强收敛至 `ker T intersect H_0` 中的单位向量，再次矛盾。因此最小原像算子 `B:M -> H_0` 有界，M 闭。

对 `h_t=B P_M f_t`，有界线性映射直接给出 `h_t weakly ->0`，紧性给出 `Kh_t ->0`。于是

```text
||P_M f_t||² = <P_S f_t,h_t> + <f_t,Kh_t> ->0.
```

故 `dist(f_t,M) ->1`。MAIN_02 的子列写法与这一更短的论证等价。有限核确已保留；不需要遗漏任何核方向来选取原像。

## 物理源返回与轴向例外

取单位 a、其正交平面中的正交单位基 e1,e2，并且 M 在同一固定柱坐标中**不随 rho,z 改变**。在 `x=o+rho(e1 cos theta+e2 sin theta)` 上，原入射严格是

```text
exp(ik d.o) exp(i k rho |d_perp| cos(theta-theta0)).
```

前因子模为1，因 M 是复线性空间不改变距离。障碍有界保证所有足够大的整圆位于实际外域；完整 FF4 出射余项在角向 L² 中为 `O(rho^(-1))`。若实际 U 的整圆迹均属于 M，非轴向时即与距离趋于1矛盾。保留了原 k、d、单位振幅、中心相位及完整散射响应。

轴向时入射迹是固定非零常数，闭性只推出 `1 in M`。所以排除所有方向必须另付 `1 notin M`。在 `0 notin S` 下，`Tf=1` 投影到 H_S 给 `(I+P_S K)f=0`；该算子可逆即可排除，`||K||<1` 是充分条件。

紧性乃至解析值域本身不排除常数：若 `n0 in S`、`0 notin S`，取 `Kf=<f,e_n0>(1-e_n0)`，则 K 为有限秩解析值域算子而 `Te_n0=1`。这是范围条件的最小代数检验，不是物理构造。若删掉 `0 notin S`，连 K=0 都不能由可逆性推出常数排除。

## C076 依赖与解析传播

C076 §§1–3 的实际证明适用于这里所用的 S，归一化测度之差只改正数常数：

1. 光滑弧内权函数的 Fourier 系数以平方反比衰减，尾部 Gram 非对角行和由 `O(Delta^(-2))` 控制；短弧上尾部限制有下界。
2. 有限个平移差分消去首部，并避开可数个坏步长，证明恢复首部后限制仍无核。弱收敛加有限首部的强收敛恢复全空间下界。
3. 局部解析函数的高阶有限差分，通过同一个短弧下界控制全圆差分；Parseval/Fatou 给全局弱导数的阶乘界，Sobolev 和 Taylor 余项给全圆解析性。没有先假设无界微分保持范围。

若 Kf 对**每个** f 都全圆实解析，则 `g=Tf` 在某弧解析意味着 f 在该弧解析，故由上一步 f、g 都全圆解析。这证明 M 的短弧限制无核。紧性与最小原像的弱紧性，再结合 H_S 的短弧下界，给 M 的短弧下界；MAIN_01 第19行的反证过程完整。

统一阶乘界 `||partial^j Kf||_infinity <= C R^(-j) j! ||f||` 是足够条件，但这里的定性证明只需每个 Kf 具有全局解析代表以及 K 的 L² 紧性。

真实安全流体盒中，U 对 meridian 变量到 `L²(I)` 的映射实解析；这是在紧角区间上用联合实解析性的有限覆盖得到的范数解析性。限制值域闭，故其所有连续消去泛函在一个非空 meridian 开集上消失便在该连通盒中消失。相邻盒的辅助代表全圆解析，重叠弧上的相等才能延至下一个安全弧。最后用真实 G 去掉轴后的连通性，再在实际整圆上拼合。这个过程没有给材料内的 U 赋值，也无需绕材料的完整旋转轨道可达性。

传播初值必须是**一个非空开 collar/product 上实际角迹的范围关系**；单个边界 jet、有限阶消去或尚未收敛的形式级数不够。同一 M 必须贯穿全部盒。

经首节修补后，秩一光滑反检验也正确：`Tf0=g` 在 I 上消失；若 `f=a f0+h` 且 `h perpendicular f0`，则 `Tf=h+a g`。C076 无核限制保证非零 bump g 不属于 H_S，故 T 仍单射，但 M 的限制有非零核。由此确实不能将解析值域条件换成“紧且 C-infinity smoothing”。

## 当前重叠、实际价值与未付接口

已实际运行当前项目的 fact_search / gm_search。初始长连接返回工具错误，随后使用官方 `pharos mcp-call` 新会话恢复检索；这不是空命中。成功查询包含 `restriction Fourier sparse`、`sparse deformed`、`deformed space compact restriction MAIN_02`、`sparse`。其中 fact_search 的 `sparse deformed` 返回空结果；宽查询返回其他主题事实，未定位到匹配消费者。这个结论仅限该检索，不是穷尽或世界新颖性声明。

已 gm_get 全文读回：

- `46671ce24c34890e`：作者 main_agent 的 MAIN_01 未验证候选。
- `176f44457a3dd31a`：作者 main_agent 的 MAIN_02 未验证候选，正是本次审查对象。

两者都明确 `status=unverified, fact_id=null`。因此本报告不是另一个新消费者，也不把本次建议重复计为新事实。

相对实际读取的 C076，MAIN_01/02 允许角空间不再具有原始稀疏 Fourier 支撑，且不用旋转均值与完整 DtN 的交换性来消费源端。其紧扰动步骤是一个有内容的**抽象延伸**，不只是原 K=0 论证换名字。它适合作为正在进行的高阶壁耦合的条件接口；目前不能称为一般 X 的新桥。

COUPLING_WORKING 第77–78、167–178行正确保留了主要缺口：首阶谱条件只约束领先系数；原始 jet 的移频系数增长不能直接判定自然归一化后合成算子的紧性；形式自由系数也不等于实际收敛解存在。需要实际完整解族的一个固定角空间、收敛控制、解析值域和轴向常数排除，所有后继共振核均须保留。某个原始参数化的非紧移位至多否定该参数化，不能自动排除所有替代空间。

## 给 main 的一个具体下一推论

**先检验“同一个 M 包含实际全部角向 Taylor 系数”这一必要条件，而不只比较一个 jet 的系数大小。** 此建议仍是本次未验证数学建议，不是可引用前驱。

若在圆形安全 collar 内所有实际 U 的角迹属于同一个闭 M，则其 meridian 差商、导数和真实侧光滑极限也在 M 中。圆形共轭因子 `h^(1/2)` 与 theta 无关，所以这同样适用于 V 的各个法向齐次系数。

专取当前 probe 已列出的 `g1=0, g2=epsilon cos(r theta)`、`epsilon !=0` 情形：`V_n=A H_n` 强制 `A in M`；第98行的 `V_(n+4)` 减去属于 M 的 `A Q4`，在 `H_(n+4)` 不为零的真实侧方向读取，强制

```text
A(theta) cos(r theta) in M.
```

而对于任意候选 `M=(inclusion+K)H_S`，

```text
M intersect H_S^perp = T(ker(I+P_S K))
```

必为有限维，因为 `P_S K` 紧。这给出了一个不受原始 jet 大小归一化影响的必要检验：**如果**实际收敛 germ 空间实现无限多个不同的领先频率 `+/-m` 属于 S，那么固定 r 的这些 sideband 在充分大的尾部全部落在 S 外，且可取线性无关子列；它们全在 M 会违反上述有限维性。

这里的条件不能省略：本次没有证明无限多个算术允许 m 被实际收敛 germs 实现；不能拿形式递推或纯 leading A 替代它；实际 A 的 `+m/-m` 混合也须保留。此检验只适用于主张统一服务该实际 germ 族的同一个 M；如果 M 只为一个给定物理 U 构造，不能把其他解的领先频率并入它。若只实现有限多个方向，该论证不否定消费者。请 main/max2 先判断这条必要条件能否在其**实际解空间**中适用；它直接检查“固定空间”接口，不要求重做整个消费者或启动独立谱研究。

## 交付边界

本次仅写本报告并发布一条披露 sub13 实际作者身份的 gm_add advice。官方恢复 CLI 将数据库 author 字段写为 main_agent；这只是工具通道标识，本报告和该条正文均明确真正审查者为 sub13。没有修改作者原稿、事实图、旧文件、Git、其他项目或 worker-local memory；没有联系外部人员。

即使 main 采用修补，本消费者仍需 worker 的精确证明生产和实际 native fact_submit 才能成为事实。main/helper 均未提交。一般 N、X、CB、SC 的解答状态没有因本报告改变。

建议发布回执：`gm_add` 于2026-10-11 07:22:59.675420 UTC 返回 **`9a5d3c28b77cb60a`**，kind=`direction`。已通过独立 `gm_get` 读回实际正文、sub13身份披露、`verifiable=false` 与 `fact_id=null`。交付核查时钟为07:23:06 UTC，在本次780秒上限内。
