# Proof of the candidate in STATEMENT.md

UNVERIFIED AUTHOR PROOF. No fact_submit call has been made. All of the
new finite coefficient algebra and the conditional compactness argument
are proved here. Historical C075/C076 are method provenance, not accepted
predecessors. The symbols are defined in the statement.

## 1. Exact recurrence, the two zero walls, and the first resonance

The circular chart has metric diag((1-kappa X)^2,1,1) in (s,X,Y).
Its Laplacian on u is

    Delta_perp u-kappa(1-kappa X)^(-1)u_X
                    +(1-kappa X)^(-2)u_ss.

Substitute u=(1-kappa X)^(-1/2)V. Direct differentiation cancels
the first V_X terms and gives

    (Delta+k^2)u=(1-kappa X)^(-1/2)
       [Delta_perp V+k^2 V+(1-kappa X)^(-2)LV].

This also proves the claimed interpretation for actual fields. For
formal series expand (1-kappa X)^(-2)=sum_(ell>=0)(ell+1)kappa^ell X^ell.
At every j the full recursion is

    Delta_perp V_j=-k^2 V_(j-2)
       -sum_(ell=0)^(j-2-n)(ell+1)kappa^ell X^ell L V_(j-2-ell), (9)

and, for each i,

    V_j(v_i)=-[t^j]sum_(l<j)V_l(theta,t v_i+f_i(theta,t)w_i).    (10)

Every sum or coefficient extraction here is finite. A homogeneous
degree-j solution of a prescribed transverse Laplacian differs from a
particular solution by u(theta)C_j+v(theta)H_j. Its two values fix
both coefficients if sin(jalpha)!=0. If sin(jalpha)=0, the necessary
and sufficient compatibility condition is

    b_2-b_1 cos(jalpha)=P(v_2)-P(v_1)cos(jalpha),                (11)

where P is any particular solution and b_i are the required wall values.
One H_j coefficient then remains free. This proves directly the complete
polynomial-inversion/residual principle used from C075; no intermediate
forcing or kernel is discarded.

The first nonzero coefficient is harmonic and vanishes on both rays.
Degree zero is killed by a wall value. For positive degree, vanishing at
v_1 kills C_n and vanishing at v_2 forces sin(nalpha)=0. Hence n is a
positive multiple of three and V_n=A H_n. Since f_i starts at t^4,
the traces at degrees n+1 and n+2 are zero. Equation (9) gives
V_(n+1)=0 and V_(n+2)=-(k^2+L)A T_0 H_n/[4(n+1)]. Here

    Delta_perp(T_0^a H_j)=4a(j+a)T_0^(a-1)H_j,               (12)

and the same identity holds with C_j, by differentiating homogeneous
harmonic polynomials or by using polar coordinates.

At degree n+3 equation (9) has right side -2kappa(LA)XH_n. The identity
2XH_n=H_(n+1)+T_0 H_(n-1) gives the particular solution

    -kappa(LA)[T_0 H_(n+1)/(4(n+2))
                         +T_0^2 H_(n-1)/(8(n+1))].

It vanishes at v_1 and has value
-kappa(LA)sigma zeta n/[8(n+1)(n+2)] at v_2. The required values
are -n a_1 A and -n sigma a_2 A, because
partial_(w_i)H_n(v_i)=n cos(n arg(v_i)). Apply (11), where
cos((n+3)alpha)=eta sigma, to obtain LA=c_n D A. It also gives (3)
with exactly the specified convention for B. There is no relation
on B at this degree.

In theta the equation for A is A_(theta theta)+mu A=0 with
mu=1/4+b(n+1)(n+2)>0. Its general solution is a combination of
exp(+/-i sqrt(mu)theta). A nonzero 2pi-periodic solution requires
sqrt(mu) to be a positive integer. This proves (2), including all
real and complex phase combinations.

## 2. The first fifth-wall entry

A displacement f_i begins by increasing normal degree by three.
Its coefficient of t^5 increases degree by four, and therefore first
acts on V_n at degree n+4. It cannot enter any earlier PDE coefficient:
the PDE coefficients depend on the fixed circular metric, not on the
wall graphs. At n+4 the full PDE is

    Delta_perp V_(n+4)=J_n^2 A T_0 H_n/[4(n+1)]
                                      -3kappa^2 lambda A X^2 H_n. (13)

