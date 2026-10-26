# W1 candidate statement and exact original target

Status: AUTHOR_DRAFT_FOR_INDEPENDENT_REVIEW. Terminal verdict: CHECKPOINT.

The proposed local resolution is A/B/C on the sole new joint state, relative to the exact historical inputs in PROOF section0. It includes actual positive-scale occupancy <=1/2, positive residual, Y+ correction <=e/128 and its normalized bound, and a same-state effective linear consumer <=3e/128 with one real physically balanced smooth pair and all fixed-order prices. No independent acceptance, numerical certificate, physical next update or CB conclusion is asserted.

The text below is the original complete input markdown byte content, without shortening or paraphrase. Its internal proposal/status language remains historical task text; AUTHOR_RESULT.md states this author's result.

## statement

# W1 候选主命题：新联合首输出的实际光学占据与线性消费者

STATUS = AUTHOR_PROPOSAL_NOT_NATIVE_VERIFIED

以下是本次根协调准备的具体证明路线，不是已通过原生审查的新定理。必须检查全部规范化、依赖及新状态量词。本轮应尝试 A/B/C；每个拟送审部分须提交其完整证明与实际依赖，A/B 可以独立接受。若 C 未闭合，标 OCCUPANCY_ACCEPTED_CONSUMER_OPEN，不称完整线性消费者完成。不能仅审第 6 节的代数，而遗漏实际参数存在性。

## 1. 目标与身份

固定原任意给定 k>0、d∈S²，唯一单位平面波 exp(ikd·x)。沿用 ac6 的完整 CB 几何、原始 X/Y+、完整 FF4、材料法向和物理面积。

两个身份分列：

- AC6_FROZEN_FIRST_OUTPUT：旧 n,h,δ,f、完整源、实际根和首步全部冻结。旧 P 既未证成立，也未证失败。
- AC6_NEW_JOINT_W1_FIRST_OUTPUT：本轮明确采用的一次新的联合初选。其新 n,h、完整源、根和首步必须共同选择，不能拼用 4137/R7/R39，也不能搬旧 a29 的价格常数。

原观察空间：
\[
X=H^2(\{50/k<|x|<52/k\})\oplus H^2(S^2),\quad
Y_+=H^2(\{46/k<|x|<54/k\})\oplus H^2(S^2).
\]
球面分量完整 FF4，范数和实内积沿用 ac6。所有材料保持在 |x|<44/k。

主交付分三项：
A. 一个完整实际新首输出占据 P，且留出两倍余量；
B. 同一实际目标的光学校正和前 n,h 固定的 Y+ 归一化上界；
C. 在新实例重建 a29 所需价格常数，给同一组全阶有限线性 profiles。

A/B/C 的接受范围分列。若 C 真有缺口，不得撤销已完成 A/B，也不能把旧价格偷接进 C。整体原题继续 CHECKPOINT。

## 2. ac6 中可以消费的已接受输入

完整阅读 ac6 statement 和 proof，特别是 §§5、7、8，并核对实际 native 20261023T091656Z_438f95713f5a：

1. 固定真实参考环面 B0，完整 q0=∂ν U_B0 非零。先于 n,h 选择一次有限实 Fourier 轮廓 f、宏观 δ、L、ell=||L||X、η>0、v0=||V0||X>0、t0=1/4、e_* 和完整外壁图册半径 rB。
2. 该外壁图册中的完整前向逆、实际 conormal 和真实面积因子，具有 n,h 前固定的控制；真实响应 V_b 在 Y+ 有统一界 C_V^+，在 X 下界 v_-=v0/2。
3. 原有限设计与正尺度传递给
\[
R_0=s^2L+\varepsilon,\quad
\|\varepsilon\|_{Y_+}\le s^2\ell\eta/16,\quad s=2\pi/n.
\]
4. 首步是真实外壁路径 B_u=B_{uf}、0≤u≤a，其中
\[
a=t_0(R_0,V_0)_{\mathbb R}/v_0^2,\qquad
0<a\le t_0 e_0/v_0.
\]
内 D* 完全不动，但其完整逆和所有原物理源保留。
5. 首输出仍满足同一五项资格，且
\[
(1-\eta/16)s^2\ell\le e_0\le(1+\eta/16)s^2\ell,\quad
\kappa e_0\le e_1\le e_0,\quad \kappa=47/64.
\]
6. ac6 §8 的宏观常数先定、再取充分大有限偶数 n、最后对该有限设计一次取严格正 h 的顺序，以及所有原 predicates，必须原样保留。

