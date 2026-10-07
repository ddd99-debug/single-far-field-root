# Actual first radiation term with full fifth- and seventh-factorial errors

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New continuation008 derivation. This file does not modify the frozen
localized-transfer proof. No native verification was started here.

This calculation concerns the specified actual infinite solution HS=q.
It separates its phase-preserving error into A5 and its phase-changing
error after the explicit first radiation term into A7. It then substitutes
these exact estimates into the actual completed even load. In particular
the first radiation load is explicit in the real comparison Bessel data;
it no longer contains the unknown inverse H. The remaining errors are
kept after multiplication and output transfer. They are not all E7.

## 1. Exact scalar system and the real standing comparison

Use the fixed M33/M35 data, k=1, d=e_z, first two j_1 zeros a<b,
xi=a/b, beta=b^2/a, h_l=j_l+i y_l and tau_l=h_l(b)/h_l(a).
Let p_l=(-i)^l and normalize the exact and standing tail sequences by

    S_l=p_l s_l,  S_l^0=p_l s_l^0,  l>=2.

The standing s_l^0 are real. For all sufficiently large l the actual
M35 values are nu_l=y_l(b)/y_l(a), and define

    e_l^0=nu_l-nu_(l-2),
    Delta_l=j_l(b)-nu_l j_l(a),
    v_l=-Delta_l/y_l(a),
    eta_l=Re(tau_l)-nu_l,  t_l=Im(tau_l),
    d_l=l(l-1)/(2(2l+1)).                          (1.1)

All denominators in (1.1) are nonzero in the sufficiently large tail.
The exact prescribed finite standing conventions are retained; every
new sequence formula below is assigned any fixed finite real values
at the remaining indices. Such finite assignments will be included in
the error classes, not confused with a change to the actual solution.

The full M35 bounds give e_l^0 bounded below in absolute value by
c xi^(l-1), and s_l,s_l^0 in A1, s_l-s_l^0 in A3. Here Ar means the
sequence bound C A^l/(l!)^r; fixed shifts, polynomial/geometric factors,
finite changes and division by e_l^0 preserve each such class.
The standing equation at all sufficiently large l is exactly

    e_l^0 s_l^0=-(Delta_(l-2)+Delta_l)/2.          (1.2)

Normalize the actual full equation before dividing it by its complex
diagonal. Since p_(l-2)=p_(l+2)=-p_l, the M33 equation is exactly

    [e_l+d_l delta_l+d_(l-2)delta_(l-2)]s_l
      +d_(l-2)delta_(l-2)s_(l-2)
      +(1+d_l)delta_l s_(l+2)
         =-[R_(l-2)+R_l],                         (1.3)

where e_l=tau_l-conj(tau_(l-2)), delta_l=2i t_l and
R_l=[j_l(b)-conj(tau_l)j_l(a)]/2. Thus

    e_l=e_l^0+eta_l-eta_(l-2)+i(t_l+t_(l-2)),
    R_l=Delta_l/2-eta_l j_l(a)/2+i t_l j_l(a)/2.   (1.4)

The signs in (1.3) are relevant: both off-diagonal entries become
positive after the p_l normalization.

Define the real, local, three-term operator

    (Q_w z)_l=[(1+2d_l)w_l+(1+2d_(l-2))w_(l-2)]z_l
         +2d_(l-2)w_(l-2)z_(l-2)
         +2(1+d_l)w_l z_(l+2).                    (1.5)

Writing s_l=x_l+i z_l with real x_l,z_l, (1.3) gives the exact two
real equations

    (e_l^0+eta_l-eta_(l-2))x_l-(Q_t z)_l
       =-(Delta_(l-2)+Delta_l)/2
                      +[eta_(l-2)j_(l-2)(a)+eta_l j_l(a)]/2,
    (e_l^0+eta_l-eta_(l-2))z_l+(Q_t x)_l
       =-[t_(l-2)j_(l-2)(a)+t_l j_l(a)]/2.         (1.6)

## 2. The full first radiation term

