# Complete physical and infinite-system proof

## Dependency boundary and primary grounding

No old phase result, hash, historical PASS or req1 verdict is a premise. This proof constructs the whole fixed-plane outgoing field of the stated SINGLE obstacle. Its finite computation is supplied in full, including arithmetic error bounds, source, actual output and a geometric bound for every omitted index. No bound for arbitrary surface loads is promoted to a bound for this solution without applying the full inverse to its actual plane data.

Primary reference: Bo Wang, Wenzhong Zhang and Wei Cai, Fast Multipole Method for 3-D Helmholtz Equation in Layered Media, arXiv:1902.05132, paper_id WWC1902, Section 2.1 Theorem 3 (indexed as Theorem 2.3 by native theorem search), equations (5),(7),(8). With r2=r1+b and r1<|b|, their outgoing spherical harmonic h_n(kr2)Y_n^m expands in regular j_nu(kr1)Y_nu^mu, with coefficient 4*pi*(-1)^m*i^(nu-n) sum_q i^q h_q(kb) conjugate(Y_q^(mu-m)(bhat)) times their Gaunt coefficient. Their harmonics are normalized as their equation (1), and their Gaunt coefficient is given by the two Wigner 3-j factors in (8). The full primary PDF and extraction are add.pdf/add.txt. Their normalization, the addition statements, and their subsequent complex-plane-wave derivation and convergence arguments were read. The present proof rederives the exact axisymmetric translation identity below, so neither their branch-continuation argument nor an unprovided proof of a cited addition theorem is used as a black box. The theorem-search version number/label is disambiguated here.

Only elementary spherical harmonics, finite Hankel identities, the Neumann-series inverse on a Banach space, convergent power series, the winding/degree property of a continuous map on a square, and standard exterior uniqueness are needed. The additions, estimates and physical applicability are proved explicitly.

## 1. Legendre, radial and translation identities

For this section take k=1, a=5, center distance L=16, centers +/-8 e_z. Write D_l=(2l-1)!!, D_0=1, E_l=(2l+1)!!. Let P_l be the Legendre polynomial with P_l(1)=1. Its solid harmonic is H_l(y)=|y|^l P_l(y_z/|y|). Integration by parts in Rodrigues' formula gives

 (1/2) integral_(-1)^1 exp(ir mu)P_l(mu) dmu=i^l j_l(r),

where the series of j_l is

 j_l(r)=r^l/E_l sum_(j>=0) (-r^2)^j/[2^j j! product_(s=1)^j(2l+2s+1)].  (1)

Expansion of the integral's exponential and the beta integral prove this series directly. Orthogonality and its absolute convergence give the complete plane-wave expansion, not a finite incidence. In particular

 |j_m(5)|<=5^m/E_m exp(25/(4m+6)).  (2)

The outgoing h_l=j_l+i y_l obey h_0=-i exp(iz)/z, h_1=-exp(iz)(z+i)/z^2 and h_(l+1)=(2l+1)h_l/z-h_(l-1). Induction gives the finite polynomial formula

 h_l(z)=(-i)^(l+1) exp(iz)/z sum_(j=0)^l [(l+j)!/(j!(l-j)!)](i/(2z))^j
       =-i D_l z^(-l-1) exp(iz) Ptilde_l(z),

where Ptilde_l=sum_(p=0)^l r_(l,p)(-iz)^p/p! and 0<=r_(l,p)<=1 (r_(l,p)=product_(j=0)^(p-1)2(l-j)/(2l-j), with the empty product one). Thus for nonzero complex z,

 |h_l(z)|<=exp(|Im z|+|z|) D_l/|z|^(l+1).  (3)

For positive real r there is also the exact positive identity

 |h_l(r)|^2=r^-2 sum_(j=0)^l A_(l,j)r^(-2j),
 A_(l,j)=(l+j)!(2j)!/[(l-j)!(j!)^2 2^(2j)].  (4)

