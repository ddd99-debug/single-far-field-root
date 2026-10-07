# Curved incidence admits an actual realization at every fixed finite order

Author: finite_span_attack, GPT-6 Astra/ultra, 2026-09-09.
Companion to the complete third-order PROOF.md in this directory.
The assertion concerns actual scattering at every fixed finite truncation.
It asserts neither convergence in the truncation order nor a physical
fixed-plane counterexample. No native verdict is a premise.

## 1. Statement, conventions, and the fixed seed

Let k=1, d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, t=theta_z, U_0=j_1(r)Psi and p=e^(ix_z).
Use coefficients of epsilon^j, without factorials. Keep the precise
canonical first-order field and the frozen quadratic construction:

    U_1=W_p-U_0=(p-U_0)+V_p,
    U_2=Z=v_2+Z^s,
    rho_(R,1)=f_R, rho_(R,2)=g_R, R=a,b.                 (1.1)

Keep also the third-order choices in this directory's PROOF.md:

    U_3=T=v_3+T^s, rho_(R,3)=h_R.                       (1.2)

In particular the choices of f,g,v_2, their second total coefficient,
and the direct third construction are not modified in the induction.
All seed fields satisfy their whole-boundary Taylor equations.
The first-order and quadratic proofs, and the direct third proof,
are complete carrying dependencies, not prior verification verdicts.

For every fixed integer N>=3 there exist entire Helmholtz functions
v_4,...,v_N, holomorphic on all of C^3, and real-valued real analytic
sphere functions rho_(R,4),...,rho_(R,N), so that with

    I_epsilon^(N)=(1-epsilon)U_0+epsilon p
                                      +sum_(j=2)^N epsilon^j v_j,
    r_R^(N)(epsilon,theta)=R+sum_(j=1)^N epsilon^j rho_(R,j)(theta), (1.3)

the two genuine radial obstacles enclosed by these graphs have full
complex scattered far-field difference O(epsilon^(N+1)) in every
fixed C^m(S^2) norm as real epsilon tends to zero. For sufficiently
small |epsilon| the graphs are positive and strictly nested; the
obstacles are bounded, one-sided, smooth deformed balls and their
individual exteriors are connected.

There are common Eulerian total coefficients U_j=v_j+U_j^s for
2<=j<=N. Each U_j^s is outgoing and extends smoothly as a Helmholtz
field to all r>0. Each fixed j has finite azimuthal support. Its
regular coefficients grow at most geometrically and its irregular
coefficients obey a factorial-square bound. The constants and the
finite azimuthal support may depend on j and N.

The same graphs satisfy the same O(epsilon^(N+1)) conclusion for

    I_epsilon^(N,end)=I_epsilon^(N)
                           -epsilon^(N+1)sum_(j=2)^N v_j. (1.4)

This polynomial incident field equals p at epsilon=1. Only the
incident formula, not graph admissibility or far-field agreement,
is claimed at that endpoint. The endpoint-preserving polynomials
for different N are not one fixed analytic incident path.

The case N=3 is the direct third theorem. The case N=2, separately,
is exactly the already fixed quadratic construction. The following
argument proves the finite induction, including all angular degrees,
actual inward collars, and actual Taylor remainders.

## 2. An angular algebra and a radial field class

Call a sphere function admissible angular data if it has the form

    F(theta)=sum_(|m|<=M) e^(im phi)(1-t^2)^(|m|/2) F_m(t), (2.1)

where M is finite and every F_m is entire of finite exponential type:
|F_m(z)|<=C exp(A|z|), after changing finite constants as needed.
This is a smooth, real analytic whole-sphere expression: the factor
e^(im phi)(1-t^2)^(|m|/2) is Psi^m for m>=0 and bar(Psi)^(-m)
for m<0, interpreted as polynomial expressions in the real coordinates.

These functions form an algebra, closed under real conjugation.
Indeed multiplying orders m and n leaves an additional nonnegative
integer power (1-t^2)^((|m|+|n|-|m+n|)/2). Finite products and these
fixed polynomials preserve finite exponential type. Real and
imaginary parts therefore remain in the same class.

