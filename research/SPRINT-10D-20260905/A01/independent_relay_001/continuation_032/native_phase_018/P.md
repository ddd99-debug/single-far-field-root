# Complete carrying construction (not a verdict premise)

# Complete plane-insertion range at a nonconstant-phase physical two-ball base

This is a standalone first-order physical bridge, NOT a nonlinear counterpair for the original fixed-plane problem.

Normalize k=1 and d=e_z. Write j_l,y_l for spherical Bessel functions, H_l=j_l+i y_l, and P_l for Legendre polynomials with P_l(1)=1. Set
T=(-15+sqrt(160*pi^2-375))/4, a=-pi+sqrt(pi^2+T), b=a+2*pi,
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).
For real u, v=1/10, zeta=u+i v and real chi define
U0=e^(i chi)(phi_0+zeta phi_3 P_3),
q0=e^(i chi)(-i H_0(a)j_0-i zeta H_3(a)j_3 P_3),
s0=e^(i chi)(i j_0(a)H_0+i zeta j_3(a)H_3 P_3).
The radial functions in these field expressions are evaluated at r=|x| and the polynomials at mu=x_z/r. Then q0 is globally entire Helmholtz incidence; s0 is outgoing, nonzero and smooth outside the smaller ball; U0=q0+s0 vanishes on both whole spheres r=a,b. Both balls are admissible and share this nonzero scattered field for this auxiliary incidence. The two complex normal derivatives of U0 are nowhere zero on their real spheres.

Let p(x)=exp(i x_z), with coefficient EXACTLY one. The plane-insertion range problem asks for real C-infinity normal velocities h_a,h_b on the two spheres and a Helmholtz field W=p-q0+S on r>a, smooth to r=a, with S outgoing, such that on the WHOLE spheres
W(a)=-h_a partial_r U0(a), W(b)=-h_b partial_r U0(b).

(i) For u=0 this range problem has no solution for any overall phase chi, even if arbitrary nonaxisymmetric smooth real velocities are allowed.
(ii) There exist u_* strictly between .08 and .09 and chi_* for which it has a solution with axisymmetric real smooth velocities. In fact both velocities are entire functions of the complex variable mu, real on [-1,1]. The solution uses the full untruncated plane and a genuine outgoing S. Its existence follows from an all-mode inverse, a uniformly invertible finite core plus rigorously bounded infinite tail, and an exact sign-changing compatibility determinant.
(iii) For u=0 and for every u in [.08,.09], the full axisymmetric range equation stated in the proof has exactly one bounded-coefficient candidate for each of the two incident-phase forcing columns after rows 0,1,2 are omitted. Row 0 is exactly redundant. Compatibility of the remaining rows is exactly a real 2 by 2 matrix condition. No finite section is equated with the infinite system.

Rotating and scaling these conclusions yields the same assertion for any of the original fixed k>0,d: radii a/k,b/k, coordinate mu=d dot x/|x|, plane exp(ik d dot x), normal velocities scaled by 1/k. No change in its coefficient is made.

Limit: the incidence q0 is auxiliary. A tangent solution is neither a nonzero-parameter two-wall continuation nor the coefficient-one-plane endpoint. No full-class uniqueness or original counterpair is asserted.


# Proof and complete reproducible certificate

## Hypotheses, dependencies and conventions

All fields are scalar complex solutions of (Delta+1)U=0 in three Euclidean dimensions. Outgoing means the Sommerfeld condition with phase e^(ir). For axisymmetric functions use the UNnormalized expansion sum c_l P_l(mu); multiplication by P_3 is the real matrix M. All statements below are about actual full series. Only after deriving an infinite inverse do we use a finitely supported numerical vector as an approximant with a certified infinite residual. No historical result or verifier verdict is used as a premise. The historical l=0,3 base motivated the test but is reconstructed below in full.

The elementary identities for spherical Bessel functions used here follow from j_0=sin r/r, y_0=-cos r/r, j_1=sin r/r^2-cos r/r, y_1=-cos r/r^2-sin r/r and z_(l+1)=(2l+1)z_l/r-z_(l-1). Their Wronskian j_l y_l'-j_l' y_l=1/r^2 follows from the radial ODE and these small-r formulas. This agrees with NIST DLMF section 10.50, https://dlmf.nist.gov/10.50 (paper_id DLMF, formula_id 10.50.1; no arXiv id). We prove the required estimates below, rather than import an unstated function-space theorem. The shape trace identity is also directly derived below. Potthast 1994, Inverse Problems 10,431-447, DOI 10.1088/0266-5611/10/2/016, theorem 7, was read in its C2 boundary/boundary-integral context: for a fixed Helmholtz incidence the derivative of the scattered field solves the outgoing exterior Dirichlet problem with trace minus the normal velocity times the total normal derivative. Its proof differentiates the combined potential and uses its trace jumps. We do not use that result as a higher-order or nonlinear inverse theorem. Our sphere construction proves the needed first-order trace problem independently.

## 1. Exact physical base

Put q=a/b. Then 0.7<a<0.71, 6.9<b<7, .100<q<.101. The l=0 common zero is immediate from b-a=2*pi. For l=3,
r^4 j_3(r)=(15-6r^2)sin r+(r^3-15r)cos r,
r^4 y_3(r)=-(15-6r^2)cos r+(r^3-15r)sin r.
Since sine and cosine at a and b coincide, the required determinant vanishes exactly when
(b-a)[15(a^2+b^2)-75ab-225-6a^2b^2]=0.
Using ab=T and a^2+b^2=2T+4*pi^2 gives -3(b-a)(2T^2+15T+75-20*pi^2)=0, which is the defining quadratic for T. Thus phi_0 and phi_3 vanish at a,b.

Write E_l=H_l(b)/H_l(a). The Hankel denominator never vanishes for real positive a, by the Wronskian. Precisely
E_0=q, E_3=q^4(15-6b^2)/(15-6a^2), Im E_0=Im E_3=0.
The latter expression is negative. At a, phi_l'=-1/a^2=:gamma. At b for these two indices, phi_l'=-1/(b^2 E_l). Put alpha=-1/(ab), beta=-1/(b^2 E_3). Hence
partial_r U0(a)=e^(i chi)gamma(1+zeta P_3),
partial_r U0(b)=e^(i chi)(alpha+zeta beta P_3).
Here gamma<-2, -.21<alpha<-.20, 8<beta<9. If either complex factor vanishes at real mu, its imaginary part first gives P_3(mu)=0, whereas its real constant term is nonzero. Thus there are no critical normal zeros on either real wall.

The identity phi_l=-i H_l(a)j_l+i j_l(a)H_l proves the stated decomposition. Regular solid Helmholtz modes j_l(r)P_l(mu) extend to entire functions of x; the finite sum q0 is therefore globally entire. The finite outgoing sum s0 is smooth for r>0, obeys radiation and is nonzero since j_0(a)=sin(a)/a>0. Balls of these radii are bounded open smooth obstacles with connected exteriors. The same U0 and s0 restricted to their respective exteriors solve both auxiliary scattering problems, including their whole boundaries.

