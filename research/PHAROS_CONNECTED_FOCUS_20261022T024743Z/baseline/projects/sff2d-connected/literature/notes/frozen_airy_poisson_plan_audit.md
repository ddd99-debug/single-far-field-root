# 冻结 Airy Poisson → 半群接口：独立反压审计

sub5，2026-10-21 UTC。**AUTHOR ADVICE；不是新事实、验收或完整构造。**
审计对象是 max3 的 GM `3ff9810c9e40e4dc`，时间
`2026-10-21T17:56:04.785556+00:00`，计划
`max3-direct-plane-airy-poisson-20261022`。读取时该项为 open/non-verifiable。
本件执行 [指定任务](../../tasks/helper_frozen_poisson_plan_counterpressure_20261021.md)，
保留 [404 行原始文献报告](bulk_poisson_primary_input_audit.md) 全文。

**判断：冻结机制有具体修复路径，算子符号和曲率幂次正确；最先要补的是
“同一单位平面波的出射 Poisson 解，在一个固定正截面上给出所用的
L² 初始向量”。不能在切点直接假定有限 L² 初值。**
这个缺口有具体的内部修复方式，不必等变系数层级完成，也不是应放弃该计划的证据。
下面只审这个接口，不接管 max3 的完整局部命题。

## 1. 符号、负载与函数空间的硬核对

取从切点进入阴影的有向弧长，切点为零，
\(\alpha=T(0),\ T'=-\kappa\nu,\ \nu'=\kappa T\)，冻结 \(\kappa>0\)。
记
\[
 \omega=e^{i\pi/3},\quad c=(2\kappa)^{1/3},\quad
 b=c^2/2,\quad u=b\sigma,\quad Y=cy,\quad z=-i\omega/2.
\]
从计划所用精确算子、\(s=\sigma/N,t=y/N^2\) 和载波
\(e^{iK(s+\alpha\cdot X(0))}\) 取领先阶，得到
\[
 [-\omega^{-2}\partial_y^2-2\omega\kappa y-2i\partial_\sigma]v=0,
 \qquad \partial_\sigma v=-zH_\kappa v,
 \qquad H_\kappa=-\partial_y^2+2\kappa y.                 \tag{1}
\]
这里用了 \(\omega^{-2}=-\omega\)，且 \(\Re z=\sqrt3/4>0\)。
半群空间为实测度下的 \(L^2((0,\infty),dy)\)，算子域为
\(D(H_\kappa)=\{w\in H^2\cap H^1_0:yw\in L^2\}\)。
该 Dirichlet realization 的特征值是
\(E_j=c^2a_j\)，\(\operatorname{Ai}(-a_j)=0\)，按 \(a_j\) 递增编号。
第一模衰减为
\[
 (\Re z)E_1=2^{-1/3}(\sqrt3/2)a_1\kappa^{2/3},           \tag{2}
\]
与既有 creeping 作用量一致。另一切点须重新取进入阴影的方向和原载波相位。

**同一平面波在体内的领先因子**，而非只在壁上的值，是
\[
 q(\sigma,y)=\exp[-i\kappa^2\sigma^3/6+i\omega\kappa\sigma y]
             =\exp[-iu^3/3+i\omega uY].                 \tag{3}
\]
它满足 (1)。散射场 \(S\) 的负载确为
\(f(\sigma)=S(\sigma,0)=-e^{-i\kappa^2\sigma^3/6}\)，
总场 \(v=q+S\) 为零 Dirichlet。
\[
 \|q(\sigma,\cdot)\|_2^2=(\sqrt3\kappa\sigma)^{-1}
 \quad(\sigma>0).                                     \tag{4}
\]
但 \(q(0,y)=1\notin L^2(0,\infty)\)，负侧则随 \(y\) 指数增长。
因此，若选择下述自然的全实轴 \(L^2_y\) 散射解，
**总场在正侧属于 L²，在零点和负侧不属于 L²**。
零 Dirichlet 也不等于零初值。正谱隙不能替代这些区别。

## 2. 第一个未付断言及最小修复

