# Both original conormals and the complete surviving source comparison

Complete B11 proof attempt, Sections 7--12, continuing the preceding body.
The literal formulas are unchanged; Section 14 supplies the complete
degree-five, F4, F6, both-wall and derivative-matrix reconstruction.
No new physical source is prescribed, and no regular-C endpoint theorem
is applied at C(0)=0.

## 7. Exact original-source conversion and finite-jet current powers

Let q_i=partial_(nu_i)U_i on its own original wall. The zero trace on
wall1 gives grad U_1=U_Y grad(Y-f_1) there. The inverse tube metric and
U=h^-1/2 W give the exact conormal formula

 q_1=mu_1 W_Y(s,r,f_1(s,r)),
 mu_1=h^-1/2 sqrt(1+f_(1,r)^2
             +h^-2[f_(1,s)+tau(r+f_1 f_(1,r))]^2).         (7.1)

Wall2 uses the defining function X+f_2(s,Y), giving

 q_2=mu_2 W_X(s,-f_2(s,r),r),
 mu_2=h^-1/2 sqrt(1+f_(2,r)^2
             +h^-2[f_(2,s)+tau(r+f_2 f_(2,r))]^2).         (7.2)

Each h is evaluated on its wall. These multipliers are real positive
and equal one at r=0; the signs are those of the actual normals into
own fluid. Equations (7.1)--(7.2), together with the finite reconstruction
in PROOF Section2, are a complete map from the normal tower to each
original conormal source. Both walls, all tangential derivatives, all
particular sections and the entire graph substitutions are retained.

At a positive even degree j, the new z_j H_j contributes first
j z_j r^(j-1) on wall1 and -j(-1)^(j/2)z_j r^(j-1) on wall2.
Every other term of this coefficient involves earlier coordinates and
their finite derivatives. On a nonzero-twist component reduce those
derivatives by (6.1), with all their geometric coefficients retained.
This gives exactly a_i=P_i Z for the odd conormal coefficient vectors,
with P_i real lower triangular and diagonal j or -j(-1)^(j/2).
Interior invertibility and equality of the two-phase ranks follow.
There is no statement that P_i or P_i^-1 stays bounded at0. Independently
of that divided representation, (7.1)--(7.2) show directly that all lower
conormal coefficients are flat at0 whenever the corresponding lower
sections are flat.

On I the accepted zero-arc sections, with the arbitrary successor kept,
are

 W_n=A H_n, W_(n+1)=-nA[a C_(n+1)+e H_(n+1)],
 W_(n+2)=R2 P H_n+n[-b+(n+1)ae]A C_(n+2)+Z H_(n+2),
 P=-[A''+(k^2+K/4)A]/[4(n+1)].                          (7.3)

These are the sections in accepted13151, not a leading-harmonic
replacement for the complete field. Substituting them into (7.1)--(7.2)
proves (S6): all other coefficients at these orders are real multiples
of A. There is no extra A' term; the exact trace-normal identity has
already included the longitudinal part of the wall normal.

