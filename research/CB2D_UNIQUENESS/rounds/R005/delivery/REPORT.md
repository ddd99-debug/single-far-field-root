# CB2D-R005 交付记录

本轮以 CHECKPOINT 交付：完成一般角点义务 C 的准确条件范围；M、一般 N2、X2 和原完整唯一性问题仍未闭合。完整证明及两份新非作者全链重建均已保存。非形式证明与模型审查不等于整题 Rethlas 验证或 Lean 证明。

| 对象 | 本轮状态 |
| --- | --- |
| C：corner-only 与完整实际源不相容 | PROVED，限冻结正文；AUDIT_FINDING_ONLY |
| M：原实际角向测度的混合到达质量为零 | UNPROVED |
| 一般严格嵌套 N2 | UNPROVED；仍缺 M 或另一完整排除 |
| 非嵌套 X2 | UNPROVED；不由 C 覆盖 |
| 原 CB2D 唯一性问题 | UNPROVED |

对假设严格嵌套等完整复远场对的同一实际分支，C 的结论为 mu(Mixed)>0。它保留原预定 k,d、单位平面波、实际 q、全部源项及共振核，并允许弯曲共同源分量。新证明把角点高层聚集限制到有限的临界共同源零点，再与同一实际测度上的加权矩相矛盾：

    integral f_t dmu -> 2g(z0)>0,
    integral f_t exp(-m A_b) dmu -> 0  (m=1,2,...).

这里 f_t(y)=t y^2/(t^2+y^2)、A=R-2log rho；未假定层数可积。冻结候选 SHA256 为 b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb。两份首报先独立冻结，后合流；其覆盖范围不向后继作者稿扩张。

[完整 C 正文](https://github.com/ddd99-debug/single-far-field-root/blob/f5b186aa48bf1b36d50439b5116a1755068e265f/research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md)、[审查裁定](https://github.com/ddd99-debug/single-far-field-root/blob/f5b186aa48bf1b36d50439b5116a1755068e265f/research/CB2D_UNIQUENESS/rounds/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md)、[本轮结果](https://github.com/ddd99-debug/single-far-field-root/blob/f5b186aa48bf1b36d50439b5116a1755068e265f/research/CB2D_UNIQUENESS/rounds/R005/results/RESULT.md)、[恢复断点](https://github.com/ddd99-debug/single-far-field-root/blob/f5b186aa48bf1b36d50439b5116a1755068e265f/research/CB2D_UNIQUENESS/rounds/R005/results/RESUME.md)。

M 已开展两轮实质推导与跨作者挑战。完整源乘积、全部模态、混合闭圈周期、出射微分场、曲线反射和实际源 Hardy 估计均作了具体计算。尚缺的第一箭头仍是：完整原固定源不能支持正原角向质量的混合到达。局部估计不自动转移到原测度；非对角余项、壁间常数和人工出口贡献没有被删除。后续作者结果及失败以 RESULT/RESUME 的最终准确范围为准，并不继承 C 的独立审查。

实际复用身份：RUN_ID `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，problem `cb2d/CB2D-R001-20261016`，Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b`。本轮唯一 ACTIVATION_ID `01a14784-ad0a-7502-b46e-3e273ae478a2`。T0 为 `2026-10-17T01:33:13Z`，六小时硬截止 `2026-10-17T07:33:13.000Z`；实际暂停回执时间 `2026-10-17T03:32:27Z`，自 T0 约 119.2 分钟。旧 Goal 的历史目标文字与累计计数没有被伪装成本轮时窗或额度目标。

本机自有进程/端口停止检查通过；独立的服务提供方取消回执在未返回处仍记为 UNKNOWN。没有调用整题验证，没有 Horizon/Lean 完整覆盖声明，没有新物理辅助入射或匹配搜索。早期缺失明文没有补造；可见提示词与真实接口返回分开保存，受保护传输不作明文逐字认证。

独立发布分支 `root/cb2d-r005-20261017`，固定研究提交 `f5b186aa48bf1b36d50439b5116a1755068e265f`。该提交的 496 个选定文件已完成认证远端原字节回读，全部相等。旧 R001–R004 共 4494 个基线文件及路径集合校验未变；本轮未操作其他项目的 Goal、工作区或服务。只新增 R005。原本地完整回执、外部原文与未公开载荷留在本轮本地证据区，公开索引保留其 hash。

本报告与真实暂停、研究提交回读凭据随后由独立封存提交固定；该封存提交自身的后续回读保存在 `runtime/FINAL_CLOSURE_READBACK.json`，避免声称当前文件包含尚未发生的自身回读。没有启动 R006。
