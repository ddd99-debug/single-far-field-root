# Full-source reflection by a formal Green pairing

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. This developing whole argument
is separate from the frozen evaluated finite-jet candidate. No native
acceptance or reviewer coverage is asserted for it.

This is an attempted structural cancellation of the complete general
Q3 functional in DERIVATION.md. All wall terms, variable curvature and
kappa, both forced states, and their lower derivatives are retained.
The negative-degree column used below is a mathematical coefficient
test, not an incident field, a physical origin, or a material PDE
extension. It is never required to be a smooth scattering solution.

## 1. Rational continuation and its dual normalization

Retain the original geometry and all definitions of DERIVATION.md.
For a fixed P positive odd with 3 not dividing P, its complete
rational-word expression defines a rational function C(n), including
at nonphysical arguments away from its finitely many printed poles.
At actual origins n=6r+2 it equals the necessary full residue C_n.
For this argument first take any such positive origin integer n and put

    m=-n-8.

Then m<=-10, so none of the denominators m+b,0<=b<=7, is zero.
The exponent alpha_m=[P(m+1)/3-1]/2 is an integer, generally negative.
The normalized generator h_m=t^alpha_m |kappa|^(-1/2)exp(-(m+1)M)
is therefore a finite Laurent-smooth germ. The SAME two normalized
inverses I1,I2 still have noninteger exponents P/3,2P/3 and are well
defined on this Laurent class. No smooth homogeneous freedom is added.

The complete finite recursion through relative degree7 makes sense at
m. A term of homogeneous degree m+j and signed angular frequency m+q
means R^(m+j)cos((m+q)theta) or its sine, where R>0 is the transverse
radius. Negative degrees define smooth functions on the punctured
transverse plane. The harmonic inverse denominator remains
(j-q)(2m+j+q), nonzero. The falling factorial wall substitutions also
remain valid: for a negative integer exponent, Taylor expansion of
(1+iu)^a through the required finite power gives the same generalized
binomial coefficient. Thus the algebra is the SAME complete recursion,
not a new reflection hypothesis.

Put A=h_n, B=h_m, with their fixed real normalizations. Their product is

    AB=t^(-P-1)|kappa|^(-1)exp(6M)
       =sign(kappa(0))*w,
    w=t^(-P)exp(6M)/tau.                            (1.1)

This is exact on both punctured t halves and as Laurent germs.

## 2. Two complete finite columns and their first residuals

Let F be the column at n and G the column at m, each built through
relative degree7. In both columns solve the first two COMPLETE forced
transports with I1,I2. Set only the last free coordinate at relative
degree6 to zero, thereby defining the named final load. Both of its
forced cosine/odd responses are still built by the same recursion.
Their leading terms are

    F=A R^n sin(n theta), G=B R^m sin(m theta).

Here and below an equality of a leading term includes the higher
relative-degree sections just specified. The finite columns satisfy
all bulk equations through degree n+5 and m+5 respectively, and both
wall substitutions through degree n+7 and m+7. At the first unused
degrees define the actual lower wall residuals S_(n,1),S_(n,2) and
S_(m,1),S_(m,2) by

    F|wall_i=S_(n,i) R^(n+8)+higher powers,
    G|wall_i=S_(m,i) R^(m+8)+higher powers.           (2.1)

Replacing the graph parameter r by the polar radius R changes neither
leading coefficient: R=r(1+O(r^2)), and every lower wall residual is
zero. This remains true for negative integer degrees.

Let G8_n be the full source used to solve the next transverse Laplacian,
namely -sum_(a=0)^6 Q_a F_(n+6-a), and similarly G8_m. For the exact
gauged tube operator L,

    L F=-G8_n+terms of degree at least n+7,
    L G=-G8_m+terms of degree at least m+7.          (2.2)

The complete raw compatibility residuals are

    Rraw_n=Pi_(n+8)G8_n+(n+8)(S_(n,1)-sigma S_(n,2)),
    Rraw_m=Pi_(m+8)G8_m+(m+8)(S_(m,1)-sigma S_(m,2)),
    sigma=(-1)^(n/2)=(-1)^(m/2),
    Pi_j Q=integral_0^(pi/2)sin(j theta)Q(theta)dtheta.
                                                               (2.3)

