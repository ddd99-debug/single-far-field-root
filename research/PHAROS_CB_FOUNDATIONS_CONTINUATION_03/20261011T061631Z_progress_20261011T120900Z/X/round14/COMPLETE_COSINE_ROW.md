# The entire p+6,p cosine row and a finite coefficient norm

UNVERIFIED author calculation. This is part of FULL_CUTOFF_WORKING.md
and the unchanged whole round13 derivation, not a separate fact.
Use its notation, p in 3N, g=epsilon cos(r theta), and write
lambda=lambda_p, J=k^2+lambda, nu=lambda/kappa^2-1/4.
The input to the reduced operator is exp(iell theta); ell is NOT
replaced by +/-mu(p). Right division, not a homogeneous assumption,
has already reduced the amplitude derivative order to one.

Let zeta=sin(alpha), eta=cos(3alpha), P_j=p+j and

    c_p=2pP4/(kappa eta zeta P3), gamma_p=4c_p/P1,
    a_u=3kappa u(u+7)/[16(u+1)(u+2)(u+3)],
    f_p=lambda_p s_p.

The complete s_p is printed in FULL_CUTOFF_WORKING.md. Define the six
coefficients, with a2=eta a1-kappa^3 zeta b/8,

    m20=-3eta kappa p/(32P5 P7 P8),
    m11=-eta kappa p(3p+5)/(64P1 P2 P8),
    m02= eta kappa p/(16P1 P2),

    m10=eta kappa p[kappa^2 P4 P11-3k^2]/(32P5 P7 P8)
                       +zeta pP4(2a1+eta a2)/(2P5 P8),

    m01=-eta kappa^3 p(p-2)P5/(32P1 P2 P4)
       +eta kappa k^2p(p+27)/(64P1 P2 P8)
       +zeta a1p(p-5)P5/(6P1 P4)-eta zeta a2pP5/(6P1),

    m00=zeta p k^2a1(p^4+19p^3+69p^2-181p-904)/(6P1 P4 P5 P8)
       -eta zeta p k^2a2(p^3+15p^2+90p+188)/(6P1 P5 P8).       (C1)

They multiply L^2g,LgL,gL^2,Lg,gL,g respectively in the full Ncal_p.
The background B_p(lambda) and its exact finite extractor are in the
unchanged round13 coefficient manuscript, which remains part of this
same author calculation.

## Five exact Fourier shifts

Write Bred_(p+6,p) exp(iell theta)
=sum_(h=-2)^2 Z_(p,h)(ell) exp(i(ell+hr)theta).

The zero shift is

    Z_(p,0)(ell)=Gphys_p+
       8epsilon^2 pP7/(zeta^2 P6)
          [r^2+4k^2/(kappa^2P1)-4bP2],                         (C2)

where Gphys_p is the full rational expression(16) in the main file.
There is no ell term in (C2). The two quadratic shifts are

    Z_(p,+/-2)(ell)=4epsilon^2 pP7/(zeta^2 P6)
         [r^2+4k^2/(kappa^2P1)-4bP2+/-2r ell].                 (C3)

For h=+/-1 put s=hr and define

    U_s=lambda-kappa^2s^2-2kappa^2s ell,
    W_s=lambda^2-(6lambda kappa^2-kappa^4)s^2+kappa^4s^4
                                +(-4lambda kappa^2s+4kappa^4s^3)ell,
    N_s=m20 W_s+(m11 lambda+m10)U_s
                                   +m02 lambda^2+m01 lambda+m00,
    u_s=-c_p kappa^2s^2-gamma_p J,
    v_s=2i c_p kappa^2s,
    S_s=(s_(p+3)-a_(p+3)lambda)(u_s+iell v_s)
      -a_(p+3)kappa^2[-s^2u_s+2i nu s v_s
                                  +iell(2i s u_s-s^2v_s)]
      -gamma_(p+3)f_p.

Then the complete linear shifts are

    Z_(p,h)(ell)=(epsilon/2)
          [-8P7 P8 N_s/(kappa zeta P6)+S_s], h=+/-1.           (C4)

These formulas preserve all six noncommuting words. To derive them,
apply the explicit right remainders

    Rem_p(Lg) -> U_s,
    Rem_p(LgL) -> lambda U_s,
    Rem_p(L^2g) -> W_s,
    Rem_p(gL) -> lambda, Rem_p(gL^2) -> lambda^2

to exp(iell theta), after stripping off the factor epsilon/2 and the
frequency shift. For Scal_(p+3) Hcal_p use h0+h1 d_theta and its
complete right-remainder formula(44). On the linear shift its two
coefficient functions become u_s exp(is theta), v_s exp(is theta),
which gives S_s. The term -gamma_(p+3) f_p is retained. The only
quadratic part is -gamma_(p+3)g Hcal_p^g; expanding g^2 and gg' gives
(C2)--(C3). Thus no g'', g''', g'''' or g^2 term has been omitted.

## A full-row norm with a singled-out cubic scalar term

