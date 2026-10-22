# Evaluated delayed Q=3 obstruction and its finite-jet geometric extension

Stage11 author stage11b, round02. PHAROS. AUTHOR_UNVERIFIED.
Classification SCOPED_PAIR_EXCLUSION candidate, separate from the
frozen finite-order theorem. No fact_submit, no native acceptance.

This file derives an ALL-ORIGIN formula from the full degree n+8
two-wall equations. Its hypotheses are extra local geometric identities,
not conclusions from equal far fields and not a replacement for the
general Q=3 problem. No physical pair is constructed.
Sections8--9 prove that these identities need only hold to the explicitly
bounded finite tangential jet order P+13 at the selected point; no straight
arc or exact polynomial wall germ is needed in that stronger conclusion.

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
unique smooth inverse given in DELAYED_Q3(1.3)--(1.4); that formula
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

This is the same complete functional as DELAYED_Q3(4.1).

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
candidate. The general full functional of DELAYED_Q3 remains necessary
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

Normalize all arrays of DELAYED_Q3 by the SAME h_n. Their initial
pair becomes (0,1). The derivative operator on any angular pair is
partial_t+ell_n minus the real rotation by tau times its frequency.
It maps F_r into F_(r-1), its square into F_(r-2). By (9.2) its
difference from the reference derivative maps F_r into F_(r+N-1),
and the square difference into F_(r+N-2). The latter follows either
by applying the two operators successively or by expanding the
derivative of their coefficient difference; that derivative loses
one further order and no more.

Every normalized Qhat_a for 0<=a<=6 is the full polynomial operator
in DELAYED_Q3(2.1)--(2.4), and consequently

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
lP/3 is noninteger. The explicit Laurent inverse in DELAYED_Q3(4.5)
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