For q=sum_l a_l r^l, direct multiplication gives

 Im(conj(q)q_r)=sum_(i<j)(j-i)Im(conj(a_i)a_j)r^(i+j-1),
 Im(conj(q)q_s)=sum_(i,j)Im(conj(a_i)a_j')r^(i+j).         (7.4)

The coefficients at n-1,n are collinear. At n-1,n+1, use
Im(conj(A)P)=-w'/[4(n+1)]. The original conormal determinants are

 D_1^(n)=Im(conj(a_(1,n-1))a_(1,n+1))
       =n(n+2)Im(conj(A)Z)-n^2 w'/[4(n+1)],
 D_2^(n)=Im(conj(a_(2,n-1))a_(2,n+1))
       =-n(n+2)Im(conj(A)Z)-n^2 w'/[4(n+1)].             (7.5)

Twice these give the transverse coefficient (S7). The longitudinal
coefficient is n^2w on BOTH walls. For M>=2, writing
w=s^(M-1)b_*(s), b_*(0)=omega, gives

 [r^(2n-2)]Im(conj(q_i)q_(i,s))
                         =n^2 omega s^(M-1)+O(s^M),
 D_1^(n)+D_2^(n)=-n^2(M-1)omega s^(M-2)/[2(n+1)]
                                                    +O(s^(M-1)). (7.6)

For M=1 use the exact sum -n^2 b_*'/[2(n+1)]. Their difference is
2n(n+2)Im(conj(A)Z), with no assumption on Z(0). At0 the whole
coefficient equations remain true modulo flat functions from lower
states on the positive side. Thus their printed leading Taylor
coefficients are those of the actual sources on both sides.

After the constant phase rotation in Section5, the derivatives of
Im A of orders below M vanish and its M-th derivative is beta M!.
The conormal multipliers at order n-1 are exactly n and -n sigma;
lower contributions are flat. Their squares prove (S8). Equivalently,
using actual, unnormalized wall derivatives, the determinant of
partial_r^(n-1)q_i and partial_s^M partial_r^(n-1)q_i at (0,0) is

        ((n-1)!)^2 n^2 (M-1)! omega !=0.                 (7.7)

This is a finite-jet original-source consumer with its full new
endpoint vanishing power. It is not a selected-coefficient application
of whole-field finite order: its nonflatness was proved using the
singular equation itself.

There is an important ordering distinction. When M is large, the actual
Z term in (7.5) may contribute to the total current at a lower total
degree than s^(M-1)r^(2n-2). Neither (7.6) nor (7.7) declares the shown
term to be the first TOTAL jet of the full source/current. It is the
specified normal coefficient and tangential jet, which suffices for
the asserted determinant restriction.

For distinct origins, subtract A_m L_n A_n from A_n L_m A_m. Their
potential difference is (m-n)[(n+m+4)B+D'/2], and their first-derivative
terms split into (n+m+4)D W_nm/2+(m-n)D Q'/2. This gives the entire
forced law (S9), with no term discarded. Multiplication by the actual
real conormal factors c_(i,n)c_(i,m) preserves it. Formula (7.4) gives
the two mixed current coefficients in the statement. Taking the first
Taylor powers of A_n,A_m proves the claimed orders for Q and, when
they differ, W_nm. If the powers agree, that Wronskian coefficient
cancels and is not used as a rank test. The transverse Q term survives.

## 8. Entire order-four load, without deleting its order-two state

This explicit base case also explains why the n=4 endpoint argument
cannot simply set its lower source to zero. On a selected nonzero
component put u=z_2, v_geo=(f-b)/2, V0=k^2+K/4 and

 xi1=x'-tau y, xi2=y'+tau x,
 eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
 S=x xi2+y xi1, E0=x xi1-y xi2, T0=x eta2+y eta1,
 F_H=u''-4tau^2 u, F_C=-2(2tau u'+tau'u),
 P=-[u''+(V0-4tau^2)u]/12,
 Q=(2tau u'+tau'u)/6,
 J2=2(v_geo+3ae)u.                                      (8.1)

The complete lower sections are

 W2=u H2, W3=-2u(a C3+e H3),
 W4=R2(PH2+QC2)+J2 C4+z4 H4.                            (8.2)

The actual homogeneous row T2u=0 implies Q=-delta u, so both ray
values hold. To retain the entire fifth section set

 Da=(au)'-3tau eu, De=(eu)'+3tau au,
 Ua=(au)''-9tau^2 au-3[2tau(eu)'+tau'eu],
 Ue=(eu)''-9tau^2 eu+3[2tau(au)'+tau'au],
 SplusC=2(Ua+V0 au)+yF_H-xF_C+xi2 u'
                                  +2tau xi1 u+(Ky+eta2)u/4,
 SplusH=2(Ue+V0 eu)-xF_H-yF_C-xi1 u'
                                  +2tau xi2 u-(Kx+eta1)u/4,
 SminusC=-yF_H-xF_C-xi2 u'+2tau xi1 u-(Ky+eta2)u/4,
 SminusH=-xF_H+yF_C-xi1 u'-2tau xi2 u-(Kx+eta1)u/4,
 P5=R2(SplusC C3+SplusH H3)/16
                         +R2^2(SminusC C1+SminusH H1)/24,
 T1=2[(-c+3eb-3a^3)u-aP],
 T2w=2[(-g-3af-3e^3)u-eP],
 W5^0=P5+[T1-P5(v_1)]C5+[-P5(v_2)-T2w]H5,
 W5=W5^0-4z4(a C5+e H5),
 Z1=SplusH/2-SminusH/6-5T2w,
 Z2=5T1-SplusC/2-SminusC/6.                              (8.3)

The last response is part of the actual state, not a freely suppressed
column. The complete degree-six lower-wall difference and source are

 Sigma=2(d_1-d_2)u+12(a^2b-e^2f)u-6(ec+ag)u
       +2ae(a^2+e^2)u+2P(b-f)-6J2(a^2+e^2)+aZ1-eZ2,
 VJ=J2''+(V0-16tau^2)J2,
 Zop=xUa-yUe+xi1 Da-xi2 De+[(Kx+eta1)a-(Ky+eta2)e]u/4,
 G=xyF_H+S u'+7tau E0 u+Kxy u/4+T0 u/4+5xi1xi2 u/12
                     +(7/2)(2tau u'+tau'u)(x^2-y^2),
 F4=6[Sigma-VJ/10+Zop/5+G/15],
                (24/5)T4 z4=-F4.                       (8.4)

These are the complete n=2 raw formulas of accepted352e15, specialized
with every summand retained; applying the polynomial identities of
PROOF Section2 gives the same result. The zero cosine mode is included:
its projection against sin(6theta) is 1/3. There is no singular n-2
denominator. At0 the Taylor quotient is F4=(4/5)L2u, but (8.4), not
that quotient, must be used before dividing by tau on the positive side.

In the n=4 rank-two endpoint test u is flat at0 and can be nonzero on
the right. The proof did not infer F4/tau small. It annihilated the
complete one-dimensional lower phase state on a component, then used
the other lower phase and the exact identity (6.3). Thus every term of
(8.4) was present before the legitimate constant-phase cancellation.

### 8.1. The separate actual distinct-origin (2,4) exclusion

This argument is not an application of the same-origin rank test.
Suppose the two actual real phases, after a single constant phase
rotation, have first nonzero sections at2 and4 on I. Then
z2=a(s) is real on I, and z4=c(s)+i b(s), with a,b nonzero real
leading amplitudes of those two actual phases. The real c is its entire
actual forced coefficient, not prescribed zero. The leading equations
are L2 a=0 and L4 b=0. Section4 proves that a and b have finite orders
u and v at0. Therefore

    Delta=Im(conj(z2)z4)=ab
         =a_u b_v s^(u+v)+O(s^(u+v+1)), a_u b_v!=0       (8.5)

on I. Its actual smooth extension has the same nonzero finite Taylor
coefficient, and so Delta is nonzero throughout a sufficiently small
positive punctured interval. In particular z2 is nonzero there.

On every nonzero-twist component, the COMPLETE rows (8.4) reduce to
z2'=alpha2 z2, z4'=alpha4 z4+b42 z2 with a real b42. The latter
coefficient contains every term of F4; the reduction is valid because
all derivatives of z2 are real multiples of z2. Differentiation gives
Delta'=(alpha2+alpha4)Delta, while (|z2|)'=alpha2 |z2|.
Consequently

    3Delta'/Delta-8(|z2|)'/|z2|=tau'/tau,
    Delta^3=c_J tau |z2|^8, c_J!=0.                     (8.6)

The equality is an integer-power identity; |z2|^8=(conj(z2)z2)^4 is
smooth up to every endpoint. On an adjacent component the right side
is flat at0 since tau is flat and z2 is bounded. Equation (8.5) makes
Delta^3 nonflat, a contradiction. On a complete component with positive
endpoints a,b sufficiently near0, (8.6) instead gives Delta(a)=Delta(b)=0,
contradicting its nonvanishing on the positive punctured neighborhood.
The same zero-set dichotomy as PROOF Section6 guarantees one of these
cases. This proves the distinct-origin (2,4) exclusion.

Combining it with the same-origin n=2,4 test exhausts all possible
two-dimensional physical phase filtrations whose origins are both at
most4. Hence at least one actual real phase must first appear at degree
at least6. Origins (2,m), (4,m), or (n,m) with m>=6, and same-origin
rank two at n>=6, remain separate alternatives. Their lower forcing
does not cancel from every relevant determinant.

### 8.2. The common first-block flat-current necessity

In fact the same COMPLETE first two rows force all three quantities
w2=Im(conj(z2)z2'), w4=Im(conj(z4)z4') and Delta=Im(conj(z2)z4)
to be flat at0. This explains their common obstruction without treating
the later distinct-origin test as an instance of the same-origin test.

The first row is homogeneous, so w2 is zero wherever tau!=0. Such
points approach0. A smooth function with a first nonzero Taylor term
cannot have those zeros, proving w2 flat. If Delta were nonflat, it
would be nonzero on the small positive punctured interval. The complete
two-row calculation (8.6) would apply on every component there, regardless
of its values on I. The adjacent/complete-component argument in
Section8.1 would force flatness or an interior-neighborhood zero, a
contradiction. Thus Delta is flat too.

Suppose w4 were nonflat. Then z4 has a nonflat Taylor coefficient; choose
a constant phase so its real part has a finite first nonzero coefficient
and hence is nonzero on the positive punctured interval. The ratio of
its imaginary and real parts has derivative w4/(Re z4)^2 and is strictly
monotone there. On a component with z2 identically zero, the homogeneous
T4 row would give w4=0, impossible. Otherwise z2 has one fixed phase
on that component. In its phase basis write f=Re z2, g=Im z4. Its
entire lower forcing is a real multiple of f, so T2f=T4g=0. The
function g cannot vanish identically since w4!=0, and (6.3) gives
g^3=c_J tau f^5. At an adjacent endpoint this forces g flat; then
w4=Re(z4)g'-g(Re z4)' is flat, a contradiction. At two positive
component endpoints it gives two zeros of g, contradicting the strictly
monotone phase ratio. This proves w4 flat. The complete original F4
was reduced, not removed, in taking its imaginary part in this basis.

For the source assertion in (S5b), a smooth complex germ z with nonflat
Taylor series and flat Im(conj(z)z') has one constant real phase in its
entire Taylor series. Indeed rotate its first nonzero coefficient to
be real, at order p. If its imaginary series had a first nonzero term
at order q>p, the current would have nonzero leading coefficient
(q-p) times the product of those two coefficients at degree p+q-1,
contradicting flatness. Apply this separately to z2 and z4 when their
series are nonzero. Flat Delta makes the two lines agree if both are
nonflat; if one is flat the other determines the line. Every coefficient
of W2,W3,W4,W5, and hence of a_(i,1),a_(i,2),a_(i,3),a_(i,4), is a real smooth
linear differential expression in z2,z4. Real operations preserve that
common line modulo flat germs. This proves the source-jet conclusion
on both walls and retains every forced lower derivative. No statement
is made that these source functions have constant phase off the endpoint
or that the higher complete source has rank one.

## 9. First full surviving source: n=6

At n=6 there are two lower coordinates u=z2 and v=z4. Keep the full
W2,...,W5 in (8.2)--(8.3), including v and its entire odd response.
The degree-six and degree-seven particular sections with z6=0 are
exactly

 Gcal6=-Q0 W4-Q1 W3-Q2 W2,
 W6^0=P6 Gcal6+[-S_(1,6)-(P6Gcal6)(v_1)]C6,
 Gcal7=-Q0 W5-Q1 W4-Q2 W3-Q3 W2,
 W7^0=P7 Gcal7+[-S_(1,7)-(P7Gcal7)(v_1)]C7
                   +[-S_(2,7)-(P7Gcal7)(v_2)]H7/sin(7pi/2). (9.1)

Each S in (9.1) is the full finite binomial sum (2.2), using W6^0
where needed. The complete first surviving load is the following
single finite expression:

 F6=Pi8[-Q0 W6^0-Q1 W5-Q2 W4-Q3 W3-Q4 W2]
                           +8[S_(1,8)^0-S_(2,8)^0].       (9.2)

The superscript means use W2,...,W7^0, not a truncated wall sum.
Formula (2.2) expands it with all graph coefficients up to degree7.
Equations (2.1), (2.2), (8.1)--(8.3), and (9.1)--(9.2) are a
checkable finite recurrence for EVERY coefficient of F6. It uses at
most derivatives through order6 of u and order4 of v before projection,
with the actual curvature, twist, k and wall coefficients. No remainder
or unknown forcing is hidden in its definition. Adding A=z6 restores
A H6 and -6A(a C7+e H7); their combined residual is K6 T6 A,
K6=48/7. The degree-eight free harmonic z8 has no contribution here.

For a completely explicit finite rule for the reduced b coefficients,
write (8.4) as a sum of real coefficient functions times u^(a) and
(9.2) as sum p_a u^(a)+sum q_a v^(a), with finite sums. Let

 d_0=1, d_(a+1)=d_a'+alpha2 d_a,
 b42=-[sum (coefficient of u^(a) in F4)d_a]/(K4 tau),
 B4=[[alpha2,0],[b42,alpha4]],
 e_(u,0)=(1,0), e_(v,0)=(0,1),
 e_(h,a+1)=e_(h,a)'+e_(h,a)B4,
 (b62,b64)=-[sum p_a e_(u,a)+sum q_a e_(v,a)]/(K6 tau).   (9.3)

This is the full forcing map in (S10). Coefficients involving tau may
be divided only at interior component points. Derivatives of these
coefficients are included in the recurrence. It is not a uniform
endpoint estimate or a replacement by principal coefficients.

Set Delta=Im(conj(u)v), D26=Im(conj(u)A), D46=Im(conj(v)A).
Differentiate them using the three COMPLETE rows (S10). The results are

 Delta'=(alpha2+alpha4)Delta,
 D26'=(alpha2+alpha6)D26+b64 Delta,
 D46'=(alpha4+alpha6)D46+b42 D26-b62 Delta,
 w_A=-b62 D26-b64 D46.                                  (9.4)

All off-diagonal source terms are visible. The conormal matrices from
Section7 have determinants8 and -8 on the u,v block. Thus the two
ORIGINAL lower-source determinants are 8Delta and -8Delta, proving
(S11). Rank transfer makes Delta nonzero on every component under
consideration. The actual lower coefficients and their conormals are
flat at0; hence these nonzero determinants are flat there. The law
integrates exactly on each component to

 Delta_i(s)=Delta_i(s_*)|tau(s_*)|/|tau(s)|
                    exp(-8 int_(s_*)^s delta/tau).        (9.5)

No component constant is required to agree with a different component.

For completeness, the ORIGINAL transverse and longitudinal currents on
each wall have the following lowest possible normal coefficients:

 Im(conj(q_i)q_(i,r))=2Delta_i r^3+O(r^4),
 Im(conj(q_i)q_(i,s))=-2(delta/tau)Delta_i r^4+O(r^5).     (9.5a)

Indeed a_(i,1)=2u, a_(i,2) is a real multiple of u, and
a_(i,3)=c_(i,4)v+p_i u with c_(1,4)=4,c_(2,4)=-4 and real p_i after the COMPLETE
interior lower reduction. All lower current terms therefore vanish.
The r^3 transverse term is 2Im(conj(a_(i,1))a_(i,3)). The r^4
longitudinal term is
Im(conj(a_(i,1))a_(i,3)'+conj(a_(i,3))a_(i,1)')
=(alpha4-alpha2)Delta_i=-2(delta/tau)Delta_i.
Derivatives of p_i and the complete b42 source multiply |u|^2 and are
real, so their cancellation here has been accounted for. By the direct
undivided conormal map, this coefficient extends as a smooth flat
function at0. This assertion concerns the product in (9.5a), never a
separate bound on delta/tau.

The first-two-row identity Delta^3=c_J tau |u|^8 also follows here
by exactly the calculation in (8.6). In the n=6 same-origin case both
Delta and u are flat at0, so it supplies a necessary relation without
the nonflat determinant contradiction used in Section8.1.

Since u,v are independent real columns, A=x_0u+y_0v uniquely with
x_0=-D46/Delta,y_0=D26/Delta. The complete coordinate equations are

 x_0'=(alpha6-alpha2)x_0+b62-b42 y_0,
 y_0'=(alpha6-alpha4)y_0+b64.                             (9.6)

Direct multiplication gives

 Im(conj(A)A')
 =Delta[x_0y_0'-y_0x_0'+(alpha4-alpha2)x_0y_0-b42 y_0^2]
 =Delta(x_0 b64-y_0 b62).                                (9.7)

Thus (9.7) evaluates the proposed comparison, rather than merely
pointing to division by a flat function. In the actual same-origin
branch w_A=s^(M6-1)(omega+O(s)), omega!=0. A flat Delta cannot make
the right side small because its COMPLETE coefficient is exactly
w_A/Delta. For every integer N>=0,

 |s|^N |x_0 b64-y_0 b62| -> infinity                     (9.8)

along the relevant component points tending to0. To check this claim,
use |w_A|>=c |s|^(M6-1) and flatness |Delta|<=C_L|s|^L with
L>N+M6-1, increasing L once more if necessary. The constants are
for the fixed actual smooth fields, not chosen uniformly over pairs.

On the other hand, the undivided row gives the FULL source identity

    Im(conj(A)F6)=-K6 tau w_A
            =-(48/7)tau s^(M6-1)(omega+O(s)).             (9.9)

Both sides are flat at0. In fact F6 itself is flat, since every earlier
section is flat and its finite construction is smooth before division.
Equations (9.8)--(9.9) are compatible. They exhibit the precise
amplification and compensating source left by this method. They do NOT
construct such a physical pair or prove that the necessary conditions
are jointly realizable by a complete physical solution. They also do
not supply an opposite bound on any actual source quantity.

For n>6, the same complete finite construction yields the exterior-square
minor equation D'=B_<n D+D B_<n^T for the actual lower phase matrix,
and the last current row is always
K_n tau w_n=-Im(conj(z_n)F_n). All source coefficients remain those of
(2.1)--(2.5), (6.1). At least one lower conormal minor must be nonzero
on each relevant component, but every such minor is flat at0. No claim
that a particular two-row minor stays nonzero is made beyond the n=6
case, where there are exactly two lower rows.

## 10. The full original relative source and why it adds no opposite bound

This paragraph records the global source accounting without importing
the regular-C small-radius estimates or reusing them as another physical
constraint. Let U_i^0 be zero in D_i and equal U_i in G_i. Zero wall
trace gives U_i^0 locally H^1. Integration by parts against a compact
smooth test function gives

 (Delta+k^2)U_i^0=q_i delta_(Gamma_i).

The sign is plus because the exterior-domain boundary normal is -nu_i.
Set w_rel=U_1^0-U_2^0 and S=q_1 delta_(Gamma_1)-q_2 delta_(Gamma_2).
Equal data give w_rel=0 outside a ball, so it is compactly supported
and Lw_rel=S, L=Delta+k^2. In hidden common fluid its value is U_1-U_2;
it is not declared zero. In a one-material/other-fluid region it retains
the corresponding own field. This zero extension asserts no PDE in
material for either original field.

For any smooth cutoff chi_R near gamma(0), the EXACT equation is

 L(chi_R w_rel)=S_R+f_R,
 S_R=chi_R S,
 f_R=2 grad chi_R dot grad w_rel+(Delta chi_R)w_rel.        (10.1)

For every entire Helmholtz test phi, distributional integration by parts
gives <S_R,phi>=-<f_R,phi>. Also <S,phi>=0, hence the complete
complementary original source S_R^out=(1-chi_R)S obeys

    <S_R^out,phi>=-<S_R,phi>.                            (10.2)

Both annular commutator terms and all hidden-fluid values are present.
With plane tests exp(-ik omega dot(x-gamma(0))), (10.2) says the exact
radiation columns of the complementary source are the negatives of the
local columns, for each of the two real phases. Their four-column Gram
matrix is [[G_R,-G_R],[-G_R,G_R]], with the actual full local Gram G_R.
This equality is independent of the order M and supplies compensation,
not an independently smaller complementary source.

The accepted regular-C moments involving A(0),A'(0) have a determinant
proportional to w(0); this quantity is zero here whenever M>1. It would
be invalid to obtain a new full-radiation exponent by replacing w(0)
with omega and shifting its power of R. The arbitrary actual Z and
later sections can contribute at earlier TOTAL orders, as (7.5) shows.
The valid new powers computed here are the specified conormal coefficients
and mixed tangential-normal determinants (7.6)--(7.7). A new radiation
asymptotic would have to apply the ENTIRE maps (2.1)--(2.4), (7.1)--(7.2)
through the required total degree before taking a limit; none is assumed.
Even if such a local moment were nonzero, (10.1)--(10.2) already retain
its exact original-source and commutator compensation.

## 11. Optional exact straight-arc check and retained resonances

If the original arc is straight, x=y=0, the actual definitions give
D=-C' and V=k^2 C. Hence M_r=r+2 and

 L_r u=C u''-(r+1)C'u'
           +[(r+1)(r+3)B-(r+1)C''/2+k^2 C]u.             (11.1)

The full recurrence (S2) still includes every derivative of B,C and
the source. No value of these functions is freely prescribed. As an
exact CONDITIONAL subcase only, if the actual functions also obey
C=c1 s and B=0 on I, then (11.1)/c1 is
s u''-(r+1)u'+k^2 s u. Its homogeneous recurrence is

    j(j-M_r)u_j+k^2u_(j-2)=0, u_(-1)=u_(-2)=0.           (11.2)

Here M_r=r+2 is positive even. Before j=M_r all odd coefficients
vanish, and the even recurrence gives

 rho_r=c1*k^(M_r)/[4^(M_r/2-1)((M_r/2-1)!)^2] !=0.       (11.3)

Indeed u_(2h)=k^2 u_(2h-2)/[2h(M_r-2h)] for 1<=h<M_r/2;
the resonance is c1 k^2 u_(M_r-2). This evaluates its ENTIRE coefficient
in that exact subcase. The scalar smooth kernel has dimension one and
order M_r. It forbids same-origin rank two at every r in that subcase,
while still leaving different physical normal origins. It does not
realize the subcase geometrically or conclude a general pair exclusion.

## 12. Result of the complete comparison

The paid implication is the singular smooth-domain/resonance restriction
and the extension of the actual lower-source rank theorem to simple-C
endpoints, including same-origin n=2 and n=4 and the separately proved
distinct-origin (2,4) exclusion. The first remaining actual
block n=6 is fully displayed in (8.1)--(9.3), its original conormal
determinants in (9.4)--(9.5), and its evaluated comparison in (9.7)--(9.9).
An exclusion of that block requires an independent restriction on this
full forced source or on its complete geometry. Such a restriction has
not been proved. Other different later origins remain independently possible
under these necessary conditions. General N/X/CB/SC remain OPEN.
