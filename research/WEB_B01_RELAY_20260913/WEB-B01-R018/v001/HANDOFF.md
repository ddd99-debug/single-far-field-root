# WEB-B01 HANDOFF — R018 / v001

BATCH_INPUT_HEAD = 14a6f1dacc70c8e96cc5f12143c38cfeb50be992
HISTORICAL_SOURCE_HEAD = 4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH = author/web-b01-relay-20260913
DRAFT_PR = 94
EXECUTION_MODE = WEB_CHAT_RESEARCH
MATHEMATICAL_STATUS = AUTHOR_CHECKED_CANDIDATE
LOCAL_RH_ACTION = NONE
INDEPENDENT_AUDIT = NOT_RUN
CANONICAL_PROMOTION = NOT_PERFORMED
ORIGINAL_GOAL = UNRESOLVED

## 数学入口

R015活跃目录继续为WEB-B01-R015/exported_v001_20260914/，不重新比较、不修改两份旧正文。最新新增为R018/v001/RESULT.md；R017原增长候选保留。本批不从一般匹配极限再重复构造局部图，也不重新压低旧数值残差。

固定同一实际合法几何，解三条原整源的真实内障碍物响应。其完整外迹给3x3物理Gram T，原源c=(1,u+i/10,x+i y)满足全双零壁当且仅当Tc=0。完整两墙符号是c*H(w)c；原固定虚部使其只含八个提升单项式(1,u,u^2,x,y,ux,uy,x^2+y^2)。八个完整实际函数的圈Gram G精确检测恒等退化GV=0；没有有限角模或额外许可入射。

C039已有点/仿射线源纤维分类直接复用，不再计新。新主结论：若确有同一两墙的实际原源线，则D_t为次数至多2的完整函数多项式。整线恒等退化之外，坏时刻至多两个。在每个这样的坏内点，D_t=(t-tau)^m K_t，m=1或2、K_tau非恒零；选一个合法圈避开K_tau零点，两侧同圈非零且有kappa|t-tau|^m/2下界。

整条源路径的全壁零和出射条件已由实际线性叠加精确成立，因此不求坏点处的两墙逆也能穿过。两侧整数Fredholm指数相同，但没有跨非Fredholm点构造全局取向线或搬运+2度数。u必须仍留原J内部；z在参考非零时可局部保持非零。

整线都坏的进一步约束：若两场内法向的实相位向量在亚纯函数域独立，则其内外法向必须共享同一个实系数亚纯转移因子。由实际W_minus及X_cross均非恒零即可排除整线都坏，但这两项尚未在未知极限测定。

## 明确未证

未取得目标有限极限的实际T、G数值或非单点源纤维；没有普遍排除整线都坏，也没有排除孤立源纤维处的恒等退化。R002谱二重区会排除含非零z的同墙源线，本稿不声称在旧小基点域找到了新线。

根本没有合法匹配域、孤立圈零、恒等退化、原控制有限秩损失与u到端点仍分开。无新原源数值物理点、无|z|无界、无原题终端。

下一实际工作先用目标极限的完整源响应判断纤维是孤立还是线。确有线时，三项完整符号系数决定整线退化/有限坏点并可使用本稿穿越；孤立时不能套用，须回到匹配域或同一PDE的相位障碍。新的八单项式检测只需一个合法环带，不额外要求R017的2L轮廓。

## 检查与发布

新代码verify_source_pencil.py、INPUT、全部run1/source_pencil_checks.json、checks.txt和REPLAY均保存。代码仅核对新的形式多项式、Gram/Parseval及穿越因子；测试矩阵不是实际PDE数据。只对R016/R017旧正文哈希，没有运行旧solver、RH或独立审查。

R017未发布的原核心按原字节准备随本批补传；成型R018同批提交。真实成功状态只由分支更新和固定SHA回读建立，不能以本HANDOFF、孤立blob或未挂分支的commit自称已发布。R003–R007旧链仍未全部远端归档，本批不扩成全档案工程。

WEB_SESSION_STATE=CONTINUE
