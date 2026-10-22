---
fact_id: 2978768bbff6e4fe
problem_id: cb-uniqueness-20261010t153933z
author: stage11b
predecessors: [e134fee5ad2d6fa8, 2c98210dc59fde04, 352e15c5acb74e86, 5c672a0e2a039ba2]
glossary_introduces: {}
external_refs: []
---

## statement
# Finite-jet exclusion at an exposed orthogonal simple twist zero of denominator three

Stage11, author stage11b, controlled round03. Execution backend PHAROS.
Classification: SCOPED_PAIR_EXCLUSION candidate. Native status:
AUTHOR_UNVERIFIED; no submission is authorized for this object.

Fix k>0 and d in the unit sphere S^2 before choosing obstacles, and put
p(x)=exp(ik d dot x), with coefficient exactly one. For i=1,2 let D_i
be a nonempty bounded open subset of R^3 with path-connected material,
connected complete compact embedded one-sided C-infinity boundary
Gamma_i, and connected own exterior G_i=R^3 minus closure(D_i).
Let U_i=p+s_i be its actual sound-soft field, locally H^1 up to its wall,
satisfying (Delta+k^2)U_i=0 throughout G_i and U_i=0 on Gamma_i, with
s_i outgoing. Define its complete complex far field by FF4:

    s_i(R omega)=exp(ikR)F_i(omega)/(4 pi R)+O(R^-2), omega in S^2.

Let E be the unbounded connected component of G_1 intersect G_2.
Assume that Gamma_1 intersect Gamma_2 intersect boundary(E) contains
a smooth embedded closed curve gamma on which the two material-outward
normals nu_1,nu_2 are orthogonal. Give gamma arclength s of period L>0
and orientation T=gamma'=nu_1 cross nu_2. Put e_1=nu_2,e_2=nu_1, and
define real smooth frame coefficients x,y,tau by

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In the actual tube Phi(s,X,Y)=gamma(s)+X e_1(s)+Y e_2(s), write the
original walls as

    Gamma_1: (X,Y)=(r,f_1(s,r)),
    Gamma_2: (X,Y)=(-f_2(s,r),r),
    f_i(s,r)=sum_(a=2)^9 f_(i,a)(s)r^a+O(r^10).

Each coefficient includes its Taylor factorial denominator. All
coefficients of normal order ten and higher remain unrestricted.
The remainders are actual smooth wall remainders; a fixed finite
number of tangential derivatives may be taken on compact subarcs.

Choose a point s0, set t=s-s0 as signed arclength, and fix real
constants kappa0!=0, xi,D5,S and a positive odd integer P with
3 not dividing P. Set N=P+13. Define the following reference functions
of t, solely for comparison of geometric Taylor coefficients:

    x^0=y^0=0, tau^0=kappa0 t,
    f_(1,3)^0=-P kappa0/12-xi,
    f_(2,3)^0=-P kappa0/12+xi,
    f_(1,5)^0=D5/2, f_(2,5)^0=-D5/2,
    f_(1,7)^0=f_(2,7)^0=(S/2)t^P,
    f_(i,a)^0=0 for a in {2,4,6,8,9} and i=1,2.

Suppose that each of x,y,tau and f_(i,a), i=1,2, 2<=a<=9, has the
same derivatives of orders zero through N at t=0 as its corresponding
reference function. This is an exact finite-jet hypothesis on the
given geometry, not a smallness assumption or a prescription of sources.
In particular tau has a simple zero at s0, and with
delta=f_(1,3)+f_(2,3) one has -2delta(0)/tau'(0)=P/3.

**Candidate theorem.** If

    S!=0 and (xi,D5)!=(0,0),

then F_1 and F_2 cannot be identical on S^2.

No straight arc, exact polynomial wall germ, analytic boundary,
convexity, material nonresonance, simple spectrum, or symmetry is
assumed. Higher tangential derivatives, higher normal coefficients,
and the geometry away from the selected point are unrestricted.
Both original real phases, every intermediate forced response, and
all negative Laurent terms are retained in the proof, including n=2.
No field is extended as a Helmholtz solution into material, and fields
are identified only in E and their one-sided exposed boundary jets.
The comparison reference is not asserted to be a bounded obstacle or
a physical scattering realization.

