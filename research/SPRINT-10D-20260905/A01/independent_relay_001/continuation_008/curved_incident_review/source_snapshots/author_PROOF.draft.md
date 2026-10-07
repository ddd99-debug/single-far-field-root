# Entire quadratic incident correction and actual second-order agreement

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
New bounded exact construction. No frozen linear-path theorem is changed;
no verifier verdict is a premise. The original fixed-plane Goal is unchanged.

## 1. Exact statement

Let k=1, d=e_z, and let a<b be the first two positive zeros of j_1.
Put Psi(theta)=theta_x+i theta_y, U_0(x)=j_1(r)Psi(theta), p(x)=exp(ix_z)
and kappa_R=j_1'(R). The origin value of U_0 is its entire extension.
Use the complete canonical first-order field W_p=p+V_p and its real
analytic real velocities f_a,f_b, so that V_p is outgoing and smooth
on r>=a and

    W_p(Rtheta)=-kappa_R Psi f_R, R=a,b.                  (1.1)

There exist a globally entire Helmholtz function v_2 and real analytic
real functions g_a,g_b such that the actual radial obstacles

    D_R(epsilon)={rtheta:0<=r<R+epsilon f_R+epsilon^2 g_R} (1.2)

under the common incident field

    v_epsilon=(1-epsilon)U_0+epsilon p+epsilon^2 v_2       (1.3)

have full complex scattered far-field difference O(epsilon^3) in every
fixed C^m(S^2) norm. The regular coefficients defining v_2 grow at most
geometrically, and its series extends holomorphically to all of C^3.
The common outgoing second-order remainder is smooth on r>=a. No
finite-measure Herglotz representation or bounded real-space incident
field is asserted for v_2.

The same graphs give O(epsilon^3) agreement for the endpoint-preserving
polynomial incident path

    v_epsilon^end=(1-epsilon)U_0+epsilon p
                                   +epsilon^2(1-epsilon)v_2. (1.4)

This incident field is exactly p at epsilon=1, but admissibility and
far-field agreement of the graphs are proved only for small epsilon.
There is no assertion of data equality at nonzero epsilon or graph
control at epsilon=1. The plane coefficient is epsilon in both paths.

Small epsilon makes (1.2) positive, smooth, strictly nested radial
graphs, hence bounded one-sided smooth obstacles with connected
individual exteriors. The result is a curved-illumination test at an
auxiliary Herglotz base, not an original coefficient-one plane pair.

## 2. Actual complete quadratic load has factorial angular decay

Define Q_R=f_R partial_r W_p(R). The canonical W_p has azimuthal modes
0,2 and f_R has modes -1,1, so Q_R has only -1,1,3. With t=theta_z,
s=sqrt(1-t^2) and the complete first-order amplitudes

    K_R=sum Y_l h_l(R)P_l''/h_l(a),
    A_R=partial_r[p+sum X_l h_l(r)P_l/h_l(a)] at R,
    L_R=sum Y_l h_l'(R)P_l''/h_l(a),