For finite azimuthal support, (2.1) is equivalent, after changing
constants, to an A1 spherical coefficient bound

    |F_lm|<=C A^l/l!.                                   (2.2)

Here and below Y_lm is an orthonormal complex spherical-harmonic
basis. To prove the forward direction, Cauchy's inequality and
minimization of e^(Ar)r^(-n) give Taylor bounds C A_1^n/n!.
The Taylor polynomial of F_m through degree l-|m|-1, multiplied
by the order-m factor, contains no degree-l harmonic. Orthogonality
leaves a uniform Taylor remainder C B^l/l!, with the fixed shift
absorbed by increasing B. For the reverse direction, write
Y_lm as a fixed normalization times
e^(im phi)(1-t^2)^(|m|/2) P_l^(|m|)(t), with the conventional
constant or sign for negative m. At fixed m the normalization and
the derivative contribute only powers of l. The finite Legendre
coefficient formula bounds the remaining polynomial by
C^l(1+l)^q(1+|t|)^l. Summing (2.2) yields entire amplitudes of
finite exponential type. Finitely many low degrees cause no issue.

Consider also the class of Helmholtz fields

    U(r,theta)=sum_(l,m)[alpha_lm j_l(r)+beta_lm y_l(r)]Y_lm(theta),
    |alpha_lm|<=C A^l, |beta_lm|<=C A^l/(l!)^2,
    alpha_lm=beta_lm=0 if |m|>M.                        (2.3)

For each field M,C,A are finite; no uniform bound over future
induction steps is part of the definition.

We next verify all convergence and interpolation properties needed
for (2.3). This also makes explicit that the inward collar is an
actual consequence of coefficient estimates.

## 3. Complete radial estimates, with no hidden finite resonances

Put D_l=(2l-1)!! and E_l=(2l+1)!!. For real r>0,

    r^2|h_l(r)|^2=Q_l(r)
      =sum_(q=0)^l [(l+q)!/(l-q)!] binom(2q,q)/(4^q r^(2q)). (3.1)

This finite identity follows from the finite outgoing Hankel
polynomial, or by its three-term recurrence and its conjugate;
the l=0 value is 1 and the l=1 value is 1+r^(-2).
All coefficients are positive. The highest coefficient is D_l^2.
Writing its coefficients A_(l,q), their backward ratio is exactly

    A_(l,q-1)/A_(l,q)
       =2q/[(2q-1)(l+q)(l-q+1)].

It is at most 2/[(l+1)(l-q+1)]. Summing backward from q=l gives

    D_l r^(-l-1) <= |h_l(r)|
       <=D_l r^(-l-1) exp(r^2/(l+1)).                  (3.2)

The regular series gives

    |j_l(r)|<=r^l E_l^(-1)
                          exp(r^2/[2(2l+3)]).           (3.3)

The recurrences j_l'=j_(l-1)-(l+1)j_l/r and the identical
y,h derivative recurrences show that every fixed radial derivative
only introduces finitely many index shifts and polynomial factors.
Consequently a field (2.3) and all its spatial derivatives converge
on each real compact annulus 0<r_0<=r<=M_0. At a fixed positive radius
every such derivative has A1 angular coefficients, hence belongs
to (2.1). These are actual Helmholtz fields throughout r>0.

For completeness, the fixed-radius asymptotics required for the
interpolation bound have a short whole-series proof. The finite
Hankel formula, proved inductively from h_0=-i e^(ir)/r,
h_1=-e^(ir)(1+i/r)/r and h_(l+1)=(2l+1)h_l/r-h_(l-1), is

    h_l(r)=(-i)^(l+1)e^(ir)/r
                     sum_(q=0)^l i^q(l+q)!/[q!(l-q)!(2r)^q].

Reverse the finite sum to get the exact normalization

    i r^(l+1)h_l(r)/D_l
        =e^(ir)sum_(s=0)^l (-ir)^s p_(l,s)/s!,
    p_(l,s)=product_(q=0)^(s-1) 2(l-q)/(2l-q).           (3.4)

