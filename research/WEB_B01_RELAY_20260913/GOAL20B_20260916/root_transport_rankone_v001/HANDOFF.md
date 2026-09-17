# GOAL20B 第8轮交接：root_transport_rankone_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=8/20
COMPLETED_RESEARCH_REPLIES=8
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/source_covariance_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
LATEST_RESULT=GOAL20B_20260916/root_transport_rankone_v001/RESULT.md
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
ORIGINAL_TERMINAL=UNRESOLVED
```

## 原物理点没有更新

仍是第一批第9轮原无限算子定义的P_*，不是保存中心或参数中点。原固定k,d、源中心、混合源和
Legendre36物理幅度保持，内迹精确零、完整外迹严格非零。没有新F=0、c_fin=0或纯平面波出口。
所有继承PDE证据仍是作者候选。没有独立审查、RH、旧求根、节点重算、密度/场拟合或旧逆的重算。

## 本轮准确完成

比较源lambda_g已由第7轮对齐。令R_t=b+h_*+t s、s=h_g-h_*，只作为同源比较路径，不是物理零路径。
整个路径的径向管仍在|r-b|<3e-10，Bg的完整投影径向导数满足|1-d|<.00033。

对固定试探V，定义（偏导保持r固定）

    a0=H I V+Hdot m, Hdot=-beta v P3 dotu,
    J0=P V-m dotu/alpha,
    c0=H m_r/d, e0=(H'm+H m_mu)/d。

完整移动外行与相位Jacobain合并后，连续系数为

    C_k=K^k/(2pi i) int w^(-k-1)
      {R^k(a0-c0J0)-S R^(k-1)(a0 R'+e0J0)}dw。

再对比较根微分并在闭轮廓分部积分，得到

    d_t C_k=K^k/(2pi i) int w^(-k-1)R_t^k s E_k dw,
    E_k=a0_r-(c0J0)_r-k c0J0/r
       +(S/r)(a0_mu-(e0J0)_r)-(k-1)S e0J0/r^2。

R'和s'准确消去，但全部背景、源及移动项仍在E_k；不是一个忽略高阶余项的线性近似。
该核用于整个t∈[0,1]积分。原负Laurent频率一直保留，未改相位水平或物理空间。

由m_r=beta f3' P3+(m_rem)_r，f3'(b)=1，可准确抽出原dotu列的

    -beta^2 v P3^2 dotu。

因此在原有限权和原全部259行/试探下

    Delta A_root=nu e_256^T+E_root,
    nu_i=-10^6 beta^2 v sum_(k=1)^258 p_i,k K^k/(k+1)
      [w^k]{P3(x(w))^2[(b+h_g)^(k+1)-(b+h_*)^(k+1)]}。

nu是同一个未知根差的准确连续矩，不是新自由控制，未数值评价，不能丢掉。

实际接受：

    ||E_root||inf <= .10839093694336197994... <.108391。

这控制整个259x259余项；在dotu=0的原258维输入子空间上就是完整根转移界。
第7轮已知通道和第6轮外部连续评价与本轮连接后，准确符号是

    A_phys-A_tab+nu e_256^T=E_old-E_root+(A_g-A_tab)，

其已知右侧范数上界

    .35418389146917857697... <.354184。

不能把这个数登记为整个eta_center：左边的nu e_256^T未去掉；A_tab也不是机器数组。

## 未通过/尚未计算，须原样保留

未分解的合法根转移主控约8033.075026，未达到试设.5分配。这只是大上界，不是实际误差下界。
nu_256只得到约[-1477.825662,1477.825662]的对称模包围，不能认证1-nu_256无零。
没有使用一个缺少分母证明的Sherman–Morrison逆，没有认证总根转移的小扰动门。

原x_f的dotu为0，不受抽出的单列作用；相位右端和算子作用的完整根转移另有

    ||Wfin^-1 Rhat(q_g-q_src)||inf <1.116e-5。

它很保守，不是Newton步，也不修复旧1e-9试设预算。没有将任何中点施加到物理点。

## 第一未完成义务与避免重复

优先处理nu的有符号连续矩及它与原源列、候选预条件器的相容性；或者在保留同一源约束的情况下，
把该准确列纳入新的可靠预条件。不能只继续压低已经小于.12的余项。
已明确的根变分核和所有圈/模/行上界不需重做。不得把nu误当许可可调控制或直接令dotu=0完成原问题。

随后/同时仍有内连续相位与物理幅度到数组、准确记录表到机器数组、完整r=C-DX、s_dual=B-YD、
r_f及s_dual D^-1r、s_dual D^-1r_f。现有22.318是原高块界，不是全Schur/DF逆。
非线性合法域、全部c_fin=0和纯平面波端点仍未解决，保留(DE)r、g'Dmu、(Dw)g和DB/DQ。

## 实际保存

INPUT_FILES.json列18项原字节；真正前轮直接依赖随增量携带，四个已发布旧文件按固定SHA引用。
接受程序有限终止，只调用继承的标量/数组原语。46项必需严格比较通过；另有1724项有限精确回归。
两个false状态（未分解分配、秩一单位充分门）不被all_required_gates_pass覆盖。
完整两次新运行及输出字节一致性见REPLAY.json；只保留一套完整数值JSON与两次日志，未丢失数值内容。
这是同作者检查，不是独立审查。没有GitHub写操作或发布工程，待本地唯一发布者处理。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=8/20
WEB_SESSION_STATE=CONTINUE
