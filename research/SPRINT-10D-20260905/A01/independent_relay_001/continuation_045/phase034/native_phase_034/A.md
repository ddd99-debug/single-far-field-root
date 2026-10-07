# Complete proof of the phase034 critical-circle countertest

## Dependency and scope boundary

This proof is standalone. It does not use any prior PASS, numerical diagnostic, or phase033 topology theorem as a premise. It constructs one actual original-incidence field by a complete infinite system, certifies its actual normal trace zero, and proves the local obstruction to a second wall for that SAME field. The arithmetic source and executed output are appended in full to P.md. Finite collocation located the parameters but is not evidence for the assertions below.

The relevant primary grounding is Bo Wang, Wenzhong Zhang and Wei Cai, *Fast Multipole Method For 3-D Helmholtz Equation In Layered Media*, paper_id WWC1902, arXiv:1902.05132, Section2.1 Theorem3, equations(5),(7),(8). Their exact statement in that context is: with r2=r1+b, |r1|<|b|, an outgoing spherical harmonic h_n(k|r2|)Y_n^m(r2hat) expands in regular harmonics j_nu(k|r1|)Y_nu^mu(r1hat); the coefficient is 4pi(-1)^m i^(nu-n) times the sum over q of i^q h_q(k|b|) conjugate(Y_q^(mu-m)(bhat)) times their Gaunt integral. Y is normalized as their equation(1), and the Gaunt integral is expressed by the two Wigner3j factors of equation(8). The paper's definitions, addition statements, and complete subsequent plane-wave/Legendre proofs (Lemmas4,5 and Proposition6) were read in the full extraction. Its Theorem3 cites classical addition results; it is not imported as an unprovided black box. The needed zonal identity and all convergence bounds are proved below with their phases and normalization. No modified-Helmholtz theorem returned by search is used.

## 1. Elementary radial and angular foundations

First take k=1,d=e_z, a=3. Set D_l=(2l-1)!! with D_0=1, E_l=(2l+1)!!, and P_l(1)=1. Rodrigues' formula, integration by parts and the beta integral give

 (1/2) integral_-1^1 exp(ir mu)P_l(mu)dmu=i^l j_l(r),
 j_l(r)=r^l/E_l sum_{j>=0} (-r^2)^j/[2^j j! product_{s=1}^j(2l+2s+1)].                 (1)

The absolute series proves the coefficient-one plane expansion and

 |j_l(3)| <= 3^l/E_l exp(9/(4l+6)).                                                  (2)

The outgoing radial functions obey h_0=-i exp(iz)/z, h_1=-exp(iz)(z+i)/z^2 and h_{l+1}=(2l+1)h_l/z-h_{l-1}. Induction gives

 h_l(z)=(-i)^(l+1) exp(iz)/z sum_{j=0}^l (l+j)!/[j!(l-j)!] (i/(2z))^j.

Factoring the highest inverse power rewrites the sum as D_l z^(-l) times a polynomial whose p-th coefficient in magnitude is at most1/p!: the extra factor is product_{j=0}^{p-1} 2(l-j)/(2l-j), between0 and1. Hence

 |h_l(z)| <= exp(|Im z|+|z|) D_l/|z|^(l+1).                                       (3)

For positive real r there is the exact identity

 |h_l(r)|^2=r^(-2) sum_{j=0}^l A_lj r^(-2j),
 A_lj=(l+j)!(2j)!/[(l-j)!(j!)^2 2^(2j)].                                          (4)

