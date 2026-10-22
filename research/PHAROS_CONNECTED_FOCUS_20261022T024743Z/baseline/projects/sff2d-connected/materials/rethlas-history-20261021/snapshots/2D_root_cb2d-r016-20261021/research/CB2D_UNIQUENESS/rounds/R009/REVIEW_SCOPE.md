# R009 审查范围

本轮没有完整 M/N2、X2 或原题候选。以下检查是不同有限对象的定向重建，不能拼成对同一完整分支的两份新非作者全链验收，也没有 Rethlas/Lean 整题通过记录。

| 检查 | 冻结作者对象 | 真实覆盖 | 不覆盖 |
|---|---|---|---|
| C_REVIEW_002 | A001，`94db527c…` | 反射坐标位于真实环域、合法参考匹配等明确前提下的完整混合端点/切口公式 | A002、后续运输、一般到达与 M/N2；检查者新增 C9 |
| 新 R1 | MAIN002 `ACTUAL_OVAL_COVARIANCE_002.md`，`73ef6481…` | 原两壁上的单源矩数学测试极限；完整 Hankel、任意光滑弧长、弱导数、全壁误差、换序及两相 | 实际 collar 排除、单源矩被迫为零、原 S/mu 或一般 M/N2/X2 |
| 新 R2 | B003，`d07164cb…` | 明确继承原 S 和 R007 准确局部继续前件后，所选根/路径的物理芽匹配、固定横截路径族源极限、两端半项及返回同根的圈 | 不同根的完整比较、全环域单值 H2、任意到达路径积分、原 mu 零质量、M/N2/X2 |

三项结论均为 **AUDIT_FINDING_ONLY**，相应数学主张维持 D。C 是 A001 的非作者检查者；R1、R2 是本轮新建的非作者检查身份，其实际 thread.started/模型上下文见派发记录。原二维 main 没有替换。

首报原件与 SHA256：

- [C002 首报](results/frozen/C_REVIEW_002/FIRST_REPORT_002.md)：`e77cc1cef833aa4a5dad73699836981c00434b4648115dc7eff5c8d6ec6d4095`。必须连同 [范围附记](results/frozen/C_REVIEW_002/FIRST_REPORT_SCOPE_NOTE_002.md) 使用：检查者把自己的“当且仅当”措辞改为充分条件；原首报未回写，作者原充分条件没有因此失效。
- [R1 首报](results/frozen/R1_COVARIANCE_REVIEW_004/FIRST_REPORT_004.md)：`86d9c7e6c47edc3aec2d17a895661de533f9332c3f96c3012d3df7dbeddbc90f`。
- [R2 首报](results/frozen/R2_TRANSPORT_REVIEW_004/FIRST_REPORT_004.md)：`2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14`。

R1 补写了显式 Hankel 余项、二阶弱导数、非 L1 尾项的 Fourier 处理、零频补集、全壁拼合和三变量绝对界等证明细节。其检查支持原有限陈述，但这些新写细节不能倒记成作者原文逐行已有，也没有另获一次独立审查。纯对数 cutoff 的任意阶误差不扩张到完整 Hankel 余项或主项误差。

R2 独立核读了 R007 B002 作者证明与准确首报，确认所用局部接口和假设吻合；不声称重新审完原 S 存在链、十九前件或旧测度链。其 [补充稿](results/frozen/R2_TRANSPORT_REVIEW_004/REVIEWER_SUPPLEMENT_004.md) 的不同根开路径式及非横截路径范围测试是检查者新增，**未独立再审**。这与 C003、MAIN004 中相应作者推导一致，也不能凭一致意见升级。

MAIN004 对 MAIN003 未指定的跳向约定作了明确说明：若跳取 L−R，则界面项为 `j ∂n u − u ∂n j`。原 MAIN003 不改，MAIN004 的新增方向说明与完整再攻击仍为作者级，未套用 R2 对 B003 的范围。

原 main 对实际后到报告的采用边界由 [最终数学裁决](results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md) 给出；该裁决本身不是新的非作者审查。所有旧轮首报、后到次序、缺失记录及作用域均保持原样。
