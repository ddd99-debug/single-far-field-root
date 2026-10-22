Fix a real number k>0, put a=k/sqrt(2), K=k^2/4, and write
z=x+iy for (x,y) in R^2. Let B_R={x^2+y^2<R^2}. On the sector

    S={z!=0: -9pi/16<arg z<17pi/16}

use exactly the indicated continuous argument to define z^(-1/2).
Set lambda=exp(i pi/8), c=cos(pi/8), b=sin(pi/8), and

    h(z)=exp(-lambda z^(-1/2)), H_0=h,
    H_m(z)=1/(m-1)! integral_0^z (z-t)^(m-1)h(t)dt, m>=1,
    W(z,bar z)=sum_(m>=0) (-K)^m bar z^m H_m(z)/m!,
    q=Re W, u_epsilon=sin(ax)sin(ay)+epsilon q.          (1.1)

All primitive integrals follow the radial segment from 0 to z, with
endpoint value zero at 0. The fields are extended to the vertex by
their limits. The parameter epsilon is real.

The local wall notation is as follows. For sufficiently small R_0>0
and epsilon_*>0, Gamma_h,epsilon and Gamma_v,epsilon denote the two
complete zero walls of u_epsilon near the horizontal and vertical
axes, including both signs of each axis parameter and the vertex.
Write them as y=g_h,epsilon(x) and x=g_v,epsilon(y). Their existence
and the properties stated below are part of the proposition. For
0<R<R_0 and |epsilon|<epsilon_* set

    H_h,epsilon=B_R intersect {y>g_h,epsilon(x)},
    H_v,epsilon=B_R intersect {x>g_v,epsilon(y)}.

Take R_0 small enough that both closed fluid halves, apart from their
artificial outer circles, lie in S union {0}. At epsilon=0 these are
the whole upper and right half-disks. Their common open overlap is
retained. Smoothness on a closed fluid half means smoothness up to
its entire wall and vertex on every smaller truncation; no regularity
condition is imposed at the artificial outer circle. A compatible pair
agrees on its entire open overlap. It therefore defines one function
on the union, with common one-sided vertex jets.

Let v_0 be any real-valued real-analytic solution of
(Delta+k^2)v_0=0 on a neighborhood of 0, vanishing on both full
axes there and having exact vanishing order four. Shrink R within
that neighborhood when needed. Define

    L=(partial_x^3 partial_y v_0)(0)/(6a^2),
    R_h(t)=partial_y v_0(t,0)/(a sin(at)),
    R_v(t)=partial_x v_0(0,t)/(a sin(at)).                 (1.2)

The quotients have their removable analytic values at zero and their
holomorphic continuations near zero. In particular their values at
ir below use these continuations.

Here are definitions for the exact obstruction. For a real or complex
parameter eta, on a radial trace f define

    T_eta f(r)=f(r)+sum_(m>=1) (-eta)^m r^(2m)/[m!(m-1)!]
                         integral_0^1 (1-t)^(m-1)f(tr)dt,
    S_eta f(r)=f(r)+sum_(m>=1) eta^m r^(2m)/[m!(m-1)!]
                         integral_0^1 t^(m-1)(1-t)^(m-1)f(tr)dt.

On planar functions replace r^(2m) by (x^2+y^2)^m and f(tr)
by f(tx,ty). On holomorphic traces use the same radial integrals and
replace r by the complex argument. For an even analytic multiplier A
write A_i(r)=A(ir) and C_eta[A]=S_eta composed with multiplication
by A composed with T_eta. Put

    nu=exp(-3i pi/8)=b-ic,
    F_d(r)=exp(-d/sqrt(r)), r>0,
    G(r)=Re F_lambda(r)+Re F_nu(r)
        =exp(-c/sqrt(r))cos(b/sqrt(r))
           +exp(-b/sqrt(r))cos(c/sqrt(r)),
    D_h(r)={C_K[R_h]-C_(-K)[(R_v)_i]}G(r),
    D_v(r)={C_K[R_v]-C_(-K)[(R_h)_i]}G(r),
    r_n=(c/(2pi n))^2, n=1,2,... .

The simultaneous chart used to define a differentiable moving-domain
branch is

    X_epsilon(s,t)=(s+g_v,epsilon(t),t+g_h,epsilon(s)).

