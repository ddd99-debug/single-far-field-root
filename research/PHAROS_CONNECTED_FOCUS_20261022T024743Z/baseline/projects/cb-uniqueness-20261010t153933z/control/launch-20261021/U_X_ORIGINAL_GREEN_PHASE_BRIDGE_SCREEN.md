**C085 原 U／Green／q 相位分离：完整 X 混合源的定向探查**

2026-10-22 香港；sub58；execution_backend: PHAROS；**ADVICE_ONLY**。执行[指定任务](../../tasks/launch-20261021/helper_u_x_original_green_phase_bridge.md)。历史固定版本为 `5afeef3da02a27edf671e3b35f90083fd504ec03`；[本轮 reader 附录](U_X_C085_C086_READER_APPENDIX.md)准确区分原陈述、原证明片段、原审、当前候选和本次推导。

**结论：没有取得排除存活混合秩一源的新输入；找到了这一具体 Green 测试转接中的精确抵消。** C085 E 的点态相位分离确实只用未改变的原对，在任何共同外域开集均有效。可是对当前完整谱源空间，沿暴露壁配对同一个对侧 Dirichlet Green 核，恰好恢复有界真实流体内的特征场；它在共同外域为零。因此该相位的整壁积分为零。局部选取非零相位可以使加权积分非零，但准确等式同时产生完整的体交换子项。下面给出两个真流体侧、全部原壁源、hidden 项及符号。这一结论只筛查本任务的转接，不宣称所有可能的联合 Green 方法均不可能。

**恢复的 C085 E 原命题与真正承重点。** [接受 S](../../subagents/sub58/review_binding/c085_c086/C085__SUBMITTED_STATEMENT_REQ1.md)完整 A–E 已读；其 E 对一个假想的不同同数据原对，选严格暴露的非临界点
\[
x\in A_1:=\bigl(\Gamma_1\cap\partial E\bigr)\setminus T\subset G_2,
\qquad q_1(x)\ne0.
\]
这里使用当前 X 的 \(A_j\) **暴露墙片**记号，不能与 C085 的 \(A_j\) **活动材料**混用。\(G_j\) 以下表示完整自身外域，\(\mathbf G_j(x,z)\) 表示完整障碍的 Dirichlet Green 核。

在 \(x\) 的一个完整邻域内，真正的 \(U_2\) 满足
\[
U_2(x)=0,\qquad \nabla U_2(x)=q_1(x)\nu_1(x).
\]
原命题断言
\[
\mathcal B_{1,x}(z)
 =\operatorname{Im}\{U(z)\mathbf G_2(x,z)\overline{q_1(x)}\},
 \qquad z\in E,                                      \tag{1}
\]
的非零集开且稠密。这个结论位于加球、墙修复和路径论证之前，没有修复前件。交换两侧也给相同结论；不要求整对对称。

本轮直接读[接受 P1263–1311](../../subagents/sub58/review_binding/c085_c086/C085__SUBMITTED_PROOF_REQ1.md)，即 E 的基础与完整 Lemma 1、2。\(\mathbf G_2=\Phi_k+H_2\)，其中 \(H_2\) 是在**全部**旧墙取值 \(-\Phi_k\) 的真实出射解。它的双线性互易性、真实点源奇性及连通 \(G_2\setminus\{x\}\) 保证远场 \(b_{2,x}\not\equiv0\)。取 \(b_{2,x}(\theta)\ne0\)、\(\theta\ne-d\)，原证明给
\[
U(r\theta)\mathbf G_2(x,r\theta)\overline{q_1(x)}
 =\frac{e^{ikr(1+d\cdot\theta)}}r
 b_{2,x}(\theta)\overline{q_1(x)}+O(r^{-2}).            \tag{2}
\]
正径向频率和实解析延拓排除 (1) 在任何 \(E\) 内开集恒零。乘积只是实解析，不是 Helmholtz 解。\(U=p+s\) 的入射部分、原幅度一及 Green 的出射性各有明确用途；没有另选入射或自由指定 \(U(z)\)。C085 用 \(s=e^{ikr}f/r\)，本项目 FF4 的 \(F=4\pi f\)；\(\Phi_k=e^{ik|x|}/(4\pi|x|)\) 和 (1) 不变。

两份原非作者 local-phase review 全文已读，分别确认上述域、非零远场、径向相位及后续限定修复结论；最终 assembly review 与实际 `correct/0/0` 返回均绑定接受对象。原证明保持高可信；本轮没有重认证它，也没有把 A–D 的预算、E 的一侧非修复升格成原孤立对不存在。

