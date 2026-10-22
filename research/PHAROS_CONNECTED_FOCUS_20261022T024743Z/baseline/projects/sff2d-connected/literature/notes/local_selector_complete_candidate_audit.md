# 实际散射层选择器：完整候选的独立全文审计

sub5，2026-10-21 UTC。**AUTHOR ADVICE；不是 verifier 验收，不产生新 fact。**
执行 [本次有界任务](../../tasks/helper_local_selector_whole_audit_20261021.md)。
只新增本件于指定项目根路径：
`/home/ddd/src/Pharos/runtime/projects/sff2d-connected/literature/notes/local_selector_complete_candidate_audit.md`。
旧报告、旧稿及本次被审稿均保留。

**结论：本轮独立全文检查没有发现阻断完整局部 §8(a)–(c) 或任意固定
ID_J 的实质性数学缺口。新 §9 的实际层比较补上了旧稿真正未付的来源接口。
特别是 (56)、(63)、(66) 中用于放大缓冲区的 K 次幂可以独立于 D1 选定；
不是“每个固定对数缓冲区上总归有某个多项式界”的无效替代。
旧 (27) 的三次相位错误和旧 §6 缺明的法向矩归纳也已实际修复。**

这是对这一完整候选可进入原生 gate 的正面审计意见，**不是接受回执**。
所审结论只涉及有限参考解析严格凸族及其紧相似族的两处局部对数切点 patch，
并对全部入射方向统一。固定阴影弧运输、双支相加、完整绕行、周期装配、
全局 residual 和一般光滑连通障碍的固定 PROBLEM 都没有因此闭合。

## 1. 全文阅读、版本及三个载体的精确绑定

| 对象 | 本轮实际阅读及绑定 |
|---|---|
| 固定 PROBLEM、OPERATOR、当前 GUIDANCE | 从本项目根读取。没有更改一般目标，没有采用 OPERATOR 中已被当前 GUIDANCE 排除的旧阶段控制指令。 |
| [本次任务](../../tasks/helper_local_selector_whole_audit_20261021.md) | 全文读取；SHA256 `96fa512b34b56805b4bc855feb58bbb9781b4da68cbc22b1e7a5beb65c90b4ca`。 |
| [1426 行新稿](../../workers/max3/drafts/W_local_plane_poisson_selector.md) | 全部 §§1–12、(20)–(70) 及全部来源账本读完。59305 字节，59295 字符；SHA256 `2f81a85d20cf36ee85641677b6f8448ad6771d666a28dd3654bae8830fd36f35`，与指定版本一致。重点重读 §§5–6、§9，并核对行号。 |
| [完整时间戳报告](../../worker_report/max3/20261021T184650Z.md) | 1604 行。独有前言第 1–178 行全文已读；第 179–1604 行与新稿经 bytewise `cmp` 完全一致，绑定正文已全文读完。SHA256 `529bad7b7419a79001869324586c04599824a395327617d50f9f57e49c054b1e`。 |
| 实际 GM `daa88f733139f618` | 成功取得完整 entry，非摘要。独有前缀 2960 字符全文已读；其后 59295 字符正文与本轮读取的完整新稿字符串逐字符相等，包含末尾换行。 |
| GM 元信息 | 时间 `2026-10-21T18:46:42.262565+00:00`；author=max3，kind=proof_attempt，status=unverified，fact_id=null，verifiable=true。evidence 内部 status=solved 是作者自评，correctness_status 明写 UNVERIFIED。plan_id=`3801f1c4d78e4e9d`，prior_attempt=`1b1f67eb44d4a84c`，prior_free_launch=`91d2373bca681e36`。 |
| [旧独立审计](local_poisson_complete_attempt_audit.md) | 489 行全文重新读取；SHA256 `e60213f20e718ca4c2566b0d98c0a445456eb6d262f3fe80ffaaf361062f6201`。其中旧 ID_J 未付的判定对应旧稿，不移植为新稿的结论。 |
| [旧 1014 行稿](../../workers/max3/drafts/W_local_plane_poisson_probe.md) | 本轮保全并核对 SHA256 `20579bf8f995abe63d4b5d4f910ac1014d51a19653af820d94cf0470d396059e`；其全文阅读属于前次已完成审计，本轮没有伪称重新全文阅读。 |
| [实际 consumer 架构](full_action_residual_architecture.md) | 重读 §§1–2 的算子、范围、归一化及 §8 全文 (a)–(c)、(18)–(19)，并读其后依赖及范围说明。SHA256 `1d47a35a8d0a7f54f9d85f674c83ad5ecc87a1b29d47f68d6af21863d6b769ac`。 |

