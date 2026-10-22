2026-10-21 · sub56 · ADVICE_ONLY · execution_backend: PHAROS

以下新推理均未验证。固定原 \(k_0,d\)、完整 CB 对、FF4、全 \(E\) 及全部 badspace；未启动 actor、提交事实、运行数学计算、读取私有记忆或修改共享控制。stage11n 的条件判据仍是 AUTHOR_UNVERIFIED，本文不申请替它 gate。

**结论。** 本轮推导得到实际负侧本征通道的有限秩 resolvent 表示。更具体的新输入是：完整层势给出的内外两球估计，可能直接支付原子角源的正则化滤波收敛，允许 \(L^2/H^{-1}\) 发散。它仍不足以证明 Q：真实通道选择和经过 resolvent 放大的源系数／频率误差尚未受控。下面只给一个可交 worker 独立核验的完整命题。

**边界消元与角谱方程。** 沿用 fact `2abf707933a28273` 的 \(J\) 内积与真正相对修正：
\[
 C_k=T_kB_{c,k}T_k^*,\quad R_k=I+ic_kC_k,\quad
 \mathcal Q_k=\Re B_{c,k},\quad A_k=\Re C_k=T_k\mathcal Q_kT_k^*.
\]
不能把 bare \(B_k\) 当自伴正算子。取 \(0<\eta<1\)，令 \(P=1_{(-\infty,\eta)}(\mathcal Q_{k_0})\)、\(N=I-P\)。完整负、零及小正模都在有限空间 \(PX\)。由实际外域解的参数连续性，近 \(k_0\) 在 \(NX\) 上有
\(\Re(NB_{c,k}N)\ge\eta I/2\)，故其补块可逆，边界 Schur 算子是
\[
 PB_{c,k}P-PB_{c,k}N(NB_{c,k}N)^{-1}NB_{c,k}P.
\]
它重建边界核。可是实际本征源 \(q=T_k^*v\) 满足
\[
 (T_k^*T_k)B_{c,k}q=\rho q,
 \qquad \rho=(\lambda-1)/(ic_k),
\]
并非 \(B_{c,k}q=\rho q\)。左侧是紧算子；在无限维补空间、\(\rho=0\) 处没有有界逆。即使另证边界逆有有限秩极点，也没有得到角变量上的有限维孤立谱簇。[GH08、DSS21]

**真实负侧滤波。** 无需假设原补空间之外也正定：固定
\[
 W=P(\eta I-\mathcal Q_{k_0})P,\qquad D_k=\mathcal Q_k+W\ge\eta I/2,
 \qquad M_k=T_kD_kT_k^*.
\]
这是实际算子的正补全，\(A_k=M_k-T_kWT_k^*\)，没有删掉 \(W\)。若真正的 \(R_k\) 本征向量 \(v\) 对应 \(\lambda=e^{i\vartheta}\to1\)，且
\(\mu=\sin\vartheta/c_k=-\varepsilon<0\)，则精确有
\[
 v=(M_k+\varepsilon I)^{-1}T_kWq. \tag{1}
\]
写 \(Z_k=T_kW^{1/2}\)、\(b=W^{1/2}q\in PX\)，还须满足
\[
 [I_{PX}-Z_k^*(M_k+\varepsilon I)^{-1}Z_k]b=0. \tag{2}
\]
因此有限维源系数不能任取。式 (2) 首先描述 \(A_k\) 的负谱；使用它时仍须筛出真正趋向 \(R=1\) 的通道，不能混入趋向 \(R=-1\) 的相位。\(\operatorname{rank}P\) 也未被识别成 \(m=\dim E\)。

**唯一 worker 候选命题：实际正补全的原子源滤波估计。** 对上述固定完整对与 \(D_k\)，存在以 \(k_0\) 为内点的紧区间 \(I\Subset(0,\infty)\)。对每个固定
\(\alpha=a\delta_d+b\delta_{-d}+h\)、\(h\in C^\infty(\mathbb S^2)\)，令
\[
 f_{\varepsilon,k}=(M_k+\varepsilon I)^{-1}T_kD_kT_k^*\alpha,
 \qquad L_\varepsilon={\log(1/\varepsilon)\over\log\log(1/\varepsilon)}.
\]
候选断言：对每个固定 \(s>1\)，存在与 \(k\in I\)、充分小的 \(\varepsilon>0\) 无关的常数，使
\[
 \|f_{\varepsilon,k}\|_2\le C L_\varepsilon,\qquad
 \|T_k^*(f_{\varepsilon,k}-\alpha)\|_J
       \le C\sqrt\varepsilon L_\varepsilon,\qquad
 \|f_{\varepsilon,k}-\alpha\|_{H^{-s}}
       \le C_s L_\varepsilon^{1-s}. \tag{3}
\]
在 \(k=k_0\)，右端输入只是给定的 \(q_\alpha=T_{k_0}^*\alpha\)。命题不要求兼容性，不声称 \(f_{\varepsilon,k}\) 是本征向量，也不把它替换成至多 \(m\) 个本征向量。

