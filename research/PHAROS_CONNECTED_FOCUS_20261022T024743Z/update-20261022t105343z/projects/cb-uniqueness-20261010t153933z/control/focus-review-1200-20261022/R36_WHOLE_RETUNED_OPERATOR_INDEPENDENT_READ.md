# R36 全部真实同步调谐算子候选独立阅读

execution_backend: PHAROS  
reader: sub63  
date: 2026-10-22 UTC（Asia/Hong_Kong 同日）  
status: **WHOLE_OBJECT_NO_IDENTIFIED_SUBSTANTIVE_GAP_ADVICE_ONLY**  
source: GM proof_attempt **aaf41e13aec2cb9c**，当前原生 status=unverified，fact_id=null。  
assignment: tasks/focus-review-1200-20261022/HELPER_R36_WHOLE_RETUNED_OPERATOR_READ.md。  
natural report: worker_report/stage11r2b/20261022T101720Z.md，全文已读。

## 整体意见

我全文阅读了冻结的 S、P（包括整个 Appendix F）、RESULT、SOURCE_READINGS 和 SELF_AUDIT，并重新取回完整原生记录，逐字绑定全部 evidence 与当前五份正文。对这个**整体**所声明的真实同步调谐响应、固定有限设计下的 h 一致预算、实际序列与成本，以及纯符号响应的矩条件边界，未识别出实质缺口。本意见只是独立阅读 ADVICE，不是原生审核结论，也不把未被挑出问题的片段赋予接受状态。

剩余正张量矩问题是候选明确留在结论以外的接口；不能把这个开放接口称为候选内部漏证，也不能因响应公式成立就认为接口已经解决。尤其不能从此把 R35 的前向预算直接装到未调谐 N37 的纯符号方向上。

需校正一项历史状态：Appendix F 所复制的 R35 已原生接受为 **edd0edcc980e8fcc**。本次 fresh fact_get 的整个证明与该附录仅差两个末尾 LF；不是另一个版本。R36 正文、RESULT、SELF_AUDIT 和自然报告仍写 R35 unaccepted，属于保留的历史文字。R35 的实际信用保留；R36 新的核估计、张量矩、混合项处理及全部联合结论仍是这一个未接受候选。本次没有改写作者稿。

## 真实算子及物理对象

全文使用的是同一 accepted0344 最终有限设计、同一小正 h、同一实际六实根 u_h 的对象：
\[
 \mathcal R_h(K)=\frac i4 E_h\!\left[
    \frac{\operatorname{div}_\Gamma(KJ_h)}{\overline q_h}\right]
 -\frac14 V_hL_h^{-1}H_h(K),
\]
\[
 H_h(K)_{ij}=\operatorname{Re}\int_{\Gamma_C}K:B_{h,ij}\,dS,\qquad
 B_{h,ij}=|q_h|^2\nabla\!\left(\frac{\kappa_{h,i}}{|q_h|}\right)
 \odot\nabla\!\left(\frac{\kappa_{h,j}}{|q_h|}\right)
 -\kappa_{h,i}\kappa_{h,j}\nabla\theta_h\otimes\nabla\theta_h .
\]

这里三个 \(\kappa_{h,j}\) 都是**完整带矩源 lift** 的实际法导；\(L_h=D_u\operatorname{Re}Z_h\) 作用于六个实控制，\(V_hv=-E_h[q_h\tau_h(v)]\) 是原单位平面波的真实调谐响应。\(d\theta_h=\operatorname{Im}(dq_h/q_h)\) 是环带上的单值一形式，不要求全局单值实角度。张量积和 lift 配对是双线性的；只在定义 \(H_h\) 时取实部。使用实际曲面度量及物理面积，没有平面坐标面积替换。

P§1、§4 和 Appendix F§6、§8 保留完整
\[
 Z=t_h^2A_m-ikF^*F,\quad b=4\pi F(-d),\quad Z\alpha=b,\quad
 U=v+w\alpha,\quad \alpha=t_h^{-1}c .
\]
全部第三列、全部余空间、真实背景、receiver、原载荷以及 Gram 的交叉项仍在；lift 与背景的体源在总场中恰好抵消。没有把六控制当成六个可任意指定的复振幅。

