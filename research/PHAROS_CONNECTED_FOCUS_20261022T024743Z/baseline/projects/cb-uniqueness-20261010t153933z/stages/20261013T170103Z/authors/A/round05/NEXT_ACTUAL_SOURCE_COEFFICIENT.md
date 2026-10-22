# The next actual-source coefficient and the term missed by period substitution

PHAROS, Stage11 A05 continuation. AUTHOR_UNVERIFIED; no second native call.
This is a continuation of one actual two-column comparison, with accepted
inputs 49bf9327e2f93d1d, ca96da6a801f83a9 and edce6d1507222d53. None of the
new statements here is used as a fact-graph premise. The complete definitions
of the two actual normalized columns, z_j,y_j and their constants are as in
PZERO_ACTUAL_COLUMN_COMPARISON.md and are restated where needed below.

## 1. A full finite prescription for the actual coefficient

Retain the actual original pair with equal complete FF4 far fields, its
exposed orthogonal nowhere-zero-twist D0 loop, and P=0. After one constant
unit phase rotation write the two real fields as alpha times a normalized
origin-n column and beta times a normalized origin-m column, where
2<=n<m are even, alpha>0 and beta is real and nonzero. Put N=n+m and
Delta=m-n. This note always keeps those SAME actual columns.

For j=n,m let W^[j] be its real-gauged transverse Taylor polynomial through
degree j+5. It is given by the COMPLETE accepted49bf recursion with its
actual constants C_j, the entire forced coefficient z_j at j+2, the entire
actual y_j at j+4, and all odd and nonharmonic descendants. In particular
the contribution of y_j through the last retained degree is

 y_j H_(j+4)-(j+4)y_j[a C_(j+5)+e H_(j+5)].                (1.1)

Here H_r=Im(X+iY)^r, C_r=Re(X+iY)^r, a=f1,2 and e=f2,2. Equation (1.1)
includes the complete next response to this coefficient. It does not
replace the rest of W^[j].

The exact original wall parametrizations are

 r1(s,t)=gamma(s)+t e1(s)+f1(s,t)e2(s),
 r2(s,t)=gamma(s)-f2(s,t)e1(s)+t e2(s).

Set h=1-xX-yY, D=partial_s+tau Y partial_X-tau X partial_Y,

 h1=1-xt-yf1,     lambda1=-f1_s-tau(t+f1 f1_t),
 h2=1+xf2-yt,     lambda2= f2_s+tau(t+f2 f2_t),
 N_i=sqrt(1+f_i,t^2+lambda_i^2/h_i^2).

The material-outward normals and surface measures, with no truncation, are

 nu1=(-f1_t e1+e2+(lambda1/h1)T)/N1,
 nu2=(e1+f2_t e2+(lambda2/h2)T)/N2,
 dS_i=h_i N_i ds dt.                                      (1.2)

Directly differentiating the real gauge on the zero wall gives the source
jets needed here:

 q1^[j]=(h1^(-1/2)/N1)[-f1_t partial_X W^[j]
                +partial_Y W^[j]+lambda1 h1^(-2)D W^[j]]_(t,f1),
 q2^[j]=(h2^(-1/2)/N2)[partial_X W^[j]
                +f2_t partial_Y W^[j]+lambda2 h2^(-2)D W^[j]]_(-f2,t).
                                                               (1.3)

These expressions agree with the actual normalized source through t^(j+4).
The error in the wall trace of the truncated W starts at degree j+6;
the derivative of the gauge multiplying that error cannot reach the orders
being extracted. Sections above j+5 start their normal derivative at j+5,
so they also cannot enter the coefficient below.

Let g_i,ab=partial_a r_i dot partial_b r_i for a,b in {s,t}, and let
g_i^ab be its inverse. Put delta_i=d dot nu_i, with the original fixed d.
The entire coefficient of epsilon^(N+3) in the source integral over the
SIGNED own-wall collar |t|<epsilon is the following explicit finite object:

 (2 alpha beta/(N+3)) integral_0^L [t^(N+2)]
  delta_i h_i N_i sum_(a,b in {s,t}) g_i^ab(d dot partial_a r_i)
    (q_i^[n] partial_b q_i^[m]-q_i^[m] partial_b q_i^[n]) ds. (1.4)

This includes BOTH full source jets, exact metric, actual graph shifts,
all lower-state forcing and both actual homogeneous constants. It is not
an unnamed error term. Coefficient extraction is from the printed finite
recursion and (1.2)--(1.3), so every original wall coefficient that can
contribute is retained. To check the cutoff, the smallest t-current
degree is N-3; reaching N+2 permits at most five extra powers, which is
exactly what (1.3) supplies. The s-current starts one degree higher.

## 2. A universal two-harmonic subexpression inside that FULL coefficient

Let p,q be positive even integers and f,g any REAL smooth amplitude
functions occurring in two of the retained harmonic pieces. Put S=p+q,
D_T=d dot T, D_1=d dot e1, D_2=d dot e2, and sigma_p=(-1)^(p/2).
The harmonic f H_p and its complete odd response have source jets

 q1[p,f]=p f t^(p-1)(1+[x/2-(p+1)e]t)+O(t^(p+1)),
 q2[p,f]=-p sigma_p f t^(p-1)(1+[y/2+(p+1)a]t)+O(t^(p+1)). (2.1)

This statement needs no homogeneous equation for f; (1.1) and the exact
normal formula (1.3) prove it by differentiation. Define

 K1(S)=-(S+3)e D_1D_2+2a(D_2^2-D_1^2)-tau D_TD_1,
 K2(S)= (S+3)a D_1D_2+2e(D_2^2-D_1^2)+tau D_TD_2,
 Dnu_1=D_2, Dnu_2=D_1,
 sigma_1(p,q)=1, sigma_2(p,q)=sigma_p sigma_q.

