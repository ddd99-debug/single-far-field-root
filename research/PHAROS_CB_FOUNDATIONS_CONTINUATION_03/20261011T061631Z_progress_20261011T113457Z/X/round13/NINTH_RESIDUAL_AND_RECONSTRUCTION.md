# What survives on the complete compatible state

UNVERIFIED author calculation, continuing TWO_ACTUAL_BLOCKS.md.
Notation and accepted premises are exactly those defined there. The
complete scalar coefficients are in NINTH_RESIDUAL_COEFFICIENTS.md.
No result here has been submitted or accepted as a new fact.

## 1. Direct proof of the eighth-derivative inherited term

Set p=q-3. In the complete normalized ninth residual Ncal_p, the
coefficient of L^4 is

    beta4=-kappa zeta p(p^2+6p+11)
        /[3072(p+1)(p+2)(p+3)(p+4)(p+5)(p+7)(p+8)].          (29)

Here is a short derivation independent of any eigenvalue substitution.
To have four L factors at relative degree9, there must be four PDE
inversions, of total minimum cost8, and one additional curvature power.
No wall displacement can occur: even a quartic displacement costs three.
Thus only the first-order kappa perturbation of the straight-wall radial
chain can contribute. The zero-curvature chain is

    (-L)^a T^a H_p/[4^a a!(p+1)_a].                         (30)

In this angular principal calculation the scalar k^2 does not affect
L^4. At relative degree2a+1 the kappa part before the later H_(p+5)
and H_(p+7) wall corrections and their radial descendants are added is

    kappa(-L)^a[u_a T^a H_(p+1)+v_a T^(a+1)H_(p-1)].

Put u0=v0=0 and r_j=1/[4^j j!(p+1)_j]. Its exact recurrence is

    u_a=(u_(a-1)+r_(a-1))/[4a(p+a+1)],
    v_a=(v_(a-1)+r_(a-1))/[4(a+1)(p+a)].                   (31)

The values needed in the ray differences are

    u2=(2p+3)/[32(p+1)(p+2)(p+3)],
    v2=1/[32(p+1)(p+2)],
    u3=1/[128(p+1)(p+3)(p+4)],
    v3=1/[256(p+1)(p+2)(p+3)],
    u4-v4=p/[3072(p+1)(p+2)(p+3)(p+4)(p+5)].              (32)

The canonical resonant continuation at degree p+3 adds no H amplitude.
The nonresonant second-wall corrections at p+5 and p+7 are, respectively,
kappa(-L)^2 h5 H_(p+5) and kappa(-L)^3 h7 H_(p+7), with

    h5=p/[32(p+1)(p+2)(p+3)],
    h7=p/[256(p+1)(p+3)(p+4)(p+6)].                       (33)

For h7, the term h5 propagated once has ray sine -zeta, whereas
H_(p+1) and H_(p-1) have sines zeta and -zeta after division by sigma_p.
Hence h7=h5/[4(p+6)]-(u3-v3), which verifies (33).
At p+9 the required wall value has no L^4 part. Its particular ray
difference therefore contributes the negative of

    kappa zeta L^4[
       p/(3072(p+1)(p+2)(p+3)(p+4)(p+5))
       -h5/(32(p+6)(p+7))+h7/(4(p+8))].                    (34)

After multiplication by 3072 product_{j=1}^8(p+j), the numerator
inside the brackets is

    p[(p+6)(p+7)(p+8)-3(p+4)(p+5)(p+8)
                                      +3(p+2)(p+5)(p+7)]
      =p(p+6)(p^2+6p+11).

This proves (29), including every nonresonant harmonic correction.
It is nonzero for p>=3. Thus the transform in equation (20) of the first
file does NOT by itself remove the eighth angular derivative of the
nearest older amplitude. No independent-input instability is inferred.

## 2. Direct proof of all three highest fifth-wall words

The fifth-wall part starts with

    B4^g=-p gF H_(p+4)/(eta zeta).

