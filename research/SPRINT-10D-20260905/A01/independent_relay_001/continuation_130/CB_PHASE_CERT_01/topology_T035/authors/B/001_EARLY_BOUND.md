# B001 — first explicit all-n denominator calculation

AUTHOR_RESEARCH; same J034/v1, c=2, a=5/4 or3. No sign of Theta is asserted. Model request gpt-6-astra/ultra; backend UNKNOWN; fork=false; no descendants. Complete required T035/T034 inputs and T025 packet005 A proof were read before this calculation. The outgoing-series identity remains a dependency to be supplied by lead.

Write S_n=sum u_l P_l, u_n>0, lambda in[n(n+1),n(n+1)+4]. For n>=18:

1. The entire lower same-parity block has u_l>=0 and sum_(l<n)u_l <=u_n/(4n-6). Proof: its diagonal lambda-l(l+1) is at least4n-2, its nonnegative multiplication matrix4mu^2 has column sums at most4, and its single forcing coefficient from n is4n(n-1)/((2n-1)(2n+1))<1. The positive inverse Neumann series gives this explicit l1 bound.
2. The upper coefficients alternate: (-1)^r u_(n+2r)>0. This follows from the compressed positive-tail resolvent or its signed Jacobi inverse. An absolute l1 bound is sum_(l>n)|u_l| <=4u_n/(4n-2). Consequently |s_n|=|sum u_l|<9u_n/8 for every n>=18.
3. Put L_l(z)=(2l-1)!!/z^(l+1). For z in{5/2,6} and l>=18, -y_l(z)>=L_l(z). In the exact negative-half-integer Bessel series the first l+1 terms are positive; the alternating remainder starting at term l has decreasing magnitude since z^2/[2(l+1)]<=36/38<1. Thus that paired remainder is nonnegative.
4. The exact finite spherical-Hankel polynomial gives |h_l(z)|<=exp(z)L_l(z)<512 L_l(z). For l<n, same-parity log-convexity and the endpoint checks L_8(6)>=L_0(6), L_7(6)>=L_1(6) give L_l(z)<=L_(n-2)(z).
5. Rotate sum i^l u_l h_l by i^(-n). Its upper Neumann tail, including n, has one negative sign. All lower contamination is at most

  512 u_n L_(n-2)/(4n-6)
  =u_n L_n [512 z^2/((4n-6)(2n-1)(2n-3))]
  <=u_n L_n [18432/76230] <u_n L_n/4.

Therefore, CONDITIONED ONLY on the lead's exact outgoing-series representation and convergence,

  |H_n(a)| >= (4/3)(2n-1)!!/(2a)^(n+1),  n>=18.

This replaces an existential DtN constant with an explicit factorial lower bound. Since the actual incident projection of unit-L2 S_n satisfies |I_n(a)|<=sqrt2 and f_jn=-8pi I_n(a_j)/H_n(a_j), it yields

  |f_jn|<=6pi sqrt2 (2a_j)^(n+1)/(2n-1)!!, n>=18.

Pending work: write the full negative-half-integer series/sign proof; exact-rational checks and a full ordinary-Legendre output error ledger including both interface rows. The first integration blocker is the exact outgoing representation, not the old DtN existence estimate. Finite n<=17 phases and their actual coefficient enclosures remain A/lead work.