The empty product is one; every factor in the allowed range is
in (0,1]. For fixed s, p_(l,s)->1. Dominated convergence against
r^s/s! proves that (3.4) tends to one, uniformly on fixed real
compact radial intervals. Taking its real part shows

    U_l(r):=-r^(l+1)y_l(r)/D_l ->1.

Likewise the full regular series

    J_l(r):=E_l j_l(r)/r^l
       =sum_(s>=0)(-r^2/4)^s/[s!(l+3/2)_s] ->1.        (3.5)

Thus at a,b both J_l,U_l lie between 1/2 and 2 in some sufficiently
large tail. No integer-order formal asymptotic is being used
without its whole-series remainder.

Now let Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a). The only zero determinant
is l=1. For l=0 the formula is sin(b-a)/(ab). Since the j_1 zeros
satisfy a=pi+arctan(a) and b=2pi+arctan(b), one has
pi<b-a<3pi/2. Therefore Delta_0!=0.

For l>=2 the positive polynomial (3.1) is strictly greater than Q_1
at every positive radius. The continuous outgoing phase derivative
is 1/Q_l(r), by the Wronskian j_l y_l'-j_l' y_l=1/r^2.
The l=1 phase increases by exactly pi between the consecutive
j_1 zeros a,b: its derivative is positive, its real part vanishes
at both endpoints and nowhere between, and the imaginary part
never vanishes at a real-part zero. It follows that the l>=2 phase
increment belongs to (0,pi), so

    Delta_l=|h_l(a)|^2 Im[h_l(b)/h_l(a)]>0, l>=2.        (3.6)

This accounts for every finite angular degree, not merely a tail.

Finally set xi=a/b. The smaller-product/larger-product ratio in
Delta_l is at most 16xi^(2l+1), by (3.5). It is at most 1/2 in a
sufficiently large tail, where

    Delta_l >= (b/a)^l/[8a(2l+1)].                     (3.7)

All finitely many nonzero determinants can be absorbed into constants.

## 4. Whole-sphere interpolation by an entire incident plus an outgoing field

Suppose F_a,F_b belong to (2.1) and satisfy

    P_1 F_b=tau P_1 F_a, tau=y_1(b)/y_1(a).             (4.1)

For l!=1 set

    alpha_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.     (4.2)

For l=1 set alpha_1m=0 and beta_1m=F_(a,1m)/y_1(a).
Equation (4.1) supplies the other trace for all three m.

The A1 data and (3.7) give, using D_l/l!<=2^l and E_l>=(l+1)!,

    |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.         (4.3)

For example the numerator of alpha is bounded by a geometric
factor times D_l C A^l/l!, and division by (3.7) changes only
a geometric and polynomial factor. The numerator of beta has
the additional E_l^(-1), yielding the second factorial in (4.3).
The same finite azimuthal support is retained.

Let U be the field (2.3) with these coefficients and define

    v=sum_(l,m)(alpha_lm+i beta_lm)j_l(r)Y_lm(theta),
    U^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta).          (4.4)

Then U=v+U^s, because y_l=(h_l-j_l)/i. Section 3 proves smooth
convergence throughout r>0, including inward collars, and the
two whole traces equal F_a,F_b.

The entire assertion is stronger than existence in a shell.
Let H_lm(x)=r^lY_lm(theta) denote the homogeneous harmonic polynomial.
The exact regular summand is

    j_l(r)Y_lm(theta)=H_lm(x)
       sum_(s>=0)(-1)^s(x.x)^s/[2^s s!(2l+2s+1)!!].     (4.5)

For finite |m|<=M, on every complex ball |x|<=L the finite Legendre
formula bounds |H_lm(x)| by C^l(1+l)^q L^l. The remaining series
is bounded by E_l^(-1) exp(C_L/[2(2l+3)]). Equation (4.3) proves
normal convergence on every compact subset of C^3, with all
complex derivatives. Thus v is globally entire and solves
(Delta+1)v=0.