direct multiplication gives the exact three components

    Q_R^(-1)=-exp(-i phi)s K_R# A_R/kappa_R,
    Q_R^(1)=-exp(i phi)s[K_R A_R+(1-t^2)K_R# L_R]/kappa_R,
    Q_R^(3)=-exp(3i phi)s^3 K_R L_R/kappa_R.             (2.1)

Here F#(t)=conjugate(F(conjugate(t))). These are whole-sphere smooth
expressions: the factors exp(-i phi)s, exp(i phi)s and exp(3i phi)s^3
are bar(Psi), Psi and Psi^3.

The full first-order construction, rather than merely smoothness,
gives constants C,A with

    |X_l|+|Y_l|<=C A^l/l!.                               (2.2)

Indeed its exact row bound is |S_l|<=|q_l|+
30l H_(l-2)^*||S||_infinity, where
|q_l|<=C16^l/(2l-3)!! and
H_l^*=8^(2l+1)/[(2l-1)!!(2l+1)!!]. Both terms satisfy an A1 bound
after changing the geometric constant. The fixed finite certificate
and the analytic infinite-tail inverse prove the bounded S used here.
Passing to Y_l=S_l-S_(l+2), applying the triangular B tail, and adding
the incident coefficients to form X all preserve A1. No finite
truncation is used to infer (2.2).

For each fixed R, the multipliers h_l(R)/h_l(a), h_l'(R)/h_l(a)
grow at most geometrically times a polynomial in l, by the complete
Hankel bounds and h_l'=h_(l-1)-(l+1)h_l/R. The finite Legendre formula
bounds its polynomial coefficients and fixed derivatives by C^l
times a polynomial in l. Thus K_R,A_R,L_R and every product in (2.1)
are entire functions of t of finite exponential type C exp(A|t|).

In an orthonormal spherical-harmonic basis their full coefficients
therefore satisfy

    |Q_(R,lm)|<=C B^l/l!, Q_(R,lm)=0 unless m=-1,1,3.    (2.3)

For a direct proof, each component is exp(im phi)s^|m|F_m(t), with
F_m entire of finite exponential type. Cauchy's estimate gives
Taylor coefficients bounded by C A^n/n!. Its Taylor polynomial
through degree l-|m|-1, multiplied by exp(im phi)s^|m|, is a
combination of spherical harmonics of degrees below l. Orthogonality
against degree l leaves only the uniform Taylor remainder, bounded
by C B^l/l! after the fixed shifts are absorbed. The L2 norm of the
test harmonic is one. This proves (2.3) at every sufficiently large
degree; finitely many exceptions enlarge C. Mere smoothness or
supergeometric decay would not supply the particular A1 estimate
needed below.

## 3. Explicit real correction for every l=1 resonance equation

Set tau=y_1(b)/y_1(a), which is real and nonzero. Because (2.1) has
no azimuthal order zero,

    P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi).        (3.1)

Both basis functions have squared norm N=8pi/3, and

    delta_+=N^-1 int bar(Psi)(Q_b-tau Q_a)dOmega,
    delta_-=N^-1 int Psi(Q_b-tau Q_a)dOmega.             (3.2)

The coefficient delta_+ is real. Indeed
div Im(bar(W_p)grad W_p)=0 in a<r<b and (1.1) imply

    b^2 kappa_b Im int bar(Psi)Q_b dOmega
       =a^2 kappa_a Im int bar(Psi)Q_a dOmega.           (3.3)

At a j_1 zero, the Wronskian j_1 y_1'-j_1' y_1=1/R^2 gives

    y_1(R)=-1/(R^2 kappa_R),
    tau=a^2 kappa_a/(b^2 kappa_b).                     (3.4)

This proves Im delta_+=0. No condition is imposed on delta_-.

Choose the real polynomial functions

    h_b=0,
    h_a=delta_+/(tau kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau kappa_a). (3.5)

The exact degree-one projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi), P_1(Psi^3)=0.     (3.6)

For the first, the only possible degree-one order is m=-1, and its
coefficient is int|Psi|^4/int|Psi|^2
=(32pi/15)/(8pi/3)=4/5. The second has order three. Consequently

    P_1(tau kappa_a Psi h_a)=P_1(Q_b-tau Q_a).

Define desired Dirichlet traces

    F_R=-Q_R-kappa_R Psi h_R.                           (3.7)

Then

    P_1(F_b)=tau P_1(F_a).                              (3.8)

This is every complex degree-one compatibility equation: m=0 is
identically zero, m=-1 is corrected by the two real quadratic
parameters, and the remaining imaginary m=1 condition is supplied by
the actual flux (3.3). The real constant in h_a corrects its real
part. No division by Psi occurs at a pole. The added finite polynomial
preserves (2.3) and its finite azimuthal support.

## 4. Exact radial solution and the entire/outgoing split

Choose orthonormal Y_lm, with the l=1 phases proportional to Psi,
bar(Psi) and theta_z. For l!=1 put

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    A_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    B_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.        (4.1)

All these determinants are nonzero. For l=0 their nonvanishing follows
from sin(b-a)!=0, since b-a is in (pi,3pi/2). For l>=2,

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0.              (4.2)

The complete all-degree proof is the positive-Hankel argument in the
homogeneous-kernel source: the continuous outgoing phase derivative is
1/[r^2|h_l(r)|^2]; the positive Hankel-square polynomial increases
strictly from l=1 to every l>=2, whereas the l=1 phase increment
between a and b is pi. Every l>=2 increment is therefore in (0,pi).
Thus (4.2) excludes all extra shell resonances.

