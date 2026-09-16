# R026/v017 — 精确来源与本轮使用范围

所有旧数学保持作者候选状态。本轮直接读取附件第3轮 RESULT/HANDOFF，没有重审或重跑全历史。
INPUT.json 的 bytes、SHA-256 与 Git blob 是每份本地冻结输入的身份；这些哈希不是缺失正文的替代品。

## 承重原文

[S1] `sources/R026_v016_RESULT_original.md`，配套 `inputs/round03_certificate_original.json`。
使用其同一 M256 候选、完整实际内 Dirichlet 层势构造、实管合法性和原整数 Chebyshev 球。
原验算器字节保存在 `sources/round03_enclosure_code_original.py`，只查它的有限多项式支持和误差传播，未执行旧 main。
本轮的新旋转带核界、加权代数界、真实非零系数及预校正由本版证明和程序负责。

[S2] `sources/R026_v014_RESULT_original.md`，配套原 `inputs/auxiliary_constants_certificate_original.json`
和 `inputs/preconditioner_128_original.json`。仅复用已认证的完整高行 G 在 I1 内的预条件误差和有界逆，
并逐项推导 rho=1.002 的权变化；未重跑相容根、近似生成器、原矩阵验算或旧二阶程序。
本轮不把其定性局部分支半径等同于当前指定幅度已经认证。

[S3] `sources/R025_JORDAN_RESULT_original.md`，完整原文字节。
远端固定 SHA c5e6f368e4612fa9abfa6153613478e22c569c47 的
`research/WEB_B01_RELAY_20260913/WEB-B01-R025/v001_jordan_index/RESULT.md`
在本轮回读 §1/G1–G3，blob 为 23346ddd8b1addb84dd835f9ceec8b86dc797ed3，与本地原件一致。
本稿 §7 只实例化其几何条件，不重新证明全载荷定理，不把复传播同构当成实形状逆。

## 一手公式

[E1] NIST DLMF §10.49，特别 10.49.1、10.49.6 及球 Hankel 模平方式；
https://dlmf.nist.gov/10.49 。本轮核对准确有限式、分母全阶正项下界及复径向上界。
[E2] NIST DLMF §10.53，https://dlmf.nist.gov/10.53 ：整个球 Bessel 幂级数及尾项比估计。
[E3] NIST DLMF §10.60，https://dlmf.nist.gov/10.60 ：完整平面波球函数展开。
没有用固定模式的渐近替代全阶估计，完整截断余项写入证书；未分析任何外部 PDF。

## 文件读取身份

本轮 GitHub 初次 PR 状态：`/response/turn739`；固定 LATEST：`/response/turn740`；
R025 域陈述与 blob 回读：`/response/turn742`。这些是实际读取的响应标识，发布状态另存。
未取得新的独立审查；引用、作者重放与分支发布是不同状态。
