# C158 working blueprint, revision045

CHECKPOINT. The complete proof dependencies and continuous certificate
derivations are in DEPENDENCIES_022.md, REDUCTION_AND_TRANSFER_001.md,
CONTINUOUS_CERTIFICATE_PROOF_006.md and017, NODE_INPUT_PROOF_021.md,
PHYSICAL_CLOSURE_019.md and the current exact coverage ledger.

The original task statement is preserved verbatim below. Its historical
setup language does not supersede the current sole-author/root-managed
role separation. No verifier or Goal action is taken by this author.

# Main target

## statement

# C158：原四次体全部比例、六轴入射的完整明确频带

状态：PREPARED；网页总控发布的下一轮任务，尚未启动本地研究或创建真实 Goal。日期：2026-10-21（Asia/Shanghai）。

你是本地 rethlas / archon / Horizon 工作流的本轮总控。完整消费本包并执行 A158；持续授权包括本轮私有归档上传和通过已授权、实际支持的接口创建本轮 scoped Goal。先核对本轮是否已消费，避免重复 activation、作者或 Goal。C157 已完成，不重开它。

**本轮没有固定研究 deadline，没有十小时上限，没有固定最多几次修复，也没有按小时强制终场或切换路线。以整个 A158 完成为成功条件；CHECKPOINT 是可恢复进展。**

## 1. 已接受起点

原体、场与远场归一化固定为
\[
K=\{x\in\mathbb R^3:\textstyle\sum_{j=1}^3(x_j^4+x_j^2)<1\},\quad
D_\rho=\rho K,\quad U_B=e^{ikd\cdot x}+u_B^s,
\]
\[
u_B^s(r\theta)=r^{-1}e^{ikr}F_B(\theta;k,d)+O(r^{-2}).
\]
所有观测方向的完整复远场、原单位平面波、原三维声软问题、所有共振和重数均保留。

C157 在原 activation C157_20261021T031027Z 完成：
\[
\Re U_{\rho K}(r_*e_2;k,e_1)>701/1000,\quad
\rho\in[19/25,77/100],\quad k\in[16,65/4],
\quad r_*^2=(\sqrt5-1)/2.
\]
实际原生核验 20261021T061334Z_982b7f567516 返回 correct，等级 CERTIFIED_NUMERIC，保留明示 IEEE 算术前提。它不是 Lean，也不证明完整位似族。C157 Goal 的归档实际回读为 complete；旧两个受保护 Goal 为 paused。见 SOURCES.md 与证据审计。

本轮复用其成功链：精确满足外部 PDE 的有限源近似、原曲面连续 H1 残差、实际法向误差、完整双项 Green 公式、外壁非零见证。无需返回已失败的辐射左零空间分离，也不把压缩矩阵、离散残差或源拟合条件数作为真实物理证书。

## 2. 唯一主目标 A158

证明
\[
\boxed{\ \forall d\in\{\pm e_1,\pm e_2,\pm e_3\},\
 \forall\,0<\rho<1,\ \forall\,0<k\le20:\quad
 F_{\rho K}(\cdot;k,d)\ne F_K(\cdot;k,d).\ }
\]

先完整证明 d=e1，再支付带符号坐标置换协变性，推得另外五轴。六轴不是任意 d。终点 k=20 必须包含。

完成后可由已有物理恒等式给出各参数完整壳域本征空间上的严格实际配对和正距离；这不是额外求解条件。A158 不宣称全正频、任意方向、T_QN、一般 CB 或新的 Xi 到达。

## 3. 新增工作域

完整读取 C155 已接受证明中的闭比例界、全比例低频界及碰撞必要能量不等式：
\[
k^2R_{\max}^2>\frac{\pi^2}{(1-\rho)^2}+6,\qquad
R_{\max}^2=(\sqrt{21}-3)/2.
\]
本包的精确归约给
\[
\rho_{\rm new}>1881/2500>3/4,\qquad k_{\rm new}>29/2.
\]
若 rho≥5/6 且 k≤20，则必要不等式左侧<320、右侧>330，矛盾。因此只需覆盖
\[
\mathcal R=[3/4,5/6]_\rho\times[29/2,20]_k
\]
中尚未由旧接受定理、曲壳条件和 C157 原闭盒排除的部分。