They equal (n+8)E3_n and (m+8)E3_m, including for the negative
argument m, by the same integration-by-parts identity. Put

    f_n=E3_n/(nA), f_m=E3_m/(mB),
    C(n)=Res_t(w f_n), C(m)=Res_t(w f_m).            (2.4)

These are the normalized quantities of the complete rational formula.

## 3. The exact divergence identity and both lateral walls

Use the coordinates (t,X,Y), with flat volume dt dX dY AFTER the
real tube gauge. Put v=(1,tau Y,-tau X) in these coordinates and
h=1-xX-yY. The gauged operator is

    L=Delta_perp+D(h^(-2)D)+V,
    D=v dot grad, div v=0,
    V=k^2+(x^2+y^2)/(4h^2)+(D beta)/(2h^3)+5beta^2/(4h^4).

The coefficient V is real multiplication and cancels in the following
EXACT identity, which follows by product differentiation:

    G L F-F L G=div J,
    J_perp=G grad_perp F-F grad_perp G
                 +v_perp h^(-2)(G D F-F D G),
    J_t=h^(-2)(G D F-F D G).                        (3.1)

No division by tau occurs in this identity. Its coefficients include
the full variable geometry. Only the finite degrees already described
can contribute to the residue used next.

Take the coefficient of R^(-1) after integrating over the actual local
fluid angular sector and multiplying by R, and then the coefficient
of t^(-1). Equivalently, use the formal residues Res_t Res_R of the
divergence identity. All expansions involved are finite Laurent
expansions with smooth coefficient remainders; differentiating an
integer-power Laurent expansion has zero residue. This is coefficient
extraction, not an assumption of analytic continuation or convergence.

The radial and t derivative terms give zero residues after integration
by parts. The moving angular endpoints supply precisely the two
lateral wall conormal fluxes of(3.1). This can also be obtained first
on a truncated annular sector, where the classical product rule and
parameter differentiation apply, then by comparing the finite powers.

Only the first residuals(2.1) multiplied by the opposite leading normal
derivative contribute to their R^(-1) coefficient. All lower wall
values are zero; multiplying a higher residual or a higher derivative
raises the power. Corrections to the transverse normal/measure are
O(R), and the extra conormal term from v is O(R) times a degree-
preserving derivative, whereas the leading transverse derivative
lowers degree by one. Those terms cannot reach R^(-1) here.
Wall tangential motion has the same higher-order property because
f_i(t,r)=O(r^2). Therefore the required leading flat-wall normal
derivatives, with normals OUTWARD FROM THE FLUID SECTOR, are

    wall1: partial_out F=-n A R^(n-1),
           partial_out G=-m B R^(m-1),
    wall2: partial_out F= n sigma A R^(n-1),
           partial_out G= m sigma B R^(m-1).        (3.2)

Both walls contribute. Their combined coefficient in
G partial_out F-F partial_out G is

    m B(S_(n,1)-sigma S_(n,2))
       -n A(S_(m,1)-sigma S_(m,2)).                 (3.3)

This is the complete lateral boundary term; omitting either part
would change the reflection identity.

## 4. Volume coefficient and the reflection identity

By(2.2), the only volume products contributing to the transverse
residue pair the first bulk residual with the opposite leading term.
The angular endpoints may now be replaced by0,pi/2: their difference
is O(R), while the first integrand times R has degree-1, so moving
them affects higher powers only. Since

    m=-(n+8), n=-(m+8),

the angular coefficient of G L F-F L G is

    B Pi_(n+8)G8_n-A Pi_(m+8)G8_m.                 (4.1)

In particular both minus signs from L F=-G8_n and
sin(m theta)=-sin((n+8)theta) are retained.
Equating the residue of(4.1) to that of(3.3), and using
m=-(n+8), n=-(m+8), gives

    Res_t[B Rraw_n-A Rraw_m]=0.                     (4.2)

