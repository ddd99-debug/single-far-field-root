Run_id: 20260917T161254Z_4af9914d032e. Statement: # Exact original-plane critical boundary circle and its failed second-wall continuation

Fix any k>0 and unit vector d in R3. Put C=7.898134241737266, M=0.858404163805996 and delta=10^(-13), with these decimals interpreted exactly. There exist real c*,mu* with |c*-C|<delta and |mu*-M|<delta such that the following holds.

(A) Let D be the UNION of the two open balls of radius3/k centered at +(c*/k)d and -(c*/k)d. This is ONE admissible obstacle: its boundary is analytic and one-sided, its exterior is connected, and its components are disjoint. Its unique outgoing sound-soft scattering solution for the coefficient-one incident plane exp(ik d dot x) has a nonzero scattered far field. On the full circle Gamma on the upstream sphere defined by

  |kx+c*d|=3, ((kx+c*d) dot d)/3=mu*,

both the total field and its full spatial gradient vanish. The circle has positive radius and is not an exterior regular vortex circle.

(B) In dimensionless aligned coordinates, write r=|x+c*e_z|, mu=(x_z+c*)/r, and alpha(mu)=partial_r U(3,mu) on that sphere. The actual complete outgoing solution satisfies alpha(mu*)=0, alpha_mu(mu*) !=0 and

  Im(alpha_mumu(mu*)/alpha_mu(mu*))>3.87.

(C) The actual total field extends real analytically to a collar of Gamma. There is an open neighborhood V of the WHOLE Gamma in R3 in which the real zero set of this extension is exactly V intersected with the original upstream sphere. In particular, no additional real C1 zero-wall patch transverse to that sphere can pass through Gamma in this field, despite the full gradient vanishing on Gamma.

The construction retains the exact coefficient-one incident plane, both WHOLE zero boundaries, the full infinite outgoing multipole field and its radiation condition. It refutes the proposed universal prohibition on a closed critical boundary curve in the original physical class. It does NOT provide two distinct same-data obstacles, exclude all exposed transverse contacts, prove general uniqueness, or complete the original problem. The two balls are components of ONE obstacle.
. Proof:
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


## Complete artifact: arith1.py