There is no B, since (9) uses degrees at most n+2. Use

    4X^2H_n=H_(n+2)+2T_0 H_n+T_0^2 H_(n-2)

and (12) to obtain the first two lines of Q_4 as a particular solution.
All its terms vanish at v_1. Its value at v_2 is
kappa^2 lambda sigma eta zeta n/[8(n+1)(n+3)], using
sin(2alpha)=-eta zeta. The last H_(n+4) term of Q_4 cancels this,
because sin((n+4)alpha)=sigma eta zeta. Thus Q_4 solves (13)/A
and has both ray values zero.

The only nonzero shifted lower trace at degree n+4 is
g_i partial_(w_i)(A H_n). A quartic displacement of V_(n+1)
is zero, and two displacements of V_n have degree at least n+6.
This proves the two printed ray conditions. The harmonic correction
in (4) has their values, since

    C_(n+4)(v_1)=1, H_(n+4)(v_1)=0,
    C_(n+4)(v_2)=-sigma/2, H_(n+4)(v_2)=sigma eta zeta.

The degree is nonresonant, so the correction is unique. This proves
(4) without any assignment of B or any series-convergence assumption.

## 3. Full degree n+6 equations and the free terms

Degree n+5 is nonresonant. Equations (9)-(10) therefore solve it
uniquely, including h_i. It has no influence on degree n+6: the PDE
there uses degrees at most n+4, and a wall displacement costs at least
three degrees. This is a degree argument, not a truncation.

At degree n+6 the only possible lower trace terms are: the seventh
wall coefficient acting on V_n; the fifth coefficient acting on
V_(n+2); the quartic coefficient acting on V_(n+3); and two quartic
displacements of V_n. The sixth coefficient acting on V_(n+1) is
zero. The last of the listed terms also vanishes, since
partial_(w_i)^2 H_n(v_i)=-n(n-1)sin(n arg(v_i))=0.
Since partial_(w_i)T_0(v_i)=0, the two complete required values are

    b_1=-n d_1 A-a_1[t_1 A+(n+3)B]+n g_1 J_n A/[4(n+1)],
    b_2=-n sigma d_2 A
        -a_2[sigma cos(alpha)t_1 A+(n+3)eta sigma B]
        +n sigma g_2 J_n A/[4(n+1)].                       (14)

The derivative of P_3 at v_1 is

    -kappa lambda[(n+1)/(4(n+2))+(n-1)/(8(n+1))]=t_1.

At v_2 both cos((n+/-1)alpha)=sigma cos(alpha), and the normal
derivative of C_(n+3) vanishes at both rays. This proves the second
derivative value of P_3 used in (14).

The complete PDE right side at this degree is

    -(k^2+L)V_(n+4)-2kappa X L V_(n+3)
       -3kappa^2 X^2 L V_(n+2)-5kappa^4 X^4 L V_n.         (15)

The ell=3 term is zero because V_(n+1)=0; every other possible term
has been displayed. Split its residual (required boundary difference
minus the particular-solution difference) into B, g_i, and background.

For B the PDE right side is -2kappa(LB)XH_(n+3). The calculation in
section 1 applied with j=n+3 gives its particular-solution difference
-kappa(LB)eta sigma zeta(n+3)/[8(n+4)(n+5)]. The B part of
b_2-sigma b_1 is -(n+3)eta sigma D B. Thus the B residual is

    eta sigma(n+3)kappa zeta/[8(n+4)(n+5)] T_(n+3)B.       (16)

The changed part delta V_(n+4) in (4) is harmonic. Equation (12)
therefore gives the particular solution
-T_0(k^2+L)delta V_(n+4)/[4(n+5)] for its part of (15).
Its values at the two rays are respectively
n(k^2+L)(g_1 A)/[4(n+5)] and
n sigma(k^2+L)(g_2 A)/[4(n+5)]. Subtract these from the last terms
of (14). With g=g_2-g_1, the exact additional residual is

    R_g=n sigma/4[g J_n A/(n+1)-(k^2+L)(g A)/(n+5)].       (17)

This is where the tangential derivatives of the varying wall enter.
In particular they were not omitted by treating g as a constant.

For completeness the rotational background residual is evaluated next.
It is sigma R_0 A, with R_0 as printed in the statement. To check all
of it without a large Cartesian expansion, divide (15)'s background
by A and substitute P_3, Q_4, V_(n+2)/A:

    F_bg=-J_n Q_4-2kappa lambda X P_3
         +3kappa^2 lambda J_n X^2 T_0 H_n/[4(n+1)]
         -5kappa^4 lambda X^4 H_n.                         (18)

