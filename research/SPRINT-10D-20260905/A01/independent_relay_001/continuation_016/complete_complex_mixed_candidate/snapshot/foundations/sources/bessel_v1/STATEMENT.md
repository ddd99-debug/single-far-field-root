# 固定正实自变量、复阶 Bessel 基础候选

TERMINAL_VERDICT = CHECKPOINT
STATUS = AUDIT_FINDING_ONLY / AUTHOR_MATHEMATICAL_CANDIDATE
RH_MODE = RETHLAS_ONLY
DEVICE = A
ROLE = configured GPT-6 Astra / ultra; effective backend identity UNVERIFIED

这是独立基础引理，不是原障碍问题、实际强迫序列插值、QTAIL 或有符号总和的结论。
未调用 native、helper、fresh verifier、Horizon/Lean。完整作者证明见 PROOF.md。

固定实数 0<A<=B<infinity，r in [A,B]，x=r/2，z=x^2，Z=B^2/4。
所有 x^nu 使用实 log x。J、Y、H^(1) 是标准圆柱 Bessel/Hankel 函数。
定义

    F(nu,r)=Gamma(nu+1) x^(-nu) J_nu(r),
    G(nu,r)=-pi x^nu Y_nu(r)/Gamma(nu),
    K(nu,r)= i pi x^nu H_nu^(1)(r)/Gamma(nu).

## J：不需要限制虚部的直接界

若 Re nu>=0，tau=Z/|nu+1|，则

    |F-1| <= exp(tau)-1,
    |F-1+z/(nu+1)| <= tau^2 exp(tau)/2.

因此 Re nu>=0 且 |nu+1|>Z/log 2 是对所有 r in [A,B]
同时成立的 J_nu(r) 无零区域。

## Y/H：任意固定右扇区，含正整数阶

固定 T>=1，设

    C=2+T^2,
    S=max{16(1+Z), 4 exp(C/2) sqrt(1+Z), 8(C+4)}.

对所有

    s=Re nu >= S+1/2,  |Im nu| <= T s,

令 u=s-1/2。统一于全部 r in [A,B]，W=G 或 K 都满足

    |W-1| <= E1(u):=4Z/u+2 exp(-u/4) < 1/2,
    |W-1-z/(nu-1)| <= E2(u):=3Z^2/u^2+2 exp(-u/4).

尤其 Y_nu(r)、H_nu^(1)(r) 均无零。E2=O(s^(-2))，常数只依 B,T。
取 T=max{1,tan theta} 即覆盖每个固定 |arg nu|<=theta<pi/2；
没有把 theta=pi/2 或整个右半平面纳入结论。

具体地，对任意 0<A<=r<=8，可取 T=sqrt(3)、S=272。因此

    Re nu >= 545/2,  |Im nu| <= sqrt(3) Re nu

同时给出三个函数的无零与上述余项，覆盖 arg nu=+/-pi/3。
这是 r<=8 的基础陈述；应用到指定 a,b 时仍须使用实际已证的 b<8。

## 两半径商

在同一扇区、A<=r1<=r2<=B，对 Q=Y 或 H^(1)，

    Q_nu(r2)/Q_nu(r1)
       =(r1/r2)^nu [1+(r2^2-r1^2)/(4(nu-1))+R],

其中 d=Z/(s-1)，

    |R| <= 4 E2(u)+2d[d+E2(u)].

定义球函数 q_lambda(r)=sqrt(pi/(2r)) Q_(lambda+1/2)(r) 后，
同一商前因子为 (r1/r2)^(lambda+1)，修正分母为 4(lambda-1/2)。
这里不声称任何复阶共轭操作、强迫递推的解或插值唯一性。

## 更宽断言的反例

固定任意正整数 N 和任意 r>0，沿 nu=N+i t、t->+infinity，

    |G(nu,r)| -> infinity,  |K(nu,r)| -> infinity.

所以即使把 Re nu 的固定下界取得任意大，整个右半平面内的
G=1+O(1/|nu|) 或 K=1+O(1/|nu|) 仍是错误的。
这是对统一主项断言的反例，不是该区域实际存在零点的证明。

## 接口

首个未覆盖箭头：将实际无穷强迫系数解构造成所需复阶解析函数，
并证明其全混合余项及有符号增长估计。该箭头不是本引理假设或结论。
