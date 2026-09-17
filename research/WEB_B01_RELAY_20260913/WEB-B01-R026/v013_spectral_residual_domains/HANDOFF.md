# WEB-B01 HANDOFF — R026/v013_spectral_residual_domains

BATCH_INPUT_HEAD=29175edf4944ab697b12460ba641f2314c290188
OUTPUT_BRANCH=author/web-b01-relay-20260913
DRAFT_PR=94
MATHEMATICAL_STATUS=AUTHOR_CHECKED_CANDIDATE
INDEPENDENT_AUDIT=NOT_RUN
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL_A_B=UNRESOLVED

## 本轮真正新增

沿用附件v012完整尾和远端v012_stable_tail_reconstruction，不重作其高行或极点内壁族。
现在证明：从原辅助双球出发，只动外壁的解析多项式族
R=b+epsilon mu+t0(epsilon)+t1(epsilon)P3+t2(epsilon)P3²，
可由原二重谱簇的三项有限校正精确保持S=0，t(0)=t'(0)=0。
原内球及原q_(u,0)固定。其完整F和相位g=Im(gamma#F)
在每个复零点R(rho)=0处均有4倍重数的真正极点；P3的零都在实段内，
不能消去这些极点。因此r=F非零，且F/g不属于任何固定有限指数型阶乘空间。
这是真实谱保持记录的非线性定义域障碍，不是抽象反模型或数值小残差。
每个epsilon喷射却都是多项式，故全阶整角喷射不推出非零参数残差整角。

## 已完成的定义域修复

在完整Legendre系数空间C_H（sup H^n|f_n|）中，H>1/q、rho=qH>1，
同一参考K的高尾有收敛Neumann逆。前向移位被rho^-j缩小，后向移位的rho³
由真正Hankel虚部chi_n控制；并未删相位。全部低行ell=Kkappa-Im(gamma#f)
保留为次数<=N+2多项式。固定相位提升Zell=c ell/(alpha v)，
Im(gamma#Zell)=ell，Bezout常数式恢复实h，整个式为
E(gamma_-kappa)-gamma h=f+Zell。只有ell=0才是原线性相容。

对任何有限半径相位右端R(g)>1/q，所有前缀重建内尾均满足精确式
R(kappa)=qR(g)。因而对本轮实际谱保持残差，有限前缀无法把修正尾变成entire。
既不需要把场有理极点当成物理奇点，也不借有限控制改变原许可入射。

## 第一仍未证义务

上述是参考球面的完整高行/低行增广线性求解，不是实际非球导数逆。
还需在移动几何的匹配有限解析域中控制真实导数差与非线性余项，并同时解所有ell
或旧c_fin。不能把新谱族S=0当作全零族；本轮明确证明其F非零。
没有新物理零、新源区间、一般非线性继续、旧+2传递或纯平面波终端。
所有DB/DQ、离零切向与移动输出项保持，原RH及旧求解器未运行。

## 证据与发布

完整RESULT、标准库检查代码、全部raw/stdout、四份原字节来源和前版ZIP保存。
新计算只核验谱切向积分、三阶径向相位、复极点主项、相位提升/Bezout和配对权；
没有求谱校正曲线、复根、截点N或低行矩阵数值。两目录作者重放一致，不是独立审查。
发布必须以publication_v013_spectral_residual_domains/READBACK.json中的真实分支更新
及固定SHA读取为准；日志归档SHA与数学SHA分开。旧同号版本和R015选择不改。

WEB_SESSION_STATE=CONTINUE
