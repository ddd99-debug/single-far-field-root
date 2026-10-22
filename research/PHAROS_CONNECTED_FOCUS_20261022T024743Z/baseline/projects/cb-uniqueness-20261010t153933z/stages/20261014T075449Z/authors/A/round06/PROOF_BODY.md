# The complete parameter remainder: finite generation and periodic primitive

PHAROS, stage 20261014T075449Z, author A round06. AUTHOR_UNVERIFIED.
This is one continuous candidate proof. Its statement is STATEMENT.md;
its complete source consumer is SOURCE_COMPARISON.md. The whole assembly
also includes the independently generated expanded coefficient certificate,
the exact residuals, and the full local primitive T0. No new fact is cited.

Accepted mathematical inputs are 49bf9327e2f93d1d (complete second row),
ca96da6a801f83a9 (complete second-period collapse and signed source),
aa913544e84338bb (complete third transport and both constant responses),
e134fee5ad2d6fa8 and 2c98210dc59fde04 (actual two-phase entrance).
The old A07 and its nonauthor audit are development material only. This
round does not import an external theorem or use a numerical sample.

## 1. Accepted full recurrence and legitimate calculation gauges

Use all definitions and hypotheses of STATEMENT.md. Put
rho=xX+yY, D=partial_s-tau(-Y partial_X+X partial_Y), beta=D rho.
The accepted positive real conjugation W=(1-rho)^(1/2)U has operator

    Lcal=Delta_perp+D((1-rho)^-2 D)+k^2+Kc/[4(1-rho)^2]
                  +(D beta)/[2(1-rho)^3]+5beta^2/[4(1-rho)^4].  (1.1)

Its complete degree-raising pieces are exactly the Qhat_j in the
statement. Expanding the three powers of 1-rho gives their coefficients
(j+1), j(j+1), (j+1)/4, j(j+1)/4, 5j(j-1)(j+1)/24. Ordered products
retain every mixed derivative. The finite harmonic inverse has divisor
(r-q)(2n+r+q), since a degree-n+r tag-q mode has complex exponents
n+(r+q)/2 and (r-q)/2. Expanding its values at (t,f_1) and (-f_2,t)
gives the two wall sums in the statement. Thus the calculation uses the
entire accepted row, not a mode selection within that row.

In the based interval convention A_j T_j=1 and

    T_j A_j H=H-w^-j H(0).                                 (1.2)

To prove this, differentiate w^j H; its derivative is rho_j A_j H.
Consequently the unique missing term is exactly its basepoint value.
There is a homogeneous kernel span{w^-j}; it is not removed.

Before choosing gauges the normalized first and second states are

    Z1(C)=Cw^-1-(n+3)/(n+2)T_1 E1,
    Z2(C,C4)=C4w^-2-(n+5)/(n+4)T_2 E2(C).                  (1.3)

The accepted first primitive and (1.2) give the displayed Z1 in the
statement on choosing C=-n^2(n+3)Lambda(0)/(n+2)-nV(0)/(n+2).
This includes the full I,J,V functions, not just their periods.

By aa913544e84338bb the complete propagated changes are

    Delta_C E2=eta w^-1 E_(n+2)^(1),
    Delta_C Z2=eta z_(n+2)(0)/h_n,
    Delta_C E3=eta w^-1 E_(n+2)^(2)(0),
    Delta_C4 E3=eta w^-2 E_(n+4)^(1).                    (1.4)

The changes of G are eta(n+6)D_(n+2)/[n(n+7)] and
eta(n+6)O_(n+4)^(1)/[n(n+7)], respectively. Both vanish on D0/P=0.
The notation D_j and O_j^(1) is precisely that fact's full second and
first periods. Hence parameter-dependent old constants may be used for
this scalar calculation. The actual fields retain their own constants;
we do not change their incident wave, phases, or higher coefficients.

Write g_j=[n^j]E2 at infinity. The accepted full second calculation gives

    g6=g5=0, g4=-A2(H4/24),
    g3=A2(-I Lambda-5H4/24+aev).                         (1.5)

