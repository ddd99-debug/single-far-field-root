# Two consecutive residual blocks with the complete inherited state
Root mathematical synthesis of supplement86c5e018, 2026-10-11.
STATUS: UNVERIFIED exposed derivation; no native submission or acceptance.
Scope: exact circular fourth/fifth-wall model, q in3N, q>=3. This finite
algebra does not require the strict-cone or infinite-family hypothesis.
It does not prove analytic convergence, a general-X relation or uniqueness.
Source: accepted9186596065d1c965 full proof1--3 and c3b12ad171482057 proof1--2
reopened completely; user packet X_AUDIT5.1--5.4 read as a candidate.

## 1. An explicit finite extractor for ALL older states
Use J=k^2+L, L=kappa^2(partial_theta^2+1/4), f_i=a_i t^4+g_i(theta)t^5,
g_1=0,g_2=g, v_i,w_i as in9186. Negative degree coefficients are zero.
For a homogeneous coefficient list Z, define the FULL wall source
 b_(i,d)[Z]=-
 sum_(p>=1,0<=u<=p, j=d-3p-u>=0)
 binom(p,u)/p! a_i^(p-u) g_i^u (partial_(w_i)^p Z_j)(v_i).       (1)
Terms with p>j vanish. All sums are finite. This is the exact coefficient
of t^d after Taylor expansion at tv_i; it includes repeated displacements,
all mixed quartic/fifth terms and their actual lower coefficients.
Multiplication by g_i is performed after the transverse derivative.

Put
 F_d[Z]=-J Z_(d-2)-
       sum_(h>=1,h<=d-2)(h+1)kappa^h X^h L Z_(d-2-h),          (2)
 P_d=I_d F_d, c_d=b_(1,d)-P_d(v_1),
 I_d(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)].
For a nonresonant d use
 Z_d=P_d+c_d C_d+
       [b_(2,d)-P_d(v_2)-c_d cos(d alpha)]H_d/sin(d alpha).     (3)
At resonant d use Z_d=P_d+c_d C_d+A_d H_d and RETAIN the residual
 E_d[Z]=b_(2,d)-cos(d alpha)b_(1,d)
                        -P_d(v_2)+cos(d alpha)P_d(v_1).       (4)
This continuation solves the full PDE and first wall even when E_d!=0;
it never projects the PDE forcing onto a reduced range. This is a different
operation from the G whose arbitrary-input analytic inverse failed inf86.

Fix an ACTUAL compatible lower list Z_j=V_j for j<q. Define bar(V)_j there
to be V_j, and continue by (1)--(4) through q+4 with the two free amplitudes
at q and q+3 set to zero. In particular bar(V)_q is W_q, not zero.
bar(V)_(q+1),bar(V)_(q+2),bar(V)_(q+3),bar(V)_(q+4) are explicitly
computed from the entire older list by those finite formulas. Retain
the possibly nonzero residual at q+3; nonresonant equations remain exact.

Define
 R_q^0=E_(q+3)[bar(V)],       C_q^old=E_(q+6)[bar(V)],            (5)
where q+6 extraction requires only bar(V) through q+4, never q+5.
More explicitly C_q^old is the following known functional of the full list:
 b_(2,q+6)[bar(V)]-sigma_q b_(1,q+6)[bar(V)]
 + D_(q+6)(J bar(V)_(q+4)
      +sum_(h=1)^(q+4)(h+1)kappa^h X^h L bar(V)_(q+4-h)),     (6)
where D_d(F)=(I_dF)(v_2)-cos(d alpha)(I_dF)(v_1),
and sigma_q=cos(q alpha)=cos((q+6)alpha).
Together (1)--(3) and (6) are an explicit finite elimination algorithm
with no unspecified forcing: both radial exponents, every old harmonic
coefficient, the full curvature sum and every wall composition are present.
They are not a bound or a claim that C_q^old vanishes.

## 2. Check the off-compatibility clean response before adding it
By linearity, the change when A_q=F is switched on is the clean response
with all lower coefficients zero. It is legal to compute that response
WITHOUT imposing T_qF=0, because (1)--(4) retain the residual.