This theorem is conditional on all the displayed exposed-curve and
finite-jet hypotheses. It does not assert that a general CB pair has
them. General N, X, CB and SC uniqueness remain OPEN.

## proof
# Whole proof: evaluated delayed denominator-three residue and uniform finite-jet exclusion

Stage11 author stage11b, controlled round03. PHAROS.
AUTHOR_UNVERIFIED. ONE integrated candidate for STATEMENT.md.
No native submission, no new fact_id, no authority to submit yet.

The accepted carrying inputs are e134fee5ad2d6fa8 (common exposed
one-sided jets and undivided leading transport), 2c98210dc59fde04
(finite full boundary order and two actual real phases), and
352e15c5acb74e86 (the finite-order-zero arithmetic and actual distinct
local origins). The exact tube calculation in 5c672a0e2a039ba2 is
reproduced below at its local finite-algebra scope; its nowhere-zero
periodic theorem is not applied across a zero.

This manuscript includes all internally needed delayed-Q3 algebra.
Part I gives the complete Q0--Q6, wall coefficients through nine,
three finite passes, both unique inverses, Laurent residue, and
actual two-origin consumer. Its later mixed-wall and total-derivative
calculations are included for audit, not used as external facts.
Part II evaluates the entire functional and proves the uniform
finite-jet extension N=P+13. Section numbers are local to each Part.
Every reference to Part I below points INSIDE THIS PROOF. No round02
unverified result or exposed main advice is a premise. The original
round02 source files are preserved byte-for-byte.

Part II Section1 first states the exact reference-germ calculation;
Part II Sections8--9 prove the stronger finite-jet theorem stated in
STATEMENT.md. The exact reference calculation is an internal comparison
and never replaces the actual finite-jet geometry or actual field.
All formulas are identities of finite smooth one-sided jets. Coefficient
notation for infinitely many normal degrees always means the finitely
many degrees currently used; no convergence is asserted.

# Part I. Complete raw source and both local inverses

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

# Part II. All-origin evaluation and exact finite-jet extension

## 1. Precise original-pair proposition

Fix k>0 and d in S^2, and keep the coefficient-one plane exp(ik d dot x).
Let D_1,D_2 be nonempty bounded open obstacles in R^3 with path-connected
material, connected complete compact smooth one-sided embedded boundaries
Gamma_i and connected own exteriors G_i. Let U_i=p+s_i be the actual
sound-soft Helmholtz fields in their whole G_i, with outgoing s_i and
complete FF4 far fields F_i. Let E be the unbounded component of G_1
intersect G_2. Suppose an exposed smooth embedded closed curve gamma
lies in Gamma_1 intersect Gamma_2 intersect boundary(E) and the
material-outward normals nu_1,nu_2 are orthogonal along it.

Use arclength s with T=gamma'=nu_1 cross nu_2, the swapped normal frame
e_1=nu_2,e_2=nu_1, and coefficients

    T'=x e_1+y e_2, e_1'=-x T+tau e_2, e_2'=-y T-tau e_1.

In the actual tube gamma(s)+X e_1+Y e_2 write the two original walls
as (X,Y)=(r,f_1(s,r)) and (-f_2(s,r),r). Assume that on SOME open arc
about s0, with signed arclength t=s-s0, the following additional
geometric identities hold for constants kappa0!=0, xi, D5, S and
a positive odd integer P not divisible by3:

    x=y=0, tau=kappa0 t,
    f_1(s,r)=(-P kappa0/12-xi)r^3+(D5/2)r^5
                                      +(S/2)t^P r^7+O(r^10),
    f_2(s,r)=(-P kappa0/12+xi)r^3-(D5/2)r^5
                                      +(S/2)t^P r^7+O(r^10).      (1.1)

Remainders mean smooth actual wall expansions with fixed tangential
derivatives on compact subarcs. In particular the coefficients of
r^2,r^4,r^6,r^8,r^9 are zero on this arc, and all coefficients of
r^10 and higher are arbitrary and remain present. No condition is
imposed on the rest of the curve or the complete walls. The curve
is straight on this arc; it is NOT assumed straight globally.
The signed cubic sum is delta=-P kappa0/6 and its imbalance is xi.

