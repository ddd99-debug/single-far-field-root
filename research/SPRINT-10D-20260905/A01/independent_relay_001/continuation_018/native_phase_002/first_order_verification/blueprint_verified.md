# Complete first-order plane insertion at two complex-dipole zero spheres

Author candidate, phase 002. RH_MODE=RETHLAS_ONLY. Effective backend identity UNVERIFIED. This is a complete selected auxiliary statement directly relevant to the physical continuation problem. It is not an original single-plane counterexample or uniqueness theorem. Independent verification is pending.

## Hypotheses, conventions, dependencies and reproducibility

Work first at k=1 with d=e_z. Write mu=cos(theta), s=(1-mu^2)^(1/2), and use P_l^m=(-1)^m(1-mu^2)^(m/2) d_mu^m P_l. The spherical Hankel function is h_l=j_l+i y_l. Let a and b be the first two positive roots of j_1, and gamma_R=j_1'(R) for R=a,b. Put q_0(r,mu,phi)=j_1(r)s exp(i phi) and p=exp(i r mu). Both balls are genuine smooth physical auxiliary obstacles with total field q_0 and zero scattered field for the same entire auxiliary incidence q_0. The outward normal is increasing r.

The finite computation in this proof is `certify_tail_core.py`, with actual output `TAIL_CORE_CERTIFICATE.json` and raw log `certify_tail_core.stdout.log`, in this same directory. It uses Python's standard-library Decimal directed rounding and Fraction exact rational arithmetic; no numerical library or external model. Run with the already installed interpreter:

```
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/phase_002_complex_dipole/certify_tail_core.py
```

The source and actual output are appended to the verifier submission, so the finite certificate is part of the proof rather than an unspecified computation. Root locations are certified by interval signs, not accepted from numerical seeds. Every complex division excludes zero. All infinite-tail bounds below are uniform analytic estimates, not fitted residuals.

External formula sources (no external research theorem is imported): NIST Digital Library of Mathematical Functions, paper_id=DLMF, arXiv id=not applicable, formula_ids=10.53.1, 10.53.2, 10.49.1, 10.49.6, https://dlmf.nist.gov/10.53 and https://dlmf.nist.gov/10.49. The complete formulas used are

    j_l(z)=z^l/(2l+1)!! sum_(n>=0) (-z^2/2)^n/[n!(2l+3)(2l+5)...(2l+2n+1)],
    y_l(z)=-z^(-l-1) sum_(n=0)^l (2l-2n-1)!! (z^2/2)^n/n!
           +(-1)^(l+1)z^(-l-1) sum_(n>=l+1) (-z^2/2)^n/[n!(2n-2l-1)!!],
    h_l(z)=(-i)^(l+1)e^(iz)/z sum_(n=0)^l (l+n)!/[n!(l-n)!] (i/(2z))^n.

Negative odd double factorials are defined by (-1)!!=1 and m!!=m(m-2)!!; equivalently (-2v-1)!!=(-1)^v/(2v-1)!!. The formulas concern the same spherical Bessel functions solving z^2 u''+2z u'+[z^2-l(l+1)]u=0, with j_0=sin(z)/z, y_0=-cos(z)/z, and recurrence u_(l+1)=(2l+1)u_l/z-u_(l-1). They follow also by substitution and this recurrence. There is no cylindrical/spherical normalization change. The finite h_l identity follows from the same recurrence and h_0=-i e^(iz)/z. We use these formulas only for positive real z. Thus no complex-sector asymptotic assumption is involved.

# Lemma 1: exact range reduction, including the endpoints

## statement

Let T_m denote outgoing continuation from r=a to r=b in azimuthal order m, so T_m P_l^m=t_l P_l^m, t_l=h_l(b)/h_l(a). Set I_l=Im(t_l). A function W with only orders 0,1,2, order-1 part -q_0, and W-(p-q_0) outgoing satisfies both first-order wall conditions W(R)=-v_R gamma_R s e^(i phi), with smooth real velocities of orders +/-1, if and only if its order-0 inner trace f has the form f=(1-mu^2)g, g smooth on [-1,1], and

    (T_2-conjugate(T_0)) conjugate(f)
       =conjugate(p_b)-conjugate(T_0)conjugate(p_a).                 (1)

Here conjugate(T_0) conjugates the multipliers; it is not T_0. For G smooth modulo degree 0 and 1, put conjugate(f)=K G, K=(1-mu^2)d_mu^2. The complete equation (1) is equivalent, subject to rapid decay, to

    -i c_j I_j H_j + D_j H_(j+2)
       -i(2+c_(j+2))I_(j+2)H_(j+4)=F_j-F_(j+2), j>=0,           (2)
    c_j=j(j-1)/(2j+1),
    D_j=t_(j+2)-conjugate(t_j)+i c_j I_j+i c_(j+2)I_(j+2),
    F_j=(i/2)(-i)^j I_j h_j(a),
    H_j=sum_(l>=j,l=j mod 2)G_l.