At any sphere r=r_0>0 the outgoing sum has a smooth trace.
Its unique outgoing spherical Dirichlet extension has coefficients
exactly -i beta_lm. Therefore it equals the sum in (4.4) on
compact radial intervals and is radiating, with a smooth full far
field. This avoids interchanging an infinite angular series with
a nonuniform large-radius asymptotic. The interpolation lemma is
proved with its required entire, outgoing, and collar properties.

## 5. The exact finite induction step and its moving flux

Assume an integer n>=4 is fixed and the coefficients through n-1
have been constructed, retaining the seed (1.1)--(1.2). Every U_j
belongs to (2.3), every rho_(R,j) to the real part of (2.1), and
the whole boundary coefficients through n-1 vanish. Define the
finite exact Helmholtz field and the real graph displacement

    P_epsilon^<n=sum_(j=0)^(n-1) epsilon^j U_j,
    d_R^<n=sum_(j=1)^(n-1) epsilon^j rho_(R,j).

Each fixed P_epsilon^<n solves Helmholtz on r>0. Its trace on the
actual lower-order graph has the expansion

    P_epsilon^<n((R+d_R^<n)theta)
                       =epsilon^n L_(R,n)+O(epsilon^(n+1)). (5.1)

The remainder holds in every fixed C^m(theta) norm, by finite
Taylor expansion of fields smooth on a fixed inward/outward collar.
For an entirely explicit load, with [epsilon^q] denoting polynomial
coefficient extraction,

    L_(R,n)=sum_(j=0)^(n-1) sum_(s=1)^(n-j)
       [partial_r^s U_j(R)/s!]
       sum_(k_1+...+k_s=n-j; 1<=k_i<=n-1)
                             product_(i=1)^s rho_(R,k_i). (5.2)

There is no s=0 contribution since j<n. Every sum here is finite.
Section 2 and the radial bounds prove that L_(R,n) belongs to
(2.1), with finite azimuthal support and A1 coefficients.

The spheres move with outward-from-the-ball normal and area

    nu_R=theta+O(epsilon), dS=(R^2+O(epsilon))dOmega,
    partial_(nu_R)P_epsilon^<n=kappa_R Psi+O(epsilon).

The boundary trace first begins at epsilon^n, so every O(epsilon)
normal, area, or normal-derivative correction first affects flux
at epsilon^(n+1). There is no lower-order geometric term to add.
The exact current Im(bar(P_epsilon^<n)grad P_epsilon^<n) has
divergence zero on the actual moving shell. Its flux through
either graph, with the outward-from-the-ball normal, is

    -epsilon^n R^2 kappa_R Im int bar(Psi)L_(R,n)dOmega
                                             +O(epsilon^(n+1)).

The inner shell normal has the opposite orientation; the divergence
theorem therefore equates the two displayed outward-from-ball
fluxes. Dividing their equality by epsilon^n and taking epsilon
to zero yields

    b^2 kappa_b Im int bar(Psi)L_(b,n)
       =a^2 kappa_a Im int bar(Psi)L_(a,n).             (5.3)

The Wronskian at the roots gives
tau=a^2 kappa_a/(b^2 kappa_b). Hence if

    P_1(L_(b,n)-tau L_(a,n))
                      =delta_+ Psi+delta_- bar(Psi)+delta_0 t, (5.4)

then Im delta_+=0.

The real map rho -> P_1(Psi rho) has real rank five, exactly the
hyperplane with real Psi coefficient. Its complete elementary
projections are

    P_1(Psi bar(Psi)^2)=(4/5)bar(Psi),
    P_1(Psi^3)=0,
    P_1(Psi t bar(Psi))=(2/5)t,
    P_1(Psi t Psi)=0.

The coefficients are respectively int(1-t^2)^2/int(1-t^2)=4/5
and int t^2(1-t^2)/int t^2=2/5. Also P_1(Psi)=Psi.
Necessity of a real Psi coefficient is
int bar(Psi)Psi rho=int|Psi|^2rho in R for real rho.