**准确接入当前完整谱源对象。** 采用[当前候选 S](../../workers/stage11a/results/launch-20261021/X_COMPLETE_SPECTRAL_IMAGE/STATEMENT.md)的完整空间
\[
O_j=G_j\setminus\overline E,\quad
\mathcal E_j=\ker(\Delta+k^2)\cap H^1_0(O_j;\mathbb C),
\quad u_j=U_j|_{O_j}.
\]
该整包仍是 AUTHOR_UNVERIFIED；下面不把它改记为新事实。本轮原生回读 `4cd51a75ed22d09d` 与 `e069ec44db95bf21` 的陈述：真实 \(u_j\) 的完整 H01 归属、共轭不变性、原源保全，以及 CB 的暴露 X 入口按各自范围复用。没有重读两事实的证明。

令 \(L=\Delta+k^2\)，\(\widetilde e_j\) 为 \(e_j\in\mathcal E_j\) 的全空间零延拓，且
\[
r_{1,e}=R_1e_2\quad\hbox{在 }A_1,\qquad
r_{2,e}=R_2e_1\quad\hbox{在 }A_2.
\]
候选的完整源式为
\[
L\widetilde e_1=-r_{2,e}\delta_{A_2}+\sigma_1,
\qquad
L\widetilde e_2=-r_{1,e}\delta_{A_1}+\sigma_2,
\qquad \operatorname{supp}\sigma_j\subset\Gamma_j.     \tag{3}
\]
\(\sigma_j\) 是由整个 \(e_j\) 决定的紧支撑 H−1 分布，不是可调密度。所有边缘和 hidden 源都按弱式保留。暴露面的 \(R_j\) 使用 \(\nu_j\)，恰为对侧 \(O_{3-j}\) 的外法向，故 (3) 的符号是负号。

在实际向量上还有更直接的全源核对。令 \(W_j\) 为自身材料内的零延拓，\(W_E=1_EU\)，则
\[
\widetilde u_j=W_j-W_E,\qquad
\sigma_j=q_j\delta_{\Gamma_j}-q_j\delta_{A_j}.          \tag{4}
\]
(4) 在分布意义成立；第二项仅为暴露面上的限制。剩下的全部原墙源没有被删去。

**关键抵消：对侧完整 Green 核的外部测试本来就湮灭整个对应谱空间。** 对 \(e_2\in\mathcal E_2\) 定义
\[
(\mathcal K_2R_1e_2)(z)
 :=\int_{A_1}\mathbf G_2(z,x)R_1e_2(x)\,dS_x.
\]
精确的候选接口推论是
\[
\mathcal K_2R_1e_2=\widetilde e_2\quad\hbox{在 }G_2,
\qquad
\mathcal K_1R_2e_1=\widetilde e_1\quad\hbox{在 }G_1.    \tag{5}
\]
因而两式在 \(E\) 上分别为零。这是本轮的 ADVICE 推导，不是新增 accepted theorem。

推导只用准确的弱源与唯一性：把 (3) 限制在真正的 \(G_2\)，得到 \(L\widetilde e_2=-r_{1,e}\delta_{A_1}\)；\(\widetilde e_2\) 在整个 \(\Gamma_2\) 具有零 Dirichlet 迹且紧支撑。完整 \(D_2\) Green 算子给同一出射强迫问题的解，差为完整 \(G_2\) 内齐次、零墙、出射解，故为零。交换标号同理。对 \(z\in E\)，核在暴露源闭包附近光滑直到自己的原墙，L2 面密度的积分有定义；弱 Green 公式或 H1 近似给相同表示。不要求 hidden 边界光滑、分量有限，也不倒置有界域的共振 Dirichlet 算子。

把 \(\sigma_2\) 移到边界条件中并非将它物理删除。全空间的相同式子为
\[
\widetilde e_2
 =\mathcal S_{A_1}(R_1e_2)-\Phi_k*\sigma_2,\qquad
\widetilde e_1
 =\mathcal S_{A_2}(R_2e_1)-\Phi_k*\sigma_1.             \tag{6}
\]
\(L\Phi_k=-\delta\) 给这些符号；差为 entire outgoing 解所以为零。完整 Green 核正包含 (6) 中自身全部墙的反应。没有将该反应换成自由空间核。

尤其 \(\overline{e_j}\in\mathcal E_j\)，且 \(R_{3-j}\overline e_j=\overline{R_{3-j}e_j}\)。于是原 C085 相位的整壁配对满足
\[
\boxed{
\int_{A_1}\mathcal B_{1,x}(z)\,dS_x=0,\qquad
\int_{A_2}\mathcal B_{2,x}(z)\,dS_x=0
\quad(z\in E).}                                      \tag{7}
\]
这里使用 \(R_1u_2=q_1\)、\(R_2u_1=q_2\)。没有把 \(\overline{U_j}\) 说成出射总场；真正出射的对象是紧支撑的 \(\widetilde{\overline u_j}\)。也不需要或声称 \(\mathcal G\overline u=\overline p\)。