The contribution of this pair of harmonic pieces and their odd responses
to the first even source-integrand coefficient t^(S-2) is

 B_i(p,f;q,g)=p q sigma_i(p,q) integral_0^L
    [(q-p) f g K_i(S)+D_T Dnu_i(f g'-g f')] ds.           (2.2)

Its signed-collar integral is 2 epsilon^(S-1)B_i/(S-1).
For a direct check, the t-Wronskian coefficient is

 p q f g [(q-p)t^(S-3)
  +{(q-p)(b_p+b_q)+(b_q-b_p)}t^(S-2)],

where b_p=x/2-(p+1)e on wall1 and b_p=y/2+(p+1)a on wall2.
The s-Wronskian is p q(f g'-g f')t^(S-2). Multiplying by the COMPLETE
first metric/normal corrections in (1.2) cancels the x or y term and
gives exactly (2.2). This derivation retains the derivative of f and g.

## 3. The next-state forcing does not disappear in the physical source

For the actual first profiles h_j, h_j'/h_j=ell0-(j+1)u, u=delta/tau.
Put

 L_i(S)=K_i(S)-u D_T Dnu_i.

The part of the FULL coefficient (1.4) that is linear in either actual
y-state is, before multiplication by 2 alpha beta/(N+3),

 B_i(n+4,y_n;m,h_m)+B_i(n,h_n;m+4,y_m).                   (3.1)

There are no quadratic y terms at this order. Each has S=N+4 and
sigma_1=1, sigma_2=sigma_n sigma_m. Accepted49bf gives the exact equations

 (y_j/h_(j+4))'=-(j+5)/(j+4) rho2 E_j(C_j),
 rho2=w^2/tau.                                           (3.2)

Here E_j(C_j) is the COMPLETE local residual with the ACTUAL C_j, not its
period or the representative used for extracting the pole. Substituting
(3.2) into (3.1), with every term retained, gives sigma_i times

 integral [(n+4)m(Delta-4)y_n h_m
               +n(m+4)(Delta+4)h_n y_m] L_i(N+4)

 + integral (h_n h_m/tau) D_T Dnu_i
             [m(n+5)E_n(C_n)-n(m+5)E_m(C_m)].             (3.3)

The notation sigma_i in (3.3) means 1 for wall1 and sigma_n sigma_m for
wall2. The simplification in its second line uses the exact equality

 rho2 h_(n+4)h_m=rho2 h_n h_(m+4)=h_n h_m/tau.

For example
y_n h_m'-h_m y_n'=-(Delta-4)u y_n h_m
+(n+5)/(n+4)rho2 h_(n+4)h_m E_n(C_n),
which checks both the plus sign and factor in that line.

The second integral in (3.3) is the first explicit physical term missed
if one substitutes F(n)=F(m)=0 into the local source. Its weights are
(h_n h_m/tau)D_T Dnu_i, not constant multiples of rho2; the actual full
constant responses are retained in E_n(C_n),E_m(C_m). The accepted zero
periods do not state that these local functions vanish. Replacing this
line by zero would delete actual transported forcing. No claim of its
nonvanishing on every actual pair is needed to identify this unpaid step.

## 4. The primitive skew term is also weighted in the physical source

The piece bilinear in the two actual z-states, at the SAME order, is

 B_i(n+2,z_n;m+2,z_m).                                   (4.1)

Put kappa_j=j(j+3)/(j+2), c_j=2/((j+1)(j+3)), and

 t_j=-I0-c_j IR,
 b_j=C_j/kappa_j-j DeltaLambda-DeltaV/(j+3),
 r_j=t_j+b_j,       z_j=kappa_j h_(j+2) r_j.

These are identities for the same actual states, with all actual
constants C_j. The accepted explicit z formula supplies them. Then (4.1)
equals

 (n+2)(m+2) kappa_n kappa_m sigma_i integral
  (h_n h_m/w^2)[Delta r_n r_m L_i(N+4)
                   +D_T Dnu_i(r_n r_m'-r_m r_n')].        (4.2)

Thus even the term t_n t_m'-t_m t_n' enters the original source with
the nonconstant physical weight (h_n h_m/w^2)D_T Dnu_i. Every b_j term
and all the other contributions of the complete finite coefficient
(1.4) remain. This is not the unweighted skew integral W_nm in the
accepted-pole comparison, and it cannot be replaced by it without a
proved spatial source relation.

## 5. Full identity and the physical endpoint

Formula (1.4) is the whole next signed-collar coefficient; (3.3) and (4.2)
isolate two carrying pieces rather than replacing that coefficient by
them. All remaining pieces are still specified by (1.1)--(1.4), using the
exact COMPLETE accepted finite arrays, both original wall graphs, and the
actual y constants. No term is declared negligible at the extracted order.

For each own wall, accepted ca96da6a801f83a9 and edce6d1507222d53 give

 C_i(epsilon)+R_i(epsilon)=-k^2 Fgap,
 Fgap=k/(16pi^2) integral[1-(d dot omega)^2]|F|^2>0.

Consequently the coefficient (1.4) is exactly balanced by the negative
of the corresponding coefficient in the ENTIRE remaining-wall integral.
That is an identity for the unchanged original wall, not an additional
positivity statement about R_i. Its constant limit remains -k^2 Fgap.

The local two-column comparison has therefore been taken all the way to
the complete actual next source coefficient. The missing bridge is now
specific: control the weighted complete forcing in (3.3), the weighted
actual skew trace in (4.2), and their complete remaining-wall source
together. Neither the old scalar Green period nor periodicity alone
pays that bridge. This is an obstruction to the proposed derivation,
not a physical counterexample or an assertion that P-zero rigidity is false.