The exact radial identities sharpen a point that is lost in a general
complex O(A2) bound:

    eta_l=Delta_l j_l(a)/|h_l(a)|^2 in A4,
    t_l=v_l/[1+(j_l(a)/y_l(a))^2],
    v in A2,  t-v in A6.                          (2.1)

Indeed j_l(a)/y_l(a) is A2, its square is A4, and 1 divided by one
plus that nonnegative square is bounded by one. The identities follow
by multiplying tau by conj(h_l(a))/conj(h_l(a)). All finite exceptions
are harmless for the sequence claims.

Define the explicit real sequence

    I_l=-{(Q_v s^0)_l
             +[v_(l-2)j_(l-2)(a)+v_l j_l(a)]/2}/e_l^0. (2.2)

It belongs to A3: each displayed product contains one A2 factor and
one A1 factor, and the diagonal denominator is only geometric.

**Theorem 2.1.** For the exact bounded M33 solution, not a truncation,

    Re s-s^0 in A5,
    Im s-I in A7.                                (2.3)

**Proof.** M35 supplies x in A1 and z in A3, because s^0 is real and
s-s^0 is A3. Subtract (1.2) from the first equation of (1.6), and divide
by e_l^0. The three types of resulting terms are eta times j_l(a),
eta times x, and Q_t z. The first two are A4 times A1 and the last
is A2 times A3. Every term is A5. Thus x-s^0 is A5.

For the second equation of (1.6), subtract (2.2) after division by e_l^0.
The complete difference has only the terms

    -(Q_t(x-s^0))_l/e_l^0,
    -(Q_(t-v)s^0)_l/e_l^0,
    -[(t-v)_(l-2)j_(l-2)(a)+(t-v)_l j_l(a)]/(2e_l^0),
    -(eta_l-eta_(l-2))z_l/e_l^0.                  (2.4)

Their classes are respectively A2*A5, A6*A1, A6*A1 and A4*A3,
all A7. Formula (2.4) includes the exact diagonal and source errors;
there is no unestimated inverse H or omitted tail. QED.

For Y_l=S_l-S_(l+2)=p_l(s_l+s_(l+2)), put

    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0.           (2.5)

Writing alpha_(R,l)=p_l(f_(R,l)+i w_(R,l)), with both sequences real,
the actual boundary fields satisfy

    f_(a)-f^0 in A5,
    f_(b)-nu f^0 in A5,
    w_(a)-w_(a)^0 in A7,
    w_(b)-w_(b)^0 in A7.                          (2.6)

For the outer identity, use alpha_b=tau alpha_a and (2.1),(2.3).
For example the imaginary difference consists of nu times an A7 error,
eta times an A3 factor, t times the A5 real error, and (t-v) times A1;
all are A7. The real differences are A5 by the same exact multiplication.

This also gives the exact first radiation term in the pair mismatch:

    w_(b)-nu w_(a)=v f^0+an A7 sequence.          (2.7)

The leading source in (2.7) is not arbitrarily prescribed radiation.
It is fixed by the same coefficient-one incident field through s^0.

## 3. Actual leading coefficient and its two radial scales

Let C=xi/[2b^2(1-xi^2)]>0, as in the complete M33 tail consequence.
From the exact real comparison formulas and elementary Bessel series,

    s_l^0=C beta^l/(2l-3)!! [1+O(1/l)],
    v_l=a(ab)^l/[(2l-1)!!(2l+1)!!] [1+O(1/l)],
    e_l^0=-(1-xi^2)xi^(l-1)[1+O(1/l)].           (3.1)

The factors are eventually positive except e_l^0, which is negative.
The ratio s_(l-2)^0/s_l^0 is of order l^2 and the ratio v_(l-2)/v_l
is of order l^4. Inspection of every term in (2.2) shows that

    I_l=-2d_(l-2)v_(l-2)s_(l-2)^0/e_l^0
                                               [1+O(1/l)]. (3.2)