The gauge is G_0=G_1=0, or H_0=H_2,H_1=H_3.

## proof

Write the order-0 and order-2 amplitudes as A and B. The wall quotient (A+B e^(2i phi))/(s e^(i phi)) is real exactly when B=conjugate(A). Smooth real velocities of these azimuthal orders have the form s times a smooth function of mu, so A must vanish as s^2 at each pole. Conversely this divisibility makes the velocity smooth as a function of the Cartesian unit vector. At r=b, outgoing propagation gives A_b=p_b+T_0(f-p_a) and B_b=T_2 conjugate(f), which proves (1). There is no gamma_b/gamma_a factor: realness pairs the amplitudes separately on each sphere, and gamma_R is real and nonzero.

Every smooth g has a smooth twice antiderivative G with KG=conjugate(f), unique modulo linear polynomials. KP_l=P_l^2, hence T_2K=KT_0. The Legendre differential equation and the derivative expansion give

    K P_l=-l(l-1)P_l+2 sum_(j<l,l-j even)(2j+1)P_j.              (3)

For completeness, P_l'=sum_(j<l,l-j odd)(2j+1)P_j follows by telescoping P_(j+1)'-P_(j-1)'=(2j+1)P_j. Using mu P_j=[(j+1)P_(j+1)+jP_(j-1)]/(2j+1) yields mu P_l'=l P_l+sum_(j<l,l-j even)(2j+1)P_j. Substitute into KP_l=2mu P_l'-l(l+1)P_l. All operations extend termwise to smooth functions by rapid coefficient decay.

The coefficient-one plane is p_R=sum_(j>=0)(2j+1)i^j j_j(R)P_j, with every j retained. This expansion follows by integrating exp(iR mu) against Rodrigues' formula for P_j and the above convergent j_j series. Direct multiplication gives

    j_j(b)-conjugate(t_j)j_j(a)=i I_j h_j(a).

Indeed multiplying both sides by conjugate(h_j(a)) reduces both to i[y_j(b)j_j(a)-j_j(b)y_j(a)]. Expanding (1) using (3) and dividing by 2(2j+1) gives

    sum_(l>=j+2,l=j mod2)(t_l-conjugate(t_j))G_l
           -i c_j I_j G_j=F_j.                                 (4)

Subtract row j+2 from row j and set G_j=H_j-H_(j+2), obtaining (2). Conversely a rapidly decreasing solution of (2) defines a smooth G this way. The residual of (4) is constant on each parity. It tends to zero because H,G,F tend rapidly to zero and t_j is bounded and tends to zero. Thus both constants vanish. This last step excludes formal nondecaying solutions of the recurrence.

# Lemma 2: complete analytic tail estimates

## statement

For j>=64, the diagonal D_j is nonzero. After setting w_l=16^l/l!, x_j=H_(j+2)/w_(j+2), and dividing row (2) by D_j w_(j+2), the sum of the complex L1 norms of its two offdiagonal coefficients is less than 4*10^(-96). The L1 norm of its right side is less than 10^(-12). These bounds apply to every tail row, without a terminal truncation.

## proof

The bracket signs in the finite certificate give 4<a<4.5 and 7.7<b<8. The roots are uniquely the first two: F(z)=sin(z)-z cos(z) has derivative z sin(z), is positive on (0,pi], is strictly decreasing between pi and 2pi with one zero, and strictly increasing between 2pi and 3pi with one zero. The displayed brackets locate these zeros before 3pi/2 and 5pi/2, respectively. In particular rho=a/b<45/77 and rho>1/2.

Put eta=99/100, U=8/5. For l>=64 and 0<z<=8, the j_l series is alternating with term ratios at most 32/(2l+3)<1, hence

    0<j_l(z)<=z^l/(2l+1)!!.

Normalize -y_l(z) by (2l-1)!! z^(-l-1). Its terms through n=l are positive. The first is 1, the next is at most 32/(2l-1), and all subsequent ratios in this finite part are at most 32/l<=1/2: n(2l+1-2n)>=l for 1<=n<=l. Thus their sum is at most 1+64/(2l-1). The absolute value of the remaining tail is at most

    delta_l = [32^(l+1)/((l+1)!(2l-1)!!)]/[1-64/(6(l+2))].

This follows by bounding its first term and the ratios from the next term onward by 64/[6(l+2)]. Both factors decrease with l, and the certificate verifies delta_64<1/100 by exact fractions. Consequently

    eta(2l-1)!! z^(-l-1) <= N_l(z):=-y_l(z)
                              <= U(2l-1)!! z^(-l-1).            (5)

The upper constant is valid since 1+64/127+1/100<8/5.

Let epsilon_l=(100/99)8^(2l+1)/[(2l-1)!!(2l+1)!!]. Then 0<j_l(z)/N_l(z)<=epsilon_l and epsilon_(l+1)/epsilon_l=64/[(2l+1)(2l+3)]. The exact fraction check gives epsilon_64<10^(-90) and, more sharply, 40000 epsilon_64<4*10^(-96).