Only angular offsets +/-2,+/-4, and the C terms matter in the ray
difference of a particular solution. The H_n terms have zero
difference. The coefficients of T_0 H_(n+2), T_0^3 H_(n-2),
H_(n+4), and T_0^4 H_(n-4) in (18) are, respectively,

    u_2=3kappa^2 lambda J_n/[16(n+3)]
        +kappa^2 lambda^2/[4(n+2)]
        +3kappa^2 lambda J_n/[16(n+1)]-5kappa^4 lambda/4,
    u_-2=kappa^2 lambda J_n/[4(n+1)]
                          +kappa^2 lambda^2/[8(n+1)]-5kappa^4 lambda/4,
    u_4=kappa^2 lambda J_n n/[8(n+1)(n+3)]-5kappa^4 lambda/16,
    u_-4=-5kappa^4 lambda/16.

These follow from twice applying 2XH_j=H_(j+1)+T_0 H_(j-1).
At n=3 the notation T_0^4 H_-1 means -T_0^3 H_1, a polynomial;
its inverse below is -T_0^4 H_1/[20(n+1)]. This explains that
endpoint without using a singular polynomial or omitting its term.
By (12), and sin(2alpha)=-eta zeta, sin(4alpha)=eta zeta,
the normalized ray difference of this H part is eta zeta times

    -u_2/[8(n+4)]+u_-2/[16(n+2)]
                         +u_4/[4(n+5)]-u_-4/[20(n+1)]=Z. 

Combining denominators gives exactly the displayed expression for Z.
The C part of (18) is 2kappa lambda n a_1 X C_(n+3).
Its particular solution is

    kappa lambda n a_1[T_0 C_(n+4)/(4(n+5))
                                +T_0^2 C_(n+2)/(8(n+4))].

Both cos((n+4)alpha) and cos((n+2)alpha) equal -sigma/2.
Its ray difference is consequently
-3sigma kappa lambda n a_1(3n+13)/[16(n+4)(n+5)].
Finally, the background part of b_2-sigma b_1 in (14) is
sigma[-n(d_2-d_1)+(a_1+eta a_2/2)t_1]A. This proves the formula
sigma R_0 A for the full background residual.

Sum (16), (17), and sigma R_0 A and set the total equal to zero
as required by (11). Solving for T_(n+3)B gives (5), since

    (k^2+L)(gA)-gJ_n A=g''A+2g'A'.

After this scalar condition holds, the first wall fixes the C_(n+6)
correction; H_(n+6) remains free. This proves that all free resonant
coefficients named in the statement are retained.

## 4. Exact frequency coefficients and the diagnostic case

On e^(iell theta), T_(n+3) has multiplier

    kappa^2[1/4+b(n+4)(n+5)-ell^2].                       (19)

The contribution of g_q A_m to the bracket in (5) is

    kappa^2[-2m q-q^2+4b(n+2)-4(k/kappa)^2/(n+1)]g_q A_m.

Use m^2=1/4+b(n+1)(n+2) in (19) at ell=m+q to obtain (6).
The background multiplier at ell=+/-m is 6kappa^2 b(n+3)>0.
If (19) is zero, the periodic Fourier equation requires zero total
forcing at that ell and leaves that homogeneous coefficient free.
All nonzero multipliers can be divided: for fixed n, their inverses
are bounded outside the finite kernel and decay like ell^(-2), so
the solution of (5) is smooth when the forcing is smooth. This is
solvability of this one equation, not convergence of the normal series.

For n=3 and b=3/80, (19) uses 1/4+b*7*8=47/20, not an integer
square, so B has no periodic homogeneous term. At m=1,q=1 the
dimensionless numerator in (6) is -9/4-(k/kappa)^2 and the
denominator is -33/20. The prefactor is 7/(kappa eta zeta) and
g_1=epsilon/2. This gives (7); the negative-frequency calculation
is identical. At least one of A_(+/-1) is nonzero, and
9+4(k/kappa)^2>0. The condition 2 in S_(3/80) would require
(j+1)(j+2)=100, which lies strictly between 9*10 and 10*11 and
is not attained by any integer j. This proves assertion 4.

For example the zero-frequency term of B is also retained:

    B_0=35epsilon[7-4(k/kappa)^2](A_1+A_-1)
                                     /[94kappa eta zeta].

