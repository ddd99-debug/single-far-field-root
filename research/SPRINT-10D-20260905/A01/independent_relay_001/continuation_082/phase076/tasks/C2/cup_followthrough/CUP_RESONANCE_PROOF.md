# Complete cup-screen candidate: a fifth-jet resonance excludes the whole B1 disk

Author proof and exact arithmetic certificate; no verifier call. This is a scoped exclusion of the specified B1 cup family, not original uniqueness. RH_MODE=RETHLAS_ONLY; HISTORY_AWARE.

## Statement

For every R>=2delta>0 in B1's smooth cup family

    F=((r-R)/delta)^2+exp((z-h)/epsilon), D={F<1},
    epsilon=delta/(2sqrt(2)), h=epsilon log2,
    a=R-delta/sqrt(2), Sigma={z=0,rho<a},

the actual coefficient-one axial-plane sound-soft field does NOT vanish identically on Sigma. The assertion holds at every positive wavenumber, and therefore applies in particular to B1's normalized k=1 setting and its exact rotation/scaling back to the frozen original k,d.

## Dependencies and exact scope

Use B1's proved smooth one-sided cup geometry, connected exterior, and rotation invariance of its actual field. The proof uses smoothness up to the original wall, actual Helmholtz, the physical finite-boundary-order lemma carried in phase033/P.md and phase061/continuation_002/SUBMITTED_PROOF.md Appendix F, and analytic Cauchy uniqueness on interior fluid. Here finite order means: a nontrivial real Helmholtz solution smooth to a smooth Dirichlet wall has a nonzero finite jet at each wall point. For the actual plane field a suitable nonzero real phase cannot vanish on an exterior open set, by connected-domain continuation and its plane plus O(1/r) behavior. These are the exact carrying hypotheses; no comparison equality at infinity or through a solid is used.

The algebraic identity below is certified by exact rational computations PLUS a proved finite rational-degree bound. It is not inferred from an unrestricted finite list of modes.

## 1. The historical tests and why they do not decide this cup

The phase061 bounded proportional-pocket theorem requires two actual same-plane fields proportional on a selected bounded overlap component; it forbids a C1 pocket boundary and otherwise requires transverse rational-angle curves. For reflection S:z->-z, U composed with S instead has incidence exp(-ikz), not exp(ikz). Its same-plane statement cannot be applied literally. Its local finite-order argument would still allow the present transverse right-angle edge even if carried over to opposite incidences.

The phase061 complete-mouth theorem additionally requires the mouth-plane normal nu to satisfy nu·d=0 and the old-wall rim to satisfy nu_D·nu=0. The cup has nu=d and nu_D·nu=1/sqrt(2) at the inner rim. Both requirements fail. Its common reflected pocket has a transverse corner, not a C1 boundary.

At the inner circle the two outward normals are n1=(-e_rho+e_z)/sqrt(2), n2=(-e_rho-e_z)/sqrt(2). They are orthogonal; the circle is a complete rational-angle edge. Their twist tau=<n1',n2> is zero. Reflection swaps the genuine normal coordinates X,Y, so the two wall graphs have a2=b2 and a3=b3 exactly. The phase068 undivided cubic equation therefore reads 0=0. Its period theorem expressly assumes nonzero twist. The phase069 degenerate version likewise gives no exclusion when both tau and cubic defect vanish. The inspected phase070/071 complete circular theorems instead require angle pi/3 or2pi/3 and special quadratic/cubic jets; those hypotheses are absent here. None of these failures establishes compatibility.

## 2. Exact scaling, gauge, and geometry jets

Put ell=delta/sqrt(2)>0 and use dimensionless meridian variables

    x=(rho-a)/ell, y=z/ell, A=a/ell=R/ell-1,
    T=1/A, L=(k ell)^2.

The geometric restriction gives A>=2sqrt(2)-1 and

    0<T<=1/(2sqrt(2)-1)<4/7,       L>0.                (2.1)

Let u(x,y) be the actual axisymmetric field in these variables. Its equation is

    u_xx+u_yy+(A+x)^(-1)u_x+L u=0.

Set v=sqrt(A+x)u near the rim. Direct differentiation gives the exact equation

    v_xx+v_yy+Q(x)v=0,
    Q(x)=L+1/[4(A+x)^2]
        =q0+q1 x+q2 x²+O(x³),
    q0=L+T²/4, q1=-T³/2, q2=3T⁴/4.                 (2.2)