Writing u=j_l(a)/N_l(a), v=j_l(b)/N_l(b) yields

    t_l=[N_l(b)/N_l(a)] [(1+uv)+i(v-u)]/(1+u^2).

Thus R_l=Re(t_l)>0, |I_l|<=epsilon_l R_l, and

    R_(l+2)/R_l <= (U/eta)^2 (45/77)^2(1+epsilon_64^2)^2<9/10.

The last strict rational inequality is checked in the script. Also R_l>rho^(l+1)/2. Since the real part of D_l is R_(l+2)-R_l, we have |D_l|>=R_l/10>rho^(l+1)/20. For a complex number |z|_1<=2|z|. Therefore the lower and upper weighted offdiagonal coefficients have L1 norms bounded respectively by

    10 l(l+1)(l+2)epsilon_l/256,
    10(l+6)256 epsilon_(l+2)/[(l+3)(l+4)].                       (6)

Each bound decreases for l>=64, as follows directly on dividing the expression at l+1 by that at l and using the epsilon ratio. Their sum at 64 is less than 40000 epsilon_64. This proves the asserted all-row tail norm bound.

For the forcing, |I_l h_l(a)|<=j_l(b)+[N_l(b)/N_l(a)]j_l(a)<4 b^l/(2l+1)!!, and hence |F_l|<=2b^l/(2l+1)!!. Using (5), rho>1/2, b^2/a<16, and (2l+1)!!>=2^l l! gives

    |(F_l-F_(l+2))/D_l| <=160*8^l/l!.

Convert to complex L1 norm and divide by w_(l+2). The resulting bound is (5/4)(l+1)(l+2)2^(-l), decreasing for l>=64 and less than 10^(-12) there. This proves the lemma.

# Lemma 3: finite core certificate and infinite inverse

## statement

Equation (2) has a solution with sup_(j>=0)|H_(j+2)/w_(j+2)|_1 finite. It is unique in that weighted space. All coefficients in Lemma 1 therefore solve the complete range equation.

## proof

Use the complex L1 norm and the supremum norm on sequences. Split rows and unknowns at J=64. Let B be the normalized finite tridiagonal block on rows 0,...,63, separately on the two parities; C its coupling to the tail; L the tail coupling to this core; and E the offdiagonal operator within the tail. The first lower coefficients vanish because c_0=c_1=0. The normalized operator is

    [ B  C ]
    [ L I+E].

The certificate isolates a,b with signed interval endpoints of width 2*10^(-75). Approximate Newton values are used only to select the intervals; acceptance uses interval evaluation of sin(z)-z cos(z). The sin/cos Taylor polynomials have 180 terms and remainder intervals +/-10^(-250), justified by 8^361/361! and 8^360/360! <10^(-250). The j_l series has 300 terms and relative remainder +/-10^(-280), justified by 2(32/3)^300/300!<10^(-280). The y_l values use the exact three-term recurrence from y_0,y_1. At l=1 the exact root condition sets j_1=0. All other arithmetic is directed interval arithmetic. For complex reciprocal z^-1=conjugate(z)/(Re(z)^2+Im(z)^2), the squared modulus interval must have positive lower endpoint.

The Thomas elimination is performed on each parity block. If ell_j,u_j are the normalized offdiagonals, the pivot is 1-ell_j c_previous, c_j=u_j/pivot. Every pivot excludes zero. For arbitrary unit sup-norm right side, a forward upper bound obeys beta_j=|pivot^-1|_1(1+|ell_j|_1 beta_previous), and backward bounds obey xi_j=beta_j+|c_j|_1 xi_next. Taking the largest xi gives a rigorous operator norm bound for B^-1. The script applies these inequalities with outward rounding; it does not infer invertibility from a residual.

The actual output certifies

    ||B^-1|| <20324,
    ||C|| <7*10^(-103),
    ||L|| <5*10^(-100),
    ||E|| <=40000 epsilon_64 <4*10^(-96),
    max(||B^-1||||C||, ||L||+40000 epsilon_64) <4*10^(-96).

The last bound is also computed with exact fraction/interval values, so it is not a sum of rounded displayed caps. Preconditioning by diag(B^-1,I) produces identity plus an operator of norm less than 4*10^(-96), invertible by the convergent geometric series in the bounded-sequence Banach space. Lemma 2 places the full forcing in that space, and the finite forcing is finite. Thus the solution exists and is unique.

The actual solution of the finite block is interval enclosed as well. If M=||B^-1||, C0=||C||, L0=||L||, q=40000 epsilon_64, and z0 is the finite solution, then

    ||x_core|| <=[||z0||+M C0*10^(-12)/(1-q)]/[1-M C0 L0/(1-q)],
    ||x_tail|| <=[10^(-12)+L0||x_core||]/(1-q),
    ||x_core-z0|| <=M C0||x_tail||.

