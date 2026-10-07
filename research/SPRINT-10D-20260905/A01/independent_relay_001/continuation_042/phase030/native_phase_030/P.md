# Complete proof of the scoped frequency mechanism and its actual countertest

## 1. Definitions and dependency boundary

All fields below are complex valued. The sphere measure is ordinary area measure on S^2, and <f,g>=integral f conjugate(g) is linear in its first argument. The normal nu of an obstacle points into its exterior. All parameter derivatives keep the obstacle and d fixed. The incident field at parameter lambda is exactly exp(i lambda x dot d), without a variable amplitude. Frequency variation is an auxiliary diagnostic, not a change to the final target.

The proof establishes its outgoing parameter foundations and both Green identities directly. Its finite arithmetic certificate is included verbatim below with its actual output. No old PASS, source hash, uninspected WEB assertion or replacement finite field is a premise. The primary monotonicity paper described in section8 is diagnostic background; its different boundary-data theorem is not applied to obstacle scattering.

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.

## 3. Both whole walls and the signed shell identity

Assume now the actual antecedent in(A). Rellich gives equality U_-=U_+ throughout G_+, since G_+ is connected and lies in G_-. Write their common exterior field as p+s. The inner U_- is smooth on a neighborhood of the outer boundary (the two compact boundaries are separated), and its trace there is zero. Thus its restriction U to Omega satisfies Helmholtz and zero Dirichlet trace on BOTH entire walls. No equality in a disconnected buried overlap is used; nesting identifies the actual exterior directly.

Let V_j=partial_lambda U_j|_k. In its fixed exterior
 (Delta+k^2)V_j=-2k U_j,
 V_j=0 on its WHOLE boundary.
Let v=V_--V_+ on G_+. It solves homogeneous Helmholtz there. It is outgoing: on a containing sphere the difference w_lambda=s_-(lambda)-s_+(lambda) satisfies partial_r w_lambda=T_lambda w_lambda. At lambda=k it is identically zero, so differentiation gives partial_r v=T_k v, with no extra T'_k term. This step is essential; differentiating an individual outgoing field at varying k would not by itself give a homogeneous outgoing solution. The far field of v is exactly A defined in(A).

On Omega, Green's second identity with V_- and conjugate(U) gives
 integral_Omega [V_- Delta conjugate(U)-conjugate(U) Delta V_-]
       =2k integral_Omega |U|^2
       =integral_boundaryOmega [V_- partial_n conjugate(U)-conjugate(U) partial_n V_-].
On the inner wall both V_- and U vanish; on the outer wall U vanishes. Its normal is nu_+, the outward normal of D_+. Hence
 B:=integral_Gamma+ V_- partial_nu+ conjugate(U)
       =2k integral_Omega |U|^2.                                      (1)
Since V_+=0 on Gamma+, V_- there equals v. The right side is strictly positive: Omega is a nonempty open set, and a zero U on an open part would force U_-=0 throughout G_-, contrary to its plane plus O(1/r) behavior. This argument also covers arbitrary allowed obstacle components.

The exterior Green identity between v and conjugate(U_+) on B_L minus closure(D_+) has inner normal -nu_+. Since U_+=0 on Gamma+, it gives
 B=-lim_{L->infinity} integral_S_L [partial_r v conjugate(U_+)-v partial_r conjugate(U_+)].       (2)
The plane contribution to the right hand sphere integral is exactly -4pi A(d). Indeed the outgoing representation on Gamma+ is
 A(d)=(1/4pi)integral_Gamma+ [v partial_nu exp(-ik d dot y)-exp(-ik d dot y)partial_nu v].
This normalization follows directly by Green representation with G_k=exp(ik|x-y|)/(4pi|x-y|), for which (Delta+k^2)G_k=-delta. The same Green identity with the entire plane transfers the negative of this boundary expression to S_L. Thus no uncertain stationary-phase sign is used.

