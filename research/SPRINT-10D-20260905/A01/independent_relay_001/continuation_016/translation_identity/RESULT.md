# 精确轴向平移系数

终态：PROVED，仅针对 STATEMENT.md 的精确 transfer identity；核对层级
为 AUDIT_FINDING_ONLY，尚无本稿新的 native verifier 或 Lean 验证。

两端 Legendre 轴都取同一个全局 +e_z、source 在 target 上方时，完整
证明得到

    T_lm=(2l+1)j_l(a_i)L_m(partial_R)h_l(R)/h_m(a_j).

下方源恰乘 (-1)^(l+m)。目标径向导数系数将 j_l(a_i) 换为 j_l'(a_i)。
没有额外 4*pi、i、2m+1 因子，也不需要除以可能为零的 j_l(a_i)。

完整证明独立核对了基本解的分布符号、所有阶 solid-harmonic 微分、
source-center 变量反向的符号抵消，以及局部复 R 圆盘上的全 l 几何
majorant 与 Cauchy 求导界。必须先用 Delta_center h0=-h0，之后才能
把 H_m(partial_center) 的作用化为 L_m(partial_R)；这不是任意函数上的
算子等式。

diagnostic.py 的 translation_numerator(l,m) 返回精确 Gaussian-rational
Laurent 系数，使 L_m h_l=exp(iR)Q_lm(R)。实际浮点对照覆盖 378 个
transfer entry 及 378 个径向导数；最大绝对差分别约 5.92e-14、7.34e-14。
首次缺 NumPy 的 import 失败及换用已有 bundled Python 后的真实成功
均已保留。数值对照仅用于诊断，不是 quadrature error 或物理根证书。

下一步仍需调用方证明全 source-mode 转移算子尾界及求逆误差，并完成
真实 normal trace 根认证。本包未证明任何 physical counterpair，未改
原始固定单平面问题，未执行 root 或另一球面 lane 的运行。

复现：使用 RUN_RECEIPTS.json 中成功的既有 bundled Python，在此包的
一份独立工作副本上执行 `python -B diagnostic.py`，须保证副本中没有
DIAGNOSTIC.json；脚本拒绝覆盖已有结果。当前原件保持封存，字节复核
使用 MANIFEST.json 与 CHECKSUMS.sha256。
