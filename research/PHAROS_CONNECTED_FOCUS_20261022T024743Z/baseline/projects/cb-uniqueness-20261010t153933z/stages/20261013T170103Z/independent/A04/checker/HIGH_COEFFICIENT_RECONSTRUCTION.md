# Complete high-coefficient reconstruction in a finite differential ring

Checker sub42; advice only. No verifier acceptance is asserted.
All e_j below are Laurent coefficients at n=infinity, not Taylor coefficients
at n=0. The input is the COMPLETE accepted49bf recursion, including V5,
all wall compositions, Q0 through Q4, and the forced degree-two state.

## 1. An exact four-coefficient calculation

Let epsilon=1/n, l=ell0, and write V_j=n^j v_j(epsilon). Work in the
finite ring of differential expressions modulo epsilon^4. The derivative
does not act on epsilon. On a coefficient pair at offset q define

 T0(c,s)=(-u c-tau s, tau c-u s),
 T1,q(c,s)=(c'+(l-u)c-q tau s, s'+(l-u)s+q tau c).

Then T_n/n=T0+epsilon T1 EXACTLY. In particular T1 differentiates T0
when the square is formed; tau',u' and every derivative of every amplitude
are retained. Put tau'=-2l tau, which is the definition of l, not an extra
geometric assumption. The full scaled operator is

 Qtilde_a=Qhat_a/n^2
 =(a+1)Mr^a(T0+epsilon T1)^2
  +epsilon a(a+1)Mr^(a-1)Mb(T0+epsilon T1)
  +epsilon^2[(a+1)Kc Mr^a/4+a(a+1)Mr^(a-1)Me/4
       +5a(a-1)(a+1)Mr^(a-2)Mb^2/24+k^2 1_(a=0)].        (H1)

M,Mr,Mb,Me are precisely the accepted real frequency shifts. Zero numerical
prefactors are omitted before reading a negative exponent.

Here is the complete finite recurrence in this ring. For each particular
pair q<j,

 p_(j,q)=-sum_(a=0)^(j-2)
    epsilon^(a+1) [Qtilde_a v_(j-2-a)]_q
                   /[(j-q)(2+epsilon(j+q))].              (H2)

Expand the last inverse as
[2(j-q)]^-1 sum_(r=0)^3[-epsilon(j+q)/2]^r.
For the wall factor define the FINITE polynomial

 d_(j,q,h)(epsilon)=sum_(v=0)^h
  (-1)^(h-v) epsilon^(h-v) binom((j-q)/2,h-v)/v!
         *product_(r=0)^(v-1)[1+epsilon((j+q)/2-r)].       (H3)

This is exactly epsilon^h D_(j,q,h)(1/epsilon). The two normalized
wall sums at relative degree k are

 u_(i,k)=sum_(j<k,q,h=1..k-j)
  epsilon^(k-j-h) A_(i,k-j,h) d_(j,q,h)
      [cos(phi_i)c_(j,q)+sin(phi_i)s_(j,q)],              (H4)
 phi_1=h pi/2, phi_2=(q+h)pi/2.

Append the harmonic cosine -u_(1,j)-sum p^c and the accepted odd sine
-sin(j pi/2)[u_(2,j)+sum sin(q pi/2)p^s]. Set the relative-degree-four
sine to zero. The FULL normalized forced degree-two sine is

 v_(2,2)^s=-A-epsilon(A+I)+epsilon^2(2A-I-Vaux)
              +epsilon^3(-4A+2I+2Vaux-2J),              (H5)
 A=(a^2-e^2)/2, I=I0/w, J=IR/w.

The term -2J is retained. Equations (H1)–(H5), starting with v0=(0,1),
uniquely specify all offsets of v1,...,v5 through epsilon^3. No original
row or fifth-section wall response is removed.

To finish, write

 E_n/n^6 = u_(1,6)+u_(2,6)
  -sum_(a=0)^4 epsilon^(a+1) sum_(q=-4,0,4)
   [Qtilde_a v_(4-a)]^c_q/[d_q(1+epsilon(6+q)/2)],         (H6)
 d_(-4)=10, d_0=6, d_4=2.

Thus coefficients of epsilon^0,...,epsilon^3 in (H6) are exactly
e6,e5,e4,e3. These are polynomial identities in differential symbols;
no finite list of n values is involved.

Why truncation is valid: V_j=O(n^j), so an omitted term in that row is
O(n^(j-4)). A wall shift to relative degree k multiplies by at most
n^(k-j); it remains O(n^(k-4)). A Q_a followed by a particular inverse
increases n-degree by at most one, while relative degree rises by a+2.
It therefore improves rather than worsens the deficit. The final bulk
has the same one-power increase. No omitted term reaches n^3 in E_n.
In (H2),(H6), a>=3 has a visible factor epsilon^4 and cannot affect the
four retained coefficients. This is a degree proof for the FULL Q3,Q4,
not a physical omission. All their lower-degree effects remain in E_n.

## 2. Internal row checks and wall/bulk cancellation

