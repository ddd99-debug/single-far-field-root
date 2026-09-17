# GOAL20B 第6轮交接：outer_continuous_nodes_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=6/20
COMPLETED_RESEARCH_REPLIES=6
TOTAL_RESEARCH_REPLIES=20
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
DIRECT_PREDECESSOR=GOAL20B_20260916/inner_geometry_transport_v001
LATEST_RESULT=GOAL20B_20260916/outer_continuous_nodes_v001/RESULT.md
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
WEB_GITHUB_MODE=READ_ONLY
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
ORIGINAL_TERMINAL=UNRESOLVED
```

## 同一物理点、另一明确比较对象

第一批第9轮原无限算子定义的 P_* 未更新。原混合源、固定 k,d、源中心、Legendre36 幅度10^-6、
完整内迹零与完整外迹严格非零均保持。没有生成新物理步或新的许可入射。

本轮计算对象是第5轮明确构造的 Bg：原192项系数、保存的准确十进制源 ug,zg、原准确 a,b,alpha,beta。
它的完整投影根 hg 满足 P_ug Bg(b+hg)=0；不是复外迹零，更不是双零壁。
不得把 Bg 或它的根改称原真场 U 或真根 h_*。

## 本轮已经完成的评价通道

1. 旧1024标签的比较根位置已全部包围：513个标签直接完整区间评价，511个以系数实结构反射补齐，
   额外支付实际保存节点的反射不一致。不是只抽查半圈，也不是1024次独立直接求值。
   最终原始记录给 max|delta w|<9.465e-33、max|delta r|<5.177e-33。
2. Bg完整函数使用真正球Hankel递推、整个平面指数及完整辅助径向Taylor余项；
   不是给旧有限Taylor/节点公式直接盖章。m,d,Hc,Qr,transport,g单独保留1024份区间。
   数据误差全是上界，未声称各误差实际非零或达到该上界。
3. 对这个显式 Bg，取得同一个 hg 在 A_10.7 的根：||h||<=2e-7，
   eta<1.396378e-7，q<.022793796，eta+q*r<1.441966e-7<2e-7。
   与第5轮 hg 的识别使用整个径向盘上的导数缺陷小于1。没有给真实 h_* 扩域。
4. Bg根的相位环带 .5<=|zeta|<=1.07 已合法化。原 Q=1024 的全正/负混叠用于
   固定的259个原 J=[I;-X]试探（出射支持0..255），不是任意临界无限高输入。

完整外行写作

    K=Hc*beta*P3+(Hc*Qr+transport)/d,
    Cs=(K/alpha-beta*v*P3)*m,
    G(V)=Hc*I(V)-K*P(V)+Cs*dotu。

原源、m*dotu、chi*g'及外根角全导数全在式内。预条件外测试取原Rhat/Y精确点积，权仍为
Wfin=diag(8I128,I128,1e6,100,10)。字段P3从真节点到旧节点的变化亦另行支付。

准确记录表实现 A_tab 的定义很重要：它用记录的背景标量，但试探函数和a,b,alpha,beta、单位根FFT权准确。
它不等于旧771维机器数组。A_g是对应Bg比较根上的完整连续外贡献。

    ||A_g-A_tab||infinity <0.007020696766 <0.007025<0.01。

分项原始上界为

    节点背景数据 .0070206692942693799...；
    试探及P3节点移动 2.0334186171819382e-10；
    固定试探的连续双侧求积 2.7268082548934732e-8。

该数是新的外部连续评价通道，不是总eta_center。此前0.232没有改变或重复计入。
外驻定右端同时保留 -g-G(V_xf)，新通道<1.321e-12。
它不修复第3轮原背景右端<1.236e-8及其未过的1e-9试设预算，也不是完整高右端反馈。

## 第一未闭合义务

已有链到M_ic：内几何/source/幅度在保存中心，外行仍在原真根/源。
本轮链从Bg比较根/source开始。以下段不能省略：

    M_ic外部 -> Bg比较根/保存源外部：完整Schur行转移尚未验；
    Bg连续外部 -> 本轮准确记录表实现：本轮已验<.007025；
    本轮记录表 -> 原机器数组：旧舍入常数/函数评价/FFT算术尚未验；
    内连续相位和物理幅度 -> 原数组：连续求积/评价仍须验收。

原完整

    r=C-DX, s=B-YD, S=S_stat-sD^-1r,
    r_f=f_H-Dxf, f_eff=q_stat-sD^-1r_f

继续保留；128高块逆22.318没有升级为完整Schur/DF逆。
不得把有限试探求积证书当成全部伴随尾证书；第一批第19轮固定节点无限延伸无界的结论不受影响。

下一步使用已验证的连续比较根/节点及记录表定义，处理剩余真根-source桥及真实反馈；
不再重复求这1024标签或重拟合背景。线性以后仍需合法移动域的非线性闭合及原平面波出口。
保留所有c_fin、(DE)r、g'Dmu、(Dw)g、源—几何混合和DB/DQ。

## 实际复算与导出

15个成功直接节点块覆盖0..512。仅8个预定标签0,64,128,192,256,320,384,512作第二次直接评价，
每个标签全部字段相同；没有声称全513直接节点两次运行。
聚合/反射、259行评价、完整有限求积和2715项有限有理回归的四份最终JSON及各自stdout/stderr
两次运行逐字节一致；聚合重放复用同一直接节点记录。
这些是同作者复算，不是独立PDE审查。完整数字以最终raw为准，不以中途叙述或显示数为证书。

新包装只导出WEB_GIT_PAYLOAD_V1；直接前轮依赖原字节附带，旧已发布文件按固定提交/路径/hash引用。
不嵌套旧ZIP，不新建发布器，不读权限，不写GitHub，不恢复RH。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=6/20
WEB_SESSION_STATE=CONTINUE