From(2.3)--(2.4), the expression inside this residue is

    AB[(n+8)n f_n-(m+8)m f_m]
       =nm AB(f_m-f_n).

The factor nm is nonzero, and(1.1) converts the remaining residue
to a fixed nonzero real factor times C(m)-C(n). Consequently the
complete source obeys

    C(n)=C(-n-8)                                   (REFLECTION)

for every positive allowed n. Both sides are the rational functions
defined by the full operator words. They have no poles at these
arguments. Clearing their fixed denominator gives a polynomial that
vanishes at infinitely many distinct allowed n. Successive polynomial
division, or induction on its degree, implies it is identically zero.
Thus REFLECTION is a rational identity, not a finite-sample inference.

The entire argument retained the two forced states of BOTH columns,
the whole PDE and both wall residuals. The negative-degree column is
used only inside this finite coefficient calculation. No second
physical incidence, hidden-fluid equality, or material PDE extension
has been introduced.

## 5. A smaller full-geometry basis and its actual two-origin consumer

This section is an internal consequence of the preceding attempted
proof, not an accepted downstream fact. Let p,H be the full polynomials
of DERIVATION.md, so C(n)=p(n)/H(n), deg p<=68 and

    H(n)=n product_(b=1)^7(n+b)^8.

Write z=n+4 and lambda=z^2. Then

    H(n)=n E(lambda),
    E(lambda)=lambda^4(lambda-1)^8(lambda-4)^8(lambda-9)^8.       (5.1)

The reflection n -> -n-8 is z -> -z, leaving E invariant. It follows
that p(n)/n is an even polynomial in z. To check that it is a
POLYNOMIAL, a possible pole at n=0 would be carried by reflection
to n=-8; the original rational expression has no pole at -8. Therefore
p(0)=0. After division by n, its degree is at most67; evenness in z
makes the degree at most66. Hence

    C(n)=S(lambda)/E(lambda), deg S<=33.             (5.2)

If p_i are the explicit full geometric word coefficients, those of S
are explicitly

    S_j=sum_(i=2j+1)^68 p_i binom(i-1,2j)(-4)^(i-1-2j),
                         0<=j<=33.                 (5.3)

All odd coefficients of p(z-4)/(z-4) vanish by the proved reflection.
This is a consequence of the FULL Green pairing, not deletion of
individual n-dependent terms or an assumed symmetry of the geometry.

For two allowed positive origins n,m, put lambda_n=(n+4)^2 and
lambda_m=(m+4)^2. The full divided difference is now

    (C_n-C_m)/(n-m)
       =(n+m+8)[S(lambda_n)E(lambda_m)-S(lambda_m)E(lambda_n)]
            /[(lambda_n-lambda_m)E(lambda_n)E(lambda_m)].        (5.4)

Define the degree-at-most60 polynomial

    T(lambda)=S'(lambda)E(lambda)-S(lambda)E'(lambda),
    T(36+u)=sum_(a=0)^60 t_a u^a.                   (5.5)

Every coefficient is an explicit finite convolution of(5.1),(5.3).
If some epsilon in {1,-1} obeys

    epsilon t_a>=0 for ALL 0<=a<=60,
    epsilon t_0>0,                                 (REFLECTED SIGN)

then epsilon (S/E)'=epsilon T/E^2>0 on lambda>=36. Since the actual
lambda_n are strictly increasing with n>=2, (5.4) is nonzero for
distinct actual origins. This contradicts their necessary C_n=C_m=0.
Thus REFLECTED SIGN is a complete additional geometric sufficient test,
using61 scalar coefficient inequalities and the full general geometry.
It is not asserted to follow automatically from the original source.

For the evaluated finite-jet class C=A0+B0/(lambda-9),

    T(lambda)=-B0[E(lambda)/(lambda-9)]^2.

All coefficients of the square after lambda=36+u are nonnegative,
and its constant coefficient is positive. Taking epsilon=-sign(B0)
shows exact inclusion when B0!=0. A complete coefficientwise remainder
test is obtained by adding delta T_a to these reference coefficients
and requiring epsilon delta T_a>=-epsilon T_a^ref, strictly at a=0.
This condition includes every coefficient, also those with zero
reference margin; it is not an unspecified smallness assertion.