The gauge is smooth, positive, and independent of y; it preserves zero traces, finite order, and y parity.

The inner physical wall has the exact meridian graph x=g(y), with

    r(y)=1-sqrt(2-exp(2y)),
    g(y)=sqrt((A+r(y))²-y²)-A.

Expanding the square identities, without approximating the defining geometry, gives

    r(y)=y+(3/2)y²+(13/6)y³+(29/8)y⁴+(841/120)y⁵+O(y⁶),
    g(y)=y+c2 y²+c3 y³+c4 y⁴+c5 y⁵+O(y⁶),
    c2=3/2-T/2,
    c3=13/6+T²/2,
    c4=29/8+3T²/4-5T³/8,
    c5=841/120+13T²/12-3T³/2+7T⁴/8.                (2.3)

These are exact Taylor coefficients. The supplied Fraction program obtains r's coefficients from s(y)^2=2-exp(2y), s(0)=1, and checks these formulas through the recurrence used below.

## 3. Whole disk zero would supply odd finite jets at its physical rim

Suppose U=0 on the whole Sigma. At each interior disk point, U(x)+U(Sx) has zero value and zero normal derivative. The normal Helmholtz recursion and analyticity give U=-U composed with S near that point. This identity propagates only in the local common fluid component; no continuation to infinity is asserted.

At a rim point, that common fluid contains the wedge between the two inner walls, incident to the disk. Equality there and smoothness up to each actual wall imply equality of all limiting jets. Hence the meridian Taylor jet of v at the rim is odd in y. All its homogeneous terms P_j(x,y) are odd in y. The physical wall condition also gives the formal identity v(g(y),y)=0. These statements concern actual smooth jets, not a fabricated analytic extension through the solid.

There is a finite first nonzero transverse order n: finite physical boundary order supplies a nonzero full jet, and axisymmetry removes dependence on the angular coordinate along the rim, so vanishing of every meridian jet would make the full jet flat. The lowest equation from (2.2) is Delta P_n=0. A homogeneous harmonic polynomial odd in y is a scalar multiple of H_n=Im(x+iy)^n. Since its restriction to the wall tangent x=y vanishes, Im(1+i)^n=0. Thus n is a positive multiple of4.

The nonzero scalar leading amplitude can be divided out for this algebraic test. Normalize

    P_n=H_n/(-4)^(n/4).                               (3.1)

This is a test normalization of an existing nonzero jet, not a change to the original physical incidence. All subsequent compatibility equations are homogeneous in that amplitude.

## 4. Complete first resonant recurrence

For j=1,...,4 let P_(n+j) be the odd homogeneous term of degree n+j. At each degree (2.2) gives

    Delta P_(n+j)=-sum_(l=0)^(j-2) q_l x^l P_(n+j-2-l),       (4.1)

where the sum is empty at j=1. Only q0,q1,q2 occur. In a homogeneous odd polynomial of degree d, write

    P_d=sum_(r odd) p_r x^(d-r)y^r.

If the right side of (4.1) has coefficients b_r, one particular solution is p1=0 followed by

    p_(r+2)=[b_r-(d-r)(d-r-1)p_r]/[(r+2)(r+1)].       (4.2)

The full solution differs by a scalar multiple of H_d. At j=1,2,3, H_(n+j)(1,1) is nonzero, so the coefficient of y^(n+j) in the whole boundary substitution uniquely fixes that scalar. At j=4, H_(n+4)(1,1)=0. Therefore the coefficient of y^(n+4) already forced by (4.1) and the previous wall equations MUST vanish. Denote it by E_n(T,L). It is independent of the chosen particular solution, because the remaining harmonic freedom has zero diagonal value.

The exact result of this recurrence is

    E_n(T,L)=n[-133/120+T
       +(7/8-7/[24(n+1)(n+3)])T²
       +(9T-7)L/[6(n+1)(n+3)]],       n in4N.         (4.3)

The next section supplies a finite exact identity certificate for EVERY n, not just the sampled orders.

## 5. Why the 17-row exact certificate proves the all-n identity

Work over the coefficient field Q(T,L) and introduce xi=x+iy, eta=x-iy. The recursively generated particular solutions and their odd harmonic corrections, starting from H_n, remain in the sparse class of linear combinations of

    [xi^(n+a)eta^b-eta^(n+a)xi^b]/(2i),

