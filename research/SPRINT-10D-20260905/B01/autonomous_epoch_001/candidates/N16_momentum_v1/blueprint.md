# A physical obstruction to an inclusion-monotonicity route

This is a complete scoped proof about one scalar observable of the full physical far field. It does not assert an equal-full-data pair. The construction preserves the coefficient-one plane, fixed positive frequency and direction, smooth bounded obstacles, connected exteriors, and the outgoing condition.

# definition def:normalization-and-observable

## statement

Use the far-field normalization

\[
u_D^s(r\omega)=e^{ikr}F_D(\omega)/r+O(r^{-2}).
\]

For the incident field \(p_d(x)=e^{ikx\cdot d}\), define

\[
\mathcal T_{k,d}(D)=\int_{S^2}(1-\omega\cdot d)|F_D(\omega)|^2\,\frac{d\omega}{4\pi}.
\tag{1}
\]

This is the momentum-transfer weighted cross section in normalized spherical area. Only its explicit definition, not a force identity, is used. Equality of full complex far fields implies equality in (1). Any other common nonzero constant far-field normalization multiplies (1) by a positive constant and leaves every equality and sign comparison below unchanged.

First work in the dimensionless variable y=kx, so the frequency is one and the incident direction remains the prescribed d. Set \(\mu=\widehat y\cdot d\), \(h_0(\mu)=((1-\mu)/2)^6\), and \(h_+(\mu)=h_0(\mu)+1/1000\). For a positive radial function b define

\[
D[b]=\{0\}\cup\{r\omega:0<r<b(\omega\cdot d),\ \omega\in S^2\}.
\]

The notation includes the origin; for positive continuous b it is an open set.

# lemma lem:spherical-solutions-and-bounds

## statement

Let \(P_\ell\) be the Legendre polynomials normalized by \(P_\ell(1)=1\), and let \(\psi_\ell=\sqrt{2\ell+1}P_\ell\). Their inner product is integration on [-1,1] against dmu/2. Thus the psi_l are orthonormal. Put \(H_\ell(r)=j_\ell(r)+iy_\ell(r)\), the outgoing spherical Hankel function, and abbreviate \(H_\ell=H_\ell(1)\). Set

\[
Q_0=1,\qquad Q_\ell=2^{\ell-1}(\ell-1)!\quad(\ell\geq1).
\]

Then \(H_\ell(r)\ne0\) for real r>0,

\[
0<j_\ell(1)\leq\frac1{(2\ell+1)!!},\qquad |H_\ell|\geq Q_\ell.\tag{2}
\]

The physical unit-ball far-field and normal-derivative coefficients in the psi basis are

\[
f_\ell=i\sqrt{2\ell+1}\frac{j_\ell(1)}{H_\ell},\qquad
g_\ell=-i i^\ell\frac{\sqrt{2\ell+1}}{H_\ell}.\tag{3}
\]

Its total field extends analytically to every positive-radius annulus. For any fixed polynomial h, the outgoing solution v with unit-sphere trace -hg also extends to such annuli, and has far-field coefficients

\[
v_\ell=-\frac{(-i)^{\ell+1}}{H_\ell}(hg)_\ell.\tag{4}
\]

## proof

The elementary radial formulas and recurrences are

\[
j_0(r)=\sin r/r,\quad y_0(r)=-\cos r/r,\quad
j_1(r)=\sin r/r^2-\cos r/r,\quad
y_1(r)=-\cos r/r^2-\sin r/r,
\]

\[
Z_{\ell+1}(r)=\frac{2\ell+1}{r}Z_\ell(r)-Z_{\ell-1}(r),\qquad
j_\ell y_\ell'-j_\ell' y_\ell=r^{-2}.\tag{5}
\]

They follow either by substitution into the radial Helmholtz equation or by induction from the displayed starting formulas. The Wronskian in (5) is nonzero, proving that H_l has no positive real zero. The convergent series

\[
j_\ell(1)=\frac1{(2\ell+1)!!}
\sum_{m\geq0}\frac{(-1)^m}{2^m m!\prod_{q=1}^m(2\ell+2q+1)}
\]