Here is the comparison of the remaining terms. The term
(1+2d_(l-2))v_(l-2)s_l^0 is smaller by O(l^-2), the terms with v_l
are smaller by at least O(l^-4), and the source v_(l-2)j_(l-2)(a)
has, relative to the displayed main term, a polynomial factor times
xi^(2l), since j_(l-2)(a)/s_(l-2)^0 is a polynomial factor times
(a/beta)^l=xi^(2l). The unshifted source is smaller still. Finite low
indices do not affect (3.2). This verifies the dominance against the
whole finite formula (2.2), not only one term selected from it.

Put chi_a^3=b^4/a and gamma_a=2bC/(1-xi^2)>0. Substituting (3.1)
into (3.2) gives

    I_l=gamma_a d_(l-2) chi_a^(3(l-2))
            /[(2l-7)!!(2l-5)!!(2l-3)!!] [1+O(1/l)]. (3.3)

Also I_(l+2)/I_l=O(l^-6), so w_(a,l)^0 has the same asymptotic.
The A7 error in (2.6) divided by (3.3) tends to zero faster than any
inverse power, even if its geometric constant is larger. Thus (3.3)
is a true asymptotic for the actual w_(a,l), not just its comparison.

At the outer sphere, the v_l f_l^0 term in (2.5) divided by nu_l I_l
is O(l^-7). Consequently

    w_(b,l)=nu_l I_l[1+O(1/l)].                   (3.4)

The outer triple-factorial scale is chi_b^3=xi chi_a^3=b^3.
Equations (3.3),(3.4) are actual leading coefficients. They do not, by
themselves, give asymptotics on a reflected ray: a separate countertest
in Section 6 identifies the precise danger in making that inference.

They do give a forward-ray theorem for the actual phase-changing fields
W_R defined in Section 4:

    lim_(T->infinity) T^(-1/3)log|W_a(iT)|
                                  =3(b^4/(4a))^(1/3),
    lim_(T->infinity) T^(-1/3)log|W_b(iT)|
                                  =3(b^3/4)^(1/3). (3.5)

Here is a full-tail justification. Put n=l-2. At iT all terms in
p_l P_l''(iT) have negative real phase. For the ideal main coefficient
in (3.3), its leading angular coefficient, apart from gamma_a, is

    4^(-n) n(n-1)(2n-1)(2n+3)
                          /[2 n!(1/2)_n(3/2)_n]. (3.6)

It differs from 4^(-n)/(n!)^3 only by a positive factor bounded above
and below by fixed powers of n+1. The exact lower angular terms multiply
it by a factor between 1 and exp((n+2)/(2T^2)), by the finite Legendre
formula. Thus the positive sum with x=chi_a^3 T/4 has logarithm
3x^(1/3)+o(T^(1/3)): the single term n=floor(x^(1/3)) gives the lower
bound by the elementary factorial estimate; the upper bound follows
by absorbing a polynomial into exp(epsilon n) and summing
sum x^n/(n!)^3<=exp(3x^(1/3)). The angular multiplier does not change
the limit. The O(1/l) error in (3.3) is uniformly small on the full
tail, and finitely many initial terms are polynomial. Hence the actual
sum cannot cancel the positive comparison. Formula (3.4) gives the
outer limit in the same way. Both actual fields are eventually nonzero
on the forward ray. This proof does not evaluate either reflected field.

## 4. Substitution into the actual even completed load

To avoid confusion with the physical plane residual G_R, use W_R for
the radiation part of K. Define the antilinear involution
Jf(t)=f#(-t). A function is called phase preserving here only to mean
Jf=f; no sign of its values or coefficients is meant.

Decompose the exact actual K as

    K_R=F_R+i W_R,  JF_R=F_R, JW_R=W_R.

By (2.6), F_R-K_R^0 is E5. The explicit first radiation functions

    W_R^0=sum_(l>=2)p_l w_(R,l)^0 P_l''           (4.1)

satisfy W_R-W_R^0 in E7. Here (2.2),(2.5) completely specify the tail;
arbitrary fixed finite assignments are included in the errors.

