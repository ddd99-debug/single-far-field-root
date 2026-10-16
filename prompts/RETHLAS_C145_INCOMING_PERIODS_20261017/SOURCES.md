# C145 固定输入、阅读范围及证据等级

仓库 ddd99-debug/single-far-field-root。所有路径均为固定提交，不使用浮动main覆盖后续研究状态。

## C144主索引
数学提交4a46bed5453b9030ebf1b89e45c432caefe18f56；终场回执eec6c9fdd7efae8ca1e3568c936e7e1a908894c3。
共同前缀：research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_144/activations/20261016T111533Z/publication/archives/。

- 数学提交final_001/files/math/FINAL_RESULT.md：准确结论、所有固定链接及独立返回边界。
- 回执提交final_receipt_001/files/delivery/OBJECT_INDEX.md：全部正文、作者诊断和哈希；索引不是数学前件。

三项冻结证明均实际correct，只按原范围继承：
1. ce3d5643e736c616cfafc92d812cf62c54fe77f4，candidate_001/files/math/review_001/{STATEMENT_PACKET_001.md,PROOF_PACKET_001.md,DEPENDENCIES_PACKET_001.md}。证明SHA256=725d67b7210356d672485ea966649fb5917d32bf62b84d24a19422b781dcbcc1。实际返回5024670506a17545c97ddb594f9b1224b1e2228e的accepted_001/files/math/review_001/NATIVE_VERIFICATION.json。
2. 89859d6eb6aeb5d529587e35fcf2f64e104ec655，candidate_002/files/math/review_002对应三文件。证明SHA256=cae42d24730c656646a7bf487de601a2189ad5cf9b6807d3a1f9e15e99f06780。实际返回7dd71afee5dfb48f53f48b81dcf95d03d161b811的accepted_002/files/math/review_002/NATIVE_VERIFICATION.json。
3. faaf75beb94e23ae939c8e59d1713911ed42bf48，candidate_003/files/math/review_003对应三文件。证明SHA256=5066b7434c660f3e2264e54cf8040b256c2ecdaae4f47fef21ff9be1a48b8dd5。实际返回数学终场提交final_001/files/math/review_003/NATIVE_VERIFICATION.json。

## 必须避免重复的作者诊断（未继承接受）

以下路径接在同一C144前缀后：
- 7dd71afee5dfb48f53f48b81dcf95d03d161b811 / accepted_002/files/math/DERIVATION_025_CLOSED_CONE_CAP_TEST.md：完整再生周期、两相乘积1和外球补偿；是C145范围校准，不能假设该项应为0。
- 3234b68a140ecb61715e26e0412b14bc540035db / math_checkpoint_002/files/math/DERIVATION_008_ACTUAL_REAL_SOURCE_MATRIX.md：同一壳场两实源、正定Gram及整个波构造；尚未核验。使用时实际读前件和重建，不仅引用本次摘要。
- 488bb2105157cb3d7098ef10893c0d95f669b172 / math_checkpoint_003/files/math/DERIVATION_012_QUOTIENT_FOURIER_SOURCE.md：原平面波点电荷和真实源resolvent；不能乘掉强迫项后套无源刚性。
其他未验收传输测试从全索引按需要恢复，不要求每个角色重复全仓。

## C143与固定正问题

C143共同前缀：research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_143/activations/20261016T022404Z/publication/archives/。
- d44e060b709fb9e820a2211a3473a7d6def4695a / candidate_001/files/math/PROOF_PACKET_001.md：真实远回路、根反转、原平面波电荷；任意继续不自动出射。
- 897a86b5b7ec9c2ac0c363206b674806f9038ae1 / candidate_002/files/math/PROOF_PACKET_002.md：严格嵌套初始零壁胚与原两符号尾界；有界源常数而非实际分支自动识别。
- 6d0061368fbf8b698785da5cb2e3bcc1d3863991 / candidate_005/files/math/PROOF_PACKET_005.md：完整首次接触；仅在实际使用时读完整承重段。
- 1bdb3f888da5c291455c3030442eb1c7bc67aa0a / candidate_007/files/math/PROOF_PACKET_007.md：有界整个Helmholtz场的四次壁刚性与已付J周期；不能扩大到任意实际周期。
- 1105767563604931a040396c0b6754e8d7f72f80 / candidate_008/files/math/PROOF_PACKET_008.md：固定原实源避让奇回路的明确几何障碍。
以上准确statement/dependencies/response从C143最终91e5809d178c787ea76bdcd1758cdc559d364dc1的final_002/files/math/FINAL_RESULT.md定位，不猜目录副本。

固定出射Dirichlet/DtN基础：6a5d2a2dc566e78aaf92dfedae0cbd329ba58848，research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md，Appendix F。使用完整原文与准确假设。只对固定光滑外域有界逆，不默认整个CB类统一常数。

公开原始规范检查：NIST DLMF https://dlmf.nist.gov/10.47 与 https://dlmf.nist.gov/10.50，后者10.50.1给W(h_n^(1),h_n^(2))=-2i/z^2。它们不提供本轮新周期约束或四次障碍唯一性。全源加法式若被用于新证明，须自己证明完整和的规范及适用域，不能仅用标准名称替代。

## 本次网页侧读写边界

已按段读取C144三个冻结数学证明并核对三份实际返回，读取最终总结、008/025/012诊断与相关索引。未重新发起原生验证、没有重跑所有历史脚本，也没有对全归档的每条日志作新的审计。没有把作者诊断升级成接受事实。

新增的是：将未控问题限定为真正分支差的额外入射；给出固定外球的精确检测式；建议将其实际错误符号系数化为正则整个测试的完整源周期，再以两壁相关性控制剩余项。这是研究方案和标准计算，不是已证新物理约束。C145原生研究、核验、Horizon与停止均需本机按真实权限执行。