At l=1 choose

    A_1m=0, B_1m=F_(a,1m)/y_1(a).                     (4.3)

Equation (3.8) gives both boundary values. The unused regular
degree-one coefficient is set to zero for definiteness.

The quantitative tail is essential. Write D_l=(2l-1)!! and
E_l=(2l+1)!!. For each fixed R>0 the complete normalized Bessel
series give, in a sufficiently large tail,

    j_l(R)=R^l J_l(R)/E_l, y_l(R)=-D_l R^(-l-1)U_l(R),
    1/2<=J_l(R),U_l(R)<=2.                              (4.4)

For J the complete power series with denominator (l+3/2)_s tends
to one directly. For U the complete localized integral and its
entire factorial remainder, proved in the supplied Bessel-symbol
source, give U_l(R)->1. Only these fixed-radius eventual positive
bounds are needed; no complex-degree continuation is assumed.

The ratio j_l(a)|y_l(b)|/[j_l(b)|y_l(a)|] is at most
16xi^(2l+1), xi=a/b. It is below 1/2 in a sufficiently large tail.
Together with (4.4), this yields

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (4.5)

By (2.3), (3.7) and (4.1),

    |A_lm|<=C(l+1)xi^l D_l
             [|F_(a,lm)|b^(-l-1)+|F_(b,lm)|a^(-l-1)],
    |B_lm|<=C(l+1)xi^l
             [a^l|F_(b,lm)|+b^l|F_(a,lm)|]/E_l.

Since D_l/l!<=2^l and E_l>=(l+1)!, fixed constants C,H give

    |A_lm|<=C H^l, |B_lm|<=C H^l/(l!)^2               (4.6)

for all l,m, with finite exceptions absorbed in C. This computation
shows exactly why the regular coefficients are geometric, not merely
coefficients of a field with a finite convergence radius.

Define

    v_2=sum_(l,m)(A_lm+i B_lm)j_l(r)Y_lm(theta),
    Z^s=sum_(l,m)(-i B_lm)h_l(r)Y_lm(theta), r>=a,
    Z=v_2+Z^s.                                         (4.7)

The sign is fixed by y_l=(h_l-j_l)/i: Z equals
sum(A_lm j_l+B_lm y_l)Y_lm. Its two boundary values are exactly F_a,F_b
once convergence is established.

Here is a global entire proof for the regular sum. Let
H_lm(x)=r^lY_lm(theta) be the homogeneous harmonic polynomial. Then

    j_l(r)Y_lm(theta)
       =H_lm(x) sum_(s>=0)(-1)^s(x.x)^s
                              /[2^s s!(2l+2s+1)!!].    (4.8)

For the finite azimuthal orders -1,1,3, the finite Legendre formula
and its polynomial normalization factors bound |H_lm(x)| on a
complex ball of radius M by C^l(1+l)^q M^l. The remaining series
there is bounded by E_l^-1 exp(C_M/[2(2l+3)]). Equations (4.6),(4.8)
give normal convergence of v_2 on every compact subset of C^3,
with every complex derivative. Each term is entire and solves
(Delta+1)u=0, so the sum does also. We assert this entire class;
geometric regular coefficients alone would not establish a finite
Herglotz measure or bounded real-space illumination.

For the outgoing sum, the exact bound

    |h_l(r)|<=D_l r^(-l-1)exp(r^2/(l+1))               (4.9)

on each real compact radial interval [a,M], its derivative recurrence,
and (4.6) prove convergence with every spatial derivative up to a.
Its inner trace has A1 spherical coefficients. The unique outgoing
spherical Dirichlet solution with this smooth trace has precisely
the coefficients -i B_lm h_l(r), so it equals this sum on compact
radial intervals. This proves outgoing radiation and a smooth full
far field without an invalid interchange with a nonuniform
large-radius asymptotic. Thus

    Z(Rtheta)+Q_R+kappa_R Psi h_R=0, R=a,b,             (4.10)

holds on the entire boundaries, with one common globally entire
incident v_2 and one common outgoing remainder on r>=a.

## 5. Actual moving obstacles and the O(epsilon^3) far-field error

Set

    g_R=h_R+f_R+f_R^2/R.                                (5.1)