Let mu_(R,l)=y_l'(R)/y_l(R) in the sufficiently large tail, with the
fixed real finite convention, and define the real diagonal operators
mu^(0),mu^(2) in the P_l and P_l'' bases. Put

    D_R^0 f=mu_R^(0)((1-t^2)f)-(1-t^2)mu_R^(2)f,
    J_(R,l)^0=1/[R^2 y_l(R)^2],
    Q_R^0 f=(J_R^0)^(0)((1-t^2)f)
                            +(1-t^2)(J_R^0)^(2)f. (4.2)

Fixed finite real values may again be used where necessary. Write the
actual radial logarithmic derivative C_R+i J_R. Its exact Wronskian
identities yield

    C_R-mu_R in A4,   J_R-J_R^0 in A6.           (4.3)

The first follows from C-mu=-j/(R^2 y |h|^2). The second follows from
J=J^0/[1+(j/y)^2]. Let D_R,Q_R denote the same operators as (4.2)
with C_R,J_R respectively.

The plane residual has the exact decomposition

    G_R=F_R^p+i W_R^p,   JF_R^p=F_R^p, JW_R^p=W_R^p.

Its comparison functions are the existing M35 G_R^0 and the new

    W_R^{p,0}=-sum_(l>=0)(2l+1)i^l j_l(R)
                                      P_l/[R^2 y_l(R)^2]. (4.4)

All finite exceptions are assigned fixed real coefficients. Directly
from -i/h=(-y-i j)/|h|^2 one obtains

    F_R^p-G_R^0 in E5,  W_R^p-W_R^{p,0} in E7.   (4.5)

The actual H=P-(1-t^2)L# is exactly

    H=D_R K# +i Q_R K# +G_R.

Its phase-preserving components are therefore

    H_F=D_R F# +Q_R W# +F^p,
    H_W=-D_R W# +Q_R F# +W^p,
    H=H_F+i H_W.                                 (4.6)

For any phase-preserving Z, Im_# Z is odd, while
Ev Im_#(iZ)=Ev Z. Hence the exact actual even load is

    Ev q_R=-Ev{
        -F_R D_R W_R# +W_R D_R F_R#
        +F_R Q_R F_R# +W_R Q_R W_R#
        +F_R W_R^p +W_R F_R^p}/kappa_R.           (4.7)

Define its explicit first radiation approximation by

    q_R^{B}=-Ev{
        -K_R^0 D_R^0(W_R^0)# +W_R^0 D_R^0(K_R^0)#
        +K_R^0 Q_R^0(K_R^0)#
        +K_R^0 W_R^{p,0} +W_R^0 G_R^0}/kappa_R.  (4.8)

**Theorem 4.1.** The exact difference Ev q_R-q_R^B is a sum of an
E3 function and finitely many products U_j V_j, where U_j is one of
the explicit standing exponential-type functions or their real radial
transforms, and V_j is E7. In particular it is not asserted to be E3
or E7 after those products are formed.

**Proof.** Insert F=K^0+E5 and W=W^0+E7 in (4.7). In the first two
terms, a real-field error E5 multiplied by a radiation field E3 is E3.
A radiation error E7 multiplied by a standing function or its D-transform
has the stated retained form. Changing D to D^0 on W^0 produces A4*A3,
hence an E7 function, which may multiply K^0; changing D on K^0 produces
A4*A1= A5, which multiplies W^0 and is E3.

For F Q F#, the outer real error E5 times the J-smoothed A3 factor is
E3. Smoothing the inner E5 error gives A2*A5=A7, and changing J to
J^0 on K^0 gives A6*A1=A7; both may multiply K^0 and are retained.
The term W Q W# is E3 times E5, hence E3. Finally (4.5) makes the plane
terms have exactly the same two possibilities: products of E5 with E3,
or a standing E1 function times E7. Real angular transforms, the B-tail
operator, polynomial factors, # and Ev preserve the stated sequence
classes. All terms of the finite expansion have now been accounted for.
QED.

Consequently the actual completed even defect has the exact form

    Ev N=Pi(V q_a^B-q_b^B)+E3
         +a finite sum of Pi V(U_j V_j) and Pi(U_j V_j), (4.9)

