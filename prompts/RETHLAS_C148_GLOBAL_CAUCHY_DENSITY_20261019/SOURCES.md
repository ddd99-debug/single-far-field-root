# C148 不可变来源与阅读边界

本轮以 C147 最终数学提交和终场回执为基线。以下所有仓库源都在本轮通过 GitHub 重新回读；Git blob 均与 UTF-8 内容重算一致。C147 对象索引中有对应条目的源，另核对字节数与 SHA-256。机器可读的逐路径详情、请求／返回绑定及完整哈希见 [SOURCE_BINDINGS.json](SOURCE_BINDINGS.json)。

新任务和网页设计不获得数学接受；固定 proof／statement 的原生 correct 仍仅覆盖各自的 A–E、N1–N5。不能把来源哈希、作者记录、上传回读或内部交叉审查升级为原问题结论。

## 1. 阅读顺序

先读 FINAL_RESULT、ACCEPTED_SCOPE_MAP、两份冻结 STATEMENT／PROOF 及实际请求／返回；再按本轮实际使用范围读依赖和图册。作者 PROOF 的 live14、未完成16.4及Helper006保持作者研究。更早对象通过前轮固定来源注册表定位，不复制未变大包，也不执行旧TASK。

## 2. 本轮实际回读的仓库对象

| ID | 对象 | 用途 |
|---|---|---|
| R01 | [math/FINAL_RESULT.md](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/FINAL_RESULT.md) | 准确范围／完整场图册 |
| R02 | [math/review_001/PROOF_PACKET_001.md](https://github.com/ddd99-debug/single-far-field-root/blob/a77a4be206260c1c50867f7baacaa4e84968b810/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_001/files/math/review_001/PROOF_PACKET_001.md) | 冻结数学对象 |
| R03 | [math/review_002/PROOF_PACKET_002.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/review_002/PROOF_PACKET_002.md) | 冻结数学对象 |
| R04 | [delivery/OBJECT_INDEX.md](https://github.com/ddd99-debug/single-far-field-root/blob/6364f494a2d10d20c1d9de0fea9c7900fc2937f9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/terminal_001/files/delivery/OBJECT_INDEX.md) | 索引／回读／收尾 |
| R05 | [math/PUBLICATION_FINAL_MATHEMATICAL_READBACK.json](https://github.com/ddd99-debug/single-far-field-root/blob/6364f494a2d10d20c1d9de0fea9c7900fc2937f9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/terminal_001/files/math/PUBLICATION_FINAL_MATHEMATICAL_READBACK.json) | 索引／回读／收尾 |
| R06 | [math/ACCEPTED_SCOPE_MAP.md](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/ACCEPTED_SCOPE_MAP.md) | 准确范围／完整场图册 |
| R07 | [math/PROOF.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/PROOF.md) | 作者后续，接受不自动继承 |
| R08 | [math/PDE_FRONT_ATLAS.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/PDE_FRONT_ATLAS.md) | 准确范围／完整场图册 |
| R09 | [math/ACTUAL_Q_TRANSPORT.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/ACTUAL_Q_TRANSPORT.md) | 准确范围／完整场图册 |
| R10 | [math/COMMON_CORRECTION.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/COMMON_CORRECTION.md) | 准确范围／完整场图册 |
| R11 | [math/FINAL_PROCESS_STATE.json](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/FINAL_PROCESS_STATE.json) | 索引／回读／收尾 |
| R12 | [math/COORDINATOR_CLOSEOUT_DECISION_001.json](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/COORDINATOR_CLOSEOUT_DECISION_001.json) | 索引／回读／收尾 |
| R13 | [math/review_001/STATEMENT_PACKET_001.md](https://github.com/ddd99-debug/single-far-field-root/blob/a77a4be206260c1c50867f7baacaa4e84968b810/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_001/files/math/review_001/STATEMENT_PACKET_001.md) | 冻结数学对象 |
| R14 | [math/review_002/STATEMENT_PACKET_002.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/review_002/STATEMENT_PACKET_002.md) | 冻结数学对象 |
| R15 | [math/review_001/NATIVE_VERIFICATION.json](https://github.com/ddd99-debug/single-far-field-root/blob/6d45efde5102ed0bf19af8fe2ceb588b761f9438/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/accepted_001/files/math/review_001/NATIVE_VERIFICATION.json) | 实际核验绑定 |
| R16 | [math/review_002/NATIVE_VERIFICATION.json](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/review_002/NATIVE_VERIFICATION.json) | 实际核验绑定 |
| R17 | [math/review_001/ACCEPTANCE.json](https://github.com/ddd99-debug/single-far-field-root/blob/6d45efde5102ed0bf19af8fe2ceb588b761f9438/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/accepted_001/files/math/review_001/ACCEPTANCE.json) | 实际核验绑定 |
| R18 | [math/review_002/ACCEPTANCE.json](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/review_002/ACCEPTANCE.json) | 实际核验绑定 |
| R19 | [math/review_001/REQUEST_BINDING.json](https://github.com/ddd99-debug/single-far-field-root/blob/a77a4be206260c1c50867f7baacaa4e84968b810/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_001/files/math/review_001/REQUEST_BINDING.json) | 实际核验绑定 |
| R20 | [math/review_002/REQUEST_BINDING.json](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/review_002/REQUEST_BINDING.json) | 实际核验绑定 |
| R21 | [math/review_001/ACTUAL_RESPONSE.json](https://github.com/ddd99-debug/single-far-field-root/blob/6d45efde5102ed0bf19af8fe2ceb588b761f9438/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/accepted_001/files/math/review_001/ACTUAL_RESPONSE.json) | 实际核验绑定 |
| R22 | [math/review_001/DEPENDENCIES_PACKET_001.md](https://github.com/ddd99-debug/single-far-field-root/blob/a77a4be206260c1c50867f7baacaa4e84968b810/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_001/files/math/review_001/DEPENDENCIES_PACKET_001.md) | 冻结数学对象 |
| R23 | [math/review_001/NATIVE_RETURN_BINDING.json](https://github.com/ddd99-debug/single-far-field-root/blob/6d45efde5102ed0bf19af8fe2ceb588b761f9438/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/accepted_001/files/math/review_001/NATIVE_RETURN_BINDING.json) | 实际核验绑定 |
| R24 | [math/review_001/PDE_FRONT_ATLAS_PACKET_001.md](https://github.com/ddd99-debug/single-far-field-root/blob/a77a4be206260c1c50867f7baacaa4e84968b810/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_001/files/math/review_001/PDE_FRONT_ATLAS_PACKET_001.md) | 冻结数学对象 |
| R25 | [math/review_001/REQUEST.json](https://github.com/ddd99-debug/single-far-field-root/blob/a77a4be206260c1c50867f7baacaa4e84968b810/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_001/files/math/review_001/REQUEST.json) | 实际核验绑定 |
| R26 | [math/review_002/ACTUAL_RESPONSE.json](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/review_002/ACTUAL_RESPONSE.json) | 实际核验绑定 |
| R27 | [math/review_002/DEPENDENCIES_PACKET_002.md](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/review_002/DEPENDENCIES_PACKET_002.md) | 冻结数学对象 |
| R28 | [math/review_002/NATIVE_RETURN_BINDING.json](https://github.com/ddd99-debug/single-far-field-root/blob/720e1462c4782f754ceebd9707217a04e032bf1c/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/final_001/files/math/review_002/NATIVE_RETURN_BINDING.json) | 实际核验绑定 |
| R29 | [math/review_002/REQUEST.json](https://github.com/ddd99-debug/single-far-field-root/blob/6113b949f4be0bdf427f45217319bfc30911d6b8/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_147/activations/20261018T175443Z/publication/archives/candidate_002/files/math/review_002/REQUEST.json) | 实际核验绑定 |
| R30 | [AGENTS.md](https://github.com/ddd99-debug/single-far-field-root/blob/6364f494a2d10d20c1d9de0fea9c7900fc2937f9/AGENTS.md) | 合同／历史操作快照 |
| R31 | [control/PROJECT_CHARTER.md](https://github.com/ddd99-debug/single-far-field-root/blob/6364f494a2d10d20c1d9de0fea9c7900fc2937f9/control/PROJECT_CHARTER.md) | 合同／历史操作快照 |
| R32 | [collaboration/CHATBOX_HANDOFF.md](https://github.com/ddd99-debug/single-far-field-root/blob/6364f494a2d10d20c1d9de0fea9c7900fc2937f9/collaboration/CHATBOX_HANDOFF.md) | 合同／历史操作快照 |
| R33 | [control/workflow.json](https://github.com/ddd99-debug/single-far-field-root/blob/6364f494a2d10d20c1d9de0fea9c7900fc2937f9/control/workflow.json) | 合同／历史操作快照 |
| R34 | [prompts/RETHLAS_C147_PDE_CAUCHY_FRONT_20261018/SOURCES.md](https://github.com/ddd99-debug/single-far-field-root/blob/86f34fcf6607108bd5fa42f3e80652a24ac04313/prompts/RETHLAS_C147_PDE_CAUCHY_FRONT_20261018/SOURCES.md) | 继承依赖注册表 |
| R35 | [prompts/RETHLAS_C147_PDE_CAUCHY_FRONT_20261018/SOURCE_BINDINGS.json](https://github.com/ddd99-debug/single-far-field-root/blob/86f34fcf6607108bd5fa42f3e80652a24ac04313/prompts/RETHLAS_C147_PDE_CAUCHY_FRONT_20261018/SOURCE_BINDINGS.json) | 继承依赖注册表 |

## 3. 外部原始文献

### L01：局部形状全纯框架

[Dölz–Henríquez，arXiv:2305.19853v2](https://arxiv.org/abs/2305.19853v2)；[固定版本 PDF](https://arxiv.org/pdf/2305.19853v2)。本轮核对了形状假设、局部整源对界、直接 CFIE、核根及相关算子／解全纯陈述。该文的局部仿射参数结果没有支付本轮 W 的有限复时间域或 Schatten 范数全纯；空间全胚与同 Q 到达也须另证。实外法向和跳跃符号按候选中的实球校准，不混用约定。未声明整篇全文审计。

### L02：正则化行列式基础

[Koutsonikos-Kouloumpis–Lesch，arXiv:2202.12923v2](https://arxiv.org/abs/2202.12923v2)；[固定版本 PDF](https://arxiv.org/pdf/2202.12923v2)。本轮读取导论中的 Schatten／det_m 定义、公式与零点性质。C148 使用的相似不变量和恒等定理应在实际 S3 域内重建，不以标准行列式性质替代源几何。未声明审计全文产品公式证明。

外部文献的版本链接和阅读边界已固定；未将本轮没有取得的本地 PDF 字节哈希报为已验证。局部研究若调用具体外部定理，必须进一步读取其完整实际证明并逐项实例化。

## 4. 操作事实与权限

AGENTS 和 PROJECT_CHARTER 保留原量词、证据等级及角色分离。CHATBOX_HANDOFF 与 control/workflow 仍含旧操作快照；它们不触发旧任务恢复。最新 C147 交付记录为 CHECKPOINT、旧 Goal 最后只读为 paused。本轮仅在新 root 分支发布 PREPARED 提示词，main、PR91和保护对象的实时检查另记于 REMOTE_READBACK。

新候选的加权流、中央叶屏障、det3条件引理、两个残差、空间正则性实现和复合修补均须本地重建。没有新的原障碍物对排除，没有新中部到达，没有完整 Horizon/Lean 证明。