新稿、报告附录和 GM 正文是**同一份完整论证的三个载体**，不是三次独立验证。
最初带显式 project 参数的原生读取失败；成功证据来自本 home 已绑定项目的
无 project 参数 `gm_get` / `fact_get`。本件没有把失败响应算作读取。

## 2. 新 §9 的逻辑顺序有效，没有循环假设实际系数属于选择类

新证明实际走的是：

1. 用原单位平面波和有限几何 jets 构造整实轴 tempered 的散射系数 S_j，
   再构造显式 S_app；这个步骤不读取未知实际电流。
2. 用完整实际 Hankel 层得到 s_c，并在**固定宽度**领圈内证明 W_K 的统一
   多项式 Sobolev 界。层只作比较对象。
3. 在较大对数缓冲区比较 W_K 和 S_app；对差场使用负距离权，压低远端
   切向 cutoff forcing，得到目标 patch 的任意固定阶实际 bulk 误差 (67)。
4. 因而同一个实际场在每个固定 scaled 紧集上的有限展开就是已构造的 S_j。
   实际壁面电流也有相应展开；与 ER/DGS 的真实壁面展开比较，才得到 ID_J。

所以“实际系数是 tempered”在这里是已经识别到 S_j 之后的结论，
不是 (67) 的未证前提。§9.3 的整轴唯一性论证解释选择类的唯一性，
不承担一个从局部出射性凭空推出整轴增长界的步骤。

原来缺失的 actual-source theorem 现在有独立的直接层论证。
无需再把 MT 的实变量 smoothing remainder 延拓到复法向，也无需先完成
MT 的 J^{-1}、时间 Fourier 到定频等另一条路线的接口。
没有发现必须补入一个未读的三维 stationary theorem 才能维持本链条。

## 3. 固定领圈、完整实际源和 (56) 的频率界

### 3.1 层、支路、迹及作用域

新稿 §9.1 第 871–904 行使用 native `0cd40f0fda527b7d` 的同一个层：
\[
 s_c(s,t)=-\int_{\partial B}\frac{i}{4}H_0^{(1)}
 \!\left(K\sqrt{(X(s)+\omega t\nu(s)-X(v))^2}\right)q(v)\,dv,
 \qquad q=\partial_\nu U.
\]
这里 q 是完整实际总场电流；native `51d952a7eaff5c6e` 的结论 (2)
确实给 \(\|q\|_2\le CK\)，对当前有限参考紧相似族及全部入射方向统一。

凸性给 \((X(s)-X(v))\cdot\nu(s)\ge0\)，所以 radicand 的虚部是
\[
 \sqrt3\left(t(X(s)-X(v))\cdot\nu(s)+\tfrac12t^2\right)>0.
\]
在每个固定正法向区间，平方根虚部有统一正下界。
对核作任意固定次微分再使用完整 q 的 L2 界，得到
\(C_rK^{m_r}e^{-cK}\)；没有要求 q 的高阶频率范数先已受控。

底部迹及 \(\omega^{-1}\partial_t s_c|_0=\partial_\nu s_{ext}\)
由原生证明中的解析根分解和单侧 Cauchy 积分极限提供。
那里固定 K 的光滑性也足够用于本轮的任意固定阶定性正则性：
高阶 Cauchy 核导数可移到光滑密度上，之后再用本轮逆估计得到定量界。
这没有把任意光滑实余项当作全纯函数。

### 3.2 用 lift 和逆取得多项式界

令 \(W_K=\theta(t)s_c\)，\(\theta=1\) 于 \(t\le b/3\)，
\(\theta=0\) 于 \(t\ge2b/3\)。其底部迹为 −p，顶部迹为零；
全部 forcing 是 \([P_K,\theta]s_c\)，支撑在固定正法向距离。
令 \(\ell_K=-\rho(Kt)p(s,0)\)，则 W_K−ell_K 两端精确零迹。
每个固定 r 有
\[
 \|P_K\ell_K\|_{H^r}\le C_rK^{r+2},\qquad
 \|\ell_K\|_{H^{r+2}}\le C_rK^{r+2}.
\]
这些是宽松上界；可用的 \(K^{-1/2}\) 法向支撑因子即使不用也足够。
原载波的切向微分按 K 计，而非按 N 计。