Here and below (1.5)'s third identity uses the complete source A1I=Q.
With C4 from the statement, (1.2) yields

    Z2=n^4 H4/24+n^3(I Lambda+H4/4-aev)
                     +n^2 K2+n K1+K0+n^-1 Kminus1+O(n^-2),
    A2 K2=-g2-g3+4g4=:F2,
    A2 K1=-g1-g2+4g3-16g4=:F1.                         (1.6)

The factor expanded here is -(n+5)/(n+4)=-1-1/n+4/n^2-16/n^3+...
K2,K1,K0,Kminus1 are coefficients of the ENTIRE state (1.3). They
are not independent inverse choices. In this gauge K2(0)=K1(0)=0;
neither this observation nor the gauge permits deleting their forcing.

All these coefficients are periodic, with every derivative. Indeed the
complete interval sources are rational in n with fixed denominators.
Their zero periods hold at every positive even n on D0/P=0. Clearing
those denominators shows that all endpoint differences vanish as
rational identities. The same holds after each s derivative. In
particular the Laurent coefficients at infinity are periodic.

## 2. Small origins, all parameter poles, and Green reflection

For an actual positive even n, two tags giving opposite frequencies
represent the same cosine and opposite sine. Their transverse divisors
are both (n+r)^2-(n+q)^2. Their polynomial extensions, longitudinal
derivatives, and wall substitutions therefore combine consistently.
A zero sine is identically zero. At n=2,r=7 the tags -5 and 1 give
frequencies -3 and 3 and the same divisor 72. More generally all
particular exponents n+(r+q)/2 are at least n+1, and (r-q)/2>=1.
No division or reconstruction assumes n>2. At negative ODD pole tags
we use rational coefficient extraction, not an extra wall equation.

For the denominator audit put a_j=n+j, unrelated to the wall function a.
Each particular inverse introduces only a_((r+q)/2), and differentiation
or T_j integration adds no parameter factor. Using tag support gives
the following whole particular denominators, in increasing-tag order:

    r=2: a1;
    r=3: a1, a2;
    r=4: a1, a1a2, a1a2a3;
    r=5: a1, a1a2, a1a2a3, a1a2a4.                    (2.1)

Before Z2 is restored the harmonic bounds are a1a2, a1a2,
a1a2a3, a1a2a3a4. At each tag the incoming factors in (2.1) exclude
the newly introduced factor: a contribution from a lower harmonic
can move upward by at most the degree of its transverse multiplier.
This proves the indicated simple, rather than repeated, pole bounds.

The only a4 candidate in the degree-six wall load is the first shift
of the degree-five particular together with its forced odd harmonic.
The derivative multiplier is

    (n+q)-(n+5)sin(5pi/2)sin(qpi/2).

Dividing it by (5-q)(2n+5+q), at q=-3,-1,1,3, gives respectively
-1/(2a1), 1/6, -1/(2a3), 1/2. Thus a4 cancels pointwise there.
The final projected bulk introduces only a1,a3,a5. Consequently

    den(E2) divides a1a2a3a5,
    den(Z2) divides a1a2a3a4.                            (2.2)

The a5 cancels against the numerator n+5 in (1.3). The polynomial
basepoint gauge creates no pole. The extra degree-five response to
Z2 is -(n+4)Z2(a,e), so its possible a4 also cancels in that response.
Rebuilding the complete last two rows gives

    r=6: a1, a1a2, a1a2a3, a1a2a3a4, a1a2a3a4a5;
    r=7: a1, a1a2, a1a2a3, a1a2a3a4,
                                      a1a2a3a4a5, a1a2a3a4a6.

Their harmonic bounds are a1...a5 and a1...a6. The degree-seven
first-shift factors, after combining its full odd correction, are
-1/(2a1),1/10,-1/(2a3),1/6,-1/(2a5),1/2.
They cancel the final a6. The four final bulk tags have incoming
denominators 1,a1a2,a1a2a3a4,a1a2a3a4a5 and introduce a1,a3,a5,a7.
Therefore, for the COMPLETE local source,

    Dstar(n)E3(n) is polynomial,
    Dstar=(n+1)(n+2)(n+3)(n+4)(n+5)(n+7),               (2.3)

with only simple possible poles. At n=0 the combined leading sine
H0 is zero and both gauges vanish. Every inverse is regular. Induction
in the full polynomial recursion gives zero combined sections and
E3(0)=0. Hence division by n introduces no further pole.

