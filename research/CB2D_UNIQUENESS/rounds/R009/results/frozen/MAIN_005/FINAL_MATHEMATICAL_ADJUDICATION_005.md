# R009 MAIN005 — 两项后到限定审查的最终数学裁决

2026-10-19，本次005真实后到裁决。原 main=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，problem=cb2d/CB2D-R001-20261016，activation=CB2D-R009-20261019T044601Z-54288054。RH_MODE=RETHLAS_ONLY；requested gpt-6-astra/ultra；backend weights UNKNOWN。唯一 T0=2026-10-19T04:46:01.745453Z，HARD_END=2026-10-19T10:46:01.745453Z。

**最终数学建议：CHECKPOINT。** 本轮未取得 T/S/I，实际新排除类数为0。两项不同 D 级对象现在各有一份准确限定的 AUDIT_FINDING_ONLY；不能拼成同一分支的两份全链验收。本稿新裁决、补算与范围解释属于 AUTHOR_ADJUDICATION_NOT_RECHECKED，不因主控读过首报而获得第三方认证。

001–004及其 PENDING 历史不改。本次只把真实后到报告作用于当前状态；不回填“过去已经审完”，不操作原 Goal、停止控制、Git或发布。

## 1. 实际阅读和精确绑定

已全文读取两份 FIRST_REPORT_004、两份 PERSONAL_RECONSTRUCTION_004、两份 RESULT_004、R2 的 REVIEWER_SUPPLEMENT_004、两份读取账本及两份版本 manifest。交付清单11项均核对 SHA256和字节数。manifest 内未交付的原freeze/运行文件只读取其哈希条目，未冒称读到这些文件内容或重新核验它们的原始时间；也未跟随其 workspace 外 source 路径。

| 对象 | 精确 SHA256 | 裁决用途 |
|---|---|---|
| 受审 MAIN ACTUAL_OVAL_COVARIANCE_002 | 73ef64814e30d31e43618bdf614f9533acff63ee6ae8e40a88335428f5a64827 | R1唯一直接审查对象 |
| R1 FIRST_REPORT_004 | 86d9c7e6c47edc3aec2d17a895661de533f9332c3f96c3012d3df7dbeddbc90f | 先冻结初步判断及明确待展开细节 |
| R1 PERSONAL_RECONSTRUCTION_004 | b67a4c75916f02d7bb95e255dbe74267543e94e9e78764473c2b9f804e216b6d | 后续完成七引理及准确条件性极限定理 |
| 受审 B003 | d07164cb06cc4fd94f4f27d7e6bffdc66e770d22c3d0b9d50d723cdf7de6cffe | R2唯一直接审查对象 |
| R2 FIRST_REPORT_004 | 2ac14033f638f028e78413ad7c5579bf22a7ee912681633def1b5f7211678d14 | 固定分支运输、横截族及同根返回范围 |
| R2 PERSONAL_RECONSTRUCTION_004 | 80e27493b8b1e95d4c1d539701e41ed43ca0dad3662af4800b7f17dc6a5e0546 | 完整 R1–R25 重建 |
| R2 REVIEWER_SUPPLEMENT_004 | a8d21e7da724e7a4d368780b4a7bab1492a4106d890f03fe1b82a13ca4af0fa6 | 不同根新推导、横截范围反检验；未独立再审 |
| 本 main 已冻结004 | 953f8f8eb560e452212afdf0370a0071662a9711f2105e4e4585e6e42d2625a5 | 已完成的跨稿源差、移动根和分片 Green；仍作者级 |

R1全文读原题及所指定MAIN002两稿，没有读其他作者结论。R2全文读B003、A002及其所用旧S/源/局部继续正文和准确旧首报；它明确继承旧存在链，并未新审R005 C十九前件。这些读取边界直接决定本裁决范围，不能由“全文读了一份旧正文”扩成该旧链全部重新接受。

两位报告自标 AUDIT_RH，实际结论是模型角色的限定分析审查；没有整题验证器或Lean认证。主控当前模式仍为RETHLAS_ONLY。各角色自己的memory记录不转记成本main的memory成功；本次未重试任何memory/search动作。

