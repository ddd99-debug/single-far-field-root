# Stage09 independent reconstruction

Completed independent reconstruction from the candidate geometry/PDE and
the two expressly allowed accepted facts. Candidate formulas were tested
as conjectures, not used as axioms. The complete permitted candidate is
preserved as `INPUT_CANDIDATE.md` in this frozen package.

## 1. Permitted basis and physical jet

The only imported accepted facts are e134fee5ad2d6fa8 and
2c98210dc59fde04, with their full accepted proofs. Their old draft headings
inside the proof text are not treated as current status. The latter's
external predecessor edce6d1507222d53 was not opened; no extra assertion
from it is imported. Smooth one-sided jets and finite order are supplied
by the two permitted accepted statements themselves, with the finite-order
argument also given internally in each accepted proof.

Assume equal complete far fields for contradiction. The accepted basis
identifies the actual fields only in the unbounded common fluid E. The
positive local common-fluid quadrant at each exposed crossing lies in E;
limits give their equal full one-sided jets. Each jet satisfies the PDE
from its own fluid side and each full original wall substitution. No
Helmholtz continuation through material is asserted.

Every nonzero real constant projection of U1 has finite boundary order
at every original wall point. It is nonzero in its connected own exterior:
on the ray Rd its incident part is a nonzero sinusoid plus O(1/R).
Thus the real physical space has dimension two. If all transverse Taylor
sections of a projection vanished along the loop, their s derivatives
would vanish too, contrary to the accepted finite boundary order.

## 2. Direct conjugation in the candidate frame

Write rho=X^2+Y^2, u=xX+yY, h=1-u, Rrot=X partial_Y-Y partial_X,
and D=partial_s-tau Rrot. Let q=xi1 X+xi2 Y and r=eta1 X+eta2 Y.
The metric follows directly from Phi_s=hT+tau(Xe2-Ye1): its determinant
is h^2 and its inverse has g^ss=h^-2, g^sX=tau Y h^-2,
g^sY=-tau X h^-2. Consequently

    Delta=Delta_perp-(x partial_X+y partial_Y)/h+h^-1 D h^-1 D.

Put U=h^-1/2 V; zero trace on either actual wall is equivalent to V=0.
Since Dh=-q and Dq=r, direct differentiation gives

    h^1/2(Delta+k^2)h^-1/2
      =Delta_perp+k^2+h^-2(D^2+Kc/4)
        +2h^-3 qD+(1/2)h^-3 r+(5/4)h^-4 q^2.             (2.1)

In particular its degree-preserving, degree-one and degree-two pieces are

    L0=D^2+V0,
    L1=2uD^2+2qD+(Kc/2)u+r/2,
    L2=3u^2D^2+6uqD+(3Kc/4)u^2+(3/2)ur+(5/4)q^2.      (2.2)

This calculation uses the actual wall-adapted twist, not Frenet torsion.
For a first nonzero transverse degree n, denote V_(n+j) by P_j.
All lower states vanish, and the complete PDE rows needed here are

    Delta_perp P0=0, Delta_perp P1=0,
    Delta_perp P2=-L0 P0,
    Delta_perp P3=-L0 P1-L1 P0,
    Delta_perp P4=-L0 P2-L1 P1-L2 P0.                    (2.3)

Higher operator terms multiply zero lower states at these degrees.
This is a finite jet calculation; no infinite formal solution is assumed.

## 3. First two solved rows

Let H_j=Im(X+iY)^j and C_j=Re(X+iY)^j. The two axis traces of
harmonic P0 force n to be positive even and at least two, with P0=A H_n.
Direct substitution in both original graphs gives

    P1=-n A(a C_(n+1)+e H_(n+1)).

Set

    p=-(A''+(V0-n^2 tau^2)A)/(4(n+1)),
    q0=n(2tau A'+tau' A)/(4(n+1)).

Before imposing the second wall, P2=rho(p H_n+q0 C_n)+c2 C_(n+2)
+Bamp H_(n+2). The two wall values give respectively

    c2=n[(n+1)ae-b]A-q0,
    c2=n[(n+1)ae+f]A+q0.