We next prove the period reflection, retaining the whole operator and
moving walls. For positive even n put t=-n-8 and construct the two
finite columns A,B through relative degree seven. The negative column
is a finite Laurent test on r>0. The lower equations and both wall
conditions hold there: they are rational identities in the parameter,
valid on all positive even parameters, and hence after denominators
are cleared. Every old forced state is periodic on D0/P=0.

For h=1-rho and vector v0=(1,tau Y,-tau X), the complete product rule is

    B Lcal A-A Lcal B=div Jgreen,
    Jgreen=B grad_perp A-A grad_perp B
                       +v0 h^-2(B D A-A D B).             (2.4)

The scalar potentials cancel in (2.4) but were retained when forming
both columns. Integrate over the actual annular sector between the
two original moving wall graphs and over the whole s-circle. Take
the coefficient of r^-1 in the radial integrand. A radial derivative
has zero residue; the s derivative integrates to zero. Derivatives
of the angular endpoints are exactly the moving-wall conormal terms.
The s-current residue uses only total relative advance six, so it is
a finite periodic expression including all old states.

Let S_(n,i),S_(t,i) be the first unused wall coefficients. The lateral
residue is

    t h_t(S_(n,1)-sigma_t S_(n,2))
                   -n h_n(S_(t,1)-sigma_n S_(t,2)),

where sigma_j=(-1)^(j/2). No other lateral term has that degree:
lower wall values are zero, normal/measure corrections raise the
degree, and the D conormal term is at least two degrees higher.
The first unused volume sources pair with the opposite leading sines;
sin(t theta)=-sin((n+8)theta) and conversely. Combining volume and
wall terms gives

    integral_0^L (h_t R_n-h_n R_t) ds=0,
    R_n=(n+8)h_n E3(n), R_t=(t+8)h_t E3(t).               (2.5)

Since h_n h_t=tau(0)rho_3 and n+8=-t, t+8=-n, (2.5) is
nt tau(0)[G(t)-G(n)]=0. This factor is nonzero. Thus

    G(n)=G(-n-8).                                        (2.6)

Clearing the finite denominator extends (2.6) to the rational family.
The unpaired possible pole -2 must disappear, since its reflection
-6 is regular. The simple central pole -4 must disappear since
reflection reverses its residue. Writing z=(n+4)^2, we obtain

    G(n)=Pstar(z)+C9/(z-9)+C1/(z-1),                     (2.7)

where Pstar is a real polynomial. All possible lower rational terms
have been covered by this argument; no Taylor truncation establishes
(2.7) on its own.

## 3. Independent generation of the entire needed coefficients

The exact coefficient ring is the rational differential-polynomial
ring in the jets of a,e,c,g,d1,d2, the sixth through ninth wall
coefficients, l,u,v,x,y,I,J,V and K2,K1,K0,Kminus1, together with
tau,k^2. The derivation sends each jet to the next, k^2 to zero, and
tau to -2l tau. The raw generation does NOT impose A1I=Q, A1J=R
or any source sign. V and all its derivatives are initially retained
as independent symbols, and every mixed longitudinal derivative is
generated by the product rule.

Here is a finite coefficient prescription sufficient to reproduce
every entry of the attached expanded certificate. In relative degree
r retain parameter powers p>=r-5. Expand the inverse by

    1/[(r-q)(2n+r+q)]
       =sum_(j>=0) (-1)^j(r+q)^j/[(r-q)2^(j+1)n^(j+1)],   (3.1)