**Candidate proposition.** Under (1.1), if

    S!=0 and (xi,D5)!=(0,0),                           (1.2)

then F_1 and F_2 cannot be identical on S^2.

More precisely, normalize an actual nonzero real phase's leading
amplitude by a nonzero real scalar. Its only possible origins are
n=6r+2 with r>=0, with leading A=t^alpha/|kappa0|^(1/2), where
alpha=Pr+(P-1)/2. Its COMPLETE first delayed Q=3 resonant functional,
as computed from the degree n+8 row, is

    Ob_n=S/(P kappa0^2)
                [-6D5+18 k^2 xi/((n+1)(n+7))].       (1.3)

An actual phase requires Ob_n=0. If xi!=0, (1.3) has at most one
positive admissible n; if xi=0 and D5!=0, it has none. The actual
two independent real phases require two distinct such origins,
which proves the proposition.

The assumptions (1.1)--(1.2) are an explicit restricted local class.
This result claims neither nonemptiness of a global equal-data class,
nor that general Q=3 geometry satisfies these identities. Its purpose
is to evaluate a genuine delayed n-dependent coefficient and its
original-pair consumer with the complete intervening forcing intact.

## 2. Accepted entrance and exact un-divided operator

Facts e134fee5ad2d6fa8 and 2c98210dc59fde04(1),(4) supply equality
only on E, the common full one-sided jets on the exposed curve,
and a nonzero finite full jet for every nonzero constant real phase
of the original plane-wave field. Exposure identifies the local
common-fluid quadrant; no hidden fluid is identified and no PDE
is extended into material. The real space span{Re U_1,Im U_1} has
dimension2 because a nontrivial real incident sine cannot be canceled
by the O(R^-1) scattered field on the ray R d.

With x=y=0, the tube gauge is one and the EXACT operator is

    Delta_perp+L0, L0=(partial_t-tau Jrot)^2+k^2,
    Jrot=-Y partial_X+X partial_Y.                   (2.1)

All Q_a for a>=1 are zero by the exact metric calculation, not an
angular truncation. Write H_j=Im(X+iY)^j, C_j=Re(X+iY)^j and
r2=X^2+Y^2. The polynomial identities are

    Jrot H_j=j C_j, Jrot C_j=-j H_j,
    Delta_perp(r2 H_j)=4(j+1)H_j,
    Delta_perp(r2 C_j)=4(j+1)C_j.

The leading common normal section is A H_n with n even and n>=2.
Put

    T_j z=tau z'+[tau'/2+(j+1)delta]z,
    K_j=j(j+2)/(j+1).

The complete first compatibility gives T_n A=0. Here
T_j=kappa0(t partial_t-alpha_j), alpha_j=[P(j+1)/3-1]/2.
A nonzero two-sided smooth homogeneous germ requires alpha_j to be
a nonnegative integer, with matching constants on the two sides.
For even j this is equivalent to j=6r+2, r>=0. Thus the normalized
leading A and alpha in Section1 are exact, including n=2.

At n+2,n+4 the exponents differ from alpha by P/3,2P/3, respectively,
and are nonintegral. Every smooth inhomogeneous right side has the
unique smooth inverse given in Part I, formula (1.3)--(1.4); that formula
is proved there by direct integration. Equivalently, on any monomial
A t^q with integer q,

    T_(n+2l)(A t^q)=kappa0(q-lP/3)A t^q.             (2.2)

All monomial denominators used for l=1,2 are nonzero. Smoothness
precludes extra side constants. Actual low-order polynomial forcing
has zero coefficients at any formally negative monomial when alpha
is0 or1; no negative power is declared smooth.

## 3. Full first forced state, retaining cubic imbalance and k^2

For any even j and smooth amplitude Z define

    P_j[Z]=-[Z''+(k^2-j^2 tau^2)Z]/[4(j+1)],
    Q_j[Z]=j(2tau Z'+tau'Z)/[4(j+1)],
    N_j=(j+1)(j+3).

At origin n, the complete degree n+2 section is

    W_(n+2)=r2(P_n[A]H_n+Q_n[A]C_n)
                                     +n xi A C_(n+2)+Z1 H_(n+2). (3.1)

