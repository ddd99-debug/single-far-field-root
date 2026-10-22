**C3：奇非仿射腔壁形变的实际偶辐射尺度**

2026-10-22（香港时间）；sub57；execution_backend: PHAROS；**ADVICE_ONLY**。
任务：[helper_c_odd_nonaffine_actual_response.md](../../tasks/launch-20261021/helper_c_odd_nonaffine_actual_response.md)。

**结论。** 本卡给出一个新的限定排除推导：在下面明确的六个配对正开口、奇腔壁速度及均匀光滑实修补族中，**每个固定倍数的 \(|\delta|\le K\sqrt{g_*}\) 都仍不能消除 n25 的完整外壁正缺口**。\(\,g_*=g_*(\varepsilon)\) 是该实际基形的辐射 Gram 最小特征值，不是独立损耗旋钮。完整三模态核、原单位平面波、全部径向和方位补空间均保留。

取得的实际尺度是
\[
 \|P_{\rm ev}\mathcal H_{\varepsilon,\delta}\|
       \le|\delta|a_\varepsilon,\qquad a_\varepsilon\longrightarrow0,       \tag{1}
\]
其中 \(\mathcal H\) 是**整个外壁的 Dirichlet／normal 列算子**，不是闭谱矩阵。下文给出模量及其证明，并同时跟踪真实 \(b,Z\)。没有证明 \(a_\varepsilon=O(\sqrt{g_*})\)，所以不宣称更尖锐的 \(O(\delta\sqrt{g_*})\)，也没有给可计算的开口幂次。

排除 \(\delta\asymp\sqrt{g_*}\) 不需要那个尖锐估计：如果整壁残差小，完整辐射 Gram 先强迫 \(\sqrt{g_*}|\alpha|\) 有界，随后 (1) 才给实际偶修正趋零。这避开了未经证明的逐点载荷上界 \(|b(e)|\lesssim\sqrt{g_*}\)，以及直接把 \(o(1)\) 乘发散振幅的错误。

以下均为作者推导，尚无 worker/verifier 接受。不排除所有 \(\delta\to0\)、其它偶共振核、其它外壁或全部口袋；没有原题反例或成熟的完整构造探针。n26 的 C081 向外返回及 sub56 的端口权重均未进入本任务。

**1．实际正开口、内部奇速度及闭谱修补。**

采用 C050／n25 的实际屏蔽体
\[
 R=x_1/k,\quad L=R+k^{-1},\quad \Delta=L-R,\quad
 A(\omega)=\prod_{j=1}^3(1-\omega_j^2),
\]
\[
 C_\varepsilon=\{R<r<L:(r-R)(L-r)A(\omega)>\varepsilon^2\},
 \qquad0<\varepsilon<\Delta/256,                            \tag{2}
\]
\(x_1\) 是 \(j_1\) 第一正零点。n25 完整几何论证给：材料连通、完整边界是连通 genus-five 光滑嵌入面、自身完整外域连通。两个径向壁沿六个圆边粘合，所有真实流体通路保留。本卡的每件体都取有限正 \(\varepsilon\)，不把闭合极限当障碍。

固定光滑 \(\zeta(s)\)，在 \(s\le1/16\) 为零，在 \(s\ge1/8\) 为一，置
\[
 \kappa(\omega)=\prod_j\zeta(1-\omega_j^2),\qquad
 P_3(\omega)=\omega_1\omega_2\omega_3+
       \sum_{j=1}^3j(\omega_j^3-\tfrac35\omega_j),\qquad h=\kappa P_3.
                                                               \tag{3}
\]
\(P_3\) 是实三阶球谐；截口后的 \(h\) 仍奇、非零、光滑，已不称纯三阶球谐。取径向 \(\chi_c\)，在 \(R\) 的固定邻域为一，支集紧含 \((R/2,R+\Delta/4)\)，令
\[
 V(x)=k^{-1}\chi_c(r)h(\omega)\omega,\qquad
 T_{\delta,B}(x)=x+\chi(r)Bx+\delta V(x),\quad B=B^T\text{ real}. \tag{4}
\]
\(\chi\) 为 n25 的固定仿射 cutoff：至 \(R+\Delta/4\) 为一，从 \(R+\Delta/2\) 起为零。固定小参数球内 \(DT\) 距单位矩阵小于 \(1/2\)，所以 (4) 是全局光滑微分同胚。它在原点附近无奇项，在 \(B_L\) 外为恒等。

