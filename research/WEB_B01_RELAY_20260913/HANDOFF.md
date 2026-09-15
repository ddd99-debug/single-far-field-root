# WEB-B01 GOAL20 — 第13轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=13/20
COMPLETED_RESEARCH_REPLIES=13
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v026_goal20_oblique_head_reduction/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v025_goal20_matched_head_assembly/RESULT.md
INPUT_REMOTE_HEAD=1362f50855041b9506a5b96a18ef6ee3ddfebb15
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
PUBLICATION_RECORD=publication/READBACK.json
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 不改变的实际对象

仍为第9轮算子定义的下降但非零端点R*=R^c+k、u*=u^c+du、z*=z^c+dz。
没有新下降步、没有新零点、没有重求相容根或重算131维候选逆。
第11轮同相位域、完整J同构与导数实现按准确前件使用，不将第12轮有理矩阵当完整Schur块。

## 本轮关闭的义务

实际内相位w=A zeta(1+epsilon)，A=1.0003；整个epsilon界<2.278870283579222e-5。
使用p0=1、pn=2A^-n Tn（n>=1），即原128维物理多项式子空间的另一基。
U_N=J B_N保留完整Fourier高尾，H_N=P_N U_N。
一般全频证明给||U_N-I_N||2<.005796715、||H_N^-1||2<1.005830513。
L_N=U_N H_N^-1=I_N+Gamma_N，整个坐标高尾||Gamma_N||2<.005830513。
剪切I+Gamma_N P_N与其逆I-Gamma_N P_N均有界，源三列不变，幅度仍是物理Legendre36行。
这不是PDE形状逆，也不是删尾。

完整D_K分块[A B;C E]右乘斜剪切，成为[A+B Gamma,B;C+E Gamma,E]。
在E真正验为可逆后，Schur块中的B Gamma准确与B E^-1 E Gamma抵消；右端与物理高变量恢复也一致。
故不必另行将有限Hmap逆误认成完整J^-1：可直接用物理多项式斜头装配。
但高补空间仍是J^-1 H_{>=128}；其真算子识别、高块逆及完整反馈都没有被删除。

另对有限生成中心而非实际无限端点，认证zeta环域1/1.1<|zeta|<1.1的相位延拓。
全圈固定点image<.000772406、Lip<.030458836；不是给实际端点强加1.1宽度。
1024个准确单位根求积的纯内端混叠行和界：Legendre Hmap<1.811e-30，Tinner<1.858e-25，
三个有限源内残差<1.934e-34，原组合内残差<1.771e-37，全部128个含内输运的几何内方程<1.271e-26。
完整正/负频混叠、每列解析主控、所有几何出射系数都计入。
这是连续内投影误差分量，不含浮点评价、不含外端投影、不含遗漏出射响应，也不是最终Schur误差。

## 第一剩余义务

在上述准确斜分块下，验证当前物理高块及其逆，完成内Dirichlet/导数校正、源高行反馈和真实幅度的Schur装配。
还有外端求积/舍入与有限中心到原端点的完整转移。旧1.4775e-15是无结构充分预算，不是已取得的误差。
不能把坐标尾的准确抵消扩张成辐射紧余项消失。不能把小aliasing上界当完整矩阵接受。
全正相位、幅度及全部c_fin仍须同时零，再由通量恢复常数行；所有移动项保留。
原纯平面波终点与新的有限幅度全零点都未取得。

## 恢复与发布

code/certify_oblique_head.py从六项原件和全部192x128/192x3保存系数重放新完整证书。
code/replay_lift_core.py为主提升界的自含精确有理重放，inputs/LIFT_INPUT.json是原证书字段提取；不是PDE独立复核。
三个新程序的3份JSON及3份stdout在两个目录逐字节相同；REPLAY.json给精确范围。
完整第12轮ZIP原字节随包携带。大输入及全raw若未入库，远端必须标PARTIAL_EVIDENCE。
实际发布与最后HEAD以publication/READBACK.json为准，不用本地LATEST冒充分支更新。

CAMPAIGN_ROUND = 13/20
WEB_SESSION_STATE=CONTINUE