The nonzero extra D4(n) coefficient in COEFFICIENT_DIAGNOSTIC.md is
consistent with this identity: D4=(lambda-9)(lambda-1). Reflection
therefore preserves the genuinely additional origin dependence; it
does not revive the disproved two-function simplification.

Here is a more quantitative all-origin condition, with EVERY additional
coefficient explicitly accounted for. For a selected reference B0!=0
put epsilon=-sign(B0) and define the strictly positive numbers

    b_a=[u^a](36+u)^8(35+u)^16(32+u)^16(27+u)^14,
                                        0<=a<=54.              (5.6)

Every factor has positive coefficients and positive constant term,
so b_a>0 throughout this entire range. The reference signed derivative
coefficients are |B0|b_a for a<=54 and zero for55<=a<=60. For the
ACTUAL fully computed coefficients t_a in(5.5), let
delta t_a=t_a+B0 b_a for a<=54. It suffices to check

    eta0=max_(0<=a<=54) |delta t_a|/(|B0|b_a)<1,
    epsilon t_a>=0 for EVERY 55<=a<=60.             (DOMINANCE)

There is no unlisted remainder. This condition gives the actual bound

    epsilon T(36+u)>=(1-eta0)|B0|
          (36+u)^8(35+u)^16(32+u)^16(27+u)^14

for all u>=0. Division by E^2 yields

    epsilon dC/dlambda >= (1-eta0)|B0|/(lambda-9)^2,
                                      lambda>=36.              (5.7)

Integrating between the two physical lambda values proves the COMPLETE
uniform divided-difference bound, for all distinct allowed n,m:

    epsilon (C_n-C_m)/(n-m)
       >=(1-eta0)|B0|(n+m+8)
                /[((n+4)^2-9)((m+4)^2-9)]>0.       (5.8)

Thus this sufficient test has the same quantitative all-origin shape
as the paid reference mechanism, while covering every additional
coefficient by either an explicit low-coefficient error bound or one
of the SIX high-coefficient signs. It is one-sided in those six
directions and is NOT an open-neighborhood claim for arbitrary jets.

Those high signs are concrete. For example, writing S_j for the
coefficient of lambda^j in S and using E_28=1,E_27=-112,E_26=5880,
the three highest coefficients after the shift lambda=36+u are

    t_60=5 S_33,
    t_59=4 S_32+10128 S_33,
    t_58=3 S_31+7936 S_32+10083432 S_33.             (5.9)

The other three high coefficients follow from the same finite
convolution(5.5). Every S_j is the explicit geometric word expression
(5.3), so these are actual finite geometric tests, not unknown field
constants. No claim is made that these highest coefficients are
nonzero for some realizable geometry, or that original equal-data
hypotheses fix their signs. Their exact values are the next structural
cancellation/sign question. The additional D4 coefficient already
evaluated in the diagnostic must also remain in the low coefficients.

## 6. Precise current status

The formal Green calculation and reflected sign test are author
mathematics awaiting independent/native scrutiny. The key proof
obligation to scrutinize is the two-variable residue Green identity
with moving original-wall boundaries in Section3 and its exact
normalization in Section4. All leading lateral terms are printed.
The frozen evaluated theorem is unchanged and does not cite this
developing result. No new fact_id is asserted.

Even if REFLECTION is verified, the general physical implication
forcing REFLECTED SIGN or another exclusion remains unpaid. The
61 inequalities are a checkable sufficient condition, not a proof
for arbitrary CB pairs. General CB and all other open branches
remain OPEN.

Two supplementary DEFAULT-tier exact checks used variable kappa,
nonzero x,y, and nonzero wall coefficients at every order2 through9.
The complete three-pass calculation gave C(2)=C(-10) exactly both
for P=1,kappa(0)=+1 and for P=5,kappa(0)=-1, with all lower rows and
Laurent guard bounds recorded in computation/INDEX.json. These are
coefficient audits only; Sections1--4 are the proposed general proof.