Write p=g_h,epsilon'(s), qv=g_v,epsilon'(t), mu=1-p qv, and
use indices i,j in {1,2} for the variables (s,t). The full metric,
its inverse and the pulled-back physical Helmholtz operator are

    g_ij=[[1+p^2,p+qv],[p+qv,1+qv^2]],
    g^ij=mu^(-2)[[1+qv^2,-p-qv],[-p-qv,1+p^2]],
    L_epsilon F=mu^(-1)sum_(i,j) partial_i(mu g^ij partial_j F)+k^2 F.

An admissibly C^1 branch v_epsilon means real-valued compatible smooth
solutions on the two complete moving closed fluid halves, defined for
epsilon in an interval about zero, with v_epsilon=0 on both full
moving walls and v_epsilon at epsilon=0 equal to v_0. It satisfies
(Delta+k^2)v_epsilon=0 on both fluid interiors. After composition
with X_epsilon, the branch is C^1 in the local C-infinity topology on
both reference closed halves and their overlap. Explicitly, all
spatial derivatives on each fixed smaller closed half vary
continuously differentiably in epsilon. No flatness of the
epsilon derivative or additional fixation of its mixed vertex jets
is required.

For the normalized example define B=k/2, C=sqrt(3)k/2 and

    v_0^*=6sqrt(3)[sin(Bx)sin(Cy)-sin(Cx)sin(By)].

Write u_0=sin(ax)sin(ay), f_0=v_0^*/u_0 with its analytic removable
extension, J(X,Y)=(-Y,X), and let T_0 be the analytic primitive
grad T_0=u_0^2 J grad f_0, T_0(0)=0. The quotient w_0=T_0/u_0^3
is also interpreted by analytic removal.

Proposition (complete two-wall first-variation obstruction).
The series in (1.1) defines the stated smooth vertex-flat perturbation
q and solves (Delta+k^2)q=0 on S near zero. The walls exist, are jointly
smooth in their parameter and epsilon, and are flat perturbations of
the entire two axes. The chart X_epsilon is a local diffeomorphism
mapping both complete axes and their upper/right fluid sides to the
specified walls and sides, and it retains their actual open overlap.
The displayed full metric and operator are exact.

For every reference v_0 described above, L is real and nonzero,
v_0=a^2 L xy(x^2-y^2)+O(|z|^6), and R_h,R_v are even real-analytic.
There exist real numbers M_h,M_v such that

    R_h(t)= L t^2+M_h t^4+O(t^6),
    R_v(t)=-L t^2+M_v t^4+O(t^6),
    M_h-M_v=k^2 L/15.

The last difference is independent of the free degree-six harmonic
coefficient of v_0. The exact defects defined above satisfy

    D_h(r)=(k^2L/15)r^4 G(r)
                         +O(r^(9/2)exp(-b/sqrt(r))),
    D_v(r)=-(k^2L/15)r^4 G(r)
                         +O(r^(9/2)exp(-b/sqrt(r))).

These bounds retain both complete Vekua series; their constants may
depend on k, v_0 and the chosen radius but not on r or n. Consequently

    D_h(r_n)/[r_n^4 exp(-b/sqrt(r_n))] -> k^2L/15 !=0,
    D_v(r_n)/[r_n^4 exp(-b/sqrt(r_n))] ->-k^2L/15 !=0.

The explicit reference v_0^* has L=3k^2/4 and w_0(0)=1, so the
limits for it are respectively k^4/20 and -k^4/20.

There is no real compatible pair v_1, smooth on both complete closed
reference fluid halves, with

    (Delta+k^2)v_1=0 on both interiors,
    v_1(t,0)=R_h(t)q(t,0),
    v_1(0,t)=R_v(t)q(0,t), -R<t<R.                       (1.3)

Here the traces are those of the corresponding complete closed
half-domains. A hypothetical v_1 would give one compatible harmonic
function H=S_K v_1 on these halves. Reflection on each complete
half-domain, using the other half's trace on the internal positive
axis through the open overlap, forces D_h(r)=D_v(r)=0 for all
sufficiently small r>0, contradicting the two limits.

In particular no admissibly C^1 branch through any such v_0 exists:
its Eulerian derivative has exactly the equation and all four
half-axis traces (1.3). The same implication holds for any weaker
notion of branch that supplies a compatible smooth Eulerian
derivative and permits differentiation of the stated physical PDE
and moving boundary conditions. The statement imposes no flatness
condition on that derivative.

This is a local obstruction for the specified scalar family and
analytic exact-order-four references. It asserts no nonexistence
for isolated nonzero epsilon, nondifferentiable families, other
reference orders, or a scattering configuration.
