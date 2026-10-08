# Complete source chain for S1–S3

All arguments concern actual full outgoing fields. The independently stored signed-moment proof PROOF_S_MOMENT.md proves S1 from the exact radial response, its positive Hankel polynomial, contiguous Wronskians and analytic all-radius inequalities. That complete proof is a necessary part of this packet. This file supplies the entire remaining chain; no complex-order contour asymptotic is a premise.

## 1. Physical representation and the actual source bound

Let Gamma_j be each own complete wall and q_j=partial_nu U_j, material-outward. The outgoing fundamental solution is Phi=e^(ik|x-y|)/(4pi|x-y|), with (Delta+k^2)Phi=-delta. Green representation and the interior identity for the known ENTIRE plane give

 s_j(x)=-integral_Gamma_j Phi(x,y)q_j(y)dS_y,
 F_j(theta)=-integral_Gamma_j q_j(y)e^(-ik theta.y)dS_y.

Only the mathematical layer is globally defined; the physical s_j is identified with it in its OWN exterior. No unknown field is evaluated through either solid. Choose L enclosing both walls, K=kL, M=sum_j integral|q_j|. These are finite for the fixed actual pair; they are not uniform geometry constants.

Use complex orthonormal harmonics with Y_l,-m=conjugate(Y_lm). The complete plane expansion is

 e^(ik theta.y)=4pi sum_lm i^l j_l(k|y|)Y_lm(theta)conjugate(Y_lm(yhat)).

It follows from Rodrigues projection in the zonal case and rotation/addition for all m. The regular series

 j_l(s)=s^l/(2l+1)!! sum_(n>=0) (-1)^n s^(2n)/[2^n n! product_(r=1)^n(2l+2r+1)]

gives |j_l(s)|<=e^(K^2/6) K^l/(2l+1)!! for0<=s<=K. Consequently g=conjugate(F1-F2) has

 g_lm=-4pi i^l sum_j sigma_j integral_Gamma_j conjugate(q_j)j_l(k|y|)conjugate(Y_lm(yhat))dS,
 ||g_l||_ell2m<=4pi M e^(K^2/6) sqrt((2l+1)/(4pi)) K^l/(2l+1)!!,
 sigma_1=1,sigma_2=-1.

The vector bound uses the complete addition identity sum_m|Y_lm|^2=(2l+1)/(4pi). All coefficients are present, including their conjugations and physical measures.

## 2. Exact receiver multiplier and all azimuths

Rotate d to e3, keeping its unit coefficient. Set z=kR, h_l=j_l+i y_l and Q_l=-ik/(z^2 h_l(z)). The complete zero-wall radial solution and the Wronskian give

 q(t)=sum_(l>=0)(2l+1)i^l Q_l P_l(t),
 a_lm=4pi(-i)^l Q_l g_lm.

Every h_l(z) is nonzero for positive real z. The positive polynomial proved in PROOF_S_MOMENT gives |Q_l|<=k z^(l-1)/(2l-1)!!. Hence

 ||a_l||_ell2m <= C sqrt(l+1) (zK/4)^l/(l!)^2.

The harmless polynomial factor follows from the central-binomial bounds in the exact double factorials. All finite low degrees are included in C. For a fixed integer m, mu=|m|, write

 Y_lm(t,phi)=kappa_lmu (1-t^2)^(mu/2) P_l^(mu)(t)e^(im phi),
 kappa_lmu=sqrt[(2l+1)/(4pi) (l-mu)!/(l+mu)!],
 A_m(t)=sum_(l>=mu) kappa_lmu a_lm P_l^(mu)(t).

The derivative is the ordinary mu-th derivative, and this phase convention gives an orthonormal basis. Each A_m is ENTIRE: the polynomial factor (1-t^2)^(mu/2) is not part of its definition. Cauchy's derivative formula and the Legendre bound give |P_l^(mu)(t)|<=mu![C(1+|t|)]^l. Summing the full two-factorial bound proves

 log^+ max_(|t|<=r)|A_m(t)|<=C_m sqrt(1+r)+C_m log(2+r).

For example sum x^l/(l!)^2<=exp(2sqrt(x)), and fixed polynomial l factors are paid by differentiation or a larger constant. No common finite m cutoff is used.

The undivided physical identity Re(q a)=0 yields on -1<t<1, and then by entire continuation,

 q A_m+q^* A_-m^*=0 for every m,
 f^*(t)=conjugate(f(conjugate(t))).

For m>0 the combinations B_m=(A_m+A_-m)/2 and C_m=(A_m-A_-m)/(2i) each obey qb+q^*b^*=0 and the same order-at-most1/2 bound. For m=0 use A0. If a!=0 at least one such b is nonzero. Neither meridian pole nor a zero of q is divided through.

## 3. Exact order of q and the smaller reflected error

For fixed z>0, the Frobenius expansion of y_l is

 y_l(z)=-(2l-1)!! z^(-l-1) sum_(n>=0) c_n z^(2n),
 c0=1, c_n=c_(n-1)/[2n(2l+1-2n)].