The odd sections are zero: (2.1) preserves even normal degree and the
wall functions in (1.1) are odd in r through all degrees in use.
The degree n+4 wall/PDE residual, with Z1 omitted, divided by n+4,
is exactly

    E1=nD5 A+n xi/N_n
                 [A''+k^2 A+(N_n-1)tau^2 A].         (3.2)

Here is the complete check. The lower wall difference is
nD5 A-2n xi P_n[A]. In the PDE source -L0 W_(n+2), radial
H_n,C_n terms have zero projection against H_(n+4). The harmonic
n xi A C_(n+2) contributes
-n xi[A''+(k^2-(n+2)^2 tau^2)A]/[2(n+3)]. The sum equals (3.2),
using (n+2)^2(n+1)-n^2(n+3)=2(N_n-1). This includes every k^2 term.

Adding the entire Z1 contribution gives the full equation

    T_(n+2)Z1=-(n+3)/(n+2)E1.                       (3.3)

No odd response is missing in this class because a=e=0. Let
a_n=n(n+3)/(n+2), d_n=n/((n+1)(n+2)). By (2.2), the terms of Z1
having the SAME t power as A are exactly

    Z1_same=3/(P kappa0)[a_n D5+d_n xi k^2] A.        (3.4)

The other terms have powers A t^-2 and A t^2. Their full values are

    Z1_other=-(n+3)/(n+2) * n xi/(kappa0 N_n)
       [alpha(alpha-1)A t^-2/(-2-P/3)
                           +(N_n-1)kappa0^2 A t^2/(2-P/3)].       (3.5)

Equations (3.4)--(3.5) are the entire unique first forced germ.
When alpha=0 or1, the first summand in (3.5) is the zero function;
thus the low-origin inverse stays smooth. This is not a homogeneous
approximation and no old free constant has been chosen.

## 4. Isolating the complete seventh-wall response

The dependence of the full degree n+8 construction on S is linear.
Its first forcing occurs in the degree n+6 row, where the raw seventh-
wall coefficient is n(n+6)A S t^P. It therefore induces in the free
degree n+4 sine the UNIQUE smooth amplitude

    Y=-3b_n S/(P kappa0) A t^P,
    b_n=n(n+5)/(n+4),
    T_(n+4)Y=-b_n A S t^P.                           (4.1)

The rest of the degree n+4 forced state, independent of S, is
retained by the full recursion. It will be eliminated from the
resonant coefficient only by the parity argument in Section5,
not by being set to zero.

Put j=n+4. The ENTIRE S-dependent degree n+6 section is

    W_(n+6)^S=r2(P_j[Y]H_j+Q_j[Y]C_j)+j xi Y C_(j+2).             (4.2)

This formula needs the inhomogeneous part of (4.1). Indeed the first
wall value for the cosine coefficient B is

    B=-j b Y-(n/2)A S t^P-Q_j[Y],
    Q_j[Y]=j T_jY/[2(j+1)]-j delta Y/2
                    =-(n/2)A S t^P-j delta Y/2.

The direct seventh-wall term cancels the displayed forcing term,
leaving B=j(delta/2-b)Y=j xi Y. Dropping T_jY or replacing Y by a
homogeneous solution would destroy exactly this cancellation.
The second wall is compatible because (4.1) is its full row.

The final S-dependent residual, divided by n+8, is consequently

    E3^S=jD5 Y+j xi/N_j
               [Y''+k^2Y+(N_j-1)tau^2Y]+(n+2)S t^P Z1.          (4.3)

All sources in this identity can be accounted for directly. From
Y H_j and (4.2), the fifth-wall difference and cubic imbalance give
the same two terms as (3.2) at order j. The last term in (4.3) is the
first seventh-wall shift of the full Z1 H_(n+2) in (3.1). The radial
P_n[A]H_n part of (3.1) cancels between the two equal seventh-wall
coefficients; cosine first derivatives on the rays are zero. A
direct cubic/seventh mixed shift of A H_n has second normal derivative
zero on the rays. No other S-dependent lower section exists. In the
final PDE projection the radial frequencies j=n+4 have difference4
from n+8 and project to zero, whereas C_(j+2) has difference2 and
gives exactly the factor used in (3.2). These observations prove
(4.3) from the full original row.

