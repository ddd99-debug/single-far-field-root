# Complete delayed Q=3 source functional and a surviving mixed-wall coefficient

Stage11 author stage11b, round02. PHAROS. AUTHOR_UNVERIFIED.
Classifications NEW_IDENTITY and NECESSARY_CONSTRAINT. This is separate
from the frozen finite-order-zero STATEMENT/PROOF. The final general
two-origin exclusion is not proved here. No native fact is asserted.

The accepted inputs are e134fee5ad2d6fa8 and 2c98210dc59fde04 for the
actual entrance and phases, and the exact tube algebra in 5c672a0e2a039ba2.
The complete A/round01/DERIVATION.md, all655 lines, and Main02/Main04 were
read as UNVERIFIED source advice. Their raw algebra is reconstructed
below. Their periodic nowhere-zero inverses and D0 assumptions are not
used at this zero. No conclusion of frozen B02 is a fact premise here.

## 1. Actual geometry, simple-zero units, and both intermediate inverses

Fix the original k>0, d in S^2 and unit incident plane exp(ik d dot x).
Let D_1,D_2 be the original nonempty bounded smooth CB obstacles with
connected own exteriors, actual sound-soft fields U_i=p+s_i and full
FF4 far fields F_i. Let E be their unbounded common exterior component.
Suppose an exposed smooth closed curve gamma lies on both complete
walls and the normals nu_1,nu_2 are orthogonal along it. Orient arclength
s by T=nu_1 cross nu_2, put e_1=nu_2,e_2=nu_1, and define

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In Phi(s,X,Y)=gamma(s)+X e_1+Y e_2 the actual walls are

    (X,Y)=(r,f_1(s,r)), (-f_2(s,r),r),
    f_i(s,r)=sum_(a>=2) f_(i,a)(s) r^a,

where the notation means finite Taylor expansions whenever used, with
factorials included. Write a=f_(1,2),e=f_(2,2),b=f_(1,3),f=f_(2,3),
delta=b+f. All wall coefficients through9 will enter; none is dropped.

Select a simple twist zero at s0 and put t=s-s0. Suppose

    tau=t kappa(t), kappa(0)!=0,
    delta(0)/kappa(0)=-P/6,

where P is a positive odd integer not divisible by3. This is the
reduced denominator Q=3 allowed by the accepted simple-zero arithmetic.
Set, by removable division,

    mu=delta/tau+P/(6t), M(t)=integral_0^t mu,
    alpha_j=[P(j+1)/3-1]/2,
    m_j(t)=|kappa(t)|^(1/2) exp((j+1)M(t)).            (1.1)

Here j is an even positive integer and m_j is a smooth nonzero unit,
whether or not alpha_j is an integer. The undivided transport is

    T_j z=tau z'+[tau'/2+(j+1)delta]z,
    K_j=j(j+2)/(j+1).

Direct differentiation, without a fractional power across zero, gives

    T_j z=f0  <=>  t(m_j z)'-alpha_j(m_j z)=m_j f0/kappa.           (1.2)

For a real number beta which is NOT a nonnegative integer, define
S_beta on a smooth germ g by the following explicit formula. Choose
an integer N>=0 with N>beta and write
g=sum_(r=0)^N g_r t^r+t^(N+1)H(t). Then

    S_beta g=sum_(r=0)^N g_r t^r/(r-beta)
                +t^(N+1)integral_0^1 u^(N-beta)H(ut)du.            (1.3)

All denominators are nonzero. Every t derivative of the integral
converges. Integration of the u derivative of
u^(N+1-beta)H(ut) proves (t d/dt-beta)S_beta g=g.
A homogeneous solution on each side is a constant times |t|^beta.
Unless beta is a nonnegative integer it cannot have a nonzero smooth
extension at zero. Thus (1.3) is the UNIQUE smooth solution and is
independent of N. When beta<0 is an integer the same uniqueness holds.
For the two uses below beta is nonintegral and positive.

For nonintegral alpha_j define the complete smooth inverse

    I_j^sm f0=m_j^(-1) S_(alpha_j)(m_j f0/kappa).      (1.4)

It solves the full T_j equation. No right-side term is omitted and
there are no free smooth constants in this inverse.