## 2. Exact full real-wall range equation

If a differentiable real wall r=R+t h_R(mu)+o(t) is a zero wall of U0+tW+o(t), differentiation gives W(R)=-h_R partial_r U0(R). We solve these necessary trace equations as an exact linear PDE problem; their solvability alone is not a nonlinear assertion.

The outgoing continuation of a trace g=sum g_l P_l at r=a is sum g_l H_l(r)/H_l(a) P_l. Consequently its trace at b is E g, with diagonal multiplier E_l. Let
f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)].
This is the exact mismatch of p=exp(i r mu), whose Legendre expansion is the full sum (2l+1)i^l j_l(r)P_l. It follows either by integrating the exponential against P_l using Rodrigues' formula, or by expanding its Taylor series and the regular radial ODE; the leading r^l coefficient fixes the normalization. It is not a Herglotz-density substitute. Because phi_0,phi_3 vanish at both radii, q0(b)=E q0(a). Thus q0 contributes ZERO mismatch.

Set Z=1+zeta P_3, B=alpha+zeta beta P_3, h=h_a, and work with e^(-i chi)W. The full outer trace is
F=e^(-i chi)f-gamma E(Zh).
A real h_b exists exactly when Im(conjugate(B)F)=0 on the real sphere; then h_b=-F/B. Expanding every term gives A(u)h=r(u,f_chi), where
A=alpha e_i+v(alpha e_r M-beta M e_r)
  +u(alpha e_i M+beta M e_i)+(u^2+v^2)beta M e_i M,
r(u,g)=[alpha Im g+u beta M Im g-v beta M Re g]/gamma,
and e_r=Re E, e_i=Im E are real diagonal operators. The coefficient of M e_i M includes ALL intermediate modes. For each fixed row, A has |row-column|<=6.

For g=f and g=-i f solve two real columns. Since e^(-i chi)f=cos(chi)f+sin(chi)(-i f), their linear combination is the correct phase-dependent forcing.

The exact coefficients M_(l+3,l), M_(l+1,l), M_(l-1,l), M_(l-3,l) are, respectively,
5(l+1)(l+2)(l+3)/(2(2l+1)(2l+3)(2l+5));
3l(l+1)(l+2)/(2(2l-1)(2l+1)(2l+5)) for l>=1;
3(l-1)l(l+1)/(2(2l-3)(2l+1)(2l+3)) for l>=2;
5l(l-1)(l-2)/(2(2l-3)(2l-1)(2l+1)) for l>=3.
Terms outside these ranges are omitted. These follow by applying mu P_l=((l+1)P_(l+1)+l P_(l-1))/(2l+1) three times to P_3=(5mu^3-3mu)/2. They are nonnegative, at most one, and sum to one in each column. Moreover M_(n+3,n)>=5/16, directly on multiplying denominators in its displayed formula.

Row zero of A is EXACTLY zero. In its one-M terms the only possible column is 3, and alpha E_0=beta E_3=-1/b^2, with Im E_0=Im E_3=0. The two-M term has sole intermediate index 3, also zero imaginary part. In the forcing f_0=f_3=0 exactly. Thus row zero is redundant for every u and phase; it must not be inverted through roundoff.

## 3. Radial estimates for every l>=32

This section provides the infinite part of the certificate. The script below encloses a,b and the four seed quantities using directed rational/Decimal arithmetic; its output gives, for each x=a,b,
.97 < x y_32(x)/(63 y_31(x)) <1,
1<(-y_32(x))x^33/63!!<2.
Put v_l(x)=-y_l(x) and R_l(x)=x v_l(x)/((2l-1)v_(l-1)(x)). The recurrence is
R_(l+1)=1-x^2/[(2l+1)(2l-1)R_l].
Since x<7, induction gives .97<=R_l<=1 for every l>=32; it also proves v_l>0. The normalized v_l/( (2l-1)!! x^(-l-1)) is multiplied by R_l at each step. The sum of its possible losses beyond l=32 is bounded by
sum_(m=33)^infinity 49/[.97(2m-1)(2m-3)] =49/(2*.97*63)<1/2.
Using product(1-d_m)>=1-sum d_m for 0<=d_m<=1 yields
(1/2)(2l-1)!! x^(-l-1) <= v_l(x) <=2(2l-1)!! x^(-l-1).

The absolutely convergent regular series is
j_l(x)=x^l/(2l+1)!! sum_(n>=0) (-x^2)^n/[2^n n! product_(s=1)^n(2l+2s+1)].
Its absolute sum is <=exp(49/[2(2l+3)])<2 for l>=32. Thus
|j_l(x)|<=2 x^l/(2l+1)!!,
|j_l(x)/v_l(x)|<=4*7^(2l+1)/[(2l+1)!!(2l-1)!!]=:t_l.
At 32, t_32<4.169e-35 by exact rational computation. The subsequent ratio is 49/[(2l+3)(2l+1)]<1. Write H_l=j_l-i v_l. Direct division then gives
Re E_l=(v_l(b)/v_l(a))(1+s_a s_b)/(1+s_a^2)>0,
|Im E_l|/Re E_l=|s_a-s_b|/|1+s_a s_b|<rho:=10^(-18),
where s_x=j_l(x)/v_l(x), |s_x|<=t_l. It also gives, with enormous slack,
.096 <= Re E_(l+1)/Re E_l <= .105=:q_+,
Re E_l>=.2 q^(l+1), |E_l|<=6 q^(l+1).
Indeed the first ratio is q R_(l+1)(b)/R_(l+1)(a) times the quotient of the factors (1+s_a s_b)/(1+s_a^2); the latter differs from one by <10^(-60). The other estimates follow from the factors [1/2,2] in v_l and |s_x|<=t_l. These derivations justify all radial tail bounds, independent of the finite cutoff.

## 4. Shifted rows and bounded infinite inverse

Write row r=n+3, n>=0. For n<32 divide by the fixed nonzero D_n=A_(n+3,n)(0). For n>=32 divide by D_n=A_(n+3,n)(u). Call the normalized matrix Bcal(u), and normalized two-column forcing g. The script certifies all the finite D_n exclude zero. For n>=32, the coefficient with column n has no two-M term, since two multiplications have even parity. For |u|<=.1,
|D_n| >= v beta Re E_n M_(n+3,n) (1-1.001rho)>0.
Here the leading real term v(alpha Re E_(n+3)-beta Re E_n) has one sign because alpha<0<beta, and the u-imaginary perturbation is bounded by rho(|u|/v)(1+(|alpha|/beta)q_+^3) times its beta contribution.