依赖不是“所有 h 都合格”。原 ac6 定理证明了每个符合其有限设计限制的 n，可以随后联合选定一个正 h；新增不等式必须在此顺序内消费。

## 3. 新的外壁光学常数，必须在 n,h 前固定

本节新增统一界默认沿原固定轮廓 b=uf 的小参数区间成立。

记
\[
m_0=\int_{\partial B_0}|q_0|^2\,dS>0,\qquad
\gamma=k/(16\pi^2).
\]

使用 ac6 §5.1 的真实面积拉回和 §5.4 的完整 conormal 变化，推导一个实际前向常数 C_m，使
\[
|m(B_b)-m_0|\le C_m\|b\|_{C^6}.
\]
其中
\[
m(B_b)=\int_{\partial B_0}
|q_b\circ\Psi_b|^2\,\det D\Psi_b\,|D\Psi_b^{-T}\nu_0|\,dS_0.
\]
不能省略面积或把模型 q 替代实际 q。

选固定正 r_opt≤rB/4，使 ||b||C6≤r_opt 时 m(B_b)≥m0/2。

再从同一完整外壁逆、固定 trace lift、实际 q_b 的 H^{1/2} 界和完整观察算子证明
\[
\|W_b\|_{Y_+}\le C_W<\infty,\qquad
W_b=\operatorname{Obs}E_{B_b}^+(i q_b). \tag{1}
\]
可采用完整弱算子/trace lift 的乘积常数表达式；每项定义、作用空间、统一范围及真实边界 pullback 必须给出。不能只写“连续所以有界”，也不能假设任意无限维有界图册自动紧致。

新增 C_m、C_W、C_V^+ 的统一估计只需在事先固定的一参数闭区间
\[
b=uf,\qquad 0\le u\le r_{\rm opt}/F_6^+
\]
上建立；下文新增统一估计只在此范围内消费。为先取得 C_m 再缩小 r_opt，可先在 0≤u≤rB/(4F6+) 的固定小区间取得界，再取子区间。无需使用无限维 C6 球的紧致性。完整外壁逆与强正则性保留 ac6 已接受的邻域估计。

r_opt、m0、C_W、C_V^+ 均只用已经固定的宏观外壁对象，在 n,h 之前确定。此步骤不得偷引新的内壁完整逆来获得“统一外壁常数”。

## 4. 增加明确限制，实际占据同一正参数窗口

令 F6+=max(1,||f||C6)，取
\[
E_{\rm opt}=
\min\left\{
\frac{r_{\rm opt}v_0}{2t_0F_6^+},
\frac{m_0}{1024\gamma C_W}
\right\}>0. \tag{2}
\]

在 ac6 §8.1 的全部原条件外增加
\[
(1+\eta/16)s^2\ell\le E_{\rm opt}. \tag{3}
\]

右侧已经固定且为正；证明与原源条件的交集仍包含充分大有限偶数 n。然后固定该 n 的有限源设计、三列、原负载、全 Gram、路线、源行、参数盒、几何余量和六根方程；按 ac6 §8.2 的全部原条件一次选取正 h，同时取得该 h 下同一分支的实际六根、完整物理场与补场。不得用 h=0、对固定 n 不成立的统一误差或未付的 C1 源传递。

完整实例产生后，
\[
e_0\le E_{\rm opt},\quad aF_6^+\le r_{\rm opt}/2,\quad
m_1\ge m_0/2,\quad \|W_1\|_{Y_+}\le C_W,\quad 0<e_1\le e_0.
\]
因此候选实占据结论为
\[
\boxed{\frac{256\gamma e_1\|W_1\|_X}{m_1}\le\frac12.} \tag{4}
\]

(4) 比旧 P=e≤m_B/(256γ||W_B||X) 多出两倍余量。完整首输出资格、全路径界和有限实际费用仍由同一新参数下的 ac6 证明给出，不是另一个被拼接的见证。