The portions of B6 and B7 containing L(gF), before any compatibility
is used, are

    B6^(Lg)=p L(gF)T H_(p+4)/[4eta zeta(p+5)],
    B7^(Lg)=p kappa L(gF)/(eta zeta)*[
       T H_(p+5)/4(p+6)+T^2 H_(p+3)/8(p+5)
                                             +H_(p+7)/4(p+6)]. (35)

The last harmonic term is forced by the nonresonant second wall.
Insert (35) into -J B7-2kappa XL B6, apply I and take the ray difference.
The H_(p+3) term has zero sine, and the two remaining terms give

    m20=-3kappa p/[32eta(p+5)(p+7)(p+8)]                   (36)

as the coefficient of L^2g. Explicitly the scalar bracket before the
last sign is

    -(2p+11)/[32(p+5)(p+6)(p+7)]
                         +1/[16(p+6)(p+8)]
      =-3/[32(p+5)(p+7)(p+8)].

For LgL, only the p+7 required value -g d_2(B3) contributes at the
highest order under discussion. Its extra H_(p+7) coefficient is
-eta kappa p(3p+5)gLF/[16zeta(p+1)(p+2)]. Propagating it once by
-L and I, then taking minus the particular ray value, gives

    m11=-eta kappa p(3p+5)/[64(p+1)(p+2)(p+8)].             (37)

For gL^2, the relevant term is the required value -g d_2(B5).
Its scalar normal derivative is determined by (32)--(33):

    (p+1)u2+(p-1)v2+(p+5)h5=p/[8(p+1)(p+2)].

Since cos(alpha)=cos(5alpha)=-eta/2, the extra minus sign in the
required value yields

    m02=eta kappa p/[16(p+1)(p+2)].                        (38)

This verifies all angular-order-four fifth-wall words individually.
Their lower words, the background polynomial and all wall cubic
terms are explicitly retained in coefficients (C1)--(C4). There are
no higher words involving g at this degree because a fifth displacement
already consumes four of the nine available degrees.

## 3. Elimination on the WHOLE inherited compatible state

This step distinguishes a raw column from a state satisfying earlier
rows. All finite eliminations below use the actual full residuals.
There is no replacement T_pA_p=0 for a nonleading amplitude.

For each r in3N write its exact normalized row from (25) as

    T_r A_r=sum_{p<r} Braw_(r,p) A_p,
    Braw_(r,p)=-M_(r,p)/K_r.                               (39)

Every Braw is an explicitly specified finite differential operator,
using (1)--(4),(24). Its angular order is finite. Since
T_p=kappa^2 partial_theta^2+kappa^2/4-lambda_p has a nonzero constant
leading coefficient, any such operator P has a unique RIGHT division

    P=Q T_p+Rem_p(P), ord Rem_p(P)<=1.                     (40)

To construct the completely reduced row (39), process its amplitude
indices in decreasing order. At index p, divide its current operator
by T_p as in (40), retain the remainder on A_p, and replace Q T_pA_p
by Q times the ENTIRE already reduced row for A_p. Add these terms
to the strictly smaller indices. Each replacement lowers the index,
so this procedure terminates at every finite cutoff. It yields exact
operators Bred_(r,p), each of angular order at most one, such that

    T_r A_r=sum_{p<r} Bred_(r,p) A_p.                       (41)

This is a full elimination prescription, not an existence statement
about unspecified coefficients: start with (1)--(4),(24),(39), perform
polynomial right division by the printed constant operator T_p, and
add its quotient times all smaller-index entries of the previously
constructed rows. Equivalence follows by induction using the earlier
equations. Conversely, reversing these substitutions recovers (39).
No T_p inverse, spectral gap, kernel quotient or compatibility deletion
occurs. In particular every actual periodic zero mode is retained.

The high angular derivatives have therefore been eliminated from ALL
amplitudes on the right side of any fixed finite subsystem. This fact
alone gives no estimate for the coefficients of that subsystem as its
cutoff tends to infinity. Differentiation of variable coefficients in
Q times an earlier row creates higher derivatives of g.