```python
from decimal import Decimal as D, getcontext, ROUND_CEILING
from fractions import Fraction as F
from pathlib import Path
import math,json,time,sys
p=Path(__file__).resolve().parent
getcontext().prec=100
getcontext().rounding=ROUND_CEILING
U=D('1e-70')
TINY=D('1e-300')

def norm(z):return abs(z[0])+abs(z[1])
def pa(a,b):return (a[0]+b[0],a[1]+b[1])
def pn(a):return (-a[0],-a[1])
def ps(a,b):return pa(a,pn(b))
def pm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pi(a):
    h=a[0]*a[0]+a[1]*a[1]
    return (a[0]/h,-a[1]/h)
def pd(a,b):return pm(a,pi(b))
ZERO=(D(0),D(0));ONE=(D(1),D(0))

class B:
    __slots__=('z','r')
    def __init__(self,a=0,b=0,r=0):self.z=(D(a),D(b));self.r=D(r)
    @classmethod
    def make(cls,z,r=0):return cls(z[0],z[1],r)
    def size(self):return norm(self.z)+self.r
    def __add__(a,b):
        if not isinstance(b,B):b=B(b)
        return B.make(pa(a.z,b.z),a.r+b.r+U*(norm(a.z)+norm(b.z)+TINY))
    __radd__=__add__
    def __neg__(a):return B.make(pn(a.z),a.r)
    def __sub__(a,b):return a+-b if isinstance(b,B) else a+B(-b)
    def __rsub__(a,b):return B(b)+-a
    def __mul__(a,b):
        if not isinstance(b,B):b=B(b)
        na,nb=norm(a.z),norm(b.z)
        return B.make(pm(a.z,b.z),na*b.r+nb*a.r+a.r*b.r+U*(na*nb+TINY))
    __rmul__=__mul__
    def inv(a):
        z=pi(a.z);v=norm(z)*(1+U)
        assert v*a.r<D('.01')
        return B.make(z,4*v*v*a.r+U*(v+TINY))
    def __truediv__(a,b):return a*(b if isinstance(b,B) else B(b)).inv()
    def __rtruediv__(a,b):return B(b)*a.inv()
    def rot(a,j):
        j%=4;x,y=a.z
        z=[(x,y),(-y,x),(-x,-y),(y,-x)][j]
        return B.make(z,a.r)
    def real(a):return B(a.z[0],0,a.r)
    def imag(a):return B(a.z[1],0,a.r)

def frac(n,d=1):
    q=D(n)/D(d)
    return B(q,0,U*(abs(q)+TINY))

def ei_point(x):
    x=x if isinstance(x,B) else B(x)
    term=B(1);s=B(1)
    for n in range(1,201):
        term=(term*x).rot(1)/n;s=s+term
    tail=2*(term*x/201).size()
    return B.make(s.z,s.r+tail)

def ei(x):
    x=x if isinstance(x,B) else B(x)
    v=ei_point(B.make(x.z))
    if x.r:
        assert abs(x.z[1])+x.r<D('.1')
        v.r+=4*x.r
    return v


def js(a,N):
    pref=B(1);out=[]
    for l in range(N):
        if l:pref=pref*a/(2*l+1)
        s=B(1);term=B(1)
        for j in range(1,101):
            term=term*(-a*a)/(2*j*(2*l+2*j+1));s=s+term
        tail=2*(term*(-a*a)/(202*(2*l+203))).size()
        out.append(pref*B.make(s.z,s.r+tail))
    return out

def hs(a,N):
    a=a if isinstance(a,B) else B(a)
    e=ei(a);v=[e.rot(3)/a,-e*(a+B(0,1))/(a*a)]
    for l in range(1,N):v.append(v[-1]*(2*l+1)/a-v[-2])
    return v

def legs(x,N):
    a=[B(1),x];b=[B(0),B(1)]
    for l in range(1,N):
        a.append(((2*l+1)*x*a[-1]-l*a[-2])/(l+1))
        b.append(((2*l+1)*(a[-2]+x*b[-1])-l*b[-2])/(l+1))
    return a,b

def invert(A):
    n=len(A);v=[list(row)+[ONE if i==j else ZERO for j in range(n)] for i,row in enumerate(A)]
    for k in range(n):
        j=max(range(k,n),key=lambda j:norm(v[j][k]));v[k],v[j]=v[j],v[k]
        inv=pi(v[k][k])
        for j in range(k,2*n):v[k][j]=pm(v[k][j],inv)
        for i in range(n):
            if i==k:continue
            f=v[i][k]
            for j in range(k,2*n):v[i][j]=ps(v[i][j],pm(f,v[k][j]))
    return [row[n:] for row in v]

def cert_inverse(A):
    n=len(A);mid=[[v.z for v in row] for row in A];inv=invert(mid)
    beta=max(sum(norm(inv[i][j]) for i in range(n)) for j in range(n))
    cols=[D(0)]*n
    for i in range(n):
        for j in range(n):
            s=ZERO;r=D(0);work=D(0)
            for k in range(n):
                s=pa(s,pm(inv[i][k],A[k][j].z))
                r+=norm(inv[i][k])*A[k][j].r
                work+=norm(inv[i][k])*norm(A[k][j].z)
            z=ps(ONE if i==j else ZERO,s)
            cols[j]+=norm(z)+r+U*(n+2)*(work+1)
    q=max(cols)
    return inv,beta,q

def mv(A,b):
    return [sum_points(pm(v,w) for v,w in zip(row,b)) for row in A]
def sum_points(seq):
    s=ZERO
    for z in seq:s=pa(s,z)
    return s


```


## Complete artifact: cert3.py

