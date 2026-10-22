# Exact fifth-wall coupling and a conditional obstruction to compact angular synthesis

This is a local formal-jet theorem. It is not general X, CB or SC uniqueness.

Let k>0, kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Set s=theta/kappa,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the rotation
of v_i by pi/2. Write T_0=X^2+Y^2,
H_j(X,Y)=Im(X+iY)^j and C_j(X,Y)=Re(X+iY)^j for nonnegative j.
Here X,Y are real transverse coordinates, Delta_perp=partial_X^2+partial_Y^2,
and 3N means {3,6,9,...}. Define
L=partial_s^2+kappa^2/4=kappa^2(partial_theta^2+1/4).

The two real smooth wall functions have Taylor expansions

    f_i(theta,t)=a_i t^4+g_i(theta)t^5+h_i t^6+d_i t^7+O(t^8),

where a_i,h_i,d_i are constants, g_i are smooth periodic functions, and
D=a_2-eta a_1<0. The remainder may depend on theta. Every coefficient
here is a Taylor coefficient, including its factorial denominator.

Let V=sum_(j>=0)V_j be a nonzero formal series, where V_j is homogeneous
of degree j in (X,Y) and has smooth complex periodic coefficients. Assume
that the following identities hold coefficient by coefficient:

    Delta_perp V+k^2 V+(1-kappa X)^(-2)L V=0,
    V(theta,t v_i+f_i(theta,t)w_i)=0,  i=1,2.                 (1)

No transverse convergence is assumed. Let n be the least degree with
V_n not identically zero. The conclusions below require only the
identities through degree n+6 in the walls and degree n+4 in the PDE.

1. The degree n is a positive multiple of three, and V_n=A H_n for a
nonzero smooth periodic A. Put sigma=cos(nalpha) and

    c_j=8(j+1)(j+2)/(kappa zeta),
    lambda=c_n D, J_n=k^2+lambda,
    b=-8D/(kappa^3 zeta)>0, T_j=L-c_j D.

Then LA=lambda A. In particular

    A=A_+ e^(im theta)+A_- e^(-im theta),
    m^2=1/4+b(n+1)(n+2), m a positive integer.              (2)

Define

    P_3=-kappa lambda [T_0 H_(n+1)/(4(n+2))
                 +T_0^2 H_(n-1)/(8(n+1))]-n a_1 C_(n+3).

The earlier coefficients are exactly

    V_(n+1)=0,
    V_(n+2)=-J_n A T_0 H_n/[4(n+1)],
    V_(n+3)=A P_3+B H_(n+3).                               (3)

Equation (3) fixes the convention for the smooth complex periodic
coefficient B. It is free at degree n+3 but is subject to assertion 3 below.

2. Put

    Q_4=J_n^2 T_0^2 H_n/[32(n+1)(n+2)]
       -3 kappa^2 lambda [T_0 H_(n+2)/(16(n+3))
             +T_0^2 H_n/(16(n+2))+T_0^3 H_(n-2)/(48(n+1))]
       -kappa^2 lambda n H_(n+4)/[8(n+1)(n+3)].

Then the first direct entry of the fifth wall coefficients is

    V_(n+4)=A Q_4-n A[g_1 C_(n+4)
                       +(g_2+g_1/2)H_(n+4)/(eta zeta)].    (4)

Both wall conditions are V_(n+4)(v_1)=-n g_1 A and
V_(n+4)(v_2)=-n sigma g_2 A. No B occurs in (4).

3. Write g=g_2-g_1, use primes for s derivatives, and define the
following completely explicit background quantities:

    t_1=-kappa lambda n(3n+5)/[8(n+1)(n+2)],

    Z=kappa^2 lambda n[-6k^2+2kappa^2(n^2+6n-7)-3lambda(n+7)]
                /[128(n+1)(n+2)(n+4)(n+5)],

    R_0=-n(d_2-d_1)+(a_1+eta a_2/2)t_1-eta zeta Z
                   +3kappa lambda n a_1(3n+13)/[16(n+4)(n+5)],

    F_0=-8(n+4)(n+5)R_0/[eta kappa zeta(n+3)].