The diagonal of Bcal is one in these tail rows. A one-M row has columns n,n+2,n+4,n+6. Bounding the other three using M<=1, M_(n+3,n)>=5/16 and |alpha|/beta<21/800=:ar gives
Q_re=(16/5)(3 ar q_+^3+q_+^2+q_+^4+q_+^6).
The u-imaginary one-M contribution is at most rho Q_re. The alpha e_i term contributes at most .84rho q_+^3. In the two-M term, every intermediate index is one of n,n+2,n+4,n+6, and there are at most 16 products. Since (u^2+v^2)/v<=.2, its absolute row sum is at most 10.24rho after the same normalization. Therefore the sum of ALL off-diagonal tail entries is bounded by
Q_tail=[Q_re(1+rho)+10.24rho+.84rho q_+^3]/(1-1.001rho)<.035965<.04.
This includes the backward entries with columns n-3,n-1, not just a one-sided triangular tail.

In the first 32 rows, retain all columns through 40. Let H be their first 32 columns and R a finite decimal matrix approximating the inverse of H at a parameter midpoint. Regard every entry of R as an EXACT rational number. The script forms interval enclosures of every entry of I-R H and of the core-to-tail block, and sums absolute upper bounds with directed upward addition. With Pcal=diag(R,I), it proves
||I-Pcal Bcal(u)||_(linfinity->linfinity)<=.288140, ||Pcal||<=5.623
uniformly throughout u in [.08,.09]. At u=0 its bounds are .035965 and 1.591. Separate endpoint preconditioners give still sharper bounds listed in the output.

For clarity, this proves an actual infinite inverse. The core submatrix of I-Pcal Bcal has norm<1, so R H is invertible and hence R is invertible; Pcal is an automorphism of linfinity. K=I-Pcal Bcal has norm<1 by the finite core and the analytic infinite tail together. Thus
Bcal^(-1)=(I-K)^(-1)Pcal=sum_(j>=0)K^j Pcal,
||Bcal^(-1)||<=||Pcal||/(1-||K||).
The entries vary continuously in u in this operator norm, as follows directly from their polynomial u dependence and the uniform nonzero tail denominators with geometric ratios bounded above. Therefore the inverse and the two normalized-forcing solutions vary continuously on [.08,.09].

The forcing lies in linfinity. For l>=32 the plane formula and section 3 give
|f_l|<=16 b^l/(2l-1)!!.
This majorant decreases with l>=32. Each row of M has at most four entries, all <=1. The bounds |alpha|<.21, beta<9, |gamma|>2, |u|+v<=.2 and
|D_n|>.049 q^(n+1)
imply for either forcing column, n>=32,
|g_n|<=20000*70^n/(2n-1)!!.
To see the constant explicitly, the numerator divided by |gamma| is at most (.21+4*.2*9)*16/2=59.28 times b^n/(2n-1)!!, and 59.28/(.049q)<12100<20000; b/q=b^2/a<70. The resulting sequence decreases for n>=35. Thus the construction uses all plane moments and a bounded infinite forcing.

## 5. Rigorous compatibility signs, not finite-section inference

Let h^(0)(u),h^(1)(u) be the exact bounded solutions of rows >=3 for forcing f,-i f. Define the real matrix
C_(r,j)(u)=(A h^(j)-r^(j))_r, r=1,2, j=0,1.
Since row 0 is exactly redundant and all other rows have already been solved, full compatibility is exactly C(u)(cos chi,sin chi)^T=0.

The certificate computes approximants supported in 0<=n<=N=200. These are exact decimal vectors after computation; their method of construction need not be exact. It bounds their TRUE residual in rows n<=N+3 by directed interval arithmetic, retaining all matrix entries. For n>N+3 no vector entry remains in the row because its least column is n-3. The infinite residual there is just the forcing and is bounded by
20000*70^(N+4)/(2(N+4)-1)!!.
The inverse bound in section 4 therefore bounds the global linfinity error of each approximant by less than 3e-63 at the three tested parameters. Multiplying this error by the full absolute row sums of A for rows 1 and 2 encloses the exact compatibility entries. Interval determinant arithmetic gives the following coarse rational consequences of the complete output below:

u=0: det C in (111320,111322);
u=.08: det C in (53365,53367);
u=.09: det C in (-41184,-41181).

It follows that u=0 has no compatible phase. For general nonaxisymmetric hypothetical smooth real velocities, average the entire first-order trace problem over rotations around e_z. The base, incidence, spheres and their complex normal derivatives are invariant. The average remains real, smooth, outgoing and solves the same problem, contradicting the axisymmetric obstruction. This proves statement (i) with its claimed unrestricted velocity scope.

Continuity and the opposite endpoint signs give u_* in (.08,.09) with det C(u_*)=0. Choose any nonzero real kernel vector and normalize it to (cos chi_*,sin chi_*). Its associated bounded sequence h is a full exact solution, including rows 0,1,2. This defines u_* and chi_* by an infinite system and an intermediate-value argument, not by a finite numerical root.

## 6. Smoothness, complete traces and genuine outgoing reconstruction

We must show that bounded coefficient solutions are actual smooth velocities. For a tail row n the only columns below n are n-3,n-1, and only the two-M term contributes to them. Replacing rho by
rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!]
in the preceding estimates shows their absolute row sum is at most 20rho_n, since every intermediate index is >=n. Put H_n=sup_(m>=n)|h_m| and G_n=20000*70^n/(2n-1)!!. For n>=35, the full normalized equation gives
H_n<=G_n+20rho_n||h||_infinity+.04 H_n.
Both majorants decrease, and rho_n/G_n is bounded and tends to zero by its explicit double-factorial ratio. Therefore |h_n|<=C 70^n/(2n-1)!!<=C70^n/n! for some finite C. This proves uniform convergence of all differentiated Legendre series on every compact complex mu set. One elementary bound follows from the Legendre recurrence: for |mu|<=R the polynomials are bounded by (2R+2)^l; Cauchy estimates then handle derivatives. Thus h_a is an entire function of mu and is real on [-1,1].

The same estimates on E_l and the finite multiplication M show that F=e^(-i chi)f-gamma E(Zh) is entire in mu. To justify h_b without division at an unproved complex zero, write G^#(z)=conjugate(G(conjugate(z))) for coefficient conjugation. On the real interval, compatibility says B^# F=B F^#. Both sides are entire; the identity theorem extends this equality to all complex z. The polynomials B=alpha+beta zeta P_3 and B^#=alpha+beta conjugate(zeta)P_3 have NO common zeros: subtraction would give P_3=0 because Im zeta=v!=0, contradicting alpha!=0. Hence at every root of B the entire identity forces F to vanish to at least the same multiplicity. Thus F/B is entire, and h_b=-F/B is real on the real interval. This accounts for all apparent complex phase denominators; no pole was divided away silently.