For example v_(1,1)=(-a,-e). The complete degree-two check is

 v_(2,0)^c=-epsilon tau u/2,
 v_(2,0)^s=epsilon(tau^2-u^2)/4
   +epsilon^2(lu/2-tau^2/4-u^2/4+u'/4)
   +epsilon^3[-k^2/4-l^2/4-l'/4+tau^2/4-Kc/16],
 v_(2,2)^c=ae+epsilon(ae+v),
 v_(2,2)^s=(H5).

This explicitly checks the potential, l', the distinction between I and
its derivative, and the low-order normalization. At relative degree three,
the highest harmonic pair is
(a^3/6-ae^2/2, a^2e/2-e^3/6); at relative degree four its highest pair is
(-ae(a^2-e^2)/6,0). The other offsets begin at positive powers of epsilon
and are supplied by (H2), not set to zero.

Let W_j be the n^j coefficient of U_(1,6)+U_(2,6), and B_j the coefficient
of the complete projected bulk. Substitution in (H2)–(H6) gives

 W6=B6=0,
 W5=-ae(a^2-e^2)(u^2-tau^2)/12,
 B5= ae(a^2-e^2)(u^2-tau^2)/12.                         (H7)

In particular e5 vanishes only after combining walls and bulk. A highest-
wall-only calculation would give the wrong conclusion.

The same finite multiplication at degree four gives the sum

 W4+B4=-tau/6 [u(a^4-6a^2e^2+e^4)
                  +a^3a'-3aa'e^2-3a^2ee'+e^3e'].       (H8)

The separate wall and bulk columns contain I, l, u', v, x, y and mixed
terms. They cancel in the SUM. For a direct check, all separate columns
W6,B6,...,W3,B3 are preserved in the exposed certificate; the independent
(H1)–(H6) implementation reproduces every entry, not only their sum.
The script/output bound in COMPUTATION_INDEX.md preserve every intermediate
row as explicit differential polynomials. The check is an exact finite
identity, not numerical evidence of a general identity.

For the full degree-three sum, a compact grouping of the actual collected
polynomial is

 e3= -tau I[3a^2u+aa'-2e^2u-ee']
       +tau I'[-a^2+e^2/2]
       +(a^2/2)(d1-d2+B)+5e4
       +tau[(aev)'+4uaev].                              (H9)

This grouping is valid BEFORE imposing the primitive equation on I'.
It is useful because it separates cancellation of the symbolic Vaux and J
columns from the geometric forcing B; neither was made zero in the rows.
The complete B in (H9), with no unspecified remainder, is

 B=2(ag+ec)+(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2
   +tau(aa'-ee')-ae tau^2-a'e'-tau(a'y+e'x)
   -3tau u(ay+ex)-tau u(x^2-y^2)-tau^2xy/2
   +u^2[-2ae-ax+ey+v+xy/2]
   +u[-2(ae)'-a'x+e'y+v']+v tau^2.                     (H10)

One can check (H9) from the separate columns by the following exhaustive
geometric groups after isolating its I,I' terms and 5e4+tau(D+4u)(aev):

* d1,d2: a^2(d1-d2)/2;
* c,g: a^2(ag+ec);
* u^2: (a^2 u^2/2)[-2ae-ax+ey+v+xy/2];
* the remaining u times differentiated functions:
  (a^2 u/2)[-2(ae)'-a'x+e'y+v'];
* derivative terms with tau or no u:
  (a^2/2)[tau(aa'-ee')-a'e'-tau(a'y+e'x)];
* frame terms: -(a^2/2)[3tau u(ay+ex)+tau u(x^2-y^2)+tau^2xy/2];
* the remaining pure-wall terms:
  (a^2/2)[(-2ae+3v)(a^2+e^2)-tau u(a^2-e^2)/2-ae tau^2+v tau^2].

All k^2,l,l',u',x',y', second derivatives, Vaux and J terms not occurring
in these groups cancel between the complete wall and bulk columns.
The x',y' dependence in the first forcing is not dropped from the original
recursion; it simply does not survive this high coefficient. This provides
an explicit check of the complete B, instead of naming a wall-only forcing.

## 3. Periodic total derivatives, with both actual primitives intact

Put H=a^4-6a^2e^2+e^4. Equation (H8) is

 e4=-tau(H'+4uH)/24.

Equation (H9) is exactly

 e3=-tau[(I(a^2-e^2/2))'+4uI(a^2-e^2/2)]
      +tau I(aa'+u a^2)+(a^2/2)(d1-d2+B)
      +5e4+tau[(aev)'+4uaev].                           (H11)

Now, and only now, use the ACTUAL primitive definitions

 I0'=(w/tau)(d1-d2+B), IR'=(w/tau)R,
 I'= (d1-d2+B)/tau-2uI, J'=R/tau-2uJ,
 w'=2uw, rho2=w^2/tau.

The full R is the accepted expression, including Gminus/4 and every
curvature, mixed and potential term. It has not been replaced by zero;
its primitive J entered (H5) and its complete propagated response canceled
from the coefficients (H7)–(H11). J' can first affect higher deficits via
(H2), which also explains its absence here. Its periodicity still needs
the FULL accepted Knew=4 integral(w/tau)R=0.

Direct product differentiation gives

 rho2 e4=-(w^2 H)'/24,
 rho2 e3=[-w^2 I(a^2-e^2/2)+I0 w a^2/2
                         -5w^2 H/24+w^2 aev]'
         =[w^2(aev-A I-5H/24)]'.                         (H12)

For the only non-immediate combination in this differentiation,

 (I0 w a^2/2)'
 =w^2 I(aa'+u a^2)+(w^2 a^2/(2tau))(d1-d2+B).

On D0, psi(L)=0 makes w periodic; J5+Z=0 makes I0 periodic;
Knew=0 makes IR periodic. All geometric functions and their derivatives
are periodic, with tau nowhere zero. Both displayed primitives in (H12)
are therefore periodic and their complete s integrals vanish.
This is NOT pointwise vanishing of e4 or e3, and no sign is inferred.

Combined with (H7), these prove the requested e6=e5=0 and the FULL two
weighted total-derivative identities. The accompanying exact bounded
calculation is a transcription check of (H1)–(H12), not a premise replacing
these finite algebraic identities or a native correctness verdict.