```python
import sys
sys.dont_write_bytecode=True
from arith1 import *
p=Path(__file__).resolve().parent
N=int(sys.argv[1]) if len(sys.argv)>1 else 80
C=D('7.898134241737266');MU=D('.858404163805996')
ETA=D('.005');STEP=D('1e-8');DELTA=D('1e-13')
K=D(10)**9;RHO=D('.44');COL=D(4)/11;TAU=D('1.1')
def log(*args):
    s=' '.join(str(x) for x in args)
    print(s,flush=True)
    with (p/('cert3_'+str(N)+'.log')).open('a',encoding='utf-8') as f:f.write(s+'\n')
def matrices(cs):
    fac=[math.factorial(j) for j in range(4*N+4)]
    j=js(3,N);ha=hs(3,N);weights=[B(1)]
    for l in range(1,N):weights.append(weights[-1]*frac(11,10))
    hsets=[hs(c*2,2*N) for c in cs]
    mats=[[] for c in cs]
    for m in range(N):
        rows=[[] for c in cs]
        for l in range(N):
            ss=[B(0) for c in cs]
            for n in range(abs(l-m),l+m+1,2):
                g=(l+m+n)//2
                num=(2*n+1)*fac[g]**2*fac[2*g-2*l]*fac[2*g-2*m]*fac[2*g-2*n]
                den=fac[g-l]**2*fac[g-m]**2*fac[g-n]**2*fac[2*g+1]
                t=frac(num,den)
                for z,hv in enumerate(hsets):ss[z]=ss[z]+hv[n].rot(m+l+n)*t
            factor=(2*m+1)*j[m]/ha[l]*weights[m]/weights[l]
            for z in range(len(cs)):rows[z].append(ss[z]*factor)
        for z in range(len(cs)):mats[z].append(rows[z])
        if m%16==0:log('matrix row',m)
    gs=[]
    for c in cs:
        ep=ei(c);em=ei(-c)
        gc=[];gsi=[]
        for m in range(N):
            pp=ep.rot(m);mm=em.rot(-m)
            gc.append(-(2*m+1)*j[m]*(pp+mm)/2*weights[m])
            gsi.append((-(2*m+1)*j[m]*(pp-mm)/2).rot(3)*weights[m])
        gs.append([gc,gsi])
    return mats,gs,j,ha,weights
def Aof(M,sign):
    return [[B(int(i==j))+sign*M[i][j] for j in range(N)] for i in range(N)]
def finite_res(A,g,x):
    total=D(0)
    for row,v in zip(A,g):
        s=ZERO;rr=v.r;work=norm(v.z)
        for aa,xx in zip(row,x):
            s=pa(s,pm(aa.z,xx));rr+=aa.r*norm(xx);work+=norm(aa.z)*norm(xx)
        total+=norm(ps(s,v.z))+rr+U*(N+2)*(work+1)
    return total
def approx(A,g,inv):
    x=mv(inv,[v.z for v in g])
    am=[[v.z for v in row] for row in A]
    for it in range(5):
        ax=mv(am,x);res=[ps(v.z,w) for v,w in zip(g,ax)]
        xx=mv(inv,res);x=[pa(a,b) for a,b in zip(x,xx)]
    return x
def levals(x):
    P=[B(1),B(x)];Q=[B(0),B(1)];E=[B(0),B(0)]
    for l in range(1,N-1):
        P.append(((2*l+1)*B(x)*P[-1]-l*P[-2])/(l+1))
        Q.append(((2*l+1)*(P[-2]+B(x)*Q[-1])-l*Q[-2])/(l+1))
        E.append(((2*l+1)*(2*Q[-2]+B(x)*E[-1])-l*E[-2])/(l+1))
    return P,Q,E
def normal(xs,ys,j,ha,weights):
    P,Q,E=levals(MU)
    vals=[B(0),B(0),B(0)]
    for l in range(N):
        b=(B.make(xs[l])-B.make(ys[l]).rot(1))*(1 if l%2==0 else -1)/weights[l]
        kap=B(0,1)/(9*j[l]*ha[l])
        for t,L in enumerate([P,Q,E]):vals[t]=vals[t]+kap*b*L[l]
    return vals
def asout(b):return {'center':[str(v) for v in b.z],'radius':str(b.r)}
def main():
    start=time.time()
    cs=[B(C,0,2*ETA),B(C),B(C+STEP),B(C-STEP)]
    mats,gs,j,ha,weights=matrices(cs)
    assert (B(0,1)/(9*j[0]*ha[0])).size()<16
    assert (B(0,1)/(9*j[1]*ha[1])).size()<8
    tailop=2*K*RHO**N/(1-RHO)
    force=36*D('3.3')**N/D(math.prod(range(1,2*N,2)))
    invs=[];betas=[];uniform=[]
    for z,sgn in enumerate([1,-1]):
        inv,beta,q0=cert_inverse(Aof(mats[0],sgn));beta=max(beta,D(1))
        contract=q0+beta*tailop
        report={'beta':str(beta),'q0_uniform':str(q0),'tail_operator':str(tailop),'contraction':str(contract)}
        log('uniform inverse',z,report)
        assert contract<D('.5')
        invs.append(inv);betas.append(beta)
        gn=sum(v.size() for v in gs[0][z])+force
        uniform.append(2*beta*gn)
    MF=88*sum(uniform)
    log('full holomorphic normal bound',MF)
    sol=[];errs=[];solreports=[]
    for t in range(1,4):
        sols=[];ers=[];reports=[]
        for z,sgn in enumerate([1,-1]):
            A=Aof(mats[t],sgn);g=gs[t][z];x=approx(A,g,invs[z])
            finite=finite_res(A,g,x)
            tail=K*RHO**N/(1-RHO)*sum(COL**l*norm(v) for l,v in enumerate(x))+force
            error=2*betas[z]*(finite+tail)
            sols.append(x);ers.append(error)
            reports.append({'finite_residual':str(finite),'tail_residual':str(tail),'solution_error':str(error),'weighted_solution_norm':str(sum(norm(v) for v in x))})
        sol.append(sols);errs.append(sum(ers));solreports.append(reports)
        log('actual coefficients',t,reports)
    vals=[normal(*v,j,ha,weights) for v in sol]
    alpha=[B.make(v[0].z,v[0].r+88*er) for v,er in zip(vals,errs)]
    am=B.make(vals[0][1].z,vals[0][1].r+88*errs[0]/ETA)
    amm=B.make(vals[0][2].z,vals[0][2].r+176*errs[0]/ETA**2)
    dc=(alpha[1]-alpha[2])/(2*STEP)
    dc.r+=2*MF*STEP**2/ETA**3
    # Exact rational inverse of the stored two-column real Jacobian.
    J=[[F(dc.z[0]),F(am.z[0])],[F(dc.z[1]),F(am.z[1])]]
    det=J[0][0]*J[1][1]-J[0][1]*J[1][0]
    assert det!=0
    invj=[[J[1][1]/det,-J[0][1]/det],[-J[1][0]/det,J[0][0]/det]]
    bnF=max(sum(abs(v) for v in row) for row in invj)
    bn=D(bnF.numerator)/D(bnF.denominator)
    constant=bn*alpha[0].size()
    linear=bn*2*max(dc.r,am.r)*DELTA
    nonlinear=bn*10*MF*(DELTA/ETA)**2
    rootbound=constant+linear+nonlinear
    log('root boundary comparison',rootbound,'<',DELTA)
    assert rootbound<DELTA
    amroot=B.make(am.z,am.r+12*MF*DELTA/ETA**2)
    ammroot=B.make(amm.z,amm.r+64*MF*DELTA/ETA**3)
    ratio=ammroot/amroot
    lower=ratio.z[1]-ratio.r
    log('ratio imaginary lower',lower)
    assert lower>1
    out={'status':'EXECUTED_DIRECTED_BALL_CERTIFICATE_REQUIRES_INDEPENDENT_REVIEW','N':N,'precision':100,'rounding':'ROUND_CEILING','roundoff_padding':str(U),'c_center':str(C),'mu_center':str(MU),'cauchy_eta':str(ETA),'parameter_ball_l1_radius':str(2*ETA),'finite_difference_step':str(STEP),'root_square_delta':str(DELTA),'all_mode_K':str(K),'all_mode_q':'2/5','weight_tau':'11/10','tail_operator':str(tailop),'forcing_tail':str(force),'uniform_solution_norms':[str(v) for v in uniform],'full_alpha_holomorphic_bound':str(MF),'solves':solreports,'alpha_center':asout(alpha[0]),'alpha_mu_center':asout(am),'alpha_mumu_center':asout(amm),'alpha_c_center':asout(dc),'Jacobian_determinant':str(det),'Jacobian_inverse_inf_bound':str(bn),'degree_constant':str(constant),'degree_linear_error':str(linear),'degree_nonlinear_error':str(nonlinear),'degree_total':str(rootbound),'alpha_mu_at_root':asout(amroot),'alpha_mumu_at_root':asout(ammroot),'ratio_at_root':asout(ratio),'ratio_imaginary_lower':str(lower),'seconds':time.time()-start}
    (p/('cert3_'+str(N)+'.json')).write_bytes(json.dumps(out,indent=2).encode())
    (p/('coef3_'+str(N)+'.json')).write_bytes(json.dumps({'weighted_even':[[str(z) for z in v] for v in sol[0][0]],'weighted_odd':[[str(z) for z in v] for v in sol[0][1]]},indent=2).encode())
    log(json.dumps(out,indent=2))
if __name__=='__main__':
    try:main()
    except Exception as e:
        (p/('cert3_'+str(N)+'_ERR.json')).write_bytes(json.dumps({'error':repr(e),'type':type(e).__name__},indent=2).encode())
        raise


```


