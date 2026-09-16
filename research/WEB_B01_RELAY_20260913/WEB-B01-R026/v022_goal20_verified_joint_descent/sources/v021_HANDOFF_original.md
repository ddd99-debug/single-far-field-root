# WEB-B01 GOAL20 — 第8轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=8/20
COMPLETED_RESEARCH_REPLIES=8
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v021_goal20_joint_material_step/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v020_goal20_material_geometry_jacobian/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
LAST_VERIFIED_REMOTE_HEAD=1362f50855041b9506a5b96a18ef6ee3ddfebb15
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 本轮闭合的具体义务

接续同一个准确Delta1，不另选区间中点。它满足J1 Delta1=-T(current)，但J1不是全部当前DT。
用五条完整G逆列重建整个几何k，在X_1.0033中给512项区间多项式和<1.748e-23完整尾。
全实C0/C1/C2界<7.313e-10、5.397e-8、4.072e-6；k36=0准确保幅。
源增量仍为第7轮约du=3.18355e-7、dx=-9.55415e-29、dy=4.24197e-29的算子定义值。

新材料曲线R_t=R_current+t k和原源u+tdu,z+tdz同时变化。旋转半径1.003、|t|<=1024下
整个层势算子压缩<.867167；输出A_9.92、径向盘10^-4有有效传播界，qH>1.00052556。
不再要求未知新尾在旧旋转半径1.02中全纯。

新512项一、二阶纯出射近似只作待验数据。完整材料缺陷
r_t=r0+t e1+t² e2+t³ r3(t)，保留Uhat_r k、源残差、全部几何—源混合与原r0。
e1<3.478e-17、e2<6.814e-24、r3<8.800e-25（完整代数/旋转范数）。
真正U_t=Uhat+t Ahat1+t²Qhat-E_t r_t，整个内迹为零且保持原源和出射性。
准确Euler余项为Qhat-(E1-E0-E0prime)r0-(E1-E0)e1-E1(e2+r3)，其A_9.92圆盘界<2.961e-13。

对同一U_t重解整张外壁实根，投影的u依赖不删。整个根位移A_9.92范数<4.954e-8，
根映射Lipschitz<.000497。完整联合相位Taylor余项<5.596e-8，转换到X_1.0003高行后<5.047e-6。
另逐项验证新路径的R025域输入：K=1.0003/a、c_aux=.9999a、exp(tau)=1.00019997>1，
两端完整Jordan圈和正常平方单位合法；实际全根实导数正、Hc实段负，正权通量继续适用。

## 当前不可升级的状态

没有新F=0、没有全部c_fin=0、没有新的源可达区间或纯平面波终端。
现在整个Delta1的联合域前件已成立，全部材料/外根Taylor余项已有有效界，
但[D T(current)-J1]Delta1在剩余几何补空间仍未取得足够小的联合界。
新的余项上界本身也没有证明收缩；不能从一个较大的上界推断实际余项很大或分支不存在。
原M256冻结点的非零结论、第1轮定性混合源分支及其作者候选状态都保留。

下一接受门应是(完整当前几何作用差)+(新联合余项)在共同移动尺度中可吸收，
并同时满足全部正相位与幅度，之后才由正权通量恢复常数行。
不要再重扫根、只替换一个小矩阵或把可接纳路径叫作双零壁路径。

## 复算与保存

正式raw入口为run1/reconstruction、joint_material、joint_root、phase_domains及ACCEPTANCE。
run2在新目录重算，20个共同最终JSON逐字节一致；原点近似生成器只运行一次，不声称其重放。
联合材料阶段前台超时后按同输入中间数组恢复；stdout不声称全部相同。
可选reconstruction_refined只是同一准确步的更窄标量包围，不是另一物理更新，非正式材料证书前提。

完整第7轮ZIP原字节随包携带，包含第6轮及其必要旧依赖。局部point矩阵缓存不作为证书输入，
可由生成代码重新建立；最终近似系数、所有验算代码、完整数组和尾证据均保留。
本轮当前GitHub接口仅读，没有写请求/新提交/服务端安全拒绝或绕过。
远端仍第6轮v019的部分证据发布，不能把本地v020/v021叫作已发布。

CAMPAIGN_ROUND = 8/20
WEB_SESSION_STATE=CONTINUE
