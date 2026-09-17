# WEB-B01 GOAL20 — 第3轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=3/20
COMPLETED_RESEARCH_REPLIES=3
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v016_goal20_full_dirichlet_correction/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v015_goal20_nonlinear_defect_checkpoint/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
LAST_VERIFIED_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47
LATEST_REMOTE=WEB-B01-R026/v013_spectral_residual_domains/RESULT.md
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 已关闭的具体义务

固定v015的M256候选，不重新拟合场或几何，不重新求根。完整Chebyshev-l1区间运算和径向
Cauchy尾给整个内壁缺陷 ||r_-||<9.083e-29；不是此前mu=1单点或过采样。

对这张真实非球内壁，取G=exp(i|x-y|)/(4pi|x-y|)、lambda=1/(2a)。
V密度=双层+lambda单层，外迹B=I/2+K。真实核为exp(il)/(4pi)[it+(lambda-t)/l]，
t=((y-x)·nu_y)/l²。全部角导数和法向弦比界给||2K||<.822、||B^-1||<11.201。
所以varphi=2 sum(-2K)^j r_-在C0收敛，W=Vvarphi确实出射且整个内迹为r_-；
U_actual=Utilde-W是原固定q的真实内Dirichlet总场。无穷积分级数是构造定义，
其有限截断误差明确，但本轮没有数值计算这些积分迭代或密度傅里叶系数。

整个外实管有||W||<1.503e-28、||grad_y W||<1.911e-28。
另以完整Chebyshev代数验证原候选外实根和全部复迹，||Ftilde||<6.044e-39。
校正后按真实场在候选根的径向相位重新取外实根；位移<2.293e-26、合法光滑嵌套，
其完整真实外迹<1.503e-28。这个上界既不证明外迹为零，也不证明它非零。

## 原源与严格状态

原u,z和内壁64个系数完全固定，u约1.54539561254、z约(3.0016+3.5485i)e-23。
未取得新F=0或全部c_fin=0，不称新的双零壁点；未认证与v014分支的指定幅度连接。
第1轮定性存在性不回滚。原平面波端点仍远未达到，不把小混合源结果当终点。

## 下一可执行入口

RESULT §5给实际内问题的完整构造及有效逆，§6给全角真外迹包围。
现在可以从真实内Dirichlet场而不是配点场出发，处理全部高低外迹/无限形状尾。
优先取得当前移动匹配复域中的误差与导数包围，再联合验证全部低行和幅度条件。
实管C0/C1小量不能无证成为带q^-n放大的匹配解析小量。

变形时应使用 Dvarphi=B^-1(Dr_--(DB)varphi)、DW=(DV)varphi+V Dvarphi，
连同外点评价和输出项。层势B不是谱通量B_R。内迹已精确零后真实Green虚通量右内项为零，
但不能以此删除整个剩余F或全部c_fin。

## 可重放材料

certify_full_trace.py为标准库完整验算器，输出所有Chebyshev整数中点和全局尾误差。
INPUT绑定M256原字节、v014冻结常数/区间辅助代码、v015原点证书和全文。
run1/run2 raw及标准输出逐字节一致；verify_enclosure_algebra.py另核对新代数实现。
两次都是同作者重放，不是独立审查；旧root/predictor main、RH均未运行。

本轮GitHub完整可用目录48项动作仍没有仓库写入或PR修改接口。没有发送写请求、
没有服务端安全拒绝、没有绕过。结束PR回读HEAD仍c5e6f...且Draft未合并。
本地LATEST/HANDOFF已更新不代表远端更新，v014-v016发布待办仍须保留。
完整本轮ZIP携带第2轮原ZIP字节，旧历史全链不被声称完成。

CAMPAIGN_ROUND = 3/20
WEB_SESSION_STATE=CONTINUE