It may vanish, which is why the nonzero +/-2 coefficients, not a
presumed nonzero mean, are the robust diagnostic.

## 5. Conditional compact-space obstruction

We first prove the needed property of S_b rather than import it from
C076. If infinitely many positive m belong to S_b, their associated
n satisfies

    n+3/2=sqrt(m^2/b+(b-1)/(4b))
         =m/sqrt(b)+O(1/m).                               (20)

If 1/sqrt(b) is irrational and two distinct large admissible m,m'
had bounded positive difference infinitely often, pass to a subsequence
with m'-m=h a fixed positive integer. The integer n'-n is bounded;
pass again so it is constant. Equation (20) makes it tend to
h/sqrt(b), an irrational number, a contradiction.

If 1/sqrt(b)=u/v is a reduced positive rational, the defining equality
is

    (2um-v(2n+3))(2um+v(2n+3))=u^2-v^2.

For u!=v only finitely many integer factor pairs are possible. For
u=v reduction gives u=v=1 and 2m=2n+3, impossible by parity.
Thus S_b is finite in this case. Reflection to negative m shows in
all cases that after removing a finite set, its minimum pairwise
spacing is arbitrarily large.

Now suppose the infinite family in assertion 5 exists. Its leading
angular functions A_j have distinct positive frequencies m_j tending
to infinity, each supported in {m_j,-m_j}. Normalize their L2 norms
to one by scaling the corresponding formal jets; linearity preserves
every compatibility identity. If all their angular coefficients belong
to M, the leading equation gives A_j in M. From (4), taking any
coefficient or polynomial evaluation where H_(n+4) is nonzero, we
also obtain cos(r theta)A_j in M, because g_1=0, g_2=epsilon cos(r theta)
and Q_4 has constant coefficients.

After discarding finitely many j, spacing greater than 4r and m_j>2r
ensure that the four frequencies +/-m_j+/-r lie outside S_b and
that these four-element sets are disjoint for distinct j. The vectors
cos(r theta)A_j are therefore mutually orthogonal members of
M intersect H_(S_b)^perp, each with norm 1/sqrt(2). This intersection
is infinite dimensional.

For a compact K:H_(S_b)->L2(T), put S=inclusion+K and let P be
orthogonal projection onto H_(S_b). If Sh lies in H_(S_b)^perp,
then (I+PK)h=0. The kernel of I+PK is finite dimensional: otherwise
an orthonormal sequence h_j in the kernel would have PKh_j with a
convergent subsequence by compactness, but h_j=-PKh_j cannot have
such a subsequence. It follows that
S(H_(S_b)) intersect H_(S_b)^perp is contained in the image of that
finite-dimensional kernel and is finite dimensional. This contradicts
the preceding paragraph and proves assertion 5.

Finally, for actual smooth germs, pick finitely many fixed transverse
directions strictly inside the sector. For sufficiently small positive
rho their entire theta circles are in the actual common fluid, uniformly
in theta. If all these slices lie in a closed M, Taylor's formula,
with uniform smooth remainder on the compact theta circle, shows
successively that every directional normal Taylor coefficient belongs
to M: subtract the lower coefficients, divide by rho^j and take its
L2 limit. Finitely many such directions determine all coefficients of
a homogeneous degree-j polynomial, so all angular coefficients belong
to M. The multiplier (1-kappa X)^(1/2) is theta independent on each
slice and does not change membership. No value through material is
used. This completes the proof of the stated conditional result.

## Verification and dependency boundary

The written identities prove all n, including n=3. As a check only,
computation/max2_round7_coupling_check.py was run under pharos compute
DEFAULT; at n=3,6,9 for both eta signs it independently inverts the
Cartesian polynomial Laplacian and checks Q_4, both traces, the full
background residual, the B residual and the g residual. All 36 checks
passed. Two earlier executions reached the same checks but failed
writing their JSON because the wrapper changes working directory; the
output path was fixed to the script's own computation directory. These
were output-path failures, not mathematical or verifier verdicts.

No accepted predecessor is needed for this formal/local statement.
The physical hypothesis that actual common one-sided jets exist is not
proved by this candidate for arbitrary obstacle pairs. In particular
the conditional infinite-family assumption is not manufactured from
the arithmetic set S_b. No normal convergence, global continuation,
prescribed-plane realization, novelty priority or general uniqueness
is claimed.
