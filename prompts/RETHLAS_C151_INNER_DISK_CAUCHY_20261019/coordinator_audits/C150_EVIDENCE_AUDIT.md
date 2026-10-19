# C150 冻结证据与 C151 执行合同审查

审查身份：网页总控的独立证据子审查。结论是 **证据绑定检查 PASS；数学终场仍为 CHECKPOINT**。这里的 PASS 仅指本报告列出的来源、原始字节与原生返回的关联，不是新的数学 `correct`，不是 Lean 验证，也不代替总控对证明本身的审查。

## 1. 实际完成的读取与核对

我从终场 `173d99f711afff7e0bc70d22aaeec05fb57dbcbf` 的 OBJECT_INDEX 中选取并通过 GitHub 插件实际读取了 48 个不可变对象：七轮 ACTUAL_RESPONSE、NATIVE_VERIFICATION、NATIVE_RETURN_BINDING、ACCEPTANCE；004/007 的 request、statement、dependencies、dependency bindings、开始记录；准确接受图、READ_SCOPE、必要收尾记录和已保存的纠正记录。

每个对象的 UTF-8 原文均按原 CRLF/LF 保存。48 个对象的实际长度、SHA-256 与终场索引一致，Git blob SHA 与 GitHub 返回一致。另对根已从 GitHub 读取的 review_004、review_007 两份冻结完整证明计算原始 SHA-256 和 Git blob SHA，均一致。没有将本地通用换行读取之后的文本冒充原始字节。

检查产物：

- `c150_assessment/evidence/source_records.json`：48 个来源的原始 GitHub 返回、不可变 URL、索引绑定。
- `c150_assessment/evidence/verification_report.json`：最终 48 + 2 对象检查、七组返回绑定、两个完整冻结包的比对结果。
- `c150_assessment/evidence/VERIFY_EVIDENCE.py`：可直接重跑的无网络核对脚本。
- `c150_assessment/evidence/math/` 与 `runtime/`：保留原始字节的已取文件。

复现：`python c150_assessment/evidence/VERIFY_EVIDENCE.py`，实际输出 `status: PASS`。这不是重新调用原生 verifier。

## 2. 七次实际原生返回的准确范围

七份实际返回均为 `correct`，均有空的 `critical_errors` 与 `gaps`。逐份读取返回全文及接受映射；每份 NATIVE_VERIFICATION 与 ACTUAL_RESPONSE 的 JSON 数据完全相同，但原始序列化字节分别核对其已登记的 SHA。七份 run ID、request SHA、返回 SHA、接受绑定一致。

| 冻结审查 | 实际 run ID | 获接受的新陈述 | 该阶段明确未接受的主要部分 |
|---|---|---|---|
| 001 R/G/L | `20261019T105038Z_28bdc16d1b91` | 整个 M 的物理缩幅根提升、端点前 Q 开放零标签；P_a≠0 时的实际全场种子，含 χ=0；限定 M_simple 内紧 E 的同叶覆盖 | P_a=0、whole K_M、任何新增 Xi 输运 |
| 002 H/L_H | `20261019T111023Z_0ccfe89dc1ac` | P_a=0、χ≠0 的全部实际有限接触阶 2/3/4 种子，无 P_b 条件；限定 M_seed 内紧 E 覆盖 | P_a=χ=0、whole M/K_M、Xi 输运 |
| 003 F/X/E | `20261019T112647Z_afb9d4913972` | 严格修正 Schur 条件下 aligned fold；原 quartic 的 aligned 高阶接触；可能 aligned 足点有限性及限定紧覆盖 | 非严格 Schur folds、whole M/K_M、Xi 输运 |
| 004 S/M/D | `20261019T115705Z_1180cb2a6454` | 物理 aligned-fold 普适严格 Schur 不等式与轴向排除；原整个 M 的实际种子、完整 K_M 有限兼容覆盖；完整 hard graph 与 soft-to-hard 实际全场插值 | 新 Xi 根盖连接、任何较长完整携带区间、旧图册外中部、T_QN/CB、移除原目标输运 C0≠0 条件 |
| 005 E/I/V/T | `20261019T122258Z_b10b37e75e6f` | 实际 E_t 图；原 Xi 的指标 −1 及必须经过的面；原完整链的全 I 几何/根流；有限端点预备及紧 T 片全 I 场史 | 完整非 T 核心/带、完整 Xi 全 I、指标搬迁；V 不可直接用于规范化重极点 |
| 006 N/P | `20261019T123808Z_99f26afa57ea` | 完整原双壁的有限实际端点连接，搬迁两个指标分量；两个远极点附近全 I 实际源图 | 配对环带、内外残余盘的全 I 支付、完整 Xi 全 I |
| 007 B/O | `20261019T125817Z_b548d28af580` | 完整连通配对环带及完整外残余盘，原 I 全段的实际场/根/全部侧面历史，共同圆周映射逐项相同 | 完整内残余盘、完整 Xi 全 I 或更长完整类区间、旧零图册外新中部、T_QN/CB、C0=0 输运；后续 logarithmic/phase-cut 研究 |