(4) 必须接受为实际新实例上的命题，而非“假设 e 足够小”的条件性代数。W1 的非零性由下节 ell_B(W1)=m1>0 给出，避免除零。

## 5. Y+ 归一化输入也要属于这个实例

令 C_V^+ 控制完整外壁邻域中 ||V_u||Y+。沿同一真实首步
\[
R_1=R_0-\int_0^a V_u\,du.
\]
结合原正下界 e1≥κe0，候选前 n,h 固定上界为
\[
\frac{\|R_1\|_{Y_+}}{e_1}\le\overline L_R
:=
\frac{\|L\|_{Y_+}/\ell+\eta/16+
t_0(1+\eta/16)C_V^+/v_0}
{\kappa(1-\eta/16)}. \tag{5}
\]

实际比值在新实例生成后确定；事先固定的是其上界 \(\overline L_R\)，不能说实际比值不依赖 n,h。原有限 h 完整源误差和原路径积分都保留。

## 6. 同一实际状态的光学投影

以下省略首输出下标。定义
\[
R=\operatorname{Obs}(U_B-U_D),\ e=\|R\|_X>0,\ 
V=\operatorname{Obs}E_B^+(q_B f_B),\ v=\|V\|_X>0,
\quad T=\frac e{2v}V,\quad Z=R-T.
\]
这里 f_B 专指 ac6 (S8) 对原固定 f 的真实输运：
\[
f_B(\Psi_{af}y)=f(y)\,\nu_0(y)\cdot\nu_B(\Psi_{af}y),
\]
不是重新选取的有利轮廓，也不是 a29 中另一个自由外壁控制槽。

定义完整 FF4 光学泛函
\[
\ell_E(w)=\operatorname{Im}F_w(d)
-2\gamma\operatorname{Re}\int_{S^2}F_w\overline{F_E}.
\]

在新实例上核对 a29 proof §2 的实际 Wronskian 与法向符号：
\[
\ell_B(W)=m_B,\quad \ell_B(V)=0,\quad
\ell_D(R)=\gamma\|F_R\|_2^2,\quad
(\ell_D-\ell_B)(w)=2\gamma\operatorname{Re}\int F_w\overline{F_R}.
\]
于是 |\ell_D(Z)|≤2γe²。用 (2)–(4) 证明
\[
\ell_D(W)\ge m_B/2,\qquad
\lambda=\frac{\ell_D(Z)}{\ell_D(W)},\quad Z_c=Z-\lambda W,
\]
\[
\ell_D(Z_c)=0,\qquad
\boxed{\|Z-Z_c\|_X\le e/128}, \tag{6}
\]
并且
\[
\boxed{
\frac{\|Z_c\|_{Y_+}}e\le
\overline L_Z:=\overline L_R+\frac{C_V^+}{2v_-}+\frac1{128}.
} \tag{7}
\]

\(\overline L_Z\) 也在 n,h 前固定。Z_c 是同一实际出射场的线性组合，在 |x|>46/k 齐次出射，具有 a29 所需 Y+ 输入。无须向物体内部免费延拓。

W 是分析辅助场，不是新物理入射、复形状位移或直接施加的 iq_B 边界执行器。新结论也不声称原 R 精确属于 b=0 时的控制闭包。

## 7. 在新实例重建 a29 价格：不能搬旧常数

a29 statement 字面固定旧 ac6 首输出。若要把 (7) 消费到 profile，就在新 D* 上完整重实例化其 proof §§4–8 和有关定义附录：

- 新实际 q 图册、非零环带和 Q0⊂⊂Q1⊂⊂Q2；
- 正确物理面积密度和真实支持；
- 新完整逆 K_D,56、q 及局部倒数界、传播路径与步数 J；
- 前向定义的 C_Q、C_sm、C_mol,j、β=2^(-J-1)、σ0。

这些常数允许依赖新 n,h，但须在目标逼近 profiles 之前固定，不能反过来定义成成功控制的价格。所有使用的前驱输入要匹配新实例。