If the actual far fields agree, accepted jet entrance and finite order
give a nonzero leading section A H_n, with H_n=Im(X+iY)^n, for every
nonzero real phase. The undivided leading equation gives

    n=6r+2, r>=0, alpha_n=Pr+(P-1)/2 in Z_{>=0},
    A=c t^alpha_n/m_n, c a nonzero real constant.       (1.5)

The smooth homogeneous kernel across the zero is one-dimensional:
the two side constants must match their alpha_n-th derivatives.
This also proves that the generator is nonzero on both punctured
halves. We normalize c=1 in the calculation below, restoring it by
linearity for an actual phase. This does not change the physical
incident coefficient. At n+2,n+4 the exponents are alpha_n+P/3 and
alpha_n+2P/3, both nonintegers, so (1.4) applies uniquely. At n+6
the exponent beta_n=alpha_n+P is a nonnegative integer.

## 2. Full smooth polynomial recursion through degree n+8

Put rho=xX+yY, h_tube=1-rho, Kc=x^2+y^2,
Jrot=-Y partial_X+X partial_Y, D=partial_s-tau Jrot,
xi1=x'-tau y, xi2=y'+tau x,
eta1=xi1'-tau xi2, eta2=xi2'+tau xi1,
beta=D rho=xi1 X+xi2 Y and Dbeta=eta1 X+eta2 Y.
The real unit W=h_tube^(1/2)U preserves both actual wall zeros.
The metric calculation in accepted5c, with no division by tau, gives
the exact gauged operator

    Delta_perp+D(h_tube^(-2)D)+k^2+Kc/(4h_tube^2)
                        +Dbeta/(2h_tube^3)+5beta^2/(4h_tube^4).

Its normal-degree-a term outside Delta_perp is

    Q_a=(a+1)rho^a D^2+a(a+1)rho^(a-1)beta D
        +(a+1)Kc rho^a/4+a(a+1)rho^(a-1)Dbeta/4
        +5a(a-1)(a+1)rho^(a-2)beta^2/24+k^2 1_(a=0).              (2.1)

Zero-prefactor terms are removed before negative powers are read.
This follows by expanding the three smooth powers of 1-rho. In
particular the full two new degrees, in addition to Q0--Q4 from (2.1),
are

    Q5=6rho^5 D^2+30rho^4 beta D+(3/2)Kc rho^5
            +(15/2)rho^4 Dbeta+25rho^3 beta^2,
    Q6=7rho^6 D^2+42rho^5 beta D+(7/4)Kc rho^6
            +(21/2)rho^5 Dbeta+(175/4)rho^4 beta^2.                 (2.2)

No higher operator degree can enter the final degree n+6 PDE source.
Write H_j=Im(X+iY)^j and C_j=Re(X+iY)^j for all j>=0; H_0=0.

Use UNNORMALIZED real arrays V_j for the homogeneous section W_(n+j).
On the unit transverse circle its value is

    sum_q [c_(j,q)cos((n+q)theta)+s_(j,q)sin((n+q)theta)].

For j=0 use q=0 with pair (0,A); for j=1 only q=1; for j>=2 allow
q=2-j,4-j,...,j. The homogeneous extension has degree n+j. A missing
pair is zero. Equal signed modes are added as polynomials, and a zero
sine mode is zero. This is the complete polynomial at that degree,
not a truncation in physical angular modes.

Because the arrays are unnormalized, D acts on a pair by

    T_q(c,s)=(c'-tau(n+q)s, s'+tau(n+q)c).             (2.3)

There is NO A'/A in (2.3), and every array stays smooth at the zero.
Multiplication by uX+vY acts by

    q+1: ((u c-v s)/2, (v c+u s)/2),
    q-1: ((u c+v s)/2, (-v c+u s)/2).                (2.4)

Let Qhat_a be (2.1) with rho,beta,Dbeta replaced by these multiplication
maps for (x,y),(xi1,xi2),(eta1,eta2), respectively, and D by (2.3).
The printed operator order is retained; derivatives act on all lower
forced functions and every coefficient to their right.

