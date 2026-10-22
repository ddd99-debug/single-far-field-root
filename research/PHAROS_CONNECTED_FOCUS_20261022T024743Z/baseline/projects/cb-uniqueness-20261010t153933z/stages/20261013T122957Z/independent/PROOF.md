# Stage10 independent complex-monomial reconstruction

**Status:** independent mathematical advice, not a submitted or accepted fact.
Only the allowed accepted first-obstruction baseline has been used. This is
a finite calculation for every even n >= 2, including n=2. No Stage10 author
formula, comparison, target note, prior successor, or prior independent
program has been opened. Actual exposure is recorded in READ_LOG.md.

## 1. Scope and notation

Keep all original physical hypotheses and definitions of accepted fact
5c672a0e2a039ba2, including the coefficient-one incident plane, actual fields,
complete walls, exposed closed orthogonal frame, and nowhere-zero tau. Work
on D0: psi(L)=0, Knew=0, J5+Zgeom=0. Zgeom distinguishes the accepted scalar
from the amplitude ratio Z below. Every first obstruction period vanishes.

Use the accepted exact conjugated finite-jet equation for W=h^(1/2)U. Set
A=h_n, ell=A'/A=-tau'/(2tau)-(n+1)delta/tau, w=exp(2psi), and

    zeta=X+iY, zetabar=X-iY,
    C_j=(zeta^j+zetabar^j)/2, H_j=(zeta^j-zetabar^j)/(2i).

Write the actual graphs as

    f1=sum(a_d t^d,d=2..7)+O(t^8),
    f2=sum(b_d t^d,d=2..7)+O(t^8),

where (a2,a3,a4,a5)=(a,b,c,d1), (b2,b3,b4,b5)=(e,f,g,d2). The sixth and
seventh coefficients are unrestricted actual Taylor coefficients with their
factorials included. The second graph is (-f2,t); its coefficients b_d do
not incorporate an additional sign.

These are necessary finite one-sided jets of an actual common field on the
exposed common-fluid quadrant. A formal jet is not asserted to be an actual
field. There is no equality claim in hidden common-fluid components, no PDE
continuation through material, no change of incident field, and no replacement
of either full wall by another boundary problem.

## 2. Derive Q0--Q4 from the exact operator

Apart from Delta_perp, the accepted conjugate operator is

    D((1-rho)^(-2)D)+k^2+Kc/[4(1-rho)^2]
       +(D beta)/[2(1-rho)^3]+5 beta^2/[4(1-rho)^4].

Since D((1-rho)^(-2))=2 beta(1-rho)^(-3), its homogeneous raising-q term is

    Q_q=(q+1)rho^q(D^2+Kc/4)
       +q(q+1)rho^(q-1)beta D
       +q(q+1)rho^(q-1)(D beta)/4
       +5(q+1)q(q-1)rho^(q-2)beta^2/24
       +1_(q=0) k^2.                                      (2.1)

Zero-prefactor terms are absent; negative powers are never used. Explicitly,

    Q0=D^2+k^2+Kc/4,
    Q1=2rho D^2+2beta D+Kc rho/2+(D beta)/2,
    Q2=3rho^2 D^2+6rho beta D+3Kc rho^2/4
                                      +3rho(D beta)/2+5beta^2/4,
    Q3=4rho^3 D^2+12rho^2 beta D+Kc rho^3
                                      +3rho^2(D beta)+5rho beta^2,
    Q4=5rho^4 D^2+20rho^3 beta D+5Kc rho^4/4
                                      +5rho^3(D beta)+25rho^2 beta^2/2.

All D products act on everything to their right. Terms Q_q with q>=5 cannot
enter the degree n+4 source of the degree n+6 equation.

For A-normalized coefficients the diagonal monomial differential map is

    d_(p,q)c=c'+[ell-i(p-q)tau]c,                         (2.2)

