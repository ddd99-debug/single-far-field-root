# 固定输入量词与文献核对

原题始终是 ∀预先固定 k>0,d∈S¹，∀原光滑 Jordan 材料对，单位 p=exp(ikd·x) 的单列完整复远场相等 ⇒ 材料相等。没有改成障碍对依赖的输入、全 DtN、多频或有限 Fourier 数据。

## 指定一手文献

**Liimatainen–Lin–Ola，arXiv:2610.12206v1，Theorem 1.2 / Remark 1.4。** 一手 PDF、HTML 与提取文本已下载到 downloads；hash 见 downloads/ACQUISITION.json。定理的完整假设为：有界 C∞ 平面外域容器 Ω；D_j 紧含于 Ω、边界 C∞ 且有限分量、Ω\cl(D_j) 连通；实势 q_j∈C^(1,α)(clΩ\D_j)，0<α<1；0 不是各 −Δ+q_j 的 Dirichlet 本征值。对**每个固定配置对**存在非零 f∈H^(1/2)(∂Ω)，可依赖两个配置，使两 Neumann 迹相等蕴含 D₁=D₂。Remark 1.4 明说这种依赖。主控已读原定理、说明及 §4.2–4.3 的选取输入与上下界矛盾证明；关键输入为 u_(1,σ,h) 的 CGO 迹 f_h，且 h 按配置选小。本文没有审完其全部外部依赖，也不把其定理作为本轮证明依赖。即使令 q_j=−k²，仍未支付把 f_h 换回本题固定平面波实际迹的步骤。[原文](https://arxiv.org/html/2610.12206v1#S1.Thmtheorem1)

**Savina，arXiv:1009.1262v1，Theorem 3.1。** §3 展示的前提明确写 algebraic curve，a,b,c 实解析；全文引言/结论使用 nonsingular real-analytic curve 表述。按最窄已读假设记录，不据摘要推广。反射式含 −c₀u(Q) **加**从 Γ 到 Q 的完整 Green 型积分，核 V=V₁−V₂ 来自复化 Cauchy–Goursat 问题。Helmholtz 情形 a=b=0,c=k²>0，不能直接删掉积分。主控已读 §3、§4 证明结构入口和 §5.1，包括直线情形；没有把通用曲线反射作为承重定理，也不据未重建的 §5.1 推出任何特定解的积分不可能偶然为零。一般 C∞ 壁不具备本文所需 Schwarz 函数。[原文](https://arxiv.org/html/1009.1262v1#S3)

## 常数与作用域

DLMF 10.5.2/10.5.3：W[J_m,Y_m]=2/(πz)，W[J_m,H_m^(1)]=2i/(πz)，W[f,g]=fg'−f'g。故正实 z 上 H_m^(1)(z)≠0。10.17.5 对固定阶、规定支路/扇区给 H_m^(1)(z)~sqrt(2/(πz)) exp(i(z−mπ/2−π/4))；只用正实大半径校准，不将固定阶渐近当全模一致估计。于是 (i/4)H₀^(1) 的远场常数恰为 exp(iπ/4)/sqrt(8πkr)，与原题一致。[Wronskian](https://dlmf.nist.gov/10.5)、[渐近](https://dlmf.nist.gov/10.17)

整圆原源第 m 模（平均 Fourier）为

    b_m=−2i exp(ikd·o) i^m exp(−im arg d)/(πR H_m^(1)(kR))。

这是完整关联序列；“零模非零”或“每模非零”都不等于保留这个序列。A 路专门检验这种替代。

## 检索与未导入内容

原生 search_arxiv_theorems 已针对量词、边界有限阶、两相角度和比较域调用；实际返回保存在 runtime/*_raw.json 及各作者目录。检索返回的角点/导电体/多入射结果未被当作本题定理。B 对 HHT arXiv:math/0610975 §2 的全文读证与精确边界条件另见 B 文稿。较新分支定向索引由监督器交付 runtime/REMOTE_PLANAR_INDEX.md；索引不是证明，也不是世界首次性调查。