A second S factor cannot enter: the first S-induced free section
starts at n+4, and a further seventh-wall shift would enter at n+10.
The tube/PDE coefficients contain no S. Thus (4.3) is the FULL
S-dependent expression, not just its linearization at zero.

## 5. Exact resonant coefficient and the retained S-independent state

The last unknown satisfies

    T_(n+6)Z3=-(n+7)/(n+6)E3,

and its exponent is alpha+P. A necessary condition for its smooth
germ is vanishing of the coefficient at that power. With the chosen
leading normalization define

    Ob_n=(|kappa0|^(1/2)/(n kappa0))[t^(alpha+P)]E3.                (5.1)

This is the same complete functional as Part I, formula (4.1).

First keep ALL terms independent of S. Their coefficient functions
have parity alpha in t. To check this, start from A=t^alpha divided
by a constant. The operator D=partial_t-kappa0 t Jrot reverses
t parity, so D^2 and k^2 preserve it. All S-independent wall jets
are constant in t; the finite polynomial inverse, ray values and
wall substitutions preserve parity. The unique nonresonant inverses
of kappa0(t partial_t-alpha_j) preserve each monomial exponent and
hence parity. Induction through all three complete passes proves
that the entire S-independent E3 has parity alpha. Since P is odd,
its coefficient at alpha+P is ZERO. This argument concerns the
fully retained forced states; it is not their deletion.

It remains to extract that coefficient from (4.3). The Y'' term has
power alpha+P-2 and the tau^2Y term power alpha+P+2. The two terms
(3.5), after multiplication by S t^P, have the same two offset powers.
None contributes to (5.1). The exact resonant part of (4.3) is

    jD5[-3b_n S/(P kappa0)]A t^P
      +j xi k^2/N_j[-3b_n S/(P kappa0)]A t^P
      +(n+2)S t^P *3[a_n D5+d_n xi k^2]A/(P kappa0).              (5.2)

For its D5 coefficient use

    (n+2)a_n-jb_n=n(n+3)-n(n+5)=-2n.

For its xi k^2 coefficient use

    (n+2)d_n-jb_n/N_j
       =n/(n+1)-n/(n+7)
       =6n/[(n+1)(n+7)].                            (5.3)

Multiplying by 3S/(P kappa0), then by the normalization in (5.1),
proves exactly (1.3) for every admissible n. No finite sampling or
unproved rational interpolation enters the argument. This also
evaluates the n-dependent coefficient
18 k^2 xi S/[P kappa0^2(n+1)(n+7)] of the general delayed source
on this coefficient class.

## 6. Two physical origins and the resulting exclusion

Choose two independent real phases of the original field. Each has
a least nonzero local normal section germ by accepted finite boundary
order. Its leading amplitude is a real scalar multiple of the
generator A in Section2. If their origins coincide, eliminate the
real scalar ratio. The resulting nonzero original real phase has
a strictly later finite origin. Thus a hypothetical equal-data pair
requires distinct n,m in {2,8,14,...} with Ob_n=Ob_m=0.

If S xi!=0, subtract (1.3) at those origins. The result is

    18 k^2 xi S/(P kappa0^2)
       [1/((n+1)(n+7))-1/((m+1)(m+7))]=0,

which is impossible since k>0, n!=m, and the denominator is strictly
increasing for positive n. If S!=0, xi=0 and D5!=0, (1.3) is a
nonzero constant and no origin is possible. These are exactly (1.2).
The remaining arbitrary homogeneous constant at degree n+6 and all
subsequent sections cannot change the necessary condition already
derived from its raw source. Both real phases and both complete
original walls have been used throughout.

## 7. Computational evidence and limits

After deriving the complete finite recursion, default-tier pharos
compute checks were run as supplementary evidence. With P=kappa0=1,
the full polynomial recursion gives Ob_n=-6uv for D5=u,S=v,xi=0 at
n=2,8. With D5=0,xi=u,S=v and symbolic k^2 it gives respectively
2k^2uv/3, 2k^2uv/15, 2k^2uv/35 at n=2,8,14. These match (1.3).
The proof of all n is Sections2--6, not those finite checks.

