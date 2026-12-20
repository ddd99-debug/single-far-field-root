# 审核对象、适用范围与勘误

**INCOMPLETE — OPEN · NOT_LEAN_FORMALIZED**。本页按实际提交的定理及证明划分证据。没有原题 YES 或 NO 候选，也没有原题全链通过的回执。原生审核采用 Rethlas 的非作者服务，作者互查、算术证书、浮点重跑和文件哈希各自独立记录。

## 双室的入射直线和真实返回

[定理](review-rooms/statement.md) · [整合全文](review-rooms/manuscript.md) · [原生结果](review-rooms/verification.json) · [绑定记录](review-rooms/binding.json) · [实际请求](review-rooms/request.json) · [服务输入](review-rooms/prompt.md) · [返回](review-rooms/return.json)

原生运行 `20261220T184146Z_24c0ec7b6650`，结论 **correct**。UTC 18:41:46–18:54:41。核对 §§1–12 和缩放。全文 SHA-256 为 `dc5d940da15afc7be96720b0f147c56ab3866d0a4a3447c2c344ff6882a59d13`。

* 原稿为[双室整合](author/rooms-integration.md)，送审时提取定理、调整定理包装和证明标题。可按[准备代码](checks/hm/serve_review.py)中的 prepare_rooms 复原。定理第 4 项的 (3) 是压力值域结论，和[任务](prompt.txt)中定义两个算子的 (3) 编号不同。
* 结论覆盖选定几何上的全部入射测度和每个正面积观测子集。没有把所有规定矩推广到无限阶。唯一匹配直线的确含反向原子，因而排除指定的一束纯平面。
* 单重性在 $H$，至少两个实偶方向在 $Q$。纯波两真实场在 $H$ 若相同会给出两个独立实 Dirichlet 态，故同场不可能。这个推论另用了向各自无穷远的唯一延拓及单位入射不衰减。它与匹配的实混合场在 $H$ 相同可以并存。

## 同一有限材料的全阶外圈与精确零曲线

[定理](review-loops/statement.md) · [整合全文](review-loops/manuscript.md) · [原生结果](review-loops/verification.json) · [绑定记录](review-loops/binding.json) · [实际请求](review-loops/request.json) · [服务输入](review-loops/prompt.md) · [返回](review-loops/return.json)

原生运行 `20261220T185840Z_8476a090b496`，结论 **correct**。UTC 18:58:40–19:13:44。全文 SHA-256 为 `7f98b0d96eb2f1cf67d51b7ec246c89c8e94166a3ed47f7caae08fd574900260`。

* [组装器](checks/hm/assemble_loops.py)从作者原稿抽出并补齐有限起点、误差、移位、低行和缩带极限。受审稿中的短文件名指文内分节。独审专门核对了实改形的两支角频率、(HL11) 中第 9 行负幂的抵消、重置系数时保留异号和单根、最后真实远场的否证。
* **节号勘误。** 在 (HT1) 后的第 1077 行，末句把第二次实角变换的出处写成 mirror-tree-angle.md §5。应读为本文 mirror-tree-angle.md §1 的 (TA1)（第 504–538 行）及 focus-jets.md §5 的首段（第 897–899 行）。在支撑区令第一次复化变换的角坐标再作实平移，去掉对应的角色因子。实平移的导数给去因子后的角导数。第 899 行已明示这一步。原生回执指出了同一处节号问题，未列为证明缺口。此处独立勘误，原送审字节不变。
* **内部编号。** (F17) 在第 502 行重新约定，见第 506–538 行。focus-jets.md §§3、4 是本文第 798、816 行明列的约定。§5 从第 897 行开始。(LC1)–(LC3) 合指第 1248–1254 行的实投影根提取。最后的混合与物理解区分见第 1336–1338 行。
* 本稿的混合边值问题使用单位纯入射。$e^{-i\ell}$ 只在构造局部实图时使用。此稿限定未钻孔的球树。没有审核[原始作者稿 §5](author/helix-loops.md)的 (Y28) 或把零曲线和钻孔全链同时实现的附加主张。

## 打孔前后的全局物理反查

审查对象是 HM115–119 的压力、回返、成孔与仿射代价原论证。[整合器](checks/hm/assemble_tree.py)复用相同的材料、完整球散射、室方程与符号，抽出全空间 Dirichlet 反检验所需的段落。这里只要求固定半径及 (DC1)，故存在性抽样可取固定光滑密度。该假设也适用于按它选择的聚焦装置。此稿不调用边缘迭代。

[定理](review-tree/statement.md) · [整合全文](review-tree/manuscript.md) · [实际请求](review-tree/request.json)

[原生结果](review-tree/verification.json) · [绑定记录](review-tree/binding.json) · [服务输入](review-tree/prompt.md) · [返回](review-tree/return.json)

原生运行 `20261220T191725Z_b9a86ea21265`，结论 **correct**。UTC 19:17:25–19:28:57。全文 SHA-256 为 `97c297a3d67b4f5929d29425e734529a9b11bbd0b90ddb3c15422f08d4e47d04`。