through the retained cutoff, and use the full falling-factorial wall
polynomials. If [n^p]V_r at a fixed tag is (C_p,S_p), the corresponding
coefficient of T V_r is

    (C_p'+(l-u)C_p-q tau S_p-uC_(p-1)-tau S_(p-1),
     S_p'+(l-u)S_p+q tau C_p-uS_(p-1)+tau C_(p-1)).        (3.2)

Ordinary finite convolution gives every product in Qhat and every
wall coefficient. Equations (3.1),(3.2), the two multiplication maps,
the finite composition sum, and the two harmonic corrections specify
each rational number in the certificate without a numerical choice
of geometry or parameter. This is an explicit coefficient recurrence.

The cutoff is exact, not an asymptotic approximation to the result.
For a term n^p at relative degree r call r-p its deficit. A wall shift
of advance h raises the n power by at most h, so it cannot reduce
the deficit. A Qhat source followed by a particular inverse raises
n degree by at most one and transverse degree by at least two; it
also cannot reduce the deficit. A final projected bulk term has the
same property. Derivatives do not raise n degree. Thus a discarded
deficit greater than five never contributes to g1 at degree six or
e3 at degree eight, or to any of their higher coefficients.

The first state required by this argument is EXACTLY

    Z1=-Lambda n^2-(Lambda+I)n+(2Lambda-I-V)
       +(-4Lambda+2I-2J+2V)n^-1
       +(8Lambda-4I+6J-4V)n^-2
       +(-16Lambda+8I-14J+8V)n^-3+O(n^-4).              (3.3)

For the second state we retain every term shown in (1.6), including
K0 and Kminus1 and their derivatives. The next terms have deficit
at least six. All wall coefficients through nine are inserted in
the wall compositions before the cutoff is taken.

The new generator stage11r2a_a06_generate.py implements precisely
(3.1)--(3.3) and the accepted full maps. It reads NO sealed coefficient
table and no prior generation program. Its new output prints separate
wall, bulk and combined coefficients for all g6,...,g1 and e8,...,e3.
The raw term counts of the combined polynomials are

    g6,g5,g4,g3,g2,g1: 0,0,7,45,227,612;
    e8,e7,e6,e5,e4,e3: 0,0,10,56,284,1432.              (3.4)

Counts are an inventory, not a proof. The actual expanded expressions,
coefficient recurrence, and exact subtractions are included in the
whole assembly. The second new script parses the old tables only
AFTER the independent generation and subtracts them as comparison
targets. It also evaluates the full primitive residuals, rather than
only the groups already paid by the earlier audit.

All combined generation differences and all complete old raw sums
are zero. There is one exact correction to the two separate raw
third-source coefficients at power three:

    [n^3](U_(1,8)-U_(2,8))
        =W3_old+ae(u^2-tau^2)K0/2,
    [n^3](complete projected bulk)
        =B3_old-ae(u^2-tau^2)K0/2.                       (3.5)

The original W3_old,B3_old omitted this O(1) second-state contribution.
It is not a nonzero remainder in E3: the two terms cancel exactly.
The full new raw tables retain them. No Kminus1 or derivative of
either discarded-size state survives in the combined e8,...,e3.
Equation (3.5), not setting K0 to zero, repairs the raw certificate.
The old second-table heading also means U_(1,6)+U_(2,6).

There is also a structural check on the whole small-state tail. For
an n-independent function Z let B32(n)Z denote the complete third-row
change caused by adding Z at relative degree four, with every later
response rebuilt. Derivatives of Z first occur in the degree-two
particular at parameter order zero, so they reach at most order n^2
after its two remaining wall advances. In the next particular and
the final bulk the same count gives at most n^2. Thus the possible
n^4,n^3 coefficients of B32 are multiplication operators. Evaluate
them on Z=w^-2. This gives the entire first-row column of origin
N=n+4, with leading amplitude h_N. Differentiating the accepted
complete first primitive gives

    E1(N)=N^2 A1Lambda+NQ+2NR/[(N+1)(N+3)]+N A1V/(N+3).

It is O(N^2). Since w^-2 never vanishes, both multiplication
coefficients vanish. Therefore B32(n)Z=O(n^2) for every smooth Z,
and the entire O(1) part of Z2 cannot change e3. The explicit
cancellation (3.5) pays this fact separately in the raw columns.

Here is the complete residual scope paid by the coefficient certificate:

* all coefficients g6,...,g1 and e8,...,e3 generated from the full maps;
* all separate wall/bulk columns, with (3.5) at the two affected entries;
* the full sums W3+B3=e3 and W5+B5=e5, and the redundant power-four sum;
* the entire K1,K2 grouping, the entire Gaux reduction, FI, and FC below.

The statement is a differential-polynomial identity. To see why it
applies to arbitrary smooth data, evaluate each finite jet symbol at
an arbitrary point of the smooth circle. Product and derivative rules
commute with that evaluation. In the reduction below localize the ring
at tau, which is permitted because tau is nowhere zero. Substituting
the actual ODEs for I,J,K1,K2 is then a homomorphism into smooth
functions. No free prescription of physical jets, sampling density,
analyticity, or numerical interpolation is used. The software return
status alone is not a mathematical premise or native acceptance.

## 4. All high coefficients and the full e3 primitive

Put H6=a^6-15a^4e^2+15a^2e^4-e^6. The independently generated
complete high sums give

    e8=e7=0,
    e6=A3(H6/720),
    e5=A3(7H6/360+I H4/24-ae(a^2-e^2)v/6)
                           -(5a^4/24)(A1I-Q).            (4.1)

These are equalities before integration. The two power-seven columns
are opposite ae(a^2-3e^2)(3a^2-e^2)(u^2-tau^2)/720.
At power six their sum is tau(H6'+6uH6)/720. At power five
the I' and I coefficients in the sum are respectively
tau(H4-5a^4)/24 and tau(H4'+6uH4-10ua^4)/24; its remaining part is

    7tau(H6'+6uH6)/360
      -(tau/6)[(ae(a^2-e^2)v)'+6uae(a^2-e^2)v]+5a^4Q/24.

This accounts for the complete fifth-wall difference and all of B in
(4.1), rather than treating the inverse source as zero. The attached
raw columns pay the remaining finite expansion coefficient by coefficient.

For the last coefficient define

    H=6a^2-e^2+(u^2-tau^2)/4,
    SJ=-(5a^4-6a^2e^2+5e^4)/12,
    SI=-133(a^4+e^4)/12+23a^2e^2/2-6aev-Lambda V,
    Tlocal=T0+[(11/2)SJ-aev]V,
    Pk=Lambda K1+(I+8Lambda)K2.                         (4.2)

T0 is the entire local polynomial printed in Appendix A below.
All of its fourth/fifth
wall coefficients, derivatives, and curvature terms are retained.
Let e3^0 be the coefficient obtained by setting K1,K2 and their
derivatives to zero in the generated e3, with all other sources kept.
Its complete K1 and K2 dependence is

    e3=e3^0+A3(Pk)+(a^2/2)A2 K1+(H-I)A2 K2.             (4.3)

For example the K1' and K2' coefficients are
tau(a^2-e^2/2) and tau[10a^2-5e^2+(u^2-tau^2)/4].
The undifferentiated K2 term includes the full Q. The first identity
A1I=Q is used in (4.3); none of K2's forcing or kernel is discarded.

With the FULL F1,F2 of (1.6), including the seventh-wall part of g1,
put Gaux=e3^0+(a^2/2)F1+(H-I)F2. The exact remaining identities are

    Gaux-A3(-I^3/3-6Lambda I^2+SJ J)=I FI+FC,
    FI=A2 SI,
    FC=SI Q+A3 Tlocal.                                  (4.4)

All three are full identities, not statements modulo a period. Their
expanded FI and FC, and the complete zero residuals, are included in
the whole assembly. The substitutions are precisely

    tau'=-2l tau, I'=Q/tau-2uI,
    I''=[Q'+(2l-2u)Q]/tau+(4u^2-2u')I,
    J'=R/tau-2uJ,
    V'=(the full displayed formula for V)'.              (4.5)

To organize the check of (4.4), its I^2 coefficient is -Q-6A1Lambda,
and its J coefficient is A2SJ. Differentiating -I^3/3-6Lambda I^2
and SJ J accounts for these complete coefficients and their source
remainders. The remaining I coefficient is A2SI and the remaining
constant is SI Q+A3Tlocal, including all lower-derivative local terms.
The full coefficient certificate tests these latter terms too.

Several whole-source groups make the cancellations particularly
transparent. The explicit sixth/seventh part of e3 is
2a^2e f_(1,6)-2a^3 f_(2,6)+(a^2/2)(f_(1,7)+f_(2,7)); it cancels
the corresponding part of (a^2/2)g1. It remains present in F1, not
silently absent from the actual equation for K1. The fifth-wall part
of FC, writing D5=d1-d2,S5=d1+d2, is exactly

    SI D5-(tau/2)[(ae)'+6uae]S5-(tau ae/2)S5'.            (4.6)

It is the fifth-wall part of SIQ+A3Tlocal because T0 contains
-ae S5/2. The entire fourth-wall part is

    c[2e SI+tau(Cc'+6uCc)]+tau Cc c'
      +g[2a SI+tau(Cg'+6uCg)]+tau Cg g',
    Cc=11a^3/3-ae^2+ev, Cg=a^2e-av-11e^3/3.             (4.7)

The source-quadratic group in e3 is (2ac+eg)(2ag+2ec+D5);
it cancels the opposite group from I' substitution. The complete k^2
terms cancel after J' substitution using [k^2]R=v/2-ae. Equations
(4.6),(4.7) and these cancellations do not replace the other groups:
the finite polynomial identities (4.4) include every one of them.

Now A3(I SI)=I A2SI+SI A1I. Insert (1.6) and (4.4) in (4.3) to obtain

    e3=A3 Phi,
    Phi=Lambda K1+(I+8Lambda)K2-I^3/3-6Lambda I^2
                            +SJ J+SI I+Tlocal.            (4.8)

The full residual of (4.8), generated independently rather than
starting from a claimed e3 output, is the zero polynomial after the
actual state equations. The omitted-size states have already canceled
in (3.5). Every function in Phi is smooth periodic. Therefore

    rho_3 e3=(w^3 Phi)',
    integral_0^L rho_3 e3=[w^3 Phi]_0^L=0.               (4.9)

No Laurent inverse in s, false inverse uniqueness, or dropped endpoint
term is used in this conclusion.

## 5. The entire rational function and the exact remainder

The gauges and finite maps give V_r=O(n^r), E3=O(n^8). By (4.1)
E3=O(n^6); (2.7)'s polynomial part therefore has degree at most four
in n. The e6 and e5 terms have zero complete periods, the former and
latter by (4.1), A1I=Q, and periodicity. Reflection then leaves at most
a quadratic polynomial A(n+4)^2+C0, where

    A=integral rho_3 e3,
    C0=integral rho_3(e1-16e3).                          (5.1)

This is an identity for the WHOLE rational function, since its poles
and all possible polynomial degrees were established in Section 2.
Equation (4.9) makes A zero. Hence for the complete finite prescription

    Delta(n)=0,
    G(n)=C0+C9/[(n+1)(n+7)]+C1/[(n+3)(n+5)],
    C0=integral rho_3 e1.                               (5.2)

The parameter values in (5.2) are unrestricted except at its possible
poles, with ordinary removable values where a residue vanishes. It
is not an instance table or a highest-coefficient conclusion.

For comparison with the sealed prescription let
L(n;s)=Dstar(n)E3(n;s). Its residue normalization is

    C9=-(1/24)integral rho_3 L(-1;s),
    C1=-(1/24)integral rho_3 L(-3;s).                    (5.3)

Indeed Dstar'(-1)=144, Dstar'(-3)=16, the factors from 1/n are -1
and -1/3, and the two fraction residues are 1/6 and 1/2. This also
checks the normalizations used in the actual-source consumer.

## 6. Actual two-origin consumer and remaining source question

Facts e134fee5ad2d6fa8 and 2c98210dc59fde04 supply two independent
real phases of the actual prescribed-plane response and finite
transverse orders. At each fixed order the real periodic leading
kernel has dimension one, spanned by h_n. Constant elimination of
their leading coefficients therefore supplies distinct positive even
origins n<m. All statements concern original fluid-side jets at the
exposed loop; fields in hidden common fluid are not identified.

Each phase retains its own old constants and its complete last forced
state. Fact aa913544e84338bb gives its necessary third period
K_n=n(n+7)G(n)/(n+6)=0. The factors are nonzero, and (1.4) removes
dependence of this scalar on both actual old constants. Thus

    G(n)=G(m)=0.                                        (6.1)

Write z_j=(j+4)^2 and D9=(z_n-9)(z_m-9), D1=(z_n-1)(z_m-1).
All these denominators are positive, and z_m-z_n>0. Subtracting
(5.2) at the two origins, then substituting back, gives without
dividing by a source coefficient

    D9 C1+D1 C9=0, D9 C0-8C9=0.                        (6.2)

If C9=0 then C1=C0=0. Conversely if any one of C0,C1,C9 vanishes,
(6.2) forces all three to vanish. If they do not vanish, C0 and C9
have the same sign, C1 has the opposite sign, and

    -C1/C9=(1+8/(z_n-9))(1+8/(z_m-9)).                 (6.3)

The two factors exceed one and strictly decrease as their even origin
increases. Among distinct positive even origins the largest product
is (35/27)(63/55)=49/33, attained only at 2,4. The lower endpoint one
is not attained. This proves all alternatives in the statement.
It also retains the discrete, rather than continuous, allowable ratio.

SOURCE_COMPARISON.md derives (6.2) in the original complete residue
variables, with the full R_nm+p_nm and the eighth/ninth source. Its
weighted-lower-period test gives an explicit retained signed primitive,
not a sign. Thus the all-zero branch has not been excluded. The first
remaining physical arrow is a new actual-source relation that forbids
the simultaneous full scalar equations in that file. It is not another
unpaid coefficient-generation identity in the present candidate.

## Appendix A. Entire local T0

Here a1=a',a2=a'',e1=e',e2=e'',u1=u',x1=x',y1=y'. The symbols
d1,d2 remain the original fifth wall coefficients.

    T0 = -551*a^6/180 + 67*a^4*e^2/12 + a^4*l*u/6 - 11*a^4*tau^2/12 - 5*a^4*u^2/6 + a^4*u1/12
       + a^3*a1*l/6 - 5*a^3*a1*u/3 + a^3*a2/12 + 11*a^3*c/3 - 5*a^3*e*tau*u/12 + 37*a^3*e*v/6 - 5*a^3*e1*tau/3
       - a^3*l*u*y/12 - 11*a^3*tau^2*y/24 - 21*a^3*tau*u*x/8 + a^3*tau*x1/8 + 5*a^3*u^2*y/12 - a^3*u*y1/24 - a^3*u1*y/24
       + a^2*a1*e*tau/2 - 67*a^2*e^4/12 - a^2*e*e1*u/2 + a^2*e*g + a^2*e*tau^2*x/4 - 3*a^2*e*tau*u*y/4 - a^2*tau*u*v/2 + a^2*v^2
       + a*a1*e^2*u/2 - a*a1*e*tau*y/4 + a*a1*e*u*x/4 - a*a1*tau*v/2 - a*c*e^2 - a*d1*e/2 - a*d2*e/2
       - 5*a*e^3*tau*u/12 - 37*a*e^3*v/6 + a*e^2*e1*tau/2 + a*e^2*tau^2*y/4 + 3*a*e^2*tau*u*x/4 + a*e*e1*tau*x/4 + a*e*e1*u*y/4
       + a*e*l*tau^3/4 - a*e*l*tau*u^2/4 - a*e*tau^3*u/8 + a*e*tau*u^3/8 + a*e*tau*u*u1/4 + 3*a*e*tau*u*x^2/8 + 3*a*e*tau*u*y^2/8
       + a*e1*u*v/2 - a*g*v - a*tau^2*v*x/8 + 3*a*tau*u*v*y/4 + a*u^2*v*x/8 - 5*a1*e^3*tau/3 - a1*e*u*v/2 + c*e*v
       + 551*e^6/180 - e^4*l*u/6 + 11*e^4*tau^2/12 + 5*e^4*u^2/6 - e^4*u1/12 - e^3*e1*l/6 + 5*e^3*e1*u/3 - e^3*e2/12 - 11*e^3*g/3
       - e^3*l*u*x/12 - 11*e^3*tau^2*x/24 + 21*e^3*tau*u*y/8 - e^3*tau*y1/8 + 5*e^3*u^2*x/12 - e^3*u*x1/24 - e^3*u1*x/24
       - e^2*tau*u*v/2 - e^2*v^2 - e*e1*tau*v/2 - e*tau^2*v*y/8 - 3*e*tau*u*v*x/4 + e*u^2*v*y/8.

The additional appendices below carry the complete source comparison,
independently generated raw coefficient certificate, full FI/FC
polynomials and exact residual record. All are parts of this same
author proof; no isolated formula is promoted to an accepted fact.
