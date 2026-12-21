# 原生 Rethlas 核验记录与使用边界

**INCOMPLETE — OPEN**　｜　没有终局全链通过　｜　NOT_LEAN_FORMALIZED

[输入与回执索引](review-index.md) · [逐项问题](findings.md) · [请求来源](native-inputs.tsv) · [独审附算清单](check-files.tsv) · [机器状态](status.json)

## 1　先看输入，再看判语

索引中可按原范围查用的通过稿共 84 份，另有历史通过后停用的 2 份、驳回的 23 份和缺完整回执的 12 份。

本轮使用原生 Rethlas 的生成和非作者核验流程。组合稿本身才是被审核的对象。附加稿件、同题异稿、同编号的局部章节、不同材料上的存在量词都不能靠一条回执转移。这里没有把服务计数当成独立定理的个数。

|原始状态|数目|证据及处理|
|---|---:|---|
|服务返回 correct|86|有请求、实际核验输入、服务返回、工作文件和绑定。含两份后续停用的旧稿。|
|服务返回 wrong|23|完整保留，含证明缺口或命题表述不足。驳回不等于证明反命题。|
|没有完整服务回执|12|下文分组。即使留下了工作进程文件，仍列 unverified。|

在 109 个完成绑定的目录，statement.md、manuscript.md 是精确输入，request.json 是原请求，prompt.md 是实际核验输入，verification.json 是工作进程的结构化输出，response-body.json 是服务正文，return.json 是送审端记录，binding.json 给出运行标识、时间、对应关系和散列。每一条 return 还在独立题号和主账本中各保存一次。主账本另有 11 条作者备忘，程序另验其引用。未公开运行时私有逐字日志，仅存相应散列和公开核验材料。

生成端本地基准 e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7，核验端本地基准 887cc46427636bbdd235160a112f9a30ae81d040，工作树含本地调整，不能视为相同的无修改上游快照。核验服务使用原生 verification_agent 和 gpt-6.3-astra、max；各次环境限制及原文核对以具体回执为准。定理检索的 HTTP 500 只说明该次检索失败。保留检索输入与错误，已完成的数学审核在回执中另述所核依据。

## 2　承担本轮主要结论的范围

- [robin](review-robin/verification.json) 核验了共振适定、两相等价、实法速、R7 的曲率项、R8 的十个和次与 R13 斜率。结论止于正值可下降及更新后再降。
- [edge](review-edge/verification.json)、[outer](review-outer/verification.json)、[angle](review-angle/verification.json) 分别核验外场对数的实际系数、另一件有限材料上真正检出非零项、单缝几何与全谱投影。没有判定试验起图 (4) 一定具有这个非零项。
- [unattained](review-unattained/verification.json) 的输入含 U、Y、CU、AF、FA、条件 WC 和 FBX 的实用前件。FBX 用的是没有 Y 插入的那次外包络选择。其 V 级数给出需要的加强扇形，零图失败来自正臂非解析性。没有预留 MT 的非零观测点。WC 的共用局部先验不可删掉。
- [actual-string](review-actual-string/verification.json) 核验 JA、KA 在同一实际室内完成两相双组全阶匹配和有限段改形。它替代无绑定的 both-real 用于这些结论。其正起值和实际起始室都不是无限路径的共同数据。
- [motion-02](review-motion-02/verification.json) 仅在明列安全图、带宽及投影条件下证明无限尾的充分推论。没有查证一个满足 HF.21 的实例，G1 的谱结论亦不在该次范围内。
- [budget](review-budget/verification.json) 的畸变顺序是先给每个成员的预算再完成选择。DB 用相反量词所作的新证明没有独立验收。

## 3　关键修复与降级

**RI5。** [reentrant-02](review-reentrant-02/verification.json) 检出旧实际增量的角导数增长没有证明。即使 [minimum](review-minimum/verification.json) 与 [price](review-price/verification.json) 各自留下了正回执，二者的旧 RI5 均停止承重。保留原判并在 map-index 中标为 superseded。使用 [reentrant-03](review-reentrant-03/manuscript.md) 的 RV 投影版本。全程代价与压力投影逃逸取 [price-02](review-price-02/manuscript.md)，移动极小值取 [inserted](review-inserted/manuscript.md) 的已核范围，联合校准看 [joint](review-joint/manuscript.md)。这些修订没有给旧输入改判。

**定义和局部编号。** 后期有两份整合稿未附所引用的全部定义。return-03 工作文件指出 S1 和 (5)；third 工作文件指出 (5)。[补页](author/cr-20261221/scope-repair.md) 明列正臂的复扇形与移动四幂算子，并解释坐标反演和真实拉回。不同稿件的情形不能一律处理。unattained、actual-string、price-02、inserted、odd 和 gaussian 的冻结输入中有四幂算子明式，有时未贴 (5) 标签。引用 S1 时核查所在稿 S、V 各节的区域及所用宽度，尤其不能把 Y 插入后的单侧切圆盘当作更大扇形。odd 回执也明确记录了未单列 S1 的问题。本文对这类结论只使用回执核到的区域，补页自身没有新获审结论。

**HT、HZ。** [paid](review-paid/verification.json) 指出由图的全纯界到实际场开面先验的跳跃。修订 [HT](author/cr-edge-20261221/edge-prefix-threshold-v2.md)、[HZ](author/cr-edge-20261221/edge-moving-gap-v2.md) 和[修订说明](author/cr-edge-20261221/edge-paid-repair.md) 已存。paid-02 没有收到复审结论。HE 已实现的有限控制不能替代 HZ2 的全带输入。

其他逐项位置见 [findings.md](findings.md)。同名后缀只表示版本顺序。analytic、roots 用到 03 版。circle、rim、quartic、end、detune、curves、quasi、relative、fold、angular、circle-cut、annular、paired、phase-step、motion、resolution 各有后续 02 版。finite-cost 的驳回不由类似主题自动撤销，使用通过的覆盖范围时应引用相应另稿。

## 4　没有完成绑定的 12 次

- [reentrant](review-reentrant/transport.json)、[return](review-return/transport.json)、[return-02](review-return-02/transport.json) 为 HTTP 500，无可用判语。
- [both-real](review-both-real/transport.json) 为 HTTP 500 后保留工作文件，文件写 correct，但不计通过。[return-03](review-return-03/verification.json) 和 [third](review-third/verification.json) 的工作文件写 wrong，重启后没有完整服务回执。两份实质性反查均被保留并用于修订。
- [energy](review-energy/transport.json)、[gain](review-gain/transport.json)、[fourth](review-fourth/transport.json)、[third-02](review-third-02/transport.json)、[paid-02](review-paid-02/transport.json)、[angular-energy](review-angular-energy/transport.json) 均遇核验工作进程使用额度限制。修订版没有获得完整复审。

[RF、PE、PF 的复算和适用限制](author/cr-20261221/late-checks.md)、[DB](author/cr-20261221/distortion.md)、[AB](author/cr-20261221/annular-bending.md) 都是作者稿。DB8 的同时选参检查、AB 的曲率放宽和显式代价不能借用 FBX 的签收。离线包校验、符号复算、远端逐文件回读也都不属于新的数学独审。