The scattered contribution is 2ik integral A conjugate(F), because v=exp(ikL)A/L+O(L^-2) and conjugate(s)=exp(-ikL)conjugate(F)/L+O(L^-2), with the differentiated expansions justified in section2. Combining(1),(2) proves
 4pi A(d)-2ik integral A conjugate(F)=2k integral_Omega |U|^2>0.          (3)
The identity is complex; in particular its left side has zero imaginary part. All normal-derivative sources are retained through the boundary Green terms. We never extended the shell field as a source-free global field.

It follows that A!=0 in L2. Analyticity gives DeltaF(k+h)=h A+O(h^2) in L2, so for small nonzero h its norm is at least |h| ||A||/2. This establishes the exact first-order isolation and no stronger fixed-k uniqueness assertion.

## 4. The proposed scalar and the exact zero-set repair

Put DeltaF(lambda)=F_-(lambda)-F_+(lambda) and define R as in(B). At a full equality DeltaF(k)=0, differentiating R eliminates every derivative of lambda or F_+ multiplying DeltaF. Equation(3) then gives R'(k)>0. This motivated trying a scalar global crossing argument.

That argument needs R=0 to characterize physical equality, or some other justified way to distinguish its nonphysical zeros. Section6 gives ACTUAL original scattering fields refuting the characterization. They are not replacement matrices or prescribed residuals.

The full norm J=||DeltaF||^2 has exactly the required zero set by continuity of full far fields. At a hypothetical nested equality, its Taylor expansion is
 J(k+h)=h^2||A||^2+O(|h|^3).
Thus J'(k)=0 and J''(k)=2||A||^2>0. This executes the natural full-data repair: it gives a strict quadratic minimum instead of a signed scalar crossing. Neither an isolated zero with positive second derivative nor the energy identity says its minimum is positive. No original same-data pair has been constructed or excluded by that inference.

## 5. Genuine all-mode sphere scattering and infinite-tail bound

Use d=e_z temporarily. Legendre polynomials P_l have integral_S2 P_l P_m=4pi delta_lm/(2l+1). The exact plane expansion is
 exp(i kappa r mu)=sum_{l>=0} i^l(2l+1)j_l(kappa r)P_l(mu).
One derivation uses Rodrigues' formula for P_l and integrates by parts l times against exp(ix mu); its resulting power series is
 j_l(x)=x^l/(2l+1)!! sum_{n>=0} (-1)^n x^(2n)/[2^n n! product_{j=0}^{n-1}(2l+3+2j)].
Both series converge with all derivatives on compact real or complex sets by their factorial denominators. Rodrigues orthogonality and completeness of the Legendre polynomials identify this with the plane, not a finite angular density.

For a radius a>0 the exact outgoing scattered field is
 s_a(r,mu)=-sum_{l>=0} i^l(2l+1)[j_l(kappa a)/h_l(kappa a)] h_l(kappa r)P_l(mu), r>a.
It has zero TOTAL trace at r=a; the same factorial bounds as above and the finite h_l formula justify convergence on every compact r>a, with all derivatives, and the smooth boundary trace. Its far field is
 F_a(mu;kappa)=(i/kappa)sum_{l>=0}(2l+1)r_l(kappa a)P_l(mu),
 r_l(x)=j_l(x)/h_l(x).
Exterior uniqueness from section2 makes this the actual physical field. Put
 S_l(x)=1-2r_l(x)=-conjugate(h_l(x))/h_l(x), x>0,
using j_l=(h_l+conjugate(h_l))/2. In particular |S_l|=1. Substitution into the full scalar, using orthogonality and absolute convergence, gives exactly
 R(kappa)=(2pi/kappa)sum_{l>=0}(2l+1)Im[S_l(kappa a)conjugate(S_l(kappa b))].              (4)

Here is a complete positive-amplitude bound for the infinite tail. With L=l(l+1) and u=xh_l(x), u''+(1-L/x^2)u=0. The real quantity v=u conjugate(u) satisfies
 third_derivative(v)+4(1-L/x^2)v'+4L v/x^3=0.