is alternating with strictly decreasing positive term magnitudes; its first two terms have positive sum. This proves the j_l estimate. Write a_l=-y_l(1). The elementary Taylor bounds sin1>84/100 and cos1>54/100 imply a_1>1 and a_1>a_0>0. If a_l>=a_(l-1)>0, then a_(l+1)=(2l+1)a_l-a_(l-1)>=2l a_l. Induction gives a_l>=Q_l for l>=1. Also |H_0(1)|=1. This proves (2).

For clarity about infinite series, the finite outgoing formula is

\[
H_\ell(r)=\frac{(-i)^{\ell+1}e^{ir}}r
\sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!}\left(\frac{i}{2r}\right)^m.
\tag{6}
\]

Reversing the sum writes it as

\[
H_\ell(r)=-i(2\ell-1)!!r^{-\ell-1}z_\ell(r),\qquad
z_\ell(r)=e^{ir}\sum_{q=0}^{\ell}\alpha_{\ell q}\frac{(-ir)^q}{q!},
\]

where \(\alpha_{\ell q}=\prod_{s=0}^{q-1}2(\ell-s)/(2\ell-s)\). These coefficients lie in [0,1] and tend to one for each fixed q. The exponential series bounds the tail uniformly on bounded complex disks; hence z_l tends uniformly to one there, and its derivatives do too by Cauchy's formula. This proves the usual large-degree estimates uniformly on compact positive-radius annuli. All series used below then converge there with every fixed derivative: their coefficients have factorial decay, and multiplication by a fixed polynomial only shifts finitely many indices.

The plane expansion is

\[
e^{ir\mu}=\sum_{\ell\geq0}i^\ell\sqrt{2\ell+1}j_\ell(r)\psi_\ell(\mu).
\]

It follows directly by inserting Rodrigues' formula for P_l in its Fourier coefficient integral and integrating by parts l times. Imposing the zero boundary condition at r=1 gives

\[
U_B(r,\mu)=\sum_{\ell\geq0}i^\ell\sqrt{2\ell+1}
\left[j_\ell(r)-j_\ell(1)\frac{H_\ell(r)}{H_\ell}\right]\psi_\ell(\mu).
\tag{7}
\]

The outgoing factor in (6) has far-field coefficient (-i)^(l+1). Formula (3) follows from (7) and the Wronskian; indeed \(j_\ell'(1)H_\ell-j_\ell(1)H_\ell'(1)=-i\). The outgoing extension of boundary coefficients a_l is \(\sum a_l H_\ell(r)\psi_\ell/H_\ell\), proving (4). These constructions agree with the physical exterior solutions by outgoing Dirichlet uniqueness. The usual uniqueness proof is also recalled in the next lemma.

# lemma lem:actual-physical-parameter-dependence

## statement

For the real-analytic radial two-parameter family \(D(c,t)=D[1+c+t h_0]\), the physical far-field map \((c,t)\mapsto F(c,t)\) is real analytic near (0,0) with values in every fixed smooth far-field norm. The same holds for one-parameter polynomial radial variations. In particular for \(D_\epsilon=D[1+\epsilon h]\), with a fixed real polynomial h,

\[
F_{D_\epsilon}=F_B+\epsilon v^\infty+O(\epsilon^2)\quad\hbox{in }L^2(S^2),\tag{8}
\]

where v is the outgoing solution (4). The incident coefficient remains one.

## proof