This evaluated local class is a concrete delayed Q=3 pair exclusion
candidate. The general full functional of Part I remains necessary
outside (1.1), with additional curvature, wall and source terms. No
claim is made that those terms preserve the monotonicity in (1.3).
The next unpaid general-geometry arrow is precisely control of those
additional terms while retaining the two unique intermediate states.
General N, X, CB and SC uniqueness are not established.

## 8. Stronger statement using only finitely many geometric derivatives

Retain the complete original-pair and exposed orthogonal-curve hypotheses
of Section1, but replace its exact identities on an arc by the following
finite conditions at the single point t=0. Fix kappa0!=0, xi,D5,S, and
P positive odd with 3 not dividing P as before, and let

    N=P+13.

Let x^0=y^0=0, tau^0=kappa0 t, and let f_(i,a)^0 for 2<=a<=9
be exactly the coefficient functions in (1.1). Thus

    f_(1,3)^0=-P kappa0/12-xi,
    f_(2,3)^0=-P kappa0/12+xi,
    f_(1,5)^0=D5/2, f_(2,5)^0=-D5/2,
    f_(1,7)^0=f_(2,7)^0=(S/2)t^P,

and the coefficients2,4,6,8,9 are zero. Assume that for each of the
finitely many functions

    x, y, tau, f_(i,a),  i=1,2 and 2<=a<=9,

its difference from the printed reference function has derivatives
of every order0 through N equal to zero at0. These are conditions on
the actual fixed arclength/tube jets, not on freely chosen wall sources.
Higher tangential derivatives, all wall coefficients10 and above, and
geometry away from this point are unrestricted.

**Stronger candidate conclusion.** If S!=0 and (xi,D5)!=(0,0), equality
of the original complete far fields is impossible. The necessary full
delayed functional is STILL (1.3) for every admissible origin n=6r+2.
In particular actual curvature may be nonzero arbitrarily close to0;
the curve need not contain a straight arc. Only its specified finite
jet agrees with the reference calculation.

The following proof is included inside this same whole Q3 candidate.
It does not cite an unverified finite-jet invariance assertion as a fact.

## 9. Proof of uniform finite-jet dependence for the complete block

For every integer r define F_r=t^r C-infinity to be the space of real
finite Laurent-smooth germs of that order or higher. Negative r are
allowed. Then partial_t maps F_r into F_(r-1), products send
F_r times F_s into F_(r+s), and multiplication by a smooth function
preserves F_r. Smooth Taylor division proves each of these statements
on both sides of0. Saying the reference and actual geometric jets
agree through N means each geometric difference belongs to F_(N+1).

The leading simple-zero arithmetic and exponents agree exactly, since
the value of delta and the first derivative of tau agree. Write
tau=t kappa. The hypotheses give

    kappa-kappa0 in F_N,
    delta+P kappa0/6 in F_(N+1),
    mu=delta/tau+P/(6t) in F_(N-1),
    M=int_0^t mu in F_N.                              (9.1)

In particular the actual normalized leading generator h_n has

    ell_n=h_n'/h_n=-tau'/(2tau)-(n+1)delta/tau,
    ell_n-ell_n^0 in F_(N-1), ell_n^0=alpha_n/t.       (9.2)

The constants multiplying these bounds may depend on n; the ORDER
bounds do not. Both ell_n and ell_n^0 belong to F_-1.

Normalize all arrays of Part I by the SAME h_n. Their initial
pair becomes (0,1). The derivative operator on any angular pair is
partial_t+ell_n minus the real rotation by tau times its frequency.
It maps F_r into F_(r-1), its square into F_(r-2). By (9.2) its
difference from the reference derivative maps F_r into F_(r+N-1),
and the square difference into F_(r+N-2). The latter follows either
by applying the two operators successively or by expanding the
derivative of their coefficient difference; that derivative loses
one further order and no more.

Every normalized Qhat_a for 0<=a<=6 is the full polynomial operator
in Part I, formula (2.1)--(2.4), and consequently

    Qhat_a: F_r -> F_(r-2),
    Qhat_a-Qhat_a^0: F_r -> F_(r+N-2).                (9.3)

