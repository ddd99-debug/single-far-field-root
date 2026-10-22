---
fact_id: f86e3c9327b099ee
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: []
glossary_introduces: {}
external_refs: []
---

## statement
Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha),
theta in R/(2pi Z), v_1=(1,0), v_2=(cos(alpha),sin(alpha)). Let x,y be
real transverse coordinates, z=x+iy, w=x-iy, T_0=x^2+y^2, and
C_d=(z^d+w^d)/2, H_d=(z^d-w^d)/(2i). These extend as polynomials in
independent complex z,w. Let Delta=partial_x^2+partial_y^2 and
J=k^2+kappa^2(partial_theta^2+1/4).

For d>=2 and a homogeneous polynomial F of degree d-2, define the
linear operator I_d by
I_d(z^a w^e)=z^(a+1)w^(e+1)/[4(a+1)(e+1)], a+e=d-2, and set
tau_d(F)=I_dF(v_2)-cos(d alpha)I_dF(v_1).
If d is not divisible by3, define
G_dF=I_dF-I_dF(v_1)C_d-tau_d(F)H_d/sin(d alpha).
If d is divisible by3, define
E_d=4(d-1)H_(d-2)/[cos(d alpha)eta zeta],
Q_dF=F-tau_d(F)E_d, and
G_dF=I_dQ_dF-I_dQ_dF(v_1)C_d.
For nonresonant d also write Q_d=I. On a formal series in x,y, let
(GF)_d=G_dF_(d-2), with degrees below2 zero. All these operators act
coefficientwise in theta and retain the stated projection at every
resonant degree.

Set P_4=(T_0 C_2-C_4)/12. Given tau>0, choose an integer L>=1 so that
k^2+kappa^2/4-kappa^2 ell^2<=-kappa^2 ell^2/2 for all ell>=L, and put
a(theta)=sum_(ell>=L)exp(-tau ell)exp(iell theta),
F(theta,x,y)=a(theta)P_4(x,y).
This input is periodic and holomorphic in theta on every closed strip
of width less than tau, polynomial in x,y, and zero on both complete
straight lines through v_1,v_2.

The unique formal solution of
(I+GJ)U=F is U=sum_(h>=0)(-GJ)^hF. Each coefficient is smooth periodic,
and every homogeneous coefficient has both zero wall values. However
U is NOT the Taylor series of a jointly holomorphic germ near
(theta,x,y)=(0,0,0). In particular no positive transverse and angular
radius loss makes this specified complement inverse an operator taking
arbitrary analytic zero-wall data to analytic germs.

