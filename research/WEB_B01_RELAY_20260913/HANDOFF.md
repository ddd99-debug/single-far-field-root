# WEB-B01 HANDOFF — R026 / v004_spectral_block

BATCH_INPUT_HEAD=a09c7b72d222a67c3e39de53f13efb3556112cbf
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 当前净增量

本版不再增加未认证除子测试。对一个已有原源精确双零壁、z!=0且壳层轴对称Dirichlet重数恰为2的记录，构造整个Riesz谱簇的实对称矩阵H，S=k^2I-H。重数2是明确的新作用域，不对未知全分支断言。

在非零残差位置也精确有B_R F=S m：B是外壁对两条真实簇特征函数Neumann迹的完整积分，m是实际总场的整个壳层投影。原源使C_m=[Re m,Im m]在参考点正定且近邻可逆。两个固定实多项式给B的右逆J，Q=I-JB。完整输出同构为F <-> (S,r=QF)，定义在实际包含F的移动实余维1超平面内；F=0 iff S=0且整个r=0。r不有限维化。

DS到Sym_2满射，而且只需三个真实外径向方向。其Jacobian是f=(Jgeom d1^2,Jgeom d1 d2,Jgeom d2^2)的完整正Gram矩阵。唯一延拓保证三函数独立；不需要实际符号好圈或原两控制逆。有限隐函数定理只消这三项谱方程，得到局部余维3谱子流形；所有原源零记录必须落在其上，但仍须解全部辐射余项。

低实两墙导数的准确块为Lrad direct_sum I3（先取真实通量目标）。全部原source列只进入Lrad行。若Fredholm，ind(L:全目标)=ind Lrad-1。删除的三维块在源决定的框架中正向：det[n,M(E11),M(E12+E21),M(E22)]=det C_m>0。没有把这项局部识别冒充旧+2或全局取向。

## 第一未证步骤与方法选择

现在可将真正的高频/辐射障碍定位到谱保持流形上的完整r，或Lrad；三项谱 splitting 不必再当成未知全形状逆的一部分。已有物理有限极限若仍谱二重、源非零且域保持，三维谱块不会单独退化，即使符号尚无好圈。

没有证明r=0可穿过坏圈，没有新物理零点或谱数值。谱重数升至3+、几何域失去、正tau消失、u端点和纯平面波源预算仍独立开放。谱保持路径不是物理零路径；三个可解谱方向不是可以删除三个旧c_fin坐标。完整F=Z c_fin仍须全部c_fin=0。

下一项应在这个准确 reduced radiation operator 上寻找额外对称/强制性，或给具体实际源记录的完整r证据；不再重复谱子流形存在性。

## 字节和执行

完整RESULT、标准库verify_spectral_block.py、全部raw/stdout、REPLAY、INPUT、SOURCES及四份旧完整证明已保全。代码做精确矩阵/Gram/Green符号代数，不计算实际壳层谱、PDE值或新零；第二目录同作者重放字节一致，非独立审查。R015及v001--v003未改。

发布只认publication_v004/READBACK.json中的真实branch更新和固定SHA回读。旧归档仍部分完成。未运行本地RH、旧根或二阶solver。

WEB_SESSION_STATE=CONTINUE