The complete next resonant condition is

    T_(n+3)B=F_0 A+
       2n(n+4)/[kappa eta zeta(n+3)]
       *[g'' A+2g'A'-4g J_n A/(n+1)].                      (5)

The sixth wall coefficients h_i do not enter (5), because the only
possible trace term at this degree multiplies V_(n+1)=0. Every seventh
coefficient is retained through d_2-d_1. Equation (5) retains all
homogeneous periodic solutions of T_(n+3)B=0. After (5) is satisfied,
degree n+6 has a new free term C(theta)H_(n+6), where C is smooth,
complex and periodic, constrained only by later equations. In particular B and C are not freely prescribed
loads for the complete formal or physical problem.

More explicitly, expand A and g in angular Fourier modes. Let mu be
either m or -m, and let A_mu denote the corresponding coefficient in (2).
Write g_hat_q for the Fourier coefficient of g at q in Z, to distinguish
it from the wall functions g_1 and g_2. For the product of
A_mu e^(i mu theta) and g_hat_q e^(iq theta), its contribution to B at
frequency mu+q is, when the denominator is nonzero,

    g_hat_q A_mu * 2n(n+4)/[kappa eta zeta(n+3)]
    *[-2mu q-q^2+4b(n+2)-4(k/kappa)^2/(n+1)]
    /[6b(n+3)-2mu q-q^2].                                  (6)

Contributions at coincident frequencies are added. The background
contribution is F_0 A/[6kappa^2 b(n+3)]. At a zero denominator the
total forcing coefficient must vanish; division is prohibited, and
the corresponding homogeneous amplitude is retained.

4. For the specific first resonance n=3, b=3/80, let
g_1=0 and g_2=epsilon cos(theta), epsilon a nonzero real number. Then
m=1, T_6 has no periodic kernel, and the coefficients of e^(+/-2i theta)
in B are exactly

    B_(+/-2)=35epsilon[9+4(k/kappa)^2]
                    A_(+/-1)/[66kappa eta zeta].           (7)

They cannot both vanish. Neither 2 nor -2 belongs to

    S_b={ell in Z: ell^2=1/4+b(j+1)(j+2), j in 3N}.        (8)

Thus the first leading-resonance equation (2) does not imply that
all coefficients remain supported in S_b. This statement
does not assert existence of a complete formal jet or an actual germ
for these perturbed walls. Any later obstruction may instead kill A.

5. A precise conditional limitation of a compact replacement is as
follows. Suppose g_1=0, g_2=epsilon cos(r theta), epsilon!=0 and r a
positive integer, and the other coefficients a_i,h_i,d_i are fixed.
Let H_(S_b) be the closed Fourier subspace of L2(T) supported in (8).
Suppose there exist formal jets as in (1) with infinitely many distinct
least degrees n. If a single closed complex linear space M in L2(T) contains
every angular coefficient of all these jets for the same two walls, then

    M != (inclusion+K)H_(S_b)

for every compact linear K:H_(S_b)->L2(T), where inclusion is the
natural inclusion of H_(S_b) into L2(T). In particular the compact
analytic-smoothing replacement cannot contain this entire collection.

The same conclusion holds if the stated jets are actual smooth
Helmholtz germs in the circular chart and M is instead assumed to
contain all their angular slices on a uniform smaller full-circle
fluid sector. This means that for some rho_0>0 and some nonempty open
interval I of transverse angles, each slice
(theta, rho cos(phi), rho sin(phi)), theta in T, lies in their fluid
domain and belongs to M whenever 0<rho<rho_0 and phi in I.
The germs have the stated smooth one-sided jets at X=Y=0.
That slice assumption implies membership of all normal Taylor
coefficients in M. Existence of infinitely many such actual
germs is an explicit extra hypothesis, not supplied by formal recursion.

For physical context only: this chart is the one about a circle of
radius 1/kappa with inward radial normal and fixed axial normal. If U
is an actual smooth Helmholtz field there, V=(1-kappa X)^(1/2)U satisfies
the PDE in (1). Only the local wall expansions and the explicitly stated hypotheses
are used. None of these conclusions supplies a relation on an arbitrary
open fluid box for general X, or removes any original wall or source.