新估计的具体来源如下。选实际域中的球 \(B_r(x_*)\Subset D_+\)，及包住完整 \(D_+\) 的球 \(B_R(x_*)\)。incoming Green 拼接给出
\(\mathscr S_k^{\rm in}T_k^*\beta=H_k\beta\) 于 \(D_+\)；它使用完整 incoming 总 conormal，不逆实频单层。配合 2ab 的截止体源表示 \(T_k^*=W_{\rm cut,k}^*H_{R,0,k}\)，得到局部一致的
\[
 \|H_k\beta\|_{L^2(B_r)}\le C\|T_k^*\beta\|_J
       \le C'\|H_k\beta\|_{L^2(B_R)}. \tag{4}
\]
这才是新的承重估计；两边半径不同，未假设某个全局有限阶 Sobolev 逆界。中心平移只在估计中乘 \(e^{ik\theta\cdot x_*}\)，不改变原物理入射。

核验 (3) 的具体证明路径：球谐展开的径向平方权为
\(16\pi^2\int_0^a j_\ell(k\rho)^2\rho^2d\rho\)，一致具有
\(\exp[-2\ell\log(\ell+1)+O(\ell+1)]\) 上下界。由 \(j_\ell(t)=t^\ell/(2\ell+1)!!\,[1+O(1/\ell)]\) 的有界 \(t\) 展开可直接核验。目标的前 \(N\) 次投影范数是 \(O(N)\)，大球中的尾是 \(\exp[-N\log N+O(N)]\)。取 \(N=\lceil L_\varepsilon\rceil\)，代入 \(f\) 所最小化的
\[
 \|D_k^{1/2}T_k^*(g-\alpha)\|_J^2+\varepsilon\|g\|_2^2
\]
即得 (3) 前两界。再用小球控制误差的前 \(\lfloor N/4\rfloor\) 次，余尾由 \(N^{-s}\|f\|_2\) 及原子的 \(O(N^{1-s})\) 尾控制，得第三界。这是全角尾估计，不是有限角样本或新模型实例。需 worker 核清 incoming 拼接、参数一致性与这组 Bessel 界后，才可成为事实。

**尚未支付的实际项。** 若兼容目标满足 \(R_{k_0}\alpha=\alpha\)，平滑核恒等式与 \(T\) 的单射性给出 \(\mathcal Q_{k_0}q_\alpha=0\)，故 \(D_{k_0}q_\alpha=Wq_\alpha\)。对 (1) 中任意归一化后的真实本征向量，准确误差是
\[
 v-f_{\varepsilon,k}
  =(M_k+\varepsilon I)^{-1}T_kr_k,\qquad
 r_k=Wq-D_kT_k^*\alpha. \tag{5}
\]
正补全仅自动给出
\[
 \|(M_k+\varepsilon I)^{-1}T_k\|_{X\to L^2}
 \le {\|D_k^{-1/2}\|\over2\sqrt\varepsilon},
\]
来自 \(\sup_{t\ge0}\sqrt t/(t+\varepsilon)=1/(2\sqrt\varepsilon)\)。若 (3) 被核验，则
\[
 \|v-\alpha\|_{H^{-s}}
 \le C_sL_\varepsilon^{1-s}
   +{C\over\sqrt\varepsilon}
       (\|q-q_\alpha\|_J+|k-k_0|). \tag{6}
\]
频率项来自实际层核及 combined-field 逆的局部 \(C^1\) 依赖。仅有 \(q\to q_\alpha\) 不支付 (5)；(6) 所示 \(o(\sqrt\varepsilon)\) 是充分速率，未称必要，多通道抵消不能删除。正侧 \(\mu>0\) 则出现 \(M_k-\mu I\)，可撞上正紧谱，不能使用上述稳定滤波。真实近 1 通道的存在、数目 \(\le m\)、以及 (5) 的控制仍开放。

