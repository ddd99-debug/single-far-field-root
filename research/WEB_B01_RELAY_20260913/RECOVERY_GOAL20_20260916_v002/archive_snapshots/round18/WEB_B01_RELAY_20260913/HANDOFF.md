# WEB-B01 GOAL20 — 第18轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=18/20
COMPLETED_RESEARCH_REPLIES=18
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v031_goal20_schur_feedback/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v030_goal20_abel_normalized_high_block/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
LAST_VERIFIED_REMOTE_HEAD=ba8dfd7299e7da6d8f14d99c75617e0a650d68f4
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 不改变的物理状态

仍保留第9轮原无限算子定义下降端点P_*。整个内迹零，整个外迹严格非零，原混合源、固定k,d、源中心和Legendre36幅度不变。
没有施加新源步或将第12轮生成中心替换成P_*。没有新的F=0、全部c_fin=0或纯平面波端点。
原第17轮本地混合高块N=128、p=0两通道权8逆<22.318作为给定作者前件使用，未重新计算旧高逆。
远端v029_coupled_high_block采用不同归一化/5.05，不与本地混用。

## 本轮已完成

实际填充E_1.0006中d_-=P_u b_-下界>9.62450987018855。
可将幅度速度改写为h_P=-P_u V_-/d_-，它与原h_R的差是
 Re_#(c b_-#)/(alpha*d_-*b_-b_-#) 乘整个Iraw=Im_#(b_-#V_-)/v。
故新幅度行只是完整内实性行（含高频）的有界输出剪切；在完整Schur回代中高项精确相消。
该剪切只在基点冻结；非线性变化时D(Lambda)*I不能忽略。

数值dotu特解用phi3 P3；它等于原b_inc加一个已知纯出射n=3模式，故只是有限源列/出射坐标剪切。
原源三个坐标不变，高块不变，不是允许新的入射。

对于实际完整分块M=[L B;C A_h]，任意有限支撑高试探X与高行泛函Y满足
 r=C-A_hX，s=B-YA_h，S_stat=L-BX-Yr，
 S=S_stat-s A_h^-1 r。
右端同样为q_stat-s A_h^-1 r_f，r_f=f_H-A_h x_f。
每项完整物理误差可由22.318*||s_i||dual*||r_j||控制。
权8的正确对偶范数是8||sy||2+||sx||2；不能继续用max(||sy||/8,||sx||)。
程序Y文件列存储这些行泛函的转置。
预条件行组合应先形成R*s，再取范数；另须计入S_stat到保存数组的物理评价误差。

## 实际计算的数组和已通过的有限接受量

重用第12轮已保存1024相位节点与192项基点有限场，没有重拟合或重求相位根。
新mixed_matrix.txt为771维候选（384个y、384个x、3源）；物理幅度行用512点候选Gauss规则。
该矩阵不是已认证的连续PDE矩阵，有限基点内迹未全零。

固定低头N=128；run1/feedback192、feedback256分别把128--191、128--255有限高段回代到259维。
所有A/B/C/L、正高解X、伴随Y、右端高解xf、Schur、反馈、逆及壳层均保存。
六个块与同一个771维数组的准确十进制子块一致；整数验算认证的是这些有限有理Schur本身，非PDE。
有限Schur预条件缺陷分别<7.077e-18、<2.745e-18，逆infinity<6.77823e14。
源du分别约-1.4109922270352447e-8与-1.4109919321367303e-8，严格区间不交，间隙>2.948985e-15。
不要施加它们到P_*。

有限R=256反馈满足||Q(L-S)||inf>29072343；保留段外正残差有-1.96204078e-7的准确数组见证。
两份有限Schur的普通预条件差>1447.0739084。
在W=diag(8I128,I128,1e6,100,10)中，相同差严格<.016271681。
这是有限坐标等价范数，不改角宽度，也不代表F下降或允许大源步。

## 第一未完成接受门

没有完成259维真实Schur逆或当前DF逆。
必须用run1/feedback256中的全部有限支撑X、Y、xf和候选逆，计算真实完整r_j、s_i、r_f，
以及物理S_stat相对于保存Shat的误差；不能把有限高段1e-32残差或壳层到383的数组当成完整高尾。
仍含：连续Fourier/Gauss与浮点评价、192项有限场到真实内Dirichlet及材料导数校正、
生成中心到P_*、全部无限输入/输出。完整高逆22.318可用于这些真实残差，但不能用于替代它们。
可继续使用本轮具体有限权和预条件正/伴随组合，不必重求旧根或重新认证同一个数组逆。

线性门后仍需合法移动域中完整非线性闭合。原g'Dmu、V_M-Ee_M-(DE)[h]r_M、(Dw)g、DB/DQ及全部c_fin保留。

## 恢复、审查、发布

README_REPLAY.md含完整生成/接受命令。最终四份JSON与四份stdout在两输出目录逐字节一致；
成功数值候选生成一次，每个有限支持的Schur生成一次；不声称生成器独立重放。
361项有限有理身份回归不代替一般PDE证明，也不是独立审查。
两个超时生成尝试与元数据零占位标签修正均记录development；没有从未完成运行接受矩阵。
完整第17轮ZIP原字节随包携带。当前GitHub只读接口无写请求、新提交或安全绕过。
末次PR94仍Draft，远端仍第16轮的部分证据；本地第18轮未发布。

CAMPAIGN_ROUND = 18/20
WEB_SESSION_STATE=CONTINUE
