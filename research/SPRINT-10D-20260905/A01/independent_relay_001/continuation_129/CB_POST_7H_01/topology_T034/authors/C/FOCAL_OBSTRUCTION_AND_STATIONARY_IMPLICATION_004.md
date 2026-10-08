# C004 — complete focal obstruction and an undivided stationary implication

AUTHOR_RESEARCH on the unchanged J034/v1. This follows C002–C003 and the specifically authorized full reads of A/INTERFACE_001 and M001/M002. No new geometry, source, peer report or old verdict is a premise. This is a new candidate proof step for M to reconstruct, not independent review or accepted theorem status.

## 1. Statement, scope and first open arrow

Use C002's exact normalization and notation. For either actual receiver j, Q_j=w_j q_j and A_j=w_j a_j are entire functions of the angular variable. The actual residual is nonzero; A_j is not identically zero. Let star mean f*(z)=conj(f(conj z)), and f_-(z)=f(-z).

We establish:

1. The actual A_j and E_j=Q_j*-Q_j,- are Fourier transforms (kernel exp(if z v), f=2) of densities b_j,e_j that extend to ENTIRE functions of v before restriction/zero extension to [-1,1]. Each restricted density has exact support [-1,1].
2. Q_j is NOT the Fourier transform of ANY finite-order distribution supported on that focal interval. This assertion does not presume that Q_j has a real-axis polynomial bound or a larger real compact support.
3. If the actual entire stationary identity Q_j A_j+Q_j* A_j*=0 holds, then necessarily

   A_j A_j,- = A_j* A_j,-*,
   Q_j Q_j,- = Q_j* Q_j,-*.                              (S)

The proof of3 uses a nonzero-bracket contradiction and does not divide through physical normal zeros or discard any common complex zeros. It supplies the support version of the first elimination in M002 without first asserting an unconditional Paley-Wiener bound for Q_j.

**First open arrow:** exclude the remaining actual physical-normal identity Q_j Q_j,-=Q_j* Q_j,-* (or otherwise prove a source-correlated useful direction) on this fixed prolate pair. This file does not supply that missing signed normal moment. Consequently it does not prove nonstationarity, finite useful descent, a near-root, or any CB/SC endpoint. At R=0, A=0; the nonzero-source assumption fails and no uniqueness consequence follows.

## 2. Dependencies and exact source equations

Read in full: the four T025/review_packet005 files and the T033 source-chain proof, as recorded previously. We use T025's reconstructed smooth-domain exterior forward map, fixed-geometry DtN, complete prolate ODEs, arbitrary-exponential d_jn decay, and polynomial eigenfunction derivative bounds. The new analytic/quotient arguments are proved below; no imported Paley-Wiener/Titchmarsh theorem is used as an unnamed black box. No external retrieval was required.

Write P_j=a_j^2-1, S_n(1)=s_n, epsilon_n=(-1)^n, kappa_n=-epsilon_n/B_n. All B_n below are the LOGARITHMIC radial endpoint coefficients, not M001's different notation for an incoming coefficient. In particular no notation collision is used as an identity.

The C002 calculation gives

 Q_jn=2 epsilon_n s_n/(P_j H_jn),
 (b_j)_n=16pi^2 f conj(d_1n-d_2n)/(P_j H_jn),
 A_j(z)=int_-1^1 exp(if z v)b_j(v)dv.

Direct conjugation, I_n=(-i s_n/f)(H_n-epsilon_n conj H_n), and B_n kappa_n=-epsilon_n give

 (E_j)_n=2if epsilon_n I_n(a_j)/(P_j |H_jn|^2),
 (e_j)_n=(E_j)_n/kappa_n=-2if d_jn/(P_j conj H_jn),
 E_j(z)=int_-1^1 exp(if z v)e_j(v)dv.                     (2.1)

For n>=6, the actual residual coefficient is nonzero by C002's positive shell energy. For all sufficiently large n, d_jn!=0 because I_n(a_j)=I_n(1)P_n(a_j), I_n(1)!=0 and P_n(a_j)>0. Thus b_j,e_j are nonzero. Their coefficients have arbitrary-exponential decay; the fixed-body estimate and |kappa_n|<=2 give |1/H_jn|<=C(1+n)^2 exp(Cn).

