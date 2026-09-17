# GOAL20B 第7轮交接：source_covariance_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=7/20
COMPLETED_RESEARCH_REPLIES=7
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/outer_continuous_nodes_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
LATEST_RESULT=GOAL20B_20260916/source_covariance_v001/RESULT.md
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED
```

## 实际点不变；本轮只改变比较算子的外源基点

仍为第一批第9轮原无限算子定义的 P_*：完整内迹零、完整外复迹严格非零。原k,d、源中心、
a_inc+(u+i/10)b_inc+z p_d、Legendre36幅度均保持，没有新物理步、零点或可达源区间。
旧192项背景系数不变；其整个内Dirichlet恢复仍由旧准确表示关系定义，物理无限出射尾没有被删除。

第5轮 M_ic 的内实性和物理幅度已在保存中心，外行仍在 h_*、lambda_*。
本轮 M_src 只把这些外行的源基点统一改成 lambda_g；h_* 和相位几何不动。
背景B_lambda、P_u、出射基x+(u+iv)y、Hc、m、g'及离零源项一起变化。
M_src是代数误差分解对象，不是新物理解/物理DF，也不等于旧771维机器数组。
在h_*上一般P_ug B_g不为零，不能提前用Q_ug B_g=I B_g。

## 新完成的全259行源通道

固定图上定义 I=Im_#/v、Q_u=I-beta*P3*P_u，
T_u=(H_u*Qb_u+chi*g_u')/d_u，sigma_u=beta^2*v*(uc-u)/alpha。
原外行准确为

    G_u=H_u Q_u V_u - T_u P_u V_u
                  +(T_u/alpha+sigma_u P3^2)m_u dotu。

delta_u=ug-u，与dotu试探方向不同。源差主项准确为delta_u乘

    FX=(beta^2/alpha)P3^2[v psi_R+(uc-u-ug)psi_I],
    FY=-beta*v*P3*psi_R
       +{alpha+beta*uc*P3+(beta^2/alpha)[(uc-u)(u+ug)-ug^2-v^2]P3^2}psi_I。

保留全部出射奇部；先按完整Laurent系数连续评价，再与原p_i和J=[I;-X]作带符号整数组合，才取范数。
259x259主项的上下端点以共同2^512尺度完整保存。
主项在b球评价；真实h_*、相位位置、全部非主项及整个phi3/平面源探针另支付误差。
14个合法连续圈分别给1..18阶的界；19..258使用完整剩余L2测试，负频保留。
这不是对无限高输入延伸固定节点采样，也不是仅要求18项外条件成立。

实际严格结果：

    主项 0.006836067623961695875748123368...；
    完整新增源通道 0.007306100954379735817626028722... <0.007307；
    累计已知中心 0.238772257760122806454847697357... <0.238773。

最大行均163（0起算）。最后一个累计数含第5轮0.231466156805743...，不能重复相加。
参考主项以外的最大行余项约0.00047003333041804，所有分数和圈／模／行数据在raw中。
本轮不是通过缩小端点残差得到这些数，而是支付原来未完成的源基点转移。

## 驻定右端同时保留

原x_f未重新求解。右端差是

    Eout[-(g_g-g_u)-(G_g(V_g,xf)-G_u(V_u,xf))]。

同时包围相位右端和算子作用，新增源通道 <7.543e-13。
第3轮原背景右端1.236e-8的界、其1e-9试设分配未通过，以及完整sD^-1*r_f未验均保持。
本轮小量不是Newton修正范数，也不修复那个旧分配。

## 第一未完成门现在是固定同源的根／相位转移

    M_phys -> M_ic -> M_src(h_*,lambda_g)       当前已知中心<0.238773；
    M_src(h_*,lambda_g) -> M_g(h_g,lambda_g)    仍未认证完整外行转移；
    Bg连续外部 -> 准确记录表                    第6轮已验<0.007025；
    准确记录表 -> 旧机器数组                    仍须旧常数/算术/FFT误差；
    内连续相位/物理幅度 -> 旧数组                仍须连续求积/评价。

第5轮已给||h_g-h_*||A9.92<=2e-12，但小根差不能直接当成259行转移已过。
第6轮给hg在A10.7的延拓及1024旧节点证据，不把A10.7赋给h_*，也不重新计算这些节点。
先在同源比较中利用准确相消和完整移动项处理根差，或推进真正连续反馈；不再重拟合192背景或重复支付本源通道。

完整物理公式始终是

    r=C-DX, s=B-YD,
    S=S_stat(M_phys)-sD^-1r,
    r_f=f_H-Dx_f, f_eff=q_stat-sD^-1r_f。

原高逆22.318限于其原p=0、权8完整高空间。本轮有限试探的源差不是新任意高输入逆。
完整Schur、当前DF逆、合法移动域中的非线性闭合和原平面波出口仍未解决。
全部c_fin、V_M-Ee_M-(DE)[h]r_M、g'Dmu、(Dw)g、DB/DQ和源—几何混合项保留。

## 实际执行与导出

13个直接文件及相关源/行/试探哈希绑定通过。两个新接受程序各执行两次，2项主项门和76项转移严格门通过；
第三个程序的1817项有限精确代数回归通过。3份完整JSON、3份stdout及3份stderr两目录逐字节一致。
为避免重复大文件，包内只保存run1的全部JSON和两次stdout/stderr；run2完整JSON的真实哈希在REPLAY.json。
这不是只存哈希而无数据：每份数值内容都有完整run1字节。一般PDE证明在RESULT；作者复算不是独立审查。

9个前轮直接依赖按原字节附带；4个固定提交旧原件按INPUT_FILES明确路径/大小/SHA引用。
不嵌套旧ZIP，不创建发布器，不执行GitHub写入、权限检查、历史恢复、旧求根、旧节点、矩阵逆或本地RH。
未读取发布回执，仍EXPORT_READY/PUBLISH_PENDING，不因机械发布等待停止数学。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=7/20
WEB_SESSION_STATE=CONTINUE