应用 (61) 的 phi=0 情形，确得
\[
 \|W_K\|_{H^{r+2}(C_b)}\le C_rK^{3r+4}.                 \tag{A}
\]
常数可能依固定族、b、r，但没有 D0、D1、J 或 H。
这是全固定领圈上的范数，不是依赖对数 patch 宽度的临时多项式界。
因此 (56) 正好提供本次选择论证需要的新约束。

## 4. (57)–(61)：符号、可逆性与负权下的所有有限导数

所有 Sobolev/L2 范数使用实测度 ds dt。复 Jacobian A 只出现在能量配对中。
逐项核对得到
\[
 -\Im\!\int A(P_Ku)\bar u
 =\frac{\sqrt3}{2}\int\left((1+\kappa t)|u_t|^2
  +\kappa t|A|^{-2}|u_s|^2+K^2\kappa t|u|^2\right).
\]
三个符号都正确，尤其最后的质量项是正项。法向 Airy 尺度不等式、
实部恒等式分别给 (58) 的 L2、法向和切向导数界。
\((i+cK^{-2/3})B\) 对每个固定 K 的 coercivity 也足够给存在性，
没有只有单射性却擅自使用逆的缺口。

将固定主部的 divergence form 乘 \(e^{i\pi/3}\)，两个主系数都在
固定正实部扇区内。固定圆柱的 Dirichlet 正则性可用；不需要缩领圈常数。
与 \(K^{-4/3}\) 的 L2 界相乘给 \(K^{2/3}\) 的 H2 界，符合 (58)。

精确共轭为
\[
 B_\phi=2A^{-2}\phi'\partial_s+
 A^{-1}\partial_s(A^{-1}\phi')-A^{-2}(\phi')^2.
\]
于是
\[
 \|B_\phi P_K^{-1}\|_{2\to2}
 \le C\gamma+C(\gamma+\gamma^2)K^{-2/3}.
\]
这只用 phi 的导数界；phi 的符号、最小值以及 \(\|\phi\|_\infty\)
都不进入常数。因此 native0cd 的正权技巧确能扩展到本稿的**负距离权**。
这里不是把正权定理无证明地换符号。

对 \(v=e^\phi u\)，共轭的附加系数满足
\(\|b_1\|_{C^l}\lesssim N^{l+1}\)、
\(\|b_0\|_{C^l}\lesssim N^{l+2}\)。在 H^(r+2) 椭圆估计中，
必须按每个乘积项实际剩余的 v 导数阶使用低阶归纳；不能统一用最高阶
系数范数乘最高阶 v 范数。按正文所述逐项归纳确实闭合。
例如，l≤r−1 时，宽松的代表项上界可写成
\[
 N^{l+2}\|v\|_{H^{r-l+1}}
 \lesssim K^{(l+2)/3+2(r-l)}\|e^\phi P_Ku\|_{H^r},
\]
其幂小于 2r+2；剩余 H0/H1 项用基阶 H2 界即可。
质量项 \(K^2\|v\|_{H^r}\) 同样被该宽松指数支付。
所以对每个固定 r，(61) 的
\[
 \|e^\phi u\|_{H^{r+2}}
 \le C_rK^{2r+2}\|e^\phi P_Ku\|_{H^r}                    \tag{B}
\]
成立。这是“先乘权再取 Sobolev 范数”，所有权微分均已计入。
本稿不需要、也没有证明 r 同时趋无穷时的一致常数。

## 5. (62)–(67)：缓冲区量词和完整 forcing 逐项检查

### 5.1 构造场的增长指数与缓冲区无关

(35) 给每个有限层级及有限导数的
\((1+|\sigma|)^P e^{-c_Jy^{3/2}}\) 界。在
\(|\sigma|\le2D_1\log K\) 上，它只贡献常数和固定对数幂。
切向物理导数由原载波最多花 K，法向导数最多花 N²≤K。
边界 lift 的任意固定次导数也最多按 K 计。

因此 (63) 的两个上界可同时成立。特别是把固定对数幂最终吸收到一个
额外 K 幂后，(A) 和 (63) 给以下正确量词：对每个固定 r，存在
**独立于 D1、J、H 的有限指数** P_r，使每个固定选择 D1、J、H 都有
其自己的 C、K0，且
\[
 \|W_K\|_{H^{r+2}}+\|S_{app}\|_{H^{r+2}(
    |s|\le2D_1\log K/N,\ 0<t<b)}\le CK^{P_r}.
\]
例如可取宽松的 \(P_r=3r+4\)。允许 C、K0 和对数幂依赖固定缓冲区，
不破坏证明；若让 P_r 随 D1 增长，才会破坏选择机制。