Consequently choose the explicit real sphere polynomials

    rho_(b,n)=0,
    rho_(a,n)=1/(tau kappa_a) {
       delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
                +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi] }. (5.5)

No division by Psi, and thus no singularity at its zeros, occurs.
Set

    F_(R,n)=-L_(R,n)-kappa_R Psi rho_(R,n).

Equations (5.4)--(5.5) give P_1F_(b,n)=tau P_1F_(a,n), so
Section 4 supplies U_n=v_n+U_n^s in (2.3), with v_n entire and
U_n^s outgoing. Adding epsilon^n rho_(R,n) to the displacement
introduces at degree n exactly kappa_R Psi rho_(R,n): only
U_0'(R) multiplies this new coefficient. Adding epsilon^n U_n
introduces exactly U_n(R). Therefore the entire degree-n boundary
coefficient is zero, and all earlier coefficients are unchanged.

This proves a full induction step. It is not a generic assertion
about arbitrary smooth data: the angular algebra, A1 estimates,
factorial-square outgoing bounds, and finite azimuthal support
have all been propagated at this step.

For n=3, the separately fixed direct construction uses a different
but equivalent choice of real graph correction. Its load is
Q_R^(3)+kappa_R Psi[-2f_Rg_R/R+(8/R^2-1)f_R^3/6];
the added bracket is real. Thus its moving flux supplies exactly
the same missing real condition, and its chosen h_R satisfies
the same full boundary equation. Sections 2--4 of the direct proof
establish this seed without changing it to (5.5).

The base U_0 is a finite regular mode. The canonical U_1 satisfies
(2.3): its incident coefficients are geometric and its outgoing
coefficients X_l/h_l(a),Y_l/h_l(a) obey A2 by the actual A1 bound
and the lower Hankel bound (3.2), with fixed normalization powers.
The frozen U_2 and direct U_3 satisfy (2.3) by their complete radial
constructions. Their real graph coefficients belong to (2.1).
This verifies every induction hypothesis at the start.

For any chosen finite N, finitely many applications of the step
construct the coefficients through N. No limiting operation in N
has been used.

## 6. The finite algebra produces actual O(epsilon^(N+1)) far fields

We give an error argument for genuine solutions, not only formal
coefficient identities. Fix N and all its now constructed data.
Choose epsilon_N>0 so that both polynomial graphs are positive,
smooth, strictly nested, and remain in disjoint fixed collars
of a and b for |epsilon|<epsilon_N. Set

    P_epsilon^(N)=sum_(j=0)^N epsilon^j U_j.

This is an actual Helmholtz field on r>0 and has entire incident
part I_epsilon^(N). Its remaining part is the finite outgoing
polynomial sum epsilon V_p+sum_(j=2)^N epsilon^j U_j^s.
On both actual graph boundaries the whole residual is

    P_epsilon^(N)|Gamma_R^(N)
                             =O(epsilon^(N+1)) in every C^m. (6.1)

This follows from ordinary finite Taylor's theorem on the fixed
collars and the coefficient identities already proved. Finitely
many fields and derivatives are involved; its constants may depend
on N,m and all constructed coefficients.

For clarity the necessary actual scattering estimate is uniform
on these small moving graphs. Fix an outer sphere S>b+1. Pull
each varying annulus back by a smooth radial map equal to the
identity near S and near its inner sphere equal to the graph
displacement. The coefficients are smooth in epsilon in every
fixed spatial norm and uniformly elliptic for small epsilon.
Use the exact outgoing Dirichlet-to-Neumann map on S.

The fixed-annulus form is an isomorphism at epsilon=0. Its real
part becomes coercive after a positive mass shift, by the
nonpositive real part of the outgoing spherical DtN; the mass
term removed is compact. Its kernel vanishes: the imaginary
part of the form forces zero outer trace since every outgoing
DtN harmonic multiplier has strictly positive imaginary part,
and then outer Cauchy uniqueness and continuation force the
field to vanish. Fredholm index zero proves invertibility.
The smoothly perturbed pulled-back form remains uniformly
invertible by the Neumann inverse for small epsilon.

