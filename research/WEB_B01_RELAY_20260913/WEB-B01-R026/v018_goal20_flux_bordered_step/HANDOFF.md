# WEB-B01 GOAL20 — 第5轮检查点

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=5/20
COMPLETED_RESEARCH_REPLIES=5
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v018_goal20_flux_bordered_step/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v017_goal20_paired_complex_correction/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 新完成与不能混淆的状态

v017当前真场的冻结点仍严格不是双零壁。这里不覆盖其候选数据，不把已知非零系数删掉。
本轮把其真实外实根上的Green身份准确写为 int J d m=0：F=(u+i v)m、J=R²+|grad R|²、
d=P_u U_r>0。完整切向项为实，准确相消。冻结相位g=H_c m的H_c实段严格负，故正权int w g=0。
全部正阶相位为零当且仅当F=0，零阶受其余全函数控制。离零导数仍含int(Dw)g。

然后解的是完整冻结相位喷射模型，不是当前DF：全部高行+低行1,2+原源delta u,delta z+
固定delta kappa_36=0。完整三维Schur块det在(797815447,797815450)，逆sup范数<3.548562。
220项近似只作数据；四列无限残差和三条完整伴随误差已包围，不重跑旧根。

保留W的线性outgoing系数结构及外根非线性误差后，完整模型给
 |1e17 delta Re z|<3.230317e-12，|1e17 delta Im z|<2.096236e-13，|delta u|<1.138828e-9，
 ||delta kappa||_(rho=1.002,sup)<2.738129e-10。
实C0/C1/C2全尾界分别<8.003630e-10、6.280821e-8、8.203816e-6。
这些源区间包含0，不能把中点称为已知真修正；完整增量通过真实右端与收敛算子唯一地定义。

更新后的内壁/原源可接纳性已证明：Re znew>0，幅度仍10^-6，全内层势压缩<.821484，
逆<11.203427，新的真实内Dirichlet场可由完整层势级数定义。原外实管里的投影根唯一且合法，
径向导数>.9999989。尚未计算新整个外复迹，不能称新零点或残差确实下降。
旧M256文件仍是旧候选；本次没有生成一份虚假的“全部更新系数精确数值”。

## 下一必须关闭的义务

设T为当前实际内问题、精确外实根后的全部正相位与幅度。J_model是本稿完整预校正，
已解J_model Delta=-T(current)。仍缺
 [DT(current)-J_model]Delta 和 T(current+Delta)-T(current)-DT(current)Delta
在同一合法移动匹配尺度中的有效界，并使完整迭代收敛。
下一步直接用包含整个内Dirichlet校正的当前Jacobian有限头和完整尾，不重求相容根。
层势导数、源u投影导数、外根移动、(DC)F及谱的(DB_R)F、(DQ_R)F全部保留。

这里的u列是冻结球面K_u kappa^c-R_u z^c的导数，不能被改写成当前非球源导数。
现有内问题逆、三维Schur逆、正通量身份都不单独证明当前DT可逆或所有c_fin=0。
原纯平面波端点仍需消去辅助源并保持不同合法几何；本次依然是混合源附近。

## 第5轮短决策

启动后已有新混合源定性分支、指定非零幅度的真实场与复域。本轮又把源/幅度/全部正低行
加入有效预校正。仍未取得新的有限幅度F=0验收。下一轮的评价门是当前导数和完整非线性
闭合，而非一个更小残差或另一个冻结根；本轮完整检查点已保存，数学继续，无需用户改路线。

## 可重放与发布

certify_flux_border.py为标准库接受门；structured_forcing.py与step_admissibility.py对应新估计。
INPUT_FILES.sha256锁定准确原件与近似数据；运行前核验。run1/run2的完整raw和stdout字节相同。
新生成器可重放且近似JSON逐字节相同；这仍是同作者检查，不是独立审查。
原实际生成器与诊断日志保留，便携入口不执行旧root或旧两壁预测器main。

当前48项GitHub工具无仓库/PR写入动作，未发送写请求，无安全拒绝/绕过；未发布不阻塞本轮数学。
原branch和PR94未修改。最新远端事实在publication_v018_goal20_flux_bordered_step/REMOTE_STATE_READBACK.json。
本检查点携带完整第4轮原ZIP，递归保全第1--3轮原包；不声称全部早期历史归档已完成。

CAMPAIGN_ROUND = 5/20
WEB_SESSION_STATE=CONTINUE