Write Z_(p,h)(ell)=u_h(p)+ell v_h(p). Let D6(p)=P1 P2 P3 P4 P5 P6.
The exact expressions above have the following degree properties:

    D6[p] [u_0(p)+6a1^2 b kappa^2p^3] has degree <=8,
    v_0=0,
    D6[p] u_h(p) has degree <=8 and D6[p] v_h(p) degree <=7
                                               for h=+/-1,+/-2. (C5)

Here D6[p] means multiplication by D6(p). This is a statement about
explicit scalar polynomials, after a2 has its actual value. A compact
check of the highest surviving powers is the following table. For
h=+/-1 or +/-2 the two columns are [p^2]u_h and [p]v_h, respectively:

    h=+/-1:
      b epsilon kappa[2544a1-eta sqrt(3)kappa^3(39b+12r^2-14)]/24,
      -h epsilon kappa r[336a1-25eta sqrt(3)b kappa^3]/12;

    h=+/-2:
      -16b epsilon^2/zeta^2,
       4h epsilon^2r/zeta^2.                                (C6)

For h=0, the cubic coefficient is -6a1^2 b kappa^2, and its quadratic
coefficient is

    -b kappa^2[45824a1^2+2eta zeta a1 kappa^3(1600b+1744)
                         +kappa^6 b(18b^2+b-62)]/128
                         -32epsilon^2b/zeta^2.               (C7)

For checking (C5) without an asymptotic convention: multiply (C4) by
D6, insert (C1), lambda=-kappa^2bP1P2, and the printed s_p. Every
denominator in p cancels. The coefficients above degree8 in its
ell-constant part and degree7 in its ell-linear part are zero; the
top remaining coefficients are (C6). For h=0 this cancellation is
the background computation(48)--(51) plus the exact polynomial(C2).
For h=+/-2 it follows directly by multiplying(C3). These finite
polynomial identities, together with the full formulas(C1)--(C4),
specify the check in written form. The separate default-tier symbolic
audit checks the same collection for both eta signs; it is evidence,
not proof acceptance.

Let U_h and V_h be the sums of absolute coefficients of the polynomials
in (C5), with the cubic scalar subtracted for h=0. These are explicit
finite constants in the fixed geometry, r,epsilon,k,kappa. Put

    M_b=sqrt(5b/4+1/64),
    B2=sum_(h=-2)^2 exp(tau'|h|r)[U_h+M_b V_h].              (C8)

Because D6(p)>=p^6 for p>=1, the constant and ell-linear remainders
are bounded by U_h p^2 and V_h p. For |ell|<=mu(p)<=M_b(p+1), this
gives the full operator estimate

    ||[Bred_(p+6,p)+6a1^2 b kappa^2p^3 I]F||_(tau',center)
           <=B2(p+1)^2||F||_(tau',center).                 (C9)

All FIVE shifts are included. This singles out the exact cubic scalar
family responsible for the absolute-path obstruction; it does not
claim that family is a lower bound on actual solutions.

When a1=0, define C2=B2/[3kappa^2 delta sqrt(b)] and use C1 from the
main manuscript. The positive path sum retaining the h=1 and h=2
INHERITED-DEGREE strips then has generating majorant

    exp{(q+1) integral_0^z
             (C1+C2t)/(1-3C1t-3C2t^2) dt},
                 3(C1 z+C2 z^2)<1.                       (C10)

The integral identity follows by multiplying the exact positive
recurrence by z^j: zU'=(C1z+C2z^2)[(q+1)U+3zU']. This yields an
exponential-in-q estimate for those two strips with the full cosine
model. It says nothing yet about degree gaps >=9 or reconstruction
of nonresonant pure coefficients. The all-column bound(27) in the
main manuscript remains unpaid even in this subcase.

## Computational audit and its correction

All mathematical runs used pharos compute DEFAULT. Files remain only
in computation/. max2_round14_zero_shift_audit.py independently
expanded the zero-shift right remainder and checked(C2) and the
degree-eight numerator for both eta signs. All differences were zero.

The first complete-row audit used expand(...).coeff(x,h) on a Laurent
expression. Its output wrongly showed zero negative shifts because
some powers of x remained inside rational denominators. That diagnostic
was rejected immediately; neither its negative-shift values nor any
consequence of them is used. Both original script and output remain
preserved. The corrected max2_round14_complete_cosine_row_v2.py first
forms Poly(cancel(x^2*expression),x), then extracts degrees h+2. It
retains all five shifts for both eta signs and confirms (C5)--(C7).
This was a symbolic audit-script correction, not a change to the
mathematical formulas, earlier manuscripts, or accepted facts.

After manuscript readback, max2_round14_written_row_check.py compared
the written(C3)--(C4) with the independently expanded v2 row for both
eta signs. All eight nonzero-shift differences were zero. For every
shift and both ell powers it separately checked that D6 times the
remainder is a polynomial of the degree claimed in(C5). The zero-shift
formula itself remains covered by the original separate audit.