\(V(-x)=V(x)\)，故
\[
             T_{-\delta,B}(-x)=-T_{\delta,B}(x).             \tag{5}
\]
奇项在六个轴向开口的固定锥邻域严格为零；那里仍恰是配对的 \(T_BC_\varepsilon\)。这没有改变两个端口的相对权重。速度在六个开片上为零而别处非零，不可能是整物体平移的法向速度 \(a\cdot\omega\)。内体 \(D_-=OT_{\delta,B}C_\varepsilon\) 的全部 CB 性质由微分同胚保留。

外体固定为 n25 的非椭球
\[
 D_+=O\{r\omega:0\le r<\rho+\eta q(\omega)\},\quad
 \rho=L+\pi/(2k),\quad q=\tfrac52\sum_j\omega_j^4-\tfrac32,       \tag{6}
\]
\(\eta=\eta_0/2>0\)，\(\eta_0\) 用 n25 S 的完整填实球响应定义。它中心对称、合法 CB，与内体有固定正间隙。以下常数也可统一于 \(|\eta|\le\eta_0\)。最终 \(e=O^Td\)；旋转几何后实际入射始终是预先固定的 \(e^{ikd\cdot x}\)，系数一。

对闭域 \(K_{\delta,B}=T_{\delta,B}B_R\)，用参考完整三模态
\(\phi_j=cj_1(kr)\omega_j\)（各自 \(L^2(B_R)\) 归一）去掉全核、解完整闭补空间，得实对称 Schur 矩阵 \(Q\)。C050 的完整法向 Gram 给
\[
 Q(0,0)=0,\qquad
 D_BQ(0,0)[H]=-\frac{2k^2}{5}(2H+\operatorname{tr}(H)I).        \tag{7}
\]
此常数对应 (4) 的仿射参数，而非径向图参数。\(h\) 奇、偶极法向乘积偶，且 (5) 给 \(Q(-\delta,B)=Q(\delta,B)\)。实隐函数定理因而给
\[
 B_c(-\delta)=B_c(\delta)=O(\delta^2),\qquad
 Q(\delta,B_c(\delta))=0.                                    \tag{8}
\]
完整补逆保证这确实保留固定 \(k^2\) 的**整个三重闭本征空间**。

但 (8) 已用了六个实参数，不能再独立指定出射实部。在此闭谱分支基点 \(B=0\)，实际
\[
 Z_{\varepsilon,0}=(r_\varepsilon-i\gamma_\varepsilon)I,\qquad
 \gamma_\varepsilon>0,\quad\gamma_\varepsilon\to0.             \tag{9}
\]
正性在第 3 节补证；\(r_\varepsilon\) 不是已知为零。C050 已接受的实际共振调谐则从另一基点
\(B_\varepsilon^*=\sigma_\varepsilon I\)、\(Z=-ig_\varepsilon I\) 出发，再作 \(O(g_\varepsilon)\) 实调谐取得两相。该物理成功保留，但其闭腔一般不满足 (8)。**\(\gamma_\varepsilon\) 与原 C050 的 \(g_\varepsilon\) 没有已付比较率，不能互换。**

以下统一使用 \(g_*=\lambda_{\min}\Gamma_{\varepsilon,0}>0\)，\(\Gamma=-\operatorname{Im}_H Z\)。在 (8) 中 \(g_*=\gamma_\varepsilon\)；在 C050 标量共振基点中 \(g_*=g_\varepsilon\)，在其两相基点中 \(g_*\asymp g_\varepsilon\)。后两种允许任一偶实分支
\(B_\varepsilon(\delta)-B_\varepsilon(0)=O(\delta^2)\)，要求固定邻域内一致有限阶导数界。用实际 \(\operatorname{Re}Z\) 隐函数修补可得这些性质，却不自动保持闭谱。若两者都要求，须另检验真实差矩阵 \(\operatorname{Re}Z-Q\)。

**2．完整出射导数，同时保留 \(b,Z\) 和体力。**

