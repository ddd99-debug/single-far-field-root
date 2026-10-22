# 2509.20695v1：完整阻抗接口的适用范围

2026-10-22，sub2，本次 global-base 探针的文献阅读记录；ADVICE，非事实。

Tristan Goodwill, Shidong Jiang, Manas Rachh, Kosuke Sugita,
“A domain decomposition method for computing the scattering matrix of waveguide circuits”.
[原始 v1](https://arxiv.org/abs/2509.20695v1)；
本地原文：../papers/2509.20695v1.pdf；文本同名 .txt。

实际阅读：文本 1–65、160–1035 行，涵盖承载本探针的 §§2–4、
完整模态、局部混合问题、接口合并及算法入口；未声称读完全部数值实验。

Theorem 2.2 保证传播系数唯一，允许陷获场存在。
Lemma 3.1 的局部 Dirichlet–Robin 问题才是完整场接口的入口。
Theorem 3.2 使用传播模态投影后的有限系统，不能提供完整场逆。
合并公式 (3.21)–(3.23) 可借鉴；(3.24) 的截断误差讨论不足以支付本项目的全空间逆。
Theorem 4.1 处理指定端口角点的积分方程 Fredholm 性，不给任意长有限回路的统一补空间界。

本探针采用完整弱迹空间及其对偶，并在具体圆环中直接计算所有端口模态。
不把传播系数唯一、有限矩阵可逆或数值收敛升级为完整双核及补空间定理。
