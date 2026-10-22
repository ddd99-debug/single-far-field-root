**Diao–Fei–Liu：导电面条件也不等于自由声软法向源**

2026-10-22 UTC；既有 sub58；ADVICE_ONLY；这是面源模型的定向补筛，不是另一独立路线。

本次实际读 [正式版 Local geometric properties of conductive transmission eigenfunctions and applications](https://doi.org/10.1017/S0956792524000287)，European Journal of Applied Mathematics 36 (2025), 538–569；2024-09-18 首次在线发表。arXiv:2206.01933 当前仅 v1（2022-06-04），只核其版本与正式版对应关系，不冒称两版逐字相同。

原模型 (1.1)：
\[
(\Delta+k^2q)w=0,\quad(\Delta+k^2)v=0,\quad
w=v,\quad\partial_\nu w-\partial_\nu v=\eta v,
\qquad q=1+V.
\]
Theorem 3.2 是二维凸直扇区局部结论：全域有界 Lipschitz、补集连通，\(v,w\in H^1\) 是该传输对；局部 \(q\in H^2\)，\(v,\eta\in C^\alpha\)，\(0<\alpha<1\)，\(\eta(0)\ne0\)，开角严格小于 \(\pi\)。结论 \(v(0)=0\)。Theorem 3.1 改用带明确逼近速度与核增长控制的 Herglotz 逼近，未在当前任务调用。

完整 carrying identity 是证明中的 (3.30)，\(u=w-v\)、\(u_0\) 是含 q 的 CGO：
\[
\int_{\Lambda_h}[u\partial_\nu u_0-u_0\partial_\nu u]
-\int_{\Gamma_h^+\cup\Gamma_h^-}\eta v u_0
=k^2\int_{S_h}(q-1)v u_0.
\]
其面首项是 \(\eta(0)v_j(0)\int_{\Gamma_h^\pm}e^{\rho\cdot x}\)，其余项逐一保留在 (3.31)–(3.32)；并非任意复面密度都有非消失首项。

**适用性判断。** 取声软场的内部零延拓时，壁值为零、法向跳跃为真实 \(q_j\)。有限有界 \(\eta\) 乘零迹不能产生该跳跃。设两局部场为同一个自由场又使对比度/跳跃均为零。原 X 已有 \(U_j(0)=q_j(0)=0\)，仅得到顶点值为零没有新增信息。没有作三维所有定理或全文正确性判断。

阅读：正式 PDF pp.538–539 模型（文本 L1–85），pp.542–543 几何与 Theorems 3.1–3.2（L275–365），p.545 Lemma 3.1（L452–471），p.547 的完整 (3.30)–(3.32)（L577–628）。没有读完其 CGO 构造或 remainder 估计、三维 §§4–5。来源为出版社公开 PDF，下载/提取各一次。散列见 [总阅读账](U_X_CGO_PRIMARY_READ_LEDGER_20261022.md)。