For completeness, rho has smooth coefficients x,y, beta has coefficients
x'-tau y,y'+tau x, and Dbeta has at most two derivatives of x,y and
one derivative of tau. Their differences from the reference have orders
at least N+1,N,N-1, respectively. Multiplied by at most two normalized
derivatives, every term in (2.1) meets (9.3). Kc and k^2 introduce no
worse term. This accounts for the full frame and potential contributions,
not only the longitudinal principal term.

All transverse harmonic inverses and angular projection denominators
are nonzero numbers depending on n and degree, never on t. They
preserve F_r and its difference order. Each wall sum is a finite
polynomial in the wall coefficients times a lower state. A coefficient
difference lies in F_(N+1), so the wall operation preserves any already
proved improvement by N in its state difference. No tangential
derivative is hidden in a wall substitution.

The two normalized forced inverses are also controlled uniformly.
For l=1,2 put A_l=tau partial_t+2l delta. Its indicial exponent
lP/3 is noninteger. The explicit Laurent inverse in Part I, formula (4.5)
shows that A_l^(-1) maps EACH F_r into F_r: writing Z=t^r Y
reduces to a smooth equation with noninteger shifted exponent.
There is no homogeneous Laurent-smooth freedom. Moreover

    (A_l-A_l^0): F_r -> F_(r+N).                     (9.4)

Indeed (tau-tau^0)Z' is in F_(N+1+r-1) and the delta difference
term is in F_(N+1+r). If actual and reference loads differ by
F_(r+N), subtract their two full equations and apply the actual
inverse. Formula (9.4) then shows that their solutions also differ
by F_(r+N). This pays for the COMPLETE unique forced states; it
does not discard negative powers or impose arbitrary inverse constants.

Here is an explicit conservative pole accounting for all three passes.
It avoids using any cancellation or small-origin assumption. Lists
below give lower bounds for the orders of normalized V_j:

| Pass | V0 | V1 | V2 | V3 | V4 | V5 | V6 | V7 | Final load |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Before first inverse | 0 | 0 | -2 | -2 | — | — | — | — | E1/h_n at least -4 |
| After first inverse, before second | 0 | 0 | -4 | -4 | -6 | -6 | — | — | E2/h_n at least -8 |
| After second inverse | 0 | 0 | -4 | -4 | -8 | -8 | -10 | -10 | E3/h_n at least -12 |

Each two-degree PDE step loses at most2 by (9.3); each wall step
loses none relative to the worst lower state; each normalized inverse
preserves the order by (9.4). These observations prove the table
successively, including the rebuilding of every later state after
each inverse. They also prove, by the same induction, that each
actual/reference difference improves its printed lower bound by N.
For the final FULL normalized load this gives

    E3/h_n in F_-12,
    E3/h_n-E3^0/h_n^0 in F_(N-12).                   (9.5)

The algebraic coefficients in n do not change any F_r membership.
Thus these bounds hold for EVERY positive even admissible n, including
n=2, with the SAME N. If a constructed normalized state has excess
negative powers when multiplied back by h_n, it cannot be an actual
smooth phase; allowing it for this necessary comparison does not
create a false physical origin. Actual states are the unique ones
and satisfy all their smoothness requirements automatically.

Finally the fixed residue weight is

    W3/tau=t^(-P-1) exp(6M)/kappa.

It belongs to F_(-P-1), and its difference from the reference
t^(-P-1)/kappa0 belongs to F_(N-P-1) by (9.1). Combining this
with (9.5), the difference of the two COMPLETE weighted loads
in the definition of Ob_n belongs to

    F_(N-P-13)=F_0,                                  (9.6)

because N=P+13. A smooth germ has no t^-1 coefficient. The two
residues are therefore identical for every admissible n. Section5
evaluated the reference residue, so (1.3) applies to the actual
finite-jet geometry as well. The two-origin contradiction in Section6
then proves the stronger statement of Section8.

This last argument asserts equality of finitely determined necessary
functionals, not equality or realizability of the corresponding full
fields. The reference coefficient germ is only an algebraic comparison
object. No obstacle is modified, no physical source is prescribed, and
no assumption is added about the geometry outside the selected finite
jet. The substantial remaining general gap is control of the full
functional when these finite matching conditions also fail.