Thus the first compatibility is exactly

    tau A'+[tau'/2+(n+1)(b+f)]A=0.                      (3.1)

Writing delta=b+f and v=(f-b)/2, the full second row is

    P2=rho(p H_n-(n delta A/2)C_n)
       +n[(n+1)ae+v]A C_(n+2)+Bamp H_(n+2).            (3.2)

Bamp is an unrestricted smooth periodic next amplitude at this stage.
It must be retained in P3 and the next compatibility; it is not zero
and is not assumed to satisfy a homogeneous equation.

## 4. Accepted-frame and actual-source reconciliation

In the accepted e134 chart use coordinates (u_old,v_old)=(Y,X).
If its arclength orientation agrees with the candidate orientation, then

    kappa1_old=y, kappa2_old=x, tau_old=-tau,
    alpha1_old=2a, alpha2_old=-2e,
    beta1_old=6b, beta2_old=-6f, delta_old=6delta.

For epsilon_n=(-1)^(n/2), Im(Y+iX)^n=-epsilon_n H_n, hence
A_old=-epsilon_n A. Substitution in the accepted transport gives (3.1),
including its sign and the factorial six. If the orientations disagree,
first reverse the accepted arclength; both derivatives and twist change
sign and the same candidate-s equation results.

Since h^-1/2=1+O(|X|+|Y|), U and V have the same leading polynomial.
The original normals are nu1=e2 and nu2=e1 at the curve. Therefore, with
the original wall parameters exactly as printed in the card,

    q1(s,t)= n A(s)t^(n-1)+O(t^n),
    q2(s,t)=-n epsilon_n A(s)t^(n-1)+O(t^n).             (4.1)

These also follow by substituting A_old into both accepted source formulas.
They are Taylor coefficients: the (n-1)-st derivatives equal (n-1)!
times the displayed coefficients. The factor h and the perturbed normals
only change later orders. Neither a source-normal sign nor a factorial
has been absorbed into delta.

## 5. Direct complex-polynomial finite rows, all positive even n

This is a finite Cartesian implementation using z=X+iY, zbar=X-iY;
it does not use angular integration. We apply it separately to actual
real projections; 2 Re below is the real-polynomial representation, not
a restriction on the two phases of the original complex field.
Divide by a nonzero real leading
amplitude A and write P_j/A=2 Re sum_b c_(j,b) z^(n+j-b) zbar^b.
The notation 2 Re is an identity of real polynomials; equal monomials
are added, never assumed linearly independent. Set ell=A'/A and

    D_m c=c'+(ell-i m tau)c,   HOp_m c=D_m(D_m c)+V0 c.

Let u_+=(x-iy)/2, u_-=(x+iy)/2, q_+=(xi1-i xi2)/2,
q_-=(xi1+i xi2)/2, r_+=(eta1-i eta2)/2, r_-=(eta1+i eta2)/2.
For sigma in {+,-}, define the coefficient operator

    M_sigma(m)c=2u_sigma D_m^2 c+2q_sigma D_m c
                   +(Kc u_sigma/2+r_sigma/2)c.

The three degree-two coefficient operators are

    N_++(m)c=3u_+^2 D_m^2 c+6u_+q_+ D_m c
                +(3Kc u_+^2/4+3u_+r_+/2+5q_+^2/4)c,
    N_--(m)c=3u_-^2 D_m^2 c+6u_-q_- D_m c
                +(3Kc u_-^2/4+3u_-r_-/2+5q_-^2/4)c,
    N_+-(m)c=6u_+u_- D_m^2 c+6(u_+q_-+u_-q_+)D_m c
                +[3Kc u_+u_-/2+3(u_+r_-+u_-r_+)/2
                   +5q_+q_-/2]c.

Every derivative here acts on all coefficients in its argument. These
operators follow simply by multiplying (2.2) in z,zbar. They preserve
all s dependence; no constant-coefficient geometry is used.