This follows by differentiating v three times and substituting u'' and its conjugate. The finite outgoing formula shows v is a polynomial in x^-1 tending1 at infinity. Its coefficients of odd powers are zero: the coefficient of x^-2 in this differential equation first forces the x^-1 coefficient to zero, and the same recurrence forces all succeeding odd powers to zero. For v=sum_m c_m x^-2m, substitution gives
 c_0=1,
 c_(m+1)=[(2m+1)(L-m(m+1))/(2(m+1))] c_m.
Thus c_m>=0 for0<=m<=l and the recurrence terminates at l. Its highest coefficient is ((2l-1)!!)^2, either by multiplying this recurrence or taking the highest term of h_l. Therefore
 |h_l(x)| >= (2l-1)!! x^(-l-1).                         (5)
The j_l series gives
 |j_l(x)| <= x^l/(2l+1)!! exp[x^2/(2(2l+3))].            (6)
For x<=18 and l>=80 the exponential is less than e<3 (e<3 follows by summing its factorial series). Hence
 |r_l(x)| <=3 x^(2l+1)/[(2l+1)!!(2l-1)!!].
Using |S_a conjugate(S_b)-1|<=|S_a-1|+|S_b-1|, the tail of the sum in(4), for a=5,b=6,kappa<=3, is bounded by
 sum_{l>=80} 12*18^(2l+1)/[(2l-1)!!]^2
 <= {12*18^161/(159!!)^2}/[1-324/161^2] <10^-75.         (7)
The ratio bound is 324/(2l+1)^2, decreasing in l. The last strict rational inequality is checked by exact integer arithmetic in the included certificate. The same estimates prove continuity of the whole series on kappa in[5/2,3].

## 6. Exact actual scalar zeros and why the full fields never agree

For the finite head define the rational complex polynomial in 1/x
 Ptilde_l(x)=x exp(-ix)h_l(x).
Its recurrence is Ptilde_0=-i, Ptilde_1=-1-i/x,
 Ptilde_(l+1)=(2l+1)Ptilde_l/x-Ptilde_(l-1).
Consequently
 S_l(5kappa)conjugate(S_l(6kappa))
  =exp(2i kappa) * [conjugate(Ptilde_l(5kappa))Ptilde_l(6kappa)]
                    /[Ptilde_l(5kappa)conjugate(Ptilde_l(6kappa))].
For kappa=5/2 or3 every quotient is exactly rational complex and has modulus1; the certificate checks that too. Summing the quotients with weights2l+1 gives C=C_R+i C_I. The head imaginary part is C_R sin(2kappa)+C_I cos(2kappa).

The certificate uses the first80 sine and cosine Taylor terms. Their errors at positive arguments5 or6 are bounded by the absolute next terms, respectively theta^161/161! and theta^160/160!: the tails are alternating with decreasing terms starting there, so the elementary alternating-series remainder applies even though the initial low terms need not decrease. Multiplying by |C_R| and |C_I| and adding(7) bounds the FULL sum. All arithmetic for the midpoint and bounds is rational. The complete actual output yields
 29.424643 < Z(5/2) <29.424644,
 -6.849021 < Z(3) <-6.849020,
and in particular the coarse strict inequalities in the statement. The enclosing decimal endpoints are exact rational numbers with denominator10^6, not floating-point estimates.

The intermediate value theorem therefore gives a kappa_* in(5/2,3) with Z(kappa_*)=0. This is an exact existence assertion for the scalar zero, not a numerical root claimed to be a full far-field equality.

In fact two concentric balls of any distinct positive radii cannot have equal full plane far fields at any positive frequency. Equality would force equality of their l=0 and l=1 coefficients by Legendre orthogonality. In terms of x=kappa a and y=kappa b, the first forces S_0(x)=S_0(y), where S_0(x)=exp(-2ix). The second then forces
 (x-i)/(x+i)=(y-i)/(y+i),
because S_1(x)=-exp(-2ix)(x-i)/(x+i). Cross multiplication gives x=y, contrary to distinct radii. No finite-mode approximation is used: two necessary coefficients of FULL equality already contradict it. Thus the scalar zero above is a false positive for actual complete physical data.

