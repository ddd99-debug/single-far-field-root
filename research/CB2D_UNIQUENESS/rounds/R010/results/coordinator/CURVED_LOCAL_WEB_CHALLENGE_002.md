# R010 协调者的局部范围反检验

2026-10-19；同一 R010 activation。D / AUTHOR_DIAGNOSTIC_ONLY，未独立审查。
这不是原 main 的稿、不是物理同数据实例，也不是新实际类排除。

目的仅是校准 A001 高阶局部 S 候选的外推边界：即使两相同频、独立、共有正交零弧且两条弧都弯曲，也不能在局部层面断言矛盾或必须有直边。以下给完整局部 PDE 计算，不选择自由物理源或辅助入射。

固定同一个 k>0。取 c>0 和局部共形坐标

    z=c cosh(w),  w=xi+i eta,
    h²=|dz/dw|²=c²(sinh² xi+sin² eta)
       =(c²/2)(cosh(2xi)-cos(2eta)).

在 xi0>0、0<eta0<pi/2 处 h>0，因此这是一个可逆的局部实解析坐标。令 a=k²c²/2。对每个实参数 lambda，取下列解析常微分方程的局部解，初值均明确给出：

    X_lambda''+(a cosh(2xi)-lambda)X_lambda=0,
    X_lambda(xi0)=0,  X_lambda'(xi0)=1;
    Y_lambda''+(lambda-a cos(2eta))Y_lambda=0,
    Y_lambda(eta0)=0, Y_lambda'(eta0)=1.

解的存在在解析 ODE 的局部范围使用；也可由系数递推与局部解析系数的常规收敛估计获得。W_lambda=X_lambda Y_lambda 满足

    (partial_xi²+partial_eta²+k²h²)W_lambda=0,

故 u_lambda(z)=W_lambda(w(z)) 是原固定频率 Helmholtz 的真实局部解，且在两条固定曲线 xi=xi0、eta=eta0 上都为零。这里 lambda 只参数化抽象局部数学解，不是另一物理散射实验。

取 lambda2!=lambda1，记 s=xi-xi0、t=eta-eta0。初值和 ODE 直接给

    W_lambda=st+[(lambda-a cosh(2xi0))s³t
                 +(a cos(2eta0)-lambda)st³]/6+O((|s|+|t|)^5),
    W_lambda2-W_lambda1=(lambda2-lambda1)(s³t-st³)/6+O(5).

所以复局部场 u_lambda1+i(u_lambda2-u_lambda1) 的对齐两实相位分别有阶 2 和 4，均非零且独立；首项分别为 Im((s+it)²)/2 和 (lambda2-lambda1)Im((s+it)^4)/24。可逆共形线性首项保持有限阶和正交切线，两相不是自由指定的边密度。

两曲线一般都弯曲。以 eta=eta0 的曲线为第一条，正向切向为 e_xi；第二条 xi=xi0 正向切向为 e_eta=J e_xi。写 h_xi、h_eta 为坐标导数，左曲率为

    kappa1=-h_eta/h²,  kappa2=h_xi/h².

所选 xi0,eta0 使这两项都非零。沿各自弧长求导得到

    kappa1'=-h_xi_eta/h³+2 h_xi h_eta/h⁴,
    kappa2'= h_xi_eta/h³-2 h_xi h_eta/h⁴.

由于 (h²)_xi_eta=0，即 h h_xi_eta=-h_xi h_eta，准确得到

    kappa1'=-3 kappa1 kappa2,
    kappa2'=+3 kappa1 kappa2.

因此 A 的三阶条件与真正弯曲的局部双相零弧相容。此段不是 A 任意阶代数的独立验收；五阶公式和实际原对接口仍由新 R1 对冻结原件重建。

该模型没有完整闭合原 Jordan 材料、原固定平面加出射远场、两套实际 q 或完整 X2 图。不能从它推得物理反例，也不能用它否定完整源可能提供的全局排除。它只阻止“局部弯曲两相零弧已经不可能”这一无依据外推。主线仍须支付完整原图和原源的全局实现条件；这份局部反检验不作为默认主要成果。
