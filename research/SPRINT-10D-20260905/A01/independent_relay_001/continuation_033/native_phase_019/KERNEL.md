# Exact outgoing ring-kernel continuation test

AUTHOR DERIVATION after req1, not part of that submitted proof or its verdict. This continues the concrete operator test in ATTACK; it does not assert an inverse or a freely chosen physical density.

For target (Z,rho), source (Z',rho') and azimuth phi, put
D(phi)=(Z-Z')^2+rho^2+rho'^2-2rho rho' cos phi,
A=D(0), B=D(pi).
Then D(phi)=A cos^2(phi/2)+B sin^2(phi/2) EXACTLY. The actual outgoing axisymmetric Green kernel is 1/(4pi) times the azimuthal average of exp(i sqrt D)/sqrt D, initially on real separated points. In characteristic coordinates xi=Z+i rho, eta=Z-i rho, the endpoint values are
A=(xi-xi')(eta-eta'), B=(xi-eta')(eta-xi').

Let alpha0=sqrt(A), beta0=sqrt(B) on branches with positive real part, and assume Re alpha0, Re beta0>0. Define
m=((alpha0-beta0)/(alpha0+beta0))^2.
The denominator is nonzero. The parameter m avoids [1,infinity): if the squared ratio were a real number >=1, that ratio would be real of modulus >=1, forcing alpha0/beta0 to be a nonpositive real number, impossible for two numbers with positive real parts. Use K(m),E(m) in the PARAMETER convention, defined by the integrals of (1-m sin^2 t)^(-1/2) and (1-m sin^2 t)^(1/2) over [0,pi/2], with branches from m=0.

Set J_j equal initially to the azimuthal average of D^(j-1/2). The descending Landen identities give
J_0=4 K(m)/(pi(alpha0+beta0)),
J_1=2(alpha0+beta0)E(m)/pi-4alpha0 beta0 K(m)/(pi(alpha0+beta0)).   (L)
These formulas agree at A=B, where J_0=1/alpha0 and J_1=alpha0. Their normalization follows from the substitution t1=t+arctan((beta0/alpha0)tan t) in the elliptic integrals for positive alpha0,beta0; differentiating this substitution gives the incomplete identities, and the complete endpoints run from 0 to pi. Analytic continuation then gives (L) on Re alpha0,Re beta0>0. The corresponding primary formulas are DLMF19.8.11--19.8.13, using MODULUS k there, so m=k1^2 here. Their assumptions and convention must not be mixed.

Integration of the derivative of sin t cos t [A cos^2t+B sin^2t]^(j+1/2) over [0,pi/2] gives, without division by A-B,
(2j+3)J_(j+2)=(2j+2)(A+B)J_(j+1)-(2j+1)AB J_j, j>=0.          (R)
Indeed write x=sin^2t and d=B-A, substitute x=(D-A)/d, multiply the derivative identity by d and collect powers. The resulting polynomial identity holds also when d=0 by continuity. Thus (L),(R) continue every J_j holomorphically through A=B, and on each compact subset of the positive-root domain the recurrence bounds |J_j| by C C0^j.

The integer moments P_j=average D^j are polynomials in A,B, explicitly
P_j=sum_(h=0)^j binomial(j,h) A^(j-h) B^h (2h)!(2j-2h)!/[4^j h!(j-h)! j!].
This is the beta integral of cos^(2j-2h)t sin^(2h)t. It gives P_0=1 and P_1=(A+B)/2. Therefore the full OUTGOING ring kernel has the locally normally convergent expression
1/(4pi) {sum_(j>=0) (-1)^j J_j/(2j)! + i sum_(j>=0) (-1)^j P_j/(2j+1)!}.  (G)
The recurrence bound justifies both series on compact subsets. For positive A,B it is exactly the original integral by expansion of cosine and sine; hence (G) gives its outgoing analytic continuation. The i sine contribution, including every term, is retained. At rho rho'=0, A=B and (G) reduces to exp(i alpha0)/(4pi alpha0); the coordinate axis itself introduces no kernel pole when D!=0.

For the common near-linear meridian map, take outer w=e^(i theta), inner z=Q e^(i psi), with their reflected partners e^(-i theta),Q e^(-i psi). In the strict strip |Im theta|+|Im psi|<log(1/Q), the undeformed endpoint squares have positive real parts:
Re A_base,Re B_base >= b^2[1+Q^2-2Q cosh(|Im theta|+|Im psi|)]>0.
Under Phi close to bw on an annulus containing all four arguments, each endpoint square is its base value times two divided differences [Phi(v)-Phi(v')]/[b(v-v')], each close to1, including on the diagonal by analytic extension. Consequently its square root can be chosen as the base principal root times a factor close to1. The root arguments stay within pi/4+epsilon<pi/2 uniformly, even as the strip boundary is approached, provided the divided-difference norm is small. Formula (G) therefore fixes a common outgoing kernel branch on this open product strip. This handles intermediate real-azimuth zero crossings by analytic continuation, rather than asserting that the original real integration contour never crosses them.

What remains for the inverse is not supplied by this formula. As the endpoint squares approach zero at the exact strip boundary, K has logarithmic growth and the differentiated layer kernels have stronger growth; both endpoint squares can approach zero together at an axis configuration. Compact-substrip estimates are not a bound for the trace operator after division by Q^n. One must integrate with the actual three-dimensional area and normal factors and prove the resulting weighted operator estimates, including the boundary edge of the strip and the real-wall compatibility equation. The candidate source theorem already avoids this axis issue for strict-margin field continuation, but it does not provide that exact-width inverse. No physical residual is declared singular on this basis.