## Complete artifact: cert3_80.json

```json
{
  "status": "EXECUTED_DIRECTED_BALL_CERTIFICATE_REQUIRES_INDEPENDENT_REVIEW",
  "N": 80,
  "precision": 100,
  "rounding": "ROUND_CEILING",
  "roundoff_padding": "1E-70",
  "c_center": "7.898134241737266",
  "mu_center": "0.858404163805996",
  "cauchy_eta": "0.005",
  "parameter_ball_l1_radius": "0.010",
  "finite_difference_step": "1E-8",
  "root_square_delta": "1E-13",
  "all_mode_K": "1000000000",
  "all_mode_q": "2/5",
  "weight_tau": "11/10",
  "tail_operator": "1.069192952687725462561604724332771136030335061717969449052658597544797575461801228497762194458977988E-19",
  "forcing_tail": "2.000270941754129738413544507649448824118252455086461584592444597173742744351521891112043277437805546E-99",
  "uniform_solution_norms": [
    "16.63824140787809446278363593037113556346644120274528259328179983759864385535672737208996619534603039",
    "13.75223077191687771680520241295144553061368291579229632283226866441385977498950635200334365819652545"
  ],
  "full_alpha_holomorphic_bound": "2674.361551821957551803817774212387136279050922431306944618038028177100319470468567720211267111744914",
  "solves": [
    [
      {
        "finite_residual": "1.993306513399286015038886854338859573400349396246353464041737093082146914287836428103284110062704497E-61",
        "tail_residual": "3.175259664763006670545384900373404630898823257145065966340172663803495903583935797307284261943996119E-20",
        "solution_error": "1.644972461647870580020805424826983238009876132322677146714666206553719082348033341257616429148726555E-19",
        "weighted_solution_norm": "3.659198459880740813442206784395691965438493175724674980163220779437812863937351079742861855620293781"
      },
      {
        "finite_residual": "1.784837045480417813287279758555240467556338278513707453333003361364962350321250106891933201221133946E-61",
        "tail_residual": "2.253309242015338416522316671161804226748131191050497892314457724503386564745088614689601566474454879E-20",
        "solution_error": "1.020143287874411128300417748767090709297590791689774480538466891053035458816053625917175909600336295E-19",
        "weighted_solution_norm": "3.160637454988994121583393553697158577729637021231480912143119335465198416140429000944194417787588253"
      }
    ],
    [
      {
        "finite_residual": "5.633697521249328932277274854353165370592685242666531894284330497178343256050576637312621046666556148E-51",
        "tail_residual": "3.175259671010415563207166741103424942196423961817636421461266493699399654694628275548695750756409852E-20",
        "solution_error": "1.644972464884398193534796254016729209540397806368466018385330110712748982062803044350797201641301296E-19",
        "weighted_solution_norm": "3.659198474032087602813034861448017301381754837288579317048850535907642050736540393589566163862259000"
      },
      {
        "finite_residual": "1.857621467061263159094495362400613042817563049772348425762462878390521912441236022882608060817264107E-51",
        "tail_residual": "2.253309258253657884934919351116704224380034156979413607271647201295824607258889285294704330073587160E-20",
        "solution_error": "1.020143295226004200028799104065746375756949963903870774180302095351641835529380691249728755080491316E-19",
        "weighted_solution_norm": "3.160637468309834683021588354341570767510358811523102372202227074238856010209319246984571507652680745"
      }
    ],
    [
      {
        "finite_residual": "5.633697593897921489166217058298257120100750630680601480791381622000269002292839976726608618252020109E-51",
        "tail_residual": "3.175259658515597297401964141070618437921143198809865687959498469631932518761633324763592802477022498E-20",
        "solution_error": "1.644972458411342717588884160024194251017049450725293263309573096781586349428485622952627850414038653E-19",
        "weighted_solution_norm": "3.659198445729393461976380479512341799004952265567485690438447133652200467975328190819169530949418828"
      },
      {
        "finite_residual": "1.857621518513706852406558912765553828365119543789279048008411120685344683731857567851302430720339511E-51",
        "tail_residual": "2.253309225777018799965716899597887043254351716006314173356628713979237606528647896837335494803064965E-20",
        "solution_error": "1.020143280522817989502633999004681664781610939793652177188299328758191498674653807589935083084689395E-19",
        "weighted_solution_norm": "3.160637441668153320506522705769592613792072183980125419324285520119063238966682683936856548868014824"
      }
    ]
  ],
  "alpha_center": {
    "center": [
      "-5.863994715617461787684006477442116527922752056430071988769342792178339078303024305504395303377497828E-16",
      "-2.032808104488385329890595650781523422883108943506620996861214163902694775708252199906826614705892788E-15"
    ],
    "radius": "2.345301859579607903322676392762785073630570893131170158205240908453910240796505218654216589062787409E-17"
  },
  "alpha_mu_center": {
    "center": [
      "-1.865845391528504447001518573830341423713296806619348623324681691489419437363084663564462461688395354",
      "-2.025373925010257555655387752668023910274641091773939737750151851158805991663396118097703021455022394"
    ],
    "radius": "4.690603719159215806645352785525570147261141786261935123758197916242936792195400893045179448956414251E-15"
  },
  "alpha_mumu_center": {
    "center": [
      "4.393082940010093088140132193802418916378773222149069563810466800062549023230638047990634597894954529",
      "-11.28929782774315593008627603568084362125891630136202945508157978652614925973122447698384368452702136"
    ],
    "radius": "1.876241487663686322658141114210228058904456714504766091142357331141968517198671600792072116461300292E-12"
  },
  "alpha_c_center": {
    "center": [
      "0.6065658893952276299187345544598721695279938434071686759764282295408745570658731011990779810428171690",
      "0.3733439365005587883097387540828443294857748794294916440130035419494296117878921791566700069090255754"
    ],
    "radius": "0.000004281323784774711690650396688687348412706963719480839488297631277588223037289973153756045487154287296"
  },
  "Jacobian_determinant": "-2597268910190779929942468418890993853904844133893057413922324941889802181045567395046012228397775168537584786382398559172863061337771594199297627197209584256297905330361705649363783296927087744853/4882812500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "Jacobian_inverse_inf_bound": "7.315412834030069644625933009172047793471082456127118331724154758967931865371840224015454978990686014",
  "degree_constant": "1.933215323005835422578630887990091727615055099414998799147922167934157971683175237636063801081580152E-14",
  "degree_linear_error": "6.263930192355823517034095964839784546915138221545020309845481205949938147857972471705099503741289164E-18",
  "degree_nonlinear_error": "7.825623527613968583573365353752963513371767902441521348554110066579826385858190807187143446885717832E-17",
  "degree_total": "1.941667339552684973513907662940328669583118381139594822527460826121332791883819225690421454478839999E-14",
  "alpha_mu_at_root": {
    "center": [
      "-1.865845391528504447001518573830341423713296806619348623324681691489419437363084663564462461688395354",
      "-2.025373925010257555655387752668023910274641091773939737750151851158805991663396118097703021455022394"
    ],
    "radius": "0.0001283693544921445662057424689688399353269200144239638751279277604762590132508254280427655417144089354"
  },
  "alpha_mumu_at_root": {
    "center": [
      "4.393082940010093088140132193802418916378773222149069563810466800062549023230638047990634597894954529",
      "-11.28929782774315593008627603568084362125891630136202945508157978652614925973122447698384368452702136"
    ],
    "radius": "0.1369273114551604681400191563623323624916976352873873722789483131338098936880299591844734884769134118"
  },
  "ratio_at_root": {
    "center": [
      "1.934225620388707753278102782264725186218563164914259608258462425621459360740361256115822787162796615",
      "3.950899535723113127391142416581244610336378067807331531083765955389381827569523671344806738373727901"
    ],
    "radius": "0.07239814216719865265256740367389081998979090640092060395576627304239671258803030149366194658691363700"
  },
  "ratio_imaginary_lower": "3.878501393555914474738575012907353790346587161406410927127999682346985114981493369851144791786814264",
  "seconds": 16.713918447494507
}
```


Use AGENTS.md to verify the above proof for the statement.