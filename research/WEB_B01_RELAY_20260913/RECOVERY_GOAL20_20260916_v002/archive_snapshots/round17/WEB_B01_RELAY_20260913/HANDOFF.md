# WEB-B01 GOAL20 — 第17轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=17/20
COMPLETED_RESEARCH_REPLIES=17
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v030_goal20_abel_normalized_high_block/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v029_goal20_coupled_field_tail/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
INPUT_REMOTE_HEAD=ba8dfd7299e7da6d8f14d99c75617e0a650d68f4
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 同一物理对象

保持第9轮算子定义的下降但外迹严格非零端点、原混合源、固定k,d、原完整无限尾和物理Legendre36幅度。
没有新点、源更新、重新拟合或更换区间中点。使用本地v029_coupled_field_tail的V=q_dotlambda+Vscr[x+c y]，
c固定为原u+i/10。远端另有v029_coupled_high_block，其alpha X+cY归一化不同，不混用其5.05逆界。

## 本轮关闭的经济高块义务

保留整个Legendre角变换而非先换成大阶主项。记a_j=binom(2j,j)/4^j，
H(t)x=sqrt(pi)*sqrt(1-t²*zeta^-2)*sum x_n sqrt(n+.5) sum_j a_j a_(n-j)t^(2j)zeta^(n-2j)。
完整正负频均保留；单位t圈的加权Legendre正交给||H||<=sqrt2，最大模延拓到整个|t|<1。

G_n(z)=sqrt(1-z)sum a_j a_(n-j)z^j，h_nj=[z^j]G_n/a_n满足全阶ODE递推。
对j<=n/2，h_nj<=exp(.25)/(4(n+.5-j))。使用Schur权(n+.5)^(-1/2)，
准确参考角高块H_(A,N)=(I+O)D，||O||<=pi exp(.25)/8<.504236，D>=I。
从而参考角高逆<2.017088；外圈还可使用几何级数给更锐界。不是两墙主符号逆。

实际w=A_j*zeta*(1+epsilon)，rho=||epsilon||。常数参数算子全纯圆r_c=1-1/A_j，
在其Taylor系数中代入函数epsilon（乘法在左）给整个角向差<=sqrt2*rho/(r_c-rho)。
加入完整Hankel偶差和奇出射全尾后，N=128的归一迹误差：内<.181107，外<.12015。
真实虚部保留正向外界；没有把出射变成驻波。

新的参考三角项使用**准确加权Legendre乘P3的带状矩阵**Pcal_(A,N)，不再用它的大阶Toeplitz极限。
保留真实径向乘子、Hc相对变化和chi*g'移动输出后，完整M_128的预条件误差四块界为
  [[.459943849,1.293511776],[.000424938,.869998844]]。
原同相位p=0权8范数中最大行和<.873399，完整高逆<22.318。
输入y,x从128开始，输出内实性从128、外相位从131开始；相同界适用于所有更大N。
没有增加/丢掉角宽度，没有将这个常数转到半阶或原h-only几何高块。

## 现在的完整有限相容问题

原有效截点65536对应131075维有限块。本次同一完整混合系统已有N=128，有限块恰为259维：
128个y低系数、128个x低系数、三个原源；输出128内实性、130个正外相位和一条物理幅度。
准确S_128=M_LL-M_LH M_HH^-1 M_HL，右端同样保留完整反馈。
高逆由本文收敛级数给出，不把128..65535模式删掉。幅度对高场输入、原源高输出仍在M_LH/M_HL。

**第一未完成义务：** 实际装配/包围这个259维真实Schur、原右端及其逆/相容性。
本轮没有计算这些矩阵条目，旧131维几何数组不能搬来。高逆截断误差须结合真正交叉块使用。
不要再次重复大阶符号/旧65536尾门，不要盲目生成13万维稠密矩阵。
有限块以后通过仍需真实移动域的联合非线性闭合、全部c_fin=0；临界L2整球不是自动合法同宽IFT球。
V_M-E e_M-(DE)[h]r_M、g'Dmu、(Dw)g及DB/DQ保持。

## 复算与保存

code/certify_abel_high_block.py核验所有直接输入哈希后使用512位向外区间；31项严格比较通过。
code/verify_identities.py的11655项Fraction检查仅防止新递推、支持/次序等实现错误，不代替全阶证明。
两个最终目录的两份JSON及两份stdout实际重算并比较，详情见REPLAY.json。
未完成尝试的临时新文件不在当前环境；本次从原第16轮ZIP恢复准确输入后重建并重新执行新代码。
没有声称与不可读取的临时代码字节相同，不影响原端点或轮数。
完整原第16轮ZIP按原字节随包保留，父PDE继续作为给定作者证据，非独立审查。
发布状态以publication/真实读回为准；本地更新不代表GitHub已发布。

CAMPAIGN_ROUND = 17/20
WEB_SESSION_STATE=CONTINUE
