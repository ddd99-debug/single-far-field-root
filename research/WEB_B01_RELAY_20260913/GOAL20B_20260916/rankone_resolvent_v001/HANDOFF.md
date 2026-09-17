# GOAL20B 第9轮交接：rankone_resolvent_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=9/20
COMPLETED_RESEARCH_REPLIES=9
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/root_transport_rankone_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
LATEST_RESULT=GOAL20B_20260916/rankone_resolvent_v001/RESULT.md
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 原对象保持

仍为第一批第9轮的原无限算子定义端点P_*。完整内迹零、完整外迹严格非零，原固定k,d、源中心、
混合源及Legendre36物理幅度不变。未重求原节点/根/密度/场拟合/旧矩阵逆，未运行RH。
第8轮原源列nu及Delta A_root=nu e_256^T+E_root的定义完全保留。

## 本轮新增接受

不再将一个全Linf密度界粗乘所有矩的绝对值。对拉回到归一球面L²的同一完整内校正，用准确身份

    W=E_a r_-+(J_R-J_a)phi-E_a(B_R-B_a)phi。

球a仅为辅助比较，未假设a球在物理内障碍物内部。也未使用B_a^-1。
所有矩先在合法小圈|w|=2提取；原W的已知解析延拓识别到原B0圈，辅助球面场没有被无证赋予大圈迹。

真实非球边界核差通过同号跳跃消项、正常弦恒等式和近远积分，给

    ||B_R-B_a||_(L²->L²)<.006584。

源面的J_R-J_a完整差通过拉回的R² j_n'、lambda R D j_n以及-j_n gradR·gradP_n控制。
球面Dirichlet矩泛函直接使用完整正交能量，不经过旧12倍密度逆粗估。
320个模式的带符号测试配对实际算出；所有n>=320模式仍由完整几何多项式尾保留。
这不是把物理高块截点从128改成320。

根差与同一W的关系为

    s+P_*W(b)=(1-d_av)s+P_*Delta(R_*)-e_source-P_*[W(R_*)-W(b)]。

原真根、保存源比较根、源投影差、完整有限表示差及全部径向余项都在式内。
第6轮Bg的已保存连续径向系数仅用于按圈估计d_av-1；原h_*没有被延拓到A_10.7。
R_t^k与实际B/B0的变动也逐阶支付，未替换成1。

对同一个实际nu，完整区间验算给

    ||nu||inf <=.818633107952296760973228028909...,
    |nu_256|<=.096041875015178781413848912602...,
    1-nu_256>=.903958124984821218586151087397...>0。

未知phi及nu的带符号中心值未数值求解；上述是原实际对象的严格包含，已经足以判定分母。
因此准确双侧逆

    Pnu^-1=I+nu e_256^T/(1-nu_256), Pnu=I-nu e_256^T,
    ||Pnu^-1||inf<1.905610。

原源列没有删除，也不把nu当作自由控制。原第8轮的旧对称包围保持原字节，不修改其历史false字段。

## 已知中心链如何使用新逆

第8轮准确关系仍为

    A_phys-A_tab+nu e_256^T=E_known。

若e_i为父稿逐行已知界、n_i为本次逐行nu模界，则

    row_i(Pnu^-1 E_known)<=e_i+n_i e_256/(1-n_256)。

实际最大值

    .457592696848199306315262762826...<.457593<.46。

该量已包含父稿原.354184链经过秩一逆后的费用；不要再次相加旧累计数。
Pnu不是完整Schur，A_tab也不是旧机器数组。不得将此数登记为整个eta_total。

## 第一未完成义务

新准确因子可以直接用于下一步有限预条件。剩余连续内相位/物理幅度到数组、准确记录表到机器数组，
以及完整s_dual D^-1r与右端s_dual D^-1r_f仍须在同一范数中支付。原D的128截点/22.318界保持适用范围。

    r=C-DX, s_dual=B-YD,
    S_phys=S_stat-s_dual D^-1r,
    r_f=f_H-Dx_f, f_eff=q_stat-s_dual D^-1r_f。

这些未被本轮的秩一单位证书消除。原右端1e-9试设分配未通过的状态未改。
线性之后还有合法移动域中的非线性闭合、全部c_fin=0及辅助源消失的原平面波终端。
保留(DE)r、g'Dmu、(Dw)g、DB/DQ和物理幅度高反馈。
下一回复为10/20，进行简短决策检查但不重置计数或等待发布。

## 执行和导出

34项必需严格比较通过；6076项有限有理回归通过。两个程序各完整执行两次。
三个最终JSON、两份stdout及两份stderr的双目录字节比较记录在REPLAY.json。
测试权的完整有符号259x320区间与全部尾界在run1中，不只保存汇总。
有限回归不是独立PDE审查；父PDE前件仍是作者候选。

按WEB_GIT_PAYLOAD_V1导出。直接前轮依赖保留原字节；旧same-phase父证据按固定提交引用。
未写GitHub、不创建发布器、不重做权限/归档恢复，未读取发布回执前保持PUBLISH_PENDING。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=9/20
WEB_SESSION_STATE=CONTINUE