In particular the radiating solution of homogeneous Helmholtz
with inner Dirichlet datum g_epsilon has a bound, on the fixed
outer sphere,

    ||u_epsilon|S||_(H^(1/2)) <= C_N
                ||g_epsilon pulled back to S_R||_(H^(1/2)). (6.2)

To see this for inhomogeneous inner traces, use a fixed bounded
H^(1/2)-to-H^1 extension supported away from S, subtract it,
and apply the inverse on the fixed space with zero inner trace.
The maps near the inner sphere identify the trace norms
uniformly. This proves (6.2) without a hypothetical convergent
shape series.

Let u_(R,epsilon) be the actual total scattering field for the
entire incident I_epsilon^(N) and the R-graph. The difference

    E_(R,epsilon)=u_(R,epsilon)-P_epsilon^(N)

is outgoing on the actual exterior: the incidents cancel, and
each outgoing polynomial coefficient extends smoothly to the
actual boundary because it is defined on all r>0. Its Dirichlet
trace equals the negative residual (6.1). Estimate (6.2) shows
that its outer trace is O(epsilon^(N+1)) in H^(1/2).

The outgoing trace-to-far-field map at the fixed sphere is bounded
H^(1/2)->C^m(S^2) for every fixed m. Indeed its exact Green formula
has smooth observation kernels and the DtN maps H^(1/2) to
H^(-1/2). Thus

    E_(R,epsilon)^infinity=O(epsilon^(N+1)) in every C^m.

Both actual scattered fields differ from the same outgoing
polynomial by this order. Subtracting proves the claimed
far-field difference. This direct boundary-residual estimate
also provides a genuine finite Taylor remainder; it does not
presume that a formally solvable infinite series converges.

The same pulled-back inverse depends smoothly on epsilon by
its Neumann formula and smooth coefficients. On each fixed
compact subset of a base exterior, the uniform H^1 residual
estimate and local elliptic estimates give the corresponding
O(epsilon^(N+1)) field remainder. Hence the finite polynomial
coefficients U_j are also the genuine Eulerian coefficients,
not merely chosen functions with matching far-field coefficients.

The obstacle exteriors are connected because the obstacles are
positive radial deformed balls. Existence and uniqueness for
the entire incident are provided by the same truncated inverse
and outgoing extension. No bounded incident norm at infinity or
Herglotz representation is needed: its traces on the fixed
outer sphere are smooth.

## 7. The endpoint-preserving finite polynomial and limits of the result

For (1.4), let w=-sum_(j=2)^N v_j, a fixed entire Helmholtz field
for this N. The change in incident field is epsilon^(N+1) w.
For each of the same actual obstacles, linearity and the uniform
fixed-annulus inverse imply a scattered far-field change
O(epsilon^(N+1)) in every C^m. Equivalently its fixed-sphere
forcing is epsilon^(N+1)(partial_r w-Tw), a fixed smooth datum.
This proves that (1.4) has the same finite-order agreement.
Its value at one is p by direct algebra.

No estimate in this argument is uniform in N. It proves actual
realizations for each finite truncation, not a common positive
radius of convergence of the shape/incident coefficients.
Even geometric regular coefficients at each fixed j do not
supply a common globally entire norm over all j. Neither
epsilon_N nor the far-field remainder constants are controlled
as N tends to infinity. Therefore one cannot set N=infinity,
pass to an exact equal-data pair, or continue these obstacles
to epsilon=1 using this theorem.

Likewise the different endpoint-preserving polynomials in (1.4)
are not claimed to be Taylor truncations of one fixed analytic
illumination path. Their algebraic endpoint is a statement
about the incident field only. The original coefficient-one
plane uniqueness/counterexample Goal remains open.

No numerical experiment, native verification, Git/GitHub, Goal/B
action, installation, purchase, or recursive worker was used
for this finite-order argument.