More explicitly, let R=(Delta+J)U-a(theta)C_2 and evaluate it on the
second wall (x,y)=t v_2. Its degree-(6j+4) coefficient r_j(theta) is
(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!, where the rational sequence
v_j is defined by
v_j+sum_(s=1)^j (6j-6s+5)_(3s)v_(j-s)/(3s+1)!=j+1.
Here (q)_h=q(q+1)...(q+h-1), (q)_0=1. It satisfies
6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3 for every j>=0.
For some c,A>0 and all sufficiently large j,
|r_j(0)|>=c A^j(j!)^3/(j+1)^2, so its ordinary normal Taylor series
diverges on every positive ray radius.

This statement concerns the specified projected inverse. The input is
not asserted to satisfy the remaining compatibility equations of the
full curved-wall Helmholtz problem, or to lie in its reachable forcing
range. It does not establish divergence of a normalized complete formal
seed, nonexistence of actual fluid germs, or a physical counterpair.

## proof
First verify the polynomial operators in the statement. One has
Delta=4partial_z partial_w, so Delta I_d=I. Its kernel on degree d
is span{C_d,H_d}. At d divisible by3,
sin((d-2)alpha)=cos(d alpha)eta zeta, and
I_d H_(d-2)=T_0 H_(d-2)/[4(d-1)], giving tau_d(E_d)=1.
Consequently G_d maps into the polynomials zero on both lines,
Delta G_d=Q_d, and at resonant d its pure H_d coefficient is zero.
At nonresonant d the displayed two-ray solve is unique. These statements
also prove that G raises degree by2 and that the formal inverse exists
and is unique coefficient by coefficient.

For a scalar lambda and a harmonic series K=sum_l K_l H_l, define
E_0 K=sum_(l,h>=0)(-lambda)^h K_l T_0^h H_l/[4^h h!(l+1)_h],
with the actually present positive l. The identity
Delta(T_0^h H_l)=4h(l+h)T_0^(h-1)H_l shows
(Delta+lambda)E_0K=0. Its pure harmonic coefficients are exactly K.
Conversely the equation determines every mixed z,w coefficient from
the pure coefficients, by applying partial_z partial_w, so these are
all formal odd solutions of the homogeneous equation. This is the
radial extension used below; no convergence theorem is needed.

Fix alpha=pi/3 and let lambda be a nonzero complex scalar. Use the
G_d,Q_d defined in the statement and write

  P_4=[(x^2+y^2)C_2-C_4]/12=G_4 C_2,
  U=(I+lambda G)^(-1)P_4.

All degrees of U are even and >=4; it has both straight-wall traces zero.
It is a formal series, with no convergence assumed. By applying Delta
to its defining equation,

  (Delta+lambda)U=C_2+R,
  R=(I-Q)lambda U.                                     (D1)

At resonant target degree d in 3N, (I-Q) has range H_(d-2).
Parity therefore implies

  R=sum_(j>=1) r_(6j-2) H_(6j-2).                       (D2)

Let U_e,U_o be the even and odd parts under y->-y. Then
(Delta+lambda)U_e=C_2, while (Delta+lambda)U_o=R. Both have zero trace
on y=0. The even part also has zero normal derivative there, so it is
uniquely given coefficientwise by its analytic Cauchy recursion. This
part is an entire function of x,y for each fixed lambda: a particular
solution is C_2/lambda, and the required homogeneous correction is the
even Cauchy solution with polynomial trace -x^2/lambda. Expanding
cos(y sqrt(partial_x^2+lambda)) on that degree-two polynomial shows
absolute convergence directly from the (2h)! denominator.
Explicitly, for either choice of sqrt(lambda),

  U_e=x^2(1-cos(sqrt(lambda)y))/lambda-y^2/lambda
                       +y sin(sqrt(lambda)y)/lambda^(3/2). (D1a)

The sine/cosine power series make this independent of the root choice;
the apparent negative powers also cancel at lambda=0. Direct
differentiation gives (Delta+lambda)U_e=C_2 and its two zero Cauchy
data at y=0. Thus no general Cauchy theorem is needed for this input.

## 2. The exact radial trace transform and its inverse

For a one-variable monomial t^l, l>=1, define the formal transform

  T_lambda(t^l)=sum_(h>=0) (-lambda/4)^h t^(l+2h)
                                    /[h!(l+1)_h].       (D3)

This is precisely the trace along any fixed ray of the harmonic-input
solution E_0 in just proved, with that ray's harmonic value factored out.
The inverse is

  T_lambda^(-1)(t^l)
    =sum_(h>=0) (lambda/4)^h t^(l+2h)/[h!(l+h)_h],       (D4)

with the h=0 denominator defined as1. To prove inversion rather than
assume it, the coefficient at excess2p in T_lambda T_lambda^(-1),
after extracting (lambda/4)^p, is

  sum_(h=0)^p (-1)^(p-h)(l+2h) Gamma(l+h)
                  /[h!(p-h)! Gamma(l+p+h+1)].

For p=0 it is1. For p>=1, express the Gamma ratio using the elementary
beta integral, obtained by p integrations by parts. The sum becomes

  (-1)^p/(p!)^2 integral_0^1
          t^(l-1)(1-t)^(2p-1)[l(1-t)-2pt] dt
   =(-1)^p/(p!)^2 [t^l(1-t)^(2p)]_0^1=0.

Each coefficient involves finitely many terms, so this proves the
formal inverse. It also gives explicit denominators for further
analytic estimates; no inverse theorem has been imported.

## 3. The residue's scalar projected equation

Because R is harmonic, every odd solution of its equation has the form

  U_o=R/lambda+E_0 K,

where K is an odd harmonic series. The H_(6j) coefficient of U is zero
by the chosen G complement; (D2) has no such coefficient. Hence K has
no degree divisible by6. Put

  r(t)=R(tc,t zeta), k(t)=K(tc,t zeta),
  v(t)=-U_e(tc,t zeta),

where now c=1/2 and zeta=sqrt(3)/2. The second zero wall is equivalent to

  T_lambda k+r/lambda=v.                               (D5)

The series r is supported in degrees4 modulo6, k in degrees2 or4
modulo6. The nonzero sine ray factors at these degrees let one recover
R and K uniquely from r and k. If P_0 denotes selection of degrees
divisible by6, (D4)--(D5) therefore give

  P_0 T_lambda^(-1)r=lambda P_0 T_lambda^(-1)v.           (D6)

This is a complete scalar equation for the unknown residue r. Once it
is solved, k=T_lambda^(-1)(v-r/lambda) reconstructs the odd part and
thus the original complement solution.
As a small exact check, (D1a) at x=t/2,y=sqrt(3)t/2 gives
v(t)=3lambda t^6/1280+O(t^8), with its t^4 coefficient zero.
The leading part of (D6) then gives r(t)=3lambda t^4/64+O(t^6),
which agrees with the explicit rank-one correction at d=6.

For r_l t^l with l=4 modulo6, only h=1+3s in (D4) enters P_0.
Let E=t partial_t, and let L_0(t^l)=t^(l+2)/(l+1). Its inverse on
these shifted series is t^(-2)(E-1). Applying (4/lambda)L_0^(-1)
to (D6) gives the exact equation

  A_lambda r=4L_0^(-1)P_0 T_lambda^(-1)v,
  A_lambda=I+sum_(s>=1) (lambda/4)^(3s) t^(6s)
                /[(3s+1)!(E+3s+1)_(3s)].               (D7)

The last denominator means its value on t^l is
(l+3s+1)...(l+6s), with3s factors. The cancellation producing (D7)
is explicit: L_0^(-1) contributes l+6s+1, canceling the final factor
of (l+3s+1)_(3s+1). In particular the first term after identity is

  (lambda/4)^3 t^6/[24(E+4)(E+5)(E+6)].                 (D8)

Equation (D7) is triangular and formally solvable. It exposes a
different balance from a harmonic Bessel chain: lambda^(3s) is paid
by3s Euler denominators while raising transverse degree by6s. This
observation is not an asymptotic lower bound, since ALL terms of
A_lambda participate in its inverse. The finite probe alone supplies
no such bound. Section5 supplies a written recurrence estimate instead.

The right-hand side can also be made entirely explicit. The even
homogeneous correction in (D1a) has harmonic trace
-T_lambda^(-1)(t^2)/lambda at y=0. Rotation to alpha multiplies its
degree-(2+2h) harmonic coefficient by cos((2+2h)alpha). Hence

 P_0 T_lambda^(-1)v
   =3/(2lambda) sum_(j>=1) (lambda/4)^(3j-1)
                              3j t^(6j)/(6j-1)!.

If

 r(t)=(9lambda/8) sum_(j>=0)(lambda/4)^(3j)u_j t^(6j+4),
 v_j=(6j+4)!u_j,

then (D7) is precisely the scalar recurrence

 v_j+sum_(s=1)^j
       (6j-6s+5)_(3s) v_(j-s)/(3s+1)!=j+1.             (D9)

For example v_0=1, v_1=-27/4, v_2=3645/8, v_3=-3287061/32.
These follow by finite rational substitutions in (D9). Section5 controls
the entire recurrence rather than extrapolate those finite values.

## 5. A rigorous factorial obstruction for arbitrary analytic input

For (D9) put w_j=(-1)^j v_j. Then w_0=1 and w_1=27/4. For j>=1 set

  a_(j,s)=(6j-6s+5)_(3s)/(3s+1)!, 1<=s<=j.

The recurrence is

 w_j=sum_(s=1)^j (-1)^(s+1)a_(j,s)w_(j-s)+(-1)^j(j+1). (D10)

We prove inductively, retaining every term, that

       6j^3 w_(j-1)<=w_j<=11j^3 w_(j-1), j>=1.         (D11)

The base is27/4. For j>=2, a_(j,1)=9j^3-j/4. To bound the entire
remainder, put k=j-s and group the3s numerator factors into s triples.
The q-th triple has center6k+3q+3, q=1,...,s. Its product is center^3
minus center, at most[6(k+q)]^3 because3q+3<=6q. Hence

  a_(j,s)<=216^s[j!/(j-s)!]^3/(3s+1)!.

The previously proved lower bounds for w_(j-1)/w_(j-s) yield, for s>=2,

 a_(j,s)w_(j-s)<=6j^3 w_(j-1)36^s/(3s+1)!.

The first term of sum_(s>=2)36^s/(3s+1)! is9/35, and each successive
ratio is at most36/(8*9*10)=1/20. Thus the sum is at most36/133;
six times that value is less than7/4. Also w_(j-1)>=6 and
(j+1)/j^3<=3/8, so (j+1)/(j^3w_(j-1))<=1/16. Even with the worst
sign on every remainder term, (D10) therefore gives

 w_j/(j^3w_(j-1))>=35/4-7/4-1/16=111/16>6,
 w_j/(j^3w_(j-1))<=9+7/4+1/16=173/16<11.

This proves positivity and both inequalities in (D11). Multiplication
gives the all-j bounds

             6^j(j!)^3<=(-1)^jv_j<=11^j(j!)^3.          (D12)

This proof uses no numerical asymptotic.

Now restore J=k^2+kappa^2(partial_theta^2+1/4), with k,kappa>0 fixed.
Choose tau>0 and an integer L large enough that

 J_ell=k^2+kappa^2/4-kappa^2ell^2<=-kappa^2ell^2/2
                                           for ell>=L.

This is a Fourier test of an operator, not a choice of physical modes.
Put

 a(theta)=sum_(ell>=L) exp(-tau ell)exp(iell theta),
 F(theta,x,y)=a(theta)P_4(x,y).

The input is holomorphic on every smaller closed theta strip, polynomial
in x,y, and zero on BOTH straight walls. The formal complement solution
U=(I+GJ)^(-1)F has smooth periodic coefficients. Its residual
R=(Delta+J)U-a C_2 has second-wall ray coefficient at degree6j+4

 r_j(theta)=(9/8)4^(-3j)v_j J^(3j+1)a(theta)/(6j+4)!.   (D13)

For ell>=L the sign of J_ell^(3j+1) is(-1)^(j+1), whereas that of
v_j is(-1)^j. Thus at theta=0 ALL Fourier summands in (D13) have the
same negative sign. Their absolute values add without cancellation.
For large j put p=6j+2 and ell_j=ceil(p/tau)>=L. Keeping this term gives

 |r_j(0)|>=(9/8)4^(-3j)w_j/(p+2)!
        *(kappa^2/2)^(3j+1)*(p/tau)^p exp(-p-tau).       (D14)

Since (p+2)!<=(p+2)^(p+2) and (p/(p+2))^p>=exp(-2), (D12) makes
the right side at least

                    c A^j(j!)^3/(j+1)^2               (D15)

for some fixed c,A>0. For example choose any positive A smaller than
6*4^(-3)*(kappa^2/2)^3*exp(-6)*tau^(-6), and reduce c to cover the
finite threshold. For EVERY rho>0, |r_j(0)|rho^(6j+4) fails to tend
to zero. The ordinary normal Taylor series of this residual therefore
diverges at theta=0 on every positive second-wall ray radius.

If U were a jointly holomorphic germ on any positive transverse
polydisc and positive theta strip, applying Delta+J, subtracting the
analytic a C_2, and restricting to this ray would produce a convergent
series for R. This contradicts (D15). Thus this chosen full constant
complement inverse does NOT send arbitrary analytic zero-wall input
to an analytic germ, even after shrinking to any positive radii.

This is NOT divergence of a normalized complete two-wall/PDE seed. P_4 a is
complementary input with an unfulfilled residual R, and is not a solution
of all Schur kernel equations. Membership in the full PDE's actual reachable forcing range has not
been shown. The example rejects only arbitrary-data
analytic elimination for this SPECIFIED projection G. A valid full
proof must use the coupled kernel equations, restrict to the genuine
correlated range, or choose and justify a different elimination.

The same counterexample applies at alpha=2pi/3. Reflection x->-x maps
the first pair of complete lines to the second pair, preserves Delta,J
and P_4, and sends H_d to -H_d for even d while fixing C_d. All degrees
used here are even. In the resonant G_d formula eta changes from-1 to+1, so its explicit
E_d and Q_d transform by exactly the same reflection; the zero H_d
complement is preserved. Thus the entire G recurrence is intertwined,
and the second-wall ray residue and its lower bound are identical.

## intuition
The specified zero-wall polynomial projection reintroduces resonant residuals. Its exact scalar recurrence grows like an exponential times (j!)^3; one-sign Fourier data turn that into divergence for an analytic input. This limits only this projected inverse, not actual complete seeds.