一个明确的两侧候选测试是
\[
\mathfrak T_z(e_1,e_2)=\operatorname{Im}\!\left[
U(z)\left\{
\int_{A_1}\mathbf G_2(x,z)\overline{R_1e_2(x)}\,dS_x
-\int_{A_2}\mathbf G_1(x,z)\overline{R_2e_1(x)}\,dS_x
\right\}\right].                                    \tag{8}
\]
由 (5)，\(\mathfrak T_z\) 在整个 \(\mathcal E_1\oplus\mathcal E_2\) 上恒零；换成和或任意常系数线性组合也一样。抵消比“可能被另一侧抵消”更准确：**每一侧的完整 Green 配对已分别为零**。点态 (1) 仍非零，二者毫不矛盾。

直接查看原径向相位证明，问题发生在非零系数进入之前。由 (5) 的零远场，
\[
\int_{A_1}b_{2,x}(\theta)\overline{q_1(x)}\,dS_x=0
\quad\hbox{对所有 }\theta,
\]
另一侧同理。固定单个 \(x\) 时的 \(b_{2,x}\overline q_1\ne0\) 在完整源叠加后准确为零，不能再选择一条径向射线来恢复它。这解释了为什么单个 Green 点源的非零辐射或正对角虚部，不给完整共振密度的严格正性。

**局部权重并不补桥：非零相位与全体交换子恰好相等。** 令 \(\chi_j\) 为实光滑环境函数，在所有相关紧集附近有定义；可取紧支撑。用第 j 张暴露墙上的权重 \(\chi_j\)，置
\[
f_{2,\chi_1}=[L,\chi_1]\overline u_2
 =2\nabla\chi_1\cdot\nabla\overline u_2
   +(\Delta\chi_1)\overline u_2\quad\hbox{在 }O_2,
\]
并以交换标号定义 \(f_{1,\chi_2}\)。乘法的全空间分布式为
\[
L(\chi_1\widetilde{\overline u_2})
 =-\chi_1\overline q_1\delta_{A_1}
   +\chi_1\overline\sigma_2+1_{O_2}f_{2,\chi_1}.        \tag{9}
\]
由 \(L\mathbf G_2=-\delta\) 和完整零墙，
\[
\chi_1\widetilde{\overline u_2}(z)
 =\int_{A_1}\mathbf G_2(z,x)\chi_1(x)\overline q_1(x)dS_x
  -\int_{O_2}\mathbf G_2(z,y)f_{2,\chi_1}(y)dy.
\]
左端在 \(E\) 为零。因此完整两侧加权测试恰为
\[
\begin{split}
\mathfrak T_{\chi_1,\chi_2}(z)
&:=\int_{A_1}\chi_1\mathcal B_{1,x}(z)dS_x
  -\int_{A_2}\chi_2\mathcal B_{2,x}(z)dS_x\\
&=\operatorname{Im}\!\left[U(z)\left\{
\int_{O_2}\mathbf G_2(z,y)f_{2,\chi_1}(y)dy
-\int_{O_1}\mathbf G_1(z,y)f_{1,\chi_2}(y)dy
\right\}\right].
\end{split}                                          \tag{10}
\]
所有 integrals 均为真流体积分。若 \(H=(G_1\cap G_2)\setminus\overline E\)，右边的花括号按体积分精确包含
\[
\begin{split}
&\int_{D_1\cap G_2}\mathbf G_2 f_{2,\chi_1}
-\int_{D_2\cap G_1}\mathbf G_1 f_{1,\chi_2}\\
&\qquad+\int_H
  \bigl(\mathbf G_2 f_{2,\chi_1}
        -\mathbf G_1 f_{1,\chi_2}\bigr).
\end{split}                                          \tag{11}
\]
每个 hidden 分量保留自己的 \(U_1,U_2\)、Green 核和交换子，未设二者相等。可能存在的界面集合按弱式／零体积处理，未假设全局有限光滑分域。即使没有 hidden，两个 exclusive 体项也不会因此消失。

选 C085 的好 \(z\) 和非临界 \(x\)，连续性允许取非负 \(\chi_1\) 支持在其小暴露片上，使左边单侧加权积分严格非零。准确后果是对应体项同样非零；不是矛盾。若将 \(\chi_1\overline u_2\) 当成新的齐次特征场，就遗漏了 (9) 的体源。若另换为真正特征场消掉 forcing，便又回到 (5) 的零配对。这里没有给出额外物理控制，也没有假定点态列能独立指定整壁密度。

**为什么这与原谱像的单侧禁止／混合秩一相容。** 当前 \(\mathcal G\) 使用自由空间层势、在共同材料球 \(B\) 中观察，且保留两侧和；(5) 使用对侧完整障碍 Green 算子、在 \(E\) 中观察。后者附带整个 \(\Gamma_{3-j}\) 的反应，不能套前者单侧支撑补域连通的论证。\(\mathbb R^3\setminus\overline A_j\) 的连通，不意味着 \(G_{3-j}\setminus\overline A_j\) 没有有界真实流体；那些域正是 \(O_{3-j}\)。两项算子的核无需相同。