The output includes enclosures for every H_2 through H_65 with this last correction. Their detailed values are not needed for existence. Factorial decay gives rapid decay of H,G and of all differentiated angular expansions. Lemma 1 then recovers the original infinite equations, not merely the differenced ones.

# Lemma 4: reconstruction of both whole physical boundary traces

## statement

The solution of Lemma 3 reconstructs smooth real velocities on both complete spheres and a Helmholtz field W with W-(p-q_0) outgoing, satisfying both full first-order wall equations including the two critical poles on each sphere.

## proof

Set G_j=H_j-H_(j+2) for j>=2, G_0=G_1=0, G=sum G_j P_j, and f=conjugate(KG). Define

    A(r,mu)=p(r,mu)+sum_(l>=0) [(f_l-(2l+1)i^l j_l(a))/h_l(a)] h_l(r)P_l(mu),
    B(r,mu)=sum_(l>=2) G_l [h_l(r)/h_l(a)]P_l^2(mu),
    W=-q_0+A+B exp(2i phi).                                    (7)

Here f_l=conjugate(-l(l-1)(H_l-H_(l+2))+2(2l+1)H_(l+2)). The formulas retain the full coefficient-one plane. By the exact range equation, A_a=f, B_a=conjugate(f) and A_b=conjugate(B_b). Let f_R=A_R. At a, f_a=s^2 conjugate(G''); at b, B_b=K(T_0G), so f_b=s^2 conjugate((T_0G)''). Both g_R=f_R/s^2 extend smoothly to the endpoints.

The required real velocities are

    v_R=-2 Re(f_R exp(-i phi))/(gamma_R s)
       =-2[theta_1 Re(g_R)+theta_2 Im(g_R)]/gamma_R.             (8)

The second expression is a smooth function of the Cartesian unit vector and proves pole regularity without deleting the critical poles. It gives W_R=-v_R gamma_R s exp(i phi) on the whole sphere. Both root derivatives are nonzero by the strict derivative of sin(z)-z cos(z) at the roots.

We verify the field, not just its formal trace. Lemma 3 implies |G_l| and |f_l| are bounded by a polynomial in l times 16^l/l!. The plane coefficients have factorial decay by the j_l series. The exact finite h_l polynomial gives, for fixed r>0,

    |h_l(r)|<= e^r(2l-1)!! r^(-l-1).

Indeed reverse its coefficient order: the coefficient at n-1 divided by that at n, after the factor r, is at most r/(l-n+1); summing yields e^r times the last coefficient. Divide by the lower bound (5) for |h_l(a)| to obtain |h_l(r)/h_l(a)|<=C(a/r)^(l+1) on each compact positive radial interval. Derivatives add only polynomial and fixed exponential factors. Angular polynomial derivatives likewise have at most polynomial factors of l on the sphere. Thus all series in (7) and all their derivatives converge on every compact subset of r>0, in particular up to both whole walls. Each is a Helmholtz series, hence solves the equation there.

For radiation, write h_l(r)=(-i)^(l+1)e^(ir)Q_l(r)/r. For r>=1 the same reversed-coefficient argument gives |Q_l(r)|<=e(2l-1)!! and |Q_l'(r)|<=e l(2l-1)!!/r^2. The outgoing coefficients in (7) multiplied by (2l-1)!!, any fixed exponential in l, and any polynomial in l are summable, by the factorial coefficient bounds and (5). The spherical angular harmonics and their derivatives can be bounded by such factors. We may consequently sum the r^-1 outgoing far fields uniformly, and sum (partial_r-i) of the series with bound O(r^-2). This is the outgoing Sommerfeld condition, with its usual uniform angular meaning. The outgoing correction is therefore an actual smooth Helmholtz field, not a finite expansion or formal germ.

# Computational appendix: complete certificate source