Here is the complete local estimate required for an actual, rather than formal, variation. Take an outer sphere r=R=2, and truncate the baseline exterior to the annulus 1<r<2. The exact outgoing Dirichlet-to-Neumann operator on r=2 has multipliers \(\tau_\ell=H_\ell'(2)/H_\ell(2)\). Equations (5)–(6) imply

\[
\operatorname{Im}\tau_\ell=\frac1{4|H_\ell(2)|^2}>0,
\qquad \tau_\ell=-(\ell+1)/2+o(1).
\]

Thus it maps H^(1/2) to H^(-1/2) boundedly. On the H1 space V with zero inner trace, use the sesquilinear form

\[
\mathcal B(u,w)=\int_{1<r<2}(\nabla u\cdot\nabla\overline w-u\overline w)
-\langle T_2u,w\rangle_{r=2}.
\]

Its real part is bounded below by \(\frac12\|\nabla u\|_2^2-C\|u\|_2^2\). To verify this, the large-degree part of -Re T_2 is nonnegative; its finitely many remaining modes are bounded by the outer L2 trace, which satisfies \(\|u\|_{L^2(r=2)}^2\leq\eta\|\nabla u\|_2^2+C_\eta\|u\|_2^2\). The latter is the one-dimensional radial trace inequality integrated over angles. Adding a sufficiently large L2 term makes the form coercive. The Lax–Milgram theorem and compact embedding H1 into L2 therefore make the original operator Fredholm of index zero. These standard form results are used in their usual precise form: a bounded coercive sesquilinear form on a Hilbert space induces a bounded isomorphism to its antidual, and a compact perturbation of an isomorphism is Fredholm of index zero.

Its kernel is zero. The imaginary part of \(\mathcal B(u,u)=0\) forces every outer trace coefficient to vanish. The weak normal condition is then zero as well. Each harmonic projection satisfies a radial ODE with zero Cauchy data at r=2, so u=0. This also gives the familiar exterior uniqueness: zero far field forces an outgoing solution to vanish outside a containing sphere by its harmonic expansion, and unique continuation makes it vanish throughout a connected exterior. Unique continuation here follows from real analyticity of Helmholtz solutions, or their harmonic lift \(u(x)e^s\) in four dimensions at frequency one.

Choose a smooth radial cutoff chi which equals one near r=1 and zero near r=2. The map

\[
\Phi_{c,t}(r\omega)=[r+\chi(r)(c+t h_0(\omega\cdot d))]\omega
\]

is a diffeomorphism of the closed annulus onto the perturbed annulus for sufficiently small |c|+|t|. It is the identity near r=2. Pullback replaces the gradient coefficient by \(J D\Phi^{-1}D\Phi^{-T}\) and the mass coefficient by J. These are analytic functions of (c,t) in L-infinity, because their matrix denominators remain bounded away from zero. The pulled-back forms are therefore analytic in operator norm. Their inverse exists uniformly near zero by the Neumann series and is analytic there.

An H^(1/2) inner boundary datum e has a bounded H1 lift: extend its harmonic coefficient e_lm by \(\chi_0(r)r^{-\ell-1}e_{\ell m}\), with chi_0 equal to one at r=1 and zero near r=2. Direct radial energy integration gives a bound C(1+l) per squared coefficient. Solving the zero-trace variational equation after this lift gives a uniform H1 bound by C||e||_(H^(1/2)). The outer trace maps to far field by the multipliers \((-i)^{\ell+1}/H_\ell(2)\), whose faster-than-exponential decay follows from (6). Thus every fixed smooth far-field norm is bounded by C_m||e||_(H^(1/2)), uniformly for the nearby geometries.

For the scattered field take the pulled-back datum \(-e^{i(1+c+t h_0)\mu}\), which is analytic in (c,t) in the trace norm. This proves analytic dependence of the physical far field. A real-analytic statement for real parameters follows by complexifying the analytic coefficient formulas; no complex geometry is being asserted to be a physical obstacle.

Finally, the actual field \(U_B+\epsilon v\) has precisely the original plane plus an outgoing part and is defined throughout a fixed collar of the unit sphere. Its trace on r=1+epsilon h is O(epsilon^2) in H^(1/2), by Taylor's theorem, because \(U_B(1)=0\) and \(v(1)=-hg\). Correct that trace by the physical outgoing Dirichlet solution on the perturbed obstacle. The preceding uniform estimate makes its far field O(epsilon^2), proving (8).

The method is independently grounded in **Andreas Kirsch, The domain derivative and two applications in inverse scattering theory**, DOI 10.1088/0266-5611/9/1/005, `paper_id=Kirsch1993_DomainDerivative`, `theorem_id=Theorem 2.1`, `arXiv_id=not applicable`, [primary paper](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf). Its complete relevant statement is: for a C2 boundary of a bounded connected obstacle in dimension two or three with well-posed exterior scattering, fixed positive k and fixed incident plane, a C2 real displacement a has a far-field domain derivative, uniformly in observation direction, equal to the far field of the outgoing Helmholtz solution with boundary value \(-(a\cdot\nu)\partial_\nu U\). The paper's F is the single-incidence boundary-to-pattern map. Our connected radial graphs and smooth velocities meet these hypotheses. The proof on printed pages 83–87 was read; the explicit argument above supplies the stronger local analytic dependence and remainder used here. Neither the cited result nor this lemma gives global inverse uniqueness.

# lemma lem:exact-momentum-derivative

## statement

With the conventions above, let A(h) denote the derivative of T at the unit ball in the radial direction h. Then

\[
-\frac{23653}{10^6}<A(h_0)<-\frac{23649}{10^6},\quad
\frac{832786}{10^6}<A(1)<\frac{832791}{10^6},\tag{9}
\]

and in particular

\[
-23/1000<A(h_+)<-22/1000,\qquad
832/1000<A(1)<834/1000.\tag{10}
\]

## proof

Let M be multiplication by mu in the normalized psi basis, and B=(I-M)f. Its only off-diagonal entries are

\[
M_{\ell,\ell+1}=M_{\ell+1,\ell}
=\frac{\ell+1}{\sqrt{(2\ell+1)(2\ell+3)}}.
\]

Differentiating (1) using (8) yields the absolutely convergent series

\[
A(h)=2\operatorname{Re}\sum_{\ell\geq0}\overline{B_\ell}
\left[-\frac{(-i)^{\ell+1}}{H_\ell}(hg)_\ell\right].\tag{11}
\]

We first bound the whole omitted tail and then specify the exact finite arithmetic. For a polynomial h of degree at most six and sup norm at most Hmax, its multiplication matrix in the psi basis has bandwidth six and every entry has magnitude at most Hmax. Indeed, its operator norm is at most Hmax, and orthogonality of P_l to lower-degree polynomials makes entries with |l-m|>6 zero. For l>=7, (2)–(3), monotonicity of Q_l, and the three-term formula for B imply

\[
|B_\ell|\leq\frac{3\sqrt{2\ell+3}}{(2\ell-1)!!Q_{\ell-1}},\qquad
|v_\ell|\leq\frac{13H_{\max}\sqrt{2\ell+13}}{Q_\ell Q_{\ell-6}}.
\]

Consequently the magnitude of the l-th term in (11) is at most

\[
E_\ell=\frac{78H_{\max}(2\ell+13)}{(2\ell-1)!!Q_{\ell-1}Q_\ell Q_{\ell-6}}.\tag{12}
\]

For l>=7, its consecutive ratio is

\[
\frac{E_{\ell+1}}{E_\ell}
=\frac{2\ell+15}{2\ell+13}
\frac1{(2\ell+1)(2\ell-2)(2\ell)(2\ell-12)}<1/4.
\]

Therefore

\[
\sum_{\ell\geq7}E_\ell\leq\tfrac43E_7
=\frac{H_{\max}}{8515584000}.\tag{13}
\]

This is less than 10^-8 both for Hmax=1 and for Hmax=1001/1000. All degrees have now been bounded, independently of any numerical truncation assumption.

For the finite sum l=0,...,6, compute in the unnormalized P_l basis, so no square roots or numerical quadrature are needed. Its coefficients are

\[
\widetilde f_\ell=i(2\ell+1)\operatorname{Re}(H_\ell)/H_\ell,
\quad \widetilde g_\ell=-i i^\ell(2\ell+1)/H_\ell.
\]

Multiplication by mu has rational entries

\[
(\widetilde M a)_\ell=\frac{\ell}{2\ell-1}a_{\ell-1}
+\frac{\ell+1}{2\ell+3}a_{\ell+1},
\]

where the nonexistent term at l=0 is omitted. Multiplication by h_0 is \(((I-\widetilde M)/2)^6\). To compute its outputs through degree six requires exactly input degrees through twelve; truncating the vector above twelve cannot affect those outputs during six multiplication steps. Computing B through degree six requires f through degree seven. The scalar product in (11) is then \(\sum\overline{\widetilde B_\ell}\widetilde v_\ell/(2\ell+1)\).

The exact certificate code follows this lemma in the assembled proof. Its interval endpoints are integers in units 10^-60. Each multiplication takes the minimum and maximum of four integer products and rounds outwards; reciprocation, when the interval excludes zero, rounds the reversed reciprocal endpoints outwards. Complex arithmetic uses these real enclosures. Sin1 and cos1 are enclosed by their alternating rational Taylor sums through term number forty and the next negative term. Recurrence (5) produces H_l through twelve. Thus every arithmetic operation encloses the indicated exact value. No floating arithmetic is used.

The executable assertions give the following finite-sum enclosures:

| h | exact enclosure for terms 0 through 6 |
|---|---|
| h_0 | [-23652/10^6, -23650/10^6] |
| 1 | [832787/10^6, 832790/10^6] |
| h_+ | [-22820/10^6, -22815/10^6] |

The separately proved tail (13) gives (9)–(10). The certificate's complete source and actual output are included immediately below; its operations and finite dimensions are specified above so the sign is reproducible rather than a reported floating residual.

### Complete exact certificate

```python
"""Exact certificate for two full-series physical shape derivatives.

Only Python integer/Fraction arithmetic is used. The displayed finite intervals
are checked enclosures; the omitted infinite tail is bounded separately below.
This is mathematical certificate code, not a floating-point scattering solver.
"""
from fractions import Fraction as F
from math import factorial
import json

S = 10**60

def ceildiv(a, b):
    return -((-a)//b)

class I:
    def __init__(self, lo, hi=None, raw=False):
        if raw:
            self.lo, self.hi = lo, hi
        else:
            lo = F(lo)
            hi = lo if hi is None else F(hi)
            self.lo = (lo.numerator*S)//lo.denominator
            self.hi = ceildiv(hi.numerator*S, hi.denominator)
        assert self.lo <= self.hi
    def __add__(self, other):
        other = other if isinstance(other, I) else I(other)
        return I(self.lo+other.lo, self.hi+other.hi, raw=True)
    __radd__ = __add__
    def __neg__(self):
        return I(-self.hi, -self.lo, raw=True)
    def __sub__(self, other):
        return self + (-other if isinstance(other, I) else -I(other))
    def __mul__(self, other):
        other = other if isinstance(other, I) else I(other)
        products = [a*b for a in (self.lo,self.hi)
                    for b in (other.lo,other.hi)]
        return I(min(products)//S, ceildiv(max(products),S),raw=True)
    __rmul__ = __mul__
    def inv(self):
        assert self.lo*self.hi > 0
        return I((S*S)//self.hi, ceildiv(S*S,self.lo),raw=True)
    def __truediv__(self, other):
        return self*(other if isinstance(other,I) else I(other)).inv()
    def contained(self,lo,hi):
        return F(self.lo,S) >= F(lo) and F(self.hi,S) <= F(hi)

class C:
    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re,I) else I(re)
        self.im = im if isinstance(im,I) else I(im)
    def __add__(self, other):
        other = other if isinstance(other,C) else C(other)
        return C(self.re+other.re,self.im+other.im)
    __radd__ = __add__
    def __neg__(self):
        return C(-self.re,-self.im)
    def __sub__(self, other):
        return self + (-other if isinstance(other,C) else -C(other))
    def __mul__(self, other):
        other = other if isinstance(other,C) else C(other)
        return C(self.re*other.re-self.im*other.im,
                 self.re*other.im+self.im*other.re)
    __rmul__ = __mul__
    def conj(self):
        return C(self.re,-self.im)
    def inv(self):
        n=self.re*self.re+self.im*self.im
        assert n.lo>0
        return C(self.re/n,-self.im/n)
    def __truediv__(self, other):
        return self*(other if isinstance(other,C) else C(other)).inv()

def phase(n):
    return [C(1),C(0,1),C(-1),C(0,-1)][n%4]

def trig_at_one(offset):
    # Alternating Taylor sum through the positive term numbered 40.
    upper=sum((F((-1)**m,factorial(2*m+offset)) for m in range(41)),F(0))
    lower=upper-F(1,factorial(82+offset))
    return I(lower,upper)

sn,cs=trig_at_one(1),trig_at_one(0)
assert sn.contained(F(84,100),F(85,100))
assert cs.contained(F(54,100),F(55,100))

N=6
L=N+6
H=[C(sn,-cs),C(sn-cs,-cs-sn)]
for ell in range(1,L):
    H.append((2*ell+1)*H[-1]-H[-2])

# Coefficients in the unnormalized Legendre basis P_l. No square roots enter.
f=[C(0,1)*(2*ell+1)*C(H[ell].re)/H[ell] for ell in range(N+2)]
g=[(-phase(ell+1))*(2*ell+1)/H[ell] for ell in range(L+1)]

def mu_times(a):
    b=[C() for _ in a]
    for ell in range(len(a)):
        if ell>0:
            b[ell]=b[ell]+F(ell,2*ell-1)*a[ell-1]
        if ell+1<len(a):
            b[ell]=b[ell]+F(ell+1,2*ell+3)*a[ell+1]
    return b

mf=mu_times(f)
B=[x-y for x,y in zip(f,mf)]
hg=g[:]
for _ in range(6):
    mg=mu_times(hg)
    hg=[F(1,2)*(x-y) for x,y in zip(hg,mg)]

def finite_derivative(trace):
    out=I(0)
    for ell in range(N+1):
        v=-phase(-(ell+1))*trace[ell]/H[ell]
        out=out+F(2,2*ell+1)*(B[ell].conj()*v).re
    return out

bump=finite_derivative(hg)
dilation=finite_derivative(g)
positive_bump=bump+F(1,1000)*dilation
assert bump.contained(F(-23652,10**6),F(-23650,10**6))
assert dilation.contained(F(832787,10**6),F(832790,10**6))
assert positive_bump.contained(F(-22820,10**6),F(-22815,10**6))

def Q(ell):
    return 1 if ell==0 else 2**(ell-1)*factorial(ell-1)
def odd_df(n):
    result=1
    for a in range(1,n+1,2):result*=a
    return result

# For l>=7, an upper bound for the magnitude of the l-th derivative term is
# E_l = 78 Hmax (2l+13)/( (2l-1)!! Q_(l-1) Q_l Q_(l-6) ).
# The proof establishes E_(l+1)/E_l < 1/4 uniformly for all l>=7.
E7=F(78*27,odd_df(13)*Q(6)*Q(7)*Q(1))
tail=F(4,3)*E7
assert tail < F(1,10**8)
assert F(1001,1000)*tail < F(1,10**8)

result={
    'arithmetic':'outward integer intervals, scale 10^60; exact rational Taylor endpoints',
    'last_far_field_degree':N,
    'last_normal_trace_degree':L,
    'finite_bump_derivative':['-23652/1000000','-23650/1000000'],
    'finite_dilation_derivative':['832787/1000000','832790/1000000'],
    'finite_strictly_positive_bump_derivative':['-22820/1000000','-22815/1000000'],
    'tail_bound_for_bump_and_dilation':str(tail),
    'tail_bound_for_positive_bump':str(F(1001,1000)*tail),
    'each_tail_less_than':'1/100000000',
    'conclusion':'The full derivative for ((1-mu)/2)^6+1/1000 lies strictly between -23/1000 and -22/1000; the full dilation derivative lies strictly between 832/1000 and 834/1000.'
}
print(json.dumps(result,indent=2))
```

### Actual certificate output

```json
{
  "arithmetic": "outward integer intervals, scale 10^60; exact rational Taylor endpoints",
  "last_far_field_degree": 6,
  "last_normal_trace_degree": 12,
  "finite_bump_derivative": [
    "-23652/1000000",
    "-23650/1000000"
  ],
  "finite_dilation_derivative": [
    "832787/1000000",
    "832790/1000000"
  ],
  "finite_strictly_positive_bump_derivative": [
    "-22820/1000000",
    "-22815/1000000"
  ],
  "tail_bound_for_bump_and_dilation": "1/8515584000",
  "tail_bound_for_positive_bump": "13/110592000000",
  "each_tail_less_than": "1/100000000",
  "conclusion": "The full derivative for ((1-mu)/2)^6+1/1000 lies strictly between -23/1000 and -22/1000; the full dilation derivative lies strictly between 832/1000 and 834/1000."
}
```

# lemma lem:exact-scalar-level-family

## statement

There is a real-analytic c(t) near zero with c(0)=0,

\[
\frac{28}{1000}<c'(0)<\frac{29}{1000},\qquad
\mathcal T_{1,d}(D[1+c(t)+t h_0])=\mathcal T_{1,d}(B_1).\tag{14}
\]

For every sufficiently small t>0, the deformed obstacle strictly contains the closed unit ball, yet its full complex far field differs from the ball's.

## proof

By the physical parameter-dependence lemma the scalar function

\[
J(c,t)=\mathcal T_{1,d}(D[1+c+t h_0])-\mathcal T_{1,d}(B_1)
\]

is real analytic near (0,0). It has J(0,0)=0, J_c(0,0)=A(1)>0 and J_t(0,0)=A(h_0)<0. Apply the real-analytic scalar implicit-function theorem in its precise form: if an analytic real function J(c,t) vanishes at (0,0) and J_c(0,0) is nonzero, then near zero there is a unique analytic c(t), with c(0)=0, satisfying J(c(t),t)=0, and c'(0)=-J_t/J_c at zero. Equations (9) imply the strict bounds in (14). In particular c(t)>0 for all sufficiently small t>0, while h_0>=0, proving strict containment.

The initial normal velocity of this level family is \(h_0+c'(0)>0\) everywhere. Its far-field derivative is that of the outgoing solution with trace \(-(h_0+c'(0))g\). This trace is not identically zero: g has the nonzero degree-zero coefficient -i/H_0. If the derivative far field vanished, the outgoing harmonic expansion and unique continuation would make that solution zero, contradicting its nonzero trace. Its far field V is therefore nonzero in L2. The analytic expansion \(F(t)-F(0)=tV+O(t^2)\) gives \(\|F(t)-F(0)\|_2\geq |t|\|V\|_2/2>0\) for all sufficiently small nonzero t. Thus (14) is explicitly an equality only of the scalar observable.

