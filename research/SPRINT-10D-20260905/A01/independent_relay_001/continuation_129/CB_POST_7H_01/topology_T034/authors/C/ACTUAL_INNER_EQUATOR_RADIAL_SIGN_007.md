# C007 — actual radial sign at the inner equator, after M004

AUTHOR_RESEARCH on J034/v1. M004_TYPE_ONLY_REMAINING_BRANCH_COUNTERTEST.md was read FULL at M's request. Its abstract model is correctly scoped: larger support plus focal E cannot reject the last branch. No such model is identified with an actual normal. The following calculation instead uses the exact original-plane coefficients at a1=5/4, f=2.

## 1. Every regular radial factor is positive at the actual INNER wall

Let tau=arcosh xi, tau1=log2. The regular radial P_n, normalized P_n(1)=1, obeys

 P_tau_tau+coth(tau)P_tau+q_n(tau)P=0,
 q_n=f^2 cosh(tau)^2-lambda_n <=25/4,
 P(0)=1, P_tau(0)=0.

Set C=5/2 and V(tau)=1-C^2 tau^2/4. For0<=tau<=log2<7/10, V>=15/64>0, V'<=0, and

 V''+coth(tau)V'+q_n V
 <= (C^2/2)(1-tau coth(tau))-C^4 tau^2/4 <=0.

The regular Wronskian satisfies
 [sinh(tau)(P'V-PV')]'=-sinh(tau)P [V''+coth(tau)V'+q_n V]>=0
as long as P>0. Hence (P/V)'>=0, so a first zero of P is impossible and

 P_n(5/4)>=15/64 for EVERY n>=0.                         (1.1)

The rational bound log2<7/10 follows, for example, because the first five positive terms of exp(7/10) already exceed2. No radial scan, numerical approximation or simple-shell-spectrum assumption enters(1.1). It is a positivity statement for each regular INCIDENT radial factor, not for the complete normal q_j at every physical point.

## 2. The actual finite-Fourier phase has a fixed sign

Write kappa_n=i^n rho_n. In fact rho_n>0 for every f>0 under S_n(1)>0. Here is the sign justification rather than a recalled convention. The real even angular operator is the Legendre operator plus f^2 mu^2. Each regular eigenvalue is simple, so normalized S_n and kappa_n vary continuously with f, and kappa_n never vanishes by the incoming coefficient/Wronskian proof. Parity implies kappa_n/i^n is real. Its sign may therefore be determined at small positive f.

Let ell_l=sqrt((2l+1)/2)P_l^Legendre. Multiplication by mu has coefficients a_l=(l+1)/sqrt((2l+1)(2l+3))>0, so the off-diagonal ell_l to ell_(l+2) coefficient of mu^2 is a_l a_(l+1)>0. A bounded-operator resolvent expansion about the isolated Legendre eigenvalue n(n+1) gives the normalized eigenfunction's lowest-parity coefficient at its first nonzero order: it is f^(n-r) times the product of those positive off-diagonal coefficients divided by the positive gaps n(n+1)-l(l+1), with r=0 for even n and r=1 for odd n. The shortest downward chain is unique at that order. Thus that coefficient is positive. This resolvent expansion is the ordinary convergent Neumann series for sufficiently small f^2 relative to the fixed eigenvalue gap; no asymptotic interchange over n is needed.

For even n=2m, integral S_n is positive at its leading small-f order, while S_n(0) has sign(-1)^m. The identity I_n(0)=kappa_n S_n(0) gives kappa_n sign i^n. For odd n=2m+1, I_n'(0)=if integral mu S_n has positive imaginary leading coefficient, and S_n'(0) has sign(-1)^m, giving the same result. Nonvanishing continuity carries rho_n>0 to f=2 for each n. The signs of S_(2m)(0) and S_(2m+1)'(0) remain their Legendre signs: crossing zero would give both Cauchy values zero at0, impossible for a nonzero regular eigenfunction.

## 3. A strict actual sign at mu=0

At the actual inner level let

 H_n(5/4)=i^n[K_n+i J_n],   K_n real,
 J_n=(f rho_n/2)P_n(5/4)>0.                              (3.1)

This is an exact consequence of H_n-epsilon_n conj(H_n)=if kappa_n P_n, not an adjustable outgoing phase. For even n write S_n(0)=i^n t_n with t_n>0. Then the nth contribution to the actual weighted normal at the equator is

 Q_1n S_n(0)=2 s_n t_n/[P_1(K_n+i J_n)],
 Im[Q_1n S_n(0)]=-2 s_n t_n J_n/[P_1|H_n|^2]<0.          (3.2)

The complete series converges absolutely by C004's entire normal proof. Every even term has the SAME strict imaginary sign, and odd terms vanish at0. Therefore

 Im Q_1(0)<0.                                            (3.3)

Likewise, for odd n, S_n'(0)=i^(n-1)t'_n with t'_n>0. Its contribution to Q_1'(0) is 2i s_n t'_n/[P_1(K_n+i J_n)], so

 Re Q_1'(0)>0.                                           (3.4)

This is a full-source sign using the actual unit plane, all radial factors and the entire tail. It is neither the sphere strict moment nor an independently chosen density. In particular the actual equatorial normal is NONZERO, though no global normal-zero exclusion follows.

## 4. Exact remaining scalar gate and strong-cost interpretation

If the zero-bracket branch Q_1 Q_1,-=Q_1* Q_1,-* held, evaluation at0 would make Q_1(0)^2 real. Equation(3.3) forces

 Re Q_1(0)=0,
 equivalently sum_(n even) 2 s_n t_n K_n/[P_1|H_n|^2]=0.  (4.1)

No sign has been proved for the complete real sum in(4.1). The K_n have outgoing radial phase and must NOT be presumed positive in the finite low head; the high-order positivity/growth from C004 does not settle that sum. Thus a rigorous nonzero bound for this ACTUAL scalar would already reject the inner-body criticality branch. This is a narrower physical computation, not a conclusion that it has been completed.

If (4.1) were excluded, continuity would give an actual open equatorial patch with nonzero self-energy gradient. To use it for the PAIRED residual, C004's implication would rule out complete pair stationarity, but a useful paired direction and its common strong norm/finite remainder would still need to be extracted. Nothing here pays a uniform inverse, near-root or cumulative correction. The separate transverse path of C005 already has exact strong normalization, a protected geometry margin and a quartic remainder; its independent same-pair sign Theta is still unpaid.

Actual branch status: the abstract M004 model is NOT a physical disproof; it lacks(3.1)–(3.4). We have not proved that its functional form cannot accidentally meet all physical radial coefficients for some parameters, so no stronger rejection is fabricated. The only primary carrying open arrow remains a complete actual signed response/normal-product exclusion, with(4.1) a concrete newly isolated scalar subtest.