## h 一致局部核及同一个 Y

核实范围为新 P§1–3，特别是 P(2.1)–(2.10)、(3.1)–(3.2)，及整个 Appendix F。

1. **实际法导和共同坐标。** be009/0344 的完整开口迹测度、总变差界、同根质量极限及背景迹直接进入固定 housing 的分离 Poisson 核。对固定暴露片的任意指定有限阶 x 导数，仍是同一个分离核估计。因此 \(\kappa_j/t_h\) 和 \(q_h\) 的 \(C^m\) 界、\(q_h\to q_{\rm ext}\) 的 \(C^m\) 收敛有实际输入；并非由远场小误差推出。0344 的雅可比下界遂给共同 q 值域和受控逆坐标。固定物理 r 的面积零均值在这些坐标中保留。

2. **完整 aperture lifting。** 支持在暴露片的 \(g\) 先取 \(e_0=E_Cg\)，向内零延拓。它在每个实际开口界面的迹为零，故是所需 \(H^1\) 函数，且三个矩都为零。P(2.1) 的符号与流体内法向 \(-\nu_C\) 一致。解完整零矩余空间中的 \(v_g\)，再加全三列项，得到
   \[
   E_hg=e_0+v_g+wZ^{-1}\beta_g .
   \]
   对任意零物理壁测试函数拆成全余空间和三个 lift 坐标，该等式满足完整弱方程。这里没有只解开口首模或忽略 sourced lift。

3. **两种小因子和归一化回流。** 固定 \(\Gamma_C\) 上 \(H^1\to L^4\) 迹及面积 \(O(h^2)\)，确实给
   \(\|F_x\|\le C h^{3/2}\)、\(\|v_x\|_{H^1}\le C h^{3/2}\)、
   \(\|\operatorname{Tr}_{A_h}v_x\|_{L^1}\le Ch^3\)。
   同时 \(\beta_x=t_h b_x\)，而 \(b_x\) 的各指定有限阶输入导数由完整 \(\mu_{h,j}\) 控制。于是
   \[
   T_h(x)=v_x|_Y+(w/t_h)|_Y M_h^{-1}b_x,\qquad
   S_h(y,x)=\partial_{\nu_y}v_x(y)
       +(\kappa_h(y)/t_h)^TM_h^{-1}b_x .
   \]
   正是这些实际公式支付局部平滑修正的 h 一致界；没有把未经加权的全共振逆说成一致有界。

4. **同一个观察域。** \(Y\) 始终是原 \(O_\eta\) 上的 sup 加完整实球 FF4 的 max 范数。基线 be009 的固定复杂邻域 Poisson 核、上述 aperture lifting 和 Appendix F§4 的固定辅助评价面 \(C_a\) 分别支付所需观察估计。该辅助面在已有复距离裕量内选定，不是缩小 Y 或加入另一个物理障碍。所有角度由完整远场核同时控制。新 P§6 明确使用这些 Y 值输入核作 N37 的测试，未声称 N37 自己选的 X 复管自动包含这里的 \(O_\eta\)。

5. **精确三列约束修正。** 对 sourced lift 的 Green 恒等式确实给
   \[
   Z\,l(E_hg)=\int_{\Gamma_h}\kappa_h g\,dS,\qquad
   \Lambda_h^cg=\Lambda_hg-\kappa_h^TZ^{-1}
                    \int_{\Gamma_h}\kappa_hg\,dS .
   \]
   局部修正核等于
   \((\kappa_h(y)/t_h)^TM_h^{-1}(\kappa_h(x)/t_h)\)。
   这不是把 constrained DtN 当成普通 DtN；该完整三列反馈的局部各阶界已支付。

6. **前向预算与新 product 后果。** Appendix F 的两侧 Schur 恒等式、两个局部 \(t_h\) 因子、完整余空间逆、真实接收器和载荷构成同一 \((f,s)\) product 球，其中 \(u=u_h+t_h^2s\)。R36 P§3 在这个球上缩小固定半径，使归一化 \(M_h\) 的复矩阵扰动落入 Neumann 裕量，才取得所需混合导数。局部固定壁估计再给 \(t_h^2\partial_\nu V_h\) 的各指定有限阶界。因此后文只使用有预算的 \(t_h^2V_h\)，不要求原始 \(V_h\) 一致有界。

