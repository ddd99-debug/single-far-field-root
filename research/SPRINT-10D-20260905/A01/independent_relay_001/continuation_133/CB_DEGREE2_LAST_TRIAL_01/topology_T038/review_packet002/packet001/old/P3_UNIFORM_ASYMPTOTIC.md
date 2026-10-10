# C008 — independent exact attack on the high-band actual-source tangent

AUTHOR_RESEARCH. Same J037 phase-period sphere pair and the SAME coefficient-one plane. This establishes the uniform Hankel/neighbor asymptotics needed in A003, with an explicit elementary error bound. It supplies a linear source-specific diagnostic, not a nonlinear root or common-K construction.

## 1. Uniform finite-product bound, with no asymptotic black box

Set J=j(j+1), lambda=J/(2a), and

 H_j(a)=sum_(s=0)^j (i lambda)^s/s! product_(r=0)^(s-1)[1-r(r+1)/J].

This is the exact outgoing Hankel polynomial after factoring (-i)^(j+1)e^(ia)/a. Take j>=1 and 0<lambda<=Lambda. Let S_s=sum_(r=0)^(s-1)r(r+1)=s(s-1)(s+1)/3. For s<=j, each u_r=r(r+1)/J lies in [0,1], so the elementary product inequalities give

 |product(1-u_r)-1+sum u_r| <= (sum u_r)^2/2
                                    =S_s^2/(2J^2).        (1)

One proof uses the first two Bonferroni inequalities for a product of numbers in [0,1]; alternatively induct on the number of factors. For s>j the finite coefficient is zero. Since s(s-1)>=J there,

 |0-1+S_s/J| <=1+S_s/J
      <=[s^2(s-1)^2+S_s*s(s-1)]/J^2.                     (2)

Summing (1),(2) in absolute value and safely using their SUM as a majorant for every s yields

 |H_j-e^(i lambda)[1+(lambda/2+i lambda^2/6)/a]|
 <= e^Lambda[Lambda^4+21Lambda^3+135Lambda^2+258Lambda+90]
                                                   /(72a^2). (3)

For transparency, the polynomial summed is

 P(s)=s^2(s-1)^2(s^2+8s+25)/18.

After factoring s(s-1) and shifting s=t+2,

 sum_(s>=0) P(s)lambda^s/s!
 =lambda^2 e^lambda [lambda^4+21lambda^3+135lambda^2+258lambda+90]/18.

Divide by J^2=4a^2 lambda^2. This proves (3) UNIFORMLY even when lambda approaches zero through small integer j: no spurious 1/lambda divergence remains. j=0 is exact H0=1 and is handled separately. The first correction follows directly from

 sum S_s z^s/s!=(z^3+3z^2)e^z/3, z=i lambda.

The bound concerns the exact finite Hankel polynomial, not a truncated scattering solve, a fitted Debye expansion, or a numerical scan.

## 2. Uniform reciprocal and degree rounding

Let C_Lambda denote the numerator constant in (3), and D_Lambda=Lambda/2+Lambda^2/6. For a>=2(D_Lambda+C_Lambda+1),

 |e^(-i lambda)H_j-1|<=1/2.

The identity (1+w)^(-1)=1-w+w^2/(1+w) gives

 1/H_j=e^(-i lambda)[1-(lambda/2+i lambda^2/6)/a+E_j],
 |E_j|<=[C_Lambda+2(D_Lambda+C_Lambda)^2]/a^2.              (4)

These constants are intentionally conservative, but finite and explicit. They justify 'sufficiently large' for the polynomial/inverse stage without claiming a paid nonlinear radius.

For prescribed lambda_*>0 choose j by nearest-integer rounding of

 r_*=[sqrt(1+8a lambda_*)-1]/2.

Then

 |j(j+1)/(2a)-lambda_*|
 <=sqrt(1+8a lambda_*)/(4a)+1/(8a).                       (5)

This is an analytic degree selection, no degree scan. For lambda_* in {pi/2,pi,3pi/2}, a>=100 puts the selected j and j+/-1 inside the common interval 0<=lambda<=6; j=0 is used for lambda_*=0. One can verify this with pi<22/7 and j<=sqrt(2a lambda_*)+1/2. All four degrees are distinct once a is sufficiently large.

## 3. Weighted neighbors: why the apparent square-root error cancels

For j>=1 set Delta_+=(j+1)/a, Delta_-=-j/a and weights w_+=(j+1)/(2j+1), w_-=j/(2j+1). Then EXACTLY

 E Delta=1/a,
 E Delta^2=2lambda/a+1/a^2,
 E Delta^3=4lambda/a^2+1/a^3,
 E Delta^4=4lambda^2/a^2+6lambda/a^3+1/a^4.               (6)

