# WEB-B01 HANDOFF — R026/v014_goal20_secondary_bifurcation

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
COMPLETED_RESEARCH_REPLIES=1
TOTAL_RESEARCH_REPLIES=20
BATCH_INPUT_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 已真正取得的新对象

不再只增加必要尾条件。本轮在原源 u∈(1.54534,1.54535) 认证完整低行行列式的
唯一简单零 u1；它不是旧 (.08,.09) 根的重算。完整高行 G( u ) 的128头预条件
加无限对角尾在整个区间可逆；200项、6次参数近似的全部漏尾和舍入均由标准库
512位向外 dyadic 区间计算包含。det两端严格异号、det'严格负、C00严格正。

随后已经把这个新根用于既有 R026/v001 的完整移动域图，而不重新制造图定理。
原球参考的合法相位域可具体取内角半径2、外角半径2/q、辅助球3a/4及正宽度log(3/2)。
全符号由原 alpha<0<beta 及多项式最高项占优排零。高行 G 的真实核为0；三条固定
多项式控制 Z_j=q^(j-2)(u1+i/10)P_j/(alpha/10) 完整覆盖余核。

全受控图 F=Z eta 保留3项失配。d=(eta1,eta2) 的源导数与本次完整 C 由一个
参考为I的解析可逆框架精确识别。源吹起 z=rho exp(i chi)，简单det零给(u,chi)
方向的非线性解析IFT；d=0后，实际壳层Green虚通量且ell0≠0强迫eta0=0。
因此已取得新的真实混合源解析双零壁分支，所有F及所有c_fin均为0，不只是切向。

原固定k,d、a_inc系数1、b_inc虚部1/10、出射性和两张完整声软边界均保留。
几何为真实非恒定的近球解析径向壁，严格嵌套、外域连通。与原旧小窗口分量是否
相连尚未知；不复用旧+2或全局取向。rho0只由收敛证明给存在，未数值化。
原纯平面波终端仍未得到；新rho≠0的混合源不能冒充p_d。

## 当前具体可恢复入口

RESULT.md 第3–5节是完整数值证书的分析，run1/secondary_bifurcation_certificate.json
给全部精确区间端点；certify_secondary_bifurcation.py仅用标准库，data/含全部近似
数据，generators/含生成代码。第6–8节是新的完整非线性分支及物理恢复。
既有完整图及其四份承重全文在sources/、dependencies/保全，没有运行旧程序。

下一轮应使用这个已全零的新分支，攻实际有限幅度继续或原源紧化端点；方法仍自主。
不得将存在rho0当作一个已认证十进制步长；不得将新根自动归入旧全局分量。
若新分支更不利于终端，应基于实际导数或端点机制选择已有分支，而非只比较u大小。
当前首个终端义务仍是一个全零分支到合法alpha=Uc=0端点的真实延续与几何控制。

## 发布与审查分开

PUBLISH_STATUS=NOT_PUBLISHED。当前完整GitHub工具目录仅暴露48项读取/搜索动作，
没有仓库写入或PR更新动作。本轮没有发出写请求或服务端安全拒绝；没有换接口绕过。
本地LATEST/HANDOFF已更新并不等于远端更新。实际末次远端状态在
publication_v014_goal20_secondary_bifurcation/REMOTE_STATE_READBACK.json。

两目录区间证书重放字节一致是同作者计算重放，不是独立审查。原图母证明仍须
真正非作者检查。旧根/二阶solver、RH、Rethlas/Horizon/Lean均未运行。

CAMPAIGN_ROUND = 1/20
WEB_SESSION_STATE=CONTINUE