这些步骤足以支持本候选使用的局部完整符号、辐射平滑部分和全 Y 测试族；没有发现把固定体 N37 常数直接推广到退化全壁的跳步。局部振荡配对的两个输入都在固定保护片，所需分离核与符号估计也在该片；不需要一项未证明的退化全壁高阶 DtN 范数。

## 两阶真实调谐、补偿与张量系数

新 P§4–6 的链式求导是完整的。第一控制速度
\[
 \eta=-L_h^{-1}\operatorname{Re}Z_f[a],\qquad
 W=U_f[a]+V_h\eta
\]
进入实际实补偿
\[
 g=H_{\rm geom}a^2-2a\,\operatorname{Re}\big((\partial_\nu W)/q_h\big).
\]
沿 \(f(\sigma)=\sigma a+\sigma^2g/2\)，第二控制加速度和场为
\[
 \zeta=-L_h^{-1}\operatorname{Re}
   \{Z_f[g]+Z_{ff}[a,a]+2Z_{fu}[a,\eta]+Z_{uu}[\eta,\eta]\},
\]
\[
 Q=U_f[g]+U_{ff}[a,a]+2U_{fu}[a,\eta]+U_{uu}[\eta,\eta]+V_h\zeta .
\]
其中 \(Du_h[g]\)、两项混合导数及真实调谐壁的几何效果均未删除。环境映射支持分离只令相应 coefficient-form 混合偏导消失，不令 Schur/field 混合偏导消失。

P(5.1) 的 \(+\int a\kappa_i\kappa_j\) 与材料外法向一致。P(5.2) 使用 \(-E_h^c[\kappa_j a]\)；由上面的源恒等式可核对它保留 lift 的矩源导数。法导运输与面积导数给 P(5.3) 中的单个曲率项；与 \(g_0\) 合并后曲率项相消，得到 P(5.4) 的完整二次型。

对 P(5.5)–(5.9) 的核和系数核查如下：

- 双线性对称化后的核乘子在对角线的值及一阶导数均为零，其二阶对角导数正是 \(2B_{h,ij}\)。
- 采用 \(D=-i\partial\) 和材料法向主符号 \(-|\xi|_g\)，二阶核差产生的负号与该符号的负号相消，得到
  \[
  \sigma_{-1}(T_{ij})
   =|\xi|_g^{-1}B_{h,ij}:(I-\widehat\xi\otimes\widehat\xi).
  \]
  物理面积密度未被当成常数；对角零值/一阶消失也使低阶密度影响不改变这个主项。
- \(\Lambda_h^c-\Lambda_h\) 和全部辐射平滑项保留为实际核，再用非临界振荡估计其快速衰减。外部两个 \(\kappa\) 带来 \(t_h^2\)，故除以 \(t_h^2\) 后的估计仍一致。
- P 的 Fourier 小区/尾区估计给所需 \(Ct_h^2\langle\xi\rangle^{-2}\) 余项；有限个实际 q 坐标线性相位及所有混合相位保留。余弦对角平均给 \(1/2\)，从而
  \(N\operatorname{Re}D_N=H_h(K)/2+O(t_h^2/N)\)。
- \(\eta/t_h^2\) 的任意多项式快速衰减先由真实 \(Z_f[a]\) 积分证明，再在已支付的 \((f,s)\) product 导数界中消去混合项。\(g-g_0\) 也由 \(t_h^2\partial_\nu V_h\) 控制，不是先把第一调谐设零。
- 因而 \(N\zeta=-L_h^{-1}H_h(K)/2+O(t_h^2/N)\)。保留 \(V_h\zeta\)，再乘物理二阶系数 \(1/2\)，与未调谐完整补偿项合并，恰得所印 \(\mathcal R_h\) 的两个 \(1/4\) 因子。

没有发现源、第三列、Gram 交叉项、混合载波或符号/系数方面的缺项。