The complete finite row coefficients are as follows. At every displayed
row, coefficients not listed are zero.

    c00=-i/2,
    c10=-n(a-ie)/2,
    c21=-HOp_n c00/[4(n+1)],
    c20=n[(n+1)ae+v]/2-i zeta/2,       zeta=Bamp/A,

    c31=-[HOp_(n+1)c10+M_+(n)c00]/[4(n+2)],
    c32=-M_-(n)c00/[8(n+1)],

    c41=-[HOp_(n+2)c20+M_+(n+1)c10+N_++(n)c00]/[4(n+3)],
    c42=-[HOp_n c21+M_-(n+1)c10+N_+-(n)c00]/[8(n+2)],
    c43=-N_--(n)c00/[12(n+1)].                          (5.1)

Here and below ell=-tau'/(2tau)-(n+1)delta/tau, as already derived.
The still missing c30 and c40 are fixed by the explicit wall formulas
below, while Im c40 remains free. The inverse Laplacian used in (5.1) is

    Delta_perp[z^(p+1)zbar^(q+1)/(4(p+1)(q+1))]
        =z^p zbar^q.                                   (5.2)

Thus none of the denominators vanishes for n>=2. There is no discarded
solution of the PDE rows: a homogeneous harmonic remainder is always
an arbitrary real combination of C_(n+j), H_(n+j), and is kept in c_j0.

For a graph coefficient vector q=(q1,q2,q3,q4), put
u_q(t)=q1 t+q2 t^2+q3 t^3+q4 t^4. Define, for 0<=r<=4,

    E_r(p,q;u)=[t^r](1+i u(t))^p(1-i u(t))^q
       =sum_(h=0)^r sum_(l=0)^h binom(p,l)binom(q,h-l)
                          i^l(-i)^(h-l)[t^r]u(t)^h.    (5.3)

Every binomial is a falling factorial divided by its integer factorial;
there are at most five summands in either outer index. Equation (5.3)
is the finite binomial theorem, valid even if a falling factorial vanishes.
For a polynomial array C, define its wall coefficient at excess degree r by

    W1_r(C)=2 Re sum_(j,b) c_jb
                  E_(r-j)(n+j-b,b;u_(a,b,c,d1)),
    W2_r(C)=2 Re sum_(j,b) i^j(-1)^b c_jb
                  E_(r-j)(n+j-b,b;u_(e,f,g,d2)).        (5.4)

Terms with r<j are absent. W2 is the actual second-wall coefficient
divided by epsilon_n. Indeed on wall1 z=t(1+i f1/t), whereas on
wall2 z=it(1+i f2/t), zbar=-it(1-i f2/t). This proves both wall
substitutions, including the minus sign in X=-f2, directly.

Let C_<r consist of the already solved rows j<r. Before choosing c30 put

    r31=W1_3(C_<3)+2 Re(c31+c32),
    r32=W2_3(C_<3)+2 Re[i^3(-c31+c32)].

Then c30=-r31/2-i r32/2 satisfies both degree-(n+3) walls.
For the degree-(n+4) row put

    r41=W1_4(C_<4)+2 Re(c41+c42+c43),
    r42=W2_4(C_<4)+2 Re(-c41+c42-c43).

The full fourth row is obtained with

    c40=-r41/2-i omega/2,                              (5.5)

where omega(s) is an arbitrary smooth real periodic amplitude.
Its second-wall equation is exactly r42-r41=0. In particular c42,
including the highest A derivatives and all zeta'' terms, cancels
from this one compatibility, but is retained in the full PDE row.
Omega cannot affect this compatibility and has not been set to zero.

## 6. The next forced equation and its exact weighted derivative