### 5.2 没有遗漏的法向项或边界误差

| 项 | 精确来源、支撑与成本 |
|---|---|
| 实际层顶部 cutoff | \(\zeta[P_K,\theta]s_c\)，固定正法向距离；任意固定导数为多项式乘 \(e^{-cK}\)。 |
| S_app 的有限 operator Taylor 余项 | 使用完整 (20)，包括两项 κ′；给 \(K^{r+2}(\log K)^P K^{-(J+1)/3}\) 的宽松 H^r 界。 |
| Airy 法向 cutoff χ | 在 \(y\asymp H(\log K)^{2/3}\)，完整法向 commutator 包括 \(2\chi_t v_t\)、\(\chi_{tt}v\)、\(A^{-1}A_t\chi_t v\)；尾部 \(K^{-c_JH^{3/2}}\) 支付全部有限导数。 |
| 精确边界 lift B_J | \(B_J=\rho(Kt)g_J\)，g_J 是原平面边界值与有限和的真实差；S_app 底部迹精确为 −p，\(\partial_t B_J|_0=0\)。其完整 P_K 和 H^r 微分留在 (63)。 |
| 外围切向 cutoff ζ | \([P_K,\zeta](W_K-S_{app})\)，含 \(-2A^{-2}\zeta_s v_s-A^{-2}\zeta_{ss}v+A^{-3}A_s\zeta_s v\)。不是一个被称为 smoothing 后删去的源。 |
| 照明侧入射 bulk | 此比较仅比较散射场；没有把可能很大的 p_c 放进负权 forcing。原 G_g 的 residual 使用精确 \(P_Kp_c=0\)。 |

S_app 的正常支撑在 \(2HN^{-2}(\log K)^{2/3}+2/K\) 以下，最终小于 b/3。
它在固定领圈顶部的迹为零。W_K 与 S_app 底部迹相同，所以
\(E_K=\zeta(W_K-S_{app})\) 两端精确零迹，满足 (B) 的真正定义域。

由乘积法则，(65) 就是完整 forcing：
\[
 P_KE_K=\zeta\bigl([P_K,\theta]s_c-P_KS_{app}\bigr)
       +[P_K,\zeta](W_K-S_{app}).                         \tag{C}
\]
P_K 没有混合 st 二阶项；此处没有另一个被遗漏的 θ/ζ 混合导数项。

### 5.3 距离权、所有权导数及顺序

将 I0 先扩大 2/N，再用支撑 1/N 的非负核平滑距离，保证 d_K 在 I0
的一个邻域恒零，而不仅是数值上很小。它的 l 阶导数是
\(O(N^{l-1})\)。因此 phi=−γNd_K 满足 (59)。
在 ζ 的导数支撑，距离至少为
\((D_1-2D_0)\log K/N-O(N^{-1})\)，正好给 (64)。

Leibniz 法则给每个固定 a 的
\(\partial_s^a e^\phi=e^\phi O_a(N^a)\)。故对远端 forcing 作 H^r
微分仍保留 \(K^{-\gamma(D_1-2D_0)}\)，没有因微分权而丢掉局域化。
即使用正文宽松的 \(K^{3r+4}\)、cutoff 的 \(K^{r+2}\) 和权的 K^r
合并，也不过 \(K^{5r+6}\)。\(C_r=6r+10\) 足够支付这个项及其余项，
且与 D0、D1、J、H 无关。核微分中的固定多项式亦可用稍小的 c
吸收到 \(e^{-cK}\)。因此 (66) 成立。

正确的选择次序是：固定 M、r 及族；先固定小 γ；再
\[
 D_0\ \longrightarrow\ B_0=2d_{max}D_0+1
 \ \longrightarrow\ D_1\ \longrightarrow\ J
 \ \longrightarrow\ H\ \longrightarrow\ K_0.
\]
D0 支付完整正常谱隙 overlap。令
\(L=M+B_0+2r+2+C_r+6\)，依次要求
\[
 \gamma(D_1-2D_0)>L,\qquad (J+1)/3>L,\qquad c_JH^{3/2}>L,
\]
并同时满足 §§7–8 的有限阶预算即可。后两项不会改变前面使用的 C_r。
目标 action 只在 I0 上花 \(K^{B_0}\)；没有把缓冲区的 action 指数
偷偷塞回 D1 的选择不等式。