## 实际序列、量词、成本与合法性

P§7 的陈述是：**先固定一个最终有限设计及一个固定平滑、实际面积零均值的 r，再对所有足够小 h 和足够大 N 使用统一常数。** 不是在仅 \(C^0\) 有界的所有 r 上统一，不是随精度改变设计统一，也不是任选指定输出幅度。

\[
 m_{h,N}=\max_\pm\|DF_h(0)a^\pm_{h,N}\|_Y>0,\quad
 s=\sqrt{Nm_{h,N}},\quad \varepsilon=m_{h,N}=s^2/N .
\]
严格正性来自实际非零暴露边界迹 \(-q_ha_{h,N}\)：若完整 FF4 为零，出射唯一性和连通自身外域上的延拓会令导数场为零，矛盾。另一个支持上的调谐迹不能取消此迹。这不提供 \(m_{h,N}\) 的下界。

完整核给 \(m_{h,N}=O_L(N^{-L})\)，常数在该固定设计下对小 h 一致；所以 \(sN^j\to0\) 对每个固定 j 一致。对实际
\(f^\pm=sa^\pm+s^2g^\pm/2\)，C² 输入估计为
\(\|a\|_{C^2}=O(N^2)\)、\(\|g\|_{C^2}=O(N^5)\)。P(7.2) 的剩余量
\[
 C\{s^3N^7+s^4N^{10}+(sN^2+s^2N^5)^3\}
\]
在 \(sN^3\le1\) 时由 \(Cs^3N^7\) 控制。除以 \(s^2/N\)，连同第一项 \(sW/\varepsilon\) 和二阶符号误差，确得
\[
 C/N+s+CsN^8\longrightarrow0 .
\]
这里用 N^8 而非固定体 C¹ 预算的 N^6，量词与所用真实前向范数一致。

成本结论也是实际下界：载波 L² 范数有一致正下界，补偿的 L² 范数至多 \(CN^3\)，所以
\[
 \|f^\pm\|_{L^2}\ge c_rs/2,\qquad
 \|f^\pm\|_{L^2}/\varepsilon\ge(c_r/2)N/s\to\infty .
\]
它只评价这批构造，不能当作一切可能控制都不经济或都失败的定理。没有从上界发散推出必要成本，也没有指定-\(\varepsilon\) 调度、单调性或反演 \(N(\varepsilon)\)。

暴露形变支持与调谐支持均有固定局部净空，所有 mouths/routes/roundings 未动；真正调谐增量是 \(O(t_h^2\|f\|_{C^2})\)，仍在原 \(O(h^3)\) 根邻域。两个实际环境微分同胚保留材料、完整边界、自身外域的连通性、一侧性及光滑嵌入，并固定 B、保留其 shell 连通性和 \(\delta/2\) 间距。未把退化全壁 reach 说成 h 无关，也不需要把未动圆角的 \(ch^2\) 尺度强加于这个固定局部形变球。

## 共同漂移、注入性与尚未解决的矩接口

对特选的 \(K_h^\pm=\lambda K_{0,h}\pm L_{h,r}\)，线性公式给
\[
 \mathcal R_h(K_h^\pm)=\mathcal B_h\pm\mathcal P_h(r),
\]
\[
 \mathcal B_h=-\frac{\lambda}{4}V_hL_h^{-1}H_h(K_{0,h}),\qquad
 \mathcal P_h(r)=\frac i4E_h[r/\overline q_h]
                -\frac14V_hL_h^{-1}H_h(L_{h,r}) .
\]
每一符号都相对同一物理基场单独实现；把两次响应相减并不构成新的物理实现。零散度 circulation 只删除第一项中的相应散度，不能凭它删除 \(H_h(K_0)\)。

P§8 的 \(V_h\) 注入性论证适用于实际正 h 根。若 \(V_hv=0\)，完整 FF4 唯一性给整壁 \(q_h\tau_h(v)=0\)。非零光滑速度在某个开片非零，会令实际 U 的 Dirichlet 与 Neumann 迹同时为零；零延拓、局部椭圆正则和连通自身外域上的唯一延拓与原单位平面波矛盾。因此 \(\tau_h(v)=0\)。六个实际径向控制的法向投影只多一个处处非零的径向—法向因子，原开片上的六个二次谐函数仍独立，故 \(v=0\)。这里未声称任何 h 一致逆下界。