用固定拉回空间
\[
 H=H^1(B_T),\quad V_\varepsilon=\{u\in H:u=0\ {\rm a.e.\ on}\ C_\varepsilon\},
 \quad W_\varepsilon=V_\varepsilon\cap\bigcap_j\ker\ell_j,\quad
 \ell_j(u)=\int_{B_R}\phi_j u .
\]
实际形式含 \(J=\det DT\)、\(A=JDT^{-1}DT^{-T}\) 和完整出射球 DtN，其对称双线性形式记为 \(\mathcal B\)。精确矩提升满足
\[
 w_i-\phi_i\in W_\varepsilon,\qquad
 \mathcal B(w_i,t)=0\quad(t\in W_\varepsilon),\qquad
 Z_{ij}=\mathcal B(w_i,w_j).
\]
原场的完整关系是
\[
 U\circ OT=\sum_i\alpha_iw_i+v_e,\quad Z\alpha=b(e),\quad
 b_i(e)=4\pi f_i(-e),\quad
 \Gamma=k\left(\int_{\mathbb S^2}f_i\overline{f_j}\right)_{ij}. \tag{10}
\]
\(f_i\) 用 \(e^{ikr}f_i/r\)；FF4 列是 \(4\pi f_i\)。\(v_e\) 是完整 \(W_\varepsilon\) 解，载荷是原平面在固定 \(S_T\) 的精确泛函。\(\Gamma\) 实对称；所有径向和方位补模均保留。

沿真实形状分支求导，固定空间上精确有
\[
 \dot w_i\in W_\varepsilon,\quad
 \mathcal B(\dot w_i,t)=-\dot{\mathcal B}(w_i,t),\quad
 \dot Z_{ij}=\dot{\mathcal B}(w_i,w_j),\quad
 \dot b_i(e)=4\pi\dot f_i(-e),\quad
 \dot\alpha=Z^{-1}(\dot b-\dot Z\alpha).                     \tag{11}
\]
物理提升仍有体力
\[
 -(\Delta+k^2)w_i^{\rm phys}=\sum_j Z_{ij}\rho_j,\qquad
 \rho_j=J^{-1}\phi_j\circ T^{-1}.
\]
其 Euler 导数右端是 \(\sum_j(\dot Z_{ij}\rho_j+Z_{ij}\dot\rho_j)\)，壁值是
\(-(\dot T\circ T^{-1}\cdot\nu_D)\partial_{\nu_D}w_i\)。
即使 \(\dot Z(0)=0\)，\(Z(0)\dot\rho\) 也不能删除。**实际总场**的 Euler 导数则齐次、出射，壁值 \(-h_Dq_D\)，因为入射固定。

在任何上述偶 \(B(\delta)\) 分支，反演协变精确给
\[
 Z(-\delta)=Z(\delta),\qquad
 f_i(-\delta,\theta)=-f_i(\delta,-\theta),\qquad
 \mathcal H_i(-\delta,\omega)=-\mathcal H_i(\delta,-\omega).   \tag{12}
\]
normal 列也满足末式，因为外壁 normal 奇。因此**有限正开口的实际出射** \(\dot Z(0)=0\)，\(\dot f(0)\) 和 \(\dot{\mathcal H}(0)\) 为偶列。奇偶性本身不保证这些偶列非零。实际偶外场的一阶式为
\[
 P_{\rm ev}\dot U|_\Sigma=
       \dot{\mathcal H}^{D}(0)\alpha(0)+P_{\rm ev}\dot v_e|_\Sigma. \tag{13}
\]
\(\dot\alpha\) 没有被忽略；其乘原奇列，恰被此投影消去。

**3．真正一致的外域导数估计。**

这里是新增推导，不能由“每个固定开口可微”直接得到。固定小紧参数集内，(4) 的系数及各固定阶参数导数一致有界，差形式范数为 \(O(|\delta|+\|B\|)\)。C050 的完整 \(W_\varepsilon\) 一致逆由 Neumann 级数扩到此集。由 (11) 逐阶求导，提升与其参数导数一致 \(H^1\) 有界；未反演完整共振问题。

极限空间为
\[
 V_0=H^1_0(B_R)\oplus H^1_{S_L=0}(B_T\setminus\overline B_L),
\]
两项均作 Sobolev 零延拓。\(V_0\subset V_\varepsilon\)；有界弱极限属于 \(V_0\)，因为壳内除六轴外的每个紧集最终是材料，而全局 \(H^1\) 性质保留。固定 \(W_0\) 测试及其补逆识别极限：\(w_i\) 趋于**只在闭腔支撑的完整闭 Schur 提升**；\(v_e\) 趋于填实球实际外场 \(V_e\)，腔内为零。