由 (B)、(66) 得到全圆柱的 \(\|e^\phi E_K\|_{H^{r+2}}\) 小量；
在 I0 上 phi 及其导数为零、ζ=θ=1，便给 (67)，实际上还有一个
固定 K 幂的余量。使用固定圆柱的全局迹/嵌入不等式，可避免缩小 patch
的迹常数问题。本稿 §9.3 已明确采用这个次序。

### 5.4 自由 launch 确被新约束排除

旧齐次扰动的领先项在 \(\sigma=-D_1\log K\) 为
\(K^{d_1D_1-r_*/3}\) 乘非零法向 profile。
取固定宽度的 scaled 区间积分，只再产生固定的缩放幂；有限高阶修正
在那里是领先项的相对 o(1)，不会消去这个随 D1 增长的指数。
所以它不可能满足上面统一 P_r 的量词。

还可将 γ 固定小于族上 d1 的正下界；其逆向增长率就超过负距离权的
衰减率。增加缓冲区不能使这个扰动的远端 cutoff 源按 (66) 变小。
这里排除的是实际层比较不允许的自由 launch，不是构造第二个物理散射解。
“每个固定 D1 上都仍是 K 的某个多项式”确实不能代替本段的统一量词；
本稿没有再犯这个错误。

## 6. 新 (34a)：强迫半群、函数空间与全体有限阶系数

