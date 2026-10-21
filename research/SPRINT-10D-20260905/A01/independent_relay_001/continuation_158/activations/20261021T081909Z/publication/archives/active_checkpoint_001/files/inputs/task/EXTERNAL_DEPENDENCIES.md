# 原始文献与实际用途

本轮网页总控重新打开并读取原始作者PDF：
E. A. Spence, S. N. Chandler-Wilde, I. G. Graham, V. P. Smyshlyaev,
A New Frequency-uniform Coercive Boundary Integral Equation for Acoustic Scattering,
Communications on Pure and Applied Mathematics 64 (2011), 1384–1415,
DOI 10.1002/cpa.20378。

作者PDF：https://people.bath.ac.uk/eas25/scom.pdf

当前主要用途为Lemma 2.2的Morawetz–Ludwig恒等式、Lemma 2.4的出射远球通量极限、Lemma 2.5的积分形式，以及C157已写出的外域实例化。C158新增传递引理在本包重列承重计算，可逐步复核。

该文的star-combined算子与其coercivity适用条件不能自动套给普通CFIE或任意离散矩阵。C157实际成功路线是精确PDE候选加连续边界误差，不需要把一次浮点求逆的条件数冒充连续逆界。若本轮改用另一路线，必须重新给出该算子/空间/法向/耦合参数的准确条件和原始引用。

引用论文提供恒等式和稳定性背景，不提供C158候选残差、非零见证或覆盖；这些必须本轮实际完成。其它Rellich、外域Dirichlet唯一性、缩放和完整物理配对使用已有冻结完整证明并保留原假设。