These are real analytic real functions. The zero-order total field
for either ball is U_0 with zero scattered part. For incidence (1.3),
the first Eulerian coefficient is

    W=W_p-U_0=p-U_0+V_p,                                (5.2)

because it has the correct incident coefficient and the trace
-kappa_R Psi f_R. Outgoing Dirichlet uniqueness identifies it with
each obstacle's genuine shape derivative.

In the convention of coefficients of epsilon and epsilon^2, the
second whole-boundary Taylor equation is

    Z_R+f_R partial_r W(Rtheta)
                    +kappa_R Psi(g_R-f_R^2/R)=0.         (5.3)

This follows from partial_r U_0=kappa_R Psi and
partial_r^2 U_0=-2kappa_R Psi/R. Substituting
partial_r W=partial_r W_p-kappa_R Psi and (5.1) makes (5.3)
exactly (4.10). The constructed Z has incident coefficient v_2.
The difference between it and the genuine second Eulerian
coefficient is therefore outgoing with zero whole boundary trace.
Exterior Dirichlet uniqueness identifies them for each base obstacle.

To specify the actual remainder, use a fixed outer sphere S>b+1
and the map

    (r,theta) -> [r+chi(r)(epsilon f_R+epsilon^2 g_R)]theta,

equal to the identity near S. For small epsilon it is a smooth
diffeomorphism of the fixed annulus. Use the exact outgoing DtN T
at S. Its multipliers h_l'(S)/h_l(S) are O(l+1), with nonpositive
real form and strictly positive imaginary form, by the positive
Hankel polynomial and Wronskian. Adding a positive mass term to
the fixed-annulus Helmholtz form makes its real part coercive;
the removed mass term is compact. A zero kernel is proved by the
imaginary part, outer Cauchy uniqueness and continuation. Thus the
base form is invertible.

The pulled-back volume coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic. The right side is
<partial_r v_epsilon-Tv_epsilon,trace test> on the fixed sphere.
A Neumann series around the inverse at zero gives smooth parameter
dependence in H1. Smooth Dirichlet elliptic regularity on the inner
collar and interior regularity across S upgrade the Taylor remainder
to O(epsilon^3) in each fixed spatial norm after the first three
coefficients are subtracted. The complete physical two-jet proof
gives this fixed-domain argument for smooth graph paths; its proof
uses an arbitrary entire incident field on S, so replacing its
linear right side by the quadratic (1.3) changes no invertibility
or regularity step. In particular no Herglotz norm of v_2 is required.

On S the outgoing trace-to-far-field map is exactly

    phi -> (1/(4pi))int[phi partial_n e^(-i xhat.y)
                                 -(Tphi)e^(-i xhat.y)]dS.

It is bounded H^(1/2)->C^m(S^2) for each m because all observation
derivatives of the kernels are smooth. The genuine scattered
far fields therefore have O(epsilon^3) Taylor remainders in each
C^m norm. Their zero-order coefficients vanish; their first
coefficients are both V_p^infinity; their second coefficients are
both (Z^s)^infinity. Subtraction proves the assertion for (1.3).

The endpoint-preserving path (1.4) adds only the third incident
coefficient -v_2. The same actual fixed-domain argument is smooth
in epsilon and its coefficients through degree two are identical.
Thus its actual far-field difference is also O(epsilon^3).
All these assertions concern small epsilon only.

## 6. Exact resolution and scope

The test shows that the linear-path second-order obstruction can
be removed by a globally entire quadratic incident coefficient.
The finite resonance is corrected by the real polynomial (3.5);
the whole forcing, not a finite angular subset, is solved by
(4.1)--(4.8). The all-order regular coefficient bound is what
distinguishes this construction from an unproved shell extension.

For the frozen linear incident path the second coefficient had to
be purely outgoing. Here the regular part in (4.7) is supplied as
the changed incident coefficient. This is exactly the changed
hypothesis, so there is no conflict with the all-first-order
linear-path nonexistence theorem. No old assumptions or files
are changed.

The construction gives actual second-order agreement, not exact
data equality at nonzero epsilon, a higher-order convergent scheme,
control up to epsilon=1, or a fixed coefficient-one plane pair.
No native, Git/GitHub, Goal, B, installation, paid operation or
recursive worker was used by this author.