式 (34a) 的两个符号均正确。若
\(F_j^S=(2i)^{-1}\sum_{m=1}^jL_mS_{j-m}\)、
\(R_j^S=F_j^S+f_j'\rho\)，则
\[
 S_j=-f_j\rho+V_j,\qquad
 V_j=\int_0^\infty e^{-z\tau H_0}R_j^S(\sigma-\tau)\,d\tau
\]
确解 \((\partial_\sigma+zH_0)S_j=F_j^S\)，并有 S_j|0=−f_j。
这里 \(H_0\rho=0\) 仅是微分表达式，rho 的迹为 1；它不在
Dirichlet realization 的域。正文已经补明这个区别。

\(\Re z=\sqrt3/4>0\) 与正谱底使上述过去积分对多项式增长 forcing
收敛。对 tau 积分分部给
\(zH_0V_j=R_j^S-\partial_\sigma V_j\)，从而 V_j 属于 Dom(H0)。
这先证明零边界迹，再使用它；没有在 tau=0 的奇异端随意交换迹。

对 \(\Phi_c=c_*((1+y)^{3/2}-1)\)，共轭形式中的交叉项正是正文的
\(-2|\Im z|\|v'\|_2\|\Phi_c'v\|_2\) 下界。
由 \(|\Phi_c'|^2\le Cc_*^2(1+y)\)、谱底及 Cauchy–Schwarz，
选足够小的固定 c_* 后可吸收，留下正的 form 下界。
其虚部也相对于同一 form 有界，所以加权半群的指数稳定性成立。
截断权后的界一致；向未截断权的极限和无权唯一性相容。

归纳 j 时只涉及有限个低阶 L_m、正常多项式和导数。
每次必要时缩小正正常权，仍有一个适用于所需有限阶集合的正 c_J。
时间微分由积分式给；普通正常导数及正常矩由标量方程和
\([H_0,y^m]=-2my^{m-1}\partial_y-m(m-1)y^{m-2}\) 迭代给。
这样得到 (35)，足以支持所有对数缓冲区估计。

准确空间为 \(\mathcal S'(\mathbb R_\sigma;L^2_y)\)，并具有所需有限
正常指数权及普通 Sobolev 正则性。总场在照明正常半线上没有被放入 L2。
对实 q 的 \(R(q)\) 及其参数导数，正文已给
\(\|\partial_q^aR(q)\|\lesssim\langle q\rangle^{-a-1}\)，
Poisson 边界 lift 给 \(\|F(q,\cdot)\|_2\lesssim\langle q\rangle^{-1/4}\)。
因此 Fourier 公式 (33) 是合法的算子值 tempered 操作，与 (34a) 一致。
两种构造的差逐谱投影满足 \(v_n'+zE_nv_n=0\)；非零解在负无穷指数增长，
不属于该类，故唯一。没有只凭“每个实 q 都可逆”就跳过 distribution 问题。

## 7. 修正的相位、全正常谱隙及 (37a) 归纳

(20) 的精确 metric 展开、两个 κ′ 项、(22) 的首两阶扰动和
\(L_0=-2i(\partial_\sigma+zH_0)\) 符号均核对一致。
领先原平面 envelope 是
\(\exp(-i\kappa_0^2\sigma^3/6+i\omega\kappa_0\sigma y)\)。

按 Psi 的定义，
\[
 \int e^{iqx}/A_F(q)\,dq=e^{-ix^3/3}\Psi(-x),
\]
所以新 (27) 的负号正确；不是将旧错相位藏进 launch 常数。
Wronskian \(W=e^{-i\pi/6}/(2\pi)=-2i/a_0\) 给
\(b_{00}(0)=cW\)，与 native4a 的实际归一化一致。
Airy 方程、初值、扇区与零点约定作了窄主来源复核：
[DLMF §9.2](https://dlmf.nist.gov/9.2)、
[§9.7](https://dlmf.nist.gov/9.7)、[§9.9](https://dlmf.nist.gov/9.9)。

在正截面 x0>0，总场 p0+S0 属于 L2，半群方向是
\(e^{i\omega(x-x_0)H}\)，其实部衰减率为正。
首极点 \(q_1=\omega a_1\) 的壁面留数乘 \(\omega W\) 后是
\(1/\operatorname{Ai}'(-a_1)\)，对应整场第一模系数
\(1/\operatorname{Ai}'(-a_1)^2\)。全部正交补由第二特征值统一控制，
不需要逐个固定极点估计后进行未经证明的无穷求和。
正时间平滑再取迹的顺序亦正确。

新 §6 已明确加强到 (37a)，补上旧审计要求的所有有限正常矩。
其证明路径确够用：先控制所需各阶 sigma 导数的 L2 Duhamel 公式，
再以 \(H_0v=z^{-1}(F-v_\sigma)\) 取得 v''、yv 的图范数，
对 y^m v 用上面的 commutator，最后由微分标量方程取得高正常导数。
每一步保留 \(\operatorname{poly}(\sigma)e^{-d_2\sigma}\)，只增加固定多项式次数。
此处无需错误地要求非齐次解属于所有 Dom(H0^m)。

(38) 的有限逆幂和确解互补空间的多项式 particular equation；
(39) 的 ground 常数给余项
\[
 \Pi R_j(\sigma)=-e^{-zE_1\sigma}
     \int_\sigma^\infty e^{zE_1u}\Pi r_j(u)\,du.
\]
其指数为 d2；互补空间在第二特征值的可能共振只损失多项式。
正常矩估计使下阶 L_mR 项真正有界，修复不是只加一句声明。
所有 launch 常数都取自已经构造的同一 Poisson 场，未读取实际未知 U。

## 8. 精确 metric residual、完整正常 overlap 与原 consumer

G_g、C_g 的底部 Dirichlet 迹精确为零；B_J 的正常壁面导数为零。
bulk Taylor 量级包括 N4、物理测度
\(ds\,dt=K^{-1}d\sigma\,dy\) 与 action 权，给正文 (44) 的
\(K^{5/6+B_D-(J+1)/3}(\log K)^P\)。
lift 的较大宽松成本由 (45) 保留，(40) 的余量足够。
整个 normal cutoff defect 也由先 J 后 H 的选择支付。
正常支撑最终远低于 b_K，故散射顶部 cutoff commutator 为零是一个
有已计成本的支撑事实，不是省略正常余项。

(47) 的四项分解精确成立，分别支付：

| 项 | 对完整 overlap 的作用 |
|---|---|
| \(\chi E_g\sum\epsilon^jR_j\) | (37a) 控制全正常半线；精确 action 与 frozen action 只差 \(O(\epsilon\sigma^2)\)，留下统一谱隙指数。 |
| \((1-\chi)p_c\) | 阴影上 \(\alpha\cdot\nu(\epsilon\sigma)\ge c\epsilon\sigma\)，所以正常尾为 \(e^{-c\sigma y}\)；从 active layer 到 b_K 的全部补区都小于任意固定 K 负幂。 |
| \(\chi[p_c-E_g\sum\epsilon^jp_j]\) | 只在阴影 active range 展开入射波，\(\epsilon\sigma^4\) 和 \(\epsilon\sigma^2y\) 趋零；有保留正常衰减的有限 Taylor 余项。 |
| \(-B_J\) | 值和 K^-1 梯度比已支付的 P_K lift 成本更小。 |

物理导数必须按 (31) 计：
\(K^{-1}\partial_s(E_gv)=E_g(iv+N^{-2}v_\sigma)\)，
\(K^{-1}\partial_t(E_gv)=E_gN^{-1}v_y\)。
因此保留的是原 (48) 的**值加两个物理一阶导数**及 K^(-M−2) 余量。
(49) 的 \(+A^{-3}A_sh_sv\) 与 (50) 的正常一阶 metric 项符号正确；
最大切向 gluing 成本 \(KN/\log K\) 也由该余量支付。
没有将 consumer (18) 降成壁面相等或仅 active layer 内的估计。

## 9. 实际壁面、所有固定 ID_J、两切点及一致性

固定圆柱迹定理作用于 e^phi E_K，给所有 a≤r 的
\(\partial_s^a\partial_t E_K|_0\) 界。
在 I0，phi 连同全部导数恒零；再乘 \(K^{B_0}\)、\(K^{-1}\) 及
\(K^{-a}\)，得到 (68)。没有对不受控的余项作法向或切向微分。

去掉 E_g 并作 s=epsilon sigma、t=epsilon²y 缩放，(67) 的任意高
固定精度支付每个固定导数的 carrier 和缩放成本。
lift 的 b 阶 scaled 正常导数最多多花 epsilon^(-b)，故取 J
比当前需识别的系数阶和导数阶充分大，就不会改变这些阶的系数。
由此得到 (69) 的每个固定紧集、每个固定有限阶版本。
这里不同精度的构造共享同一递归 S_j；不存在选择了不同未知 coefficients
后再用“展开唯一性”进行循环识别的问题。

实际电流于是具有
\[
 \epsilon^{-1}E_g^{-1}w_{actual}
    \sim\sum_{j\ge0}\epsilon^jQ_j^P.
\]
ER/DGS 的真实壁面展开，以同一原 incident factor、同一 Airy contour
及平滑 b_lm、Z 在 s=epsilon sigma 展开，给同一量的第二个有限幂展开。
逐阶减去、除以首个未消去的 epsilon 幂并取极限，确得
\(Q_j^P=Q_j^F\)；任意 scaled 紧区间覆盖 R，故对每个固定 j 成立。
各有限导数由已建立的可微展开同样识别。

本稿没有声称有限 K 下的展开对所有 sigma 一致，也不需要这种更强结论。
“每个固定 ID_J”是先固定需识别的有限阶，再选足够大的施工截断 J，
而不是所有 J 共用一个常数或一个 K0。

最后，真实壁面 remainder 去相位后为
\(\partial_s^aR=O(K^{-T+a/3})\)。恢复载波的乘积微分并乘 K^-a，
每项都为 O(K^-T) 或更小。取 T>M+B0+2，乘局部 action 权并与 (68)
合并，正好得到 (54)，即原 consumer (19) 的所有指定导数版本。
ER/DGS remainder 始终留在实壁面上。

两切点均取指向邻接阴影的 arclength，X′(0)=alpha；另一切点相对
某个固定周期坐标反向，并不意味着改变原平面相位。
每个切点保留 \(e^{iK\alpha\cdot X(g)}\)。相似变换 x=aRy+v 下
\[
 w_{B,K,\alpha}(aRy+v)
   =e^{iK\alpha\cdot v}\,w_{B_j,aK,R^{-1}\alpha}(y).
\]
曲率、固定有限 jets、谱隙、领圈宽度及 Gauss 图均在有限紧族上统一；
ER06 的 incidence-explicit 系数和 remainder 形式支持全部 alpha 的账本，
而高阶 remainder 速率采用 ER09 的较弱正式版本即可。
没有额外入射数据，也没有把入射角导数当作 PROBLEM 的已知数据。

## 10. 原生前提和主来源的实际读取范围

| 来源 | 本轮精读范围及使用限制 |
|---|---|
| native `0cd40f0fda527b7d` | 完整 statement；proof §§1–3 第 1–324 行完整读取。使用 exact operator、实测度、固定领圈逆机制、完整实际层及物理迹。新稿自行证明负权和高 Sobolev 阶扩展。 |
| native `51d952a7eaff5c6e` | 完整 statement；proof §§1–2 读取。真正用于本候选的是结论 (2) 的完整实际 q 范数；其 cap 下界及高权压力结论没有冒充局部 Airy 展开。 |
| native `4a6b18fc73ef4082` | 完整 statement；proof §2.1 及 §§2.3–2.4 精读。使用真实壁面符号范围、原 contour 和领先归一化；其指定参考体/序列的 statement 没有被改写成一般族 bulk 定理。 |
| native `209e370a8eed8fc1` | 任务告知其 exact-action upper/residual inverse 已接受；本候选和本审计均未依赖它，未调入其证明作为前提。旧 GM de920 的历史状态不影响本局部论证。 |

主来源只在实际调用处窄读，没有重做文献库审计：

* [DGS07 本地正式原文](../papers/dominguez-graham-smyshlyaev-2007.pdf)：
  §5 起首、Theorem 5.1、(5.3)–(5.5)、Remark 5.2、Corollary 5.3
  及其局部 remainder 证明已重读。V 已除去 K；可用指数为
  \(-\min(2(L+1)/3,M+1)+a/3\)。PDF SHA256
  `f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599`。
* [ER09 本地正式原文](../papers/ecevit-reitich-2009.pdf)：
  实际电流 (2.5)、CFIE (2.6)、载波 (2.7)、Definitions 2.1–2.2、
  Theorem 2.1、Corollary 2.1、Remark 2.1 已重读。
  除 K 后指数为 \(-1-\min(2P/3,Q)+a/3\)，任意固定高阶足够。
  采用实际外域解，无内部非共振假设。PDF SHA256
  `a7e8d2b82147906dd6875fe4885d52ad7327aa957d79a9a83952891bbff35c85`。
* [ER06 本地预印本](../papers/ecevit-reitich-2006.pdf)：
  重读实际相位设置与 Theorem 2.1 (2.12)–(2.13)，仅核对显式 alpha
  依赖及平滑系数/常数记法；没有用它更强的印刷指数替代 ER09。
* DLMF 的 Airy 方程、初值、扇区及零点作公开窄核对，链接见 §7。
  ER09 DOI 的本次 web open 失败；上述正式源检查使用已保存的原文，
  没有将失败访问描述成成功阅读全文。
* MT、Taylor、ZF、Hewett 在本候选中均不是 §9 的承重黑箱。
  本轮未声称重新阅读全文；原审计及历史原件继续保留其准确作用域。

## 11. 审计分类、下游作用及保全

| 争点 | 本次结论 |
|---|---|
| 旧 (27) 相位 | 已修复，精确负号与原实际 current 一致。 |
| 旧高阶法向矩归纳 | 新 (37a) 和标量方程/commutator 论证已补足。 |
| 高阶强迫 Poisson 的存在、增长及函数空间 | (34a) 的稳定加权半群补足；没有剩余的隐含整轴选择假设。 |
| 实际层的固定领圈多项式界 | (56) 从完整源、精确 trace lift 和逆估计导出。 |
| 负距离 inverse 及权导数 | (59)–(61) 的符号和逐阶指数成立，负权适用。 |
| D1 独立的 K 次幂和自由 launch | 新稿满足必要的强量词；旧反检验不反驳新候选。 |
| 完整 forcing、boundary lift、normal complement | (63)、(65)、(47) 分别保留并支付。 |
| 全部固定 ID_J 与原 (a)–(c) | 有完整直接实际层比较链，本轮未找到第一未证箭头。 |
| 本项目 correctness gate | 本件只给审计意见；仍由 native verifier 决定是否接受整个候选。 |

没有发现一个须将本稿退回“缺少实际来源定理”的新阻断点，也没有发现
需要先改一个实质公式才能保留本地 consumer 的新错误。
排版时可把 c_J 明写成依所需有限导数集合的常数，并继续明确施工截断阶
与当前欲识别系数阶的区别；这些是量词说明，不是另一个未证机制。

R009/R017 的原平面、相位协变和完整源原则继续保留。
C093–C095 的一般局部解析输入逆、同一原单位平面材料实现与完整联合反馈
仍是正面历史基线。本次来源接口被直接层比较支付，既不抹去这些成果，
也不把三维事实或旧审查导入为二维验收。

下一项数学工作仍是既定兄弟分工中的全局 shadow transport/residual 装配；
本审计没有实施该工作，也没有接管 fullangle、allangle gate、low-Airy
或 general original-source architecture。可以将本完整局部候选交给 main
按现有单 gate 规则考虑送审，无需把它拆成若干重复碎片。

本轮只写本件；没有修改 source、旧报告、GM、fact graph、worker-local
memory 或任务分配。未作数学计算、fact_submit、新 actor、Goal、模型/账号
操作或外部消息/发布。checksum、行号和文本相等比较仅用于证据绑定。
正文的新旧两稿、旧审计和本次时间戳报告在交付前再次核对保全哈希。
本有界独立全文审计到此停止。