with V_j in E7. The pure (T-V)q_a error is E5 and has been included
in E3. Formula (4.9) keeps V on completed products. The frozen localized
Mellin--Gegenbauer formula applies to every displayed completed term.
There is no claim that V of such a product factors or has a reflected
sector bound merely from its global exponential-type bound.

## 5. What the actual leading calculation suggests, not yet an asymptotic

The true coefficient result (3.3) identifies the candidate first
reflected radiation saddle at scale chi_a^3=b^4/a. After geometric
compression its scale is b^3, matching the actual outer radiation.
The two displayed terms in (4.8) which are potentially most relevant
on a forward carrier sector are the real-DtN commutator and
W_b^0 G_b^0. The relevant plane factor has the actual forward asymptotic

    (G_R^0)#(iT)=2T exp(RT)[1+O(1/T)].            (5.1)

To check (5.1), its coefficient after # is
-(2l+1)(-i)^l/[R^2y_l(R)]. Replace -1/y_l(R) by
R^(l+1)/(2l-1)!![1+O(1/l)], and use the positive finite Legendre
expansion at iT. Since the leading coefficient c_l obeys
c_l/(2l-1)!!=1/l!, the main sum is
R^-1 sum(2l+1)(RT)^l/l!=(2T+1/R)exp(RT).
The full angular multiplier is between 1 and exp(l/(2T^2)), so its
relative effect is O(1/T). The O(1/l) coefficient error has relative
effect O(1/T) by the same full Poisson-tail estimate used in M37; finite
initial terms are polynomial. This proves (5.1). Thus the outer factor
has exponent b, whereas its inner counterpart has the smaller exponent a.

This observation does not yet prove outer dominance. To do so requires
a reflected-sector expansion of W_R^0 and its D-transforms with a
remainder uniform under the two completed-product transfer integrals.
The true O(1/l) coefficient asymptotic (3.3) is insufficient for that
step. Section 6 gives an exact obstruction to using just such an error.
The exact first radiation formula (2.2), rather than a chosen error
sequence, is available for the further calculation.

## 6. Explicit reflected-ray countertest to the missing error inference

This test uses exactly the shifted angular main kernel in (3.3), not an
unrelated factorial order. Let chi>0, gamma>0, n=l-2, and put

    a_l=gamma d_(l-2) chi^(3(l-2))
                     /[(2l-7)!!(2l-5)!!(2l-3)!!], l>=4,
    W_0(t)=sum_(l>=4)p_l a_l P_l''(t),
    W_1(t)=sum_(l>=4)p_l a_l[1+(-1)^l/l]P_l''(t). (6.1)

Both have the coefficient asymptotic (3.3) with relative O(1/l) error
and both have the same forward logarithmic growth (3.5), with chi^3
in place of b^4/a. Nevertheless

    limsup T^(-1/3)log|W_0(-iT)| <=(3/2)(chi^3/4)^(1/3),
    lim T^(-1/3)log|W_1(-iT)| =3(chi^3/4)^(1/3). (6.2)

Thus a reflected bound with the smaller constant cannot follow from
the leading coefficient and O(1/l) error alone.

Here is a direct exact integral proof of the first bound, including all
Legendre terms. Define dmu(u)=[8/(3pi)](1-u^2)^(3/2)du on [-1,1].
Its even moments are (1/2)_r/(3)_r. The same generating-function proof
as in the frozen localized-transfer text yields

    P_(n+2)''(t)=3 (5)_n/n! integral
                              [t+u sqrt(t^2-1)]^n dmu(u). (6.3)

Set

    F(z)=sum_(n>=0) z^n/[n!(1/2)_n(3/2)_n],
    P_7(n)=n(n-1)(2n-1)(n+1)(n+2)(n+3)(n+4)/48.

Let U_1,U_2,U_3 be independent beta variables with respective parameter
pairs (1/3,1/6), (2/3,5/6), and (1,1/2). These are probability measures;
their moment formulas follow by the beta integral. If
B(z)=sum z^n/[n!(1/3)_n(2/3)_n], then

    F(z)=E B(z U_1 U_2),
    B(z)=(1/3)sum_(omega^3=1)exp(3omega z^(1/3)). (6.4)