80586/R019 的 \(\delta+\)smooth 与带完整时间反演修正的伙伴均保留；(3) 也包含纯 \(\delta_d\)。没有推出 \(h/t\in K_0\)、原子秩一或端点光滑性。建议仅把 (3)–(4) 作为新具体输入核验，不能把其成功记为 Q 成立。

**所读范围与原始来源（另计篇幅）。**

- 完整读取 `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、本次两个 launch/history `START_HERE.md`；读取 `OPERATOR.md` 的当前授权与偏好，未执行旧阶段指令。
- 完整读取 `workers/stage11n/results/launch-20261021/RELATIVE_SPECTRAL_ENDPOINT/{SOURCE_SCOPE,STATEMENT,PROOF,RESULT}.md`。LP14、ACH19 的既有阅读边界依作者 source scope 登记，本轮没有把它们重新用作指定角恢复。
- 原生 `fact_get(with_proof=true)` 完整读取 `2abf707933a28273` 的陈述、证明、来源寄存及 analytic addendum，以及 `80586ba8c9e84cbe` 的完整陈述和证明。上述推导不是它们已接受陈述的扩张。查读公开 `R019_CERTIFICATE_SCOPE_AFTER_GATE.md` 仅作历史范围定位；未声称本轮重审完整 R019 或其有限证书。
- **GH08**：Griesemer–Hasler, *On the smooth Feshbach–Schur map*, JFA 254 (2008), 2329–2335，[作者托管出版原文](https://pnp.mathematik.uni-stuttgart.de/iadm/Griesemer/GriHas.pdf)。全文读，尤其 §2 的补空间可逆假设、Theorem 1、Lemma 2 及证明。给核同构和逆的重建公式，不给趋近紧谱端点时的一致 Sobolev 界。保存为 `literature/papers/Griesemer_Hasler_2008_Feshbach_Schur_published.{pdf,txt}`。
- **DSS21**：Dusson–Sigal–Stamm, *The Feshbach-Schur map and perturbation theory*, [arXiv:2105.02058v1](https://arxiv.org/abs/2105.02058v1)。读 §1、Theorem 1.1–1.2、Corollary 1.3，以及 Lemma 2.1 的完整证明。其定量扰动估计使用正的孤立谱隙；角紧算子的零端点不满足该假设。Theorem 1.2 的证明原文转引他处，本轮未冒称读到被引书证。保存对应 `.pdf/.txt`。
- **HM17/18**：Hofmann–Mathé, *Tikhonov regularization with oversmoothing penalty for non-linear ill-posed problems in Hilbert scales*, [arXiv:1705.03289v2](https://arxiv.org/abs/1705.03289v2)，出版 DOI `10.1088/1361-6420/aa9b59`。读 §§1–3 的假设、主定理和证明，重点 Proposition 2 的滤波式、Lemma 3 的比较论证，另读 §4。允许罚范数发散，但其两侧 Hilbert-scale link 及参数选择必须证明，不能只从 \(q=T^*\alpha\) 导入。本文借鉴光滑比较元方法，自行提出两球估计；未调用其主定理。保存对应 `.pdf/.txt`。
- **NPT05**：Nair–Pereverzev–Tautenhahn, *Regularization in Hilbert scales under general smoothing conditions*, Inverse Problems 21 (2005), 1851–1869，[作者托管出版原文](https://home.iitm.ac.in/mtnair/npt-ip5_6_003.pdf)，DOI `10.1088/0266-5611/21/6/003`。读 §§1–2 的 A1/A2，§3.1–3.2 的正规化定义、A3 与 Theorem 3.6 证明，§4.1 的 A5、Propositions 4.1–4.2、Theorem 4.3 完整证明。其无限平滑理论仍需指定尺度的 link；高阶情形需 A5 双侧界。两球的不同权未冒称满足同一个 A5。保存 `literature/papers/Nair_Pereverzev_Tautenhahn_2005_published.{pdf,txt}`。
- Matlas 查询 Feshbach 端点与 oversmoothing；后者定位 HM，前者未给可直接引用的目标结果，继而查作者原文。arXiv 页当前分别列 GH/DSS 的 v1、HM 的 v2；定向勘误查询未定位额外修订，不作穷尽声明。Mair 1994 只获取出版摘要，未取得正文，未据其标题或摘要导入定理。所有新文献只作机制来源，无新 fact。