# theorem thm:physical-momentum-order-counterexample

## statement

For every originally fixed k>0 and d in S2, keep precisely the coefficient-one incident plane exp(ik x dot d) and the physical sound-soft scattering problem. Define T by (1). There exist strictly nested distinct admissible real-analytic obstacles arbitrarily close to the ball of radius 1/k for which T decreases under inclusion. More explicitly, with \(h_+(\mu)=((1-\mu)/2)^6+1/1000\),

\[
D_t^-=\{0\}\cup\{r\omega:0<r<[1+t h_+(\omega\cdot d)]/k\}
\]

strictly contains \(\overline{B_{1/k}}\) for small t>0, and

\[
-\frac{23}{1000k^2}
<\left.\frac{d}{dt}\mathcal T_{k,d}(D_t^-)\right|_{t=0}
<-\frac{22}{1000k^2}.
\]

There is also a real-analytic c(t), c(0)=0 and 28/1000<c'(0)<29/1000, such that

\[
D_t^{\mathrm{eq}} =\{0\}\cup\{r\omega:0<r<[1+c(t)+t((1-\omega\cdot d)/2)^6]/k\}
\]

strictly contains \(\overline{B_{1/k}}\) for every sufficiently small t>0 and satisfies

\[
\mathcal T_{k,d}(D_t^{\mathrm{eq}})=\mathcal T_{k,d}(B_{1/k}),
\qquad F_{D_t^{\mathrm{eq}}}\ne F_{B_{1/k}}.
\]