* **内部编号。** 文中的 (DC4)、(DC5) 分别在第 135、141 行命名。(F10)、(F11) 为第 265 行对 (DC1) 各条件的别称。(DC11) 在第 337 行指向第 378–388 行的耦合方程。(TS1)–(TS3) 合指第 339 行的容量极限和紧性比较，球面截断形式另见第 135 行。第 639–648 行直接证明符号及拼合，特别是缺陷式 (J4)。
* 钻孔前的压力比较允许完整复本征空间，孤立球本身共振也允许。远场平方差的极限有两组对角项，故系数为二。
* 钻孔版固定球半径 $a<\pi$，保留正室的谱隙前件。孔口算子变化为 $O(\epsilon^3)$，远端整面传递有指数上界。三项联合残差的下界不要求预设孔输入预算。单独正面残差的 $c\sqrt N$ 下界使用了正问题给出的真预算。
* 对每个固定正整数 $D$，沿定理中的序列，精确仿射修正的速度范数下确界严格大于 $R^D$。这既不证明存在这样的修正，也不对固定一件材料断言代价无穷。

## 固定 W5 上的真实一步形导

[定理](review-w5/statement.md) · [整合全文](review-w5/manuscript.md) · [组装](checks/hm/assemble_w5.py)

[原生结果](review-w5/verification.json) · [绑定记录](review-w5/binding.json) · [实际请求](review-w5/request.json) · [服务输入](review-w5/prompt.md) · [返回](review-w5/return.json)

原生运行 `20261220T192658Z_a5171803668b`，结论 **correct**。UTC 19:26:58–19:39:09。全文 SHA-256 为 `8c96d28687efc4f4eb9c58ce6689b14fe1713fd442130b7aeee0f6028d9e1f7e`。

独审的确切命题为该固定体上的实线性映射
$$
 (\lambda,h)\ \longmapsto\
 \left.\Re\big(\eta\,\partial_x(\lambda U_A+V_h)\big)\right|_P
$$
只有零核。这里 $\lambda\in\mathbb R$，$h$ 遍历整张真实壁的光滑实速度，$|\eta|=1$ 为任意常数，$P$ 为无界共同流体内任意非空镜面开片。取 $\lambda=1$ 就排除一次精确消残差。另一个通过负圈排除压力传递的作者证明及全部浮点计算均不在这份回执中。

保留物理尺度八的原始 W5，两侧都使用原正弦项。这里不采用 W6 的直接重叠论证。第 1 步由 (8) 在无界分支上消去出射差，得到 (10)。第 2 步沿外领圈把比较场在真实可见重叠上合并，Green 核使用的是 (J3) 的整个投影线段。第 3 步单独延拓真实压力，(T7) 先对含动端点的全积分作角向求导。第 4 步在 (J6) 的三段路径上比较，保留对数行，最终使用 $J$ 偶的**真实场**排除非零投影。速度本身不需对称或解析。这个结论只检测一次线性修正，不能代替大幅非线性改形后的物理验证。

## 两份证明能否应用到同一件钻孔材料

[同体声明](review-same-02/statement.md) · [完整修订稿](review-same-02/manuscript.md) · [复审请求](review-same-02/request.json) · [修订程序](checks/hm/assemble_same_revision.py)

**首稿已被驳回。** [首稿](review-same/manuscript.md) · [原始请求](review-same/request.json) · [重建程序](checks/hm/assemble_same.py) · [驳回及修订建议](review-same/verification.json) · [绑定](review-same/binding.json) · [输入](review-same/prompt.md) · [返回](review-same/return.json)

原生运行 `20261220T194256Z_ccaf4512bac2`，结论 **wrong**。UTC 19:42:56–19:54:23。首稿 SHA-256 为 `d3c62006248630fcc6f593117db21117d8f1a6b9ecacb17689f33b3a1c0c3126`。两处错误均已按数学内容逐项复算，复审保留同一声明。原始服务输入带有包装行。回执的第 1444、2029 行分别对应首稿正文的第 1430、2015 行。

* 全局原稿第 124 行的球面乘子以 $k=1$ 为前件。首稿换到一般模型波数时遗漏了该处。对半径 $R$ 上的第 $l$ 阶模，外区径向因子是 $h_l^{(1)}(kr)/h_l^{(1)}(kR)$，故乘子必须为 $k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)$。零阶立即给 $ik-1/R$。截断双线性形式、入射端负载和出射延拓使用同一算子。
* 首稿从[钻孔作者稿](author/helix-tunnel.md)第 54 行沿用了把 (Y19) 写为失败项的错误措辞。应当是 (Y18) 覆盖真实输入，(Y19) 给出预算球内正面压力残差至少为 $c\sqrt N/2$，**(Y17) 第二个等式失败**。三式联合下界另由 (J4) 得到。作者原件与被驳回稿均保持原字节，此处及修订稿给出订正。

[复审结果](review-same-02/verification.json) · [绑定](review-same-02/binding.json) · [输入](review-same-02/prompt.md) · [返回](review-same-02/return.json)