For integers j<k and 1<=h<=k-j define the following FINITE wall sums:

    D_(j,q,h)(n)=sum_(v=0)^h (-1)^(h-v)
          binom(n+(j+q)/2,v) binom((j-q)/2,h-v),
    A_(i,m,h)=sum_(a1+...+ah=m; a_l>=1) product_l f_(i,a_l+1),
    U_(1,k)=sum_(j=0)^(k-1)sum_q sum_(h=1)^(k-j)
       A_(1,k-j,h)D_(j,q,h)
       [cos(h pi/2)c_(j,q)+sin(h pi/2)s_(j,q)],
    U_(2,k)=sum_(j=0)^(k-1)sum_q sum_(h=1)^(k-j)
       A_(2,k-j,h)D_(j,q,h)
       [cos((q+h)pi/2)c_(j,q)+sin((q+h)pi/2)s_(j,q)].              (2.5)

Binomial coefficients mean the finite falling-factorial formula; an
empty composition sum is zero. The two actual wall shifts are U_(1,k)
and sigma_n U_(2,k), sigma_n=(-1)^(n/2). For all k<=8 this includes
all actual wall coefficients needed through9.

Given the lower sections and specified even free sine coordinates,
construct each next section by

    G_j=-sum_(a=0)^(j-2) Qhat_a V_(j-2-a),
    (p^c_(j,q),p^s_(j,q))=(G^c_(j,q),G^s_(j,q))
                              /[(j-q)(2n+j+q)], q=2-j,...,j-2,
    (c_(j,q),s_(j,q))=(p^c_(j,q),p^s_(j,q)), q<j,
    c_(j,j)=-U_(1,j)-sum_(q<j)p^c_(j,q),
    s_(j,j)=-sin(j pi/2)
         [U_(2,j)+sum_(q<j)sin(q pi/2)p^s_(j,q)], j odd.          (2.6)

For j=1 its source and particular lists are empty. At even j its
sine coefficient is the stated free coordinate; the compatibility
is imposed by the corresponding later transport below.

To verify every denominator and wall sign, set zeta=X+iY. A mode of
degree n+j and frequency n+q is the real or imaginary part of
zeta^Aexp conjugate(zeta)^Bexp, with
Aexp=n+(j+q)/2, Bexp=(j-q)/2. On a particular mode these exponents
are positive and 4Aexp Bexp=(j-q)(2n+j+q). Delta_perp=4 partial_zeta
partial_conjugate(zeta), so (2.6) is its harmonic-free right inverse.
On wall1 the complex factor is (1+iu)^Aexp(1-iu)^Bexp;
on wall2 it has the extra factor sigma_n i^q, where u=f_i/r.
Expansion in u gives (2.5). The ray values at0 and pi/2 give (2.6).
At n=2 negative-frequency tags and the zero sine can occur; the
exponents remain nonnegative and the particular denominators remain
strictly positive. Combining duplicate real polynomials commutes
with this inverse, so nothing is dropped at the low origin.

## 3. Three complete passes with the unique smooth forced states

Pass1: construct V0,...,V3 using s_(2,2)=0, and form

    G4=-Qhat0 V2-Qhat1 V1-Qhat2 V0,
    E1=U_(1,4)-U_(2,4)
                   +G_(4,-2)^c/[6(n+1)]+G_(4,2)^c/[2(n+3)].      (3.1)

This is the entire source with the degree n+2 free sine omitted, not
a replacement for the actual section. Define its UNIQUE smooth value

    z1=-(n+3)/(n+2) I_(n+2)^sm(E1).                  (3.2)

The actual degree n+2 free coefficient is c times z1 for the general
leading scalar in (1.5). Its entire odd response is propagated below.

Pass2: REBUILD V0,...,V5 using s_(2,2)=z1 and s_(4,4)=0. Set

    G6=-Qhat0 V4-Qhat1 V3-Qhat2 V2-Qhat3 V1-Qhat4 V0,
    E2=U_(1,6)+U_(2,6)
          +G_(6,-4)^c/[10(n+1)]+G_(6,0)^c/[6(n+3)]
                                      +G_(6,4)^c/[2(n+5)],
    z2=-(n+5)/(n+4) I_(n+4)^sm(E2).                  (3.3)

Thus z2 is also fixed as a smooth germ by the COMPLETE load. This
contains z1 and all of its derivatives, not a homogeneous substitute.

Pass3: REBUILD V0,...,V7 using

    s_(2,2)=z1, s_(4,4)=z2, s_(6,6)=0.