建立全矩形的精确覆盖账本：每个闭单元由旧定理、曲壳排除、C157 或新证书之一负责；允许重叠，不能遗漏接缝、角点或 k=20。若用更紧曲线域，须证明其与旧区域的并集精确覆盖目标。仅画剩余域或采样栅格不完成覆盖证明。

缩放后
\[
U_{\rho K}(x;k,e_1)=U_K(x/\rho;\kappa,e_1),\qquad\kappa=\rho k.
\]
所需固定体频率落在 [87/8,50/3]。实际 rho-kappa 目标是
\[
3/4\le\rho\le5/6,\quad(29/2)\rho\le\kappa\le20\rho,
\]
不是整个外包 rho-kappa 矩形。边界误差可以在整个频率包络上建立，点值证书只需覆盖真实目标及受控的局部外包。

## 4. 主攻方法与本轮新起跑工具

按 kappa 分片构造固定 K 上的精确有限源族；同一频率片的全曲面 H1 证书复用到多个 rho 观察片。冻结源、系数、实际运算图、输入字节及每项误差。不同片的近似系数不必解析接合，每份都必须指向同一唯一实际散射解。

本包提供待正式核验的新引理：
\[
|u_h(x/\rho)-U_K(x/\rho)|\le29G+\frac85T,\quad
G=\|u_h|_\Sigma\|_2,\quad T=\|\nabla_\Sigma u_h|_\Sigma\|_2,
\]
适用于全部 x∈Σ、rho∈[3/4,5/6]、0<kappa≤50/3，并保留两项 Green。
完整证明和22项有理常数检查在 coordinator_audits/C158_TRANSFER_DERIVATION.md；等级 AUTHOR_RESEARCH，不继承 C157 的 correct。必须将它或更强替代的完整证明纳入本轮送审。

例如 G≤1/400、T≤1/40 会给误差≤9/80，但这只是可用的充分预算。不要把它当作已实现事实或强制所有片使用的唯一预算。

建立有限外壁观察图册。每片可选择原外壁上的明确固定点、固定单位复相位后的实部、复模或已支付范数的线性测试。只需真实见证严格非零。不要要求旧点实部在整个新域始终为正；单点趋零也不代表同远场。

## 5. 必须完成的交付

1. 原物理 A158 完整冻结 statement/proof/dependencies；明确旧接受、新解析推导、新数值证书的边界。
2. COVERAGE_LEDGER.json 与严格的 COVERAGE_PROOF.md，逐单元绑定闭开端点、责任定理、源族、证书哈希、实际余量与接缝覆盖。
3. 全部新频率片的实际候选、连续 H1 残差证书、源内置性、几何、频率/空间尾、舍入与运行前提。
4. 全部新观察片的有限场严格下界、真实误差上界及正差；完整外壁非零→完整复远场不同。
5. 真实非作者 native 返回覆盖完整 A158，准确绑定实际消费的 proof、依赖与全部覆盖项。修订另冻，保留原件。
6. 私有数学提交、全部新增路径原字节回读、独立终场提交及其回读；真实 Goal 与本轮自有进程终态。

新辅助引理、一个新盒、几条频率片或认证软件框架只能记进展，不能满足 A158 done_when。不要悄悄缩小目标结案。真实精确反例若出现，按原量词与独立验收处理；认证失败不是反例。

先读 MATHEMATICAL_PROGRAM.md、EXECUTION_CONTRACT.md、GOAL_SPEC.json、HOSTILE_REVIEW.md 和 SOURCES.md。本轮完成或确有具体不可继续的障碍时，给准确结论与首个未证箭头；不自动启动 C159。

## proof

First open arrow: Every unpaid original leaf -> complete continuous H1 and a strictly positive full physical observation margin.
The current coverage counts are {'C155_RATIO': 44, 'C158_AUTHOR_CERTIFICATE_UNION': 164, 'UNCOVERED': 377, 'C155_ENERGY': 531, 'C157_ORIGINAL_BOX': 6}. No full independent acceptance is claimed.