```python
"""Directed-rounding finite core and exact-rational tail certificate.
Python standard library only. This is NOT an original-obstacle solution.
All Decimal interval operations enclose their exact real operations.
"""
from decimal import Decimal as D, localcontext, getcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
getcontext().prec=110
BASE=Path(__file__).resolve().parent
def down(fn):
    with localcontext() as c:c.rounding=ROUND_FLOOR; return +fn()
def up(fn):
    with localcontext() as c:c.rounding=ROUND_CEILING; return +fn()
class R:
    def __init__(self,lo=0,hi=None):
        if isinstance(lo,R):self.lo,self.hi=lo.lo,lo.hi;return
        self.lo=D(lo);self.hi=D(lo if hi is None else hi)
        assert self.lo<=self.hi
    def __add__(self,o):
        o=R(o);return R(down(lambda:self.lo+o.lo),up(lambda:self.hi+o.hi))
    __radd__=__add__
    def __neg__(self):return R(self.hi.copy_negate(),self.lo.copy_negate())
    def __sub__(self,o):return self+-R(o)
    def __rsub__(self,o):return R(o)+-self
    def __mul__(self,o):
        o=R(o)
        return R(min(down(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)),
                 max(up(lambda:a*b) for a in (self.lo,self.hi) for b in (o.lo,o.hi)))
    __rmul__=__mul__
    def inv(self):
        assert self.lo>0 or self.hi<0,("division contains zero",self.ser())
        return R(down(lambda:1/self.hi),up(lambda:1/self.lo))
    def __truediv__(self,o):return self*R(o).inv()
    def __rtruediv__(self,o):return R(o)*self.inv()
    def sq(self):
        lo=D(0) if self.lo<=0<=self.hi else min(down(lambda:self.lo*self.lo),down(lambda:self.hi*self.hi))
        return R(lo,max(up(lambda:self.lo*self.lo),up(lambda:self.hi*self.hi)))
    def norm(self):return max(abs(self.lo),abs(self.hi))
    def ser(self):return [str(self.lo),str(self.hi)]
class C:
    def __init__(self,re=0,im=0):
        if isinstance(re,C):self.re,self.im=re.re,re.im;return
        self.re,self.im=R(re),R(im)
    def __add__(self,o):
        o=C(o);return C(self.re+o.re,self.im+o.im)
    __radd__=__add__
    def __neg__(self):return C(-self.re,-self.im)
    def __sub__(self,o):return self+-C(o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        o=C(o);return C(self.re*o.re-self.im*o.im,self.re*o.im+self.im*o.re)
    __rmul__=__mul__
    def conj(self):return C(self.re,-self.im)
    def inv(self):
        den=self.re.sq()+self.im.sq()
        assert den.lo>0,("complex zero denominator",self.ser())
        return C(self.re/den,-self.im/den)
    def __truediv__(self,o):return self*C(o).inv()
    def norm(self):return up(lambda:self.re.norm()+self.im.norm())
    def ser(self):return {"re":self.re.ser(),"im":self.im.ser()}
I=C(0,1)
def rat(f):
    f=F(f);return R(f.numerator)/f.denominator
def df(n):
    ans=1
    for j in range(n,0,-2):ans*=j
    return ans
def sincos(x):
    x=R(x);sx=st=x;cx=ct=R(1);xx=x*x
    for m in range(1,180):
        st=st*(-xx)/((2*m)*(2*m+1))
        ct=ct*(-xx)/((2*m-1)*(2*m))
        sx=sx+st;cx=cx+ct
    rem=R("-1e-250","1e-250")
    return sx+rem,cx+rem
assert F(8**361,factorial(361))<F(1,10**250)
assert F(8**360,factorial(360))<F(1,10**250)
def point_sincos(x):
    sx=st=x;cx=ct=D(1)
    for m in range(1,220):
        st*=-x*x/D(2*m*(2*m+1));ct*=-x*x/D((2*m-1)*2*m)
        sx+=st;cx+=ct
    return sx,cx
def root(seed):
    x=D(seed)
    for _ in range(15):
        s,c=point_sincos(x);x-=(s-x*c)/(x*s)
    eps=D("1e-75")
    lo=down(lambda:x-eps);hi=up(lambda:x+eps)
    def val(y):
        s,c=sincos(R(y));return s-R(y)*c
    fl,fh=val(lo),val(hi)
    assert (fl.lo>0 and fh.hi<0) or (fl.hi<0 and fh.lo>0)
    return R(lo,hi),{"bracket":[str(lo),str(hi)],"F_left":fl.ser(),"F_right":fh.ser()}
a,ar=root("4.49");b,br=root("7.725")
assert D(4)<a.lo<a.hi<D("4.5")
assert D("7.7")<b.lo<b.hi<D(8)
def jy(x,nmax):
    s,c=sincos(x)
    ys=[-c/x,-c/(x*x)-s/x]
    for n in range(1,nmax):ys.append((2*n+1)*ys[-1]/x-ys[-2])
    js=[];pref=R(1)
    for n in range(nmax+1):
        if n:pref=pref*x/(2*n+1)
        term=total=R(1)
        for m in range(1,300):
            term=term*(-x*x)/(2*m*(2*n+2*m+1));total=total+term
        js.append(pref*(total+R("-1e-280","1e-280")))
    js[1]=R(0) # exactly sin(x)-x cos(x)=0 by definition of both isolated roots
    return js,ys
assert F(32**300,factorial(300)*3**300)*2<F(1,10**280)
J=64
ja,ya=jy(a,J+5);jb,yb=jy(b,J+5)
t=[C(jb[l],yb[l])/C(ja[l],ya[l]) for l in range(J+6)]
t[1]=C(yb[1]/ya[1],0)
cj=lambda j:rat(F(j*(j-1),2*j+1))
fj=[I/2*[C(1),-I,C(-1),I][j%4]*C(t[j].im)*C(ja[j],ya[j]) for j in range(J+6)]
w=[rat(F(16**l,factorial(l))) for l in range(J+8)]
lo=[];upper=[];rhs=[];diag=[]
for j in range(J+2):
    dj=t[j+2]-t[j].conj()+I*cj(j)*C(t[j].im)+I*cj(j+2)*C(t[j+2].im)
    dj.inv() # certified nonzero
    diag.append(dj)
    lo.append((-I*cj(j)*C(t[j].im)/dj)*C(w[j]/w[j+2]))
    upper.append((-I*(2+cj(j+2))*C(t[j+2].im)/dj)*C(w[j+4]/w[j+2]))
    rhs.append((fj[j]-fj[j+2])/dj/C(w[j+2]))
core=[C() for _ in range(J)];inv_norm=D(0);pivots=[]
for parity in (0,1):
    rows=list(range(parity,J,2));cp=[];yp=[];ybounds=[]
    for n,j in enumerate(rows):
        pivot=C(1) if n==0 else C(1)-lo[j]*cp[-1]
        ip=pivot.inv()
        yp.append((rhs[j] if n==0 else rhs[j]-lo[j]*yp[-1])*ip)
        cp.append(upper[j]*ip if n+1<len(rows) else C(0))
        bound=ip.norm() if n==0 else up(lambda:(1+lo[j].norm()*ybounds[-1])*ip.norm())
        ybounds.append(bound)
        pivots.append({"row":j,"pivot":pivot.ser(),"inverse_l1_bound":str(ip.norm())})
    xx=C();xn=D(0)
    for n in range(len(rows)-1,-1,-1):
        xx=yp[n]-cp[n]*xx;core[rows[n]]=xx
        xn=up(lambda:ybounds[n]+cp[n].norm()*xn)
        inv_norm=max(inv_norm,xn)
Cnorm=max(upper[J-2].norm(),upper[J-1].norm())
Lnorm=max(lo[J].norm(),lo[J+1].norm())
# Exact all-order analytic constants, proved in the accompanying markdown.
eta,U=F(99,100),F(8,5)
deltaY=F(32**(J+1),factorial(J+1)*df(2*J-1))/(1-F(64,6*(J+2)))
eps=F(100,99)*F(8**(2*J+1),df(2*J-1)*df(2*J+1))
assert deltaY<F(1,100)
assert 1+F(64,127)+F(1,100)<U
assert eps<F(1,10**90)
rho_upper=F(45,77)
Re_ratio=(U/eta)**2*rho_upper**2*(1+eps*eps)**2
assert Re_ratio<F(9,10)
q=F(40000)*eps # L1 norm upper for every factorially weighted tail row
assert q<F(1,10**85)
Btail=F(1,10**12)
source_at_J=F(5,4)*(J+1)*(J+2)*F(1,2**J) # complex L1 norm, not just modulus
assert source_at_J<Btail
qD=rat(q).hi;Bt=rat(Btail).hi
MC=up(lambda:inv_norm*Cnorm)
block_delta=max(MC,up(lambda:Lnorm+qD))
assert block_delta<D("0.01")
x0=max(z.norm() for z in core)
den=down(lambda:1-MC*Lnorm/(1-qD))
assert den>0
xcore=up(lambda:(x0+MC*Bt/(1-qD))/den)
xtail=up(lambda:(Bt+Lnorm*xcore)/(1-qD))
core_error=up(lambda:MC*xtail)
core_exact=[]
for j,z in enumerate(core):
    err=R(-core_error,core_error)
    core_exact.append(C(z.re+err,z.im+err)*C(w[j+2]))
homogeneous=[]
weight_ratio=up(lambda:max(z.hi for z in w[2:J+2])/min(z.lo for z in w[2:J+2]))
for m in range(J):
    cc=lambda j:rat(F((j-m)*(j-m-1),(m+1)*(2*j+1)))
    ell={};uu={};Cu=D(0)
    for j in range(m,J):
        dd=t[j+2]-t[j].conj()+I*cc(j)*C(t[j].im)+I*cc(j+2)*C(t[j+2].im)
        dd.inv()
        ell[j]=(-I*cc(j)*C(t[j].im)/dd)*C(w[j]/w[j+2])
        u0=-I*(2+cc(j+2))*C(t[j+2].im)/dd
        uu[j]=u0*C(w[j+4]/w[j+2])
        if j>=J-2:Cu=max(Cu,u0.norm())
    Mw=D(0);invp=[]
    for first in (m,m+1):
        rows=list(range(first,J,2));cp=[];ybounds=[]
        for n,j in enumerate(rows):
            pivot=C(1) if n==0 else C(1)-ell[j]*cp[-1]
            ip=pivot.inv();invp.append(ip.norm())
            cp.append(uu[j]*ip if n+1<len(rows) else C())
            ybounds.append(ip.norm() if n==0 else up(lambda:(1+ell[j].norm()*ybounds[-1])*ip.norm()))
        xn=D(0)
        for n in range(len(rows)-1,-1,-1):
            xn=up(lambda:ybounds[n]+cp[n].norm()*xn);Mw=max(Mw,xn)
    Mu=up(lambda:Mw*weight_ratio)
    neumann=max(up(lambda:Mu*Cu),qD)
    assert neumann<D('0.01')
    homogeneous.append({'lower_order_m':m,'core_rows':J-m,'all_pivots_exclude_zero':True,
                        'max_inverse_pivot_l1':str(max(invp)),'weighted_core_inverse_bound':str(Mw),
                        'unweighted_core_inverse_bound':str(Mu),'unweighted_core_to_tail_bound':str(Cu),
                        'unweighted_block_perturbation_bound':str(neumann)})
assert inv_norm<D(20324) and Cnorm<D('7e-103') and Lnorm<D('5e-100')
assert qD<D('4e-96') and block_delta<D('4e-96')
assert max(D(z['unweighted_block_perturbation_bound']) for z in homogeneous)<D('1e-78')
report={"scope":"Finite core interval inverse plus complete analytic weighted-tail certificate; original target not solved",
        "precision":getcontext().prec,"J":J,"weight":"w_l=16^l/l!",
        "a":ar,"b":br,"root_definition":"first two roots of sin(x)-x cos(x), in (pi,3pi/2),(2pi,5pi/2)",
        "all_core_pivots_exclude_zero":True,"core_inverse_l1_bound":str(inv_norm),
        "core_to_tail_norm":str(Cnorm),"tail_to_core_norm":str(Lnorm),
        "tail_row_norm_upper":str(qD),"preconditioned_perturbation_norm_upper":str(block_delta),
        "weighted_tail_solution_bound":str(xtail),"weighted_core_correction_bound":str(core_error),
        "Y_relative_remainder_exact":str(deltaY),"epsilon_J_exact":str(eps),
        "Re_t_ratio_upper_exact":str(Re_ratio),"tail_source_bound":str(Btail),
        "H2_through_H65_enclosures":[{"index":j+2,"enclosure":z.ser()} for j,z in enumerate(core_exact)],
        "pivots":pivots,"homogeneous_sectors_m_0_through_63":homogeneous,
        "max_homogeneous_block_perturbation":str(max(D(z['unweighted_block_perturbation_bound']) for z in homogeneous)),
        "all_assertions_passed":True}
(BASE/"TAIL_CORE_CERTIFICATE.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
short={k:report[k] for k in ["scope","precision","J","all_core_pivots_exclude_zero","core_inverse_l1_bound",
"core_to_tail_norm","tail_to_core_norm","tail_row_norm_upper","preconditioned_perturbation_norm_upper",
"weighted_tail_solution_bound","weighted_core_correction_bound","max_homogeneous_block_perturbation","all_assertions_passed"]}
print(json.dumps(short,indent=2))

```