Finally set g_a=-partial_r U0(a)h_a-[p(a)-q0(a)] and define
S(r,mu)=sum_(l>=0)(g_a)_l H_l(r)/H_l(a) P_l(mu), r>=a.
The coefficients of g_a decay faster than every inverse power. Here is a direct global radiation and regularity check, avoiding a hidden continuation assumption. For every l,
H_l(r)=(-i)^(l+1)e^(ir)/r Q_l(1/r),
Q_l(1/r)=sum_(m=0)^l (l+m)!/[m!(l-m)!] i^m/(2r)^m.
The denominator bound from section 3 is 1/|H_l(a)|<=2a^(l+1)/(2l-1)!! at large l. Put m=l-j. The ratio of the absolute coefficient of r^(-m) in Q_l to (2l-1)!! is
2^j l!(2l-j)!/[(l-j)!j!(2l)!] <=2^j/j!,
because each of the j factors in l!/(l-j)! is no larger than the corresponding factor in (2l)!/(2l-j)!. Consequently
|H_l(a)|^(-1) sum_m |[r^(-m)]Q_l| a^(-m) <=2a exp(2a).
After increasing a constant to cover the finitely many initial l, this bounds the radial polynomial uniformly for EVERY r>=a. Each fixed number of radial differentiations adds at most a constant times a power of l (r>=a>0); each fixed number of spherical derivatives does the same. Hence the full outgoing series and all such derivatives converge normally on compact subsets including r=a and solve the Helmholtz equation termwise. For radiation, r(partial_r-i)S is the sum of its polynomial terms differentiated together with 1/r. Each fixed l term tends to zero as r tends to infinity; for all r>=a its absolute value is bounded by C(l+1)|(g_a)_l|. Since |P_l(mu)|<=1 on the real sphere, dominated convergence gives the Sommerfeld condition uniformly in angle. This is a genuine outgoing solution on the full exterior, with no exterior singularity or arbitrary source inserted.

By construction W=p-q0+S has the exact inner trace. Its propagated outer trace is exactly e^(i chi)F, hence is -partial_r U0(b)h_b on the WHOLE outer sphere. This completes (ii) and (iii). For general k,d rotate and scale x to y=k O^T x with Oe_z=d; the Helmholtz and outgoing equations transform as asserted, normals are scaled by k, and the incident plane becomes exactly exp(ik d dot x), still of coefficient one.

## 7. Reproducibility and precise limit

The self-contained standard-library script below was executed with the already installed Python interpreter, exit 0; its full output follows. Decimal interval operations are directed outward at 100 digits. Pi is enclosed by Machin's identity and exact rational alternating arctangent tails. Sine/cosine use 201 Taylor terms and the rigorous remainder 8^402/402!. The j_l series is summed to n=200 with a geometric remainder using the upper next-term ratio 64/[402(2l+403)]<1. The y_l recurrence is exact interval propagation. Exact identities replace E_0,E_3 and f_0,f_3. Finite Gaussian eliminations produce approximants and preconditioners only; all their conclusions are subsequently proved by interval residual/norm checks. The analytic infinite-tail estimates above are essential carrying parts of the proof. To replay, run the appended code as cert.py in a writable isolated directory; it writes CERT.json and prints the identical mathematical certificate (formatting timestamps are not used).

No theorem of nonlinear continuation is being assumed. The FIRST UNPROVED PHYSICAL IMPLICATION after this result is extension of the compatible direction at u_*,chi_* to a nonzero-parameter pair with globally entire common incidence and real whole zero walls. Reaching the original coefficient-one plane remains downstream and cannot be inferred from this tangent direction. The u=0 obstruction is local to its stated base and phases; it does not exclude the repaired base, old canonical families or general physical counterpairs.

## Appendix A: complete directed certificate source

