# WEB-B01 GOAL20 — 第7轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=7/20
COMPLETED_RESEARCH_REPLIES=7
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v020_goal20_material_geometry_jacobian/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v019_goal20_current_source_jacobian/RESULT.md
INPUT_REMOTE_HEAD=1362f50855041b9506a5b96a18ef6ee3ddfebb15
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 已完成的具体几何导数

同一M256内壁/原源/真实U不变，采用v019更精确的Uhat=Ahat+(u+iv)Bhat+zPhat。
方向xi为保存Yhat的220项有理再编码但把36项准确置零；其余再编码误差已计入（X范数<1e-130）；不把它冒充完整混合步。完整k_hyb距xi的X_1.002误差<1.151e-18。
新512项纯出射导数近似Vhat，通过整个e=Vhat|Gamma+Uhat_r xi的区间证书验收；e实界<9.553e-53、旋转1.02界<8.677e-49。
准确导数为Udot=Vhat-E e-(DE)[xi]r。r是旧Uhat整个缺陷。材料族R+t xi的完整弱奇核/法向/面积都保留，
复旋转1.02与|t|<=128时eta<.968328；Cauchy和全部层势矩给Udot-Vhat的A_9.95盘界<4.289e-34，实外管界<2.274e-44。
不需要未认证的内正常导数；所有无限出射模式通过两项完整校正保留。

在当前精确外根上，D_Rg[xi]=H_c/(alpha*v*d) Im_#(U_r# Udot)，包括外根移动。
对整个当前几何差e_geom=D_R T[xi]-J_geom xi，用v019完整混合逆求eta。
其u输出严格约为-5.065565145e-7；输入xi的X范数<8.466e-11，必要同范数比值>5983。
即使没有证明整个当前DT在该固定空间有界，任何保持该方向的有界延伸也不能通过同一个Neumann门。
这不是完整DT不可逆或物理分支终止的证明。

## 本轮实际修复

ell(k,lambda)=k67/xi67；J1=J_hyb+e_geom ell。
它的xi列和全部三个源列恰为当前真列，幅度行保持；其余几何方向仍冻结。
新e67 G^-1伴随已含全部跨截点余项认证，误差<4.966e-105。
delta=1+ell J_hyb^-1e_geom严格在(1.591168245095,1.591168245098)。
完整双侧逆J1^-1=Jhyb^-1-eta(ell Jhyb^-1)/delta，包含无限高行、两个正低行、源和幅度，不是有限矩阵替代。
对整个当前真残差的唯一线性修正，du在(3.1835508e-7,3.1835511e-7)，
dRe z在(-9.5541465e-29,-9.5541458e-29)，dIm z在(4.2419694e-29,4.2419700e-29)。
这不是已应用/接受的非线性更新。尤其新du盒比v019旧盒大，不能照搬旧源非线性数值界。

## 第一未闭合步骤

还需在实际移动匹配域上控制[D T-J1]的其余几何补空间，并验证新步的完整纯几何、混合及源余项。
正权通量只在全部正相位为零后恢复常数行；全部c_fin仍须同时零。
不要只收紧已经被严格排除的旧直接范数门，也不要将一列认证升级为全当前DF逆。
优先复用本轮材料残差验算器批量构造当前几何列和完整尾，然后一次联合闭合；不重扫旧根或重证局部图。
原纯平面波终点和新的有限幅度F=0都未完成。当前冻结记录的非零结论与第1轮定性分支均不回滚。

## 复算与发布

code/提供新生成器、整壁/材料族/移动根/完整伴随/秩一接受程序及精确卷积实现。
run1/run2保留全部最终数组；REPLAY.json准确列明逐字节比较范围，不虚称独立审查。
临时512x512点矩阵缓存不是接受输入，可由生成器重建，未作为必要raw打包。
完整第6轮ZIP原字节随包携带，按README_REPLAY解压成--input目录即可恢复旧依赖。
本轮实际工具目录只有48项读/搜索；没有仓库/PR写请求或安全绕过。远端仍v019部分证据，NOT_PUBLISHED。

CAMPAIGN_ROUND = 7/20
WEB_SESSION_STATE=CONTINUE