减去对应极限解，差在 \(W_\varepsilon\) 内。测试差本身，紧余项趋零、主部一致强制，将弱收敛升级成强 \(H^1\) 收敛。对各参数导数，方程右端是低阶提升导数与形式导数的有限和。按阶归纳，其右端强收敛；重复“固定测试、紧余项、强制性”论证即得导数的强收敛。参数集紧性给一致版本。所有极限提升及其参数导数在外域为零，极限补场 \(V_e\) 不依赖形状参数。

全部形变和体力在 \(B_L\) 内，固定外 collar 上这些导数齐次。因此固定流体椭圆估计给整张外壁
\(\mathcal X=H^{1/2}\times H^{-1/2}\) Cauchy 迹的收敛，固定球远场映射同时给 \(C^m(\mathbb S^2)\) 收敛。**没有使用退化开口壁图上的一致正则性。**

于是存在以下明确由实际算子定义的有限模量：
\[
 \begin{split}
 a_\varepsilon&=\sup_{|t|\le\delta_0}
   \big(\|\partial_t\mathcal H_{\varepsilon,t}\|_{\mathbb C^3\to\mathcal X}
       +\|\partial_t f_{\varepsilon,t}\|_{\mathbb C^3\to C^0}\big)\to0,\\
 \beta_\varepsilon&=\sup_{|t|\le\delta_0}
       \|\partial_t^2\Gamma_{\varepsilon,t}\|\to0,\\
 \tau_\varepsilon&=\sup_{t,e}
       \|\mathcal C_\Sigma(v_{\varepsilon,t,e}-V_e)\|_{\mathcal X}\to0.
 \end{split}                                                \tag{14}
\]
\(\delta_0>0\) 固定于一致逆邻域。对 \(\varepsilon\)-依赖偶分支使用上文一致导数界。
\(\beta\to0\) 可直接从完整 Gram 的两次导数看出：每项含两个外部提升或其导数。结合 (12) 得
\[
 \|P_{\rm ev}\mathcal H_{\varepsilon,\delta}\|\le|\delta|a_\varepsilon,
 \quad |b_\delta(e)-b_0(e)|\le4\pi|\delta|a_\varepsilon,\quad
 \|\Gamma_\delta-\Gamma_0\|\le\tfrac12\beta_\varepsilon\delta^2. \tag{15}
\]
这不是只有 \(O(\delta)\) 的无尺度结论，但也没有支付 \(a_\varepsilon/\sqrt{g_*}\)。

在严格闭谱分支 (8)，极限 \(Z_0(t)=Q(t,B_c(t))\equiv0\)。同样的二阶导数收敛还给
\[
 Z_{\varepsilon,\delta}=z_\varepsilon I+\delta^2E_{\varepsilon,\delta},
 \qquad \sup_{|\delta|\le\delta_0}\|E_{\varepsilon,\delta}\|\to0. \tag{16}
\]
故在 \(\delta^2\asymp\gamma_\varepsilon\) 时，保闭谱后的实失谐仅变
\(o(\gamma_\varepsilon)\)。若 \(|r_\varepsilon|\gg\gamma_\varepsilon\)，该尺度不能把它调到宽度内；若原来已在宽度内，下节仍排除整壁匹配。不能把已由 (8) 消掉的闭谱二阶项再算成独立出射控制。

(9) 的正性亦可直接补齐。立方对称给 \(Z=zI\)、\(\Gamma=\gamma I\)。若 \(\gamma=0\)，所有远场为零；Rellich 和 \(G_{C_\varepsilon}\setminus\overline B_R\) 的真实连通性使提升在 \(B_R\) 外为零，于是属于 \(H^1_0(B_R)\)。用闭本征函数 \(\phi_j\) 测试其体力方程，左端为零，右端给 \(Z_{ij}=0\)。非零矩提升遂成为完整自身外域上的齐次出射零壁解，矛盾。故 \(\gamma>0\)，强提升收敛给 \(\gamma\to0\)，并没有把 \(r_\varepsilon\) 设为零。

**4．把尺度变成完整原外壁的严格缺口。**

记 \(t=\|U|_\Sigma\|_{H^{1/2}}\)，取固定
\(M_*\ge\sup_{\varepsilon,\delta,e}\|v_e|_\Sigma\|_{H^{1/2}}<\infty\)。
填实球响应的完整球均值为
\(e^{-ikL}\sin(k(r-L))/(kr)\)。由 n25 的 \(\eta_0\) 与 (14)，足够小正开口下
\[
 \|P_{\rm ev}v_e|_\Sigma\|_{H^{1/2}}\ge d_*,
 \qquad d_*=\frac{\sqrt{4\pi}}{2k\rho}>0.                     \tag{17}
\]
这用完整补场的**绝对**误差，不乘 \(\alpha\)。