with a,b>=0 and a+b=j at degree n+j, up to the common normalization (-4)^(n/4). Starting with H_n, multiplication by x=(xi+eta)/2 preserves this finite shifted-exponent form. The complex Laplacian is 4 partial_xi partial_eta. A particular inverse on such a term increases both exponents by1 and divides its coefficient by

    4(n+a+1)(b+1).                                   (5.1)

Through degree n+4, any such inversion starts at normal excess at most2. Consequently every n-dependent denominator introduced belongs to {n+1,n+2,n+3}. There are at most four recursive steps; the deliberately loose common denominator

    D(n)=(n+1)^4(n+2)^4(n+3)^4                       (5.2)

therefore clears every n-dependent denominator in the entire recurrence. Boundary scalar division at j=1,2,3 introduces no further n factor: after removal of (-4)^(n/4), the diagonal harmonic values are Im(1+i)^j, fixed nonzero constants.

To check the degree, substitute x=g(y)=y G(y), where G=1+c2 y+c3 y²+c4 y³+c5 y⁴+O(y⁵). A shifted monomial contributes powers (G+i)^(n+a)(G-i)^b. After removing (-4)^(n/4), its coefficient at additional order h<=4 is a polynomial in n of degree at most h, since the only n dependence comes from binomial(n+a,r) with r<=h. The base factors (1+i)^(n+a)(1-i)^b divided by (-4)^(n/4) are fixed constants depending on a,b. Each boundary substitution consumes h of the available excess degree; an inversion consumes2, and a potential factor x^l consumes l. Along every recursive path the total excess budget is at most4. Thus the full normalized E_n is a rational function of n growing at most as n^4. Combined with (5.2), D(n)E_n is a polynomial in n of degree at most12+4=16, with coefficients in Q(T,L). The right side of (4.3), multiplied by D(n), has degree at most16 as well.

`cup_all_n_certificate.py` executes (4.1)-(4.2) and the complete boundary substitutions in exact Fraction polynomial arithmetic in T,L, with no floating point. It checks equality of every coefficient against (4.3) at the 17 distinct values n=4,8,...,68. The saved output and JSON report all17 exact identities. Thus D(n) times the difference is a polynomial of degree at most16 with17 distinct roots over Q(T,L), and is identically zero. D(n) is nonzero for all n in4N. This proves (4.3) for every allowed leading order.

There is no inference from unrestricted finite tests: the independently stated shift-exponent denominator and degree argument is what makes the finite certificate decisive. The real-monomial implementation and the complex-monomial bound compute the same obstruction because the lower three degrees have unique solutions after their wall conditions, and the fourth obstruction is independent of harmonic particular-solution choices.

## 6. Strict sign and contradiction

For N=(n+1)(n+3)>0, (2.1) gives 9T-7<0 and

    E_n/n < -133/120+4/7+(7/8)(4/7)^2
            =-211/840<0.                             (6.1)

Here L>0, and dropping both negative terms -7T²/(24N) and (9T-7)L/(6N) only increases the expression. The inequalities hold for every permitted R,delta and every positive physical k. Therefore the required resonant compatibility E_n=0 is impossible for every allowed finite leading order.

This contradicts the whole disk-zero assumption. The B1 cup family cannot realize that membrane. No infinite axial-germ solution remains unexcluded for this exact family; a change in its physical wall jets would be a different family and would require a fresh test.

## First false arrow, limitations, and reproduction

The false construction arrow is: the specified B1 cup can satisfy its exact full-disk zero condition under its actual axial plane. The obstruction uses the entire disk only to force its rim parity and then a finite resonant wall compatibility; it keeps both actual old-wall traces. The old cubic tests alone do not exclude the cup, and their scope was not silently widened.

This does not exclude all smooth cups, all membrane geometries, or the original full obstacle class. The algebraic identity uses an exact computational certificate and the complete degree proof above. It has not been submitted to a verifier by C2.

Reproduce with the installed interpreter by running `cup_all_n_certificate.py`; it imports `cup_resonance.py` in the same directory and uses only standard-library fractions, math and json. No SymPy was available; its failed import is recorded separately. The source programs, exact outputs and all rejected finite-only framing are preserved.

Terminal verdict for this support lane: CHECKPOINT (scoped author exclusion awaiting independent review; original problem unresolved).
