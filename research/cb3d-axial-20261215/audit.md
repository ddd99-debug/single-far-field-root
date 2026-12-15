# 数学审核与输入核对

所有数学请求都送到原生 Rethlas 独立核验服务。核验正文从原题物理条件和承重引理开始。复核顺序、引用检查和每个原始结论均保留。下列数字统计原生核验的 JSONL 记录条数。数学范围以每个目录中的 request.json 所载完整陈述为准。

| 稿件 | 原生运行 | 结论 | 缺口 | 关键错误 | 正文检查 | 引用检查 | 绑定 |
|---|---|---|---:|---:|---:|---:|---|
| [II](axial-annulus.md) | [20261215T003301Z_afbbbf3b5396](annulus-review-01/verification.json) | correct | 0 | 0 | [35](annulus-review-01/checks/statement_checks.jsonl) | [10](annulus-review-01/checks/reference_checks.jsonl) | [SHA-256](annulus-review-01/binding.json) |
| [I A](reference-theorem.md) | [20261215T003836Z_66bfd4f4fcce](reference-review-01/verification.json) | correct | 0 | 0 | [35](reference-review-01/checks/statement_checks.jsonl) | [10](reference-review-01/checks/reference_checks.jsonl) | [SHA-256](reference-review-01/binding.json) |
| [I B 初稿](nonflatness.md) | [20261215T004311Z_f3d98ed373de](nonflat-review-01/verification.json) | wrong | 1 | 0 | [37](nonflat-review-01/checks/statement_checks.jsonl) | [5](nonflat-review-01/checks/reference_checks.jsonl) | [SHA-256](nonflat-review-01/binding.json) |
| [I B 修订稿](nonflatness-v2.md) | [20261215T004953Z_f3d98ed373de](nonflat-review-02/verification.json) | correct | 0 | 0 | [41](nonflat-review-02/checks/statement_checks.jsonl) | [10](nonflat-review-02/checks/reference_checks.jsonl) | [SHA-256](nonflat-review-02/binding.json) |

## 输入与修订

I B 两版陈述逐字相同。首版第 I.4 节没有保证达到负目标之前已离开共同流体。修订版用 I.3 的连通分支上界作统一实缩放，使目标在该分支内确实不可达。两版请求、返回、失败检查与逐条记录均保留。核验信息按原件给出，旧版不列入最后成果。

II 的式 (11) 中按雅可比换元先得到含权 A 的积分上界。在轴向窄窗，A 最终不超过 1，因而可以放宽成逆权上界。离轴窗口内的权有统一正上下界。合订版末页说明这个估计。

## 运行信息

核验模型为 gpt-6.3-astra，推理强度 max。核验服务在本机使用已定制的 887cc46。只读比较时官方上游为 e7e48a6，生成侧的原生 MCP 位于该检出。两处原有修改都予以保留。没有启动 Horizon、Lean 或旧长期任务。没有建立自动续跑。

## 原文回执

### II

[完整请求](annulus-review-01/request.json) · [审核回执](annulus-review-01/response-body.json) · [逐条记录](annulus-review-01/checks/statement_checks.jsonl) · [失败检查](annulus-review-01/checks/failed_checks.jsonl)