```python
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,time
getcontext().prec=100
DN=Context(prec=100,rounding=ROUND_FLOOR);UP=Context(prec=100,rounding=ROUND_CEILING)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.lo,self.hi=a.lo,a.hi;return
        if isinstance(a,F):self.lo=DN.divide(D(a.numerator),D(a.denominator));self.hi=UP.divide(D(a.numerator),D(a.denominator));return
        self.lo=D(a);self.hi=D(a if b is None else b)
    def __add__(x,y):
        y=I(y);return I(DN.add(x.lo,y.lo),UP.add(x.hi,y.hi))
    __radd__=__add__
    def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))
    def __sub__(x,y):return x+-I(y)
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=I(y);v=[(a,b) for a in [x.lo,x.hi] for b in [y.lo,y.hi]]
        return I(min(DN.multiply(a,b) for a,b in v),max(UP.multiply(a,b) for a,b in v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I(y);assert not y.lo<=0<=y.hi
        return x*I(DN.divide(D(1),y.hi),UP.divide(D(1),y.lo))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        if n<0:return I(1)/(x**(-n))
        r=I(1)
        while n:
            if n&1:r=r*x
            n//=2
            if n:x=x*x
        return r
    def sqrt(x):
        assert x.lo>=0
        return I(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())
    def mid(x):return (x.lo+x.hi)/2
    def out(x):return [str(x.lo),str(x.hi)]
def atan_bounds(q,N=200):
    z=F(1,q);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));t=z**(2*N+1)/F(2*N+1)
    return s,s+t
l5,h5=atan_bounds(5);l239,h239=atan_bounds(239)
# Use exact rational endpoints, each converted outwards.
PI=I(I(16*l5-4*h239).lo,I(16*h5-4*l239).hi)
T=(-15+(160*PI*PI-375).sqrt())/4
a=-PI+(PI*PI+T).sqrt();b=a+2*PI;q=a/b
assert I('.100').lo<q.lo and q.hi<I('.101').hi
assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
def trig(x):
    sn=st=x;co=ct=I(1)
    for j in range(1,201):
        st=st*(-x*x)/((2*j)*(2*j+1));ct=ct*(-x*x)/((2*j-1)*(2*j))
        sn=sn+st;co=co+ct
    e=I(F(8**402,factorial(402)))
    return sn+I(-e.hi,e.hi),co+I(-e.hi,e.hi)
def jy(x,N):
    sx,cx=trig(x);ys=[-cx/x,-cx/(x*x)-sx/x]
    for l in range(1,N):ys.append((2*l+1)*ys[-1]/x-ys[-2])
    js=[];pref=I(1)
    for l in range(N+1):
        if l:pref=pref*x/(2*l+1)
        term=sm=I(1)
        for n in range(1,201):
            term=term*(-x*x)/(2*n*(2*l+2*n+1));sm=sm+term
        rat=I(64)/(402*(2*l+403));rem=I(term.mag())*rat/(1-rat)
        js.append(pref*(sm+I(-rem.hi,rem.hi)))
    return js,ys
L=32;N=200;lim=N+18
ja,ya=jy(a,lim);jb,yb=jy(b,lim)
er=[];ei=[]
for l in range(lim+1):
    den=ja[l]*ja[l]+ya[l]*ya[l]
    er.append((jb[l]*ja[l]+yb[l]*ya[l])/den);ei.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
er[0]=q;er[3]=q**4*(15-6*b*b)/(15-6*a*a);ei[0]=ei[3]=I(0)
alpha=-1/(a*b);beta=-1/(b*b*er[3]);gamma=-1/(a*a);v=I('.1')
assert D('-.21')<alpha.lo<alpha.hi<D('-.20') and D(8)<beta.lo<beta.hi<D(9) and D('-2.1')<gamma.lo<gamma.hi<D(-2)
def df(n):
    r=1
    for j in range(n,0,-2):r*=j
    return r
radial_checks=[]
for x,j,y in [(a,ja,ya),(b,jb,yb)]:
    rat=x*y[L]/((2*L-1)*y[L-1]);norm=(-y[L])*x**(L+1)/df(2*L-1)
    assert I('.97').lo<rat.lo and rat.hi<1
    assert 1<norm.lo<norm.hi<2
    radial_checks.append({'ratio32':rat.out(),'normalized_y32':norm.out()})
small=I(F(4*7**65,df(65)*df(63)))
assert small.hi<D('1e-20')
rho=I('1e-18');qp=I('.105');ar=I(F(21,800))
Qre=I(F(16,5))*(3*ar*qp**3+qp**2+qp**4+qp**6)
Qtail=(Qre*(1+rho)+I('10.24')*rho+I('.84')*rho*qp**3)/(1-I('1.001')*rho)
assert Qtail.hi<D('.04')
def mc(l):
    r={l+3:F(5*(l+1)*(l+2)*(l+3),2*(2*l+1)*(2*l+3)*(2*l+5))}
    if l>=1:r[l+1]=F(3*l*(l+1)*(l+2),2*(2*l-1)*(2*l+1)*(2*l+5))
    if l>=2:r[l-1]=F(3*(l-1)*l*(l+1),2*(2*l-3)*(2*l+1)*(2*l+3))
    if l>=3:r[l-3]=F(5*l*(l-1)*(l-2),2*(2*l-3)*(2*l-1)*(2*l+1))
    assert sum(r.values())==1 and all(x>=0 for x in r.values())
    return {j:I(x) for j,x in r.items()}
M=[mc(l) for l in range(lim+1)]
def mm(r,c):return M[c].get(r,I(0)) if 0<=c<=lim else I(0)
fr=[];fi=[]
for l in range(lim+1):
    xx=(2*l+1)*(jb[l]-er[l]*ja[l]);yy=-(2*l+1)*ei[l]*ja[l]
    if l in (0,3):xx=yy=I(0)
    fr.append([xx,-yy,-xx,yy][l%4]);fi.append([yy,xx,-yy,-xx][l%4])
def A(r,c,u):
    if r==0:return I(0)
    z=alpha*ei[r] if r==c else I(0)
    z=z+v*(alpha*er[r]-beta*er[c])*mm(r,c)+u*(alpha*ei[r]+beta*ei[c])*mm(r,c)
    z=z+(u*u+v*v)*beta*sum((mm(r,j)*ei[j]*mm(j,c) for j in M[c]),I(0))
    return z
def rhs(r,u,ph=0):
    if r==0:return I(0)
    rr,ii=(fr,fi) if ph==0 else (fi,[-x for x in fr])
    return (alpha*ii[r]+u*beta*sum((mm(r,c)*ii[c] for c in range(max(0,r-3),r+4)),I(0))-v*beta*sum((mm(r,c)*rr[c] for c in range(max(0,r-3),r+4)),I(0)))/gamma
D0=[A(n+3,n,I(0)) for n in range(L)]
assert all(not d.lo<=0<=d.hi for d in D0)
def row(n,u):
    r=n+3;den=D0[n] if n<L else A(r,n,u)
    return {c:A(r,c,u)/den for c in range(max(0,n-3),n+10)},[rhs(r,u,ph)/den for ph in [0,1]]
def invert(mat):
    m=len(mat);a=[r[:]+[D(i==j) for j in range(m)] for i,r in enumerate(mat)]
    for j in range(m):
        z=max(range(j,m),key=lambda i:abs(a[i][j]));assert a[z][j]!=0
        a[z],a[j]=a[j],a[z];pv=a[j][j]
        for c in range(2*m):a[j][c]/=pv
        for i in range(m):
            if i==j:continue
            f=a[i][j]
            if f:
                for c in range(2*m):a[i][c]-=f*a[j][c]
    return [r[m:] for r in a]
def precondition(ul,uh):
    ui=I(ul,uh);um=I((D(ul)+D(uh))/2)
    hm=[row(n,um)[0] for n in range(L)]
    R=invert([[hm[n].get(c,I(0)).mid() for c in range(L)] for n in range(L)])
    hh=[row(n,ui)[0] for n in range(L)]
    mx=D(0);pmax=D(1)
    for i in range(L):
        sm=D(0);ps=D(0)
        for vv in R[i]:ps=UP.add(ps,vv.copy_abs())
        pmax=max(pmax,ps)
        for c in range(L+9):
            val=sum((I(R[i][j])*hh[j].get(c,I(0)) for j in range(L)),I(0))
            if c==i:val=val-1
            sm=UP.add(sm,val.mag())
        mx=max(mx,sm)
    return max(mx,Qtail.hi),pmax
cells=[]
def cover(lo,hi,depth=0):
    qq,pp=precondition(lo,hi)
    if qq<D('.8'):
        cells.append({'u':[str(lo),str(hi)],'q':str(qq),'Pnorm':str(pp)});return
    assert depth<12
    mid=(lo+hi)/2;cover(lo,mid,depth+1);cover(mid,hi,depth+1)
cover(D('.08'),D('.09'))
q0,p0=precondition(D(0),D(0));assert q0<1
def solve_point(u):
    rr=[row(n,I(u)) for n in range(N+1)]
    mat=[[r.get(c,I(0)).mid() for c in range(N+1)]+[g[0].mid(),g[1].mid()] for r,g in rr]
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]));assert mat[z][j]!=0
        mat[j],mat[z]=mat[z],mat[j];pv=mat[j][j]
        for i in range(j+1,N+1):
            f=mat[i][j]/pv
            if f:
                for c in range(j,N+3):mat[i][c]-=f*mat[j][c]
    hs=[]
    for ph in [0,1]:
        h=[D(0)]*(N+1)
        for j in range(N,-1,-1):h[j]=(mat[j][N+1+ph]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
        hs.append(h)
    qq,pp=precondition(D(u),D(u));assert qq<1
    errors=[];compat=[]
    tail=I(F(20000*70**(N+4),df(2*(N+4)-1)))
    for ph,h in enumerate(hs):
        residual=tail.hi
        for n in range(N+4):
            r,g=row(n,I(u));z=sum((val*I(h[c]) for c,val in r.items() if c<=N),I(0))-g[ph]
            residual=max(residual,z.mag())
        err=(I(pp)*I(residual)/(1-I(qq))).hi
        errors.append(str(err));col=[]
        for r in [1,2]:
            z=sum((A(r,c,I(u))*I(h[c]) for c in range(r+7)),I(0))-rhs(r,I(u),ph)
            rowsum=sum((I(A(r,c,I(u)).mag()) for c in range(r+7)),I(0))
            ee=(rowsum*I(err)).hi;col.append(z+I(-ee,ee))
        compat.append(col)
    det=compat[0][0]*compat[1][1]-compat[1][0]*compat[0][1]
    return {'u':str(u),'inverse_q':str(qq),'inverse_Pnorm':str(pp),'global_solution_errors':errors,'compatibility_matrix':[[compat[0][j].out(),compat[1][j].out()] for j in [0,1]],'determinant':det.out()}
answers=[solve_point(x) for x in ['0','.08','.09']]
assert D(answers[0]['determinant'][0])>0
assert D(answers[1]['determinant'][0])>0 and D(answers[2]['determinant'][1])<0
out={'scope':'Directed Decimal finite certificate WITH separately proved full infinite-tail bounds; not an original counterpair or nonlinear path','precision':100,'L':L,'N':N,'pi':PI.out(),'a':a.out(),'b':b.out(),'q':q.out(),'alpha':alpha.out(),'beta':beta.out(),'gamma':gamma.out(),'radial_tail_seeds':radial_checks,'j_over_y_uniform_seed_bound':small.out(),'analytic_tail_row_bound':Qtail.out(),'all_parameter_cells':cells,'endpoint_certificates':answers,'claims_checked':['original epsilon=.1 mixing has no compatible overall phase','some real mixing u in (.08,.09) has a nonzero real compatibility vector','full row>=3 inverse on bounded coefficient sequences throughout the repair interval'],'does_not_claim':['nonlinear path','pure-plane endpoint','original full uniqueness','exact original counterpair']}
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
p.joinpath('CERT.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
print(json.dumps(out),flush=True)

```