# Computational appendix: actual interval certificate output

This is an exact field selection from the actual JSON; coefficient enclosures and per-pivot/per-sector arrays are omitted from this display. The complete output is retained with SHA256 f8980385485ea88745e405a3a64d45f0b11da287f665d93f29afba6dee34fa9e. All operations needed to reproduce those arrays and the decisive scalar inequalities appear in the complete source above.

```json
{
  "scope": "Finite core interval inverse plus complete analytic weighted-tail certificate; original target not solved",
  "precision": 110,
  "J": 64,
  "weight": "w_l=16^l/l!",
  "a": {
    "bracket": [
      "4.4934094579090641753078809272803220822155838722900408028958239619269503145961040987290578094558796915217692197",
      "4.4934094579090641753078809272803220822155838722900408028958239619269503145981040987290578094558796915217692197"
    ],
    "F_left": [
      "4.38610522054047869514830270354050274E-75",
      "4.38610522054047869514830270354059055E-75"
    ],
    "F_right": [
      "-4.38610522054047869514830270354058498E-75",
      "-4.38610522054047869514830270354050388E-75"
    ]
  },
  "b": {
    "bracket": [
      "7.7252518369377071641950689330629866263781593046107911866493282167296450016816888161845048457406957869727777167",
      "7.7252518369377071641950689330629866263781593046107911866493282167296450016836888161845048457406957869727777167"
    ],
    "F_left": [
      "-7.66133121396682554514366744402314331E-75",
      "-7.66133121396682554514366744401870014E-75"
    ],
    "F_right": [
      "7.66133121396682554514366744401925044E-75",
      "7.66133121396682554514366744402293800E-75"
    ]
  },
  "root_definition": "first two roots of sin(x)-x cos(x), in (pi,3pi/2),(2pi,5pi/2)",
  "all_core_pivots_exclude_zero": true,
  "core_inverse_l1_bound": "20323.503481850152941088035726390523170813076301267735351044457990142013367881389433615322733880016016077587383",
  "core_to_tail_norm": "6.2827967435904836294060189009475094239263146573107893628116434981347190370253853568195866914835688615515220989E-103",
  "tail_to_core_norm": "4.9272705994499725477285507444965155598112815816844184709961787986831385088687512794419066491373569743951772432E-100",
  "tail_row_norm_upper": "3.6374452150708317985573796657624572757839990512066769160874489070382618480708654459579241756170576926835767816E-96",
  "preconditioned_perturbation_norm_upper": "3.6379379421307767958121525208369069273399801793648453579345485249181301619217523210858683662819714283810162994E-96",
  "weighted_tail_solution_bound": "1.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000005140843605852750468E-12",
  "weighted_core_correction_bound": "1.2768844149411799661052852222799638480607577325813222436535419190028326906059309205528500291287684751787673520E-110",
  "Y_relative_remainder_exact": "7410693711188236507108543040556026102609279018600996098525285376506440296955904/123511358526840043232995490686881284597836310556653005716130662143119507605869100471426145021992248172730621308365710873940187132611858188419963055969828094425611197948455810546875",
  "epsilon_J_exact": "1260864198284623334792929283204595641762551656654894293374345388935863096687910739565256520156317300505812095689818112/13865382143055266177208717505568989787100364407701623996795529653432243767672485173195052605224480688580501310097039288353411710984359318603870179946133026708392149937455748991813590946701294051739387214183807373046875",
  "Re_t_ratio_upper_exact": "37846640179189012910081707761575629245737216995835226242646755709662012715576723004810431134148426366712353522353196778206126440852701295975804833012811792379253857545579423890816020795513815902929715631790889260713815343096667596533276070694027611605199609806726147408761173584470800950149120266747258638334219324859682933821581846883113058619925266622793088489965644274049399686497226190653187837729587641053720912143493082471487333365047470698801234461296873468994299923668072549569491699128316136723412011305777767003085321578093211714793769393606071978405998997769805273007370340364527426838184659307331408612458994562828299205225344294869856467729517914308434918897785533525763320424272561243904257842966594985784495898997163410664165585296363412682082482285515878713387643314691740774185426392097475541317990341075433555834828538762634226981797637391077061026366464/42424250444237204004388762318006579064929829855883052849235884948301429500420595740871947796122325642682410668934194605400123380946399350069853389760762961185950204199869670178260047910763704926726412363492192012236531208636647520441147863164910653459370364672048236277583216884552799561713887963960334912395656602213433922711192200851013134311639386438102643021928066424770416342540224460432042612610334801524513755590394207008113530148698817754728891168507942107984789993365446337991321333770941255387675021048299054399749056354921651408300720900017476009144593536132987545044998076354767083048383680066897275253849676869112078239720014459525137297309090650479271864740425040641393582799318365034350729381639522182241427624252689080781576298935463271207017001112193405433745441270908789745109873588669208869339385663374927243189117798127796277185552753508090972900390625",
  "tail_source_bound": "1/1000000000000",
  "max_homogeneous_block_perturbation": "8.3984747942453004769375203946109715185564119868960417773946678748406327873785674771703779183982339246743091405E-79",
  "all_assertions_passed": true
}
```

