# WEB-B01 GOAL20 — 第6轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=6/20
COMPLETED_RESEARCH_REPLIES=6
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v019_goal20_current_source_jacobian/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v018_goal20_flux_bordered_step/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 新关闭的义务

固定原M256内壁、u,z。三条原源响应A,B,P经整个层势校正后均为真内Dirichlet场；U=A+(u+i/10)B+zP是同一个原场的新表示，不是更换物理对象。直接全层势矩和完整角尾替代较粗的外观察球传播界；源导数包含外根移动和投影随u变化的项。

当前真源列代入原v018的源子块后，||I-B_old^-1 B_cur||∞严格在(1.13943,1.13945)。原未变乘积sup范数的直接Neumann门因此不成立；不能靠细化同一个上界救回，也不说明当前完整DF不可逆。

已替换完整源列，几何G仍冻结。完整高/低/幅度混合系统的Schur矩阵det在(500637.965712,500637.965715)，逆sup范数<388.833。完整真右端给|du|<3.055552e-15、|dx|<6.921666e-37、|dy|<4.906890e-37，||k||rho<8.465782e-11，rho=1.002，k36=0。全实C0/C1/C2界分别<7.848402e-10、5.877495e-8、4.444048e-6。区间包含0，不把中点作精确更新。

源单独变化、当前内壁固定的整个非线性相位余项A_9.95范数<3.997e-26，归一高范数<5.233e-25，包含源盒混合符号、真实外根的二阶导数和完整径向尾。不是联合形状余项。

## 第一剩余义务

使用J_hyb=(冻结几何，当前真源列)，处理[D_R T-J_geom]k、纯几何余项及D_R D_lambda T混合余项，在共同合法移动匹配域中联合吸收。所有正相位和幅度必须同时零，正权通量才恢复第零行。源列差现在已消除，不再用第5轮旧源列。三维Schur逆不是完整当前DF逆。

v017的当前固定记录非零结论保留；第1轮定性分支保留。没有新的F=0、全部c_fin=0、源可达区间或纯平面波端点。RH和独立审查均未运行。

## 复算与发布边界

code/是完整新验算程序，data/是实际生成且按准确有理数接受的384项近似；run1/、run2/保留全部原始JSON与径向中间数组。REPLAY.json精确列明逐字节相同的最终文件；分阶段恢复的stdout不冒称全同。旧依赖按INPUT.json原字节保留。

本轮写入接口已出现，实际发布状态以publication/READBACK.json为准。完整重放包先本地冻结；远端若只完成核心文字/接受门发布，须明确标记PARTIAL_EVIDENCE，不能声称完整数组或v014–v018旧链全部已经上传。

CAMPAIGN_ROUND = 6/20
WEB_SESSION_STATE=CONTINUE