because D(A c zeta^p zetabar^q)=A(d_(p,q)c)zeta^p zetabar^q. Replace D by
this map in Q0--Q4 and use the linear complex polynomials

    rho=(x-iy)zeta/2+(x+iy)zetabar/2,
    beta=(xi1-i xi2)zeta/2+(xi1+i xi2)zetabar/2,
    D beta=(eta1-i eta2)zeta/2+(eta1+i eta2)zetabar/2.

The resulting explicit coefficient operators are denoted q_q. No angular
decomposition is used. Repeated (2.2) differentiates ell, tau, and every
coefficient; it is not multiplication by a frozen eigenvalue.

## 3. Monomial inverse and complete wall kernels

For F=sum F_pq zeta^p zetabar^q define

    I F=sum F_pq zeta^(p+1)zetabar^(q+1)/[4(p+1)(q+1)].    (3.1)

Since Delta_perp=4 partial_zeta partial_zetabar, Delta_perp I F=F. This
polynomial inverse has no pure zeta or pure zetabar monomial. It includes
constant angular terms.

The following finite sums give every graph-composition coefficient:

    B_l(p,q)=sum_(v=0)^l (-1)^v binom(p,l-v)binom(q,v),

    E_(d,l)(a)=
      sum_{nu_1+...+nu_6=l, nu_1+2nu_2+...+6nu_6=d}
           [l!/(nu_1!...nu_6!)] product_(j=1)^6 a_(j+1)^nu_j,

    M_d(p,q;a)=sum_(l=0)^d i^l B_l(p,q)E_(d,l)(a).        (3.2)

Here E_(0,0)=1; incompatible indices give zero. Only 0<=d<=6 is used.
Generalized binomials are finite falling products. For P of degree n+j set

    B1_d(P)=sum P_pq M_d(p,q;a),
    B2_d(P)=sum P_pq i^j(-1)^q M_d(p,q;b).                (3.3)

These are the wall coefficient d above the homogeneous degree and the
second-wall coefficient divided by sigma=(-1)^(n/2). Indeed

    (t+i f1)^p(t-i f1)^q=t^(p+q)(1+i f1/t)^p(1-i f1/t)^q,
    (-f2+it)^p(-f2-it)^q
      =i^(p-q)t^(p+q)(1+i f2/t)^p(1-i f2/t)^q,

and i^(p-q)/sigma=i^j(-1)^q. Thus every mixed product of every lower wall
coefficient is present. B1_0(P)=P(1,0), B2_0(P)=P(0,1)/sigma.

## 4. Retain the complete forced amplitude

Use the accepted evaluated first load, including its derivative terms:

    F_n=(d1-d2)+B+n Lcal+R/(n+1)+(Sder-R)/(n+3),          (4.1)
    Lcal=delta(a^2-e^2)+tau(aa'-ee'),
    Sder=tau Vaux'+2delta Vaux,
    Vaux=(ae)'/tau+(a'x-e'y)/(2tau)+(b'-f')/(4tau)
       +(delta/tau^2)[2ae+ax-ey+(b-f)/2-xy/2]
       +3(ay+ex)/2+(x^2-y^2)/2.

B,R are the accepted explicit expressions, including the k^2 terms. Define
four n-independent primitives at the fixed origin:

    I0(s)=int_0^s (w/tau)(d1-d2+B),
    IL(s)=[w(s)(a(s)^2-e(s)^2)-(a(0)^2-e(0)^2)]/2,
    IR(s)=int_0^s (w/tau)R,
    IS(s)=w(s)Vaux(s)-Vaux(0).                           (4.2)

Their derivatives are (w/tau) times d1-d2+B, Lcal, R, Sder respectively.
D0 makes all four periodic. For every real constant C the COMPLETE amplitude
ratio is

    Z=z_n(C)/A
     =w^(-1){C-n/(n+2)[(n+3)(I0+n IL)+2IR/(n+1)+IS]}.    (4.3)