Put c_n=n(n+3)/(n+2) and mu=w/tau. Evaluation of (5.1)--(5.4),
using only finite binomial identities and (3.1), gives

    r42-r41=-(n+2)/(n+3)[tau zeta'+2delta zeta]-n F_n.   (6.1)

This defines the *derived* scalar F_n through the equations, before
comparison to the conjectured obstruction. The identity obtained is

    F_n=d1-d2+Bgeom+2R/[(n+1)(n+3)]+Q_n'
                                   +(2delta/tau-tau'/tau)Q_n, (6.2)

where Bgeom is the scalar called B in the candidate card, R is its R,
and the explicit extra term is

    Q_n=n Q0+Q1/(n+3),
    Q0=tau(a^2-e^2)/2,
    Q1=(ae)'+(a'x-e'y)/2-v'/2
        +(delta/tau)[2ae+ax-ey-v-xy/2]
        +(tau/2)[3(ay+ex)+x^2-y^2].                    (6.3)

Equations (5.1)--(5.4), not the candidate formula, are how F_n was
constructed. In particular (6.2) is not a definition of its obstruction.
The exact unsimplified row arrays and independently produced expanded
F_n are preserved with the computation certificate. Section 7 supplies
the all-n coefficient proof and an independent compact implementation.

The forced equation is therefore

    tau zeta'+2delta zeta=-c_n F_n,
    (w zeta)'=-c_n (w/tau) F_n.                        (6.4)

The actual Taylor coefficients are periodic because the tube/frame and
the physical fields are single-valued and periodic on the loop. Since
A is nowhere zero, zeta=Bamp/A is periodic as well. When psi(L)=0,
w and all coefficients in Q_n are periodic. Hence the
integral of the last two terms in (6.2), weighted by mu, is zero:

    integral mu[Q_n'+(2delta/tau-tau'/tau)Q_n]
       =integral (mu Q_n)'=0.

There is no endpoint hypothesis beyond the actual smooth periodic jets.
Thus the necessary periodic obstruction from (6.4) is exactly

    O_n=c_n integral_0^L (w/tau)F_n ds,
    O_n/c_n=J5+Z+Knew/[2(n+1)(n+3)].                    (6.5)

This choice of the overall sign of O_n corresponds to the sign in (6.4);
its vanishing is exactly the original compatibility.

All homogeneous constants remain present. Specifically,

    A=A0 h_n,
    zeta(s)=w(s)^-1[C-c_n integral_0^s (w/tau)F_n dt],   (6.6)

with arbitrary A0!=0 and arbitrary real C. Periodicity is possible only
if O_n=0, and when it holds C is still free. Equivalently the freedom in
Bamp=A zeta is A0 C h_(n+2). The equation was never replaced by the
homogeneous transport for Bamp. The independent omega in (5.5) is also
free at the finite order considered. No assertion that this finite jet
extends to a convergent tower, a local solution, or an outgoing field is
made or needed.

## 7. Proof of the rational identity for every positive even n

For clarity, the finite algebra proving (6.1)--(6.2) is specified here
without an inference from sampled n. In (5.3) put d=p+q, m=p-q and
u(t)=q1 t+q2 t^2+q3 t^3+q4 t^4. Its needed coefficients are

    E0=1,
    E1=i m q1,
    E2=i m q2-(m^2-d)q1^2/2,
    E3=i m q3-(m^2-d)q1q2
                         -i m(m^2-3d+2)q1^3/6,
    E4=i m q4-(m^2-d)(q1q3+q2^2/2)
         -i m(m^2-3d+2)q1^2q2/2
         +[m^4-(6d-8)m^2+3d(d-2)]q1^4/24.             (7.1)

They follow by multiplying the two finite binomial expansions; alternatively
expand exp(i m u+d u^2/2-i m u^3/3-d u^4/4) through u^4.
No analytic-wall or Taylor-convergence assertion is involved in this
finite polynomial identity.

Here is a shorter reduction of the last boundary row, which also exposes
all denominator cancellations. Write

    p0=-(ell'+ell^2+V0-n^2 tau^2)/[4(n+1)],
    C3=n(n^2+3n-1)/3,
    W3x=n c+C3 a^3-n(n+1)e b+a(n+2)zeta+n a p0,
    W3y=n g+C3 e^3+n(n+1)a f-e(n+2)zeta+n e p0.        (7.2)

These are exactly W1_3(C_<3), W2_3(C_<3) obtained from (7.1).
Let E_r^(d,m)(q1,q2,q3,q4) denote (7.1), and put

    T4x=n d1-3 binom(n,3)a^2 b
      +2 Re[c10 E3^(n+1,n+1)(a,b,c,d1)
             +c20 E2^(n+2,n+2)(a,b,c,d1)
             +c21 E2^(n+2,n)(a,b,c,d1)],
    T4y=n d2-3 binom(n,3)e^2 f
      +2 Re[i c10 E3^(n+1,n+1)(e,f,g,d2)
             -c20 E2^(n+2,n+2)(e,f,g,d2)
             +c21 E2^(n+2,n)(e,f,g,d2)].              (7.3)

Inserting c30 from its two wall values now gives the scalar identity

    r42-r41 = T4y-T4x-(n+3)(e W3x+a W3y)
       -4(n+2) Re[(e+ia)c31]-8 Re[(e-ia)c32]
       -4 Re(c41+c43).                                (7.4)

Thus the n+2 denominator of c31 cancels explicitly; c42 is absent
because its two axis values agree. Equations (7.1)--(7.4) and (5.1)
are a small, fully specified collection of rational operations producing
the obstruction. For example the two zeta coefficients in (7.4) are

    [zeta'](r42-r41)=-(n+2)tau/(n+3),
    [zeta](r42-r41)=-2(n+2)delta/(n+3),

and every zeta derivative of order at least two has coefficient zero.
This proves the forced part of (6.1) with the free amplitude retained.

Here is the complete coefficient identity for the remaining geometric
part. Set Wq=q'+(2delta/tau-tau'/tau)q, define Q0,Q1 by (6.3), and write

    M=WQ0=delta(a^2-e^2)+tau(aa'-ee'),
    N=WQ1,    E0geom=d1-d2+Bgeom.

After substituting ell=-tau'/(2tau)-(n+1)delta/tau and its derivatives
in (7.4), the coefficients of (n+1)(n+3)F_n are:

| Power of n | Coefficient from the finite row |
| --- | --- |
| 3 | M |
| 2 | 4M+E0geom |
| 1 | 3M+4E0geom+N |
| 0 | 3E0geom+N+2R |

There are no other powers. To check this table, substitute (5.1) into
(7.4), use (7.1) for the three terms of each T4, and clear 24 tau^2.
Differentiate only the explicitly defined u_±,q_±,r_±,ell. The resulting
polynomial has the four coefficients in the table; the expanded
coefficients are recorded verbatim in
`computation/all_n_coefficient_certificate.json`. For direct reproduction,
`computation/compact_certificate.py` carries out precisely this reduction
from (7.2)--(7.4), independently of the array solver in `finite_rows.py`.
Each of the four differences, coefficient by coefficient in all the
independent real geometry jets, is the zero polynomial. This is a
rational identity proof with symbolic n, not polynomial fitting.

Dividing this displayed cubic by (n+1)(n+3) gives

    F_n=E0geom+n M+N/(n+3)+2R/[(n+1)(n+3)],

which is exactly (6.2)--(6.3). The quantities identified as E0geom and R
here use their full printed candidate expressions; none of their terms
is omitted. In particular all fourth-wall coefficients c,g, fifth-wall
coefficients d1,d2, all quadratic/cubic coefficients, curvature derivatives,
and twist derivatives remain. The candidate k^2 enters V0 and R and
has not been restricted.

This identity holds in a rational differential algebra where the geometry
jets are independent real indeterminates and tau is invertible. A rational
identity there specializes to arbitrary actual smooth periodic geometry
with tau nowhere zero. All divisions in the row calculation involve only
positive integer constants, n+1,n+2,n+3, and powers of tau. They are lawful
for every positive even n, including n=2.

At n=2, the monomial z^(n+1)zbar^3 in c43 is z^3 zbar^3. It equals its
conjugate, but the representation 2 Re(c z^3 zbar^3) remains valid.
Neither (5.2) nor the boundary evaluation assumed that this term and its
conjugate were distinct. Their real contributions combine; imaginary
ones cancel. Thus no exceptional low-order mode was divided out.
A separate literal X,Y expansion in `computation/cartesian_n2.py`
checks all five PDE rows and both wall substitutions through degree six.
The second-wall last coefficient in that actual Cartesian chart is

    (4/5)[tau zeta'+2delta zeta]+2F_2,

which is the negative of (6.1), as required by epsilon_2=-1. All earlier
wall coefficients and all PDE residuals vanish identically. This separate
check supplements, and is not the basis of, the all-n proof.

## 8. Actual two-real-phase consumer and original-pair contradiction

Return to V_phys=span_R{Re U1,Im U1}. Its dimension is two for the one
given unit incident wave: any nonzero real combination is a nonzero
sinusoid on Rd plus O(1/R). Connectedness of the own exterior precludes
its vanishing on any open fluid set. The accepted finite-order theorem
therefore applies to every nonzero element of this actual space.

For any such element, choose its least nonzero transverse degree as a
section over the loop. Lower sections and their s derivatives are zero.
The two axis conditions and the PDE give an even n>=2, and (3.1) makes
its amplitude A=A0 h_n everywhere nonzero. Its leading real kernel has
dimension exactly one, because h_n is real positive and periodic when
psi(L)=0. This assertion concerns one leading row, not the whole tower.

Choose a nonzero element of minimal onset n in this two-dimensional
space and another independent element. If the latter has the same onset,
its leading amplitude is a real constant multiple of the first. Subtract
that constant multiple of the actual field. The result is still a
nonzero actual real projection; its entire leading section is zero and
its finite onset is some m>n. If the onsets already differ, keep them.
Repeating the same finite-row derivation for the second projection gives
an even m>=2 and a nonzero leading amplitude A_m=A_m(0)h_m. Thus an
actual same-data pair forces two distinct even origins n and m.

Equivalently one may rotate the original complex field by the single
constant phase of its first amplitude, as in the accepted basis. Its
real and imaginary parts then have those distinct onsets. On original
wall1 the source coefficients are n A_n and m A_m by (4.1). Hence the
actual source determinant is

    Im(conjugate(partial_t^(n-1)q1) partial_t^(m-1)q1)
       =(n-1)!(m-1)! n m A_n A_m != 0.                (8.1)

Any real coefficient at the later degree changes no imaginary determinant.
The corresponding wall2 determinant includes the additional real factor
epsilon_n epsilon_m. These are the actual two phases of the single given
physical field and its full original normal sources, with factorials
retained; they are not arbitrary formal solutions or new illuminations.

Apply (6.4) separately to these two actual real projections at their own
first nonzero origins. Both next amplitudes and all their lower states
are retained by (5.1)--(5.5). Their forced periodic solutions have their
own free constant C, and the constants do not affect the necessary
integrals. Therefore

    0=O_n/c_n=J5+Z+Knew/[2(n+1)(n+3)],
    0=O_m/c_m=J5+Z+Knew/[2(m+1)(m+3)].                 (8.2)

The numbers 1/[2(n+1)(n+3)] are strictly decreasing at positive even n.
Subtracting (8.2), and using n!=m, gives Knew=0; either equation then
gives J5+Z=0. Consequently the candidate's nondegeneracy
(Knew,J5+Z)!=(0,0) contradicts equality of the complete complex far fields.
This proves the asserted original-pair exclusion in precisely its stated
scope, conditional only on the two permitted accepted baseline facts.

Every identity used only a finite jet of an existing one-sided solution.
There was no analytic wall, convergent formal tower, solution extended
into material, or equality on a hidden common-fluid component. Both
original sources, full walls, unit incident field and own connected
exteriors were used in their printed scopes. No nonemptiness, genericity,
density or physical-pair construction is claimed. The double-degenerate
branch and all other explicitly reserved regimes remain untouched.

## 9. Independence and status

The candidate is a target tested after deriving the equations, not an
axiom. Only the two expressly allowed accepted facts were fetched; their
historical links and other predecessors were not followed. The current
candidate author proof, earlier B2/R2/max2 reports, correction answers,
other mathematical files and prior computations were not read. This is
independence from the current author proof, not independence from the
candidate formulas or accepted basis. The mathematical implementation and
weighted primitive were written in this session. No helpers, fact search,
global-memory search, native fact submission, service manipulation, or
physical counterpair/root search occurred.

This is a frozen independent reconstruction for main's subsequent audit,
not a new accepted fact. The exact read ledger and computation artifacts
are part of the freeze; only main may authorize a separately labeled
exposed comparison after this session has finished.