## 2. R1逐项裁决：支持准确极限，明确辅助函数与新增证明边界

### 2.1 原陈述和实际源用途

条件性假设原严格嵌套同数据对，保持两完整原壁及各自原q，固定原k,d和单位p。物理外壁点 x,y 上定义
\[
 {\cal K}_\epsilon(x,y)=
 \int_{\Gamma_-}f_{\epsilon,-}(a)G_k(a,x)\overline{G_k(a,y)}ds_a
 -
 \int_{\Gamma_+}f_{\epsilon,+}(a)G_k(a,x)\overline{G_k(a,y)}ds_a,
 \quad(f_{1,j},f_{2,j})=(q_j,\bar q_j).                    \tag{1}
\]
取原外壁小弧长图内实 chi∈C_c∞，g_N=chi exp(iNs)，
T_N(a)=int_Gamma+ G_k(a,x)g_N(x)ds_x。N只振荡数学测试，不改变原波数k或入射。准确结论为
\[
 \boxed{\lim_{N\to\infty}N^2
  \iint g_N(x)\bar g_N(y){\cal K}_\epsilon(x,y)ds_xds_y
       =-\frac14\int_{\Gamma_+}f_{\epsilon,+}|\chi|^2ds.} \tag{2}
\]
原单位p与完整源表示保证q_+不恒零：若q_+=0，则U_+=p−S_+q_+=p，壁迹0与|p|=1矛盾。可在原q非零点的小弧选同一chi使两行极限均非零。两壁严格分离支付内壁高切向测试的衰减。没有自由密度或辅助散射。

### 2.2 检查者展开的细节：主控实际复算

设v=s−t，rho=v²A(s,t)，A光滑正且A(s,s)=1。完整Hankel级数给
\[
 G_k(r)=E(r^2)-\frac{J(r^2)}{2\pi}\log r,\quad
 E=c_kJ+\frac1{2\pi}\sum_{m\ge1}\frac{H_m(-\kappa r^2)^m}{(m!)^2},
\]
\[
 c_k=\frac i4-\frac{\log(k/2)+\gamma_E}{2\pi},\quad
 G_k(\gamma(s),\gamma(t))
 =-\frac{\log|v|}{2\pi}+B(s,t)+v^2C(s,t)\log|v|,         \tag{3}
\]
\[
 B=E(\rho)-\frac{J(\rho)\log A}{4\pi},\qquad
 C=-\frac{A}{2\pi}\frac{J(\rho)-1}{\rho}.
\]
商在rho=0取整延拓。直接相乘恢复完整核，没有从一个函数值O(v²log|v|)无依据推导导数界。
h(v)=v²log|v|满足h''=2log|v|+3且无delta跳；于是
\[
 \partial_t^2(Ch)=C_{tt}h-2C_th'+Ch''
\]
对固定紧图参数有统一L¹界。C(s,s)=k²/(8pi)≠0，故完整余项不是快速衰减误差。