## Appendix B: complete actual output

```json
{
  "scope": "Directed Decimal finite certificate WITH separately proved full infinite-tail bounds; not an original counterpair or nonlinear path",
  "precision": 100,
  "L": 32,
  "N": 200,
  "pi": [
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067",
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117068"
  ],
  "a": [
    "0.704804705259230243824485754893494000836418927726539229208717568279504083773110362490012194850192280",
    "0.704804705259230243824485754893494000836418927726539229208717568279504083773110362490012194850192287"
  ],
  "b": [
    "6.987990012438816720749772521452499769230757726476750871158606752895136896345528359746081845534426414",
    "6.987990012438816720749772521452499769230757726476750871158606752895136896345528359746081845534426423"
  ],
  "q": [
    "0.1008594322551489414615376045067620592042434319475207964140900899249305032255113667761393937781120018",
    "0.1008594322551489414615376045067620592042434319475207964140900899249305032255113667761393937781120031"
  ],
  "alpha": [
    "-0.2030387493488887090247013086986239688179432566060359804845920198662733890015687485851625536241582381",
    "-0.2030387493488887090247013086986239688179432566060359804845920198662733890015687485851625536241582357"
  ],
  "beta": [
    "8.556250789232792631937238344593620326239631899695918110981146283368618920417996312008427894582292314",
    "8.556250789232792631937238344593620326239631899695918110981146283368618920417996312008427894582292893"
  ],
  "gamma": [
    "-2.013086379816731965571879367675858605702834063314654403756172574933094783112172070726576120821033387",
    "-2.013086379816731965571879367675858605702834063314654403756172574933094783112172070726576120821033346"
  ],
  "radial_tail_seeds": [
    {
      "ratio32": [
        "0.9998707212449363778198173953922785675757211757938101247347995023509397552853792026055859972696399577",
        "0.9998707212449363778198173953922785675757211757938101247347995023509397552853792026055859972696408594"
      ],
      "normalized_y32": [
        "1.003950495283112624585883324338585052828847927259446058040505275293817912001265829571036559092535717",
        "1.003950495283112624585883324338585052828847927259446058040505275293817912001265829571036559092536507"
      ]
    },
    {
      "ratio32": [
        "0.9871158262102279856866178411534663191263153171953457036839820619669111315249900593131857182111486249",
        "0.9871158262102279856866178411534663191263153171953457036839820619669111315249900593131857182179690515"
      ],
      "normalized_y32": [
        "1.477072566534221601515419992990368442617012966205428696535574377955426248909972172859118570786594132",
        "1.477072566534221601515419992990368442617012966205428696535574377955426248909972172859118570791761964"
      ]
    }
  ],
  "j_over_y_uniform_seed_bound": [
    "4.168201039760292306366924040551600505283619360506018940440024643788670797184290300884438827320110562E-35",
    "4.168201039760292306366924040551600505283619360506018940440024643788670797184290300884438827320110563E-35"
  ],
  "analytic_tail_row_bound": [
    "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803573",
    "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577"
  ],
  "all_parameter_cells": [
    {
      "u": [
        "0.08",
        "0.09"
      ],
      "q": "0.2881397071742038577750707123334892247116331732908686781633150896900384453736705587196238800294917572",
      "Pnorm": "5.622419962421829136457941107352951803864142028495663944838001684296034827242608186888035954103834035"
    }
  ],
  "endpoint_certificates": [
    {
      "u": "0",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "1.590629539022940470490006009023026097895933010257295938400458788006999245211255643956667403419788609",
      "global_solution_errors": [
        "6.158587717796771434068376863876734591180598834635218143296318128643092771727313507227985217944977672E-64",
        "6.158587717796771434068376863876734591180598834635218143296318128643092771727313507227985217944977672E-64"
      ],
      "compatibility_matrix": [
        [
          [
            "224.1498656520613005011798870853453605223152113179250062487846101554912379820910936480148427170461966",
            "224.1498656520613005011798870853453605223152113179250062487846101555036377917741106008492434162048383"
          ],
          [
            "63.72906375616972607651908655424292485190547242653325925460363623911027155170745558631496203022496237",
            "63.72906375616972607651908655424292485190547242653325925460363623912267136139047253914936272937419270"
          ]
        ],
        [
          [
            "-952.7929324055140163734413179773415049614787138424568567943242395360088847535287893860179738447320223",
            "-952.7929324055140163734413179773415049614787138424568567943242395359867785164148254441258163929568033"
          ],
          [
            "225.7428472922699881107194048987711179811471975534041951091474460549839376555229957099710852817913232",
            "225.7428472922699881107194048987711179811471975534041951091474460550060438926369596518632427335582419"
          ]
        ]
      ],
      "determinant": [
        "111320.8304281750229643731555691184771191575148777314199810465040467368403706193609466524657415102483",
        "111320.8304281750229643731555691184771191575148777314199810465040467578179098658519054941555185826476"
      ]
    },
    {
      "u": ".08",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "4.571314965046889298450421243957448594413482792108510375043919434804336693488214702975292940828228944",
      "global_solution_errors": [
        "1.769918356678545396010221613622750401965458081247359466674693910742000568773386562577888409011191896E-63",
        "1.769918356678545396010221613622750401965458081247359466674693910742000568773386562577888409011191896E-63"
      ],
      "compatibility_matrix": [
        [
          [
            "240.3564153153079715930124780075796553566755019951906829578327903841902004514587194444007852759647242",
            "240.3564153153079715930124780075796553566755019951906829578327903842247274943748372569235354493890144"
          ],
          [
            "262.3371373481670294119868007427536673702856165091475597149535964415057679652906244403282975557053163",
            "262.3371373481670294119868007427536673702856165091475597149535964415402950082067422528510477291270878"
          ]
        ],
        [
          [
            "-871.9835759964665575888594111727591391247286163227697403678050496203789190467686231120424179794701805",
            "-871.9835759964665575888594111727591391247286163227697403678050496202712852062419842238085101648781661"
          ],
          [
            "-729.6980089733110527237555687605326952682514078662740920109877858931845482547173242085848113581394018",
            "-729.6980089733110527237555687605326952682514078662740920109877858930769144141906853203509035435476571"
          ]
        ]
      ],
      "determinant": [
        "53366.0774419884157874458011229187902875846758069886109056614255877264626947395792698285711706296777",
        "53366.0774419884157874458011229187902875846758069886109056614255878358708612429363958901963325962370"
      ]
    },
    {
      "u": ".09",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "7.280886747353186516169610379696510538416632609924687269422862952828663247157636328964330231423309480",
      "global_solution_errors": [
        "2.819008360957637511415153833031474278199414460819852390167142982876370538670792685803513708375163824E-63",
        "2.819008360957637511415153833031474278199414460819852390167142982876370538670792685803513708375163824E-63"
      ],
      "compatibility_matrix": [
        [
          [
            "202.2023706919754027288900288302084998153451111157748787233876534915078204531972332120026439066957757",
            "202.2023706919754027288900288302084998153451111157748787233876534915645654846741471287952342640993072"
          ],
          [
            "317.5480269883941351282002085582324996039527899914588150575444044058568768213358101457901361443716836",
            "317.5480269883941351282002085582324996039527899914588150575444044059136218528127240625827265017890210"
          ]
        ],
        [
          [
            "-406.5821477158488272500985065877471006457659161155985704033526296199523665171055423182553508451872153",
            "-406.5821477158488272500985065877471006457659161155985704033526296197722068454175586471185155896881976"
          ],
          [
            "-842.1869665783575646382166312188093294847839072761600131740501694357080554244752378387831332861912680",
            "-842.1869665783575646382166312188093294847839072761600131740501694355278957527872541676462980306817950"
          ]
        ]
      ],
      "determinant": [
        "-41182.8423921557413905004854395165176762165355455985157626892427494419727505026883655293265014678603",
        "-41182.8423921557413905004854395165176762165355455985157626892427492774732467988713854638358854078896"
      ]
    }
  ],
  "claims_checked": [
    "original epsilon=.1 mixing has no compatible overall phase",
    "some real mixing u in (.08,.09) has a nonzero real compatibility vector",
    "full row>=3 inverse on bounded coefficient sequences throughout the repair interval"
  ],
  "does_not_claim": [
    "nonlinear path",
    "pure-plane endpoint",
    "original full uniqueness",
    "exact original counterpair"
  ]
}

```