The first nontrivial entries of this complete reduction are explicit:

    Bred_(p+3,p)=Hcal_p,
    Bred_(p+6,p+3)=Hcal_(p+3),
    Bred_(p+6,p)=Rem_p[-sigma_p Ncal_p/K_(p+6)
                                             +Scal_(p+3)Hcal_p]. (42)

These formulas hold for a general older compatible state. The quotient
in (42) is applied to the full row for A_p and contributes to every
still earlier amplitude, according to (40)--(41). Thus nothing has
been discarded when A_p is nonleading. If p is the actual least degree,
that earlier row is zero; only in this special case T_pA_p=0.

In particular, for the first three amplitudes of a GIVEN actual jet
whose least degree is p, the complete equations are

    T_p A_p=0,
    T_(p+3)A_(p+3)=Hcal_p A_p,
    T_(p+6)A_(p+6)=Hcal_(p+3)A_(p+3)+Bred_(p+6,p)A_p.

All periodic kernels of the second and third equations are retained.
The second amplitude is inhomogeneous even in this simplest actual
state. For a general q, (41) adds every still earlier actual amplitude;
the displayed three-row specialization is not substituted for that
general state and is not an assertion that a new seed exists.

For an explicit evaluation of (42), put nu_p=lambda_p/kappa^2-1/4 and
write Dtheta=partial_theta. The remainders needed for (C1) are

    Rem_p(L^j)=lambda_p^j,
    Rem_p(Lg)=lambda_p g+kappa^2 g''+2kappa^2 g' Dtheta,
    Rem_p(gL)=lambda_p g,
    Rem_p(gL^2)=lambda_p^2 g,
    Rem_p(LgL)=lambda_p^2 g+lambda_p kappa^2 g''
                                        +2lambda_p kappa^2 g' Dtheta,
    Rem_p(L^2g)=lambda_p^2 g+(6lambda_p kappa^2-kappa^4)g''
            +kappa^4 g''''+(4lambda_p kappa^2 g'+4kappa^4 g''')Dtheta.
                                                                    (43)

For the last identity expand L^2(gF) and use F''=nu_p F ONLY to compute
the algebraic remainder in (40). The missing quotient is then restored
through the full earlier row; this is not a homogeneous assumption.

