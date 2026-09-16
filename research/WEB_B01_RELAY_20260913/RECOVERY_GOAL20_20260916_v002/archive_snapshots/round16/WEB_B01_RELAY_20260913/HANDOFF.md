# WEB-B01 GOAL20 — 第16轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=16/20
COMPLETED_RESEARCH_REPLIES=16
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v029_goal20_coupled_field_tail/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v028_goal20_quantitative_trace_tails/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
INPUT_REMOTE_HEAD=b788dccc2421f320faf5f7f7b6e296c5c82b5ba0
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 同一端点和新增机制

没有改变第9轮原算子定义端点、完整无限尾、源或幅度。内迹仍精确零，外迹仍严格非零。
不重求根、不跑旧预测器、不把生成中心当成物理端点。

第15轮只给K_j Q_N，不能将A_-^{-1}与Q_N交换。本轮改成完整等价混合系统：
取两条实出射系数y,x，V=q_dotlambda+Vscr[x+c y]，c是基点u+i/10而非新许可源。
真实b_-在整个E_1.0006中最小模>.1095；因此
  h=-Re_#(b_-# V_-)/(b_-b_-#), t=Im_#(b_-# V_-)/(b_-b_-#)
准确给V_-=-b_-h+i b_-t。新增内实性方程I=J_-Im_#(b_-#V_-)/v=0恰使t=0。
此时V是原(h,dotlambda)的真实Euler导数。外根、原相位输运和幅度仍按整个原方程取值。
完整混合方程与原D_K可解性一一对应，不增加永久入射控制，也未删除低反馈。

## 实际通过的高块

高输入：y,x均从N开始；高输出：内实性从N、外移动相位从N+3开始。
保留出射迹全正负频余项，另以完整Hankel偶奇式包围其真正虚部；不是将虚部设零。
真实径向r_j=Im_#b_j/v、s_j=Re_#b_j-(u/v)Im_#b_j保留辅助抵消。
用参考共解析振幅作左预条件，再用U0=[I,-T_(P3(x(A*zeta)));0,I]作完整三角预条件。

N=65536时，完整预条件误差的四块算子界小于
  [[.523123593,1.175377978],[.000379183,.669569483]]。
在同宽p=0范数max(||y||2/8,||x||2)中，误差<.672603<1，完整耦合高块逆<4.278。
这次包含两墙实际相容约束及g'Dmu，不是上一轮两张基础迹各自的逆。
全部更大截点仍通过同一安全界；有完整Neumann截断误差。
没有生成65536维或131075维矩阵，没有数值执行无限逆级数。

## 不能升级

新截点属于等价的“场＋内实性”混合实现；原h-only Fourier高块的同号截点仍未认证。
全空间等价利用R025已证内迹同构的存在，不冒称已经有该全逆数值范数，也不交换任何高投影。
混合有限输入2N+3，有限输出同维；实际Schur应保留所有源高输出和幅度的高输入作用。
  S_mix=M_LL-M_LH M_HH^{-1}M_HL。
这个Schur及其右端相容性未计算，旧131维候选不能搬过来。当前全DF逆、所有c_fin=0、后续
非线性迭代和纯平面波终端仍未完成。没有新增混合源零点或新下降端点。

## 下一实际义务

已有一个包含完整两墙约束的有效混合高块，可在不误删A_-^{-1}低反馈的前提下进行完整回代。
优先处理该实现的经济有限装配/结构压缩和真实Schur验收，而非盲目生成131075维稠密矩阵。
任何减少截点或改回几何坐标都须保留完整场—形状对应及低反馈。
线性以后仍须真实移动域非线性闭合；不能将临界L2整球当作同宽非线性IFT的合法几何球。
保留有限表示校正V_M-E e_M-(DE)[h]r_M、外输运、(Dw)g及DB/DQ。

## 复算及发布

code/certify_coupled_tail.py核验8份直接输入/正文哈希后，复用原512位整数向外助手；不运行旧main。
run1/run2的完整新证书、321项有限有理恒等式及两份stdout逐字节一致。旧完整PDE证书作为
作者给定前件使用，没有独立审查。第15轮原ZIP通过SHA、CRC及41项内容清单，随新包保留原字节。
当前GitHub48项动作仅读，未发出写请求、未创建提交、未绕过。结束PR94仍Draft未合并，
远端仍b788dccc...和第13轮oblique_head_reduction部分证据；新本地版本未发布。

CAMPAIGN_ROUND = 16/20
WEB_SESSION_STATE=CONTINUE