Equivalently,

    z_n(C)=h_(n+2){C-n(n+3)/(n+2) int_0^s (w/tau)F_n},
    tau Z'+2delta Z=-n(n+3)/(n+2)F_n.                    (4.4)

No C is selected by D0. Formula (4.3) has at most simple denominators n+1,
n+2 and growth O(n^2), as do its s derivatives.

## 5. Every section through n+5

Write W_(n+j)=A P_j and P0=H_n. The following is an explicit FINITE recursion:
every sum has its printed limit and every operator is the coefficient map
in Sections 2--3. For j=1,...,5 set

    F_(j-2)=-sum_(q=0)^(j-2) q_q P_(j-2-q)       (j>=2),
    E_j=I F_(j-2)                               (j>=2),
    E_1=0,
    T1_j=-sum_(l=0)^(j-1) B1_(j-l)(P_l),
    T2_j=-sum_(l=0)^(j-1) B2_(j-l)(P_l),
    u_j=T1_j-B1_0(E_j), v_j=T2_j-B2_0(E_j).             (5.1)

For odd j the unique section is

    P_j=E_j+[(v_j-(-i)^j u_j)/(i^j-(-i)^j)] zeta^(n+j)
              +[(i^j u_j-v_j)/(i^j-(-i)^j)] zetabar^(n+j). (5.2)

For even j retain the resonant amplitudes:

    P2=E2+u2 C_(n+2)+Z H_(n+2),
    P4=E4+u4 C_(n+4)+Y H_(n+4),  Y=y_n/A.             (5.3)

The new amplitude Y is not discarded. A superscript 0 below means Y=0 only;
it never means Z=0. The even second-wall condition at j=2 is the accepted
first transport for A. At j=4 it is exactly (4.4): the accepted first load
plus the FULL Lambda_(n+2)z contribution vanishes. The inverse (3.1) gives
the accepted n+2 particular, while the odd solution is unique. Thus the
accepted first result applies in precisely this representative. Both even
sections exist on D0 for every C, and the odd formulas enforce both walls.

For reference P1=-n[a C_(n+1)+e H_(n+1)]. The new Y contributes

    P5-P5^0=-(n+4)Y[a C_(n+5)+e H_(n+5)].              (5.4)

All z_n(C) descendants through P5, including their derivatives, occur in
(5.1)--(5.3). No forced equation has been replaced by a homogeneous one.

## 6. Raw residual defined before evaluation

Let r=n+6 and sigma=(-1)^(n/2). Define from the complete actual lower sections

    mathscr F=-Q0 W_(n+4)-Q1 W_(n+3)-Q2 W_(n+2)
                              -Q3 W_(n+1)-Q4 W_n,
    S_i=[t^r]sum_(j=0)^5 W_(n+j) on the actual wall i,
    mathscr R2=int_0^(pi/2)sin(r theta)
                       mathscr F(cos theta,sin theta)dtheta
                  +r(S1+sigma S2).                       (6.1)

Green's identity for a homogeneous degree-r polynomial V gives

    int sin(r theta)Delta_perp V=r[V(1,0)-cos(r pi/2)V(0,1)].

Here cos(r pi/2)=-sigma, proving the boundary sign. For p+q=r-2, direct
integration of sin(r theta)exp(i(p-q)theta) gives

    int_0^(pi/2) sin(r theta)zeta^p zetabar^q dtheta
       =r/[2(p+1)(q+1)]  if p,q are even,
       =0               if p,q are odd.                 (6.2)

Indeed r+(p-q)=2(p+1), r-(p-q)=2(q+1), and the exponential endpoints
are (-1)^(p+1), (-1)^(q+1). Since p+q is even these are all cases,
including p=q. This rule has no missing constant harmonic.

## 7. COMPLETE finite lower-load formula

