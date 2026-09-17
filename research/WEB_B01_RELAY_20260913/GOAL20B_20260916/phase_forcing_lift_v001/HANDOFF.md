# GOAL20B 第17轮交接：phase_forcing_lift_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=17/20
COMPLETED_RESEARCH_REPLIES=17
TOTAL_RESEARCH_REPLIES=20
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT_UNDER_DECLARED_PREMISES
DIRECT_PREDECESSOR=GOAL20B_20260916/modal_forcing_response_v001
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
```

## 原点及未完成的总门

P_*保持原无限算子定义，内迹零、完整外复迹非零；原源、k,d、源中心、物理Legendre36幅度不变。没有新物理步/精确零/全c_fin零。
本轮未完成全部相位反馈、完整物理Schur或非线性闭合。不要把下面的小分量改称全部相位反馈。

## 本轮可直接复用的新对象

`inputs/phase_response_T384.dyadic.txt`是259×512的准确有理响应核T。它作用于真实高**强迫**的有限系数投影P_M：内128..383、外131..386。原物理高输入仍从128开始，低问题仍259维。

定义

    R0=Wfin^-1 Rhat, Pi=I-e_amp e_amp^T,
    U_phi=R0 Pi(B-YD),
    E_phi=U_phi-T P_M D。

于是整个相位反馈准确为

    Pnu^-1 U_phi D^-1 rWfin
      =Pnu^-1 T P_M rWfin + Pnu^-1 E_phi D^-1 rWfin。

右端同样把rWfin换为r_f。Pi先作用于原低输出，再作Rhat；原Y D和所有高模保留。

第一项已在第16轮完整物理强迫包含上通过：

    matrix component <=.025919663118647637926...<.025920,
    RHS component <=8.84597097031736440...e-11。

不是只对保存矩阵的强迫成立。T的两通道l2范数和所有259行经同一个未知但已包含的Pnu逆传播后计算；没有选择nu中点。

## 有限数组验算与PDE严格分开

T由原771维数组的新512×512高子阵A384选取。原Rhat没有重求逆。
新有限逆候选K的完整缺陷<=3.774485e-14；||A384^-1||inf<1.901。
完整有限响应残差||H384-T A384||inf<5.173e-9。
这些是原准确有理数组的证书，不是A384=物理D，也不提供所有n>=384的PDE尾。
1.901不替代原物理D逆4.86。精确T/K、全部缺陷区间和原输入SHA均保留。

## 完整余项的实际检验状态

已保存新的完整连续测试系数：内0..383、外1..386。
用父完整相位算子范数粗乘，得到||Pnu^-1 E_phi||的上界约5.6963e12；对应反馈主控约1.7349e10，未过预算。
这是过宽上界，不是实际误差下界或物理不可逆结论。不能把有限5.173e-9当作E_phi全空间范数。

当前剩余充分门为

    ||Pnu^-1 E_phi D^-1 rWfin||inf < .51648763678102276077...。

已知stationary+完整幅度+提取相位之和约.48351236321897724，不是eta_total。
本轮所做的提取保留了有限高逆内的通道抵消，但尚未证明原完整连续余项也足够小。后续应控制这个准确剩余作用中的频率/高解相关性或作连续伴随补全，不要重算T的现有有限缺陷、节点、幅度或旧逆来制造更小显示数。

原S_phys=S_stat-(B-YD)D^-1r及完整f_eff均保留。线性后仍有合法移动域非线性闭合和辅助源消失的纯平面波终端。所有c_fin、(DE)r、g'Dmu、(Dw)g、DB/DQ不变。

## 交付与下一轮

验证只用准确原数组、整数/向外平方根。NumPy object乘积中的条目均为Python整数，浮点只用于未作为证明的初始提案。
38份数值对照与493项有限回归见REPLAY；粗积未过的false状态独立保留，不称独立审查。
网页无GitHub写入、权限工程、归档恢复或RH。下一正常研究回复为18/20；未到第20轮不重置或另开campaign。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=17/20
WEB_SESSION_STATE=CONTINUE