For completeness put w=|r h_l(r)|^2. Its radial ODE gives

 w'''+4(1-l(l+1)/r^2)w'+4l(l+1)w/r^3=0.

The finite Hankel formula makes w a polynomial in r^-1 with constant term one. Its odd powers vanish by conjugation of the polynomial with coefficients alternating real/imaginary. Substitution gives A_(l,0)=1 and

 A_(l,j+1)=[(2j+1)(l(l+1)-j(j+1))/(2(j+1))] A_(l,j),

which is exactly (4). In particular h_l has no positive real zero, |h_l(5)|>=D_l/5^(l+1), |h_n(16)| increases with n, and for every r>=5,

 |h_l(r)/h_l(5)|<=5/r<=1.  (5)

The product P_l P_m has the expansion sum_n a_(l,m,n) P_n with nonnegative coefficients, zero unless |l-m|<=n<=l+m and l+m+n even. With g=(l+m+n)/2 their exact values are

 a_(l,m,n)=(2n+1) [g!]^2 (2g-2l)!(2g-2m)!(2g-2n)!/
                 {[(g-l)!(g-m)!(g-n)!]^2 (2g+1)!}.  (6)

This is the elementary Legendre product identity: it follows by Rodrigues and integration by parts, or by induction from P_l P_0=P_l and the recurrence for multiplication by mu. To make the latter check explicit, the coefficients satisfy

 a_(l,m+1,n)=(2m+1)/(m+1) [n/(2n-1)a_(l,m,n-1)+(n+1)/(2n+3)a_(l,m,n+1)]
                      -m/(m+1)a_(l,m-1,n),

with absent admissible indices set to zero. Substituting (6) and cancelling factorials verifies this identity, including the triangle endpoints; the base m=0 is delta_(ln). This proves the formula for all indices. Evaluation at mu=1 gives sum_n a_(l,m,n)=1.

Here is an independent derivation of the required translation phase. A homogeneous harmonic differential operator satisfies

 H_l(grad)h_0(y)=(-1)^l h_l(|y|)P_l(y_z/|y|).

Indeed in the repeated derivative of a radial function all contractions of H_l vanish because Delta H_l=0, leaving H_l(y)(r^-1 partial_r)^l h_0; the radial recurrence evaluates this as the displayed expression. For a regular axisymmetric Helmholtz field sum_m c_m j_m(r)P_m(mu) near the origin,

 H_m(grad)U(0)=c_m/(2m+1).

This is checked using the plane-wave integral above: H_m(i omega)=i^m P_m(omega_z) and Legendre orthogonality. Equivalently traces of lower solid harmonics are annihilated by H_m(grad).

Homogenizing (6) gives H_m H_l=sum_n a_(l,m,n)|y|^(m+l-n) H_n. Apply the corresponding differential operators to h_0 away from its source. Each Laplacian contributes -1; evaluation at L e_z gives

 h_l(|L e_z+y|)P_l((L+y_z)/|L e_z+y|)
 =sum_(m>=0)(2m+1)j_m(|y|)P_m(y_z/|y|)
       *sum_n a_(l,m,n) i^(m-l+n) h_n(L),  |y|<L.  (7)

The phase is (-1)^[l+(m+l-n)/2+n]=i^(m-l+n). The identity initially follows near zero by the coefficient functional. The usual regular spherical expansion of a Helmholtz field on a ball, or the absolute estimates below with 5 replaced by any sufficiently nearby radius, extends it to the receiving sphere |y|=5. This sphere lies strictly within the source-free ball of radius 16. For shift -L the coefficient acquires (-1)^(m+l), by reflection. No incoming/outgoing conjugation is omitted.

## 2. The exact two infinite boundary equations

Use the outgoing basis h_l(r_i)P_l(mu_i)/h_l(5) centered at each of +/-8 e_z. Its coefficient is its OWN boundary Legendre coefficient. For even incidence cos z, reflection symmetry makes b_(-,l)=(-1)^l x_l. For odd incidence sin z, b_(-,l)=-(-1)^l y_l. Reflection is an exact symmetry of the geometry and equations, not a standing-wave replacement for the final incidence. Equation (7) gives the complete systems

 (I+M)x=g^c,  (I-M)y=g^s,  (8)
 M_(m,l)=(2m+1)j_m(5)/h_l(5) sum_n a_(l,m,n)i^(m+l+n)h_n(16),
 g^c_m=-(2m+1)j_m(5)cos(8+m*pi/2),
 g^s_m=-(2m+1)j_m(5)sin(8+m*pi/2).

The true coefficient-one plane exp(iz)=cos z+i sin z then has the coefficients

 b_(+,l)=x_l+i y_l,  b_(-,l)=(-1)^l(x_l-i y_l).  (9)

All complex data in (8) are kept. The norm on complex scalars for the certificate is |Re z|+|Im z|, and the sequence norm is its l1 sum.

The following explicit estimate holds for EVERY m,l>=0:

 ||M_(m,l)||<=K q^(m+l),  K=8,000,000,000, q=5/8.  (10)

Proof: positivity and unit sum of a_(l,m,n), (2)--(4), and n<=m+l give the Euclidean bound

 |M_(m,l)|<=(5/16) exp(16+25/6) (5/16)^(m+l) D_(m+l)/(D_m D_l).

The double-factorial ratio is at most 2^(m+l). At fixed M=m+l it is largest when m,l are balanced, since D_(r+1)/D_r=2r+1 increases. For M=2n the balanced ratio divided by 2^(2n) starts at one and successive ratios are (4n+1)(4n+3)/[4(2n+1)^2]<1. For M=2n+1 multiply the even quotient by (4n+1)/[2(2n+1)]<1. This proves the bound. The complex l1 norm is at most twice the Euclidean norm. Finally exp(16+25/6)<3^21 and 2*(5/16)*3^21<8,000,000,000. This proves (10) with room to spare, with no finite-tail inference.

## 3. Whole-operator inversion with a finite certificate

Let N=128, A^+_N=I+M on 0<=m,l<N and A^-_N=I-M on those indices. On the infinite l1 sequence space compare I+/-M to A^+/-_N direct-sum I. From (10), the norm of the omitted part is at most

 Delta_N=2K q^N/(1-q).  (11)

For core columns the omitted row sum is Kq^N q^l/(1-q); for tail columns the complete column sum is Kq^l/(1-q). Equation (11) bounds both, including the tail-to-tail block.

The supplied program computes a finite Decimal approximate inverse B of each finite core and encloses q0=||I-B A_N||. Put beta=max(1,||B||). If q0+beta Delta_N<1/2, the full infinite inverse exists and has norm at most 2 beta, by applying the Neumann series to I-(B direct-sum I)(I+/-M). This is a proof about the infinite operator, not stability of a finite matrix.

For each computed finite coefficient vector x_N (or y_N) extended by zero, the full residual includes the finite interval residual and the explicit tail bound

 K q^N/(1-q) sum_(l<N) q^l ||x_(N,l)|| +
 486*5^N/D_N.  (12)

The last term bounds the entire incident coefficient tail: (2) gives (2m+1)|j_m(5)|<=243*5^m/D_m, and successive majorants have ratio 5/(2m+1)<1/2 for m>=N. The larger factor 486 avoids subtraction of rounded lower denominators in the implementation. Multiplying the full residual by 2 beta encloses the error in the ACTUAL complete solution of (8). No original source is normalized away.

The actual N=128 output, reproduced in full below, gives the following safely rounded bounds:

 even beta<3.251, odd beta<4.585;
 q0<1.569*10^-60 for both;
 Delta_N<3.183*10^-16;
 even complete-solution error<9.403*10^-16;
 odd complete-solution error<1.496*10^-15;
 combined coefficient error in (9)<4.871*10^-15.  (13)

The asserted contraction sums are below 1.459*10^-15, far below 1/2. Rounding in forming (9) is included in the combined error. These estimates certify both full systems at the one fixed geometry a=5,L=16.

## 4. Arithmetic and executable-certificate discipline

The entire code cert2.py and its actual c2.json are included below. It uses only Python's standard library: Decimal at precision 100 with ROUND_CEILING, exact integers and Fraction. It does not invoke a model, numerical library or external solver. The finite inverse is merely a candidate; its full interval residual is checked afterwards.

Its complex ball B has a stored Decimal center z and nonnegative l1 radius r. Addition and multiplication add the usual ball radii and a rounding allowance u=10^-70 times the sum/product of center l1 norms, with an added 10^-300 before multiplication by u. Inverse centers are evaluated by conjugation over squared modulus; the radius is 4 v^2 r+u(v+10^-300), v=(1+u)||center inverse||, after checking v r<.01. This covers the inverse perturbation series, whose geometric ratio is below .01, and the arithmetic error in its center. Rotations by powers of i, taking a real/imaginary part, and negation preserve or decrease the true radius.

These allowances rigorously exceed Decimal rounding: every rounded basic operation at precision 100 has relative error less than 10^-99, unless its exact value is zero, where it is exact. No overflow or underflow occurs (the standard exponent range is +/-999999 and these finite evaluations stay far inside it). For a sum or difference, bound the error by 10^-99 times the sum of the operand absolute values; for the two complex products and sums use the product of l1 norms with a factor at most 10. The allowance 10^-70 leaves 29 decimal orders to cover those fixed factors. Inverse evaluation has positive squared-modulus denominator and a fixed number of operations, so the same allowance and the factor 4 suffice. Every radius, norm bound and other positive error accumulation is evaluated with upward rounding. The extra absolute allowance covers arbitrarily small intermediate terms. The matrix residual computation explicitly adds (N+2)u times the sum of absolute product bounds and one; this dominates all finite dot-product roundoff and separately includes every input ball radius. The computed inverse entries and candidate solution entries are thereafter treated as exact finite decimals; their algorithm need not itself be exact because the residual is enclosed.

The exponential exp(ix) is summed through degree 200, with twice the magnitude bound on its next term added to the ball radius. Here |x|<=16 at the matrix stage and below 12 in point evaluation, so subsequent absolute term ratios are below .1. Formula (1) is summed through index 100, likewise with twice its next absolute term added; at a=5 the subsequent ratios are below .001. All factorial ratios in (6) are computed from exact integers and converted to a ball with the same rounding allowance. The radial h recurrence and all Legendre recurrences are ball operations. The square root needed for a positive real distance uses Decimal sqrt plus a radius 2 r_(input)/sqrt(center)+u(sqrt(center)+10^-300), which exceeds the real square-root perturbation for these strictly positive distance intervals. No uncertified library special function is used.

The first executable cert0.py reached both core certificates but raised TypeError in field evaluation because reflected division by the ball class was missing. That raw failed computation and its source are preserved. cert.py added that method and completed exit0. cert2.py further replaced a subtractive scalar forcing-tail denominator by the larger positive bound 486*5^N/D_N and completed exit0 with separate c2/co2 outputs. All previous files remain unchanged; S2/P2/req2 are unsubmitted drafts and are not assigned this later verdict. The exploratory collocation scripts and floating roots are locators only and play no role in the inequalities (10)--(13).

## 5. The reconstructed field is physical on the full exterior

The l1 inverse gives unique sequences x,y. Equations (8),(10) and the factorial incident bound imply each of their entries is bounded by a constant times q^m plus a factorial term. Consequently both boundary sequences decay exponentially. The multipole series

 U(y)=exp(iz)+sum_(i=+,-) sum_(l>=0) b_(i,l) h_l(r_i)/h_l(5) P_l(mu_i)  (14)

therefore converges with all derivatives up to each complete spherical boundary from its exterior, as follows from the radial recurrence, (4), and the polynomial bounds for derivatives of P_l on [-1,1]. Contributions from the other center have the convergent regular expansion (7); (8) makes every boundary Legendre coefficient of the total trace zero. Thus both entire boundary traces vanish, including the poles. The series solves Helmholtz everywhere in the true exterior of the two balls. Each outgoing coefficient includes 1/h_l(5), which by (4) has factorial decay after a power of 5; together with (3) and the finite Hankel formula this gives normal convergence of the outgoing far-field expansion and Sommerfeld condition. Alternatively sum (14) on one enclosing sphere and use its exact outgoing radial expansion. There are no singularities in the physical exterior.

The complement of two disjoint balls is connected, so the standard Green imaginary-flux and outgoing spherical expansion argument gives uniqueness. Thus (14) is exactly the physical field for the coefficient-one plane. Its scattered far field cannot be zero: otherwise the outgoing field would vanish by that same expansion and continuation, leaving the nonvanishing plane as a zero boundary trace, which is impossible. Rotations around the z axis preserve the incident plane, geometry and radiation condition, so this exact field is axisymmetric, also clear in (14).

## 6. A valid complex neighborhood and complete-field bounds

The exact center decimals in the statement come from the executed certificate, and satisfy 4.08<rho_*<4.10 and -2.34<z_*<-2.32. Consider the complex polydisk |rho-rho_*|,|z-z_*|<=eta=1/20. For each center c=+/-8 choose the branch of r=[rho^2+(z-c)^2]^(1/2) which is positive at the real center. The real center distances exceed 6.97 (c=-8) and 11.09 (c=8). Perturbing r^2 changes it by at most .983 in the first case and 1.449 in the second. Since the chosen square-root ratio has positive real part, |r-r0|<=|r^2-r0^2|/r0<.15. Hence

 6.8<|r|<12, |Im r|<.15.

For mu=(z-c)/r, its real center value has |mu0|<.935, and |mu-mu0|<(.05+.15)/6.8<.03. Write sigma0=sqrt(1-mu0^2)>.35. The perturbation of mu^2-1 is less than .03(2*.935+.03)=.057<sigma0^2. The branch of its square root near i sigma0 differs by less than .057/.35. Thus BOTH numbers mu +/- sqrt(mu^2-1) have modulus less than 1+.03+.057/.35<6/5. The elementary integral

 P_l(mu)=(1/pi) integral_0^pi [mu+sqrt(mu^2-1)cos theta]^l dtheta

holds by polynomial identity and gives |P_l(mu)|<=(6/5)^l, since each bracket is a convex combination of the two endpoints. These are valid branches of this actual local field; no remote continuation component is identified without proof.

The finite Hankel polynomial now bounds the absolute value of its normalized basis by the rational expression

 C_l=(6/5)(5/34) * [sum_(j=0)^l (l+j)!/[j!(l-j)!] (5/68)^j]
                    * 5^(l+1)/D_l * (6/5)^l.  (15)

For every l there is also the uniform bound 2,000,000: from (3), the bound is at most exp(12.15)*(5/6.8)*[(5/6.8)(6/5)]^l<3^13<2,000,000. Thus the full coefficient error (13) controls the ACTUAL field holomorphically throughout this same polydisk, with no radius/parameter interchange. The code sums (15) against the two finite coefficient lists and adds 2,000,000 times the complete l1 coefficient error, as well as 6/5 for the exact plane. The resulting valid full-field bound is

 |U|<=M<439.199<440.  (16)

On the real exterior, (5) bounds the field error by the coefficient error itself. By Cauchy on the complex polydisk, each first derivative error at its center is bounded by 2,000,000/eta=40,000,000 times that coefficient error. These bounds apply to the true omitted coefficients, not to an arbitrary smooth angular density or an unmeasured finite residual.

## 7. Winding, a genuine zero circle, and failure of the phase-lift repair

The ball arithmetic evaluates the finite field and its two derivatives at the exact center. Let A0 be the real two-by-two Jacobian formed from the stored exact Decimal derivative centers, with columns partial_rho U, partial_z U, and rows real and imaginary parts. Its determinant is the positive exact rational number printed in c2.json. Its exact rational inverse has infinity norm less than 11.193. Adding the full errors above gives

 |U(center)|<4.872*10^-15,
 each entry of DU(center)-A0 has magnitude <1.949*10^-7.  (17)

The analytic Taylor coefficients on the polydisk are bounded by M eta^(-m-n). On the real square of radius delta=10^-8, the Taylor remainder after the constant and linear terms has magnitude at most

 M[(1-delta/eta)^(-2)-1-2delta/eta] <=10 M(delta/eta)^2.

Consequently, after multiplication of the real two-vector (Re U,Im U) by A0^-1, its difference from the coordinate displacement on the square boundary is bounded in infinity norm by the sum of the three quantities actually enclosed in the output:

 center error <5.452*10^-14,
 linear error <4.362*10^-14,
 nonlinear error <1.967*10^-9,
 total <1.9671*10^-9 <delta.  (18)

The straight homotopy to the identity displacement has no zero on the square boundary, since its infinity norm there is delta. The map U has winding +1 because det A0>0. It is nonzero along the whole indicated loop, and the winding equals (2*pi)^-1 integral Im(dU/U). The elementary degree property then provides a zero inside the square: if there were none, the normalized complex value would extend over the disk and its boundary winding would be zero.

We also certify regularity and uniqueness in this square, rather than promoting a mere approximate root. The first derivative variation from the center is at most

 (M/eta)[(1-delta/eta)^(-3)-1]<=4M delta/eta^2

for each of the two complex first derivatives (delta/eta<.1). Thus throughout the square

 ||A0^-1(DU-A0)||_infinity
 <=12[2*(1.949*10^-7)+8*440*delta/eta^2]<.17<1.

The normalized real derivative is everywhere within .17 of the identity. Integration on line segments in this convex square makes the normalized map injective; its derivative is invertible with positive determinant throughout. The zero is therefore unique and regular. Since rho_*>4 and delta is tiny, cylindrical coordinates are regular. Axisymmetry rotates this meridian zero into a circle and the local implicit-function theorem makes that circle the complete zero set in the annular tube. In particular it cannot be a subset of a two-dimensional zero hypersurface there. The loop lies in the actual exterior (all center distances exceed 6), and its nonzero period excludes a global single-valued exterior phase.

Finally scale y=kx and rotate e_z to the ORIGINAL d and e_x to e. The obstacle becomes exactly the two radius-5/k balls centered at +/-8d/k, and exp(iz) becomes exp(ik x dot d) with coefficient one. Outgoingness, the whole zero traces, the nonzero far field and the integer period all persist. No other incidence or frequency is used in the final physical claim.

This is the executed downstream test of the proposed phase-lift repair: plane incidence and radiation do not force all exterior phase periods to vanish. A vortex is nevertheless not a second full zero wall, and the verified rank-two zero calculation explicitly blocks interpreting this particular circle as such a wall. No original isoscattering counterpair or general uniqueness proof is obtained.

## Reproducibility

Run the included cert2.py with the installed Python and argument 128. c2.json records the actual successful output; co2.json records the candidate coefficient decimals. The source computes those lists itself, and all infinite tails are bounded by (10)--(13), so their finite length is not a truncation assumption. All code and the complete successful certificate are supplied next. The original failed cert0.py and its actual error log remain separate historical artifacts. No packages, installations, model calls, or external APIs occur in the certificate.

## Complete executable certificate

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

def ei(x):
    x=x if isinstance(x,B) else B(x)
    term=B(1);s=B(1)
    for n in range(1,201):
        term=(term*x).rot(1)/n;s=s+term
    tail=2*(term*x/201).size()
    return B.make(s.z,s.r+tail)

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

def syscert(A,g,K,N):
    inv,beta,q0=cert_inverse(A);beta=max(beta,D(1))
    ratio=D(5)/8;tailop=2*K*ratio**N/(1-ratio)
    assert q0+beta*tailop<D('.5')
    x=mv(inv,[v.z for v in g]);res=D(0)
    for row,v in zip(A,g):
        sm=ZERO;er=v.r;work=norm(v.z)
        for a,z in zip(row,x):
            sm=pa(sm,pm(a.z,z));er+=a.r*norm(z);work+=norm(a.z)*norm(z)
        res+=norm(ps(sm,v.z))+er+U*(N+2)*(work+1)
    Dn=math.prod(range(1,2*N,2))
    force=486*D(5)**N/D(Dn)
    tailres=K*ratio**N/(1-ratio)*sum(ratio**l*norm(z) for l,z in enumerate(x))+force
    error=2*beta*(res+tailres)
    report={'inverse_norm_bound':str(beta),'finite_inverse_residual_bound':str(q0),
            'full_tail_operator_bound':str(tailop),'inverse_contraction_sum':str(q0+beta*tailop),
            'core_residual_bound':str(res),'tail_residual_bound':str(tailres),
            'full_l1_solution_error_bound':str(error),'approx_solution_l1_norm':str(sum(norm(z) for z in x))}
    return x,error,report

def evaluate(co,N,rho,z):
    rho=B(rho);z=B(z);u=ei(z);dx=B(0);dz=u.rot(1)
    ha=hs(5,N)
    for i,c in enumerate([-8,8]):
        zz=z-c;r2=rho*rho+zz*zz
        rv=(r2.z[0]).sqrt();r=B(rv,0,2*r2.r/rv+U*(rv+TINY))
        mu=zz/r;h=hs(r,N+1);P,Q=legs(mu,N)
        for l in range(N):
            coeff=B.make(co[i*N+l])/ha[l]
            ur=coeff*(l/r*h[l]-h[l+1])*P[l]
            um=coeff*h[l]*Q[l]
            u=u+coeff*h[l]*P[l]
            dx=dx+rho/r*ur-mu*rho/(r*r)*um
            dz=dz+mu*ur+(1-mu*mu)/r*um
    return u,dx,dz

def main(N):
    started=time.time();fac=[math.factorial(j) for j in range(4*N+2)]
    j=js(5,N);ha=hs(5,N);hh=hs(16,2*N);e8=ei(8);M=[]
    for m in range(N):
        row=[]
        for l in range(N):
            sm=B(0)
            for n in range(abs(l-m),l+m+1,2):
                g=(l+m+n)//2
                num=(2*n+1)*fac[g]**2*fac[2*g-2*l]*fac[2*g-2*m]*fac[2*g-2*n]
                den=fac[g-l]**2*fac[g-m]**2*fac[g-n]**2*fac[2*g+1]
                sm=sm+hh[n].rot(m+l+n)*frac(num,den)
            row.append(sm*(2*m+1)*j[m]/ha[l])
        M.append(row)
        if m%16==0:print('matrix row',m,'seconds',time.time()-started,flush=True)
    K=D(8000000000)
    gc=[-(2*m+1)*j[m]*e8.rot(m).real() for m in range(N)]
    gs=[-(2*m+1)*j[m]*e8.rot(m).imag() for m in range(N)]
    xc,ec,rc=syscert([[B(int(m==l))+M[m][l] for l in range(N)] for m in range(N)],gc,K,N)
    print('even inverse certified',rc,flush=True)
    xs,es,rs=syscert([[B(int(m==l))-M[m][l] for l in range(N)] for m in range(N)],gs,K,N)
    print('odd inverse certified',rs,flush=True)
    co=[]
    for i in [0,1]:
        for l in range(N):
            izi=(-xs[l][1],xs[l][0])
            z=ps(xc[l],izi) if i==0 else pa(xc[l],izi)
            if i==0 and l%2:z=pn(z)
            co.append(z)
    eco=2*(ec+es)+U*sum(norm(z) for z in co)
    rho=D('4.089043275649156');z=D('-2.3304270251843415')
    # Refine the center with Decimal evaluations; this is only a locator.
    for it in range(3):
        val,dx,dz=evaluate(co,N,rho,z)
        det=dx.z[0]*dz.z[1]-dx.z[1]*dz.z[0]
        dr=(val.z[0]*dz.z[1]-val.z[1]*dz.z[0])/det
        dd=(dx.z[0]*val.z[1]-dx.z[1]*val.z[0])/det
        rho-=dr;z-=dd
    val,dx,dz=evaluate(co,N,rho,z)
    assert D('4.08')<rho<D('4.10') and D('-2.34')<z<D('-2.32')
    # Exact rational inverse of the stored decimal Jacobian.
    A=[[F(dx.z[0]),F(dz.z[0])],[F(dx.z[1]),F(dz.z[1])]]
    detA=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    assert detA>0
    AA=[[A[1][1]/detA,-A[0][1]/detA],[-A[1][0]/detA,A[0][0]/detA]]
    Bnorm=max(sum(abs(x) for x in row) for row in AA)
    bn=D(Bnorm.numerator)/D(Bnorm.denominator)
    # Bound on the complex polydisk of radius eta=1/20.
    eta=D(1)/20;Mbound=D(6)/5
    for l in range(N):
        poly=sum(F(fac[l+j],fac[j]*fac[l-j])*F(5,68)**j for j in range(l+1))
        lead=F(math.prod(range(1,2*l,2)),5**(l+1))
        bound=F(6,5)*F(5,34)*poly/lead*F(6,5)**l
        bv=D(bound.numerator)/D(bound.denominator)
        Mbound+=bv*(norm(co[l])+norm(co[N+l]))
    Mbound+=D(2000000)*eco
    delta=D('1e-8')
    uerr=val.r+eco
    jerr=max(dx.r,dz.r)+D(40000000)*eco
    center=bn*(norm(val.z)+uerr)
    linear=bn*2*jerr*delta
    nonlinear=bn*10*Mbound*(delta/eta)**2
    total=center+linear+nonlinear
    assert delta/eta<D('.1')
    assert total<delta
    out={'status':'author computational certificate; independent verification required','N':N,'precision':100,'rounding':'ROUND_CEILING','roundoff_padding':str(U),
         'K':str(K),'q':'5/8','even':rc,'odd':rs,'combined_coefficient_error':str(eco),
         'rho_center':str(rho),'z_center':str(z),'U_center_mid':[str(v) for v in val.z],
         'U_center_radius':str(uerr),'Jacobian_mid':[[str(v) for v in dx.z],[str(v) for v in dz.z]],
         'Jacobian_entry_error_bound':str(jerr),'determinant_of_exact_decimal_Jacobian':str(detA),
         'inverse_Jacobian_infinity_norm_bound':str(bn),'complex_polydisk_radius':str(eta),
         'complex_field_bound':str(Mbound),'winding_square_radius':str(delta),
         'center_error_after_inverse':str(center),'linear_error_after_inverse':str(linear),
         'nonlinear_error_after_inverse':str(nonlinear),'total_boundary_error_after_inverse':str(total),
         'winding':1,'elapsed_seconds':time.time()-started}
    (p/'c2.json').write_bytes(json.dumps(out,indent=2).encode())
    (p/'co2.json').write_bytes(json.dumps({'co':[[str(v) for v in z] for z in co]},indent=2).encode())
    print(json.dumps(out,indent=2),flush=True)

if __name__=='__main__':main(int(sys.argv[1]) if len(sys.argv)>1 else 128)

```

## Actual complete certificate output

```json
{
  "status": "author computational certificate; independent verification required",
  "N": 128,
  "precision": 100,
  "rounding": "ROUND_CEILING",
  "roundoff_padding": "1E-70",
  "K": "8000000000",
  "q": "5/8",
  "even": {
    "inverse_norm_bound": "3.250433994074306291816483643748961484427040598493223530630949056040276940311894798504855345704949119",
    "finite_inverse_residual_bound": "1.183752621772488056117256505018237121770898858903850076131887915646833360380381632760197826466164615E-60",
    "full_tail_operator_bound": "3.182225378645421543804145201264185103947294521429506941555847822168012110963250476772767953237515864E-16",
    "inverse_contraction_sum": "1.034361354755505922605240049173949152763766862675306930752365860554143224496938643323439156076544231E-15",
    "core_residual_bound": "2.239395344458098556691077226828782048798296308912781957614630582009874709196791367848411724234273811E-60",
    "tail_residual_bound": "1.446362230277378475019971745336624791043836065875881759767474529669129727699720671478079632722216601E-16",
    "full_l1_solution_error_bound": "9.402609922077441716728253979202789852269268470566300810995888392683697171310256574688804980477062502E-16",
    "approx_solution_l1_norm": "3.962741724563343440595101088198989038494043679551583894851735441658789379801342982640538729387876230"
  },
  "odd": {
    "inverse_norm_bound": "4.584435803507888285924407100775505746384392709348839662821573149483076881108594525754418326017878238",
    "finite_inverse_residual_bound": "1.568282736880781750894124156387104189068939736459163291171960816121435674943905449298028016849011482E-60",
    "full_tail_operator_bound": "3.182225378645421543804145201264185103947294521429506941555847822168012110963250476772767953237515864E-16",
    "inverse_contraction_sum": "1.458870796069351716042862658775876085933158762142434563097278124659966308369481333809893992883061437E-15",
    "core_residual_bound": "2.440181444293821094488357850217657950172532470794306430764875559129776885058233744045801152845958051E-60",
    "tail_residual_bound": "1.630753029979265231012154794717681561923670049408540088149437822803099735315353735689444634131757184E-16",
    "full_l1_solution_error_bound": "1.495216515463183246769478130668950144098596217742789224552539867919646996700460371944239663754568965E-15",
    "approx_solution_l1_norm": "4.341798904404311033247308407985366744112498126910288944425176093969636914209131536130021270554965716"
  },
  "combined_coefficient_error": "4.870955015341854836884607057178458258651046129598838612441685560350657603386603991359579125548091490E-15",
  "rho_center": "4.089043275649315229992524701965789895189393151275747134924055223770830455631288570485508031094398297",
  "z_center": "-2.330427025184323687983878041570900722182407298696230832991261862931525703328989511104505196598260526",
  "U_center_mid": [
    "-6.459317804115452584776776589385768405676438619805083875119912190604851640831606684418807967750390453E-98",
    "-8.055064940740649028566109981900477025023496166715039517046979347469532748484600018918653659128842919E-98"
  ],
  "U_center_radius": "4.870955015341854836884607057178458258651046129599883676396318952076905601362556535510590583685161007E-15",
  "Jacobian_mid": [
    [
      "-0.2367763830819786329013780134936543550050484692492802767886640835848358681155199846946330772003642281",
      "-0.006307270012258243716509822070344911800537033633992389537553989808774185590887613138083977843657341978"
    ],
    [
      "0.2459988478438629288354267745192979191818657716961549431283874015066081589364572068788464015033017534",
      "-0.1385633776462589898717922220647980766774905392202673948695230770471244500530609054287540387991605589"
    ]
  ],
  "Jacobian_entry_error_bound": "1.948382006136741934753842822871383303460418451839535444995679676201993487001379351328621303044528068E-7",
  "determinant_of_exact_decimal_Jacobian": "10737536419612240168350244009930562734948719180395225738239284714964074541301081634604586870945541641835028721883896621510410876601623662738751276727247351771389401089091661194273650702813773835596661/312500000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
  "inverse_Jacobian_infinity_norm_bound": "11.19211062662015636994594829871599752913030084249406927454229707263089935446967978189846883735789649",
  "complex_polydisk_radius": "0.05",
  "complex_field_bound": "439.1984387482894269336685122537144952893100404241725944483768135391455823343676573202660849399818846",
  "winding_square_radius": "1E-8",
  "center_error_after_inverse": "5.451626738899632032293012297973384066612107423568671062570004338503886822103940688403698622365696876E-14",
  "linear_error_after_inverse": "4.361301391119705625834409838378707253289685938854001132387173689716493913635869307991336556940296882E-14",
  "nonlinear_error_after_inverse": "1.966223005403884777587131618022940203947027813246426330338245531255156372625469206024890031603715162E-9",
  "total_boundary_error_after_inverse": "1.966321134685184970963712892244303724860226831180050557060195103035438576432826604124853981955508222E-9",
  "winding": 1,
  "elapsed_seconds": 55.38086748123169
}
```

# Selected theorem

## statement
# An exact phase vortex for one admissible disconnected sound-soft obstacle

Fix the ORIGINAL k>0 and d in S^2 and choose any unit e perpendicular to d. Define the SINGLE obstacle

 D=B_(5/k)(-8d/k) union B_(5/k)(8d/k).

This is bounded, open, one-sided C-infinity (indeed real analytic), with connected exterior; disconnected obstacles are permitted in the original class. For the EXACT incident plane exp(ik x dot d) with coefficient one, let U=p+s be its physical outgoing sound-soft field. Its scattered far field is nonzero, and the total trace is zero on BOTH complete spherical boundary components.

Set the following finite decimals to be exact rational numbers:
 rho_*=4.089043275649315229992524701965789895189393151275747134924055223770830455631288570485508031094398297,
 z_*=-2.330427025184323687983878041570900722182407298696230832991261862931525703328989511104505196598260526,  delta=10^(-8).

Let gamma be the positively oriented boundary of the square |rho-rho_*|<=delta, |z-z_*|<=delta in the meridian plane x=(rho e+z d)/k. Then gamma lies entirely in the true exterior, U has no zero on gamma, and

 (1/(2*pi)) integral_gamma Im(dU/U)=+1.

Inside that square there is exactly one zero of the map (rho,z)->U((rho e+z d)/k), and its real two-by-two derivative has positive nonzero determinant. Rotation around d therefore gives a circle of zeros of the ACTUAL field, locally its entire zero set in the corresponding annular tube. In particular no two-dimensional smooth zero wall can pass through this circle. The actual exterior field has no global single-valued real phase.

The proof uses both complete infinite multipole translation systems, an analytic estimate for their FULL complements, and a directed-error finite-core certificate. The earlier collocation root and finite residual are not its premise. This is a physical test of a proposed universal phase-period obstruction, not two distinct same-data obstacles and not original-goal completion.

## proof
The full derivation and executable certificate above prove this selected statement.