# Theorem: full smooth first-order insertion of the exact plane

## statement

For any fixed k>0 and d in S^2, choose an orthonormal coordinate frame with third vector d. Let a,b be the first two positive zeros of j_1 and put q_0(x)=j_1(k|x|)(x dot e_1+i x dot e_2)/|x|, with its regular entire extension at zero. On the spheres of radii a/k and b/k, there exist real C-infinity normal velocities v_a,v_b and a C-infinity Helmholtz field W on the exterior of the smaller sphere, smooth up to both spheres, such that W-[exp(i k x dot d)-q_0] satisfies the outgoing Sommerfeld radiation condition and

    W=-v_a partial_n q_0 on |x|=a/k,
    W=-v_b partial_n q_0 on |x|=b/k.

Both identities hold on the complete spheres, including the zeros of partial_n q_0. Thus the exact coefficient-one plane insertion direction p-q_0 satisfies the complete first-order moving-wall equations at this genuine auxiliary two-obstacle configuration.

## proof

Lemmas 1--4 prove the statement at k=1,d=e_z. If O has the chosen frame as columns, set y=k O^T x and W_phys(x)=W(y). The Laplacian scales by k^2, so the physical equation is (Delta_x+k^2)W_phys=0. The incident plane becomes exp(i y_3)=exp(i k x dot d), with coefficient exactly one. The auxiliary dipole is precisely the displayed q_0. The physical normal derivative is k times the scaled derivative, so set v_phys=v_scaled/k on each sphere. The wall identities follow. If S(y)=e^(i|y|)F(hat y)/|y|+O(|y|^-2), then S(kO^Tx)=e^(ik|x|)F(O^T hat x)/(k|x|)+O(|x|^-2). Thus radiation holds and the far-field normalization transforms by F_phys(hat x)=F(O^T hat x)/k.

## Scope limitations and first unproved physical implication

The theorem is a tangent construction for incidence q_0+t(p-q_0). It does not assert existence of second derivatives, a nonlinear family, continuation to t=1, or an original counterpair. The first unproved implication beyond this selected theorem is: this full first-order direction satisfies the full second-order moving-wall range conditions with smooth real accelerations and an outgoing second field. Original alternatives A and B remain unresolved. No part of the proof changes the original target or promotes this tangent to an obstacle counterexample.