精确 Fourier 约定取
\(\widehat f(\xi)=\int e^{-i\xi\sigma}f(\sigma)\,d\sigma\)。
计划应明确采用的散射 Poisson 核是
\[
 \mathcal P(\xi,y)=
 \frac{\operatorname{Ai}(cy+\omega^2\xi/b)}
      {\operatorname{Ai}(\omega^2\xi/b)},\qquad \xi\in\mathbb R.       \tag{5}
\]
这在旋转法线上选择衰减解；回到实物理法线，其分子为
\(\operatorname{Ai}(\omega^2(\xi/b-n_{\rm sc}))\)，
其中 \(n_{\rm sc}=cN^2n\)，\(n\) 是物理法向距离；
沿 \(n=\omega y/N^2\) 正好成为 (5)。应按这个实际函数和
Fourier 符号识别出射性，不能按不同文献的 `Aplus` 标签识别。
其极点为 \(\xi_j=b\omega a_j\)，位于上半平面，
\(e^{i\xi_j\sigma}=e^{-zE_j\sigma}\)。共轭分支会改变这个结论。

**正侧零边界、正常向衰减和正谱隙仍不充分。** 未规定全实轴
Fourier/增长类之前，可以加入 \(e^{-zE_j\sigma}\phi_j(y)\)，
保持这些正侧条件，却改变实际输入；这不属于规定好增长类后的 (5) 的逆变换。
所需的第一新断言是：由同一 \(f\) 的全实轴出射 Fourier 解生成的
\(S\)，在指定增长类内唯一；\(q+S\) 在某个固定
\(\sigma_0>0\) 属于 L²，并且此后等于
\[
 v(\sigma)=e^{-z(\sigma-\sigma_0)H_\kappa}v(\sigma_0).     \tag{6}
\]
\(v(\sigma_0)\) 必须由 (3)、(5) 算出，不能自由选择。