The initial floating probe produced one NaN at a small argument by overflow in a long upward recurrence; it is preserved in probe.json and is NOT evidence. It merely suggested the two endpoints subsequently certified. The exact rational certificate, full tail proof, and coefficient contradiction are the carrying evidence.

## 7. Exact restoration of the fixed original k,d

Let s=kappa_*/k>0 and Oe_z=d, with O orthogonal. Carry the radius5 and6 fields at kappa_* to x=s O y by U_new(x)=U_old(O^T x/s). The incident term becomes exp(i kappa_* (O^T x/s)_z)=exp(ik x dot d), coefficient exactly1. The Laplacian factor s^-2 preserves the Helmholtz equation at k. The scattered asymptotic becomes
 s_old(O^T x/s)=s exp(ik|x|) F_old(O^T hat(x))/|x|+O(|x|^-2).
Thus F_new=s F_old composed with O^T, and connected exteriors, smooth one-sided boundaries, nesting and distinctness are preserved. The scalar transforms as
 R_new(k)=s R_old(kappa_*),
since k s=kappa_* and sphere measure is rotation invariant. It is zero while the full far fields remain different. No change to the originally fixed k,d or incident amplitude remains in this countertest.

## 8. Primary grounding and exact scope of use

The actual native theorem search returned Harrach--Pohjola--Salo, Monotonicity and local uniqueness for the Helmholtz equation, arXiv1709.08756, Analysis & PDE12(7)(2019),1741--1771, DOI10.2140/apde.2019.12.1741. The downloaded version is v3, where the relevant result is Lemma3.7 (the search used the older label Lemma13). Its surrounding definitions and its COMPLETE bilinear-form proof were read.

Its exact claim: on a bounded Lipschitz domain X, for real q_1,q_2 in L-infinity, nonzero, at a common nonresonant frequency k, let u_j solve (Delta+k^2 q_j)u_j=0 with prescribed real Neumann datum g on an open boundary subset Sigma and zero Neumann datum elsewhere. Write Lambda(q)g=u|Sigma. Then
 integral_Sigma g[Lambda(q_2)-Lambda(q_1)]g
  +integral_X k^2(q_1-q_2)|u_1|^2
 =integral_X[|grad(u_2-u_1)|^2-k^2 q_2|u_2-u_1|^2].
Its proof expands B_q(u,v)=integral(grad u dot grad v-k^2 q uv), uses B_q(u,v)=integral_Sigma g v for the two solutions, and cancels the mixed term. The statement is reproduced here to clarify why it is NOT a positive form for every load. The paper's later monotonicity conclusion removes a finite-dimensional negative spectral space and uses freely variable Neumann data/localized potentials. These hypotheses do not grant positivity or zero identification for this problem's one fixed plane and outgoing exterior. No such theorem is imported as a carrying obstacle claim. Sections2--7 give the needed actual-field argument independently.

The public web search tool returned a genuine401 token_revoked error, saved in WEB_ERR.json. The primary document identified by native theorem search was obtained by the ordinary permitted unauthenticated public-paper download, without changing credentials, accounts, model, services or paid APIs. The other native search hits concern phaseless data with extra sources; none is a premise.

## 9. First failed implication, repair, and remaining original obligation

The first proposed global implication was: a scalar with positive derivative at every full nested equality could count precisely those physical zeros and prohibit their occurrence or continuation return. Its missing identification R=0 iff DeltaF=0 is FALSE for the actual ball fields proved above. This is not a claim that scalar signs can never help another argument; the particular direct counting inference fails.

The executed repair J=||DeltaF||^2 restores exactly the physical zero set, but every hypothetical nested equality becomes a positive-curvature minimum. The unsupported next line would be that this minimum cannot be zero. No current calculation proves that line. There is no actual counterpair, no global geometry or component estimate, and no approaching endpoint sequence. No original-class uniqueness/counterpair increment is claimed.

