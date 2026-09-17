# WEB-B01 HANDOFF — R026 / v005_translation_radiation

BATCH_INPUT_HEAD=38c23bcbe498f489215f068101a996eb3a6c0ff3
HISTORICAL_SOURCE_HEAD=4bb6c4d5158b7ab438e3005011f223e639820ead
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 本版真正关闭的辐射义务

在v004的原源精确双零壁、z0非零且轴对称壳层谱恰二重范围内，共同轴向平移精确保谱，但任何非零平移后的同形双壁不支持原规范化源族中的任何u,z。主定理不需要符号好圈或R025复杂域；这是实际PDE排除，不是任意模型或仅S=0不足的代数提醒。

证明将具有正轴签名z_g exp(ikr)+O(1/r)的任意整个共同入射扩大处理：其总场在二维壳层中为A U0+B conj U0，正反振荡使B=0，整入射outgoing去核使g=Aq0。平移后轴向辅助密度恰为exp(ikt v)(a0+b_u P3(v))；它等于常数倍原三次密度时，交叉微分的左侧次数<=2，右侧在t!=0时次数6，矛盾。原冻结两个源的非零常数从当前SHA的R002§1核实，未重算根。

实际剩余辐射中的四列为R_Gamma(partial_d q0)、R_Gamma(b_inc)、R_Gamma(p_d)、iR_Gamma(p_d)。它们实秩自动为4：假共同核经上述实际PDE刚性变成密度恒等式，只有平移项有非零四次项，随后原a_inc系数一消除其余自由度。四列均在ker B，不进入已解决的谱块；实际实壁完整Gram正定，未数值化。

## 非线性实现及全部剩余条件

使用内体真实轴向质心去中心，在v004谱流形内选中心化谱切片barR(eta)。位置t和原三个实源参数可以由四个固定、完整辐射积分测试非线性唯一解出；关于这四变量的Jacobian由新秩证明给I4，不是待验门。精确拉回方程是R_barGamma[q_lambda(.+td)]，实际入射仍q_lambda(X)。共同物理域和一次性缩宽按RESULT§5保留。

随后保留整个无限维函数Rrem(eta)。所有足够强解析邻近原源零记录与Rrem=0等价；测试解出不等于Rrem为零。谱上r=F是离零恒等式，(DQ)F、(DB)F及移动输出项不能单独删除。旧F=Z c_fin仍须全部c_fin=0。

新增局部估计：在固定形状的平移/源轨道上，完整残差至少为常数倍|(t,lambda-lambda0)|。对实际零记录，位置和源的变化受中心化非刚性形状变化控制。未证明未知分支处于统一紧类；不将该下界传到z=0或纯平面波端。

## 第一未证步骤

新结果排除了“源参数补偿纯轴向平移”以及该四维辐射块的秩坍塌；没有给K_src在Y0/Ran L_rad中的秩，也没有给完整L_rad逆。特别f_T本来就在Ran L_rad，不能由四列独立推商映射满射。

下一承重对象是中心化谱方向上的完整Rrem或Pi L_rad，需处理真实值域/余核和全部非线性余项；不能再把新四项测试当全部辐射相容。没有新的原源物理点或非零区间，允许伴随非刚性形状变化的真正继续。主定理不适用于删除辅助源后的纯平面波平移对称性，原终端量词不变。

## 证据和发布

RESULT、标准库代码、全部raw/stdout、INPUT/REPLAY/SOURCES及四份准确前件全文已冻结。同作者重放字节一致，不是独立审查。代码只做源密度全多项式、归一化和质心/投影代数，未求PDE或实际Gram。

本次按附件补传已有publication_v004/READBACK.json原字节，未重造历史日志。新发布只有分支更新及固定SHA回读后成立；新的回读记录如另作归档提交，LAST_VERIFIED_MATH_COMMIT与最终OUTPUT_HEAD分开列出。R015与v001--v004不改；旧全历史归档仍部分完成。

WEB_SESSION_STATE=CONTINUE