原生复审运行 `20261220T195449Z_ccaf4512bac2`，结论 **correct**。UTC 19:54:49–20:09:32。修订全文 SHA-256 为 `81002153e47f52a9cab3308e37253b7fef01e93aab1d05dfa710a6a380506565`。复审确认了同一件钻孔材料上的局部与全局结论。秩二是指三维流体中实、虚部组成的映射的微分秩。正面单项与三项联合的输入范围不同。

这次复核针对第 400 分钟之前已有的[钻孔稿 §4](author/helix-tunnel.md)、[零曲线稿 §1、§4](author/helix-loops.md)和[选参核对 §6](author/rooms-global-check.md)。前两件球树定理各自的声明没有给出它们的存在量词可以合并的结论。同体稿的第 28–1344 行和第 1345–2000 行保留所需的局部、全局推导。第 2001 行起处理约束的交集。与两份原独审输入对照时，须注意以下改动。

1. 沿用外圈半径一的局部模型，取 $k^2=1/\sqrt{2}$ 即可。全局稿原用 $k=1$，同体稿将室弱式的质量项写成 $-k^2w\bar v$，强制性平移加 $1+k^2$ 倍质量。仍用单位阻抗。保持镜像关系，局部消旋扰动不强加 $J$ 偶。
2. 全局原稿明列负侧中央图为控制区。这里在同一外圈两侧保留小的 $C^2$ 余量。两张穿越壁可用一个径向坐标变化拉回，远端球和孔不动。正侧补图会改变真实包络解。全局压力下界必须对整个小族一致，不能把补图前的 $\beta$ 代入补图后的方程。
3. 真孔的额外混合域包括有边界 $\Sigma_+$ 的部分。混合解要重求。在两张共有图中对同一弱载荷取差，局部能量估计把体积收敛提升到指定图内的算子范数收敛。这样才可以在已选有孔材料上重做局部求解。对全部域的算子范数没有相应断言。
4. 这里只涉及重合实验中已有的局部与全局压力检验。全局稿的仿射代价另按其原始范围阅读。钻孔后 $\Sigma_+$ 上的必要零值是混合边界数据的一部分，法导尚须与真实 $\beta_+$ 相合。混合问题本身不会给出这种相合。

## 容易混入结论的旧版本

[作者索引](author-index.md)和[文件表](author-files.tsv)覆盖各原生作者目录。以下五份带 before 字样的稿件只保留作对照。另有[中间版本](versions/)以内容摘要的前十二位作后缀，一律不代替受审稿或最新版。

| 历史版本 | 采用版本 | 订正点 |
| --- | --- | --- |
| [势核旧稿](author/diamond-node-before-factor.md) | [导数及三次项](author/diamond-node.md) | 两轴势导数为 $T,-iT$，原式差一倍，三次积分项随之变化 |
| [符号旧稿](author/rim-wave-before-angle-fix.md) | [负角旋转](author/rim-wave.md) | 轮廓转角取 $-.33$，须连同圆弧端点检验实部符号 |
| [GF7 旧稿](author/gate-turn-free-before-gf7.md) | [GF7 订正](author/gate-turn-free.md) | 二阶的 $P_0A/8$ 被抵消，后面的检验须用修订式 |
| [选参旧稿](author/helix-start-before-order.md) | [有限起点](author/helix-start.md) | 先固定十行所需的导数阶数，选 $K$ 后才固定参考波和相应估计常数 |
| [带隙旧稿](author/helix-loops-before-gaps.md) | [单根和异号](author/helix-loops.md) | 两条带边上非零不排除中间额外零点，相邻选中带之间每条子午线还有零点 |

## 回执、检索与证据等级

* [环境快照](scope.json)保留 Rethlas 作者端与本地审核端的版本差异。本轮没有运行 Horizon、Lean 或 mathlib。每次送审使用新的原生问题标识。原始定理、证明、请求、实际输入、原生 verification.json、返回正文、接口返回及绑定记录按各自目录归档。绑定记录另记本地原生日志的摘要。整合稿为审核对象，不能把结论推及它引用或改写过的整个目录。
* [作者侧检索](retrieval/hm/)保留 26 份查询结果，其中 6 份 HTTP 500、2 份超时。这些失败没有解释为不存在相关定理。初始四份回执也各自注明补充检索错误及网页核对。是否使用一项前件，以相应证明中的确切假设为准。
* [coverage 复算](author/coverage-audit.md)是作者侧交叉核对，包含强压力和两侧片面积步骤。旧 [HT 独审](baseline/HT-verification.json)的对象为共中心正径向图的必要条件。(164)、(170) 均没有从该回执获得独审等级。
* [主账本](native/hm/)、[压力与几何](native/hm-mirror/)、[室响应](native/hm-rooms/)、[覆盖和角阶](native/hm-coverage/)为工作原件。两个作者分支的 verification_reports 栏还保存了作者互查，不能只看栏名。主账本与各次独审标识下相同的回执各只计一次。独审的具体结论以实际返回和正文为准。
* [计算分级](computations.md)区分有限算术、带解析尾控制的作者证明与离散探索。[离线检查](verify-package.py)重建五份原始整合文本与同体修订全文，检查字节、回执绑定和复算文件。脚本不判定数学真伪，不调用审核服务。