This new test uses the complete second wall, the full fixed-plane outgoing source, actual frequency derivatives and actual infinite-field countertests. It does not repeat the small-screen energy exclusion or the earlier finite-source no-wall tests. It also does not replace the original goal by first-frequency-jet data. Earlier physical local families and the phase028 conditional endpoint remain preserved, with their actual sequence/inner-collar bounds still missing. The full original alternative remains ACTIVE / UNRESOLVED.

## 10. Complete exact computation and reproducibility

Run cert.py with the installed interpreter; it uses only Python standard-library Fraction, factorial, pathlib and json. It recomputes both head enclosures and the rational infinite-tail majorant, writes cert.json and exits nonzero if any asserted bound fails. It creates no approximate physical field. The code and actual output follow in full.

```python
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
def add(z,w):return (z[0]+w[0],z[1]+w[1])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def cj(z):return (z[0],-z[1])
def sc(z,t):return (z[0]*t,z[1]*t)
def div(z,w):return sc(mul(z,cj(w)),1/(w[0]**2+w[1]**2))
def polys(x,n):
 a=[(Q(0),Q(-1)),(Q(-1),-1/x)]
 for l in range(1,n-1):a.append(add(sc(a[-1],Q(2*l+1)/x),sc(a[-2],Q(-1))))
 return a[:n]
def trig(t,n=80):
 sn=sum((-1)**j*t**(2*j+1)/factorial(2*j+1) for j in range(n))
 cs=sum((-1)**j*t**(2*j)/factorial(2*j) for j in range(n))
 return sn,cs,t**(2*n+1)/factorial(2*n+1),t**(2*n)/factorial(2*n)
def enclosure(k,n=80):
 a,b=polys(5*k,n),polys(6*k,n)
 c=(Q(0),Q(0))
 for l,(v,w) in enumerate(zip(a,b)):
  z=div(mul(cj(v),w),mul(v,cj(w)))
  assert z[0]**2+z[1]**2==1
  c=add(c,sc(z,Q(2*l+1)))
 sn,cs,es,ec=trig(2*k)
 mid=c[0]*sn+c[1]*cs
 err=abs(c[0])*es+abs(c[1])*ec
 df=1
 for j in range(1,2*n,2):df*=j
 ratio=Q(18**2,(2*n+1)**2)
 tail=Q(12*18**(2*n+1),df**2)/(1-ratio)
 assert Q(18**2,2*(2*n+3))<1
 assert ratio<1
 assert tail<Q(1,10**75)
 lo,hi=mid-err-tail,mid+err+tail
 scale=10**6
 fl=lambda x:x.numerator//x.denominator
 out={'kappa':str(k),'radii':[5,6],'head_l':'0..79','full_sum_lower_scaled_1e6':fl(lo*scale),'full_sum_upper_scaled_1e6':-fl(-hi*scale),'tail_less_than':'1e-75','trig_terms':80,'all_rational_checks':True}
 if k==Q(5,2):assert Q(29)<lo<hi<Q(30);out['exact_coarse_interval']=[29,30]
 if k==Q(3):assert Q(-7)<lo<hi<Q(-6);out['exact_coarse_interval']=[-7,-6]
 return out
out={'scope':'Exact rational enclosures of the FULL actual ball scalar sum; finite head plus analytic infinite tail, not far-field equality','results':[enclosure(Q(5,2)),enclosure(Q(3))]}
(p/'cert.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out))

```

Actual output:
```json
{
  "scope": "Exact rational enclosures of the FULL actual ball scalar sum; finite head plus analytic infinite tail, not far-field equality",
  "results": [
    {
      "kappa": "5/2",
      "radii": [
        5,
        6
      ],
      "head_l": "0..79",
      "full_sum_lower_scaled_1e6": 29424643,
      "full_sum_upper_scaled_1e6": 29424644,
      "tail_less_than": "1e-75",
      "trig_terms": 80,
      "all_rational_checks": true,
      "exact_coarse_interval": [
        29,
        30
      ]
    },
    {
      "kappa": "3",
      "radii": [
        5,
        6
      ],
      "head_l": "0..79",
      "full_sum_lower_scaled_1e6": -6849021,
      "full_sum_upper_scaled_1e6": -6849020,
      "tail_less_than": "1e-75",
      "trig_terms": 80,
      "all_rational_checks": true,
      "exact_coarse_interval": [
        -7,
        -6
      ]
    }
  ]
}
```