001–004 的源种子结论允许 C0=0；不能把它用于取消 005–007 所继承目标输运的 C0≠0 限制。007 所保留的内盘不是一个可自由删除的误差项。接受范围明确保留全部周期。

### 冻结 004 的强绑定

- statement：`1180cb2a6454c2ec7f9e127641597a719b1d2c1709f75c56869c0b570a9a4827`
- proof：`5829fd9c0f4cc5ab88911d9148de3cb8dab8a39e3c769b36de8a64bb27b0dc67`
- request：`ad5df3c3ce2c69f3f9e4eeb31b6330f2f8448dd9884d1a42bc8fa99ce774414b`
- actual response：`4701ed88baeb876f6fa88c1a4c8097e150da7130bb25f999ff597f7e1578c979`

request 内嵌 statement、proof 与冻结文件原字节相同；内嵌 dependencies 数组等于冻结 DEPENDENCIES 数组。全部四份依赖 text 的实际字节数和 SHA 均相符，且作为逐字正文出现在 proof 中。其完整 003 证明的 SHA 对应实际 003 接受；001–003 接受文件及 accepted/excluded scope 与 004 的依赖绑定逐项一致。

### 冻结 007 的强绑定

- statement：`b548d28af5804823ae5a585fde2cb9df3610a34b5c0d5c8f1caae338475cf790`
- proof：`e8dd628df19b160259e2d210ced715672da9fa5a4eb75aff1fc0a70525141e4d`
- request：`9cd188916042c4db4fb41770719601011efcd453602820bf6f733339f7da7bc5`
- actual response：`15932827fa8bfb1f0f7994286aca4ad238d7a796a9968f747f4d10680d141979`

request 内嵌 statement、proof 与冻结文件原字节相同；dependencies 数组相同。完整 006 证明的 256015 字节文本逐字在 007 中，SHA 与实际 006 接受一致；006 接受文件、实际返回与 scope 的绑定一致。完整 004 源证明也原字节递归内联在 007 中。004、007 各自开始记录、返回记录、接受记录的 request hash 和 run ID 均一致。

上述核对没有把 JSON 的重新序列化当作原始 DEPENDENCIES 文件；比较的是原文件的独立字节哈希，以及 request 真正携带的数据数组和各依赖正文。

## 3. 拒绝、纠正和历史保留

所读取的七次原生数学审查没有 `wrong`。已有记录中的两项执行失败均发生在数学请求发出之前：

1. 原生 verifier 初次导入使用了不含 `fastapi` 的 bundled Python；记录为 `ModuleNotFoundError`，未分配 run、未调用模型。随后改用现有 workflow 已配置的 verification 虚拟环境，未安装或升级。
2. review_004 预发送字节比较误用 `read_text`，把证明中保留的 92 个 CRLF 对转成 LF，导致字符串断言失败。原冻结证明与实际 request 的 proof 字节原本就相同。改以 raw UTF-8 比较后通过；没有改动数学字节，也没有产生一项拒绝数学 verdict。

另有冻结前 Schur reciprocal weights 的展示行纠正：从 `t3²/D2+t2²/D3−1/D1` 改为 `t2²/D2+t3²/D3−1/D1`；原后续完成平方法一直使用正确的 omega_t 权重。REVIEW004_CORRECTION_LINEAGE 明确说明纠正在首次冻结 004 之前，未修改 001–003。该来源记录不是独立接受；修正后的实际冻结 004 才绑定 native correct。

因此不宜把这三项混写为「数学 wrong 后修复成功」，也不应隐去它们。007 之后的 phase-cut 反检仍是 AUTHOR_RESEARCH；即使其说法与总控独立推导吻合，也必须单独标记证据等级。

## 4. 运行收尾的可观察证据

最终运行记录的时间为 2026-10-19 13:13:46 UTC：作者 stopped，七个 verifier completed，`native_verifications_inflight = 0`；十三项本轮登记的拥有进程均报告 `NOT_PRESENT`，含作者、controller、verifier wrappers、watchdog、deadline archiver、最终只读助手。已保存 watchdog close。

旧 Goal 最后原生只读记录时间为 13:07:33 UTC，状态 `paused`，`goal_mutations = 0`。最终过程记录为 `unowned_processes_managed = 0`、`no_next_round = true`。T0 为 10:22:11 UTC，硬截止 20:22:11 UTC，未重开时钟。模型/推理配置是 requested Astra/ultra/priority，backend attestation 仍 UNKNOWN；服务端内部取消状态也是 UNKNOWN，记录没有假报服务内部可观测性。

这是对上传的运行观察记录的复核，本子审查没有连接或操纵本地进程、Goal、PR91 或其他项目。它不等于现在重新枚举用户设备进程。保护对象是否当前不变应由根的实时 GitHub 元数据读取单独确认。

## 5. “恢复过”与“读过”的区别

