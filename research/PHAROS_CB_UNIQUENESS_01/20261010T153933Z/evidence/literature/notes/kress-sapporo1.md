# Kress：经典唯一性与完整算子数据的边界

Rainer Kress, *Uniqueness and numerical methods in inverse obstacle scattering*。[指定原始教程](https://num.math.uni-goettingen.de/bibi/preprintserie/preprints/kress/kress-sapporo1.pdf)，无 arXiv 版本号；2026-10-10 下载现存文件。PDF 元数据创建于 2006-10-24、修改于 2007-02-02，只记录文件元数据，不冒充出版日期。

本地：[PDF](../papers/kress-sapporo1.pdf)、[正文](../papers/kress-sapporo1.txt)。读取 §§1–2、§5 的算子定义和 Theorems 5.1–5.2；数值方法其余部分未作审查。文献意见，非 fact。

## 精确范围

§1 背景为 R³ 中有界 C² 障碍、外域连通。Theorem 2.1 使用固定 k、**无限多个不同入射方向**的 sound-soft 远场。Theorem 2.2 使用**全部入射方向**和固定 k，确定障碍及其边界条件；本文条件为 Dirichlet 或 ∂νu+ikλu=0、λ≥0（含 Neumann）。

单平面波尺寸条件在 §2 为已知包含球半径满足 kR<π；文中引述 Gintides 放宽为 kR<4.49。后一个小数不是本轮独立核验的精确常数。Theorems 5.1–5.2 的采样/因子分解判据还假定 k² 不是 D 的 Dirichlet 本征值。

## 机制及审查价值

Theorem 2.1 在真正共同无界外域 G 之外选差域 D*=(R³\G)\D̄₁，利用有限本征重数与无限多入射场的线性独立性矛盾。作者明确指出：若共同外域不连通，直接把 D* 换成 D₂\(D₁∩D₂) 会破坏论证。此处直接支持项目保留隐藏流体的阅读纪律。

Theorem 2.2 通过混合互易和**两次 Rellich**从全角远场得到点源散射场相等，再令点源趋向暴露壁取得奇性矛盾。第一次得到所有 d 的平面波场；第二次需要点源远场的**全部观察角**。固定一个 d 只给一个点源观察角，不能启动第二次 Rellich。

§5 定义 Fg(θ)=∫A(θ,d)g(d)ds(d)，依赖完整双角核。数学测试函数/Herglotz 逼近本身不增加测量，但不能凭一列观测获得这些测试函数的实际散射响应。§2 还说明单平面波证明必须使用入射场的特殊性质，不能仅靠任意 Helmholtz 入射的结构。

## 可迁移技术

保留全部壁的差域定义；精确区分混合互易的数据量；完整共振子空间的有限维论证。无限维独立入射与谱排除均不可直接转移到本题固定 p。此旧教程不用于宣称截至今天的世界研究状态；指导文件无禁引。
