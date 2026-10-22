# U1：完整闭源消去、碰撞匹配与原测度消费者的独立审读

2026-10-22（香港时间）；sub2，同一 native home。
执行 [本次任务](../../tasks/helper_full_closed_source_cancellation_audit_20261022.md)。
本文全部新增推导和裁决均为 **ADVICE / 未经 verifier 接受**，不是 native PASS，不是可引用的新 predecessor。

**完整数学裁决：对所审最终候选，未识别承重缺口。** 闭壁转移式成立，真实对数的周期、主支换标、源点碰撞及外侧极限没有留下被遗漏的额外源项。本文在第 3 节把容易误疑的碰撞边界项明确算出：两侧相同，故相消。对“以固定阶绝对 Hankel 包络给非零秩首项”的消费者，作者的**实质失败判断成立**。这不是原半矩、M 整条路线或原唯一性目标的否定。

**本轮合格的新 U 探针数：0。** 没有找到有原实际源依据的相对剩余量或原测度可和界。仅再加固定阶、要求“证明非相消”、或重写返回能量目标，不是新首步。原能量审读已经定位的逆四次权重保留，不重复其等价恒等式。

## 1. 版本绑定及原生前提

审读对象为 [最终完整候选](../../workers/max2/drafts/M62_finite_collision_all_sheets.md)，666 行；以及 [完整自然报告](../../worker_report/max2/20261021T210423Z.md)，782 行。报告第 116–781 行与候选逐字节相同，已用 cmp 核对；第 782 行为空行。报告前 115 行另读，不能把报告摘要代替正文。

| 对象 | SHA-256 |
|---|---|
| 最终 666 行候选；报告中抽出的同一正文 | 5da5e237f40c120f1da45cd1327e8b3987bc5902ba8706ce90ea4796b972548b |
| 完整 782 行报告 | b08be9aaf05fc169c84c1046f14324785f31b78522d85e0e697e2f4ec0df29f9 |
| GM 19d6f607a85efd8f 的 evidence.proof 原发布正文，保留其一个终末换行 | fb337562f979791ec61c933144e1be9fea4f7b38ecfeb468aa387adb0d5d5a25 |

GM 原发布于 2026-10-21 21:02:48.696246 UTC，状态 unverified。已直接 gm_get 并抽出完整 proof 比对，不只采用作者的“无数学变化”说明。**唯一差异**在原第 72 行：一句“normalized source logarithms are precisely those of native62”改为三行，明确写出
\[
l_a(z)=\log\frac{z-a}{z-a_0},\quad l_a(\infty)=0,\qquad
l_a^*(w)=\overline{l_a(\bar w)}.
\]
它没有修改核、整数、误差、结论或证明。实际对数定义与 native62 一致。这是澄清，而非新假设或补进一个原来错误的数学步骤。

本轮 pinned fact_get 成功回读的原生范围：

| fact_id | 使用及查读范围 |
|---|---|
| 62d3bf00a06845a8 | 完整接受陈述；证明第 4 节原对数和实际核、第 6–8 节同一原盘有限到达、完整单侧迹、真实整数、源面边缘支配及反射。它已支付任意原假想不同等数据对的入口，不只是严格嵌套入口。 |
| 45afb76ace565c1e | 完整接受陈述；证明第 1–3 节，特别是共同奇异测度反证中的整锥、联合无穷、固定紧角参数及实际整数条件。零奇异损失保留；不外推其渐近到有限坐标碰撞。 |
| f783607d295976c1 | 接受陈述第 (3) 部分及证明第 2 节的准确核整数修正；另已读到其 joint-infinity/prod-root 证明，但本审读不采用这些范围外渐近。每个核的修正均为 \(-inJ/2\)。 |

下文的 \(D,\Gamma,G,q,a_0,\rho,S,R,\pi,\mu\) 均是 native62 一次选定的原对象。
\(q=\partial_\nu U\) 是原系数一平面波的实际光滑源，第二行为同一 \(\bar q\)；
\(ds\) 为完整 \(\Gamma\) 的正弧长。没有换源、换盘、换基点、换测度或新增入射。

## 2. 真实日志、全整数与源导数