对**明确选取紧支撑**的光滑偶cutoff eta，K0=−eta log|u|/(2pi)，
\[
 K_0'=-\frac{\mathrm{pv}(1/u)}{2\pi}+D,\quad
 D=\frac{1-\eta}{2\pi u}-\frac{\eta'\log|u|}{2\pi}.        \tag{4}
\]
D通常不属于L¹，但D^(j)∈L¹，j≥1；在xi≠0可分部积分任意次，给hat D的任意阶高频衰减。Fourier pv(1/u)=−i pi sign xi，因此
\[
 \widehat K_0(\xi)=\frac1{2|\xi|}+O_m(|\xi|^{-m}).         \tag{5}
\]
只对纯对数cutoff作此断言。紧支撑cutoff是可主动选择的辅助函数，不是新增物理壁假设；若把原“cutoff”解释成任意无衰减光滑函数，原措辞不够，现按上述准确选择使用。

调制卷积在|zeta|≤N/2展开1/(N+zeta)，补集含zeta≈−N则仅用||K0||L¹及hat chi快速衰减，不在零频误用(5)。结合(3)两次弱分部积分和图外正距离，得到
\[
 \|T_N|_{\Gamma_+}-g_N/(2N)\|_2=O(N^{-2}),\qquad
 \|T_N|_{\Gamma_-}\|_2=O_m(N^{-m}).                       \tag{6}
\]
纯对数任意阶误差并不使(6)首项误差任意阶；下一振幅项一般仍在。

log²可积与Cauchy–Schwarz给三变量绝对界
\[
 \int_{\Gamma_j}|f(a)|
 \left(\int_{\Gamma_+}|g_N(x)||G_k(a,x)|ds_x\right)^2ds_a
 \le \|f\|_\infty\|g_N\|_2^2
       \iint_{\Gamma_j\times\Gamma_+}|G_k(a,x)|^2ds_ads_x<\infty.
                                                                  \tag{7}
\]
故Fubini给内减外的int f|T_N|²；乘N²后(6)的外壁交叉误差O(N^-1)，内壁趋0，准确得负1/4。

两相必须再区分：
\[
 {\cal K}_2(x,y)=\overline{{\cal K}_1(y,x)},\qquad
 B_{2,N}=\overline{B_{1,N}}.                              \tag{8}
\]
不能写成一般x,y处K2=bar K1而漏交换，也不能把物理伴随源int bar q bar G改为int bar q G。

### 2.3 R1裁决表

| Finding | 裁决 | 精确影响 |
|---|---|---|
| C.3的常数、符号、全壁极限 | 支持 | 原冻结结论维持D，获得此一限定AUDIT_FINDING_ONLY |
| 紧支撑纯对数cutoff | 接受明确化 | 选择辅助eta即可，不加几何假设；不推广完整Hankel误差 |
| 原稿连续性及弱导数短句 | 接受重建提供的展开 | R1补明B,C结构、无delta、L²平移和图外拼合；不得倒记作者原稿已逐行写全 |
| D不L¹但正阶导数L¹ | 接受准确理由 | 不用错误的绝对Fourier解释；xi=0不适用高频式 |
| 两相核交换关系 | 接受限定 | 二次测试共轭与核点态共轭是不同断言 |
| tensor零⇒单源矩零 | 未获得 | 两源乘积不能取测度零对角来变为单源积分；即便另取对角，权变为|q|²而非q |
| 是否构造原N2反例 | 否 | 整个(2)是N2条件下诊断，未构造该物理条件类非空的实例 |

首报中的“将给出”细节已由后续完整重建实际支付；本裁决依据两者而非只看首报结论。未发现需要修改(2)的实质错误。R1新增的各项详细证明是支持本次有限finding的重建文本，**不是各自另经另一位非作者验收的独立新引理**。若将它们抽出扩域，须另行冻结审查。

## 3. R2逐项裁决：固定分支运输成立，横截和根返回不能删除

### 3.1 原对象与最强被检查关系

明确条件于原S存在/规范R及原物理外壁零芽，条件于R007准确完整历史和Delta≠0局部继续。取原S上的有限合法alpha及
delta=(sigma alpha)^(-1)*alpha，两端分别满足w_i=W、z_f=Z。产品方形留在原G×G*，不在S内填洞。真实log计算为
\[
 R_Q=\overline{R_s}+A_z-\overline{A_w}
     =R_0+A_z+\overline{A_z}=\log|z_s-a_0|^2.             \tag{9}
\]
对于完整源齐次U，
\[
 \omega_{U,X}=J_XU_zdz-U(Z-z)J'_Xdw,\quad d\omega_{U,X}=0,
 \quad \boxed{\int_\delta J_XU_{\epsilon,z}dz
                      =U_\epsilon^{phys}(X).}          \tag{10}
\]
没有自由末端整数。R2的同伦/实际lift重建与MAIN004(4)–(7)一致。

原平面的校正为
\[
 {\cal R}_\alpha P_\epsilon=P_\epsilon+I_{\alpha,\epsilon},\quad
 I_{\alpha,\epsilon}=\int_\delta P_\epsilon J_X
                        (\eta_\epsilon dw-\lambda_\epsilon dz).
                                                                  \tag{11}
\]
普通平面Cauchy形式在C²恰当，而
\[
 d\{P_\epsilon J_X(\eta_\epsilon dw-\lambda_\epsilon dz)\}
 =P_\epsilon[-2\kappa J_X-
   \{\eta_\epsilon(W-w)+\lambda_\epsilon(Z-z)\}J'_X]dz\wedge dw
                                                                  \tag{12}
\]
不为零。它不能借(10)的方形同伦丢掉周期或环境体项。

R2重算一般Cauchy式时的初端项−kappa g(i(W))，连同初始g(i(W))保留，才满足Lh=0。这不是新增强迫被删除的理由。两端源半项
\[
 a_\epsilon=F_{\epsilon,z}+\frac{if_{\epsilon,-}}{2\tau},
 \quad U_{\epsilon,w}(\sigma s_b)
     =\overline{F_{\epsilon^*,z}}-\frac{if_{\epsilon,-}}{2\bar\tau}
                                                                  \tag{13}
\]
在切向导数给+if/2−if/2；正常导数则恢复原q。固定END、实际n和全部E/Ec/J/log均保留。

### 3.2 精确可采用的边界范围

固定正规根、固定紧子弧I0及有限路径族，中央紧段离源，末端取z=b+r nu(b)横截，反射端同样。于是
\[
 \int_{\Gamma_-}\frac{ds_a}{|z-a|}
       \le C(1+|\log r|),\qquad
 \int_0^{r_0}(1+|\log r|)dr<\infty.                       \tag{14}
\]
这支付该族的完整差导数源积分及紧弧加权Fubini；不支付所有实际到达路径、所有层、全部原mu的可积性。到源面对角正常迹仍须按先完整积分、后实际单侧极限处理，不能把每个Cauchy项的壁上绝对积分当作有界。

在这一个真实子弧，
\[
 h_{\alpha,\epsilon}=U_\epsilon^{phys}+{\cal R}_\alpha P_\epsilon,
 \quad
 g_{\alpha,\epsilon}(b)=p_\epsilon(b)+I_{\alpha,\epsilon}(b).       \tag{15}
\]
完整源展开保留
\[
 \Phi_{\epsilon,w}dw-\Phi_{\epsilon,z}dz
 =\left(E_\epsilon'-\frac{J'\ell_a}{4\pi}\right)
       [(z-a)dw-(w-\bar a)dz]
 -\frac{J}{4\pi}\left(\frac{dw}{w-\bar a}-\frac{dz}{z-a}\right).
                                                                  \tag{16}
\]
q、bar q不自由；参考转换的实际整数源弧项和移动端点不删。

### 3.3 同根范围、不同根新增与反检验

受审B003的闭圈公式要求返回同一正规化点/芽：
\[
 h_{\alpha*\ell,\epsilon}-h_{\alpha,\epsilon}
       =\oint_{\ell-\sigma\ell}
            P_\epsilon J_X(\eta_\epsilon dw-\lambda_\epsilon dz).
                                                                  \tag{17}
\]
R2对“完整残余”的限定正确。投影回到同一点而实际根不同，不能用(17)。

R2 SUPPLEMENT S1新增的
\[
 j_\epsilon(X)=\int_{\beta_Z}\chi_\epsilon^X
                     -\int_{\sigma\beta_W}\chi_\epsilon^X          \tag{18}
\]
与C003(20)、MAIN004(26)的作者公式吻合；其Z导数另有v_f2−v_f1，W导数另有−(c_i2−c_i1)。本 main 亲自核对路径拼接
delta2=(sigma beta)^(-1)*delta1*beta以及这四个移动截面。**吻合不等于独立接受这些新增推导**：R2明确将其列为检查者新作，本 main 也是该路线作者。此次仅记录一致性和作用域，不把B003首报覆盖扩到(18)或MAIN004。

S2的超平坦路径xi(t)=t+i exp(-1/t²)为有限长，但
\[
 \int\frac{ds}{|\xi(t)-s|}
       \asymp 1+\log e^{1/t^2}\asymp t^{-2},
\]
沿t不积分。固定局部J系数及实际非零q不会让该**绝对**Cauchy奇项消失；log源项的绝对积分仍有界。这准确反检验“任意有限长路径都可绝对Fubini”的加强说法，未否定原横截族，也未断言有符号完整场发散。S2详细论证同属未再独立审查的检查者补充。MAIN004本来就只用横截紧族，无需因此降到更小的新物理类。

### 3.4 R2裁决表

| Finding | 裁决 | 作用域 |
|---|---|---|
| 实际产品lift和物理芽 | 支持 | 固定实际路径；原S存在链明确继承，不重新全链认证 |
| 双截面移动端点和原平面校正 | 支持 | 给同一外壁起始芽沿所选物理路径的继续 |
| 全源边界极限/Fubini | 支持并保留横截条件 | 固定紧正规子弧及受控路径族，非任意到达/原mu估计 |
| 两端半项、两相、END及完整源余项 | 支持 | 不迫q=0；反射点共轭非mixed同点共轭 |
| 返回圈 | 支持原同根范围 | 不推广到不同根、全部路径、全局单值H² |
| SUPPLEMENT S1/S2 | 作者级补充，一致性核对 | 不计入原B003接受，更未另获非作者独立接受 |
| 局部迹零、collar不相容、M/N2 | 未支持 | 原零图与完整源公式没有补出该箭头 |

未发现受审**准确固定分支命题**需要新的实质修补。R2补充不是对被检命题的必要补洞，而是其范围边界及不同根另题。两位检查均未审MAIN004整篇；该合流保留作者等级。

## 4. MAIN004跨稿关系在审查之后仍留下什么

继续用同一实际delta、完整mathscr S_epsilon=P_epsilon−U_epsilon。定义
\[
 W_\epsilon=\int_\delta J_X\mathscr S_\epsilon
                   (\eta_\epsilon dw-\lambda_\epsilon dz),\quad
 D_\epsilon=\int_\delta J_X[
       (\mathscr S_\epsilon)_w dw-(\mathscr S_\epsilon)_z dz].
\]
在S上P=mathscr S且dU=0，故
\[
 \boxed{D_\epsilon-W_\epsilon
      =2\int_\delta J_XU_{\epsilon,z}dz=2U_\epsilon^{phys}(X),}
 \quad
 h=P+U^{phys}+W=P-U^{phys}+D.                             \tag{19}
\]
因此A的Phi加权式、B的导数式、MAIN的平面校正式在物理零壁吻合；其邻域差项必须保留U。沿**单独**物理外壁圈还有
\[
 D_\gamma-W_\gamma=iB_{\epsilon,+},\qquad
 \oint_\gamma J_XU_{\epsilon,z}dz=iB_{\epsilon,+}/2.       \tag{20}
\]
sigma gamma=gamma使反射差中该项相消，不说明单圈零或其它圈零。R2已核原第二壁的
a dz=if_+ds/2及B_+=B_-，与此一致；其首报没有独立审MAIN004(19)–(20)整合，当前重算不升级标签。

对于实际可用物理分片，界面n从L到R，j=h_L−h_R，j_n=partial_n h_L−partial_n h_R。逐片Green是
\[
 \int_{\partial\Omega_r}(h_r\partial_nu_b-u_b\partial_nh_r)
                 =-\int_{\Omega_r}u_bLh_r.
\]
在**额外付清整环域覆盖**时才得到
\[
 \int_{\Gamma_-}f_{b,-}g_\epsilon
 =C_{b\epsilon}
   +\sum_C\int_C(j\partial_nu_b-u_bj_n)
   +{\cal E}+\sum_r\int_{\Omega_r}u_bLh_{\epsilon,r},       \tag{21}
\]
其中C_{21}=−bar F(d)≠0，E含全部人工边界/洞。仅有自交投影管时，不能直接当单值H²环域；取片选择分支后仍保留这些界面和人工边界。MAIN003未指定跳方向的约定已在004明确，005不回写旧稿。

同根周期为整齐次测试，其两壁配对只有
\[
 \int_{\Gamma_-}f_{b,-}j-\int_{\Gamma_+}f_{b,+}j=0.        \tag{22}
\]
不同根差仅在重合域齐次，局部换支时
\[
 \int_{\partial Q}(j\partial_nu_b-u_b\partial_nj)=0        \tag{23}
\]
使壁迹变化由界面/其它边界补回。所有Phi源代入保留两个实际源变量，未形成正范数。即使赠予全域单值继续并令所有跳及E为零，仍只得到
\[
 \int_{\Gamma_-}f_{b,-}g_\epsilon=C_{b\epsilon},
 \qquad \int_{\Gamma_-}f_{b,-}I_{\alpha,\epsilon}=0,       \tag{24}
\]
不是g=0。审查补充(18)只使残项写得更明确，没有使它取不相容值。

## 5. 已执行的不同攻击及真正失败式

本轮冻结依据是以下实际计算，不是检查结束、作者返回或行政失败。

| 实际攻击 | 已算出的强式/残余 | 第一失败推断 |
|---|---|---|
| MAIN001完整齐次迹局部化 | ell_c(t)=int_-q_c t−int_+q_c t=0；对g_c=(chi bar q_c,0)，dist(g_c,T_k)≥int chi|q_c|² / (sum_j int|q_c,j|²)^(1/2)>0 | 无依据用齐次测试逼近隔离内弧的目标迹 |
| MAIN001转用非齐次对偶 | Lw_b=V_b，int_-bar f_a w_b−int_+bar f_a w_b=G_ab，G_ab=int_A bar V_a V_b，G正定 | 把强迫测试当齐次，或将同数据条件对数学核参数微分迫该配对为零 |
| MAIN002真实两点乘积 | L(T_P bar T_Q)=2grad T_P·grad bar T_Q−k²T_P bar T_Q；全部源切口、半端点及整数项在 | tensor源身份为零⇒单源乘积配对为零，漏掉体/割/端预算 |
| MAIN002不同的直接N2算子反检验 | 同一非零单列仍可与非零抽象差算子相容 | 抽象全角代数性质⇒单列决定全算子；该反检验非原物理实例，不排除原N2 |
| 实际外壁单源矩补算 | (2)给固定原源非零残余；R1现有准确限定检查 | 原I_-=I_+=p的双源tensor零⇒单源K零，无合法对角收缩 |
| MAIN003/004实际反射连接 | (9)–(19)付物理芽及所选collar迹；真实第二壁起始数据保留 | H=U_phys在内壁零⇒h=U_phys+RP在内壁零 |
| MAIN004闭圈/不同根/分片全源合流 | (20)–(24)及完整Phi/E/J/END展开 | 周期/继续本身删除原mu，或用人工边界遗漏制造非零光学量等于零 |

原p的真正使用分别是：两相场不能成为单一固定相位，从而原Gram/迹测试严格；q_+不恒零支付(2)非零；P的两相系数确定(11)–(12)；真实外壁Cauchy数据为h=p、partial_n h=f_+−partial_n p；原前向光学常数承担(21)的非零项。两张真实壁分别有q_-、q_+，在每个上述预算中各自保留。没有把它们换成任意可调密度。

A的完整Phi强迫预算、后续非局部Cauchy校正及B的乘积/端点历史已经在003/004跨稿核算；不重新列作未做方案。C的先前物理/单圆盘诊断保持作者范围，不是实际等数据反例，也没有由其对A001的首报验收C自己的新增证明。其后分片Green仍作者级。完整共振核始终存在，未用简单谱、非共振逆或任意隐藏流体场相等。

## 6. 原mu、剩余对象与等级

下表是义务账目，**不是**新证明的互斥穷尽测度分解。

| 对象 | 最终准确状态 |
|---|---|
| 已实现有限层Delta非零正规collar | 固定路径/紧弧运输已有D级限定检查；未排除。R008条件原mu正下界仍成立于其旧前件，不因延拓而抹掉 |
| 有限层Delta零、奇异、非正规mixed | 未新增一般局部唯一性或零原mu；whole-open P_hist定理只限原整开弧条件 |
| 未具正规collar的混合到达/非孤立边界/退化解析半径 | 本轮未建立穷尽覆盖、统一路径族或mu可积性；未删除 |
| finite-base高层及有限角点 | R008每个有限基底上R有界仅按其原同源/S范围；不等于proper、全局有限根或普通mu零 |
| 坐标无穷和加权尾 | 未新增尾上界/全mu控制；普通mu与加权缺陷不能互换 |
| corner与mixed共存 | 保留；R005 C不证明corner零质量 |
| 原S与原disk角测度mu | 始终同一；没有第二覆盖/条件化测度替代 |
| X2与隐藏流体 | NOT_COVERED；严格嵌套环域U不能移植为非嵌套隐藏流体两场相等 |

等级明确为：

- **T：无。** 完整M、一般N2、X2及原题均未完成。
- **S：无。** 实际新增排除类数 **0**，连本轮首选非退化有限层类亦未排除。
- **I：无。** 有限运输连接付了一个域接口，但没有实质减少原物理排除的前件，按本轮定义仍D。
- **D：有。** 两项不同准确对象各有一份 AUDIT_FINDING_ONLY；001–004其它推导/失败式及本裁决新整合仍保留作者等级。

R005 C仅维持旧条件性结论：假设原N2，则同一实际q、同一S、同一原mu有正Mixed质量。它不是M/N2，也不保证非退化类正质量；本轮两份新审查没有重新接受其十九项前件。R008有限基底、whole-open、conditional正mu三项分别保留原审查，不因本轮报告扩域。

M：UNPROVED；一般N2：UNPROVED；X2：NOT_COVERED；原CB2D：UNPROVED。没有完整分支候选，未触发两位新非作者各自全链重建；现有R1/R2也不满足该要求。没有完整原题blueprint或整题服务/Lean认证。

## 7. 唯一第一开放箭头、冻结理由与可恢复入口

**唯一第一开放箭头：原固定单位平面、两完整实际源及同一S的全历史，对(15)/(19)的真实校正迹与(17)/(18)的路径差给出超出完整预算(21)–(24)、且与两壁不相容的限制，从而排除实际有限层非退化collar。**

目前准确阻挡类排除的残项可固定为
\[
 {\mathfrak R}_\zeta=
 \int_I\zeta(b)\bar q_-(b)
 \left[p(b)+\int_{\Gamma_-}q_-(a)
        \int_{\delta_b}\Phi_1(t;a)J_b(t)
                          (\eta\,dw-\lambda\,dz)\,ds_a\right]ds_b.
                                                                  \tag{25}
\]
这就是实际g的局部配对。原零式只给U=0；不迫(25)为零、固定符号或一个与(21)冲突的值。源变量a,b独立，不能与(2)的单源矩同一化。R2不同根补充保留的四端点法向项已由004计算；R1新增Fourier细节只支撑(2)的原结论。它们都没有提供另一项未执行、能改变(25)预算的原全源输入。

**单一下一决定：将R009数学结论冻结为CHECKPOINT，保持本条反射运输/矩排除路线为D，交外层按准确范围交付。** 数学依据是先后真实执行了齐次隔离、非齐次强迫、双点全源、非物理算子压力测试、原物理单源矩以及实际delta/分片连接；各自最强未消项均已显示，最后连接没有越过相容预算。这不是断言所有可能证明方向均已穷尽，更不因尚未证明就声称物理命题为假。也不以时长、额度、文件数或审查完成作为成果。

可恢复的单一研究入口保留在(25)：未来若有新的**原源**等式/估计，先在同一实际delta及原q上检验它是否真正限制mathfrak R_zeta，并一并支付(21)的源割线、全部端点和未覆盖边界；若仅再次得到Sq=p、(22)或(24)，不重开本路线。这个入口只是断点记录，不授权自动研究或R010；原一般M剩余类仍另有义务。

## 8. 交付、复现和审查边界

本稿公式核对顺序：R1(3)–(7)完整余项及Fourier界→(2)；R2实际层(9)、双端/半项(10)–(16)→准确固定分支；将其与004的(19)比较，再按真实法向重算(21)–(24)，最后检查(25)的源变量数与不可删除项。没有数值物理实验、自由源或辅助入射。

本次新读取账本和校验绑定到实际005时间；旧同上下文全文按一致hash复用，没有假称重读全部历史。数学文件保存不代表native memory成功。两位检查者的独立首报与新增证明不覆盖、不回写；MAIN004原PENDING保留，新状态仅在005反映。

外层负责整轮REPORT/PROOF_INVENTORY/REVIEW_SCOPE等汇编、固定提交、远端回读及原Goal真实暂停。本main未执行或宣称这些控制动作已完成。