C150 自身 READ_SCOPE 如实区分 32 个已恢复并做 hash 的依赖：24 个为 NOT_READ，1 个为 SELECTED_EXACT_LINES，7 个为 FULL；另列固定输入的完整读取和追加读取。proof2 未读段被明确列出。其使用的承重前件在冻结包内提供，C149 的原生 verdict 没有重新核验或扩大。

本报告同样只声称上述证据文本读取与绑定。完整数学证明由根及数学子审查负责逐段阅读与推演；我没有因为文件已下载、能解析 JSON 或校验散列而宣称已完成每条 PDE/复分析论证的独立重证。

## 6. C151 应继承的合同边界

已读 GitHub main 的 Repository Agent Contract 与此前发布的 C150 TASK 全部执行条款。新任务应在独立 `root/*` 分支发布为 PREPARED；本地真正消费任务时才建立全新 C151 activation 和唯一新 T0。网页发布本身不能启动本地任务，不能恢复旧 Goal。

应继续明确：

- 数学保留原合法 D/K、原固定频率/方向、完整复远场、系数一平面波；全部允许亏格；负相来自原共轭历史。没有数值 D 不构成 INPUT_INVALID。
- 全场、Q 零迹、核根和源根、原 ± 相位、原 Xi 非零环境周期分别记账。不得用局部 collar 或部分面全 I 历史升格完整类全 I。
- RH_MODE 默认为 RETHLAS_ONLY，V2_FULL_HISTORY；设备 B 先行约 70–80% 研究，设备 A 保留独立最终裁决。请求模型与实际后端证据分列。
- 本地最多 3 项在途模型角色、最多 1 项原生核验。author、最终 auditor 上下文和工作区分离；作者侧 verification 或 Lean build 不能取代根裁决。
- 十小时统一墙钟，8 小时冻结，9.5 小时归档，10 小时停止，恢复/修复/核验不重置。每两小时记录真实数学状态、场域、补偿和一个第一缺口。
- 使用既有设备/许可/客户端，不因新任务安装升级或购买服务。已有成熟冻结命题且实际端点可用时才进入 Horizon/Lean；不以形式化一个便利弱命题替代原目标。
- 允许一次针对实际 wrong 缺口的冻结新版本修复；所有原件、真实响应、run ID、原始 request 字节和范围保留，不串绑。
- 只管理本 activation 登记且身份匹配的进程；使用原子替换写状态，错误原样归档。C150、R008、CB2D、旧 Goal 或名称相似的任务不成为本轮所有物。
- `main`、C064、canonical/control、原 fork、PR91、旧冻结归档及其他项目保持保护。普通研究用 `author/*`。数学归档先固定，终场回执后提交，逐路径读取新对象。
- 一次终场 verdict，缺口未闭合则 CHECKPOINT；交付 RESULT、STATE_DELTA、DEPENDENCY_GRAPH、CHECKSUMS、原始证明/依赖/实际核验、读取范围与最终运行状态，不自动启动 C152。

## 7. 对下一轮研究切口的证据建议

从证据链看，C150 确实完成了此前要求的 whole-M/whole-K_M 源种子关口，且把实际剩余携带负担压到了一个保留的完整内残余盘。它不是重复登记旧前沿，也没有伪报 complete-class 区间延长。

C151 应把 “原同一双相完整场在内盘的实际继续” 定为研究对象，要求给出能覆盖指定边界、原根和所有补偿的新定理或明确首个缺失的实际 Cauchy 数据。外围 q 几何、已经获审的环带/外盘重复优化，以及将 phase-cut 的残余球周期写成零，都不构成越过这条缺口。新中部判定和远端预算应排在完整类有限历史闭合之后。数学设计由根依据完整证明的独立审查裁决。

主要不可变来源入口：

- [终场对象索引](https://github.com/ddd99-debug/single-far-field-root/blob/173d99f711afff7e0bc70d22aaeec05fb57dbcbf/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_150/activations/20261019T102211Z/publication/archives/final_receipt_001/files/delivery/OBJECT_INDEX.md)
- [最终准确接受图](https://github.com/ddd99-debug/single-far-field-root/blob/106cc642fc8fcf002626edf4e99b9a1c7476cbbc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_150/activations/20261019T102211Z/publication/archives/final_math_001/files/math/ACCEPTED_SCOPE_MAP.md)
- [004 实际返回](https://github.com/ddd99-debug/single-far-field-root/blob/7108da3cfea8f78bf5351b19017c4c2722c8c455/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_150/activations/20261019T102211Z/publication/archives/accepted_004/files/math/review_004/ACTUAL_RESPONSE.json)
- [007 实际返回](https://github.com/ddd99-debug/single-far-field-root/blob/106cc642fc8fcf002626edf4e99b9a1c7476cbbc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_150/activations/20261019T102211Z/publication/archives/final_math_001/files/math/review_007/ACTUAL_RESPONSE.json)

全部其他精确路径、commit、字节数和 SHA 可由本次 source_records 与 verification_report 逐项追溯。