若
\[
                         \beta_\varepsilon\delta^2\le g_*,   \tag{18}
\]
则 \(\Gamma_\delta\ge(g_*/2)I\)。共振组合在 \(\Sigma\) 外齐次出射，由固定外域的**Dirichlet 迹到远场**有界映射，
\[
 \sqrt{g_*/(2k)}\,|\alpha|
 \le\left\|\sum_i\alpha_if_i\right\|_{L^2}
 \le C_\Sigma\left\|\sum_i\alpha_i\mathcal H_i^D\right\|_{H^{1/2}}
 \le C_\Sigma(t+M_*).                                      \tag{19}
\]
方向是“迹控制远场”；没有反向假定小远场控制完整近场，也没有假定
\(|b(e)|=O(\sqrt{g_*})\)。C050 的方向积分／最大值下界不等于该上界。

另一方面，完整偶投影给 \(t\ge d_*-|\delta|a_\varepsilon|\alpha|\)。
置 \(s_\varepsilon=\sqrt{2k}C_\Sigma|\delta|a_\varepsilon/\sqrt{g_*}\)，得到
\[
 \boxed{\quad t\ge\frac{d_*-s_\varepsilon M_*}{1+s_\varepsilon}.\quad} \tag{20}
\]
若 (18) 且 \(s_\varepsilon\le\min\{1,d_*/(2M_*)\}\)，便有 \(t\ge d_*/4\)。
每个固定 \(K<\infty\) 的 \(|\delta|\le K\sqrt{g_*}\) 在足够小正开口时均满足这些条件，因为 \(a_\varepsilon,\beta_\varepsilon\to0\)。阈值定性存在，未提供数值开口证书。

这回答所提平衡尺度：提升偶外迹为 \(o(\delta)\)，在该尺度上为
\(o(\sqrt{g_*})\)；任何使整壁小的组合都须满足
\(\sqrt{g_*}|\alpha|=O(1)\)，所以其偶修正只是 \(o(1)\)。更大的振幅先被 (19) 迫使产生大残差。式 (20) 对任意三维系数组合都成立，特别适用于准确的
\(\alpha=Z^{-1}b(e)\)。Rellich 因而仍排除完整 FF4 相等。

**5．尚未支付的奇异范围与整墙修正。**

没有证明所有趋零 \(\delta\) 都满足 (18)、(20)。若
\(|\delta|/\sqrt{g_*}\to\infty\)，现有模量可能不足。真正未付的相对估计可写为
\[
 \|P_{\rm ev}\mathcal H_{\varepsilon,\delta}^{D}
                   \Gamma_{\varepsilon,\delta}^{-1/2}\|\longrightarrow0, \tag{21}
\]
或一个有定量非小下界的实际分析；使用此式须先证明当前 Gram 正定。
不能由 \(\dot f\to0\) 推出 (21)，也不能把改变后的 Gram 固定成原 \(g_*I\)。
若 (21) 成立，同样的缺口论证继续排除；若不成立，只是必要通道未被排除。

在建议任何新构造之前，须同时支付：实形状下 \(Q=0\) 与出射实失谐的联合关系；完整 \(f\) 的逐点载荷和 \(L^2\) Gram；完整 \(Z^{-1}b\) 与余项相对最小奇异值的界；整张外迹小于可修正余量的真实近根。一个有利标量幅度不够。

剩下的全源修正空间仍是整张实墙函数，而非 \(\delta,B,\alpha\)：
\[
 \mathscr R(h_-,h_+)=U_{D_-(h_-)}[p]|_{\Gamma_+(h_+)}=0,
\]
\[
 D\mathscr R[h_-,h_+]
  =\mathcal E_{D_-}[-h_-q_-]|_{\Gamma_+}
          +h_+\partial_{\nu_+}U_{D_-}.                       \tag{22}
\]
\(h_\pm\) 实，内侧还受固定配对开口和所选闭谱约束；输出为完整复函数。
固定外壁时取 \(h_+=0\)。全角尾、真实范围、几何间隙、逆成本和非线性余量均未支付。
R019 的成功度数需要已构造的真实全输入 section、全部尾项和非零控制边界；
这里的闭谱隐函数、有限 Schur 矩阵没有这些前件。