Set Y=0 in P4 but retain Z from (4.3). Define

    F3=-q0 P3-q1 P2-q2 P1-q3 P0,
    F4=-q0 P4-q1 P3-q2 P2-q3 P1-q4 P0,
    T1=-sum_(j=0)^4 B1_(5-j)(P_j),
    T2=-sum_(j=0)^4 B2_(5-j)(P_j).                       (7.1)

For a monomial of F3 set

    K_(p,q)(a,e)= (e+i a)/[2(q+1)] if q is even,
                 (e-i a)/[2(p+1)] if q is odd.           (7.2)

The COMPLETE evaluated finite load is

    G_n(C)=1/n {
      sum_(p+q=n+4; p,q even) (F4)_pq/[2(p+1)(q+1)]
      +sum_(j=0)^4 sum_(p+q=n+j) (P_j)_pq
            [M_(6-j)(p,q;a)+i^j(-1)^q M_(6-j)(p,q;b)]
      +(n+5)(a T2-e T1)
      +sum_(p+q=n+3) (F3)_pq K_(p,q)(a,e)
    }.                                                   (7.3)

Every entry is fixed by (2.1)--(5.3) and the finite partition sums (3.2).
The only quadratures are the explicit accepted primitives (4.2). Thus (7.3)
is a complete finite formula, with no unlisted terms and no unevaluated
angular projection. It needs P0--P4; P5 is fully specified in (5.1)--(5.2).

To print the LOWER load separately, replace a7=b7=0 only in the DOUBLE SUM
in (7.3), leaving all other printed terms unchanged. Call the resulting
entire right-hand side L_n(C). Then

    G_n(C)=a7+b7+L_n(C),
    mathscr R2(Y=0)=n(n+6)h_n G_n(C).                   (7.4)

This is an explicit finite formula for all lower terms involving a2--a6,
b2--b6, the longitudinal derivatives, and the forced primitives.

For the proof of (7.2), put m=n+5 and E=I F3. Since sin(m pi/2)=sigma,

    P5=E+(T1-E(1,0))C_m+(T2-E(0,1)/sigma)H_m.

Its degree-r wall shift is a partial_Y P5(1,0)+e(-partial_X)P5(0,1)/sigma.
The target-value part is m(aT2-eT1). For c zeta^p zetabar^q in E, the
remaining part is 2q(e-i a)c when q is even, and 2p(e+i a)c when q is odd.
Substitution of c=(F3)_(p-1,q-1)/(4pq) gives (7.2). In particular the
apparent inverse denominator n+4 cancels. This proves equality of (7.3)
with the raw residual, including the complete n+5 section.

Only the first normal shift of P0=H_n can contain a7 or b7. It contributes
n a7 to S1/A and n b7 to S2/(sigma A). Hence their raw contribution is
n(n+6)A(a7+b7): the sign is a SUM and each normalized coefficient is one.

## 8. The new amplitude, normalized period, and C propagation

For j=n+4 define

    Lambda_j y=j(j+2)/(j+1)[tau y'+(tau'/2+(j+1)delta)y],
    c_(j,1)=j(j+2)tau/(j+1).

The source -Q0(yH_j) has cosine coefficient j(2tau y'+tau'y), whose
projection multiplier is (j+2)/[2(j+1)]. The two full wall shifts of yH_j
and its odd response contribute j(j+2)delta y. Therefore

    Lambda_(n+4)y_n=-n(n+6)h_n G_n(C).                    (8.1)

Define the period directly from the raw residual:

    P2_n(C)=int_0^L mathscr R2(Y=0)/[c_(n+4,1)h_(n+4)] ds
           =kappa2 int_0^L (w^2/tau)G_n(C) ds,
    kappa2=n(n+5)/(n+4).                                (8.2)

Here h_n/h_(n+4)=w^2. The complete solution is

    y_n(s)=h_(n+4)(s){D-kappa2 int_0^s (w^2/tau)G_n(C)},  (8.3)