To check it without an external radial theorem, w=|r h_l|^2 is a polynomial in r^(-2) with constant term1, by the finite formula and conjugation. The radial ODE gives w'''+4(1-l(l+1)/r^2)w'+4l(l+1)w/r^3=0. Substitution gives A_l,0=1 and A_l,j+1=(2j+1)[l(l+1)-j(j+1)]A_lj/[2(j+1)], exactly(4). Consequently h_l(3) is nonzero, |h_l(3)|>=D_l/3^(l+1), and |h_l(r)/h_l(3)|<=3/r for real r>=3.

The elementary Legendre product identity is P_l P_m=sum_n a_lmn P_n. Coefficients vanish unless |l-m|<=n<=l+m and l+m+n is even. With g=(l+m+n)/2,

 a_lmn=(2n+1)(g!)^2(2g-2l)!(2g-2m)!(2g-2n)! /
       {[(g-l)!(g-m)!(g-n)!]^2(2g+1)!}.                                           (5)

For a direct algebraic verification, the initial m=0 coefficient is delta_ln. Multiplication by mu and the Legendre recurrence require

 a_l,m+1,n=(2m+1)/(m+1)[n/(2n-1)a_l,m,n-1+(n+1)/(2n+3)a_l,m,n+1]
             -m/(m+1)a_l,m-1,n.

Substitution of(5), cancelling the factorials, gives this identity including the triangle endpoints (out-of-range terms are zero). Induction proves(5). Its coefficients are nonnegative and their sum is1, by evaluation at mu=1.

For clarity the translation phase is also derived. Put H_l(y)=|y|^lP_l(y_z/|y|), a solid harmonic. The vanishing of its tensor traces gives H_l(grad)h_0=(-1)^l h_l P_l. For a regular zonal Helmholtz field sum_m c_m j_m(r)P_m(mu), applying H_m(grad) at0 gives c_m/(2m+1), either from(1) and angular orthogonality or by its leading solid harmonic. Homogenizing(5) and applying the differential operators to h_0 uses Delta h_0=-h_0, and gives

 h_l(|L e_z+y|)P_l((L+y_z)/|L e_z+y|)
 = sum_m (2m+1)j_m(|y|)P_m(y_z/|y|)
       sum_n a_lmn i^(m-l+n) h_n(L).                                               (6)

The sign is (-1)^[l+(m+l-n)/2+n]=i^(m-l+n). The identity first holds near0 by the coefficient functionals; its absolute estimates below, with radius3 replaced by a slightly larger radius, extend it to the receiving sphere. Reflection of the shift to -L adds (-1)^(m+l). This also establishes the complex-parameter identity by locally uniform holomorphic continuation; no different radial branch is identified.

## 2. The exact whole-boundary equations and their infinite inverse

Let c vary near the exact decimal C in the statement. The two centers are +/-c e_z and L=2c. Use outgoing basis h_l(r_i)P_l(mu_i)/h_l(3). For even incident cos z write the right-ball coefficients x_l, and the left coefficients (-1)^l x_l; for odd sin z use y_l and -(-1)^l y_l. Equation(6) gives

 (I+M)x=g^c, (I-M)y=g^s,
 M_ml=(2m+1)j_m(3)/h_l(3) sum_n a_lmn i^(m+l+n)h_n(2c),
 g^c_m=-(2m+1)j_m(3)cos(c+m pi/2),
 g^s_m=-(2m+1)j_m(3)sin(c+m pi/2).                                                (7)

The ACTUAL plane exp(iz), with coefficient one, has

 b_+,l=x_l+i y_l, b_-,l=(-1)^l(x_l-i y_l).                                         (8)

For complex c the forcing in(7) is holomorphic, not defined using real/imaginary parts. The code uses pp=i^m exp(ic), mm=i^(-m)exp(-ic), then cos=(pp+mm)/2 and sin=(pp-mm)/(2i), retaining this distinction.

Put ||z||_1=|Re z|+|Im z|. Uniformly for the complex L1 ball ||c-C||_1<=.01 (which contains the Euclidean disk |c-C|<=eta=.005),

 ||M_ml||_1 <= K q^(m+l), K=10^9, q=2/5.                                          (9)

Here 15<|2c|<16 and |Im(2c)|<.04. The finite absolute Hankel polynomial of index n is coefficientwise at most that of index m+l, since n<=m+l; using(3) for that larger polynomial is legitimate even where D_n/|2c|^n is not monotone. Equations(2),(4),(5) bound its Euclidean contribution by

 (3/15) exp(16.04+1.5) (3/15)^(m+l) D_{m+l}/(D_m D_l).

The last factorial ratio is <=2^(m+l). Indeed, for fixed m+l its maximum is at balanced indices since D_{r+1}/D_r=2r+1 increases. For total2n the balanced ratio divided by2^(2n) has successive ratio (4n+1)(4n+3)/[4(2n+1)^2]<1, starting at1. For total2n+1 the extra factor is (4n+1)/[2(2n+1)]<1. Finally complex L1 is at most twice modulus and .4 exp(17.54)<.4*3^18<10^9. This proves(9) for EVERY pair of indices.

Use the weighted Banach space sum_l tau^l ||x_l||_1<infinity, tau=11/10. For weighted variables X_l=tau^l x_l the matrix entries satisfy

 ||Mtilde_ml||_1 <= K rho^m b^l, rho=.44, b=4/11.

If N=80 and the finite upper-left block is retained, the norm of its omitted part on this L1 sequence space is at most

 Delta_N=2K rho^N/(1-rho).                                                        (10)

For a core column this follows by summing omitted rows; for a tail column sum all rows, and use b^N<=rho^N. Thus the inequality concerns the WHOLE operator, including tail-to-tail entries.

The supplied arithmetic certifies both finite cores on the entire complex c ball. If B is its computed finite inverse candidate, beta=max(1,||B||_1), and q0 encloses ||I-B A_N||_1, then

 q0+beta Delta_N<1/2                                                              (11)

implies that I+/-Mtilde on the full space is invertible with norm<=2 beta. Apply the Neumann series after left multiplication by B direct-sum I. This left inverse is a two-sided inverse: B is nonsingular by its verified finite residual, and I-(B direct-sum I)A has norm<1. Uniform convergence of this series gives holomorphic dependence on c on the stated disk.

The weighted incident tail, for each parity, is at most

 f_N=36*(3.3)^N/D_N.                                                             (12)

In fact complex L1 cosine/sine is below2 on this c ball, exp(9/(4m+6))<9, and the majorant18*(3.3)^m/D_m has successive ratio3.3/(2m+1)<1/2 for m>=80.

For any computed finite vector extended by0, its complete residual is enclosed by its finite ball residual plus

 K rho^N/(1-rho) sum_{l<N} b^l ||X_l||_1 + f_N.                                    (13)

Multiplication by2 beta then encloses the error in the ACTUAL infinite solution. The actual certificate has beta_+<2.591, beta_-<2.264, q0_+<.289, q0_-<.256, Delta_N<1.07e-19. At c=C and C+/-10^(-8), each even error is below1.646e-19 and each odd error below1.021e-19. These errors include all tails and both full boundary equations.

## 3. Actual physical reconstruction and complete normal trace

For real c in this interval set

 U(y)=exp(iz)+sum_{i=+,-}sum_{l>=0} b_i,l h_l(r_i)/h_l(3)P_l(mu_i).                  (14)

Weighted L1 convergence, the radial finite formula and(4) imply convergence with every derivative up to both whole spheres from the exterior. The other-center regular expansion is valid by(6),(9), so every Legendre coefficient of both boundary traces is exactly0 by(7). The poles are included by uniform differentiated convergence. The series solves Helmholtz throughout the connected exterior. It is outgoing: 1/h_l(3) has factorial decay, so the outgoing far-field expansion and radial asymptotics converge normally, by the finite Hankel formula. Equivalently apply the outgoing expansion on an enclosing sphere, where the same normal convergence holds. All singular centers lie inside the removed balls. Thus there is no exterior source replacement.

For completeness, uniqueness of this physical outgoing Dirichlet field follows by integrating Green's identity for the difference on the exterior cut off at a large sphere. Its imaginary flux tends to the positive L2 norm of the outgoing far field, so the latter vanishes. Expansion in outgoing spherical harmonics then makes the difference identically0 outside that sphere, and analytic continuation makes it0 on the connected exterior. The scattered part of(14) is nonzero: otherwise that same argument makes it vanish, leaving the nowhere-zero plane as a zero trace on the spheres, a contradiction. The obstacle is the disjoint union of two balls with c>3, hence has analytic one-sided boundary and connected exterior. Axisymmetry follows directly from(14).

All j_l(3) are nonzero. The low l=0,1 cases are checked by the enclosed series. For l>=2 the alternating series has decreasing terms and gives

 j_l(3)>=3^l/E_l [1-9/(4l+6)]>0.

Writing the other-center contribution plus plane as a local regular field and using the full zero boundary coefficient, the Wronskian j_l h_l'-j_l' h_l=i/r^2 gives the ACTUAL upstream normal

 alpha(c,mu)=sum_l kappa_l (-1)^l(x_l-i y_l)P_l(mu),
 kappa_l=i/[9 j_l(3)h_l(3)].                                                       (15)

This derivation uses whole boundary cancellation, not an approximate boundary condition. For l>=2,

 |kappa_l| <= (2l+1)/[3(1-9/(4l+6))] <=2(l+1).

The certified low-mode complex L1 bounds are16 and8, respectively; those suffice below. For |mu-M|<=eta=.005, choose the square root of mu^2-1 near i sqrt(1-M^2), where sqrt(1-M^2)>.51. Its variation is less than .005(2M+.005)/.51<.018, so both endpoints mu+/-sqrt(mu^2-1) have modulus<1.05. The elementary polynomial identity

 P_l(mu)=(1/pi) integral_0^pi (mu+sqrt(mu^2-1)cos theta)^l dtheta

therefore gives |P_l(mu)|<=1.05^l. Since r=1.05/1.1=21/22 and (l+1)r^l<=sum_{j=0}^l r^j<=22, (15) as a Euclidean-valued functional on weighted coefficients has norm<=44. The low-mode bounds16,8 are below44 as well. Consequently a coefficient error epsilon gives complex L1 errors <=88 epsilon in alpha and, by Euclidean Cauchy then L1<=2 modulus, <=88 epsilon/eta and176 epsilon/eta^2 in alpha_mu and alpha_mumu at the center. These constants explicitly distinguish the norms.

The uniform inverse and interval forcing norms give, on the entire two-variable polydisk |c-C|,|mu-M|<=eta,

 |alpha(c,mu)| <= M_alpha, M_alpha<2675.                                          (16)

The program uses the larger M_alpha=88 sum_parities 2 beta ||g||, leaving a factor2 beyond the Euclidean functional bound. This margin also covers conversion to the real two-vector norm in the Cauchy estimates below.

## 4. Exact root certificate and derivative condition

For c=C,C+h,C-h with h=10^(-8), the program computes finite vectors, verifies their COMPLETE residual by(13), and evaluates(15) and its first two mu derivatives by differentiated Legendre recurrences. It adds the complete coefficient errors just proved. The symmetric difference quotient for alpha_c has additional complex L1 error <=2 M_alpha h^2/eta^3: expand the holomorphic c series, sum the odd terms of order>=3, and use the extra factor2 in(16). No finite-difference diagnostic is used without this remainder.

Let A0 be the real2x2 matrix whose columns are the stored exact-decimal centers for alpha_c and alpha_mu, in real and imaginary rows. Fraction arithmetic gives det A0<0, approximately-.53192067, and ||A0^(-1)||_infinity<7.316. Actual output encloses

 alpha(C,M) near -5.8639947e-16 -2.0328082e-15 i, radius<2.346e-17;
 alpha_mu(C,M) near -1.8658453915285 -2.0253739250103 i, radius<4.691e-15;
 alpha_mumu(C,M) near 4.3930829400101 -11.2892978277432 i, radius<1.877e-12;
 alpha_c(C,M) near .60656588939523+.37334393650056 i, radius<4.282e-6.

These rounded displays are only readable bounds; the exact stored decimals and balls are in the appended certificate. Its actual interval operations, not these shortened numbers, are used.

For the real square |c-C|,|mu-M|<=delta=10^(-13), the two-variable Cauchy series and delta/eta<10^(-9) bound the real-vector Taylor remainder by10 M_alpha(delta/eta)^2. Indeed the sum of terms of total degree>=2 is [(1-s)^(-2)-1-2s] with s=delta/eta, and conversion of modulus to L1 costs at most2. After applying A0^(-1), the difference from the coordinate displacement on the square boundary is at most the sum of:

 constant: <1.934e-14;
 linear coefficient error: <6.264e-18;
 nonlinear remainder: <7.826e-17;
 total: <1.942e-14 < delta.                                                       (17)

The straight-line homotopy to the identity therefore has no boundary zero. The degree of the normalized map is1, so there is a real interior root (c*,mu*). This is a root of the actual infinite normal trace, not of the finite matrix or a changed incidence. It has -1<mu*<1 and c*>3.

For every point in this root square, Cauchy's series also bounds changes of alpha_mu and alpha_mumu from the center by12 M_alpha delta/eta^2 and64 M_alpha delta/eta^3, respectively. To verify the constants, differentiate the bivariate series: the first variation for alpha_mu has leading sum(1+2)s=3s and subsequent sum O(s^2); for alpha_mumu its leading sum(2+6)s=8s. With the L1 conversion and s<10^(-9), constants12 and64 are conservative. The output uses these complete bounds, obtains an alpha_mu ball excluding0, and divides the two balls. The resulting ratio ball has center approximately1.9342256203887+3.9508995357231 i and radius<.072399. Therefore its imaginary part is strictly greater than3.87, with ample margin for the last printed subtraction rounding. This proves(B) for every root obtained in(17).

On the sphere the total trace is identically0, so all tangential derivatives vanish. At alpha=0 the normal derivative also vanishes; hence the FULL gradient vanishes on the entire latitude circle, by axisymmetry. Its radius3 sqrt(1-mu*^2)>0. This proves(A), before scaling.

## 5. The actual downstream second-wall test

The weighted coefficients give analytic extension through a small spherical collar of this circle: the finite Hankel bound for complex r near3 gives geometric factor(3/|r|)^l, while the coefficients have factor tau^(-l); shrink the radial and angular neighborhood so their product with the Legendre factor is<1. The other-center contribution is source-free there. Thus U is real analytic on a full neighborhood, not merely exterior-smooth.

Fix c=c*. Set n=r-a, a=3, and U=n V. Analytic division is legitimate because U(a,mu)=0 identically near mu*. V(a,mu)=alpha(mu). The zonal Helmholtz equation is

 U_rr+(2/r)U_r+r^(-2)L_mu U+U=0,
 L_mu=(1-mu^2)partial_mu^2-2mu partial_mu.

At r=a, U_rr=-2alpha/a, hence V_r=-alpha/a. Differentiating the PDE once in r and using alpha(mu*)=0 gives U_rrr=-L_mu alpha/a^2 at the root. Consequently

 V_r(a,mu*)=0,
 V_rr(a,mu*)/2=-[(1-mu*^2)alpha_mumu-2mu*alpha_mu]/(6a^2).                          (18)

Let A=alpha_mu(mu*) !=0 and consider V/A as a complex-valued real analytic function of(n,mu). Its real part has mu derivative1 at(0,mu*). The real implicit function theorem supplies a UNIQUE real analytic curve mu=phi(n) containing every nearby zero of that real part, with phi(0)=mu* and phi'(0)=0. On this curve,

 Im[V(n,phi(n))/A]
 = -(1-mu*^2)/(6a^2) Im(alpha_mumu/alpha_mu) n^2 + O(n^3).                          (19)

The mu displacement of order n^2 contributes a REAL term because of division by A; it cannot cancel the displayed imaginary coefficient. Equation(18) gives the remaining coefficient exactly. By(B) it is strictly negative, hence(19) is nonzero for all sufficiently small real n !=0. Therefore V has no nearby off-sphere real zero; the full zero set of U=nV is exactly the sphere. Axisymmetry makes the same neighborhood work around the complete compact circle, away from the axis. This is an actual convergent local zero-set argument, not an inference from a finite jet alone. It proves(C).

Finally apply a rotation carrying e_z to the prescribed d and the dimensionless scaling y=kx. This preserves the exact coefficient-one plane, outgoing radiation, zero traces, nonzero outgoing field and all geometric admissibility conditions, and changes radii/centers to those in S.md. Vanishing of the gradient and the local zero-set assertion are invariant under this invertible change.

## 6. Arithmetic, reproducibility and failures retained

The appended arith1.py and cert3.py use only standard-library Decimal precision100 with ROUND_CEILING, exact integers/Fraction, Path, math, json and time. The finite inverse and coefficient vectors are candidates; their finite residual and the infinite remainder are independently bounded afterwards. All stored decimals are exact rational inputs to those residual tests.

Complex balls use L1 radii. Add/multiply operations use their usual radius rules and padding u=10^(-70) times the operand norm sum/product with10^(-300) added. At100-digit precision each basic rounding error is below10^(-99) times the relevant operand scale; cancellation uses a sum-of-magnitudes bound. The padding exceeds the fixed-operation factors by more than twenty decimal orders. For inversion use the exact-center inverse candidate, v=(1+u)||center inverse||_1, check v r<.01, and add4v^2 r+u(v+10^(-300)); the inverse perturbation series is bounded by this since its ratio is<.01. Every norm/radius sum and positive majorant is rounded upward. Matrix products explicitly add (N+2)u times the absolute dot-product bound plus1 and include every input radius. No underflow/overflow occurs; the finite exponents are far inside Decimal's default range. Negative-value centers are always enclosed by these radii. Strict displayed lower bounds use margins far greater than the final subtraction rounding.

The center exponential series stops at degree200, adding twice the next absolute term; all its actual center arguments have modulus<16, so the subsequent ratio<.1. For a complex ball input with |Im(center)|+r<.1 the NEW ei wrapper evaluates that center series and adds4r, using |exp(i(z+h))-exp(iz)|<=exp(|Im z|+|h|)|h| and L1<=2 modulus. It does not propagate parameter radius through a cancelling Taylor sum. The j series stops at index100, again adding twice the next term, whose subsequent ratio is<.001. h uses the exact radial recurrence. Legendre derivatives use differentiated exact recurrences. All factorial ratios are exact integers converted to balls. The uniform c ball has radius.01, contains the needed Euclidean disk radius.005, and every complex exponential wrapper condition is asserted by the code.

Reproduce by placing the appended source as arith1.py and cert3.py in the same directory and running the installed Python on cert3.py80 (with a space before80). It emits cert3_80.json, cert3_80.log and coef3_80.json. The first two complete sources and exact JSON output are carried in P.md; no private file, package, certificate or model is needed to replay. A replay should use a fresh directory to preserve the author's original log. Elapsed seconds may differ; all mathematical output fields are deterministic.

Failures are genuine and preserved: cert.py stopped at a Euclidean-versus-L1 low-mode bound; cert1.py corrected that but its direct interval exponential Taylor sum gave q0 about941244; cert2.py used the proved analytic exponential perturbation but its chosen disk gave q0 about.582319, failing the chosen <1/2 gate. cert3.py reduces the Cauchy disk to.005 and real root square to10^(-13), recalculates all associated errors, and exits0. None of these failures is a physical nonexistence theorem or a mathematical verifier rejection. Floating single-ball and downstream-sphere searches found no roots but prove no nonvanishing statement.

## 7. Original-target consequence and first unsupported implication

An exposed transverse intersection of two complete zero walls requires the common full gradient to vanish on the contact curve, since it is normal to two nonparallel tangent planes. The exploratory shortcut was to forbid any such critical boundary curve for an original-plane physical field. Parts(A),(B) rigorously refute THAT universal shortcut within the full original incidence/obstacle class. Unlike an auxiliary incidence or a regular exterior vortex, the present field has the exact prescribed plane and a genuine boundary critical circle.

The concrete repair test was whether this critical circle itself supplies the second zero wall needed for the original ambiguity. Part(C) rigorously rejects that construction for this SAME field, using the complete actual analytic field and a nonzero phase curvature coefficient. No two-obstacle equal-data pair has been produced. This does not exclude other critical circles, geometries or noncontact pairs; in particular it does not settle the retained transverse branch from phase033 or its nested branch. No current theorem transfers the original pair conditions into a universal constraint forbidding all such contacts. That transfer is the first unsupported implication of this attempted route.