设 \(\gamma(s)\) 为逆时针周期单位弧长参数，\(\tau=\gamma'\)，\(\nu=-i\tau\)。
在候选的有限参考图内
\[
t(s)=(z-\gamma(s))(w-\overline{\gamma(s)}),\qquad
\Lambda_s=L_{\rm ref}+l_{\gamma(s)}(z)+l_{\gamma(s)}^*(w),
\quad R=L_{\rm ref}+2\pi i n.
\]
\(n\) 是到达路径已经固定的整数；不是每个端点可重新选择的标签。

当 \(z\in G,w\in G^*\) 时，源参数走完整一圈，
\[
\Delta_s\log(z-\gamma(s))=2\pi i\,\mathrm{Ind}_\Gamma(z)=0,\qquad
\Delta_s\log(w-\overline{\gamma(s)})=0.
\]
第二条虽有反向源定向，外域指标仍为零。以无穷远归一化的 \(l_a\) 连续依赖源点，回到同一 \(a\) 必回到同一函数。因此 \(\Lambda_s\)、完整 \(K_n^\sigma\) 及其源导数在 \(\delta>0\) 都周期。一个真实的 source-period 不能被误算成 sheet 变化。

源相关的主支整数
\[
m_a=\frac{\Lambda_a-\operatorname{Log}t_a}{2\pi i},\qquad j_a=n+m_a
\]
必须保留。其有界性来自紧的非碰撞部分、有限光滑图以及外侧局部图的有界辐角；对大 \(w\)，另一因子的归一化日志由小对数级数控制。这个论证只限制 \(m_a\)，没有限制实际 \(n\)。

由整个 \(E,J\) 级数及 \(Y_0\) 的定义式，逐源点得到
\[
K_n^+=\frac i4\big[(1-j_a)H_0^{(1)}(k\sqrt{t_a})
-j_aH_0^{(2)}(k\sqrt{t_a})\big],
\]
\[
K_n^-=-\frac i4\big[j_aH_0^{(1)}(k\sqrt{t_a})
+(j_a+1)H_0^{(2)}(k\sqrt{t_a})\big].
\]
这里不是把 nativef783 的紧角渐近搬来，而是在当前源点重新使用同一准确恒等式。
两核的对数系数和符号与 [DLMF 10.8.2](https://dlmf.nist.gov/10.8.E2) 一致。

穿过 \(t\) 的主支负实割时，主根、主日志及 \(m_a\) 同时换标；合起来仍是原 \(E-J(\Lambda+2\pi in)/(4\pi)\)。在分部积分中使用的是这一完整周期核，不是单独的主支 Hankel 项。因此不存在来自人工主支割的附加源端点项。稿件也没有对 \(m_a\) 或分片近似核作源微分。

归一化
\[
N_n=\sqrt{1+n^2},\quad a_n=N_n^{-1},\quad b_n=nN_n^{-1}
\]
使所有准确系数 \((1-j_a)/N_n,j_a/N_n,(j_a+1)/N_n\) 一致有界。
两行始终是 \(P_n/N_n=p/N_n\)、\(M_n/N_n=p^{-1}/N_n\)。
\(n\to\pm\infty\) 仅给 \((a_n,b_n)\to(0,\pm1)\) 的系数极限，不是添加“无穷层”，也没有把原平面波系数改为零。

全壁导数公式可直接重建。由于 \(d\Lambda=dt/t\)，
\[
K_w=\frac{tK_t}{w-\bar a}=\frac{B_n^\sigma(t,\Lambda)}{w-\bar a},
\qquad K_s=-\tau K_z-\bar\tau K_w.
\]
故对固定光滑周期 \(f\)
\[
\partial_zS_n^\sigma[f]
=S_n^\sigma[(f/\tau)']-\partial_wS_n^\sigma[(\bar\tau/\tau)f].       \tag{A}
\]
法向、\(\bar\tau/\tau\) 和分部积分符号均正确。
在碰撞处 \(K\) 只有可积日志，\(tK_t\to-1/(4\pi)\)（每个固定层）。
归一化后其误差 \(O(|t|(1+|\log|t||))\) 对全部 \(n\) 一致。
(A) 因而在单侧迹中控制完整 \(z\) 导数，不引入 \(\delta^{-1}\) 或 \(|\log\delta|\) 损失。

必须区分：这不声称 \(K_s\)、\(K_{ss}\) 的绝对积分在碰撞处一致有界。
这些原始源导数确实有 Cauchy 型奇性；它们在内部先被转移到光滑密度上。
候选对“所有固定源导数”的一致界，指的是下节的 \(A,B\) 系数，不是错误的全核绝对导数界。

## 3. 闭壁 Bessel 转移与碰撞点：独立核对

写 \(z=b+\delta\nu_b\)、\(W_b=w-\bar b\)、\(T=|W_b|\)，
\(0<\delta\le\delta_0\)。整个源上 \(z-\gamma=O(1)\)、\(w-\bar\gamma=W_b+O(1)\)，故
\[
t'=-\tau(w-\bar\gamma)-\bar\tau(z-\gamma),\qquad
|t'|\ge T-C\ge cT.                                               \tag{B}
\]
没有在源零点除 \(t\)，也没有复化 \(\gamma\)。
固定次数的每个源导数 \(t^{(j)}=O_j(T)\)。
\[
A=\frac{t}{(t')^2},\qquad B=\frac{tt''}{(t')^3}-\frac1{t'}
\]
及其每个固定源导数都是 \(O_j(T^{-1})\)，直到 \(\delta=0\)；
分母只有已由 (B) 控制的 \(t'\)。

在真实日志提升上，\(K_t\) 指连同 \(L=\log t+\)常数一起求导。
Bessel 方程给
\[
tK_{tt}+K_t+\frac{k^2}4K=0.
\]
包含 \(-inJ/2\) 的两核都满足它。链式法则确切给
\[
AK_{ss}-BK_s
=\frac t{(t')^2}\big((t')^2K_{tt}+t''K_t\big)
-\left(\frac{tt''}{(t')^3}-\frac1{t'}\right)t'K_t
=tK_{tt}+K_t.                                                   \tag{C}
\]

为暴露一切可能端点项，先在任意非奇异源区间 \([u,v]\) 积分：
\[
\int_u^v Kf\,ds
=\int_u^v K\,\mathcal Lf\,ds
-\frac4{k^2}
\left[AfK_s-\big((Af)'+Bf\big)K\right]_u^v,                      \tag{D}
\]
\[
\mathcal Lf=-\frac4{k^2}\big((Af)''+(Bf)'\big).
\]
在 \(\delta>0\) 的完整周期源上，(D) 的括号两端完全相同。
由此得到 \(S_n^\sigma[f]=S_n^\sigma[\mathcal Lf]\)，随后合法迭代。
截断远弧一般会留下 (D)；稿件没有截断它们或将它们当作小量删除。

**外侧碰撞极限没有漏项。** 固定大 \(w\) 与参考图，在小源弧中心取 \(s=0\)。
真实日志局部具有
\[
\log_-(-Ts-iT\delta)+\hbox{有界余项}
\]
的形式。这里的余项在每个 \(\delta>0\) 时光滑，但不主张其高阶源导数
对 \(\delta\) 一致。所需的负实部奇性由 \(C+|\log|s||\) 作统一可积控制；
外弧光滑。对归一化核，这个控制不依赖 \(n\)。
\(\mathcal L^rf\) 的系数及所需有限源导数对 \(\delta\downarrow0\) 连续，
所以内部积分恒等式可直接取单侧极限。这一步只传递已经完成分部积分的式子，
没有把非可积的 \(K_{ss}\) 当作绝对可积核。

还可把可疑局部端点项直接检查掉。设 \(\delta=0\)，\(t(0)=0\)、
\(a=t'(0)\ne0\)。准确地
\[
A'+B=-\frac{tt''}{(t')^3},\qquad
(Af)'+Bf=A\left(f'-\frac{t''}{t'}f\right).
\]
又有
\[
K=-\frac1{4\pi}\log t+O(1)+O(t\log t),\qquad
K_s=-\frac{t'}{4\pi t}+O(\log t)
\]
（先固定层；归一化估计对层一致）。
因此 (D) 的括号在 \(s\to0-\) 和 \(s\to0+\) 都趋向
\[
-\frac{f(0)}{4\pi a}.
\]
从穿孔全壁取极限时，这两个内端点贡献符号相反，恰好相消。
日志两侧相差的有限常数乘着 \(A=O(s)\)，不会留下残余。
这是具体的端点核查，不是仅以“闭合”猜测没有跳跃。

等价地，外侧局部日志满足
\[
\frac d{ds}\log(-s-i0)=\operatorname{pv}\frac1s-i\pi\delta_{\{0\}}.
\]
若坚持用分布源导数，二阶式中的集中项也相消：
\(A(0)=0\)、\(A'(0)+B(0)=0\) 正是消掉 \(\delta'\)、\(\delta\) 项的系数条件。
不能把这些分布项删去以后再人为添加一个未配平的局部 \(q(b)\) 项。

这也解释与 native62 的 mixed-branch 跳跃并无冲突：
本次始终取 \(z\) 外侧迹、\(w\) 外域大值。
跨到内侧后，source-period 和整弧修正必须重算，(D) 一般不再以同一周期解释闭合。
候选没有跨域使用本式，更没有以内部零支代替实际外侧源。

## 4. 固定阶消去及参数导数的准确量词

由 (B) 和 Leibniz 法则，对于每个固定 \(r,j\)
\[
\|\mathcal L_{z,w}^{\,r}f\|_{C^j(\Gamma)}
\le C_{r,j,f}T^{-r}.
\]
它使用 \(f\) 到至少 \(j+2r\) 阶及墙的有限高阶导数；常数允许随这些阶增长。
\(q,\bar q,(q/\tau)',(\bar q/\tau)'\) 都在这个固定光滑周期密度类中。
\(\mathcal L^rq\) 不必是一个新的物理源：它只出现在同一线性源积分的准确转移恒等式右边。
没有以它替换原散射问题。

候选第 4 节的绝对核界给，对任意光滑测试密度 \(h\)，
\[
|S_n^\sigma[h]|/N_n\le C\|h\|_\infty A_T.
\]
于是
\[
|S_n^\sigma[f]|/N_n\le C_{r,f}T^{-r}A_T
\quad\text{对每个固定 }r.                                    \tag{E}
\]
固定 \(k>0\)，\(n,b,\delta\) 和大 \(w\) 方向均被一致覆盖。

\(w\) 导数也合法。固定解析坐标求导时，
\(t_w=z-\gamma=O(1)\)、\(t'_w=-\tau=O(1)\)，故
\[
\partial_w A,\partial_w B=O_{C^j}(T^{-2}),\qquad
\partial_w(\mathcal L^rf)=O_{C^j,r,f}(T^{-r-1}).
\]
对准确积分恒等式求导必须保留两个项：
\[
\partial_wS[f]
=\int K_w\mathcal L^rf\,ds+\int K\,\partial_w(\mathcal L^rf)\,ds.
\]
第二项在稿件中已保留。全源 \(K_w\) 的绝对积分界为
\(CN_nT^{-1/2}A_T\)，给
\[
|\partial_wS_n^\sigma[f]|/N_n\le C_{r,f}T^{-r-1/2}A_T.
\]
再把 (E) 和此式用于 (A) 的两密度，得到
\[
|\partial_zS_n^\sigma[f]|/N_n\le C_{r,f}T^{-r}A_T.
\]
这些都是准确积分的导数，不微分 \(T=|w-\bar b|\)、移动 cutoff 或分片近似。
单侧 \(C^1\) 迹由 (A) 支付；固定更高导数可重复同类转移，但没有无限阶统一常数。

**不能由此推出实际源趋零。** \(A_T\) 允许按 \(\mathrm{poly}(T)e^{C\sqrt T}\) 增长。
每个固定 \(T^{-r}\) 都不能控制这一指数包络。
\(\mathcal L:C^{j+2}\to C^j\) 的小系数也不是同一空间中的压缩映射；
不能在固定 \(T\) 上令 \(r\to\infty\)。
选择有用的 \(r(T)\) 需要实际的 \(C_{r,j,f}\) 增长律。

候选、所读 native 接口与现有 CFIE/PDE 接口中，没有证明这张完整
\(C^\infty\) 源壁及原 \(q\) 的统一解析/Gevrey 导数律。
只援引物理流体内部的解析性，不能合法复化整条光滑源壁；
只给每个固定 Sobolev 阶的稳定性，也没有支付常数随阶的控制。
本审读没有假定这类控制，也没有把“没有该证明”说成它在所有实际源上不可能。

## 5. 完整碰撞匹配及 Hankel 误差

候选的几何尺度正确。设
\[
M=\left(\frac{\log T}{8c_k}\right)^2,\quad c_k=4(k+1),\quad
u=Ts,\quad v=T\delta,\quad\beta=(W_b/T)\tau_b.
\]
在 \(|s|\le M/T,\ 0\le\delta\le M/T\)，
\[
t_0=\beta(-u-iv),\qquad
t(s)=t_0(1+e_s),\quad |e_s|\le C|s|.
\]
这是实源 Taylor 公式：曲率误差为
\(O(s^2)/(\delta+|s|)=O(|s|)\)，另一因子相对误差为 \(O(|s|/T)\)。
不存在藏着的 \(1/\delta\)。

在 \(s=0\)，真实 \(\Lambda_b-\log_-(-iv)\) 是同一个有界 \(\log\beta\)；
\(\log T\) 准确消掉，且该差不依赖 \(\delta>0\)。
因此
\[
\Lambda_{\gamma(s)}=L_0+\log(1+e_s)
\]
使用小对数支，连同全部 \(n\) 有效。\(v=0\) 是外侧极限，不能改为任意主支。

内段用准确 \(J/E/\log\) 核。固定次数 Euler 导数仍由
\[
C(1+|t|)^4e^{2k\sqrt{|t|}}(1+|\log|t||)
\]
控制。取大 \(T\) 后 \(|t|\le2M\)，而
\(2k\sqrt{2M}<c_k\sqrt M\)；积分长度及正日志由 \((1+M)^6\) 覆盖。
负日志在 \(0\le v\le M\) 的积分一致有限。
密度误差 \(O(\|f\|_{C^1}M/T)\) 因而给
\[
\text{内段值误差}\le C\|f\|_{C^1}(M/T)A_{\rm in}.
\]
\(K_w=(tK_t)/(w-\bar a)\) 及分母展开给
\[
\text{内段 }w\text{ 导数误差}
\le C\|f\|_{C^1}(M/T^2)A_{\rm in}.
\]
稿件的粗幂足够，不需要给壁或密度解析性。

外段满足 \(|t_a|\ge cM\)，无内段时满足 \(|t_a|\ge cT\delta\)，
且整个源 \(|t_a|\le CT\)。所有远弧保留在积分里。
主根满足 \(|\arg\sqrt{t_a}|\le\pi/2\)，包括负 \(t\) 轴选定的上值。

承重外部结果已定向重读 [Nemes 1606.07961v2](https://arxiv.org/abs/1606.07961v2)：
Theorem 1.5、其证明、Appendix A (A.1)–(A.2)、Proposition B.1 及证明。
取展开阶 \(N=1\)，\(\nu=0,1\) 均满足 \(|\nu|<3/2\)；
两个 Hankel-to-\(K\) 旋转把参数放在 \(|\arg\zeta|\le\pi\)。
B.1 在这个闭扇区给有限的固定阶 terminant 界，**不是只使用在负轴发散的 cosecant 界**。
其旋转积分证明也直接给出这一点。因此
\[
H_\nu^{(1,2)}(ku)
=\left(\frac2{\pi ku}\right)^{1/2}
e^{\pm i(ku-\pi\nu/2-\pi/4)}(1+O_k(|u|^{-1}))
\]
对 \(|\arg u|\le\pi/2\) 相对于各自指数成立，连衰减项也保留。
只用 B.1 即可，无须借本稿未使用的更大扇区结论。

导数用准确 \(H_0'=-H_1\)，不微分余项符号。
其主项确为
\[
d_\pm=\frac{\pm iku}{2(w-\bar a)}\psi_\pm.
\]
代数前因子导数和首个被略 Hankel 系数都落在
\(CT^{-1}|t|^{-1/4}e^{k|\Im\sqrt t|}\) 内。
得到逐源点的两个外段误差，归一化后分别为
\[
C|t|^{-3/4}e^{k|\Im\sqrt t|},\qquad
CT^{-1}|t|^{-1/4}e^{k|\Im\sqrt t|}.
\]
与内段合并，正好给稿件 (17)–(19) 的
\[
S[f]/N_n=I[f]+O_f(\varepsilon_TA_T),\quad
S_w[f]/N_n=J[f]+O_f(T^{-1}A_T),
\]
\[
|I[f]|\le C_fA_T,\quad |J[f]|\le C_fT^{-1/2}A_T,
\quad S_z[f]/N_n=I[(f/\tau)']-J[(\bar\tau/\tau)f]
+O_f(\varepsilon_TA_T).
\]
\(\varepsilon_T\le C/\log T\) 且在整个固定 collar 上
\(T^{-1/2}\le C\varepsilon_T\)。全整数、全方向及外侧碰撞均有覆盖。

## 6. 秩式、非循环性与确切失败尺度

设 \(F_+=P_n-p,F_-=M_n-p^{-1}\)，\(\lambda,\eta\) 保持原定义。
直接展开得到
\[
\mathcal D_n=P_zM_w-P_wM_z
+\eta(p^{-1}P_z+pM_z)-\lambda(pM_w+p^{-1}P_w).
\]
两项 plane-plane 行列式确实相消。候选没有除 \(q\)、\(H\) 或源变换。

先用上节界估计 ambient 行列式，再在共同零处使用两条独立等式，
得到
\[
\mathcal D_n/N_n^2
=\eta\mathcal C_n+O(\varepsilon_TA_T^2),\qquad
\mathcal C_n=I_-G_++I_+G_-.
\]
这里 \(G_\pm=I^\pm[(f_\pm/\tau)']\)，\(f_+=q,f_-=\bar q\)。
特别是 \(P_wM_z\) 等全源导数项只在已证明的误差尺度里，
没有当作准确零删除。

在原非恒定共同分量上 \(\mathcal D_n=0\) 的使用**不循环**。
如果某点 ambient Jacobian 可逆，原两方程在其邻域的共同零只有该点。
正规化一个小开邻域的像于是恒定，恒等定理与 native62 的非恒定性矛盾。
不需要正规化在该点浸入，所以 ramification 也包含在内。
到达边界时，仅用准确 \(P,M\) 的单侧 \(C^1\) 迹取极限。
分片 Hankel 近似可能在人工 cut 上换标；不要求 \(I,G\) 跨该 cut 连续。
在边界直接使用已经证明的逐点误差和准确行列式迹即可。

决定失败尺度的推导则完全不使用共同分量、平面方程或 \(\mathcal D_n=0\)：
由 (E) 和行误差，对四个固定密度都有
\[
|I_n^\sigma[f]|\le C_{r,f}(T^{-r}+\varepsilon_T)A_T.
\]
所以在**整个 ambient 外侧 collar**上
\[
|\mathcal C_n|\le C_r(T^{-r}+\varepsilon_T)^2A_T^2
=O(\varepsilon_T^2A_T^2)                                    \tag{F}
\]
（例如固定 \(r=2\)）。这已经小于原
\(O(\varepsilon_TA_T^2)\) 秩误差。故不能拿该“首项”给相反严格不等式，
排除实际到达。利用较小准确行重算误差可以缩小误差尺度，
却不会自动留下非零相对主项。

全层多项式也无漏项：
\[
I_n^\sigma[f]=a_n\mathcal S_\sigma[f]-\frac{ib_n}{2}\mathcal B[f].
\]
相乘即给原 (31) 的 \(a_n^2C_0+a_nb_nC_1+b_n^2C_2\)；
\(C_2\) 的符号为 \((-i/2)^2=-1/4\)，两个 \(n\to\pm\infty\) 极限都保留。
共轭密度在独立复坐标中不是模平方，不能制造正号。

碰撞自项的密度系数准确为
\[
q(\bar q/\tau)'+\bar q(q/\tau)'
=\frac{(|q|^2)'}{\tau}-\frac{2|q|^2\tau'}{\tau^2}.
\]
实际相位导数相消。直弧、常模变相位的光滑 jet 仅是这一局部推论的反检验；
作者没有声称它实现了整个原物理源。即便另一处曲率使这个局部系数非零，
完整 collision/outer、outer/outer 项仍可补偿它，(F) 正是完整补偿的控制。

这里可以停止的，是**继续堆固定阶绝对包络的非零秩方案**。
若某个改进近似只有固定阶绝对误差 \(a(T)A_T\)，而准确行由 (E)
比该尺度更小，那么近似行仍被自己的误差支配。
先转移有限次再展开，只把这一关系整体乘以更多 \(T^{-1}\)。
这没有证明所有相对渐近、最优截断或实际源方法失败。

## 7. 原测度消费者及可测性

原盘上的
\[
Q=1+R-2\log\rho,\qquad\Re Q>1
\]
保持不变。对 \(0<\theta<1\)，
\(\cos(\pi\theta/2)|Q|^\theta\le\Re Q^\theta\)。
原圆周均值和 Fatou 给稿件 (43)，不需要重选盘或已有半矩。
有限参考辐角给 \(|n|\le C(1+|\Im r|)\)。
因而假如另行截断 \(|n|\le T^a\)，其补集只能由这个输入得到
\(O(T^{-a\theta})\)。半矩 dyadic 权为 \(\sqrt T\)，须有
\(a\theta>1/2\) 才由此保证可和；\(a=1/8\) 不够。
本候选覆盖全 \(n\)，所以没有暗丢这一补集。

取 \(T_j=2^j\)。事件
\(\log|1+r-2\log\rho|>\epsilon\sqrt{T_j}\) 的原质量为
\(O(e^{-\theta\epsilon\sqrt{T_j}})\)，与 \(\sqrt{T_j}\) 相乘仍可和。
其余原 Mixed_z 壳 \(C_j\) 上，由两行完整源增长界确有
\[
|\Re(\eta c)|\le C_\epsilon\sqrt{T_j}.
\]
这是端点位置限制，不是 \(\mu(C_j)\) 的衰减界；
有限端点几乎处处存在也不限制这些端点组成的联合尾部。

若 Borel \(E_j\subset\Gamma\) 包含 \(C_j\) 的全部源坐标，native62 准确给
\[
\mu(C_j)\le\mu\{b\in E_j\}\le\omega_G^{x_0}(E_j).
\]
故 \(\sum_j\sqrt{T_j}\,\omega_G^{x_0}(E_j)<\infty\) 是正确消费者。
两个测度并没有被等同；仅用 native62 的单向边缘支配。

稿件要求“Borel 或 Borel 上包络”是必要且足够的表述。
实际端点投影不能因为“来自零集”就自动叫 Borel。
若仅需一个可测上包络，可在有限参考图中取紧子图及闭有界 \(c\)-壳，
对每个整数 \(n\) 用准确单侧连续的两行零方程定义闭集。
其紧投影是紧的；对紧穷竭、图及 \(n\) 作可数并，得到 Borel 上包络，
包含全部实际到达而不要求辨识其属于 \(S\) 的细分支。
这支付的只是可测性，**不支付质量或可和性**。

由于 (F) 对全部 ambient 源点成立，仅靠现有粗系数检验不会给比整壁更小的排除集。
完整两行的准确零集可能更小，但本候选未估计它在原 \(\mu\) 下的权重。
固定 \(b\) 的离散 \(c\)-零点、目标平面窄角或绝对 Cartan 包络都不能替代这一步。

[原返回能量审计](original_return_energy_two_row_audit.md) 已核对：
零损失使端点半矩、原盘相应 Hardy 条件和正 Green 能量等价，
而可支付的有界逆坐标能量与目标相差 \(|B_w|^{-4}\) 权重。
本次 (E) 没有控制这个权重，也没有给两行导数比的相对下界。
不重做这些恒等式；旧共同奇异原子反例仍不能反驳已经零损失后的目标。
反射面沿 native62 原 \(\mu\) 的反射处理，没有另一份概率法则。

## 8. 审读裁决、进展等级与后续边界

| 审查对象 | 裁决及准确影响 |
|---|---|
| 最终稿相对 GM 发布版 | 只有准确对数定义澄清；hash 和完整差分已核，不存在藏着的改证明版本。 |
| 全整数核、实际日志、主支割 | 未识别缺口。真实 \(n\)、源相关 \(m_a\) 和两个无穷系数极限均保留。 |
| 完整闭壁转移及碰撞单侧极限 | 未识别缺口。第 3 节补写可直接复核的端点 concomitant；没有额外源项可供新秩机制使用。 |
| 内外匹配、Hankel 边界扇区、\(w/z\) 导数 | 未识别缺口。引用的闭扇区界适用；未非法微分移动 cutoff 或未知误差。 |
| 固定阶绝对包络非零秩消费者 | 实质失败；(F) 在 ambient 域已成立，不是循环利用待证排除。 |
| 原 \(\mu\) 半矩、返回能量、零 Mixed 或唯一性 | 全部仍未由本候选支付。没有反例，也没有不可能性定理。 |

没有需要改变最终稿结论的数学修补。
若主代理以后决定让工人提交这一完整局部结果，宜把第 3 节的碰撞端点核查、
第 4 节的参数依赖密度求导和第 6 节“不对分片近似取边界连续性”
写进证明，降低误读风险。这是证明细节建议，不是本助手发起 gate 或新增任务。

按 [真实数学进展评估技能](/home/ddd/src/Pharos/agents/skills/main/math/assessing-genuine-mathematical-progress/SKILL.md)，
就本轮 U1 方法理解可评 **modest but real progress / 有限但真实的进展，ADVICE 等级**：
相比前序只知道完整源相消未控，本轮找到了准确的闭壁微分转移，
支付全层及碰撞的技术覆盖，并确定这个候选首项为何落入误差。
它减少的是对一个具体方案的误判，没有把剩余原半矩困难化为较简单的可解引理。
本轮没有新接受事实，不能把这一等级说成已验证的原目标推进；
native62/45/f783 是既有前提，不能重复记功。

最多一个新探针的要求在这里落实为 **0 个**：
没有漏项可转作新的实际相对秩，也没有原源导数增长律、相对残差或原测度可和界。
重开这一有限阶方案至少需要一个真正新增的实际源输入，并明确其原 \(\mu\) 消费者。
这一条件是审读建议，不是宣布 M 路线死亡、改变路线分配或请求额外 actor。

[旧有限坐标筛查](paired_source_finite_coordinate_ends.md) 的相对源残差缺口、
[窄角测度筛查](mixed_end_antistokes_harmonic_measure_screen.md) 的原进入/回返缺口、
[复观察支撑筛查](complex_observation_source_support_audit.md) 的实际源选择缺口都保留。
C093–C095 的一般局部输入逆、同平面真实远材料照射与完整反馈仍为
[高可信历史基线](c093_c095_positive_interfaces.md)，不能删全源或把三维结论移为二维事实。
[平面 R001–R017 的已审正项](planar_positive_history_coverage.md) 没有被这次失败抹去。
本任务不重做 C2 的连通反射片/连接臂证明，也不介入 U2 匹配根或 U3 角点延拓。

## 9. 阅读与执行账本

| 来源 | 本轮实际范围 |
|---|---|
| 指定任务、项目根 PROBLEM、OPERATOR、当前 GUIDANCE | 已读；helper home 无独立 PROBLEM，采用同项目根文件。现行 3C+3U、同 home、无额外 actor 的边界不变。 |
| 主候选、自然报告、GM 19d6f607a85efd8f | 主候选全文；报告前文及完整嵌入正文由逐字节绑定覆盖；GM 完整 proof 提取和差分核对，见第 1 节。 |
| 原生事实 | 第 1 节列明的完整陈述或准确部分及承重证明段；不声称重验原生全部历史依赖。 |
| M62_transition_halfmoment_failure.md | 第 4 节原壳、Q 补集及窄带，其他部分通过既有完整返回审读衔接；不声称本轮重读整个旧候选。 |
| original_return_energy_two_row_audit.md | 第 1–2 节和第 7–8 节，准确采用零损失范围更新及逆四次权重定位；不再独立推导返回式。 |
| paired_source_finite_coordinate_ends.md | 全文；保留解析小弧、碰撞尺度、native45 准确域、原测度及旧零探针边界。 |
| mixed_end_antistokes_harmonic_measure_screen.md | 定向第 95–220 行，含原路径/返回权重、direct-tract 前件及裁决；批量输出截断的其余文字不算全文重读。 |
| complex_observation_source_support_audit.md | 第 1–56、147–193 行，完整源支撑接口与第一未付箭头；未重新读其五篇 primary。 |
| c093_c095_positive_interfaces.md；planar_positive_history_coverage.md | 已有机制图的正面接口/范围段；沿用其原件审查与版本绑定，不新做三维或平面全库审查。 |
| ROUTES 与 GM | M 条目及当前相关历史/状态；GM 定向检索本轮 plan、whole proof、release、前一轮半矩失败记录。未改主记录或 GM。 |
| Nemes v2 | 本地文本的 Theorem 1.5、(1.26) 证明、Appendix A、B.1 陈述及完整证明；在线 arXiv 版本页。没有声称重读全篇或做穷尽勘误检索。 |
| DLMF | 在线 10.8.2 的定义系数、10.17 Hankel 渐近扇区对照；承重误差界以 Nemes 的明确版本为准。 |

Nemes 本地 PDF SHA-256：
a905ed2e7828d8d5be4005844705db93f3ed22d564ff5a64c8734f0762b5f8a2。
对应文本：
7144c2f1e66b6b6f0cf244899dd9fde46195f9e5c32e60e96fc8e1aa63aed082。
返回能量审读读取时 SHA-256：
59ee72045c701c8bc9febbcb81e55856f116a402edcf9e9f98a708c9d0e49646。

本轮的 GM 原发布正文、报告嵌入正文及所读 native62/45 快照保存在
[本 home 读取目录](../../subagents/sub2/reading_inputs/full_closed_source_audit/)。
快照仅便于来源核查，不代替 fact graph。

没有数学计算、额外 actor、工人派工、fact_submit、GM 写入、Goal/账号/模型变更或对外发布。
只写本审读报告及本 home 的读取快照；主候选、原报告及主记录均未修改。