## 3. Entire density, including both endpoints

We strengthen the old interior analyticity at exactly the point needed for a finite endpoint order. Near z=1 put t=z-1 and let P_n(1)=1 be the regular radial solution. Its exact integral equation is

 P_n(1+t)=1+int_0^t [dv/(v(2+v))] int_0^v [lambda_n-f^2(1+w)^2]P_n(1+w)dw.

For complex |t|<=r<2, integrate on straight radial paths. The Volterra iterates are bounded by

 sum_(l>=0) [K_n r/(2-r)]^l/(l!)^2,
 K_n=lambda_n+f^2(1+r)^2.

Indeed each inner integration contributes a factor1/(l+1), and the outer integration of v^l contributes another; |2+v|>=2-r. Thus |P_n(1+t)|<=exp(C_r(n+1)). Since s_n has a polynomial upper bound, S_n=s_n P_n has a polynomial times exp(C_r n) bound in this disk. Reflection gives the same at -1. On complex compact sets avoiding +/-1, the first-order angular system with vector (S_n,S_n'/(n+1)) has coefficients O_K(n+1); its pathwise Gronwall bound is exp(C_K n). Covering a compact set by these paths and endpoint disks proves an exp(C_K n) bound everywhere on it.

Every coefficient sequence with arbitrary-exponential decay therefore defines an ENTIRE sum sum c_n S_n(z), with normal convergence on complex compact sets. In particular b_j and e_j are entire. Neither is zero, so neither can vanish on a real subinterval. Their restrictions, zero-extended, have exact support [-1,1], and their nonzero endpoint germs have finite vanishing order. Equation(2.1) also gives entire E_j. No assumption about sign or phase of either density has been made.

For Q_j we also need arbitrary-exponential decay. For n sufficiently large, lambda_n>f^2, define on0<=mu<=1

 V_n=S_n^2+[(1-mu^2)/(lambda_n-f^2 mu^2)](S_n')^2.

Differentiating its exact angular ODE yields

 V_n'=2mu[lambda_n+f^2-2f^2 mu^2](S_n')^2/(lambda_n-f^2 mu^2)^2 >=0.

Regularity gives V_n(1)=s_n^2. By parity |S_n(mu)|<=s_n on[-1,1], hence L2 normalization implies s_n>=1/sqrt2. For any fixed X>1 the old regular comparison gives, with m=floor(n/2),

 P_n(X)>=(1/3)[X+(1/2)sqrt(X^2-1)]^m

for sufficiently large n. Since |I_n(X)|<=sqrt2 and kappa_n=I_n(X)/(s_n P_n(X)), choosing X as large as needed proves arbitrary-exponential decay of kappa_n. Finally

 Q_jn=-2 s_n kappa_n B_n/(P_j H_jn)

has the same decay. Therefore Q_j is entire. This conclusion alone is NOT a real-axis growth estimate.

## 4. An actual normal cannot have only focal distribution support

Suppose, to obtain a contradiction, that for this actual j

 Q_j(z)=<T(v),exp(if z v)>,  supp T subset [-1,1],          (4.1)

where T is a finite-order distribution. The finite Fourier identity int exp(if z v)S_n(z)dz=kappa_n S_n(v), integrated in real z from-1 to1, gives

 Q_jn/kappa_n=<T,S_n>.

Polynomial fixed-order derivative bounds for the regular S_n at both endpoints imply |Q_jn/kappa_n|<=C(n+1)^N. Hence |B_n/H_n(a_j)| is polynomially bounded, since Q_jn/kappa_n=-2s_n B_n/[P_j H_n(a_j)] and s_n>=1/sqrt2.

We now contradict this using only the actual fixed-body forward problem. Put a=a_j and choose a fixed X>a sufficiently large. For all sufficiently large n, lambda_n>f^2 X^2; P_n is positive increasing on[1,X]. Let u_n(xi)=H_n(xi)/H_n(a), the actual outgoing separated solution with boundary trace S_n on xi=a. The fixed-geometry exterior map from H1/2 on the wall to H1 on a truncated exterior, followed by the trace on xi=X, gives

 |u_n(X)|<=C_X(n+1)^N0.                                  (4.2)

Both fixed surfaces are smooth and separated; multiplication by their bounded metric densities makes their surface L2 norms comparable to the normalized angular norm. This is a FORWARD trace bound, not a matching inverse.

The exact regular/outgoing Wronskian gives

 u_n(X)/P_n(X)=1/P_n(a)+2[B_n/H_n(a)] J_n,
 J_n=int_a^X dxi/[(xi^2-1)P_n(xi)^2].                    (4.3)

The old fixed-a Volterra upper bound P_n(a)<=C_a(n+1)exp(C_a n), and the lower bound for P_n(X) above, allow X to be chosen so large that P_n(X)/P_n(a) grows exponentially. By(4.2), |u_n(X)/P_n(X)|<=1/[2P_n(a)] for large n. Also J_n<=(X-a)/[P_j P_n(a)^2]. Equation(4.3) then yields

 |B_n/H_n(a)|>=P_j P_n(a)/[4(X-a)].                       (4.4)

The SAME old positive comparison at the fixed a>1 gives

 P_n(a)>=(1/3)[a+(1/2)sqrt(a^2-1)]^floor(n/2).

Its base exceeds1. Equation(4.4) contradicts polynomial growth, proving claim2. Notice that X is a fixed analytical comparison surface, not a changed physical wall, remote array or new incident source. The complete actual exterior field is evaluated only in its own exterior.

## 5. A special entire-quotient lemma, proved with all its hypotheses

Let b be a nonzero ENTIRE function, restricted and zero-extended to[-1,1], and let

 A(z)=int_-1^1 exp(if z v)b(v)dv,
 D(z)=A(z)A(-z)-A*(z)A*(-z).

If D is not identically zero, its inverse density d is an even, compactly supported continuous convolution difference on[-2,2]. For0<v<2 its explicit convolution formulas integrate entire functions over[v-1,1]. They extend analytically through v=2 by a change to a fixed parameter interval; they are analytic on the whole side0<v<=2. Reflection treats the negative side. If d vanished on any open positive interval, analytic continuation would make it zero on(0,2); evenness and continuity would then imply d=0. Thus nonzero D forces exact support[-2,2], with a finite nonzero endpoint jet at2 and-2. Possible derivative jumps at0 are retained. This is a direct convolution proof for these analytic densities, not a blanket claim about arbitrary smooth compact sources.

Suppose further that Q is entire and

 QD=N,                                                   (5.1)

where N is a Fourier transform of an L1 density supported on[-3,3]. Then Q is the Fourier transform of a finite-order distribution supported on[-1,1]. Here and below the frequency convention includes the same f.

Proof: integrate D's density by parts sufficiently many times on[-2,0] and[0,2]. If its first nonzero endpoint derivative produces power z^-p, the leading term in the upper half-plane is c exp(-2ifz)/z^p, c!=0. The other endpoint and ALL derivative jumps at0 are the remaining finite endpoint sums; the integral remainder is bounded by C_L exp(2f|Im z|)/|z|^L. Choose L>p and C0 sufficiently large. Uniformly for large |z| with |Im z|>=C0 log(2+|z|), the appropriate outer endpoint dominates both the opposite endpoint and the knot0 terms. Therefore

 |D(z)|>=c0 exp(2f|Im z|)/|z|^p,
 |Q(z)|<=C(1+|z|)^p exp(f|Im z|)                         (5.2)

in that region. This includes the lower half-plane by evenness of d; none of D's zeros is divided through in a region without an established lower bound.

We justify the remaining growth inside the logarithmic band. An entire quotient of two finite-exponential-type entire functions has finite exponential type. To see this, remove their finite zero powers at0. Jensen's formula gives mean log^-|D|<=mean log^+|D|+C on circles avoiding zeros. Since log^+|N| and log^+|D| are O(r), the mean log^+|N/D| is O(r). The Poisson majorant for the entire quotient on a circle of radius between2r and3r bounds log M_Q(r) by O(r). This proof includes all common zeros.

Choose even logarithmic boundary curves y=+/-eta(x), eta(x)=C1 log(2+|x|)+Y0, with constants ensuring(5.2) holds outside them. There Q is polynomially bounded in |x|. Choose K>eta(0) and an integer M larger than that polynomial exponent. On the domain |y|<eta(x), the pole of (z+iK)^-M lies outside. Apply the maximum principle on its finite vertical truncations to

 Q(z)(z+iK)^-M exp(-epsilon z^2),  0<epsilon<=1.

On the logarithmic boundaries the bound is uniform in epsilon, because x^2-eta(x)^2 is bounded below. On the vertical ends finite exponential type is overwhelmed by exp(-epsilon x^2). Let the ends tend to infinity and then epsilon down0. This proves a polynomial bound for Q on the real axis. Apply the same argument to Q(z)exp(ifz)/(z+iK)^M in the upper logarithmic half-band, with the newly established real-axis bound on its lower boundary. For the lower half-band use exp(-ifz) and z-iK. Increase M if needed. Together with(5.2) this gives the global estimate

 |Q(z)|<=C(1+|z|)^M exp(f|Im z|).                         (5.3)

Finally, after rescaling t=fz, Q(t/f) on the real axis defines a tempered inverse-Fourier distribution. It is supported on[-1,1]: pairing with a smooth compact test function supported in(1+delta,infinity), shift the Fourier integration line into the lower half-plane by Y. Repeated integration by parts in the test transform pays arbitrary real-direction polynomial factors; (5.3) supplies exp(Y), while the test support supplies exp(-(1+delta)Y). Let Y increase to infinity to get zero. For support below-1 use the upper shift. Vertical contour sides vanish by those same arbitrary derivative estimates. This proves the stated distribution support and recovers Q as its Fourier transform. No claim of an L2 inverse is required.

## 6. Apply the lemma to the actual undivided stationary identity

Suppose Q A+Q* A*=0. E=Q*-Q_- satisfies E*=-E_-. Eliminating reflected equations algebraically, without taking any quotient, gives

 Q [A A_- - A* A_-*]
   =-E A* A_- + E_- A* A_-*.                            (6.1)

The right side is a Fourier transform of an L1 convolution density supported on[-3,3], because E,A have the exact restricted analytic densities already proved. If its bracket D were nonzero, section5 would force Q to be a Fourier transform of a focal-supported distribution. Section4 excludes that for this ACTUAL normal. Hence D=0.

Multiply the original stationary identity and its reflected identity. Because D=0, their product implies

 [Q Q_- - Q* Q_-*] A A_-=0.

The actual A is nonzero, so A A_- is a nonzero entire function. The integral-domain property of entire functions yields the second equation(S). This argument preserves every common zero. It never divides through a physical normal, an actual source value, or an unknown complex zero.

## 7. Actual interpretation and reproducibility

The stage has gained a complete focal-density proof for the actual adjoint/correction and a conditional stationary implication on the same prolate pair. It has NOT gained the missing sign that would exclude(S). Replacing(S) by an old sphere signed moment would be a scope error. A future proof of its failure must use the actual prolate Q, all modes and fixed original plane.

R=0 would give A=0 and void the last use of nonzero A. The actual pair has R!=0 by the explicit n>=6 shell argument, but this remains a selected-anchor fact and not full-CB injectivity. Every self-source/gradient identity at a hypothetical exact match remains automatic.

No strong geometry step, error budget or non-diagonal protection follows merely from(S). Physical normalization remains F_x=F_y/k, q_x=k q_y, a_x=a_y; multiplying the traces by nonzero fixed real constants changes none of these zero identities or support arguments.

Reproduce using C002–C004 and the exact four T025 sources; the mathematical checks are algebraic/analytic, with no numerical certificate. All proof steps above are author-side and need independent reconstruction before being adopted as a carrying theorem. Service NOT_SUBMITTED; no Lean or theorem promotion. The only first open arrow is the actual prolate normal-product exclusion or a replacement signed response estimate on J034/v1.
