# GOAL20B 第10轮交接：amplitude_continuous_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=10/20
COMPLETED_RESEARCH_REPLIES=10
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/rankone_resolvent_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
ORIGINAL_TERMINAL=UNRESOLVED
```

## 原对象保持

P_*仍为第一批第9轮的原算子定义端点；完整内迹零、完整外复迹严格非零。
原固定k,d、源中心、混合源、Legendre36幅度及原系数一纯平面波终端不改变。
没有新物理步、精确混合源零点、可达零区间或纯平面波候选。

## 第10轮准确净增量

在第5轮已定义的比较中心R_g=a+kappa_g、准确保存源lambda_g和原192项Bg上，
对连续物理幅度

    a_g(V)=(73/2)int P36*(-P_g V/P_g Bg_r)dmu

完成到原771维机器幅度行的完整误差包含，作用范围是全部原259个J=[I;-X]试探及原x_f。
不是只验求积尾，不是把比较Bg变成物理解。

1. 通过完整有限模式/完整源及ODE界，在整个填充E_1.1证明|P_g Bg_r|>4.5219。
   只扩展显式比较多项式几何，不扩展原未知物理几何。
2. 全512个原Gauss标签直接完整求值；残差和导数在1e-30括号内证明所有根，再以均值公式细化到最大5.479e-35。
   无新节点迭代。所有权重误差总和<1.793e-26。
3. 全515个基方向（y0..255,x0..255及3原源）的准确保存节点积分实际计算；与原机器幅度行作区间相减。
   原行选取和feedback256的L/B最后一行逐项准确绑定；没有新矩阵或重求逆。
4. 连续Gauss余项、节点/权移动、完整函数到原机器行之差全加回，再带全部-X作有符号点积。

实际

    before_rankone <5.475e-14,
    after_rankone =5.47448002902455179979...e-14 <5.475e-14,
    new_stationary_rhs_after_rankone <2.939e-30。

新幅度误差最大行258；加到第9轮逐行已知预算后的最大行163，准确累计

    0.457592696848250323329400228013... <0.457593<0.46。

该数已经包含第9轮旧0.457592696848199...，不能重复相加。
第3轮原背景右端1.236e-8的1e-9试设分配仍未过；本轮极小新增右端不改变该事实。

## 不能扩大本次接受范围

原物理幅度在任意高相位/出射输入上并非零。J和x_f支持到255，只是既有固定试探定义。
本稿没有用该有限支持删除完整s_dual D^-1r、s_dual D^-1r_f中的幅度高输入反馈。
未取得任意无限高输入上的新连续积分误差，也未给整体当前Schur/DF逆。
Pnu仍是第9轮的准确未知秩一因子，只用其已验包含；未数值选nu中点。

## 下一第一义务

仍需：连续内相位到原机器行；外准确记录表到原机器数组剩余评价；完整连续r=C-DX、s_dual=B-YD、r_f。
原真实Schur及右端始终是

    S_phys=S_stat-s_dual D^-1r,
    f_eff=q_stat-s_dual D^-1r_f。

幅度在固定驻定试探上的连续/节点/算术桥已关闭，无需重算本轮512节点或再次优化幅度小量。
用新预算和剩余缺项选择下一相位/反馈接受量；不能把已知部分<0.46当成总误差<1。
之后仍是合法移动域非线性闭合及纯平面波出口。保留所有c_fin、(DE)r、g'Dmu、(Dw)g、DB/DQ。

## 复算与导出

全部512标签直接一次；0..15及464..511共64标签第二次完整直接复算。
域/完整Gauss余项、聚合及旧机器行/J/xf比较和672项有限精确回归分别有重复输出对照。
原1e-30括号的粗权重界未通过1e-10通道预分配，失败记录保留；随后同残差均值细化，不改门限/输入。
前台组合复算超时的范围如实记录，后续完成必要重放；不冒称所有512点两次直接计算。
这些都是作者检查，不是独立PDE审查。

下一正常实质研究回复为11/20。不执行网页GitHub写入、不恢复RH；本地唯一发布者负责机械发布。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=10/20
WEB_SESSION_STATE=CONTINUE