本轮自然收束于**所选实际奇壁机制的 \(\sqrt g\) 尺度排除推导**。
更大奇异尺度和尖锐相对泄漏仍开放，尚不建议启动原题构造轮；不关闭其它腔体或所有奇壁变化。

**读者附录：精确来源与阅读身份。**

- 本次全文读任务、既有 [种子综合](C_ORIGINAL_SEED_PORTFOLIO_SYNTHESIS.md)、[n25 自然报告](../../worker_report/stage11n/20261021T214814Z.md)及其完整 [RESULT](../../workers/stage11n/results/launch-20261021/C_RESONANT_POCKET_ORIGINAL_SOURCE/RESULT.md)。n25 P 实际读 1–425、428–535；S 读 1–115 的几何、归一化和列定义，其余尾段不称全文。n25 包仍 AUTHOR_UNVERIFIED；(14)–(21) 为本卡新推导，不是 fact。n25 P 本次 SHA256 为 3d637ae57f8d34cc6ee3ee6e0b4054e44eb25fbe47a8d8a7a998a7f0bcd0eba4。
- C050 接受包沿本人前轮完整原审绑定复用。本次补读 P2 的 1–115，BIND.json 和 verification_002/verification.json 全文，实际 correct、errors/gaps 空，接受范围 A–E。原 P／S 与保存请求字符串本次 cmp 通过。P SHA256：4c4d304375834803e432d9c0e8a40a09fa17a2242dc1246c6492c5be016944b3；S：2ea35fab932a57b9a103aa8477c8d84ac7443f20122d8e115c9d890dbec64998。没有将本卡奇形变划入旧接受范围。
- NONAFFINE.md 本次全 17 行重读，SHA256：41a30a95a177ee527fea4029632f3c1aba56f94a54883d0f703afcc9ac0899bd，仍 AUTHOR_ONLY、未含于上述接受请求。固定来源为本项目镜像提交 5afeef3da02a27edf671e3b35f90083fd504ec03，路径 research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_050/phase040/native_phase_040/；本人保存的原对象在 subagents/sub57/review_binding/。
- C103 只复用已读原件的准确方法范围；本次全文重读 [C098–C103 卡](HISTORY_CB_C098_C103_SCREEN.md)，未再次读原长稿。其近参考轴对称／镜面对称壳及完整实际响应不提供这里的奇异一致导数；本卡第 3 节另作推导。R019 原最小修订稿本次直接读 materials/history-preservation-20261021/by-id/R019.md 的 1450–1617，恢复 K 的实际系数、非零边界余量和 Module II 输入定义。未重跑证书、未贬低历史实际照射／度数成功，未把辅助入射 K10 当原单位 p 端点。
- 依 prior-work 技能针对 (21) 窄查文献。GM／fact 查询返回工具错误，未据此声称无既有结果；定理检索返回不相关条目，继而查原始论文。实际读 Duyckaerts–Grigis–Martinez，*Excited resonance widths for Helmholtz resonators with straight neck*，arXiv:1709.00894v1（页面仅列 v1），§§1–3、§4 分离 resolvent 恒等式及 §5 入口局部正性证明段。Theorem 2.1 对一个直颈、简单闭腔本征值和避开节点集的入口给对数级宽度渐近。方法经颈传回外部小量，以入口非消失防止异常小耦合；不直接提供本三重核、六个渐变口的形状导数／全迹相对估计，不能仅凭指数阶判断 (21)。这是适用性判断，不是反例。[原文](https://arxiv.org/pdf/1709.00894v1)。PDF／一次提取文本存于 literature/papers/1709.00894v1.pdf 和 .txt；PDF SHA256：1d6972576b55689b2885dcb7f7d63f84235bd93b3fe6c2f00e1bb795b7d89707。未声称文献已穷尽。
- PROBLEM／OPERATOR 当前目标与授权、GUIDANCE／ROUTES 当前段、最新 2138 checkpoint 的当前段已读；长历史合并输出截断不计全文。任务包 RESEARCH_REVIEW／SOURCE_MAP 仅作来源定位，合并截断不记全文。没有数学计算、fact_submit、GM／根策略修改、派单、新 actor／Goal、模型账户变化、私有记忆、其它项目／C158 正文或对外发布。新推导若成为下游前件，须由 worker 证明并过 verifier。
