# A002: correlated linear coefficient and a proposed full-error gain

Independent author calculation; frozen family unchanged. This note does NOT claim finite Pi2 exclusion. Requested model Astra/ultra; backend UNKNOWN.

Let c_j=j(j+1)/2, lambda=c_j/a, and t_j=1/scriptH_j(a). For Gaunt weights C_(jl)^s, exact moments M_r=sum C_(jl)^s(c_s-c_j)^r are:

| l | M1 | M2 | M3 | M4 |
|---|---|---|---|---|
|1|1|1+2c_j|1+4c_j|1+6c_j+4c_j^2|
|2|3|9+6c_j|27+48c_j|81+246c_j+48c_j^2|

Exact rational code and actual return: gaunt_moments_exact.js and gaunt_moments_exact.log. The identity follows by applying C=-1/2*d_mu((1-mu^2)d_mu) repeatedly to P_j P_l at mu=1. In x=mu-1, C x^r=r^2 x^(r-1)+r(r+1)x^r/2. The required Taylor coefficients of P_j are product_(m=0)^(r-1)(c_j-m(m+1)/2)/(r!)^2. This is exact finite algebra, not a PDE cutoff.

For L=H2+5H1+10H0, the signed linear column is exactly 5(t2 E2 t-3t1 E1 t+2t_j). Writing t_j=e^-iλ(1-A(λ)/a+B(λ)/a^2+...), A=λ/2+iλ²/6, shows that B and all terms linear in c_l cancel. The formal second coefficient is

    D L[epsilon_j P_j]
       = (15/2)*exp(-i lambda)*(lambda^2+8i lambda-8)/a^2
         + remainder needing a UNIFORM bound.

The endpoint j=0 checks exactly: 5(t2^2-3t1^2+2)=-60/a²+O(a^-3). The exact source in A001 has

    L(0)=60 i*pi/a^3+O(a^-4).

The old actual Newton direction a zN tends to (1,0,1,0) at lambda=(0,pi/2,pi,3pi/2), whence its formal linear contribution is

    D L zN=-(15/2)*pi²/a³ -60 i*pi/a³+o(a^-3).

Thus the source-plus-linear candidate is NEGATIVE REAL -(15/2)pi²/a³. Degree rounding and the actual finite all-root localization must still be paid; no asymptotic threshold is adopted here. In particular z in ALL Z1 satisfies |z-zN|1<=8M/a², so a paid O(a^-2) column bound would control this substitution by O(M/a^4), without uniqueness.

## Full nonlinear obligations

The complete quadratic boundary trace is i f²Q+f S_a(fQ), S_a=scriptH_s'/scriptH_s in every degree. The first term equals -i times the true derivative in height f². The second term is NOT dropped or assigned zero. A sufficient interface is a paid L-quadratic gain O(Z²/a²), or its precise O(Z²/a) coefficient if that gain fails. Cubic and quartic low rows also need their L gain or actual leading coefficient; their separate O(Z³) bound is at the carrying order a^-3.

## Proposed improvement to the existing WHOLE correction estimate

The old defect/correction obeys ||b||+||grad b|| <=3a C_* Z^5 and ||normal e||<=72a C_*Z^5 on the ACTUAL graph. Existing all-angle Green bound uses |exp(-ihat x)|=1, costing a² C_* Z5. For a fixed Legendre output, integrate in observation angle FIRST:

    (2l+1)/2 integral_-1^1 exp(-i r mu)P_l(mu)dmu
       =(2l+1)(-i)^l j_l(r).

The full spatial test is (2l+1)(-i)^l j_l(|y|)P_l(d.y/|y|). On r>=a-1/8, fixed l<=2, its value and full gradient are O(1/a), with explicit constants available from j0,j1,j2. Keeping BOTH Green boundary terms then bounds each actual low correction by O(a C_*Z5), one power better. It does not truncate the PDE or ignore the normal/area/poles. For L use the combined l<=2 test and its derivative, or sum these paid low bounds.

This potentially places the old fourth-order WHOLE error at a^-4, below the candidate a^-3 term WITHOUT creating a fifth-order field. Constants must be compared to the immutable a>8M, M containing 1024000 C_*; this note itself makes no finite-threshold conclusion.
