# WEB-B01 HANDOFF — R026 / v008_adjoint_nonlinear_obstruction

BATCH_INPUT_HEAD=14a36bc304f837a05216a0d2aff3ae30d59cfd4c
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 输入差分与保留

远端新增v007_resonant_radiation_gluing：实H^(1/2)相容迹到H^(-1/2)/谱Neumann空间的实际粘合同构，及给定解析几何弧上的源恢复。它与本会话附件v007_fixed_inner_radiation不是同一稿；两者均保留。本版不重作R015选择或旧根/二阶计算，不回滚任何旧数学。

## 净增量

1. 在已有z0!=0、轴对称谱二重的精确零点，实迹连续的Lrad余核可由incoming面源场v表示。v在内壁为零，外壁法向跳跃psi；完整E伴随为partial_nu- v。全部几何消去条件为两壁上的Re(b_+ conjugate(psi))=0和Re(b_- conjugate(partial_nu- v))=0，允许临界零、按分布理解。谱乘子可准确吸收；唯一代表冗余是psi=i t gamma_+。非零约化伴随必有非零完整远场。

2. 原三个源方向对同一伴随类的配对由conjugate(v)的反向远场值和完整l=3矩给出。远端v007已有源对偶，本版新增的是与所有谱切向几何的两壁边界条件、及规范/辐射核的准确对应。没有证明源商秩或满射，也不把闭包相容当值域成员关系。

3. 真正内壁响应K=-E b_-在任意固定有限实Sobolev阶紧且单射。用有限多项式校正构造谱切向、中心化且源测试导数为零的弱零单位方向h_n，epsilon_n=||K h_n||>0趋零。没有有限列/规范能够在这些实范数中给上半Fredholm估计。

4. 用实际有限IFT把rho_n h_n落实为真实S=0几何；最简版本原源完全固定。增强版本同时非线性解出v005的四项完整辐射测试，源与位置校正O(rho_n²)。整个F满足(3/4)rho_n epsilon_n<=||F||<=(5/4)rho_n epsilon_n，故严格非零而相对几何大小趋零。不是数值压小旧残差，不是新全零点；它否定的是实迹粘合逆直接升级为同实范数形状逆的可能捷径。可取解析壁并留在已给解析邻域，但不声称临界解析范数也有该退化。

## 第一未证步骤

要推进真正的非刚性全零继续，仍须在原匹配解析拓扑中处理这个双壁radiating伴随的全部解及原源商秩，或获得同等的完整非线性零集机制。自然实迹对偶不能未经证明覆盖不连续于实范数的解析余核。新反向序列没有证明距完整零集的下界，也不判断完整Lrad是非闭值域还是无限维核。

全部S=0、四项测试=0与整个F=0分别记录。v004中r=F只在谱流形上按完整离零恒等式使用；移动B/Q/输出及切向项保留。旧F=Z c_fin仍需所有c_fin=0。无新物理零、源区间、|z|无界、旧+2转移或纯平面波终端。

## 保存和发布

新标准库脚本只核验incoming Green符号、谱对偶代表公式、七项Jacobian三角块和二阶余项预算。没有求实际PDE/谱/余核/序列系数；新目录同作者重放不等于独立审查。旧v007固定内壁核心从原ZIP按字节复用，历史NOT_PUBLISHED文本保留。

只有真实分支更新和固定SHA回读后可称发布。publication_v008/READBACK.json仅在执行后产生；数学SHA与后续日志归档SHA分开。旧历史归档仍部分完成。

WEB_SESSION_STATE=CONTINUE