Here E is only this two-term algebraic weighted sum, not a stochastic assumption. Expand exp(-i Delta) through degree3 and use the fourth-order remainder bound |Delta|^4/24. Equation(6) shows that all terms beyond 1-i/a-lambda/a are O_Lambda(a^-2). In particular, estimating the odd third moment by its absolute values would give an unnecessarily weak O(a^-3/2) term; its SIGNED sum is actually O(a^-2).

Write A(lambda)=lambda/2+i lambda^2/6. Applying (4) to the neighbors, Taylor-expanding the smooth function exp(-i Delta)A(lambda+Delta), and using E Delta and E Delta^2, gives

 [(j+1)/H_(j+1)+j/H_(j-1)]/(2j+1)
 =e^(-i lambda)[1-(A(lambda)+i+lambda)/a+O_Lambda(a^-2)].  (7)

The O constants can be bounded by the explicit constant in (4), the moments (6) and maxima of the first two derivatives of exp(-it)A(lambda+t) on [0,6]; these derivatives are explicit polynomials times a unit complex phase. Uniformity in j and BOTH neighbors is thus justified. No differentiating an unexplained j-dependent remainder is used.

For f_l=kF_l/(4pi), actual dimensionless graph speeds g=k h, and sign sigma_j=(-1)^j, the COMPLETE Gaunt-selected derivative gives

 D f0[P_j]=-sigma_j/H_j,
 D f1[P_j]=3sigma_j [1/H1]
              *[(j+1)/H_(j+1)+j/H_(j-1)]/(2j+1).

Since 1/H1=1-i/a+O(a^-2), equations(4),(7) prove

 D f0[P_j]=-sigma_j e^(-i lambda)+O(a^-1),
 a D(f1+3f0)[P_j]
       =3sigma_j e^(-i lambda)(-2i-lambda)+O(a^-1).       (8)

j=0 follows from Df0[P0]=-1 and Df1[P0]=3/(1+i/a)^2. Thus A003's neighbor cancellation is valid at the small-degree endpoint too.

## 4. The ACTUAL forcing, not a worst direction

Use signed real controls v_j=sigma_j g_j and row transform

 u=-delta f0,
 v=-a*delta(f1+3f0)/3-2i*u.

The limiting column is (e^(-i lambda),lambda e^(-i lambda)). At lambda=0,pi/2,pi,3pi/2 its real determinant is pi^2, not zero. The inverse is explicit: if u,v are the two complex outputs,

 c_pi=-Re(v)/pi,
 c_0=Re(u)-Re(v)/pi,
 c_pi/2=Im(v)/pi-(3/2)Im(u),
 c_3pi/2=Im(v)/pi-(1/2)Im(u).

For the ACTUAL J037 Newton right side, delta f0=0 and delta f1=-3pi/[(a+i)(a+pi+i)]. Therefore the transformed right side is

 (u,v)=(0, a*pi/[(a+i)(a+pi+i)])=(0,pi/a)+O(a^-2).

Together with rounding error O(a^-1/2), the true sufficiently-large finite matrix has bounded inverse and the source-correlated control has leading signed coefficients

 (c_0,c_pi/2,c_pi,c_3pi/2)=(-1/a,0,-1/a,0)+O(a^-3/2).    (9)

This does improve the actual linear step from the fixed-band costs. It does not contradict C004 or M001 because those fixed-degree subspaces omit the selected growing degrees. The approximate dimensionless height is -[1+(-1)^j P_j]/a with lambda_j near pi; its backward pole has leading height -2/a. It is not an arbitrary selected matrix vector.

## 5. What is still unpaid

The original PDE retains every q_l and every outgoing mode. Finite Gaunt selection proves only these exact derivatives of finite outputs. Equations(3)-(9) do NOT control the response at a moved wall, do NOT place zero inside a nonlinear inverse radius, and do NOT pay any increase of output order N. Large n is to be selected ONCE; no a->infinity endpoint qualifies as compact realization.

The physical height scale is O(1/(ka)), larger than C002's small excluded collar O(1/(ka^2)). Hence that collar gives no contradiction. A full nonlinear remainder fitting this O(1/a) coefficient ball is the first open arrow. C009 separately examines the first nonlinear term and strong geometry, without claiming the whole remainder.

Reproduction uses finite-product inequalities, exponential-series moments and exact neighboring-index identities only. No mathematical tool computation or external theorem is a premise; the previous module-execution denial remains unchanged.