# New proof: all signed tails and the actual characteristic geometry

The carrying physical construction and its entire certificate appear before this section. Its proof, rather than a historical verdict, supplies the exact bounded solution, whole traces and outgoing field. The new argument below does not use PROBE.json as evidence. That finite diagnostic only checks normalizations. Constants implicit in O may depend on the chosen exact u,chi, but not on n.

## Lemma 1: fixed-argument radial asymptotics

For either fixed x=a,b, with d_n=(2n-1)!!, the exact finite Hankel formula in the carrying proof gives
H_n(x)=-i d_n x^(-n-1)e^(ix) sum_(j=0)^n c_nj (-ix)^j,
c_nj=2^j n!(2n-j)!/[(n-j)!j!(2n)!].
For 0<=j<=n, write j! c_nj=product_(s=0)^(j-1) (2n-2s)/(2n-s). Each factor lies in [0,1]. For j<=n/2, the difference of this product from 1 is at most sum s/(2n-s)<=j^2/n. Thus |c_nj-1/j!|<=j^2/(n j!). For j>n/2, both coefficients are bounded by 1/j!, and the fixed-x exponential tail is O(1/n) (indeed faster than every inverse power). The sum is e^(-ix)+O(1/n). Therefore
H_n(x)=-i d_n x^(-n-1)(1+O(1/n)).
The regular series already displayed and bounded in the carrying proof gives j_n(x)=x^n/(2n+1)!!(1+O(1/n)). Its n>=32 imaginary-ratio bound gives, with the same rho_n as there,
e_r,n=q^(n+1)(1+O(1/n)), e_r,n+3/e_r,n=q^3(1+O(1/n)),
|e_i,n|/e_r,n<=rho_n,
rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!].
In particular rho_n times any fixed power of n tends to zero faster than any exponential. Also
f_n=i^n b^n/d_n (1+O(1/n))+O(q^(2n) b^n/d_n),
where the first O can be complex and bounded absolutely. This follows by comparing E_n j_n(a) with j_n(b); its ratio is O(q^(2n+1)). After the phase multiplication, the leading complex phase is exp(i(n*pi/2-chi)).

## Lemma 2: sharpen the actual inverse to the exact factorial weight

Let w_n=C^n/d_n, C=b/q. The complete normalized tail system from the carrying proof is
h_n+sum_(s=-3,-1,1,2,3,4,5,6,7,9) t_(n,s) h_(n+s)=g_n,
with nonexistent entries zero. All one-M off-diagonal entries have s=2,4,6 and are uniformly bounded. All remaining entries are bounded in absolute value by a constant times rho_n. This follows directly from the displayed A: all intermediate indices in M e_i M are n,n+2,n+4,n+6; denominators are bounded below by a constant e_r,n. The sole alpha e_i entry has index n+3. Uniform geometric e_r ratios bound the finitely many shifts, and rho_(n+j)<=rho_n for j>=0. Thus no backward or opposite-parity term has been dropped.

For fixed s>=0, w_(n+s)/w_n=O(n^(-s)); for s=-1,-3 it is O(n^(-s)). It follows that the absolute off-diagonal row sum after weight conjugation is
sum_s |t_(n,s)| w_(n+s)/w_n=O(n^-2)+O(rho_n n^3)=O(n^-2).       (4)
The forcing satisfies |g_n|<=C_1 w_n. Indeed in row n+3 the lowest plane index in its one-M part is n, higher indices are n+2,n+4,n+6 with ratios O(n^-2), O(n^-4), O(n^-6), and its alpha term has index n+3. Divide by a constant times e_r,n. Lemma 1 gives the bound, with finitely many indices absorbed.

There is no inference here that an already bounded solution automatically belongs to a weighted space. Choose N so large that (4) is <1/2 for n>=N and w_n decreases there. Fix the finitely many actual coefficients below N. Move all their contributions into the tail forcing; they occur only in rows N,N+1,N+2 and hence form a finitely supported vector in the w-weighted space. The tail matrix, conjugated by w, has diagonal 1 and off-diagonal norm <1/2. Its Neumann series gives a unique solution with sup_(n>=N)|h_n|/w_n finite. This solution is also bounded in the unweighted norm. The unweighted tail matrix has off-diagonal norm <.04 by the carrying proof, so its bounded solution with the fixed head is unique. It must coincide with the actual h. Consequently |h_n|<=C_2 w_n for ALL n, after enlarging C_2.

