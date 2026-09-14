# WEB-B01 HANDOFF — R026 / v007_resonant_radiation_gluing

BATCH_INPUT_HEAD=09b6cb451af3fb8cac94fb5332437ca45d036868
LAST_INPUT_MATH_COMMIT=3c7f347d626b3bd36faec832819d4c7a794cb1ac
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 当前数学，不再继续纯平移路线

对任意真实光滑嵌套对，在固定k²的整个有限特征空间E_R上取外Neumann迹空间M_R。相容Dirichlet迹C_R=ker B_R，目标Z_R=H^(-1/2)/M_R。内部只解E_R正交补上的相容问题，定义N_R^perp；外部用真实outgoing DtN。A_R f=[N_R^perp f-Lambda_out f]在实边界Sobolev范数中为有界双射。逆是外墙单层面源加内障碍物Dirichlet校正的实际外迹；面源中M_R恰好产生壳层特征函数延零，因此恰是应取的商。无新增辐射核，不假定强虚部coercivity。

完整原源的外迹F=U_-^q|Gamma_+精确满足A_R F=[g_R(q)]，其中g_R(q)=partial_n U_+^q是外障碍物总场的Neumann迹，离零时不得与U_-^q的法向混用。F=0 iff g_R(q)属于M_R；有完整H^(1/2)迹范数与H^(-1/2)商距离双侧比较。S=0上r=F，故这是同一个完整辐射方程。

这求逆的是场迹，不是非刚性形状L_rad。它不证明旧临界解析范数的逆，不修复不闭几何值域，也不移植旧+2。

## 实际原源对偶

在本稿实Sobolev拓扑中，正常失配商的连续实对偶由eta in ker B表示。取外障碍物outgoing解W_eta，边界conj(eta)。完整混合互易式integral conj(eta)g(p_omega)=4pi W_eta^infinity(-omega)。原三源相容性于是由一个反向farfield值和一个完整P3矩表达。只有在eta确实消去全部几何值域时才是余核测试；值域不闭时只检验闭包。未证明三个原源张满此商，也未把所有临界解析泛函当成实Sobolev连续泛函。

## 真正非线性接续及准确前件

在已有z0!=0、轴对称壳层谱二重的原源零参考点，复用v005三源列的自动实独立性。原F对lambda全局仿射，因此固定三个完整测试的左逆给显式lambda_*(R)=lambda0-[ell P(R)]^-1 ell F(R,lambda0)。所有充分强几何邻近的精确原源零，无论预先源参数是否有界，都必须取这个唯一参数，并有局部Lipschitz源界。

若确实给定穿过t=0的强实解析几何弧R(t)，且其上有互异t_n->0的完整原源零，源参数自动等于lambda_*(R(t_n))。完整Banach值解析恒等定理使F(R(t),lambda_*(R(t)))在双侧全零。无符号好圈或几何导数满射前件，不从一阶可解升级；积聚记录必须是真实全零，不是近似值。可用于谱保持非刚性弧，但本批没有构造未知分支所需的这条弧或新t_n。C∞几何不能替代端点实解析性。

## 下一未证步骤

首选在中心化谱方向上研究D_R Khat的实际值域/余核；或者证明起始物理分量的某个新的有限几何端点具有上述强参数解析延拓。所有F=Zc_fin仍要求全部c_fin=0，v005的整个Rrem未自动消失。一般非刚性继续、旧解析余核识别、全局取向和纯平面波端仍开放。

## 冻结、计算和发布

完整RESULT、标准库新代码、全部raw/stdout、INPUT、REPLAY和五份准确旧全文保全。代码核对11个完整Wronskian、55个实际球面出射flux恒等式、16个商代数和7个源恢复模型及移动算子项；不是目标PDE、谱或新零认证。旧脚本、RH和非作者审查未运行。

发布只认本轮publication_v007的真实分支更新和固定SHA回读记录。数学提交与可能的日志归档提交分开。旧版本、R015、正式状态和PR91不改；历史全链归档仍部分完成。

WEB_SESSION_STATE=CONTINUE