令有效线性内壁映射
\[
\mathcal K_D(\varphi,r)
=\operatorname{Obs}\left[
E_D^+(q_D\varphi)+\frac i4E_D^+(r/\overline{q_D})
\right],
\]
其中 φ,r 是支撑在新实例实际 x(Q2)⊂⊂A1 内的实光滑函数，r 对真实物理面积严格零均值；只在这个非零 q_D 支撑上形成 r/overline(q_D)，再按零延拓理解边界数据。||(φ,r)||H4 使用 a29 的两分量平方和范数。

目标取 -Z_c，误差 d0=e/64。由 M=||Z_c||Y+≤e\overline L_Z，候选规范化界为
\[
\widehat B=(C_Q\overline L_Z)^{1/\beta}128^{1/\beta-1},\qquad
\sigma=\min\left\{\sigma_0,\frac1{128C_{\rm sm}\widehat B}\right\}. \tag{8}
\]
完整消费 a29 后，应得到同一组 profiles：
\[
\|\mathcal K_D(\varphi,r)+Z_c\|_X\le e/64,\quad
\|(\varphi,r)\|_{H^4}/e\le C_{\rm mol,4}\widehat B,
\]
\[
(\|\varphi\|_{C^2}+\|r\|_{C^2})/e
\le C_{\rm emb}C_{\rm mol,4}\widehat B,
\]
\[
(\|\varphi\|_{C^j}+\|r\|_{C^j})/e
\le C_{\rm mol,j}\widehat B\,\sigma^{-j-1}
\quad\text{每个固定 }j. \tag{9}
\]
由 (6)，完整有效线性消费者为
\[
\boxed{\|R+\mathcal K_D(\varphi,r)-T\|_X\le3e/128.} \tag{10}
\]

核对 K 的符号与残差定义；不能把期望减量 Z 和实际 δR 的号混淆。若 M=0，按原定理用零控制；若用非零性简化，须先证明。此处所有 j 必须属于同一组 profiles，不为每阶另选控制。

## 8. 必须保留的未证边界

(8)–(9) 中 C_Q、β、K_D,56 和 q 图册常数可能随新 n,h 严重恶化。\(\overline L_Z\) 统一有界不推出 \(\widehat B\) 统一有界，更不推出 e\widehat B 可放进实际几何余量。

(10) 是有效线性目标，不是新的真实双壁路径。N37 的正幅度序列是否达到有用幅度、混合项/完整补偿、全部真实费用和终点 V 漂移仍属 W2。不能为了继续降低 e 而在价格已经算出后再换 n,h 冒充同一实例。

本轮不解决一般 CB、T_QN、精确反例、不变更新或无穷费用可求和。若 C 未闭合，准确接受 A/B 后，第一缺口可能是新状态的价格接口；不能自动跳过它直接写 W2。

## 9. 核验与阅读接口

必读 ac6、a29 完整正文及真实 native 返回。本轮实际依赖如下，按消费范围读取准确原文；不把全部历史当入场条件：

| 输入 | 用途 | 边界 |
|---|---|---|
| 9c6765dbbdd8695f | 完整逆、trace lift、强 conormal 与分离观察 | 若新增 W 界超出已接受接口，补读并证明对应缺项 |
| edce6d1507222d53 | 原平面波、物理面积和 Green/FF4 Wronskian | 不凭旧总结改法向或归一化 |
| affc6ad13adab66d | 有限 n 源展开、完整正 h 传递 | 保留 ac6 §8 消费的全部 predicates |
| 3079f11ab880c409 | 新实例的弱 incoming source 与对偶接口 | 不把弱拓扑范围直接当强 X 定理 |
| be009316fe50f7a8 | 初始实际环面 collar 与源几何 | 只按 ac6 的准确接受范围使用 |
| 91c17995419db195 / N37 | 有效 phase slot 的来源及局限 | (10) 不继承有用幅度物理可支付性 |

513 极限、R7/R39、动管 R8 后续和无关二维结果不作为本轮 W1 前置依赖；它们仍在全部数学历史的补读队列中。

A/B 送审必须覆盖真实 C_m/C_W、n/h 选择顺序、完整初始源与首输出、P/Y 实占据及范围；C 送审另须覆盖同新状态价格实例化。A/B 可独立接受，C 未闭合时明确未完成式(8)–(10)。若只审光学代数，不算实际占据完成。所有接受均保留物理实现未证边界。