In particular V5 is recomputed after z2 and V6,V7 retain all their
forced descendants. The final complete source is

    G8=-Qhat0 V6-Qhat1 V5-Qhat2 V4-Qhat3 V3
                               -Qhat4 V2-Qhat5 V1-Qhat6 V0,
    E3=U_(1,8)-U_(2,8)
          +G_(8,-6)^c/[14(n+1)]+G_(8,-2)^c/[10(n+3)]
          +G_(8,2)^c/[6(n+5)]+G_(8,6)^c/[2(n+7)].                 (3.4)

Every function on the right is specified by (1.1)--(3.4), including
the two full smooth inverses. No unspecified remainder or unknown
old constant is left in this definition.

For the residual normalization, for even r and a homogeneous degree-r
polynomial P_r one has

    integral_0^(pi/2)sin(r theta)Delta_perp P_r
                  =r[P_r(1,0)-(-1)^(r/2)P_r(0,1)].                (3.5)

For |m|<=r-2 of the same parity, the cosine projection is
2r/(r^2-m^2) if r-m is2 modulo4, otherwise zero; sine projections
are zero. This follows by product-to-sum integration, also at m=0
and at negative m. At r=n+8 this gives exactly the four terms of
(3.4), after division by r. Thus its raw residual is (n+8)E3.
Adding a free z3 H_(n+6) contributes its complete odd response
-(n+6)z3[a C_(n+7)+e H_(n+7)] and changes this raw residual by
K_(n+6)T_(n+6)z3. The cosine source and the two cubic wall shifts
give respectively K_j(tau z'+tau'z/2) and K_j(j+1)delta z;
the quadratic products cancel. Hence the full resonant equation is

    T_(n+6)z3=-(n+7)/(n+6)E3.                       (3.6)

The identical calculation at r=n+4 and n+6 proves (3.2),(3.3).
An arbitrary further free H_(n+8) section remains after this row;
it cannot change (3.6). Both original wall residuals are retained.

## 4. The delayed resonant functional, with no missing source

Let beta_n=alpha_n+P. Define the explicit real scalar

    Ob_n=(1/n)[t^beta_n](m_(n+6) E3/kappa),
                           n=6r+2, r>=0.             (4.1)

Coefficient extraction means a finite derivative of the smooth
function in parentheses. All lower quantities in it are fixed
by the three passes. If an actual phase starts at n, (1.2) and
(3.6) show that Ob_n=0: in tX'-beta_n X=g, the coefficient of
t^beta_n on the left is identically zero. Conversely this scalar
condition is sufficient for a smooth germ z3 in this ONE row:
expanding g through beta_n and integrating the smooth Taylor
remainder gives one particular solution and one real homogeneous
constant. This row-level statement neither constructs a full
physical field nor removes subsequent constraints.

There is an equivalent form useful for extracting actual coefficients.
Put A=t^alpha_n/m_n and define the finite Laurent-smooth function
E3/A on the punctured arc. It has a finite integer pole because E3
is smooth and A is an integer power times a smooth unit. Set

    W3=t^-P exp(6M),
    R3(g)=Res_0[(W3/tau)g].                          (4.2)

Then coefficient shifting, not a fractional-power convention, gives

    Ob_n=R3(E3/(n A)).                                (4.3)

The normalized operator for a free shift n+2l is

    L_l Z=tau Z'+2l delta Z,
    T_(n+2l)(A Z)=A L_l Z.                           (4.4)

For l=1,2 its homogeneous exponent is lP/3, independent of n and
nonintegral. Its inverse on finite Laurent-smooth germs is

    I_l(g)=exp(-2lM) S_(lP/3)(exp(2lM)g/kappa).       (4.5)

Here S_beta extends (1.3) to a germ t^-q G by
S_beta(t^-q G)=t^-q S_(beta+q)G. For noninteger beta every beta+q
is noninteger. Differentiation proves the formula, and uniqueness
of a finite Laurent-smooth homogeneous germ proves independence
of increasing q. In particular I_l sends smooth g to smooth germs.
This is an exact local inverse, never a periodic inverse divided
through tau=0.

