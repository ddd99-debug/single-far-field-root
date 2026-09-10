# 独立基础接口核对

终态：PROVED。范围仅为 STATEMENT.md 的单侧光滑 Dirichlet Helmholtz
解在每个边界点具有某个非零有限阶 jet；本次证明并未经过新的 native
verifier 或 Lean，核对层级为 AUDIT_FINDING_ONLY。

完整证明在 PROOF.md。先选取非零实分量并作 exp(k t) 调和提升，再使用
法坐标精确得到切向—法向 block diagonal 矩阵。偶反射系数保持 Lipschitz
和一致椭圆；奇反射解的弱方程没有界面 delta。完整 Euclidean Rellich
计算给出有限频率与小球高度的多项式下界，直接排除所有 jets 同时为零。
因此无需把任意 C∞ 边界当作解析边界，也无需假设每点法向一阶导数非零。

精确标准来源为 Kenig--Zhao arXiv:2102.07281v1 Section 3 的 Proposition
3.10 与 Corollary 3.28；完整所用证明已读，实际范围与未读依赖见
SOURCES_AND_SCOPE.md。主证明自行推导所需恒等式，没有把未读的 AKS
一般度量证明或 Section 4 的外部 AE 推导作为隐藏前提。

需要明确的限定：非零必须指该点所邻接的解的连通分支，或者直接假设
局部 germ 非零。若定义域可断开而只在另一分支非零，结论不成立。
此外 x_1 sin(k x_3) 精确说明有限阶不等于一阶。

边界导数的连续性来自已给的 C∞ 到边界假设。本包不核对 root 后续的
两场 jets 拼接、横截角或 compactness 论证，也不据此宣布完整固定单平面
散射问题已解决。对本局部引理没有剩余证明箭头；原问题所需的进一步
几何排除/唯一性不包含在本包结论中。

复核方式：逐节核对 PROOF.md 的 (1.1)--(5.2)，对照 KZ 的明确局部假设；
本目录 seal_package.py 只用于一次性的来源与文件字节封存，不进行数学求解，
且拒绝覆盖已有输出。后续按 MANIFEST.json 与 CHECKSUMS.sha256 逐项复核
确切字节即可。
