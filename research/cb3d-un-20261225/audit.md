# 核验边界与订正

**完整 CB 为 INCOMPLETE — OPEN。未作 Lean 形式化。** 原生审核只覆盖下面的能量排除定理，受检范围以第二次输入的英文陈述为准。完整原题的生成分支保留 [OPEN 记录](native/full/branch_states.jsonl)。没有把条件定理替换成完整 CB 送审。

| 送审对象 | 原始输入与回执 | 结果 |
|---|---|---|
| 第一版，径向能量与三重态变形 | [原稿](native/01/blueprint.md) · [原始判词](native/01/verification.json) · [服务结果](native/01/return.json) · [绑定](native/01/binding.json) | wrong。保留全部驳回内容 |
| 第二版，两种能量检验、共同附加入射代价和三重态变形 | [定理](native/02/statement.md) · [完整核验稿](native/02/blueprint_verified.md) · [原始判词](native/02/verification.json) · [服务结果](native/02/return.json) · [绑定](native/02/binding.json) | correct。critical_errors 与 gaps 均为空 |

第一版在 (C) 后断言非零 Herglotz 修正使出射场的壁值必然不同。常密度的球面积分可以在两层球面同时为零。第二版删去这句话，改以实际的 $U-p$ 和重新计算的压力证明入向系数与干涉项。明确实值模态的实维数和复化，加入点心乘子及 $L^2$ 修正的证明，整篇重审。历史原稿未改动，未另将第一版中无异议的分项作为认证。作者附稿中同类壁值措辞也已更正。点心公式最初工作笔记遗漏一项整面积分为零的常数方向通量，见 [修订说明](point.md) 和 [精确多项式复算](identities.py)。

[主稿](radiation.md) 与第二次受检证明逐字节相同。该定理的假设是 N 或 X 的指定几何，包括完整室谱及任意隐藏共同流体。它给出严格必要条件、违反这些条件的排除定理、三重共振的非空形变族和共同修正的大小约束。它没有证明每一对几何都违反必要条件。没有就一般 N、一般 X 或完整 CB 获得独立全链证明。

[入口](entrance.md)、[内流与导数](flux.md)、[外域选心与动量](point.md)、[R998 数值阈值的解析应用](correction.md)、[容量和内在距离](transport.md)、[换壁比较](authors/comparison.md)、全部其他 authors 文件均为作者稿或交叉反查。与已审定理重合的部分以该定理的原始字节为准。三叶与多叶的压力测试尤其依赖分步极限，未获原生整稿回执，不作为已审主定理的输入。没有假定补充上界 (G) 成立。

## 可复核性

只用原生 Rethlas。生成侧使用上游 e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7 的本地工作副本，核验服务使用既有 887cc46427636bbdd235160a112f9a30ae81d040 的本地安装。预检两个工作副本分别已有 6、69 条状态变化。未重装、重置或覆盖这些既有改动。版本有差异，不能声称是同一干净构建。服务自报 gpt-6.3-astra / max。核验回执记载定理检索接口出现 HTTP 500，并改以网页资料核查标准结果。此处只使用实际返回的判词，无其他审核系统或人工专家验证声明。

每次均保留原生请求、工作端 prompt、verification.json、服务返回和时间戳。校验脚本以实际 run ID、陈述、正文重建工作端输入，比较时只归一换行。逐项比较服务报告、判词和修改提示。主稿字节另用 SHA-256 固定。未复制私人会话、服务推理日志、令牌或账号信息。作者数学记录见 native/full 下的 proof_steps.jsonl 和 failed_paths.jsonl。

在解压后的目录执行 python verify.py 可核对清单、两次回执绑定及正文。执行 python identities.py 可核对壁面通量多项式与种子行列式。若本地拥有相应完整历史，执行 python verify.py --git-dir /path/to/repository/.git 还能核对 sources.tsv 指向的历史字节。脚本只做所列核对，不能替代数学审核。