The radial ODE gives this recurrence. Its parity is opposite to j_l, so a regular j_l addition is excluded; the leading coefficient follows from the elementary y0 and radial recurrence. For all n>=1,l>=1 the absolute denominator is >=2l. For l>z^2/2 the relative error from n>=1 is therefore at most [z^2/(2l)]/[1-z^2/(2l)]. Together with the regular Bessel series this proves, at fixed z as l tends to infinity,

 -y_l(z)=(2l-1)!! z^(-l-1)(1+O_z(l^-1)),
 Re Q_l >= c_z k z^(l-1)/(2l-1)!! >0

for all sufficiently large l. Upper bounds have already been paid by the positive Hankel polynomial. The Legendre estimate |P_l(t)|<=(|t|+sqrt(1+|t|^2))^l thus gives q entire of order at most1.

For tau>0, P_l(i tau)=i^l R_l(tau), where R_l has nonnegative coefficients and leading coefficient (2l-1)!!/l!. This follows directly from Rodrigues' polynomial formula, whose signs cancel after t=i tau. Thus

 Re q^*(i tau)=sum_l(2l+1)Re Q_l R_l(tau)
 >= c(k/z) sum_(l>=l0)(2l+1)(z tau)^l/l! - P(tau)
 >= c'(1+tau)e^(z tau)

for large tau, where P is the finite polynomial from the low degrees. Therefore q has order exactly1. No claim about a quotient indicator is inferred.

Put q_-(t)=q(-t), e=q^*-q_-. Exact coefficients give

 e(t)=sum_l(2l+1)(-i)^l [2ik j_l(z)/(z^2|h_l(z)|^2)] P_l(t).

The regular Bessel series and the lower Hankel bound give coefficient magnitude at most C(l+1)^(3/2)(z^3/8)^l/(l!)^3. Hence log^+ M_e(r)<=C r^(1/3)+C log(2+r). The elementary inequality sum x^l/(l!)^3<=exp(3x^(1/3)) follows by grouping the exponential series and using (3l)!/(l!)^3<=3^(3l). In particular e has order at most1/3. Star and reflection give e^*=-e_-.

## 4. Quotient lemma with common zeros retained

If f,g have maximum-modulus logarithms O(r^rho+log r), g is not identically zero, and h=f/g is entire, then h has the same order upper bound. To prove it, remove finite origin-zero powers so Jensen applies with nonzero origin value. On circles avoiding boundary zeros, Jensen gives mean log^-|g|<=mean log^+|g|+C. Therefore mean log^+|h|<=mean log^+|f|+mean log^-|g|=O(r^rho+log r). The Poisson majorant for the subharmonic log^+|h| bounds its maximum on radius r by at most three times that mean on a circle of radius between2r and3r. Such radii avoiding zeros exist. This proves the assertion, including all common zeros, without a false pointwise product-growth rule.

For the nonzero b from section2, reflect qb+q^*b^*=0 and substitute q^*=q_-+e. Exact elimination gives

 q [bb_- - b^*b_-^*] = -e b^* b_- + e_- b^* b_-^*.

If the bracket were nonzero, the quotient lemma would force q to have order at most1/2, contradicting section3. Thus bb_-=b^*b_-^*. Multiplying the original equation and its reflected equation, then using this equality and the integral-domain property of entire functions, gives

 q q_-=q^* q_-^*.

S1's strictly negative physical moment excludes this identity on the real interval. Therefore no nonzero b exists, every A_m vanishes, a=0, and the exact nonzero multipliers Q_l give g=0. This proves S2.

For a receiver centered at x0, let y=x-x0 and q_c(y)=exp(ik d.x0)q0(y). The transformed testing density is g0(theta)=exp(ik d.x0)exp(-ik theta.x0)g(theta). Then Re(q_c N_c g)=Re(q0 N0 g0). Multiplying the compact-wall Fourier source by these exact phases preserves the coefficient argument with translated source positions. This proves the stated translation qualification.

## 5. Actual finite descent and its boundary

Suppose the receiving ball is D1 of the actual pair and r=F1-F2!=0. Section4 gives G=Re(q N_D1 conjugate(r)) not identically zero. It is real smooth, indeed analytic on the real sphere. The complete reciprocal shape formula is

 dotF1(theta)=-integral_(wall1) h q partial_nu U_D1(x;-theta)dS,
 J'[h]=-2 integral_(wall1) h G dS, J=||F1-F2||^2.

For completeness, an outgoing solution w with wall datum f has far field integral f partial_nu U(x;-theta)dS. This follows by adding the whole-boundary bilinear Green identities for w and the outgoing scattered testing field; their infinity Wronskian cancels. Differentiating the actual zero wall gives f=-h q. The reciprocal testing family, integrated against conjugate(r), is exactly N_D1 conjugate(r). Thus all factors and the full source are retained.

Take h=G. Then J'[h]=-2||G||^2<0. A compactly supported normal extension is an ambient diffeomorphism for sufficiently small parameter; on the sphere it gives a positive smooth radial graph. Protect a compact witness in the symmetric difference by reducing the displacement below its clearance. The other obstacle is unchanged. Fixed-domain pullback of the complete outgoing problem proves differentiability (a full forward construction is included as DEP_C090_C091.md). Hence J(epsilon)=J(0)-2epsilon||G||^2+o(epsilon), proving S3 for some arbitrarily small positive epsilon.

There is no uniform step or relative gradient lower bound in this argument. Once the ball moves, section2's exact receiver multiplier no longer applies. The target at r=0 is not contradicted. The old C091 near-diagonal example is a separate precise warning about efficiency, not a premise of S1 or S2.