实际向量仍给 \(\mathcal Gu=p|_B\)。若 \(p=t^Tg\)，则 \(A=\overline t\,t^T\) 的两个对角块及交叉块都可为秩一。C085 的每点实相位分离、以及 \(u_j,\overline u_j\) 的旧两相独立，并不要求这一个 PSD 表示的两个块各秩二。(8) 对整个试验空间恒零，故没有减少该混合表示的自由度。

**历史对照与实际几何用途。**

| 指定来源 | 保留的正面内容及本次准确比较 |
|---|---|
| **C085 A–E** | A 的原共同壁导数核预算、B 的完整 Green 二阶反馈、C 的实 H5 代价、D 的无代价有限修复计数和 E 的单侧实壁非修复各自有效。只有 E 在加球前的相位论证用于本探查；它本身不对静止同数据源另加“必须通过任意测试仍非零”的条件。 |
| **C086 接受 A–D** | 原完整对的真实对称群能把同原入射列送到真正方向轨道并提高完整核维数；一般不对称原对没有此前件。坐标复制不能增加源秩，其说明在 final RESULT 中属包外作者研究。本轮未重读该包外证明。接受 D 的半径 \(3/k\) 单球在同一原单位平面下反驳普适常相位半平面正性；三点凸包严格含半径 \(1/120\) 的盘，存在严格正整壁权使 \(\int bq/p=0\)。这不是原匹配对反例，也不否定所有联合约束；足以阻止未经证明的常相位正性修补。本轮未深读或重放其长计算。 |
| **C087 REQ3／REQ4** | REQ3 的完整两壁恒等式保留 hidden；严格 N 的紧修正有真实共振核，不能给 X 删除 (5) 的核。REQ4 的指定两复单极源不可能性是真正独立排除，但当前分布于整壁的 \(q_j\) 没有被证明属于那一族。有限谱维数不意味着两个单极源。实际相离球的完整有符号谱亦不提供这里所需的符号。 |
| **C088 全迹 annihilator／hidden 模块** | 原完整实现 \(V(f,g)=-\mathcal S_2g+P_1(f+\gamma_1\mathcal S_2g)\)，在真实代入 \((f,g)=(\gamma_1W_2,q_2)\) 后为 \(W_2-U_1\)。零远场允许全部有界真实分支承载它，不能只查整个 \(D_2\) 的本征核。hidden-only 密度在暴露开片为零，不能冒充完整实际 \(q_2\)；本轮保留的 \(R_1u_2=q_1\) 却正是在暴露片非零的完整耦合源。(5) 是这种全迹实现中一个具体共振抵消，不是一般 free density。 |
| **R019 最终原平面模型** | 继续完整认可局部增广双壁逆、同原单位平面的有限共同远环面照射、联合紧尾／度数闭合完整自洽根三个箭头；不降格为自由 Herglotz 或任意密度。本轮定向读 IV §§3–4 的联合根和真实端点。整合稿已支付 SECTION，嵌入单模块的旧 conditional 语句不能推翻最终结果。 |

CB／X 的真实用途仍是：`e069` 用完整边界连通排除不同原对的共同暴露整分量，用材料相交给 \(B\)，用 X 横截盒给每张墙的非暴露开缺口；当前谱像再用连通材料与自身外域证明单侧支撑的全空间补域连通。**这些已付步骤没有改变 (5) 的相对 Dirichlet 共振核。** 本次相位论证不额外使用 CB 连通性来给核取符号，因而没有新的 CB 专属排除步骤。

R019 的最终 \(A\cup C,B\cup C\) 有完整共同远材料及其共同暴露壁，材料与全边界不连通，也无暴露 X 圈。其归一化必须含全部 \(\mathcal S_{\Gamma_C}q_C\)；只保留中央两源会把局部照射 \(g=p+S_C[p+w]\) 错写成原 \(p\)。C085 的点态相位分离与该成功模型相容。因此不能将原 U／Green／q 非零升级为不依赖这些几何步骤的普适源不可能性。

**交付判断。** 本轮得到可供 main 审查的具体失败位置：(2) 的非零单点辐射系数在完整谱源叠加中按 (5)–(7) 消掉；试图局部化则由 (9)–(11) 支付完整体源。没有得到独立于原匹配假设的较小排除义务，故不以“再证明一般源分离／再找一个权”替换这项已完成探查。没有重开 generic monodromy、残差扫描、加球修复族或自由密度路线；没有计算、gate／fact_submit、新 actor、私有记忆、GM／事实图／主控制／Goal／模型账户更改或对外发布。