where D is another arbitrary real constant. Periodicity is equivalent to
P2_n(C)=0. After division by kappa2 the highest-wall period is exactly
int(w^2/tau)(a7+b7), with coefficient one.

Changing C by eta changes z by eta h_(n+2). Its complete descendants through
n+5 are the accepted origin-m column, m=n+2, through m+3. This includes
its m+2 particular and harmonic C coefficient: (3.1) is the same inverse
without pure harmonic monomials, and the odd section is unique. Thus

    Delta mathscr R2=eta(n+2)(n+6)h_(n+2)F_(n+2),
    Delta G_n=eta(n+2)/(n w) F_(n+2),                    (8.4)
    Delta P2_n=eta O_(n+2)
       =eta(n+2)(n+5)/(n+4) int_0^L (w/tau)F_(n+2)=0 on D0. (8.5)

After division by kappa2 the change is eta(n+2)/n int(w/tau)F_(n+2).
The raw load is generally C-dependent; its PERIOD is C-independent on D0.

For a different periodic degree n+4 representative, add chi(s)H_(n+4) and
its complete odd response. The raw change is Lambda_(n+4)chi, so

    Delta[mathscr R2/(c_(n+4,1)h_(n+4))]
                         =(chi/h_(n+4))'.               (8.6)

This is the representative coboundary. Add it to (8.5) if the representative
change depends on eta; it has zero period. The same actual state is described
by y_n -> y_n-chi. A legal n+2 representative change likewise requires a
compensating change in z and all descendants; it never deletes (4.4)'s load.

The conjugating positive unit preserves this first unsolved raw row. Its
source and lower wall changes are Delta_perp V and -V on the rays, modulo
already-zero lower residuals. Their contributions cancel by Green's identity.

## 9. Proved all-n rational structure and lawful denominator set

Treat (4.2), all geometry functions and derivatives, w and C as coefficients
independent of n. Powers of tau in denominators are lawful since tau never
vanishes. The following is an indeterminate-n proof, not finite-sample
interpolation.

Use two sparse branches zeta^(n+j-b)zetabar^b and zeta^b zetabar^(n+j-b).
The low index is b=0,...,j-1, except that P0 has its two initial terms.
An inverse only increases both exponents; multiplication only increases
them. Coincident branches at n=2 must be ADDED, not discarded.

Common-denominator bounds for one branch, with Y=0 and arbitrary C, are:

| section | b=0 | b=1 | b=2 | b=3 | b=4 |
|---|---|---|---|---|---|
| P0,P1 | 1 | absent | absent | absent | absent |
| P2 | (n+1)(n+2) | n+1 | absent | absent | absent |
| P3 | (n+1)(n+2) | n+2 | n+1 | absent | absent |
| P4 | (n+1)(n+2)(n+3) | (n+1)(n+2)(n+3) | (n+1)(n+2) | n+1 | absent |
| P5 | (n+1)(n+2)(n+3)(n+4) | (n+1)(n+2)(n+4) | (n+1)(n+2)(n+3) | (n+1)(n+2) | n+1 |

Entries are sufficient factors, not asserted actual poles. For P2 the extra
factors are precisely (4.3). P3's particular sources have low exponent 0
or 1, so inversion adds n+2 or n+1; its harmonic values inherit P2's bound.
At P4, inversion sends low source index b-1 to b and adds n+4-b. For b=1
the source is the P2 harmonic; for b=2 its inherited factor is n+1; for
b=3 it has none. Its boundary values inherit P3 and the particulars. This
proves the P4 row. The same argument for P5 adds n+5-b, giving the last
row. Differentiating in s introduces no n denominator.

In the F4 projection only even b occur. At b=0 the source bound is
(n+1)(n+2)(n+3), and projection adds n+5. At b=2 the bound is
(n+1)(n+2), and projection adds n+3. At b=4 the source comes directly from
q4 P0, and projection adds n+1. In (7.2) a high exponent can remain in a
denominator only as n+1 or n+3; the apparent n+4 factor has canceled.
Every other term has the P4 common bound. Consequently put

    Dstar(n)=(n+1)(n+2)(n+3)(n+5).

