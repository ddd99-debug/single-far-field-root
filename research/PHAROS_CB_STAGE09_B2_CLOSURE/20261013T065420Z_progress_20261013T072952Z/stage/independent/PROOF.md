# Stage09 independent reconstruction

Work in progress. Candidate formulas are conjectures, not axioms. The proof is being reconstructed from the candidate geometry/PDE and the two expressly allowed accepted facts.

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
it does not use angular integration. Divide by a nonzero real leading
amplitude A and write P_j/A=2 Re sum_b c_(j,b) z^(n+j-b) zbar^b.
The notation 2 Re is an identity of real polynomials; equal monomials
are added, never assumed linearly independent. Set ell=A'/A and

    D_m c=c'+(ell-i m tau)c,   H_m c=D_m(D_m c)+V0 c.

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
    c21=-H_n c00/[4(n+1)],
    c20=n[(n+1)ae+v]/2-i zeta/2,       zeta=Bamp/A,

    c31=-[H_(n+1)c10+M_+(n)c00]/[4(n+2)],
    c32=-M_-(n)c00/[8(n+1)],

    c41=-[H_(n+2)c20+M_+(n+1)c10+N_++(n)c00]/[4(n+3)],
    c42=-[H_n c21+M_-(n+1)c10+N_+-(n)c00]/[8(n+2)],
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
F_n are preserved with the computation certificate. A detailed all-n
coefficient certificate is being added below before freeze.

The forced equation is therefore

    tau zeta'+2delta zeta=-c_n F_n,
    (w zeta)'=-c_n (w/tau) F_n.                        (6.4)

When psi(L)=0, w and all coefficients in Q_n are periodic. Hence the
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
