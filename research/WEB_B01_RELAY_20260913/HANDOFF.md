# WEB-B01 HANDOFF — R025 / v002_nonelliptic_domain

BATCH_INPUT_HEAD=f35a8e914cf59d8bfcdfacf6a1c2f3c45d80ff17
PUBLICATION_PARENT_SEEN=f880f343e7fa2a3e861fb7d76be75f2b48b339f6
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
LOCAL_RH_ACTION=NONE
INDEPENDENT_AUDIT=NOT_RUN
CANONICAL_PROMOTION=NOT_PERFORMED
ORIGINAL_GOAL=UNRESOLVED

## 本批新增与并发重叠分开

R025/v001_jordan_index已独立冻结一般Jordan目标的完整指数/面积去核及真实outgoing去核，得到无需近球小性的全载荷匹配。在发布前发现远端R024/v001也已取得相近核心；该重叠不作为相对于新远端的重复进展。v001及全部raw/代码不改，v002明确增加一个严格不被其标准椭圆G0/G2覆盖的合法响应类。

本版R025/v002_nonelliptic_domain为最新完整RESULT。直接引用同批v001的全算子证明，原字节也在本版sources。真正新实例：c=2/5、exp(tau)=6/5，R_-=1+mu/2、R_+=(11/10)(1+mu/2)。整个实角间隙>=1/20，辅助c球严格内含。相位方程F_e(w)=w/[1+e x(w)]=K exp(i alpha)以完整二次式反解，e=t/2，K为3或33/10，0<=t<=1。根号实部>=5/12、分母模>=7/20，单位圈像上界2<K；故整条几何路径有正规相位Jordan圈。R和真实法向metric在正确内部均无零，由辩值原理与完整同伦证明，不是角采样。

因此这整条有限幅度、非球双壁路径上的全部出射Dirichlet响应及逆存在且连续，一致逆界只证存在。它不是物理双零壁路径，原源F未证明为零。

## 为什么这个域比标准椭圆条件严格大

端点R=A(1+mu/2)在mu=-2为零。任何闭标准E_H要满足R无零，必须cosh H<2。此时外圈相位最小模<=正实点相位<(2+sqrt3)/(2A)<2/A，而实单位圈相位最大模=2/A。故不存在任何H,K同时满足并发R024的G0与G2。不能通过再调一个标准宽度修复。

实际相位Jordan内部却避开该零。内端正实边界mu=2+2sqrt39/3>6，说明标准左右对称椭圆包络会添加原正确域外的零。这是纯几何域障碍，不是符号退化或PDE无解。

## 下一实际箭头

未知零分量是否取得这种几何相位域仍未证。现在可在较宽非椭圆域上使用全载荷响应，但原实两墙失配/符号、全部有限失配为零、全尺度闭合和跨圈/全局取向仍要分别证明。没有把R024_phase_scale的局部好圈定理自动移到这个大类。u端点、|z|无界和|u|/|z|趋零仍开放，原系数一平面波终端未完成。

## 字节与发布

v001完整14文件与v002完整核心同时保全；v001原稿/代码/raw和旧R015选择不改。远端另版R024/v001不覆盖。旧来源复制只声称复制准确全文，不声称R021--R024全部历史raw都已归档。此次实际发布由publication/READBACK.json确认，blob或独立树不算发布。

新v002标准库脚本仅检查二次相位、严格全域/全路径预算和椭圆不可能性代数；raw/stdout在新目录同作者重放逐字节一致。没有运行旧solver、PDE离散化、本地RH或独立审查。

WEB_SESSION_STATE=CONTINUE