一个很短、可由工人完成的**内部修复候选**：在全部实 \(\sigma\) 上要求
散射场的 L² 范数至多多项式增长。取
\(\rho(y)=\operatorname{Ai}(cy)/\operatorname{Ai}(0)\)，
它满足形式方程 \(H_\kappa\rho=0\)、\(\rho(0)=1\)，但不是零边界算子域中的向量。
写
\[
 S(\sigma)=f(\sigma)\rho-
 \int_0^\infty e^{-z\tau H_\kappa}f'(\sigma-\tau)\rho\,d\tau.       \tag{7}
\]
\(f'\) 只多项式增长，谱底严格正，使该 L² 积分有明确收敛机制。
核对方程、迹和 Fourier 变换后，它应给出 (5)。
两个这样的全实轴解之差为齐次 Dirichlet 解；每个非零谱分量
在 \(\sigma\to-\infty\) 指数增长，因此上述增长类排除它。
这说明“从照明过去选出解”可以严格表达；不能把总场也要求在负侧 L²。
再由 (4) 在固定正截面启动 (6)。本件给出修复架构，完整存在、迹、
出射延拓识别仍由 max3 书写和证明。

## 3. 同一平面波的系数：可检查的精确靶标

由 Airy Fourier 恒等式，\(\widehat f(\xi)=-(2\pi/b)\operatorname{Ai}(\xi/b)\)。
因此 (5) 所对应的**原输入**散射积分应是
\[
 S(\sigma,y)=-\int_{\mathbb R}e^{iu\zeta}
   \frac{\operatorname{Ai}(\zeta)\operatorname{Ai}(Y+\omega^2\zeta)}
        {\operatorname{Ai}(\omega^2\zeta)}\,d\zeta.        \tag{8}
\]
边界上按振荡积分解释，轮廓和旋转的极限须写清。
分子中的 \(\operatorname{Ai}(\zeta)\) 是同一平面波的负载，不可删掉。
也不可把非 tempered 的总入射场在全部实 \(\sigma\) 上直接作普通 Fourier 变换。

以 \(A(\zeta)=\operatorname{Ai}(\omega^2\zeta)\) 记分母。
Wronskian 核对给
\(\operatorname{Ai}A'-\operatorname{Ai}'A=-i\omega/(2\pi)\)。
在 \(\zeta=\omega a_j\) 的留数据此预告下列**应证明的全场恒等式**：
\[
 q+S=\sum_{j\ge1}
 \frac{\operatorname{Ai}(cy-a_j)}{\operatorname{Ai}'(-a_j)^2}
 e^{-zE_j\sigma},\qquad \sigma>0.                       \tag{9}
\]
本件不把“算出留数”当作已证明 (9)：还要排除轮廓余项，或用
(6) 加完整精确壁面电流来识别所有谱系数。后者避免用纯留数闭合
直接覆盖随 \(y\) 增大的所有轮廓。
以带符号的正交归一模
\(\phi_j=\sqrt c\operatorname{Ai}(cy-a_j)/\operatorname{Ai}'(-a_j)\)
表示，(9) 预测系数为
\(d_j=1/(\sqrt c\operatorname{Ai}'(-a_j))\)，尤其第一系数非零。
这是可与原输入核对的数值/相位表达式，不是任意 launch 参数。

另一个便于和 native4a 核对的壁面诊断是
\[
 \partial_yv(\sigma,0)=
 -\frac{ic\omega^2}{2\pi}e^{-iu^3/3}\Psi(-u),           \tag{10}
\]
其中 \(\Psi\) 用 native4a/DGS 的准确轮廓和归一化。
物理归一化电流另乘 \(\omega^{-1}N^{-1}\) 及原载波。
它在照明侧恢复 \(2i\kappa s\) 的几何光学系数；这只作归一化检查，
不能替代 (6)、(9) 的体内论证。

## 4. 边界信息、全半线与导数：必须精确区分

| 接口 | 审计结果与需要的修复 |
|---|---|
| 只有第一极点的壁面首项 | 不决定全场。加入任何高模保持该首项。有限阶 ER/DGS 余项也不是体内唯一性定理。 |
| 完整精确壁面电流，加 (6) 所述 L² 半群类 | 可识别全场：所有 \(\phi_j'(0)=c^{3/2}\ne0\)，谱指数互异；在可微求和和解析性成立后，逐模识别系数。存在性、增长类不能省略。 |
| 从 \(\sigma=0\) 指定有限 L² 向量 | 与同一平面波不符。若 (9) 成立，\(|d_j|^2\asymp a_j^{-1/2}\)、\(a_j\asymp j^{2/3}\)，故 \(\sum|d_j|^2=\infty\)。应取固定正截面或明确的广义初始迹。 |
| 全半线第一模提取 | 一旦 (6) 及实际系数已支付，谱隙确实控制完整 L² 余项，不只是壁面值；没有理由因尚未完成变系数层级而否定它。 |
| 任意固定阶法向导数 | 要在正时间间隔后控制 \(H_\kappa^m\) 图范数，并证明其给出所用的 \(y^r\partial_y^\ell\) 范数/迹。单独写 L² 收缩不足。 |
| 大 \(y\) 与全部极点 | 须给可微求和的共同支配：例如 \(\sum_j |d_j|^2 E_j^{2m}e^{-2(\Re z)E_j\sigma}<\infty\)，在每个 \(\sigma\ge\sigma_*>0\) 一致。壁面极点展开不能未经此步就交换求和、法向微分和半线积分。 |

一个足够具体的正侧估计靶标是，对每个固定 \(m\) 和 \(\delta>0\)，
\[
 \|H_\kappa^m(I-\Pi_1)v(\sigma)\|_2
 \le C_{m,\delta}e^{-(\Re z)E_2(\sigma-\sigma_0)}
                    \|v(\sigma_0)\|_2,
 \quad \sigma-\sigma_0\ge\delta.                         \tag{11}
\]
紧正曲率区间上的常数应一致。在 \(\sigma\asymp D\log K\) 上，
它能够用第二模与第一模之差支付指定代数精度。
首模的正常向尾由 Airy 衰减控制；高模余项可直接用全半线图范数控制。
**(11) 不自动给总场在全部大 \(y\) 上相对首模的逐点 Airy 衰减。**
也不自动控制照明侧的散射 cutoff；那里总场不在 L²。
对实际切换应使用已支付的值/梯度或 commutator 范数，分别保留
\(S=v-q\) 与原入射项。这里没有要求重新证明完整变系数 cutoff 层级。

## 5. 哪个来源真正帮助，哪个断言仍须内部证明

新增的窄检索命中 **D. P. Hewett, *Tangent ray diffraction and the
Pekeris caret function*, arXiv:1404.6370v2，2015-01-22**：
[固定版本](https://arxiv.org/abs/1404.6370v2)，
[本地全文](../papers/1404.6370v2.pdf)。
§2.1 (5)–(12)，pp.6–8，给二维单位平面波的冻结抛物方程、散射/总场
Airy 积分与分叉轮廓；Appendix B (38)–(44)，pp.26–27，给
Wronskian、Airy 渐近和 Fourier 恒等式。
它提供 (8) 的直接原输入来源。其符号
\(A_1=\omega^2\operatorname{Ai}(\omega^2\cdot)\)，
与 DGS 的 \(A\) 差一个常数，商中会消去。
这是**领先冻结模型的明确公式**，不是完整 Helmholtz 的复领圈余项定理；
也没有直接陈述 (7) 所选增长类下的唯一性和 (11) 的全部范数。
此接口可从其明确公式出发，内部证明
旋转、增长类、正截面初值和谱识别即可。

定向勘误警示：该固定 PDF 的 (35)，p.17，印出的切向指数
\(e^{i\hat x\omega\eta_0}\)（\(\eta_0<0\)）与其 (7) 的
\(e^{i\hat x\zeta/2}\) 在极点 \(\zeta=-\omega\eta_0\) 的留数不符；
后者给 \(e^{-i\hat x\omega\eta_0/2}\)。
已 [逐页看图](../papers/1404.6370v2-pages/p17.png)，不是 OCR 猜测。
本件仅按 (7)、(9)、Wronskian 核对，不引用 (35) 的印刷指数作前提；
这是一处内部不一致的作者级诊断，不是声称找到正式勘误。

原报告中的 **MT Proposition 7.1.9/7.3.2** 再次核对：前者为
实变量 Fourier–Airy Poisson 参数逆，后者为过去为零的波方程解
模光滑识别，不能原样套给这里的永不截断三次负载与复法向半群。
MT Appendix A，Theorem A.2.17 及 §A.1 提供所需 Airy 零点、渐近资料。
**DGS07 Theorem 5.1、(5.3)–(5.5)、Remark 5.2** 支付边界规范和首极点
信息，仍不支付体内初值。上述原件链接和版本见
[保全的来源报告](bulk_poisson_primary_input_audit.md)。
没有把 Taylor 的三维定常示例导入二维，也没有旋转其光滑 MT 正规形。

## 6. 真正有效的反检验与结论边界

1. 若作者使用 \(v(0)\in L^2\) 的自由初值，则 (3)–(4) 与
   \(S(0)\in L^2\) 直接反驳该版本；移到固定正截面即可修复，
   不反驳整个冻结机制。
2. 若 (5) 的轮廓/分支与同一平面波的出射散射积分 (8) 不一致，
   或额外加入正侧齐次模，则所构造的是另一输入。必须以过去增长类、
   原负载和 (10) 的系数共同检验；只验证衰减不足。
3. 若在上述固定归一化中，实际输入的第一谱投影不同于 (9) 的非零系数，或未控制的
   轮廓余项在所需全半线值/梯度范数中达到首模量级，
   则该第一模匹配结论失败。检验对象是实际场及所需范数，
   不是另造一个任意初始向量使第一投影消失。

没有发现需要否定正确符号冻结模型的反例。
建议的精确修复是 **全实轴出射散射解的增长类 → 同一平面波的正截面
L² 数据 → 全谱系数识别 → 全半线图范数谱隙**。
原 native4a 只作原边界规范核对；native0cd/51d/16c 与作者候选
de920 的范围、状态不改。R009/R017 的实际相位/完整源补偿及
C093–C095 的同一原平面波实现/完整反馈原则在这里落实为不能自由指定初值。
其历史原审查价值保留，没有重审语料库或作三维定理迁移。

读取固定 PROBLEM、当前 GUIDANCE、OPERATOR 当前偏好、任务、精确 GM
计划及上述定向原文。本轮只新增本报告、Hewett 固定 PDF/文本及所看页面。
未作数学计算、GM/fact 修改、验收、派工、新角色、Goal/模型/账号变化或外部消息。

保全核对（读取前后及完成时一致）：

| 文件 | SHA256 |
|---|---|
| bulk_poisson_primary_input_audit.md，404 行 | d1fc07edb2086af4ede28e6dc082715b9c64d68228c2dcdf0acbb0d74d6a1384 |
| exact_action_full_candidate_audit.md，409 行 | 6d6ca98fcba194198eecaa400721298a79cfc5cd2bb075434d28f3c3d7af8e67 |
| 新增 1404.6370v2.pdf | f4a18d8ac2d0eefbb9568b10369c0e93365c2fbc6d28d6537774863ecbc220d5 |