The functions z1/A and z2/A in the passes are precisely the solutions
obtained by (4.5) with their complete normalized loads. Uniqueness
proves the equivalence; no independently chosen inverse constants
can enter. For l=3 the homogeneous generator is t^P exp(-6M),
so for every finite Laurent-smooth Z,

    R3(L_3 Z)=Res_0[(W3 Z)']=0.                      (4.6)

This identity will decide whether a propagated coefficient really
survives resonance, rather than merely appears in a raw row.

## 5. Evaluated wall terms beyond the highest ninth coefficient

Let D5=f_(1,5)-f_(2,5), S7=f_(1,7)+f_(2,7), and
D9=f_(1,9)-f_(2,9). They are the actual signed differences or sums.
The highest-wall contribution to E3/(nA) is D9, since only the first
shift of A H_n can contain a ninth coefficient and the final wall
sign is a difference. The COMPLETE eighth-wall contribution is

    6[e f_(1,8)+a f_(2,8)].                           (5.1)

For the latter identity the eighth coefficients first enter degree
n+7 as nA[-f_(1,8)C_(n+7)+f_(2,8)H_(n+7)]. Their final quadratic
shifts give n(n+7)A[e f_(1,8)+a f_(2,8)]. The first shifts of the
degree n+1 section give -n(n+1)A times the same bracket. The second
normal derivative of H_n on either ray is zero, so no other eighth
term occurs. Neither intermediate forcing contains an eighth wall
coefficient, nor does the final bulk source. Their difference proves
(5.1), and its contribution to Ob_n is 6R3(e f_(1,8)+a f_(2,8)).

A more informative surviving term uses BOTH intermediate inverses.
For a coefficient extraction only, replace D5 by u D5 and S7 by v S7
in the finite expression, holding their complementary wall sum and
difference, respectively, and all other geometric data fixed. Here
u,v are bookkeeping real parameters, not physical deformations.
Write [uv] for the coefficient in this expression. Define

    a_j=j(j+3)/(j+2), b_j=j(j+5)/(j+4),
    U=I_1(D5), V=I_2(S7).                            (5.2)

The part of z1/A linear in u is -a_n U, and the part of z2/A
linear in v is -b_n V. The first claim follows because the full
degree n+4 raw source has D5 coefficient n(n+4)A. The second follows
because the full degree n+6 raw source has S7 coefficient n(n+6)A.
Their exact transport denominators give a_n,b_n, with no omitted factor.

Let g3=-(n+7)E3/[(n+6)A] be the entire normalized right side of (3.6).
Its mixed coefficient is exactly

    [uv]g3=a_(n+4)b_n D5 V+b_(n+2)a_n S7 U.          (5.3)

Here is the degree accounting that makes (5.3) complete. The fifth
wall difference can multiply the S7-induced leading free section
at degree n+4, reaching n+8; this is the first term. The seventh
wall sum can multiply the D5-induced leading free section at degree
n+2, reaching n+8; this is the second term. A direct mixed shift
from the original H_n costs (5-1)+(7-1)=10 relative degrees and
cannot enter n+8. Direct nonleading fifth-wall columns start at n+4
and direct seventh-wall columns at n+6; combining them with the
other wall coefficient also exceeds n+8. The frame/PDE coefficients
contain neither D5 nor S7. There are no other mixed paths. In each
of the two remaining paths the higher-wall coefficient occurs only
in a first wall shift of the displayed leading sine, so (5.3) is
valid even though the old amplitude is forced, not homogeneous.

The product rule with (4.4) yields

    L_3(UV)=D5 V+S7 U.

Thus (4.6) gives R3(S7 U)=-R3(D5 V). The two coefficients in (5.3)
are NOT equal:

    a_(n+4)b_n=n(n+5)(n+7)/(n+6),
    b_(n+2)a_n=n(n+3)(n+7)/(n+6).

Their difference is 2n(n+7)/(n+6). After the normalization (4.3),
the complete surviving mixed contribution is therefore

    [uv]Ob_n=-2 R3(D5 I_2(S7)).                       (5.4)

This is not the highest-wall term and not an unspecified remainder:
it is an evaluated coefficient AFTER both forced-state propagation
and the resonant quotient. It includes the exact two local inverses.

For an explicit nonzero evaluation, take the coefficient-level germs
tau=kappa0 t, delta=-P kappa0/6, kappa0!=0, so M=0, and
D5=c0 constant, S7=s_P t^P. Then

    I_1(D5)=-3c0/(P kappa0),
    I_2(S7)=3s_P t^P/(P kappa0),
    [uv]Ob_n=-6c0 s_P/(P kappa0^2).                  (5.5)

The coefficient of c0 s_P is nonzero for every allowed P and n.
This is only evaluation of a local coefficient of the exact full
functional; it asserts no bounded scattering realization and does
not replace the original general geometry by this test germ.

## 6. A failed apparent obstruction: the full cubic fifth-wall cascade

The highest cubic coefficient in the fifth-wall difference alone
does NOT survive the final resonance. This calculation is saved
because merely counting the three forced transitions would suggest
a false new obstruction.

Scale only D5 by u. With U=I_1(D5), the degree n+2 normalized free
coefficient has first part -a_n U. The quadratic part of the degree
n+4 normalized free coefficient is

    [u^2](z2/A)=a_(n+2)a_n U^2/2.                   (6.1)

Indeed its forcing is a_(n+2)a_n D5 U and
L_2(U^2)=2D5 U. Noninteger homogeneous exponent for L_2 fixes this
solution uniquely. At the last row the cubic part is

    [u^3]g3=-a_(n+4)a_(n+2)a_n D5 U^2/2
            =-a_(n+4)a_(n+2)a_n L_3(U^3)/6.          (6.2)

The degree count excludes other cubic paths: three direct fifth
shifts cost12 degrees, and a double such shift on the first shifted
section already exceeds the final degree. Direct fifth-wall cosine
columns may contribute lower powers of u but not this cubic one.
Equation(4.6) therefore proves

    [u^3]Ob_n=0.                                     (6.3)

The cancellation is a consequence of the COMPLETE propagated functions,
not permission to set either intermediate state to zero. Unlike it,
the mixed fifth/seventh coefficient (5.4) survives because its two
transport coefficients differ.

## 7. Low origin and the actual two-phase effect

The construction includes n=2 without a limiting convention. For
P=1 its four homogeneous exponents are 0,1/3,2/3,1 at n,n+2,n+4,n+6.
The smooth inverses (1.4) fix the middle two entire germs, and the
last row tests the FIRST Taylor derivative of m_8 E3/kappa.
Here a_2=5/2,b_2=7/3,a_6=27/4,b_4=9/2. The difference of the two
mixed coefficients is 63/4-45/4=9/2, and the normalization yields
exactly -6c0 s_1/kappa0^2 in (5.5). All C_0/negative-mode tags are
already included by (2.5)--(2.6).

The physical consumer begins with V=span_R{Re U_1,Im U_1}, which has
real dimension2 by the original unit plane at infinity. Accepted
2c98 gives finite boundary order for each nonzero real projection.
At this simple zero every leading homogeneous germ in (1.5) is
one-dimensional. If two independent phases first start at the same
n, subtract the real ratio of their leading scalars; the remaining
nonzero phase has a strictly later finite origin. Thus a hypothetical
equal-data pair supplies distinct n,m in {2,8,14,...}, and NECESSARILY

    Ob_n=0, Ob_m=0.                                   (7.1)

These are genuinely new full delayed source equations, not tests
on arbitrary independent amplitudes: z1,z2 were uniquely determined
by their complete lower loads, and a final homogeneous constant does
not enter Ob_n. If the computed functional has at most one zero in
this admissible set, (7.1) excludes the original pair.

The evaluated terms explain both progress and the precise limitation.
The ninth-wall term, the eighth-wall term (5.1), and the surviving
mixed term (5.4) are all independent of n AFTER normalization.
They shift every equation in (7.1) by the same geometric quantity.
They can contribute a nonzero obstruction for a particular origin,
but they CANCEL on subtracting Ob_n-Ob_m. A nonzero value of (5.5)
alone does not exclude a pair because the other complete terms can
cancel it. The cubic cascade gives no contribution at all.

The first unpaid arrow is therefore a controlled evaluation or sign/
monotonicity relation for the remaining n-dependent part of the fully
defined (4.1), sufficient to show that two admissible origins cannot
both satisfy it, or a different actual-field constraint. No such
property is assumed or proved here. The formulas do supply the exact
full finite source, two unique intermediate germs, one explicitly
nonzero lower-wall mixed coefficient, its normalization and its
actual two-origin limitation. General Q=3 and general CB remain open.
