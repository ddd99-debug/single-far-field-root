# WEB-B01 GOAL20 — 第9轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=9/20
COMPLETED_RESEARCH_REPLIES=9
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v022_goal20_verified_joint_descent/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v021_goal20_joint_material_step/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
INPUT_REMOTE_HEAD=1362f50855041b9506a5b96a18ef6ee3ddfebb15
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 实际已验收的新记录

原第7/8轮完整Delta1不变，不选源区间中点，不重生成线性列或出射拟合。
本轮已在全内Dirichlet校正和精确外实根之后，验收这个联合步t=1为严格下降步，而非零点。
相同H=9.92、相同物理mu标签、相同固定gamma_c：
  3.1129864e-7 < ||F0|| < 3.1129866e-7；
  1.4830e-7 < ||F1|| < 1.6866e-7；||F1||/||F0||<.54179。
  6.6153484e-9 < ||g0|| < 6.6153486e-9；
  1.8584e-9 < ||g1|| < 2.4770e-9；||g1||/||g0||<.37442。
这些都是完整匹配解析范数，不是实壁点值或物理终端的完成比例。

端点Rminus=R^c+k，原源u+du,z+dz，k36=0。
U1=Uhat+A1hat+Qhat-E1(r0+e1+e2+r3(1))，整个内迹精确零且散射出射。
外根仍是原常数投影P_(u+du)的全根，||h1||A9.92<2.370445e-10。
端点是合法、外迹严格非零的物理配置，绝不是原零分支上已验收的新点。
可把它作为下一迭代配置，但其完整几何仍由原Delta1算子定义，不是512项中心多项式。

## 新方法与全部证据

复旋转球谐正交能量给 |f_n|<=M sqrt((2n+1)/P_n((s²+s^-2)/2))。
由全阶二项系数不等式和凹矩尾，完整当前材料传播到A9.92的界<5091.222（|t|<=1），
<6357.728（|t|<=1024）。不要求密度解析为新假设，原完整旋转逆已给该域。
第8轮可选更窄标量包围仍是同一个Delta1；逐项子集检查之后重算e1/e2，完整尾不删。
准确伴随标量Q_u V=ImV/v-beta P3 P_uV保留辅助场在b的一、二阶径向抵消。
端点候选根与真实根之差含整个E1r1，不把有限出射场当作内问题真解。

还实际计算了整个Delta1上的当前导数，不是只重作xi列：
  A_rem=Pi_L(g0+Dg[Delta1])，1.5356e-9<||A_rem||<2.7682e-9；
  ||g1-g0-Dg[Delta1]||<5.262e-11，正投影后<1.0524e-10。
Pi_L准确去掉Legendre均值，不是删除Chebyshev常数系数。
因此这一联合余项不足以抵消剩余几何作用；未更新的几何补空间仍是具体障碍。

## 第一未完成义务

一次实际下降不提供无限重复的收缩条件。J1仍不是完整当前DT的逆，原模型的其他几何列仍冻结。
下一工作须在整个剩余几何子空间及共同移动尺度上建立真正当前逆/可验证预条件器，
并验证后续完整迭代及全部c_fin；不要只再次把本轮很小的曲率上界压低，或又单独补一个小列。
第10轮的短决策应使用这个实测完整作用差；不要求用户指定路线，不假定源参数单调。
若使用新端点，保留其算子定义的无限尾和相应源区间，重新识别当前场，不混配旧M256场系数。
原第1轮混合源定性分支未回滚；纯平面波终端仍未取得。

## 复算与发布

完整原第8轮ZIP随包携带。restore_inputs.py先核验原包SHA、CRC和全部内容清单，再恢复r8/r7/r6。
21项直接读取的原文件在INPUT_FILES.json锁定；所有新接受阶段先核验哈希。
新数值代码只用标准库和原区间/球函数助手，不调用旧求解主入口。
run1/run2的最终JSON比较见REPLAY.json。有限恒等式检查和数值重放都不是独立审查。
没有数值执行无限密度积分的全部项；其精确函数由收敛层势及可执行尾界定义。

发布状态以publication/真实读取记录为准。本轮无合法写入动作时保存完整归档，不绕过。
本地LATEST不等于远端更新，v019远端仍可能仅部分证据；不声称补齐旧远端链。

CAMPAIGN_ROUND = 9/20
WEB_SESSION_STATE=CONTINUE