Every obstacle here is bounded and open with analytic boundary and connected exterior, and every far field is that of its complete outgoing physical solution. This disproves inclusion monotonicity and local injectivity of the stated scalar observable. It does not prove either original terminal alternative A or B.

## proof

At frequency one the decreasing family follows from (8) and (10), since h_+ is strictly positive. The equal-observable family and its nonidentical full fields follow from (14). Positive analytic radial functions give compact embedded analytic boundaries by the map \(\omega\mapsto b(\omega\cdot d)\omega\); its differential has full rank because b>0. Their enclosed sets are open and bounded. The exterior consists of r>b(omega dot d); any point can be joined radially to a common larger sphere, proving exterior connectedness. Strict positivity of the radial increase gives positive boundary separation and distinctness for each small t>0. The previous lemmas constructed the actual complete exterior solutions and their outgoing corrections, not just boundary jets.

Return to the fixed target by y=kx without rotating d. If \(\widetilde U\) is the dimensionless physical field, set \(U(x)=\widetilde U(kx)\). Then \((\Delta_x+k^2)U=0\), its incident part is exactly \(e^{ikx\cdot d}\) with coefficient one, and its boundary is the corresponding radial graph divided by k. The outgoing condition scales directly, and

\[
\widetilde u^s(kr\omega)=\frac{e^{ikr}}{kr}\widetilde F(\omega)+O(r^{-2})
\]

gives \(F=\widetilde F/k\), hence \(\mathcal T_{k,d}=\mathcal T_{1,d}/k^2\). All sign, equality, and nonidentity assertions therefore transform exactly as stated. The preceding admissibility checks are preserved by this dilation. Since the full fields in the equal-T family are explicitly different, no equal-full-data pair is being claimed. This completes the scoped theorem.