The latter identity is single-valued and follows by expanding the three
exponentials: only powers divisible by three survive, and
(3n)!=3^(3n)n!(1/3)_n(2/3)_n. Define

    H(z)=P_7(z d/dz) E B(z U_1 U_2 U_3).          (6.5)

The exact coefficient identity

    d_n(2n-1)(5)_n/(1/2)_n
                    =P_7(n)(1)_n/(3/2)_n

follows from (5)_n/(1)_n=(n+1)(n+2)(n+3)(n+4)/24 and
(3/2)_n=(2n+1)(1/2)_n. Consequently (6.3) gives exactly

    W_0(t)=-3gamma integral
                H(-i chi^3[t+u sqrt(t^2-1)]/8)dmu(u). (6.6)

All series are entire and locally uniformly convergent; differentiation
and the compact probability integrals are therefore justified termwise.
For z=-r<=0, each of the three exponentials in (6.4) has modulus at most
exp((3/2)r^(1/3)), since the largest real part among its cubic roots is
r^(1/3)/2. Applying P_7(z d/dz) changes the bound only by a fixed
polynomial in r^(1/3). The beta arguments have product in [0,1], so

    |H(-r)|<=C(1+r)^(7/3)exp((3/2)r^(1/3)).      (6.7)

For positive r one similarly has C(1+r)^(7/3)exp(3r^(1/3)).
At t=-iT choose sqrt(t^2-1)=-i sqrt(T^2+1). The argument of H in (6.6)
ranges over the real interval

    [-chi^3(T+sqrt(T^2+1))/8,
                        chi^3(sqrt(T^2+1)-T)/8].

Its positive endpoint is O(1/T), and its negative endpoint has modulus
chi^3 T/4[1+O(T^-2)]. Integrating (6.7) proves the first bound of (6.2).

For the second bound, subtract the two series in (6.1). At -iT the extra
factor (-1)^l changes every Legendre term to the same negative real
phase. Its absolute value is therefore the full positive main series
used in (3.5), with one additional divisor l. Such a divisor changes
only the polynomial factor in (3.6). The identical single-term lower
bound and entire-tail upper bound give

    lim T^(-1/3)log|(W_1-W_0)(-iT)|
                                     =3(chi^3/4)^(1/3).

The first bound in (6.2) is exponentially smaller on this scale and
cannot cancel the difference. This proves the second bound and completes
the countertest. It is not a change to the actual sequence from (2.2).

## 7. Exact remaining sector task and scope

The new actual information is stronger than a factorial bound: (2.2)
is an explicit full first radiation formula with an A7 error, (3.3)
computes its true leading coefficient and radial scale, (3.5) proves
actual forward field growth, and (4.8),(4.9) give the actual completed
even load modulo fully classified errors. None of these uses a finite
angular truncation or a verifier verdict.

The finite formula (2.2) consists of real Bessel quotient symbols. The
frozen localized Mellin theorem gives a route to representing their
normalized factors on a finite interval, with arbitrarily small
geometric tails. What has not yet been proved here is the full reflected
sector expansion of that formula and its D-transform, uniform after
completed-product transfer. In particular (6.1) shows why replacing
(2.2) with only the pointwise O(1/l) error in (3.3) loses information
that is essential on the reflected sector. The prescribed actual
formula, rather than an arbitrary allowed error, must be used there.

The formal outer-plane dominance noted in Section 5 is therefore not
promoted to a theorem. The exact errors in (4.9) include standing times
E7 functions under V; a global radial exponential-type bound does not
by itself prove they are smaller than a directional carrier. Establishing
that uniform sector estimate and the nonzero two-radius/# contrast is
the still outstanding actual calculation.

No native verifier, Git/GitHub or Goal action, B work, installation,
paid operation or recursive team was used. All new files are confined
to the authorized final_contrast directory. This work does not supply
an obstacle pair or unrestricted fixed-plane uniqueness theorem.
