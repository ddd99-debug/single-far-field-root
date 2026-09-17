# WEB-B01 GOAL20 — 第2轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=2/20
TOTAL_ROUND_BUDGET=20
LATEST_LOCAL=WEB-B01-R026/v015_goal20_nonlinear_defect_checkpoint/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v014_goal20_secondary_bifurcation/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
LAST_VERIFIED_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47
LATEST_REMOTE=WEB-B01-R026/v013_spectral_residual_domains/RESULT.md
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 直接接续对象

第1轮新根的完整证明和原ZIP保留。此次没有重新求旧根或重证局部图。
已经建立非零幅度的实际场/两壁预测器，固定内壁Legendre第36系数=10^-6。
主要预测值 u≈1.545395612540543634866959，
z≈(3.0016113078168651+3.5484601989703430i)e-23。
这些是数值候选，不是新增物理零点或已认证的新源区间。

N=64是内壁系数个数，M=104和M=256是两个候选的出射修正项数；原平面波指数完整。
外壁以常数投影 P_uU=(ReU-(u/.1)ImU)/alpha 的实根定义，保留全部虚部m。
模型里的V是有限出射修正后的平面候选，不是已满足真实内壁Dirichlet的完整V。

冻结候选在 candidates/；全部非线性记录在 raw/predictor_history/。
数值算术与区间验算分开。一次M=104候选虽所解归一行约3.28e-40，
其真实内壁mu=1的ReU被区间严格包围在(-1.8583540e-13,-1.8583539e-13)。
提高M到256并重新校正后，所解行约8.61e-37，但ReU仍严格在(7.0223214e-29,7.0223216e-29)。
两份证书都证明候选场尚非完整双零场，不证明几何自身不可能支持真正原源零。

512位新验算器还覆盖所有实角：外根所在半宽10^-6实管，导数>0.9999997；
内位移绝对系数和<1.443e-5，合法嵌套和全外实根成立。它没有把外根实部零当复迹零。

## 第一未证步骤，而不是继续压低已解行

设r_-=Utilde|Gamma_-、Ftilde=Utilde|Gamma_+。真实物理残差准确为
F_actual=Ftilde-E_current r_-，E_current是当前非球内壁的完整outgoing传播。
必须估计整个r_-及其完整传播，同时恢复无限形状尾并消除全部低行/c_fin。
新的配点Jacobian还不是该物理算子的经验证逆。

Green通量必须保留内壁项：Im∫Gamma+ Ftilde conj(∂nu+ Utilde)=Im∫Gamma- r_- conj(∂nu- Utilde)。
不能在此套用第1轮“内迹已零”后的零阶失配消元。完整导数包括
DF_actual=DFtilde-(DE)r_- -E Dr_-，所有移动输出、DB/DQ与非零残差输运仍保留。

下一轮优先在已保存的非零预测器处进行这一配对解析域的整壁/无限尾验收。
没有被迫更换路线或人工处理的输入问题；也不应再找一个简化模型排除或重扫相容根。
若幅度验收失败，保存具体失败界再缩小有据的步长，不能以有限残差小值晋升。
本轮没有给新的全F=0证明，不能将其改写成纯平面波或已认证有限幅度继续。

## 发布与执行

本轮实际完整GitHub目录为48个读取/搜索类动作，没有仓库写入或PR更新动作。
未发送写请求、未生成新提交，没有服务端安全拒绝，未尝试绕过。
远端仍v013，不能把本地v014/v015当作已上传。后续恢复发布前再读真实HEAD，
只提交版本化新增与最新根入口，不把原round1 ZIP中的旧根入口覆盖当前入口。
原ZIP保留字节。区间重放属于同作者计算重放，不是独立审查。

CAMPAIGN_ROUND = 2/20
WEB_SESSION_STATE=CONTINUE