## Lemma 3: signed leading coefficient

Write m_n=M_(n+3,n). The exact diagonal is
D_n=m_n[v(alpha e_r,n+3-beta e_r,n)+u(alpha e_i,n+3+beta e_i,n)]
    =-v delta m_n q^(n+1)(1+O(1/n)), delta=beta-alpha q^3>0.
The leading numerator of the normalized forcing is
(beta/gamma)m_n [u Im f_chi,n-v Re f_chi,n].
All the other numerator terms are O(b^n/(d_n n^2)), except that the radial leading coefficient itself has error O(1/n). The alpha term f_chi,n+3 is smaller by O(n^-3). Since m_n tends to 5/16 and is bounded away from zero,
g_n=K kappa_n w_n+O(w_n/n), K=-beta/(v gamma q delta).
Lemma 2 and (4) show h_n-g_n=O(w_n/n^2), proving (1).
For even and odd indices respectively,
kappa_(2m)=(-1)^m(-u sin chi-v cos chi),
kappa_(2m+1)=(-1)^m(u cos chi-v sin chi).
The squares of the two amplitudes sum to u^2+v^2>0. Thus the absolute leading term survives on at least one whole parity subsequence, independently of the choice of compatible phase. This is an all-mode signed conclusion, not an estimate of one finite coefficient.

## Lemma 4: Laurent coefficients and outer bound

Set c_j=binomial(2j,j)/4^j. The generating identity
sum_(l>=0) P_l((w+w^-1)/2) t^l=(1-tw)^(-1/2)(1-t/w)^(-1/2)
follows from the usual Legendre generating formula (or its recurrence and initial terms). It gives the exact coefficient of w^n in P_(n+2j)(J(w)) as c_(n+j)c_j, where J(w)=(w+w^-1)/2. Normal convergence of the entire angular series on compact annuli justifies coefficient extraction and summation. Hence
A_n=sum_(j>=0) h_(n+2j)c_(n+j)c_j.
The positive c_j decrease and are <=1. The j=0 term satisfies
w_n c_n=(C/2)^n/n!.
For n sufficiently large the sum of the other absolute terms, divided by w_n c_n, is at most C_2 sum_(j>=1)[C^2/((2n+1)(2n+3))]^j=O(n^-2).
Apply (1) to the j=0 term to obtain the asserted asymptotic for A_n. Symmetry in w and 1/w gives A_-n=A_n; similarly for B.

For completeness an intentionally coarse factorial upper bound for B_n suffices; no unproved outer signed cancellation is assumed. From |h_n|<=C_2 C^n/d_n and the four-band M formula, the coefficients of Zh have magnitude <=C_3(n+1)^3 C^n/d_n. Since |E_n|<=6q^(n+1), and |f_n|<=16b^n/d_n for large n, the coefficients of F=f_chi-gamma E(Zh) satisfy
|F_n|<=C_4(n+1)^3 b^n/d_n<=C_4(n+1)^3 b^n/n!.
An elementary recurrence bound |P_n(z)|<=(2|z|+1)^n follows by induction from the three-term recurrence. Therefore
|F(z)|<=C_5(1+|z|)^3 exp(2b|z|+b).
The carrying whole-trace proof shows F/B is entire: B and B^# have no common zero and B^#F=BF^#. Since B has degree 3 with nonzero leading coefficient, outside a fixed circle |B(z)|>=c|z|^3; inside that circle the entire quotient is bounded. Thus for some finite constants C_6,J,
|h_b(z)|<=C_6(1+|z|)^J exp(2b|z|).
On |w|=r>=1 this gives |h_b(J(w))|<=C_7(1+r)^J exp(b(r+1/r)). Cauchy's Laurent estimate at r=n/b, for n>=b, yields
|B_n|<=C_8 n^J (e b/n)^n.
Using n!<=n^n and b<7, e<3, and absorbing n^J into a constant times (30/21)^n proves |B_n|<=C_0 30^n/n!. Finitely many n are absorbed into C_0. This does not assert 30 is a sharp outer type.

## Lemma 5: exact wall-coordinate derivative

Use meridian coordinates z=Z+i rho and eta=Z-i rho, distinguishing axial coordinate Z from the polynomial factor called Z earlier. A real axisymmetric radial wall has meridian parametrization
z_t=(R+t h_R(cos theta)+O(t^2)) e^(i theta),
eta_t=(R+t h_R(cos theta)+O(t^2)) e^(-i theta).
The Schwarz function is locally determined by S_R,t(z_t)=eta_t; at t=0 it is R^2/z. Differentiation at fixed theta gives
dot S_R(z)=2R h_R(J(z/R))/z.                                  (5)
Both sides continue as single-valued holomorphic functions on the punctured plane because h_R is entire. The chain rule for T_t=S_a,t composed with S_b,t, at z=bw, gives (3) exactly. This derivative formula requires only the local wall germs and consistent continuation of their derivatives; it does not assume finite-t global reflection.

The coefficient of w^(1-n) in dot T(bw) is
2q(q^-n A_n-q B_n).
By Lemma 4 this is
2q K kappa_n (C/(2q))^n/n! + O((C/(2q))^n/(n! n)) + O(30^n/n!).
Since C/(2q)=b/(2q^2)>6.9/(2*.101^2)>300, the second error cannot cancel the leading term on the nonzero parity subsequence. Infinitely many negative Laurent coefficients are therefore nonzero. A holomorphic function on a punctured disc with this property has an essential singularity there, by the Laurent classification of isolated singularities. If w^m T_t(bw) were jointly holomorphic on a product neighborhood, its t derivative at zero would be holomorphic there, contradicting the infinitely many negative powers of w^m dot T(bw). The same argument applies to differentiation in the compact-open holomorphic topology for real t.

## Main scoped theorem and physical boundary of use

Lemmas 1--5 prove every assertion of the submitted statement, on the exact physical first field in the preceding construction. They exclude a finite-pole common-disc continuation of the composed Schwarz map at its proposed contraction point. They do not infer a singularity of the actual source or of a nonzero-parameter physical field. Geometric Schwarz reflection is not a point-to-point Helmholtz reflection, and no nonlocal Riemann correction or Sommerfeld condition has been discarded in making a physical existence claim: no such existence claim is made here.

The original coefficient-one plane is retained in the first field throughout. q0 remains auxiliary. The first unproved original physical arrow remains a nonzero-parameter solution of the coupled whole-wall/outgoing problem with globally entire incidence and the prescribed first field, or a justified replacement. Even that would leave the exact plane endpoint. The annular coordinate repair and the transformed PDE are downstream author research in ATTACK.md, not premises of this theorem.

## Reproducibility

All new infinite estimates above are analytic and independent of the finite probe. The included carrying certificate source and output reconstruct the base and compatible full field. probe.py in this new directory uses the frozen definition-only c2lib.py with bytecode writes disabled, N=200, and 300-digit Decimal arithmetic. PROBE.json is explicitly finite evidence only and is not used to bound any remainder in this proof. No new package, formalization, runtime, or historical verdict is used.
