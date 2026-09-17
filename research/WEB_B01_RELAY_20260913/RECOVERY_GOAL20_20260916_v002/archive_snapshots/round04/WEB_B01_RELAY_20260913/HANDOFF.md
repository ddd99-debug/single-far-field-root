# WEB-B01 GOAL20 — 第4轮交接

CAMPAIGN_ID=WEB-B01-GOAL20-20260915
CAMPAIGN_ROUND=4/20
COMPLETED_RESEARCH_REPLIES=4
TOTAL_RESEARCH_REPLIES=20
LATEST_LOCAL=WEB-B01-R026/v017_goal20_paired_complex_correction/RESULT.md
PARENT_LOCAL=WEB-B01-R026/v016_goal20_full_dirichlet_correction/RESULT.md
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
INPUT_REMOTE_HEAD=c5e6f368e4612fa9abfa6153613478e22c569c47
PUBLISH_STATUS=NOT_PUBLISHED
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_PLANE_WAVE_TERMINAL=UNRESOLVED

## 直接接续的实际对象

仍固定第2轮M256的64个内壁系数、全部场系数和原u,z；未重新拟合或运行旧预测器。
真场U=Utilde-W由第3轮完整层势构造确定，整个内迹精确为零。
第4轮将这个真场接到实际匹配复域，并第一次证明当前固定内壁/原源在近外实管内不可能全零。
这不否定第1轮存在性，也不排除改变无限内壁尾或源后出现相邻零点。

## 新关闭的承重义务

1. 复旋转半径1.02内，当前完整层势核保留弱奇项后有||2K_t||<0.953、||B_t^-1||<42.138。
   密度旋转解析性由全算子Neumann逆导出，未假定。整个复旋转内迹缺陷<7.458e-27。
2. 在外采样球r*=a+0.002上先得角解析界，再以全Hankel因子外传。
   在|r-b|<=.01、外Chebyshev权H=9.95中，||W||_H<2.488e-16；Ha/b>1.00355。
   这是超过b/a阈值的真正正内宽度，不是实C0小量改名。
3. 在同一代数中给真场重取常数投影根h1。它与第3轮最后的相位对齐根不同，不能混用外壁证据。
   整个外迹||F||_H<4.169e-7。计入全部W/根/舍入后，H^67[Re F]的Chebyshev第67系数
   严格在(-5.748e-8,-5.712e-8)。这是真场的非零见证，不是候选场内迹或Legendre第67行。
   全实管投影根唯一，故同一内壁、同一源在该管内不存在另一张完整外零壁。
4. 实际R025相位域已实例化：共同K=1.001/a，内部辅助球c_aux=.9995a，exp(tau)=1.0004995>1。
   c_aux与r*是不同的球；两个Jordan圈与正常平方单位全域合法，但未认证实际形状符号或DF逆。
5. 冻结u_c=1.545345的全高行在rho=1.002权中有逆界<4.903。将当前真残差的准确相位
   [alpha*v+beta*v*(u_c-u_current)P3]m送入全高行，预校正内系数范数<5.591e-9。
   完整校正用Neumann级数定义；本轮未数值执行矩阵级数。低行eta0,eta1,eta2全部保留。

## 下一真正未闭合步骤

现已有同一实际对象的完整解析右端、合法相位域和冻结全高行校正，不必再拟合或重扫根。
要真正构造新的F=0，仍需控制[DF_current-L_(u_c)]Delta以及完整非线性Taylor余项，
联合解三项低失配/幅度/源条件；当前上界没有证明这些误差可吸收。
L_(u_c)不是当前非球导数，低eta不等于零，不能把预校正应用一次便宣称得到双零壁。
所有c_fin、内外移动项、(DB)phi、(DQ_R)F、输出项保留。本地RH仍暂停。

## 可恢复入口与执行范围

`certify_paired_complex.py` 驱动四个新标准库模块。`run1/paired_complex_certificate.json`
含全加权多项式、完整误差、实际域、严格见证、高行权变化；run2重放同字节。
`inputs/`含准确候选、原常数/第3轮证书和原128头预条件子；只导入旧区间/球函数助手，未调用旧run/main。
`verify_algebra.py`另作169项新Chebyshev乘法及完整代数身份检查；同作者重放不算独立审查。

发布仍受当前工具能力限制：本轮完整GitHub动作目录只有读取/搜索，没有仓库/PR写入动作；
未发出写请求、未创建提交、没有服务端安全拒绝或绕过。真实末次读在publication_v017_goal20_paired_complex。
本地更新并非远端已更新，v014–v017发布待办保留。完整第3轮ZIP原字节随包携带。

CAMPAIGN_ROUND = 4/20
WEB_SESSION_STATE=CONTINUE