一个支持在暴露非零-q 环带的实低频 b，其完整 retuned 一阶场为
\[
 DF_h(0)[b]=-E_h[q_hb]
 -V_hL_h^{-1}\operatorname{Re}\int b\kappa_h\kappa_h^T\,dS .
\]
若它恰好取消非零调谐列漂移而保持指定纯 N37 场不变，则比较的是两个完整出射场。完整 FF4/延拓把观察相等变为自身外域相等；在暴露支持取迹得到 \(q_hb=0\)，从而 b=0，余下调谐列由注入性也只能为零。这个论证只排除这种**精确、保持同一指定场**的吸收；不是近似不可控、闭包不稠密或多步不可能性结论。

因此本机制要产生纯符号场，仍需在同一实际设计上找到允许的、平滑且可按所用相位方式分解的正张量，使
\[
 K^\pm\ge0,\qquad
 \operatorname{div}(K^\pm J_h)=\pm r,\qquad
 H_h(K^\pm)=0 .
\]
对特选的 \(\lambda K_0\pm L_r\) 同时实现两纯符号，条件恰为
\(H_h(K_0)=0\) 和 \(H_h(L_r)=0\)。这里“六个实矩”指 \(\operatorname{Sym}_3(\mathbb R)\) 的六个分量，不应进一步读成 H 在所允张量类上已证满秩或六条件已证独立。

尚可有保持散度且保正性的张量自由度；候选未证明它能或不能解这些矩。平坦符号校验只检查代数系数，不能替代该真实 q、三个 sourced \(\kappa_j\) 的值。本次未解此矩问题，未证明 H 非零，未给不可行性或原题不可能性结论。

## 原生来源与个人阅读账本

以下区分“全量取得”与“本次亲读”。所有列出的 native fact 均本次用 fact_get(with_proof=true) 取回；其保留的 AUTHOR 旧标题不改变原生事实身份。没有继承作者或其他助手的阅读声明。

| 对象 | 本次亲读范围 | 在本次判断中的作用 |
|---|---|---|
| PROBLEM.md | 全文 | 原三维 CB、预先固定 k/d、系数一、完整外域与 FF4 |
| OPERATOR.md | 当前执行段与偏好；并读所显示历史接续段，未声称整份历史全读 | 中文报告、当前三维焦点及二维停止 |
| expert_guidance/GUIDANCE.md | 当前首部（含 10:15 宏审和 R35/R36 接口）、历史使用及 Do not cite 段 268–302；不是整份历史全读 | 本次边界、历史信用及不同 map 不混用 |
| helper assignment | 全文 | 只整读返回，无修补/门禁/后继 |
| natural report 20261022T101720Z.md | 全文 | 完整自然交接及候选量词 |
| R36 S/P/RESULT/SOURCE_READINGS/SELF_AUDIT | 五份全文；P 1–1528，包括整个 Appendix F | 本次唯一完整候选 |
| edd0edcc980e8fcc (R35) | native statement 全文；native proof 全文由 fresh 匹配的 Appendix F 亲读覆盖 | 已接受的完整前向预算；新 product 后果仍核 R36 自己的论证 |
| be009316fe50f7a8 | statement 全文；proof 1–125、194–527、714–944 | 固定 Y、几何/六控制、全余空间、源/Gram/载荷、完整同根 aperture 与 receiver；528–713 曲管传输推导及 945–end 未在本次重读 |
| 0344a2af43a272ae | statement 全文；proof 396–662（全文末尾） | 最终有限设计、同根全源/测度、暴露 C¹ 传递、共同正环带及几何账本；1–395 源选择构造未重读 |
| 91c17995419db195 (N37) | statement 全文；proof 1–976，整个新修订数学证明 | 实际面积张量/相位、完整 outgoing/incoming calculus、定量 Fourier/混合项、全观察测试、序列与成本；977–end 历史/来源附录未重读 |
| 9c6765dbbdd8695f | statement 全文；proof 169–414、872–1005 | 固定全外域逆、局部正则、真实 shape derivative、完整 Green/Poisson 核及固定载荷弱形式；未调用泛型横截性消费者 |
| edce6d1507222d53 | statement 全文；proof 1–366 | part 1 的实际完整出射解、墙边正则、唯一性与 source/FF4 约定；其余旋转/两壁论证未重读 |