The bracket n G_n(C) has denominator dividing Dstar, with simple factors
only. At C=0 its numerator vanishes at n=0: specialize the finite monomial
construction there, add coincident branches, use H0=0 and Z=0 from (4.3),
and inductively every section and residual is zero. All denominators before
division by n are nonzero at zero. Hence

    G_n(0)=P(n)/Dstar(n),
    G_n(C)=G_n(0)+C(n+2)/(n w)F_(n+2).                  (9.1)

The same denominator assertions hold for L_n. Thus the C=0 lower load has
lawful factors {n+1,n+2,n+3,n+5}; the explicit C column may additionally
have n. There is no n-2 pole, no n+4 pole and no required double pole.
The n+2 factor cannot be suppressed without further justification: both
exact indeterminate-n probes below retain it.

There is also a proved polynomial-degree bound. From (4.3), Z=O(n^2).
Two applications of (2.2) raise growth by at most two, inversion lowers it
by one, and a wall shift d raises it by at most d. Inductively each coefficient
of P_j is O(n^j) in this fixed sparse representation.
The bracket in (7.3) is O(n^6), whence G_n=O(n^5) and deg P<=9. This is
a universal upper bound. The probes give deg P=7; no universal sharpening
to seven is inferred from them.

## 10. n=2 and exact checks

At n=2 every exponent is nonnegative and every 4(p+1)(q+1) is nonzero.
Coincident exponent pairs from the two branches are summed before Cartesian
interpretation. The p=q terms are retained and projected by (6.2). If such
a term is odd-odd its projection vanishes by the proved integral identity,
not by deletion. No division by n-2 or separate H0 coefficient is used.
This establishes the endpoint for the same formula.

The program `reconstruct.py` implements the raw recursion first, then checks
the evaluated terminal formula independently. Arithmetic is exact in Q(i)(n)
with finite s-Taylor jets. Every mathematical run uses `pharos compute` at
the default tier. The probes are local coefficient jets, not asserted global
D0 geometries, and serve only to detect errors. The all-n claim rests on
the coefficient proof, not on those probes.

The separate Cartesian n=2 audit expands and merges complex monomials,
uses J=-Y partial_X+X partial_Y and explicit Q0--Q4 to check every PDE row,
and substitutes both graphs directly. Its terminal projection uses the
finite Cartesian X-antiderivative inverse: for c X^aY^b of degree r-2,
the projection divided by r is (-1)^(b/2)a!b!/r! for even b, and zero for
odd b. This follows from the alternating finite X-antiderivative expansion
and Green's identity and is independent of the complex projection code.

Both all-n probes and the n=2 Cartesian audit passed. The n=2 merged counts
are 2,2,4,6,7,8 for degrees n through n+5, versus unmerged tag counts
2,2,4,6,8,10. Its first and second source constant-angular coefficients
are -1899/8 and 896723/576, so these were demonstrably retained. The two
terminal implementations agree on G_2(0)=-1966327/16128 in that probe.
The final checker additionally compares its reconstructed first load with
the accepted explicit first load, and restores a nonconstant Y with its
complete odd response to check (8.1)'s normalization.

## 11. Limits and explicit remaining work

The finite formula, rational bound, highest-wall normalization, all retained
amplitudes, C propagation and representative coboundary have been derived.
No unspecified lower-load terms remain. A fully coefficient-expanded generic
partial-fraction numerator has not been printed, and the stronger degree-seven
bound seen in the probes is unproved. Those are simplification tasks, not
missing terms in (7.3).

There is no claimed nonzero second period on an allowed geometric family,
no formal-to-actual realization, no counterpair, and no new uniqueness claim
on D0. No native acceptance is claimed or requested. The final exposure,
source hashes, actual check outputs and freeze time are separate artifacts.