# Final complete scoped statement

# Actual nested-pair frequency identity and failure of its scalar global test

Fix k>0,d in S^2 and the original coefficient-one plane exp(ik x dot d). Use far-field normalization s(r omega)=exp(ikr)F(omega)/r+O(r^-2). The original admissible class consists of bounded open one-sided C-infinity obstacles with connected exteriors; components are allowed.

(A) Let D_- and D_+ be two FIXED such obstacles with closure(D_-) compactly contained in D_+, and suppose their full far fields for this SAME plane at k agree. Let U be the actual inner total field on Omega=D_+ minus closure(D_-), and F the common far field. For lambda near k let F_j(lambda) be the actual far field for the fixed obstacle D_j and coefficient-one exp(i lambda x dot d). Then these maps are real analytic, and
 A=partial_lambda(F_-(lambda)-F_+(lambda))|_k
 satisfies the EXACT identity
 4pi A(d)-2ik integral_{S^2} A(omega) conjugate(F(omega)) d omega
       = 2k integral_Omega |U|^2 dx >0.
In particular A is not zero. Equality of full far fields for these fixed nested obstacles is isolated to first order in frequency. This is a conditional necessary property of an original pair, not an exclusion at the original fixed frequency.

(B) For any two fixed admissible obstacles define the real scalar
 R(lambda)=Re[4pi (F_--F_+)(d;lambda)
       -2i lambda integral (F_--F_+)(omega;lambda) conjugate(F_+(omega;lambda))].
At a nested full-data equality, R'(k)=2k integral_Omega |U|^2>0. Nevertheless R=0 is NOT equivalent to equality of the full complex far fields, even for actual nested analytic strictly convex balls with the original coefficient-one plane and complete outgoing expansions.

Precisely, for radii5 and6 and auxiliary frequency kappa, put S_l(x)=-conjugate(h_l^(1)(x))/h_l^(1)(x). The FULL convergent series Z(kappa)=sum_{l>=0}(2l+1)Im[S_l(5kappa)conjugate(S_l(6kappa))] satisfies
 29<Z(5/2)<30, and -7<Z(3)<-6,
with R(kappa)=(2pi/kappa)Z(kappa). Thus some kappa_* in(5/2,3) gives R=0, while the full far fields of the two balls differ at EVERY positive frequency. The signs are certified by exact rational arithmetic and a proved infinite tail less than10^-75; no finite-mode equality is asserted.

For the SAME originally fixed k,d, rescale these balls by kappa_*/k and rotate e_z to d. They remain distinct original-admissible obstacles, satisfy this scalar equation exactly, and have DIFFERENT full complex far fields. They are a physical counterexample only to the proposed scalar criterion, not to original uniqueness.

(C) The exact repair J(lambda)=||F_-(lambda)-F_+(lambda)||^2_{L2(S^2)} has zero set precisely the full-data equality set. At any hypothetical nested equality,
 J(k)=J'(k)=0, J''(k)=2||A||^2>0.
It supplies a strict quadratic minimum, not a signed crossing or a contradiction. No sign condition at scalar zeros, no global degree, no endpoint sequence or retained geometry is inferred.

Scope: this complete object tests a new full-wall frequency mechanism and its actual-field scalar reduction. It does NOT prove full original uniqueness, construct a same-data pair, or replace the fixed-frequency problem by multi-frequency measurements. Small-screen results, auxiliary local families, old verdicts and WEB claims are not premises. No original physical gap is claimed closed.

Sections2--3 prove(A), sections4--7 prove(B)--(C), with the complete infinite tail and exact restoration of the original normalization.