RETHLAS_VERIFIED。按原文顺序核查正文及附录共 35 项，并核对 10 项引用和相关定理，未发现逻辑错误或证明缺口。远场相等与唯一延拓推出 B 的旋转对称性。附录的远场估计与第 2 节的符号分支计数给出齐次倍增估计。第 4 至 6 节用线势和局部能量估计证明极限场在一段轴线上可正则延拓，且轴上迹不恒为零。第 7 节分别在两个障碍物各自的外域追踪梯度流，无需假设隐蔽流体中的两场相等。由此得到的能量下界随半径趋零而发散，与式 (8) 矛盾，故式 (1) 对所有 0<L≤R 一致成立。已核对 [Armstrong–Silvestre 命题 2.1](https://arxiv.org/pdf/1102.1673#page=3)、[DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6) 及指定提交中的 R27、R2467、R2470。结论限于所述排除条件，未作 Lean 形式化。本次使用本地 Rethlas 887cc46，上游为 e7e48a6，版本差异已记录。

正文 SHA-256 为 `993f7810c3c98f2dd85376097c00ae4e2d58cbe68d1e9b4a08ea228efa880b5e`。

### I A

[完整请求](reference-review-01/request.json) · [审核回执](reference-review-01/response-body.json) · [逐条记录](reference-review-01/checks/statement_checks.jsonl) · [失败检查](reference-review-01/checks/failed_checks.jsonl)

RETHLAS_VERIFIED。按原文顺序核查了 35 项论证和 10 项引用，未发现逻辑错误或证明缺口。I.2 先固定每个极限场，再用其自身的物理解序列转移符号和球面上界，因此 H 只依赖 k、R。I.3 用无零射线把环窗置于实际公共外域，结合环窗定理排除不同的 B。两种截面条件及高度反向情形均成立。II.7 式 (11) 换元直接给出更强的上界 4∫_{Q_n} A_n。由第 4 节的对数估计，充分大时整个 Q_n 上有 0<A_n≤1，故文中的倒数权上界也成立。[Armstrong–Silvestre 命题 2.1](https://arxiv.org/pdf/1102.1673#page=3) 和 [DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6) 的适用条件与文中用法相符。R27、R2467、R2470 已按本地 Git 中指定提交 c6c6416 的原文核对。本次使用本地 Rethlas 887cc46，上游为 e7e48a6。结论限于所述子类，未经 Lean 形式化。

正文 SHA-256 为 `a3c301573ce0648c9e8ba462d78daf5ac72b2a3768ed247dfe70b1ffa3b3ed76`。

### I B 初稿

[完整请求](nonflat-review-01/request.json) · [审核回执](nonflat-review-01/response-body.json) · [逐条记录](nonflat-review-01/checks/statement_checks.jsonl) · [失败检查](nonflat-review-01/checks/failed_checks.jsonl)

逐段核查了第一部分、第二部分及附录，发现一处影响结论的缺口。轴上环域论证允许两条轨线在 E_n 内到达目标值。I.4 的离轴论证还需证明所选终点在 E_n 外。式 (11) 换元后直接得到的权重是 A_n，轴上窄条内最终有 A_n ≤ 1，故文中的较弱上界仍成立。[Armstrong–Silvestre 命题 2.1](https://arxiv.org/pdf/1102.1673#page=3) 和 [DLMF 公式 10.49.6](https://dlmf.nist.gov/10.49.E6) 均适用。此判定针对所提交的证明，未发现 (N) 的反例。

正文 SHA-256 为 `9dee6a32fa5be950857ecd1264269f3bc07c26bcf2e818b676c65ef89dac1890`。

### I B 修订稿

[完整请求](nonflat-review-02/request.json) · [审核回执](nonflat-review-02/response-body.json) · [逐条记录](nonflat-review-02/checks/statement_checks.jsonl) · [失败检查](nonflat-review-02/checks/failed_checks.jsonl)

RETHLAS_VERIFIED。核查了 41 组推理和 10 项引用，未发现关键错误或论证缺口。第 II.2 节通过计算远端截线上的符号区间数，独立证明了齐次倍增估计 (2)。第 I.4 节在整个右侧连通分支上保证 |f|<1/2，因此到达 −3 的路径必先离开 E，后续推理无需假定两场在隐蔽公共流体中相等。第 I.5 节证明，若 (N) 失效，便会出现已排除的离轴窄带 (W)，或违反轴上环域结论 (1)。因此所述统一下界成立，一般轴对称唯一性仍未解决。已核对 [Armstrong–Silvestre 命题 2.1](https://arxiv.org/pdf/1102.1673#page=3)、[NIST DLMF 10.49.6](https://dlmf.nist.gov/10.49.E6) 和指定提交中的三份原稿。本次使用本地 Rethlas 887cc464，上游为 e7e48a6d，未进行 Lean 形式化验证。

正文 SHA-256 为 `790d8fcc72e5a7826fc9abf10bf192b79724acfab3eb229717352dabfca4a87a`。

## 校验说明

本机核对了送审正文与本地原稿逐字一致、服务保存的提示同时含完整陈述和完整正文、服务结果与 HTTP 返回逐字段一致，以及各文件摘要。便携包不复制进程原始日志，日志摘要仍在 binding.json。完整日志在本机对应审核目录的 log.md。
