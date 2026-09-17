# GOAL20B 第13轮交接：full_amplitude_feedback_v001

```text
CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=13/20
COMPLETED_RESEARCH_REPLIES=13
TOTAL_RESEARCH_REPLIES=20
DIRECT_PREDECESSOR=GOAL20B_20260916/outer_table_machine_v001
INHERITED_INPUT_HEAD=bdc5b66b35475e3b9ff58c4ebe64ab176985a286
MATHEMATICAL_STATUS=AUTHOR_CHECKED_PARTIAL_RESULT
INDEPENDENT_AUDIT=NOT_RUN
WEB_GITHUB_MODE=READ_ONLY
PUBLICATION_OWNER=USER_AUTHORIZED_LOCAL_GIT
EXPORT_STATUS=EXPORT_READY
PUBLISH_STATUS=PUBLISH_PENDING
LOCAL_RH_ACTION=NONE
ORIGINAL_TERMINAL=UNRESOLVED
```

## 原物理点与原方程保持

仍为第一批第9轮原无限算子定义的P_*：内迹零、完整外迹非零。原k,d、源中心、混合源和Legendre36幅度不变。
没有新F=0、c_fin全零、精确混合源继续区间或原平面波终端；父PDE结论不晋升独立审查。

第12轮驻定中心可逆性保持，其归一化缺陷0.457592696856038889...与剩余反馈预算0.542407303143961110...不改变。
本轮不重算原Gaussian节点、内外FFT或既有逆。

## 新完成的是完整高输入上的幅度对偶残差，不再只限J和x_f

原X_H为两条n>=128实l2出射系数，范数max(||y||2/8,||x||2)。其对偶范数是8||ell_y||2+||ell_x||2。
原混合幅度行为

    a_phys(V)=(73/2)int P36*(-P_*V_*/d_phys)dmu。

这是原物理幅度条件的既有代数延伸；任意高场并不自动满足内实性或代表合法形状速度。
第10轮的比较中心幅度在128..255的全部连续区间直接复用。256以后用Legendre正交先消去低次多项式，
再控制依赖n的完整径向乘子，得到tau≈.909484的整个l2尾。真正出射奇部用两项Bessel/Hankel比值给严格正尾，未置零。

未知实际几何不扩到E1.1：大椭圆只用于显式比较Rg/Bg。实际到比较幅度在真实实壁上的全部高模值/径向范数中转移，
完整W_r、512到192的Delta_r、几何无限尾和投影源变化都支付。

实际结果：

    ||a_g|X_H||_(8,*) <=2.61546215182023570695...e-6；
    ||a_phys-a_g||_(8,*) <=2.08927920761268700025...e-7；
    ||a_phys|X_H||_(8,*) <=2.82439007258150440698...e-6。

原Y文件为256x259，Y_amp是它的第258列转置后零延拓。完整D保持原实际算子：

    ||Y_amp D_phys||_(8,*) <=1.77603146170179978887...e-7；
    s_amp=a_phys|X_H-Y_amp D_phys；
    ||s_amp||_(8,*) <=3.00199321875168438586...e-6 <3.002e-6。

Y_amp D绝没有因有限Y而被删除。旧S19的原高输入到两通道完整物理相位界Mi/Mo被准确按各通道使用；
该原件与原S17高逆22.318的字节／实现绑定检查通过，不移用远端另一归一化。

## 接回全部259条预条件输出的准确方式

令e=e_amp，Pi=I-ee^T，Rpre=Pnu^-1 Wfin^-1 Rhat。则

    Rpre s_dual=Rpre Pi s_dual+(Rpre e)s_amp。

原Pnu的实际nu不选中点。全部259行上

    ||(Rpre e)s_amp||_(X_H->linf) <=1.06524654700593302960...e-6；
    g_amp=22.318*上述界 <=2.37741724360784133547...e-5 <2.378e-5。

于是完整矩阵反馈的这一部分不超过

    g_amp * R，R=||(C-DX)Wfin||_(linf->Y_H)，

右端部分不超过g_amp*||r_f||YH。**本轮没有认证R或||r_f||。g_amp不是可以直接加入eta_stat的绝对误差。**
也不重复加入第10轮已支付的固定试探幅度中心接口：当前新量属于完整高反馈。

## 第一未闭合义务

需要实际控制完整正残差r、相位输出部分Pi s_dual及r_f，并使用

    eta_stat+||Rpre Pi s_dual D^-1r Wfin||+g_amp R<1。

已有的有限壳层浮点探测只能决定计算方法，不能当作真实PDE全反馈。
不要再优化本轮已给的幅度小量或重跑Gaussian节点；下一承重对象仍是完整相位反馈／正残差的共同接受。
完整S_phys=S_stat-s_dual D^-1r，f_eff=q_stat-s_dual D^-1r_f保持。
线性之后还有合法移动域非线性闭合和辅助源消失的平面波出口。保留(DE)r、g'Dmu、(Dw)g、DB/DQ及全部源约束。

## 实际执行与导出

11份直接数值输入按原字节核验；7份前轮raw与6份前轮完整证明原字节携带，其余旧原件按固定SHA引用。
新程序只用标准库Fraction和向外初等界；22项严格比较与800项有限精确回归通过。
两个最终程序的两份JSON、两份stdout和两份stderr在两目录一致。第二次wrapper在回归开始处被执行窗口中断，
接受阶段退出码0已经捕获，回归以独立前台命令完成并记录；不宣称完整wrapper两次均一气运行结束。
这些都是作者检查，不是独立PDE审查。未写GitHub、不进行权限/归档恢复、不运行RH。

下一正常研究回复为14/20。PUBLISH_PENDING不阻塞正常研究。

CAMPAIGN_ID=WEB-B01-GOAL20B-20260916
CAMPAIGN_ROUND=13/20
WEB_SESSION_STATE=CONTINUE