Write U_q=(q+1)(q+2), Q_q=(q+4)(q+5),
lambda_q=-kappa^2 b U_q, T_q=L-lambda_q,
K_q=sigma_q kappa zeta q/[8 U_q].
At the first four affected orders the changes are
 delta V_q=F H_q, delta V_(q+1)=0,
 delta V_(q+2)=-JF (X^2+Y^2)H_q/[4(q+1)],
 delta W_(q+3)=-kappa LF[
   (X^2+Y^2)H_(q+1)/4(q+2)+(X^2+Y^2)^2 H_(q-1)/8(q+1)]
                  -q a_1 F C_(q+3).                         (7)
The changed q+3 residual is exactly K_q T_qF, retained throughout.
At q+4 the change is Q_(4,q)(L)F-qgF H_(q+4)/(eta zeta), where
 Q_(4,q)(L)F=
 J^2F (X^2+Y^2)^2H_q/[32(q+1)(q+2)]
 -3kappa^2 LF[
  (X^2+Y^2)H_(q+2)/16(q+3)
 +(X^2+Y^2)^2H_q/16(q+2)
 +(X^2+Y^2)^3H_(q-2)/48(q+1)]
 -kappa^2 q LF H_(q+4)/[8(q+1)(q+3)].                         (8)
Both ray values of the Q part vanish by sine identities; no leading
eigenvalue equation is used. The value at q+5 cannot enter q+6.

For an explicit direct check of the background at q+6, the coefficients
of the four H-offset sources before transverse inversion are the following
COMMUTING polynomials in L (J=k^2+L):
 u_2=3kappa^2 LJ/[16(q+3)]+kappa^2 L^2/[4(q+2)]
               +3kappa^2 LJ/[16(q+1)]-5kappa^4 L/4,
 u_-2=kappa^2 LJ/[4(q+1)]+kappa^2 L^2/[8(q+1)]-5kappa^4 L/4,
 u_4=kappa^2 q LJ/[8(q+1)(q+3)]-5kappa^4 L/16,
 u_-4=-5kappa^4 L/16.                                       (9)
They result by inserting (7)--(8) into
 -J delta V_(q+4)-2kappa XL delta W_(q+3)
 -3kappa^2 X^2 L delta V_(q+2)-5kappa^4 X^4 L delta V_q.
The radial H_q term containing J^3 has zero ray difference.
The remaining difference divided by sigma_q eta zeta is
 Z=-u_2/[8(q+4)]+u_-2/[16(q+2)]
                     +u_4/[4(q+5)]-u_-4/[20(q+1)]
 =kappa^2 q L[-6k^2+2kappa^2(q^2+6q-7)-3L(q+7)]
                                                /[128 U_q Q_q]. (10)
At q=3 the last term is the ENTIRE polynomial R^8H_-1=-R^6H_1
and its inverse denominator80. It is retained, not discarded.

The C-offset contribution to that ray difference is
 -3 sigma_q kappa q a_1(3q+13)LF/[16 Q_q].
The required boundary difference gives
 -sigma_q kappa q(3q+5)(a_1+eta a_2/2)LF/[8 U_q].
With the minus sign between required and particular values this gives
the exact polynomial
 R_q(xi)=
 -kappa q(3q+5)(a_1+eta a_2/2)xi/[8 U_q]
 -eta zeta kappa^2 q xi[-6k^2+2kappa^2(q^2+6q-7)-3xi(q+7)]
                                                   /[128 U_q Q_q]
 +3kappa q a_1(3q+13)xi/[16 Q_q].                         (11)
Here the exact model has d_i=0; if the optional diagnostic seventh constants
are retained, add -q(d_2-d_1). This is NOT a change in the model used below.

The fifth-wall residual is, including its full order,
 q sigma_q [gJF/(q+1)-J(gF)/(q+5)]/4.                    (12)
This establishes the clean row by direct recursion, not merely replacing
an already-specialized lambda by L. Let R_q(xi)=r_2xi^2+r_1xi+r_0,
 c_q=2q(q+4)/[kappa eta zeta(q+3)],
 f_q=-8Q_q R_q(lambda_q)/[eta kappa zeta(q+3)],
 Hcal_q=f_q I+c_q([L,g]-4(k^2+lambda_q)g/(q+1)),
 Scal_q=-8Q_q[r_2(L+lambda_q)+r_1]/[eta kappa zeta(q+3)]
                                               -4c_q g/(q+1).
Polynomial division and (12) give the q+6 clean residual
 -K_(q+3)(Hcal_q+Scal_q T_q)F.                            (13)
The B=A_(q+3) variation separately gives K_(q+3)T_(q+3)B.
No division by any actual Fourier multiplier was used.