首批较长显示发生过截断；未将该显示记成全文阅读。五份候选随后分段读完；原生 evidence 则以全部五份正文逐字重组匹配覆盖，不靠截断的 JSON 展示。

C127 在三维单实际壁上的完整补偿响应及其原审范围保持信用；N37 是本次实际采用的已接受完整有限载波/余项证明。C093–095 的一般局部解析双壁实逆、同一原单位平面波有限远照射、联合 degree/自洽及相应二次残差机制，按原几何和量词保持历史正面信用，没有因缺当前 CB 消费接口而降级。本次没有重读或重证这些历史全库，也没有借它们填补 R36 未声称的精确整壁闭合。

全部物理推导在 \(\mathbb R^3\)，载波张量在二维切平面；这不涉及已暂停的二维项目。三个复 lift 坐标、六个实调谐控制和二维壁切空间的维数在上述公式中各自保留。

## 精确绑定与返回边界

五份当前正文的 SHA-256 全部重新通过：

| 文件 | SHA-256 |
|---|---|
| S.md | 10d89312365b3513387f9776cf891370e503df1cf063da026951d6ee3d0be29b |
| P.md | 4ab8a795afb59a12f8adf1c8e9cf0df1fcd5611c85e3bd1f28c170ac2e8a8a7d |
| RESULT.md | e0b2aead079c9fb1dfad34964579f907fdd897f29f31e435b7a804070c01f64d |
| SOURCE_READINGS.md | 47eb24e00f65387343d21fe49967226093b7f0aba253ea65b11c73a154e48e92 |
| SELF_AUDIT.md | a4e89f0126ccd5566c1999d2d1f7796b381057af65229c2e5fab03946917ace1 |

fresh GM 的完整 entry、claim、evidence、links 均与作者保存的原生 entry 完全一致。evidence 共 94,795 字符；五份当前文件按原 COMPLETE ARTIFACT 标题及两个 LF 分隔符重组后逐字相等，当前 NATIVE_GM_EVIDENCE.md 也逐字相等。这里无需删掉正文空白或作文字正规化。与 R35 的比较单独记录为仅两个末尾 LF 差异，未冒称字节全等。

- 整个 NATIVE_GM_EVIDENCE.md：65663eb63812ab12a810cd19f78d3d13fcaf996b6c63d2dfc67939971becffa8。
- helper task：fe8d666822c8b38c4b350e3c7200df7520cde12a2945c8b5d754953aeb8d8374。
- 自然报告：7446bf6f6cccda260a6af559e2ad0a50ce69e409826cc90b94584300db802f3c。
- fresh GM 导出：subagents/sub63/logs/R36_FRESH_GM_READBACK.json，SHA-256 a87d32f3a0227323f382923c86321f77cef749a2f7a14debf81eae753f760a58。
- 六份 fresh native fact 导出：subagents/sub63/logs/R36_PREDECESSOR_<fact_id>.json。
- 完整比较与阅读元数据：[R36_INDEPENDENT_READ_BINDING.json](../../subagents/sub63/logs/R36_INDEPENDENT_READ_BINDING.json)，SHA-256 37a83aeaecdf4eb12c5cbf2ffa5207e17917eeb32d514880df553c9109500274。绑定时间 2026-10-22 10:30:36 UTC。

本次输出只是上述 whole-object ADVICE 和来源记录。未修改作者候选、事实图、全局/工人私有记忆或 root 策略；未进行数学计算、修补、fact_submit、门禁、新 actor、外部消息、上传、Goal/model/account/二维变更或自动后继。N48、sub62、sub61、R19 与 A48 的各自任务均未接管。到此完成指定整读返回。

