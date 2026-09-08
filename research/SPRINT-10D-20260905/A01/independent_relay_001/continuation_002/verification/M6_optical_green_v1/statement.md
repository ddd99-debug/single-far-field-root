# M6_optical_green_v1: exact auxiliary countermodel, NOT original sound-soft counterexample


固定任意 $k>0$、$d\in\mathbb S^2$，入射波严格为

\[
p(x)=e^{ikd\cdot x}.
\]

存在不同的有界开障碍物 $D_1,D_2\subset\mathbb R^3$，边界为局部单侧 $C^\infty$ 曲面，各自外域 $G_i=\mathbb R^3\setminus\overline D_i$ 连通，以及场

\[
U_i=p+w_i,
\]

满足以下全部条件：

1. $(\Delta+k^2)w_i=(\Delta+k^2)U_i=0$ 在整个 $G_i$；$w_i$ 外向并光滑到障碍物边界附近。
2. 按 $w_i(r\theta)=e^{ikr}F_i(\theta)/r+O(r^{-2})$ 的同一规范，完整复远场严格相同：$F_1=F_2=:F$。
3. 该完整复远场还精确满足
   \[
   \operatorname{Im}F(d)=\frac{k}{4\pi}\int_{\mathbb S^2}|F(\theta)|^2\,dS_\theta.
   \tag{OT}
   \]
4. $G_1\cap G_2$ 中有一个含原点的有界分支 $C_0$，在其每一点 $U_1\ne U_2$。
5. 存在共同边界分量 $\partial Q\subset\partial D_1\cap\partial D_2$，在全部该边界上
   \[
   |U_i|\ge\frac{1341}{7921}>0.
   \tag{BC-fail}
   \]

因此，即使补入 (OT)，这些前提仍不能推出所有公共外域分支上的场相等。(OT) 在本文中只是一条已逐项验证的标量等式。本文不声称存在满足所有入射方向的物理散射算子，不声称酉性、局部无吸收边界条件或真正声软可实现性。


Audit only this complete scoped theorem and proof. The complete original sound-soft single-far-field uniqueness goal remains UNRESOLVED. These fields strictly fail the entire-boundary Dirichlet condition. Do not upgrade a scalar optical identity to operator unitarity or physical realizability.

Execution constraints: gpt-6-astra / ultra; no installation, upgrade, paid API fallback, external publication, Device B actions, or changes to the submitted proof. Mathematical errors/gaps must be reported.