## 3. The TWO complete blocks and the cancellation
Add the clean variations to the complete background list in section1.
The actual compatible coefficient list satisfies exactly
 K_q T_q A_q+R_q^0=0,
 K_(q+3)[T_(q+3)A_(q+3)
                 -(Hcal_q+Scal_q T_q)A_q]+C_q^old=0.       (14)
Thus the full normalized elimination, with K~1/q kept, is
 T_q A_q=-R_q^0/K_q,
 T_(q+3)A_(q+3)=Hcal_q A_q
                  -Scal_q R_q^0/K_q-C_q^old/K_(q+3).      (15)
These identities contain every actual lower state through (1)--(6).
Neither R_q^0 nor C_q^old has been independently prescribed.

Set Atilde_(q+3)=A_(q+3)-Scal_q A_q and
 Delta_q=6kappa^2 b(q+3)=T_(q+3)-T_q.
Because
 T_(q+3)Scal_q=Scal_q T_q+[L,Scal_q]+Delta_q Scal_q,
the COMPLETE term -Scal_q R_q^0/K_q cancels exactly, giving
 T_(q+3)Atilde_(q+3)=
 [Hcal_q-[L,Scal_q]-Delta_q Scal_q]A_q
                                    -C_q^old/K_(q+3).    (16)
This pays an actual residual cancellation, including all older forcing in
R_q^0. It leaves the explicit older-state functional (6), not zero.
No assertion is made that its high derivatives disappear by this algebra.
So (16) reduces the angular order on the NEW amplitude A_q only;
it is not a second-order bound on the whole inherited state.

## 4. First surviving principal term and actual reconstruction
Write the background coefficient given by (11) as
 Scal_q=-a_q L+s_q I-gamma_q g,
 a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
 gamma_q=4c_q/(q+1),
 s_q=3a_1 q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
 -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                  /[8(q+3)(q+1)(q+2)].
Then the new-amplitude operator in (16) is explicitly
 Pcal_q=a_q Delta_q L+(f_q-Delta_q s_q)I
       +(c_q+gamma_q)[L,g]
       +gamma_q[Delta_q-(k^2+lambda_q)]g.                 (17)
Here [L,g]=kappa^2(g''+2g'partial_theta), and the first remaining
second-derivative coefficient is NONZERO for b>0:
 a_q Delta_q kappa^2
       =9kappa^5 b q(q+7)/[8(q+1)(q+2)]
       ->9kappa^5 b/8.                                  (18)
Thus there is still order-two angular forcing, of size O(q^2) on
frequencies |ell|~q, as well as C_q^old/K_(q+3).
The latter division multiplies by a coefficient of order q;
no bound uniform in cutoff follows from the row identities.

Actual reconstruction is
 A_(q+3)=Atilde_(q+3)+Scal_q A_q.                         (19)
Its leading multiplier -a_q L is O(q) when |ell|~q. For a trigonometric
A supported in |ell|<=M, its Fourier l1 norm obeys explicitly
 ||Scal_q A||_0 <=
 [|a_q|kappa^2(M^2+1/4)+|s_q|+|gamma_q| ||g||_0] ||A||_0. (20)
This is O(q) for M<=Cq with fixed geometry. It is NOT uniform in q.
A fixed angular strip loss h>0 instead costs at most a constant times
|a_q|kappa^2(h^-2+1)+|s_q|+|gamma_q| ||g||_tau, but repeated losses
still need a summable scheme and estimates for the full older functional.

For the actual polynomial reconstruction, (7)--(8), all bar(V) terms,
and the two free coefficients must also be restored. Formula (19) alone
does not reconstruct V or a physical slice. Any all-order induction must
bound (6) on the correlated true older list while controlling those
reconstruction maps with constants independent of truncation.

## 5. Exact remaining task
(16)--(18) are a finite two-block result, not the final estimate requested
for arbitrary degrees. They display a canceled former compatibility term
and a nonzero next principal operator. The first missing bound is on
C_q^old of (6), evaluated on the actual earlier compatible state, together
with reconstruction (19)--(20). Treating bar(V) as unrelated prescribed
loads would lose the earlier constraints and repeat the failed method.
The native X author should check these signs/conventions and expand the
first noncanceling part of (6) against its own correlated-state choice.
No new seed construction, physical counterpair or assumption on general X.