Let h0=f_p+c_p kappa^2 g''-gamma_p(k^2+lambda_p)g and
h1=2c_p kappa^2 g', so Hcal_p=h0+h1 Dtheta. With q=p+3, the other
remainder in (42) is

    Rem_p(Scal_q Hcal_p)=
      [(s_q-a_q lambda_p-gamma_q g)h0
                            -a_q kappa^2(h0''+2nu_p h1')]
     +[(s_q-a_q lambda_p-gamma_q g)h1
                            -a_q kappa^2(2h0'+h1'')]Dtheta.          (44)

Equations (C1)--(C4),(43)--(44) give the entire nearest inherited reduced
operator, including g^2 and gg' terms introduced by elimination, not
merely its principal coefficient. Equations (39)--(41) prescribe all
earlier entries and keep their actual sources.

## 4. The first surviving geometry-jet coefficient and reconstruction

In the transformed row (20), the contribution -C_q^old/K_(q+3) from
p=q-3 has, after its right division by T_p, the coefficient

    beta_tilde=3kappa^4 p/[4eta zeta(p+5)(p+6)]              (45)

on (g''''+4g'''Dtheta)A_p. It is obtained from (36) using

    K_(p+6)=sigma_p kappa zeta(p+6)/[8(p+7)(p+8)].

Other words in (C1) have at most two derivatives of g. If desired,
the remaining second derivative of A_q in Pcal_qA_q can also be
eliminated using its ENTIRE earlier row (41). This adds Hcal_pA_p
multiplied by a_q Delta_q to the nearest column, hence at most g'';
it does not change (45).

But the physical amplitude is A_(q+3)=Atilde_(q+3)+Scal_q A_q. In the
fully reduced physical row (42), the extra term Scal_q Hcal_p restores
the contribution -a_q c_p kappa^4(g''''+4g'''Dtheta)A_p. As

    a_(p+3)c_p=3p(p+10)/[8eta zeta(p+5)(p+6)],

the net coefficient for the ACTUAL amplitude A_(p+6) is

    beta_phys=-3kappa^4 p(p+8)/[8eta zeta(p+5)(p+6)]
                    ->-3kappa^4/(8eta zeta).               (46)

This nonzero coefficient is a concrete remaining part of the actual
earlier compatible state. It does not vanish under the previous
compatibility equation. For a nonleading p, all quotient contributions
go to smaller-index actual amplitudes; they cannot change the displayed
coefficient of A_p in the reduced triangular matrix. They may of course
cancel its VALUE for a particular field. No universal nonvanishing of
the total residual is asserted.

For g=epsilon cos(r theta), g''''=r^4g and g'''=-r^2g'. One must combine
(46) with all the other g and g' terms in (43)--(44). A nonzero
coefficient of a formal g jet does not by itself prove a nonzero Fourier
response at any special r or field. No arithmetic or root instance is
needed here.

## 5. Actual compatible background: two further high-degree cancellations

The scalar background also changes substantially when actual earlier
compatibility is kept. Define the exact rational functions

    Cnorm_p=-8(p+7)(p+8) B_p(lambda_p)
                                     /[kappa zeta(p+6)],
    Gphys_p=Cnorm_p+(s_(p+3)-a_(p+3)lambda_p)f_p.             (47)

The second is the g-independent coefficient of A_p in (42). Formulas
(C3)--(C4) are a complete closed expression for both functions.
They use D=-kappa^3 zeta b/8 and lambda_p=-kappa^2b(p+1)(p+2).

There is a particularly transparent cancellation in the highest
background words. Put cD=pD(p^2+11)/(384Z), with W,Z as in the coefficient
file. The part beta4 L J^3+cD J^3, evaluated on the right remainder, is

    (beta4 lambda_p+cD)(k^2+lambda_p)^3,
    beta4 lambda_p+cD=-3zeta kappa^3 b p(3p+11)/(512W).      (48)

To verify (48), multiply by 3072W/(zeta kappa^3 bp). The numerator is

    (p^2+6p+11)(p+1)(p+2)-(p^2+11)(p+4)(p+5)
        =-18(3p+11).

Thus a raw normalized O(p^5) term from L^4 does not survive on the
earlier compatible amplitude. This entire pair is only O(p^2) after
normalization. The remaining raw O(p^3) terms in B_p(lambda_p), which
would produce normalized p^4 growth, have the following coefficients:

    kappa^3 L^3 background:                 4D^3/3,
    kappa^2 (linear wall) L^2 background: -D^3,
    (quadratic wall) L plus cubic wall:   -D^3/3.

Their sum is zero. These coefficients follow from the leading
numerators of (C3); for the last entry the respective contributions
are D(a1^2-D^2)/2 and (D^3-3a1^2D)/6. This checks the second
cancellation on the WHOLE background at this inherited column.

The first remaining normalized coefficient, obtained from the next
terms of those same explicit rational expressions, is

    [p^2]B_p(lambda_p)=-6Da1^2-30eta a1D^2-2D^3
                                             -3kappa^3D^2/(16zeta).

Here [p^2] denotes the coefficient in the polynomial part at infinity;
the p^4 and p^3 coefficients have just canceled. Multiplying by
-8(p+7)(p+8)/[kappa zeta(p+6)] and using D=-kappa^3 zeta b/8 gives

    Cnorm_p=-3b kappa^2/128 *
       [256a1^2-160eta zeta a1 b kappa^3+b(b-1)kappa^6]p^3
                                                          +O(p^2),
    f_p=b kappa^2[kappa^3(b-1)/8-20eta zeta a1]p^2+O(p),
    s_(p+3)-a_(p+3)lambda_p=3kappa^3 b p/16+O(1).          (49)

The last two terms in the square bracket cancel against the leading
product in (47). The complete physical row therefore has

    Gphys_p=-6a1^2 b kappa^2 p^3+O(p^2).                   (50)

This is a nonzero cubic growth coefficient whenever a1!=0. It is an
exact coefficient statement about the reduced triangular system,
not a divergence estimate. Further correlations with A_(p+3), and
all older amplitudes, still enter the actual row.

For completeness, the next coefficient, including the case a1=0, is

    [p^2]Gphys_p=-b kappa^2/128 *[
       45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                                 +kappa^6 b(18b^2+b-62)]. (51)

In particular when a1=0 it is -b^2 kappa^8(18b^2+b-62)/128. If this
also vanishes, the exact expression (47), not an assumed generic
coefficient, must be used. No special parameter search is made.
All asymptotic constants here hold with k,kappa,a1,b fixed; they do
not claim uniformity in geometry.

## 6. Finite reconstruction estimates in the actual coefficient norm

Use the Fourier l1 norm for the scalar amplitudes, and the sum of its
values over z,w monomial coefficients for a homogeneous polynomial.
In this norm H_d,C_d,T^aH_d,T^aC_d have norm one whenever the displayed
entire polynomial is nonzero, and multiplication by X has norm at most
one. For an amplitude F supported in |ell|<=M put

    Lambda_M=kappa^2(M^2+1/4), J_M=k^2+Lambda_M.

Equations (6)--(7) give the explicit finite bounds

    ||B0||<=||F||,
    ||B2||<=J_M||F||/[4(q+1)],
    ||B3||<=[kappa Lambda_M(1/4(q+2)+1/8(q+1))+q|a1|]||F||,
    ||B4||<=[J_M^2/[32(q+1)(q+2)]
       +3kappa^2 Lambda_M(1/16(q+3)+1/16(q+2)+1/48(q+1))
       +kappa^2 q Lambda_M/[8(q+1)(q+3)]
                                      +q||g||/zeta]||F||. (52)

The fractions 1/4(q+2) etc in this display mean 1/[4(q+2)].
Every barV term, the actual A_(q+3)H_(q+3), and the later independent
harmonic coefficients must be added back. In particular

    V_q=barV_q+A_q H_q,
    V_(q+1)=barV_(q+1),
    V_(q+2)=barV_(q+2)+B2[A_q],
    V_(q+3)=barV_(q+3)+B3[A_q]+A_(q+3)H_(q+3),
    V_(q+4)=barV_(q+4)+B4[A_q].                             (53)

The subsequent two coefficients are reconstructed by the SAME full
recurrence, with the clean p+3 response and the new A_(q+6)H_(q+6)
retained; equivalently use the exact finite sum (24). There is no
projection of actual polynomials or slices in this reconstruction.
If the original physical chart coefficient is U rather than its
conjugate V, its finite jet reconstruction is also explicit:

    U_d=sum_{j=0}^d binom(2j,j)(kappa X)^j V_(d-j)/4^j,
    ||U_d||<=sum_{j=0}^d kappa^j ||V_(d-j)||.

This follows by the Taylor coefficients of (1-kappa X)^(-1/2). It is
a finite identity and does not assert convergence of the whole V jet.

The transformed amplitude obeys only

    ||A_(q+3)||<=||Atilde_(q+3)||
          +[a_q Lambda_M+|s_q|+|gamma_q| ||g||]||A_q||.     (54)

For M<=Cq and fixed geometry the bracket is O(q), with
a_q~3kappa/(16q). Hence (54) is not a uniform-in-q equivalence of
states. On an angular Fourier strip of width tau, a loss h>0 gives
instead

    ||Scal_q A||_(tau-h)
      <=[a_q kappa^2(1/4+4h^(-2))+|s_q|
                              +|gamma_q| ||g||_tau]||A||_tau. (55)

This follows from |ell|^2 exp(-h|ell|)<=4h^(-2). Iterating fixed strip
losses indefinitely is not authorized by this finite estimate.

The complete nearest older column also has a directly usable finite
bound. If g is supported in |ell|<=r, then

    ||Ncal_p A|| <= [sum_{j=0}^4 |beta_j| Lambda_M^j
       +||g|| sum_{i+j<=2}|m_ij| Lambda_(M+r)^i Lambda_M^j]||A||, (56)

where only the six pairs in (C2) occur. Division by |K_(p+6)| costs
8(p+7)(p+8)/[kappa zeta(p+6)]. For general smooth g, the same finite
statement uses the corresponding finitely many Fourier derivative
norms. Older columns are summed with their actual amplitudes as in
(25); no bound on their total size has been supplied here.

For the cosine model, bandwidth O(d) for the finite actual coefficient
state does not itself require the strict-slope condition. To see this,
retain all possible seed indices s in3N with mu(s)^2=1/4+b(s+1)(s+2)
an integer square. At degree d the support is contained in the union
of intervals

    |ell|<=mu(s)+r floor((d-s)/3), s<=d.                    (57)

This follows by the same degree bookkeeping as the accepted recurrence:
a wall term with h displacements, u fifth factors, comes from degree
j=d-3h-u and shifts frequency by at most ur. Its total excess is
bounded by floor((d-s)/3), since u-h-ceil(u/3)<=0. In the delayed
compatibility row d=l+3, every displacement has h>=1, and when u>=1
the same difference is at most -1; the quartic u=0 case also saves
one block. PDE terms have degree at most l+1 and no shift. The new
kernel of T_l has only the frequencies +/-mu(l), which are added as
new indices s=l, not deleted. Fourier coefficients outside the finite
forcing and this kernel are zero by the actual equation T_lA_l=forcing.
Thus induction proves (57), whenever that finite compatible jet exists.
For a truncated jet this assertion requires its relevant delayed
compatibility rows through degree d+3, not merely its wall equations
through d; a free A_d before that delayed row can be any smooth function.
Since mu(s)<=sqrt(b)(s+3/2)+sqrt(max(1-b,0))/2, the right side is
at most max(sqrt(b),r/3)d+O(1). This provides the frequency scale used
in (54), not a bound on the amplitudes and not a convergence theorem.

The exact radial chain with J restored is

    sum_{a>=0}(-1)^a J^a F T^aH_p/[4^a a!(p+1)_a].         (58)

The denominators in (30),(52),(58) retain both radial exponents. Equation
(58) solves only the Delta_perp+J part. Full curvature, every wall
composition and all free kernels remain in (1)--(4); no Goursat or
arbitrary-input G estimate has been substituted for them.

## 7. Precisely paid and unpaid

The operator note's clean response, residual signs, commutators, K_q,
and new-amplitude coefficient (23) pass this direct finite audit.
Its cancellation removes the whole former residual source, but does
not alone cancel C_q^old. The new calculation explicitly expands the
nearest older column, keeps every other column by (24)--(25), and
provides a finite elimination of all high AMPLITUDE derivatives using
the complete earlier equations. The physical row still contains the
geometry-jet coefficient (46) and the background coefficient (50),
with the exceptional case addressed by (47),(51).

What is not paid is a bound, independent of the transverse cutoff,
for the recursively reduced matrices (41) AND the reconstruction to
the actual V coefficients. Finite derivative-order reduction does not
bound the growing scalar coefficients, the differentiated wall jets,
the number of older columns or the O(q) reconstruction in (54).
An actual open-fluid relation and its global physical source consumer
remain further separate obligations. N/X/CB/SC remain OPEN.

The existing Goursat v2 and cyclic actual-field manuscripts were not
changed or used as accepted premises. No new physical seeds, Pell/root
instances, arithmetic search, verifier call, helper or new stage was
introduced. Computational records are limited default-tier symbolic
audits of the finite formulas and are not counted as proof acceptance.
